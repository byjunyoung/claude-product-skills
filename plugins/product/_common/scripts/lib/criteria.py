#!/usr/bin/env python3
"""Usability criteria — reads the criteria files, applies the config, prints them as JSON.

    python3 criteria.py               → {"criteria": [...], "exceptions": [...]}, sorted by tier, then id
    python3 criteria.py <fileKey>     → the same, as that Figma file's block under files: changes it —
                                        its accepted places, a rule it turns off, a grade it changes
    python3 criteria.py --locale ko   → the same, with that language's rules added (ko-KR is ko)
    python3 criteria.py --check       → one line per fault, nothing where there is none

The files are criteria/**/*.md in this plugin, then those in each folder of criteria.extra_dirs. A
folder is found from the directory of the config file that names it. ../../../criteria/README.md
describes the format.

Exit codes
    0   done
    1   a file cannot be used — every one is named, on stdout under --check, on stderr otherwise
    2   criteria.off, criteria.severity or criteria.exceptions names an id no file defines,
        criteria.severity gives a grade that does not exist, or an accepted place lacks one of
        id, node, reason and date
    otherwise the config lookup failed, and its own message and exit code are passed on
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing — run `pip3 install pyyaml`")

HERE = Path(__file__).resolve().parent
SHIPPED = HERE.parents[2] / "criteria"
FIELDS = ("id", "tier", "applies", "severity", "source")
SECTIONS = {"Rule": "rule", "Look at": "look_at", "Why": "why"}
GRADES = ("warning", "blocking")
EXCEPTION = ("id", "node", "reason", "date")


class Loader(yaml.SafeLoader):
    """Dates stay the text that was typed, as in resolve-config.py."""


Loader.add_constructor("tag:yaml.org,2002:timestamp", yaml.SafeLoader.construct_yaml_str)


def config(file_key=None):
    """(the merged settings, the files they came from)."""
    r = subprocess.run([sys.executable, str(HERE / "resolve-config.py"), *([file_key] if file_key else [])],
                       capture_output=True, encoding="utf-8")
    sys.stderr.write(r.stderr)               # on success too: it may say an old file is no longer read
    if r.returncode:
        sys.exit(r.returncode)
    cfg = json.loads(r.stdout)
    return cfg, cfg["meta"]["layers"]


def block(cfg, *path):
    """The settings under a path of keys, {} where nothing is written there."""
    for k in path:
        cfg = (cfg or {}).get(k)
    return cfg or {}


def extra_dirs(cfg, layers, *path):
    """The folders of extra_dirs under a path of keys, from the directory of the strongest layer that writes the key —
    a list is replaced whole, so that layer named all of them."""
    dirs = block(cfg, *path).get("extra_dirs") or []
    if not dirs:
        return []
    named_in = next(p for p in reversed(layers)
                    if "extra_dirs" in block(yaml.load(Path(p).read_text(encoding="utf-8"), Loader), *path))
    return [Path(named_in).parent / Path(str(d)).expanduser() for d in dirs]


def parse(path, sections=SECTIONS):
    """(the entries and sections of the file, its text), or why the frontmatter does not parse."""
    try:
        text = path.read_text(encoding="utf-8-sig")
        head, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
        c = yaml.safe_load(head)
    except AttributeError:
        return "the file has to open with a line of `---`, the entries, and another line of `---`"
    except (ValueError, yaml.YAMLError) as e:
        mark = getattr(e, "problem_mark", None)
        spot = f"line {mark.line + 2}: " if mark else ""        # the frontmatter starts on the file's second line
        return spot + " ".join(str(getattr(e, "problem", None) or e).split())
    if not isinstance(c, dict):
        return "write each entry as `name: value`"
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    for title, content in zip(parts[1::2], parts[2::2]):
        if title.strip() in sections:
            c[sections[title.strip()]] = content.strip()
    return c, text


def load(folders, check):
    """(criteria, faults) of every file in the folders, the shipped one first."""
    found, faults, first = [], [], {}
    for folder in folders:
        if not folder.is_dir():
            faults.append(f"{folder}: criteria.extra_dirs names this folder and it is not there")
        for path in sorted(folder.rglob("*.md")):
            if path.name == "README.md":
                continue
            parsed = parse(path)
            if isinstance(parsed, str):
                faults.append(f"{path}: the frontmatter does not parse — {parsed}")
                continue
            c, text = parsed
            say = lambda what: faults.append(f"{path}: {what}")
            for k in FIELDS:
                if c.get(k) in (None, ""):
                    say(f"no `{k}` in the frontmatter")
            for title, k in SECTIONS.items():
                if not c.get(k):
                    say(f"no `## {title}` section, or an empty one")
            cid = c.get("id")
            if cid and cid != path.stem:
                say(f"id `{cid}` is not the file's name")
            if cid and str(cid) in first:
                say(f"id `{cid}` is already defined in {first[str(cid)]}")
            first.setdefault(str(cid), path)
            if c.get("tier") and c["tier"] not in (1, 2, "locale"):
                say(f"tier `{c['tier']}` is not 1, 2 or locale")
            for k in ("applies", "source", "locale"):
                if c.get(k) is not None and not isinstance(c[k], str):
                    say(f"`{k}` is read as {c[k]!r}, not as text — put it in quotes")
            if c.get("tier") == "locale" and c.get("locale") in (None, ""):
                say("tier is locale and no `locale` says which")
            allowed = GRADES[:1] if folder == SHIPPED else GRADES
            if c.get("severity") and c["severity"] not in allowed:
                say(f"severity `{c['severity']}` is not {' or '.join(allowed)}")
            if check and "to confirm" in text:
                say("still says `to confirm`")
            found.append(c)
    return found, faults


def config_faults(cfg, ids):
    """What the config says about a criterion that is not there, or a grade that is not one."""
    severity = cfg.get("severity") or {}
    exceptions = cfg.get("exceptions") or []
    named = [("off", i) for i in cfg.get("off") or []] + [("severity", i) for i in severity] \
        + [("exceptions", e.get("id")) for e in exceptions if isinstance(e, dict)]
    lacking = [f"criteria.exceptions: the accepted place for `{e['id']}` has no `{k}` — each one gives "
               f"{', '.join(EXCEPTION)}"
               for e in exceptions if isinstance(e, dict) and str(e.get("id")) in ids
               for k in EXCEPTION if e.get(k) in (None, "")] \
        + [f"criteria.exceptions: `{e}` is not an accepted place — each one gives {', '.join(EXCEPTION)}"
           for e in exceptions if not isinstance(e, dict)]
    return [f"criteria.{key} names `{i}`, and no criterion has that id" for key, i in named if str(i) not in ids] \
        + lacking \
        + [f"criteria.severity gives `{i}` the grade `{g}` — it is {' or '.join(GRADES)}"
           for i, g in severity.items() if g not in GRADES]


def main():
    ap = argparse.ArgumentParser(description="Print the usability criteria as JSON.")
    ap.add_argument("--locale", help="add the rules of this language, e.g. ko")
    ap.add_argument("--check", action="store_true", help="name every fault in the files, print no JSON")
    ap.add_argument("file_key", nargs="?", help="the Figma file's key, to apply its block under files:")
    args = ap.parse_args()
    locale = (args.locale or "").split("-")[0].lower() or None

    merged, layers = config(args.file_key)
    cfg = block(merged, "criteria")
    found, faults = load([SHIPPED, *extra_dirs(merged, layers, "criteria")], args.check)
    if faults:
        print("\n".join(faults), file=sys.stdout if args.check else sys.stderr)
        sys.exit(1)
    wrong = config_faults(cfg, {c["id"] for c in found})
    if wrong:
        print("\n".join(wrong), file=sys.stderr)
        sys.exit(2)
    if args.check:
        return

    severity = cfg.get("severity") or {}
    keys = ("id", "tier", "rule", "applies", "look_at", "why", "source", "severity")
    used = [{k: severity.get(c["id"], c[k]) if k == "severity" else c[k] for k in keys} for c in found
            if c["id"] not in (cfg.get("off") or []) and (c["tier"] != "locale" or c["locale"] == locale)]
    used.sort(key=lambda c: (str(c["tier"]), c["id"]))
    print(json.dumps({"criteria": used, "exceptions": cfg.get("exceptions") or []}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
