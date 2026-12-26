#!/usr/bin/env python3
"""The pool of research methods — reads the method files, applies the config, prints them as JSON.

    python3 methods.py            → {"methods": [...]}: what each is good for, what it cannot answer,
                                    and the file that holds the rest
    python3 methods.py --check    → one line per fault, nothing where there is none

The files are methods/*.md in this plugin, then those in each folder of research.methods.extra_dirs,
found from the directory of the config file that names it. ../../../methods/README.md describes the
format.

Exit codes
    0   done
    1   a file cannot be used — every one is named, on stdout under --check, on stderr otherwise
    2   research.methods.off names an id no file defines
    otherwise the config lookup failed, and its own message and exit code are passed on
"""
import argparse, json, re, sys
from pathlib import Path

from criteria import block, config, extra_dirs, parse

SHIPPED = Path(__file__).resolve().parents[3] / "methods"
GROUPS = ("discover", "direction", "evaluate", "measure", "device")
ONE_OF = {"group": GROUPS, "shows": ("does", "says", "both", "neither"), "tells": ("why", "how-many", "both"),
          "meets_users": (True, False)}
PHASES = ("discover", "direction", "evaluate", "live")
RUNNERS = r"person|claude|/product:[a-z-]+"
SECTIONS = {"Answers": "good_for", "Cannot answer": "cannot", "Needs": "needs", "How it goes": "how",
            "Goes wrong when": "wrong", "Leaves behind": "leaves"}
NUMBER = re.compile(r"\d|\b(two|three|four|five|six|seven|eight|nine|ten|twelve|fifteen|twenty|thirty|forty|fifty"
                    r"|dozens?|hundreds?|thousands?)\b", re.I)
PRINTED = ("id", "group", "shows", "tells", "phase", "meets_users", "run_by", "file", "good_for", "cannot", "source")


def load(folders):
    """(methods, faults) of every file in the folders, the shipped one first."""
    found, faults, first = [], [], {}
    for folder in folders:
        if not folder.is_dir():
            faults.append(f"{folder}: research.methods.extra_dirs names this folder and it is not there")
        for path in sorted(folder.rglob("*.md")):
            if path.name == "README.md":
                continue
            say = lambda what: faults.append(f"{path}: {what}")
            parsed = parse(path, SECTIONS)
            if isinstance(parsed, str):
                say(f"the frontmatter does not parse — {parsed}")
                continue
            m = parsed[0]
            mid = str(m.get("id"))
            if mid != path.stem:
                say(f"id `{mid}` is not the file's name")
            if mid in first:
                say(f"id `{mid}` is already defined in {first[mid]}")
            first.setdefault(mid, path)
            for k, allowed in ONE_OF.items():
                if m.get(k) not in allowed:
                    say(f"`{k}` is `{m.get(k)}` — it is one of {', '.join(str(a).lower() for a in allowed)}")
            phase = m.get("phase")
            if not isinstance(phase, list) or not phase or not set(map(str, phase)) <= set(PHASES):
                say(f"`phase` is a list out of {', '.join(PHASES)}")
            if not re.fullmatch(RUNNERS, str(m.get("run_by"))):
                say(f"`run_by` is `{m.get('run_by')}` — it is person, claude or a skill of this plugin")
            if not isinstance(m.get("source"), str) or not m["source"].strip():
                say("no `source`, or one that is not text")
            for title, k in SECTIONS.items():
                if not m.get(k):
                    say(f"no `## {title}` section, or an empty one")
            # a number is borrowed far from where it holds; its condition and source stay on its line
            for line in (m.get("needs") or "").splitlines():
                if NUMBER.search(re.sub(r"\]\([^)]*\)", "]", line)) and "](http" not in line:
                    say(f"a number in Needs has no link to its source — {line.strip()}")
            found.append({**m, "file": str(path)})
    return found, faults


def main():
    ap = argparse.ArgumentParser(description="Print the pool of research methods as JSON.")
    ap.add_argument("--check", action="store_true", help="name every fault in the files, print no JSON")
    args = ap.parse_args()

    cfg, layers = config()
    at = ("research", "methods")
    found, faults = load([SHIPPED, *extra_dirs(cfg, layers, *at)])
    if faults:
        print("\n".join(faults), file=sys.stdout if args.check else sys.stderr)
        sys.exit(1)
    off = [str(i) for i in block(cfg, *at).get("off") or []]
    unknown = [i for i in off if i not in {m["id"] for m in found}]
    if unknown:
        print("\n".join(f"research.methods.off names `{i}`, and no method has that id" for i in unknown), file=sys.stderr)
        sys.exit(2)
    if args.check:
        return
    used = sorted((m for m in found if m["id"] not in off), key=lambda m: (GROUPS.index(m["group"]), m["id"]))
    print(json.dumps({"methods": [{k: m[k] for k in PRINTED} for m in used]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
