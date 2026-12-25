#!/usr/bin/env python3
"""Config resolver — finds the config files, deep-merges them, emits one line of JSON.

The Figma plugin sandbox has no filesystem. So the config is resolved on the host and the
resulting JSON is prepended to the audit script as `const CFG = {...};` before it goes to use_figma.

Usage
    python3 resolve-config.py [fileKey]      → JSON (stdout)
    python3 resolve-config.py --js [fileKey] → one `const CFG = {...};` line
    python3 resolve-config.py --where        → the strongest config file in play, nothing else
    python3 resolve-config.py --name pm-conventions.yaml   → change the filename to look for
    python3 resolve-config.py --need task.record.ref,task.link_property
                                             → exit 2 naming any of these that is null, no JSON
    python3 resolve-config.py --authored task.contract.level
                                             → exit 3 naming any of these no layer of yours sets
                                             A key that only means something beside another (a ref and its
                                             type) is held to this only when the other is written without it
    python3 resolve-config.py --origin       → where this machine's config came from, nothing else

A skill that cannot run without a value asks for it with --need. A null there is a config
gap — product.yaml has to say it — and the skill stops on the key's name instead of running on nothing,
which is how a run on an unfinished config used to come back thin and look like a result.

--authored is the axis beside it, and --need cannot see what it sees. A key no config of
yours mentions still resolves — to the floor's value — so it is not missing, it is somebody
else's. Where that value decides the shape of what a run writes out, the run is deciding it
on a default the team never saw. Preflight already keeps the floor apart for the same
reason: a requirement comes from a value somebody wrote, never from a default nobody chose.

The layers merge (later covers earlier). A config holding only some keys works as it is —
missing keys are filled by the defaults, and only what is written gets covered.
    1. ../../defaults.yaml                   bundled defaults (the floor)
    2. ~/.claude/<name>                      the user's shared config
    3. ./<name>                              per project (strongest)

Deleting a key does not switch a check off — write null for that. Deleting restores the default.
A map keeps the order the schema declares; write every one of its keys to reorder it.

Exit 4 is a mistake in layer 2 or 3, one line each naming the file and the key: a key the defaults
do not declare, a key written twice, a value of the wrong shape, a block with nothing under it.
Where neither holds a product.yaml and an old conventions file sits in ~/.claude, one line says it
is not read.
"""
import json, os, subprocess, sys, time, re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_NAME = "product.yaml"

# The files the earlier plugins read. Neither is read here; a machine holding one is told.
OLD_NAMES = ("figma-conventions.yaml", "pm-conventions.yaml")

# Maps whose keys the user names, so the defaults cannot list their members. The same list as
# FREE_KEY_MAPS in the repository's tools/verify.py — copied, because an install has no tools/.
# The list is the same and the rule is not, on purpose: verify.py lets anything under `files.` pass,
# as fig and pm need, while here only the file key is free and what sits below it is checked.
FREE_KEY_MAPS = (
    "files.", "qa.environments.",
    "task.mirror_extras.", "task.label_map.", "task.assignee_map.",
    "task.status_map.", "task.field_owner.", "task.required_fields.",
    "task.hierarchy.milestone_format.", "criteria.severity.", "naming.required_states.",
)

# Blocks whose comment in defaults.yaml says null turns them off. Any other block written with
# nothing under it is refused: its lines are usually still commented out, and it would blank them all.
# A map in FREE_KEY_MAPS may be null too.
NULL_IS_OFF = ("placeholder_style.font", "qa.baseline.prd", "qa.baseline.tasks")

# Keys that must be written beside another. (key, trigger, trigger values that exempt it.)
# A written trigger whose key is absent is completed by the bundled default, and that default
# was chosen for some other case — a ref read against a type that has since changed, a tracker
# handed the floor's local folder — so the pair is written together. A key listed here is
# checked by --authored only while its trigger is written without it — a config that writes
# neither is not asking anything of it.
AUTHORED_WITH = (
    ("task.record.type", "task.record.ref", frozenset()),
    ("task.link_property", "task.record.type", frozenset({"markdown", "none"})),
    ("task.record.ref", "task.record.type", frozenset({"markdown", "none"})),
)

# Why each pair stops, said after `{key} is not set in {name}, while {trigger} is —`. {value} is
# what the trigger says. A pair with no entry here gets the rule itself rather than a reason
# that belongs to another pair.
AUTHORED_WHY = {
    ("task.record.type", "task.record.ref"):
        "{key} used to come from the plugin's own defaults, and that default has changed, so the "
        "value you wrote would now be read some other way",
    ("task.link_property", "task.record.type"):
        "the record's tracker has to say which of its properties holds the ticket's link, and the "
        "plugin's own default names the key a markdown file carries, not one of yours",
    ("task.record.ref", "task.record.type"):
        "a record kept in {value} has to say which database or repository it points at, and the "
        "plugin's own default is a local folder",
}
AUTHORED_RULE = "{key} is read together with {trigger}, so the two are written together"


def candidates(name):
    """From the floor upward. Later covers earlier."""
    return [
        os.path.normpath(os.path.join(HERE, "..", "..", "defaults.yaml")),
        os.path.expanduser(os.path.join("~/.claude", name)),
        os.path.join(os.getcwd(), name),
    ]


def refuse(lines):
    print("\n".join(lines), file=sys.stderr)
    sys.exit(4)


def load(path):
    try:
        import yaml
    except ImportError:
        sys.exit("PyYAML missing — run `pip3 install pyyaml`")

    repeated = []

    def as_typed(node, prefix="", seen=()):
        """Keep names and dates as the text the person typed, and note each name written twice.
        YAML reads a bare `off:` as the boolean false and 2026-01-01 as a date, and it keeps only
        the last of two blocks with one name."""
        if node in seen:                     # an alias that points back at a block it sits in
            return
        seen += (node,)
        if isinstance(node, yaml.ScalarNode) and node.tag == "tag:yaml.org,2002:timestamp":
            node.tag = "tag:yaml.org,2002:str"
        elif isinstance(node, yaml.SequenceNode):
            for item in node.value:
                as_typed(item, prefix, seen)
        elif isinstance(node, yaml.MappingNode):
            names = set()
            for k, v in node.value:
                if isinstance(k, yaml.ScalarNode) and k.tag != "tag:yaml.org,2002:merge":
                    k.tag = "tag:yaml.org,2002:str"
                    if k.value in names:
                        repeated.append(f"{prefix}{k.value} is written twice in {path}, again on line "
                                        f"{k.start_mark.line + 1} — put everything under one `{k.value}:`")
                    names.add(k.value)
                as_typed(v, f"{prefix}{k.value}.", seen)

    class Loader(yaml.SafeLoader):
        def get_single_node(self):
            node = super().get_single_node()
            as_typed(node)
            return node

    try:
        with open(path, encoding="utf-8") as f:
            cfg = yaml.load(f, Loader)
    except OSError as e:
        sys.exit(f"{path} cannot be read — {e.strerror}")
    except (yaml.YAMLError, UnicodeDecodeError) as e:
        sys.exit(f"{path} is not valid YAML — {e}")
    if repeated:
        refuse(repeated)
    if cfg is not None and not isinstance(cfg, dict):
        refuse([f"{path} holds {'a list' if isinstance(cfg, list) else 'plain text'}, not settings — write "
                f"each one as `key: value`; _common/product.example.yaml shows the form"])
    return cfg or {}


def merge(base, over):
    """over covers base. Dicts merge deeply, everything else wholesale.

    Key order is the base's, so a partial override cannot shuffle a map whose order is read
    out — ticket.sections is written into a ticket in the order it is written down here, and
    a team naming one section should not move it to the front. Writing the map ENTIRE is how
    that order is changed: name every key the schema declares, in the order your tracker's
    own template puts them, and that order is what comes out.
    """
    out = dict(base)
    for k, v in (over or {}).items():
        out[k] = merge(base[k], v) if isinstance(v, dict) and isinstance(base.get(k), dict) else v
    if over and set(over) >= set(base):
        out = {k: out[k] for k in list(over) + [x for x in out if x not in over]}
    return out


def resolve(file_key=None, name=DEFAULT_NAME):
    cands = candidates(name)
    cfg, used = {}, []
    for p in cands:
        if os.path.exists(p):
            cfg = merge(cfg, load(p))
            used.append(p)
    if not used:
        sys.exit("No config file found: " + " / ".join(cands))
    src = used[-1]              # the strongest layer. Reported so it is clear which config it ran on

    files = cfg.pop("files", None) or {}
    if file_key and file_key in files:
        cfg = merge(cfg, {k: v for k, v in files[file_key].items() if k != "label"})
        cfg.setdefault("meta", {})["file_label"] = files[file_key].get("label", file_key)
    elif file_key:
        cfg.setdefault("meta", {})["file_label"] = None      # no per-file convention registered
    cfg.setdefault("meta", {})["source"] = src
    cfg["meta"]["layers"] = used
    return cfg, src


def unmet(cfg, keys):
    """The dotted keys whose value is missing, null, or an empty string. An empty list or map
    is a value — `label_map: {}` says nothing is mapped, which is a legitimate state."""
    out = []
    for k in keys:
        cur = cfg
        for part in k.split("."):
            cur = cur.get(part) if isinstance(cur, dict) else None
            if cur is None:
                break
        if cur is None or cur == "":
            out.append(k)
    return out


def present(d, dotted):
    """Whether the dotted key exists as a chain of keys, whatever its value. A key written
    `null` is present — somebody decided that, and --need is what reads the decision. A key
    nobody wrote at all is not."""
    cur = d
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return False
        cur = cur[part]
    return True


def user_layers(name):
    """(the layers above the floor, merged), (the paths they came from). Empty where a
    machine has no config of its own and every value is the plugin's."""
    cfg, used = {}, []
    for p in candidates(name)[1:]:
        if os.path.exists(p):
            cfg = merge(cfg, load(p))
            used.append(p)
    return cfg, used


def lookup(d, dotted):
    cur = d
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def unpaired(user):
    """(key, trigger) for each AUTHORED_WITH entry whose trigger is written in `user`, whose
    written value does not exempt it, and whose key is not."""
    out = []
    for key, trigger, exempt in AUTHORED_WITH:
        if not present(user, trigger) or present(user, key):
            continue
        if str(lookup(user, trigger)).lower() in exempt:
            continue
        out.append((key, trigger))
    return out


def inherited(keys, name):
    """The dotted keys no layer of yours mentions. A key listed in AUTHORED_WITH counts only
    when it is unpaired; every other key counts whenever it is absent."""
    user, _ = user_layers(name)
    pairs = dict(unpaired(user))
    paired_keys = {k for k, _, _ in AUTHORED_WITH}
    return [k for k in keys if (k in pairs if k in paired_keys else not present(user, k))]


def misfits(cfg, declared, path, prefix="", under=""):
    """One sentence for each key of `cfg` the defaults do not declare, or whose value has another
    shape than theirs. `path` is the file it came from, `prefix` the schema's name for the block and
    `under` the `files.<fileKey>.` it sits in. Members of a free map are the user's to
    name, and so is anything under a key the defaults leave null."""
    out = []
    for k, v in cfg.items():
        key = prefix + k
        where = f"{under}{key} in {path}"
        if k not in declared:
            if prefix not in FREE_KEY_MAPS:
                out.append(f"{where} is not a key this plugin has — check its spelling against "
                           f"_common/defaults.yaml")
            continue
        default = declared[k]
        if isinstance(default, dict):
            if isinstance(v, dict):
                out += misfits(v, default, path, f"{key}.", under)
            elif v is not None:
                out.append(f"{where} is a group of settings, not {'a list' if isinstance(v, list) else 'one value'} "
                           f"— write them as lines indented under it; _common/defaults.yaml shows them")
            elif f"{key}." not in FREE_KEY_MAPS and key not in NULL_IS_OFF:
                out.append(empty(where))
        elif isinstance(default, list) and v is not None and not isinstance(v, list):
            out.append(f"{where} takes a list — " + (
                "start each item with a dash; _common/defaults.yaml shows the form" if isinstance(v, dict)
                else f"put it in square brackets, {k}: [{quoted(v)}]"))
        elif isinstance(v, dict) and default is not None and not isinstance(default, list):
            out.append(f"{where} takes one value, not lines under it — _common/defaults.yaml shows the form")
    return out


def quoted(v):
    """A value as it has to be written inside square brackets: a plain word as it is, anything with
    a symbol or a space in quotes — `[^x ]` is not a list YAML can read."""
    return v if not isinstance(v, str) or re.fullmatch(r"[\w./-]+", v) else json.dumps(v, ensure_ascii=False)


def empty(where):
    return (f"{where} has nothing under it, which would blank every setting it holds — write one under it, "
            f"or delete the line to keep the defaults")


def file_misfits(files, declared, path):
    """misfits for the `files` block. Only the file key is free: below it the names are the
    schema's, plus `label`."""
    if files is None:
        return []
    if not isinstance(files, dict):
        return [f"files in {path} is a group of settings, one entry per file key — _common/product.example.yaml "
                f"shows the form"]
    below = {k: v for k, v in declared.items() if k != "files"}
    below["label"] = None
    out = []
    for key, own in files.items():
        where = f"files.{key} in {path}"
        if own is None:
            out.append(empty(where))
        elif not isinstance(own, dict):
            out.append(f"{where} is a group of settings — write them as lines indented under it; "
                       f"_common/product.example.yaml shows the form")
        else:
            out += misfits(own, below, path, under=f"files.{key}.")
    return out


LINT_EXCEPTION = ("tag", "node", "reason", "date")


def exception_faults(cfg, path, under=""):
    """What is wrong with the accepted places of a block: where they are written, and a node id or
    date that YAML read as something other than the text that was typed. A node id means something
    in one Figma file only, so a criteria exception is written under that file's key; and
    `node: 12:34` without quotes is read as the number 754, which would match nothing."""
    out = []
    crit = cfg.get("criteria") if isinstance(cfg.get("criteria"), dict) else {}
    if not under and crit.get("exceptions"):
        out.append(f"criteria.exceptions in {path} goes under files.<fileKey>: — a layer's id means something "
                   f"in one Figma file only; _common/product.example.yaml shows the form")
    for key in ("extra_dirs", "observations"):
        if under and key in crit:
            out.append(f"{under}criteria.{key} in {path} is read at the top of the file only — move it out "
                       f"of files:")
    for block in ("criteria", "lint"):
        own = cfg.get(block) if isinstance(cfg.get(block), dict) else {}
        entries = own.get("exceptions") if isinstance(own.get("exceptions"), list) else []
        for n, e in enumerate(entries, 1):
            if under and block == "lint":        # criteria.py says the same of its own entries
                lacks = [k for k in LINT_EXCEPTION if not isinstance(e, dict) or e.get(k) in (None, "")]
                if lacks:
                    out.append(f"{under}lint.exceptions in {path}: entry {n} has no {', '.join(lacks)} — each one "
                               f"is written {{ {', '.join(LINT_EXCEPTION)} }}")
            for field in ("node", "date"):
                if isinstance(e, dict) and e.get(field) is not None and not isinstance(e[field], str):
                    out.append(f"{under}{block}.exceptions in {path}: entry {n} has `{field}` read as "
                               f"{e[field]!r}, not as text — put it in quotes")
    return out


def mistakes(name):
    """Every misfit in the layers above the floor."""
    floor, *layers = candidates(name)
    declared = load(floor)
    out = []
    for path in layers:
        if os.path.exists(path):
            cfg = load(path)
            out += misfits({k: v for k, v in cfg.items() if k != "files"}, declared, path)
            out += file_misfits(cfg.get("files"), declared, path)
            out += exception_faults(cfg, path)
            for key, own in (cfg.get("files") or {}).items() if isinstance(cfg.get("files"), dict) else ():
                if isinstance(own, dict):
                    out += exception_faults(own, path, f"files.{key}.")
    return out


def old_files():
    """Whether an earlier plugin's config is here and no product.yaml is."""
    if any(os.path.exists(p) for p in candidates(DEFAULT_NAME)[1:]):
        return False
    return any(os.path.exists(os.path.expanduser(os.path.join("~/.claude", n))) for n in OLD_NAMES)


def git(root, *args, timeout=5):
    """git, read-only and off the network. None where it cannot answer — not a repository,
    no git on the machine, a command that took too long."""
    try:
        p = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.stdout.strip() if p.returncode == 0 else None


def days(path):
    """Whole days since the file was last written, or None where it is not there."""
    try:
        return int((time.time() - os.path.getmtime(path)) / 86400)
    except OSError:
        return None


def origin_state(name):
    """What this machine can say about where its config came from, as fields.

    A config shared across a team is a copy on every machine, and a copy says nothing about
    its own age — which is how one goes quietly stale while every run on it succeeds. None
    of this asks the config to declare anything: a stamp naming the version a file was
    written for is a claim about the past that nobody updates, and the person who reads the
    warning silences it by editing the stamp. Everything here is read off the filesystem
    instead, so a config written before any of this existed is described just as accurately.

    `root` is set only where the strongest layer resolves into a git work tree — one way to
    share a config, not the only one. Nothing here goes near the network: the count git can
    give is as of the last fetch, so `fetched` travels beside `behind` and a fetch that has
    not run in days is the more useful of the two findings.
    """
    _, used = user_layers(name)
    if not used:
        return {"path": None}
    path = used[-1]
    real = os.path.realpath(path)
    st = {"path": path, "real": real, "linked": real != os.path.abspath(path),
          "edited": days(real), "root": None, "dirty": False, "behind": None, "fetched": None}
    root = git(os.path.dirname(real), "rev-parse", "--show-toplevel")
    if not root:
        return st
    st["root"] = root
    st["dirty"] = bool(git(root, "status", "--porcelain", "--", real))
    behind = git(root, "rev-list", "--count", "HEAD..@{u}")
    if behind is None:
        return st                      # no upstream — nothing for it to be behind
    st["behind"] = int(behind or 0)
    gitdir = git(root, "rev-parse", "--absolute-git-dir")
    st["fetched"] = days(os.path.join(gitdir, "FETCH_HEAD")) if gitdir else None
    return st


def origin(name):
    """origin_state as sentences, deepest rung last. A team that shares nothing stops at the
    first line, and the rungs below it simply do not apply."""
    st = origin_state(name)
    if not st.get("path"):
        return [f"no {name} of your own — every value came from the plugin's defaults"]
    seen = f"last edited {st['edited']}d ago" if st["edited"] is not None else "never read"
    out = [f"{st['path']} → {st['real']}, {seen}" if st["linked"]
           else f"{st['path']} — its own file, {seen}"]
    if not st["root"]:
        return out
    out.append(f"kept in git at {st['root']}")
    if st["dirty"]:
        out.append("edited here and not committed — this change is on this machine only")
    if st["behind"] is None:
        out.append("no upstream branch — there is nothing for it to be behind")
        return out
    f = st["fetched"]
    when = "not fetched since it was cloned" if f is None else f"fetched {f}d ago"
    out.append(f"{st['behind']} commit(s) behind upstream, {when} — "
               f"`git -C {st['root']} pull --ff-only`" if st["behind"]
               else f"level with upstream, {when}")
    if f is not None and f > 1:
        out.append("git knows only what that fetch told it, so the count above is a floor")
    return out


def take(argv, flag):
    """The value after a flag, removed from argv. None where the flag is absent."""
    if flag not in argv:
        return None
    i = argv.index(flag)
    if i + 1 >= len(argv):
        sys.exit(f"{flag} needs a value after it")
    val = argv[i + 1]
    del argv[i:i + 2]
    return val


def main():
    argv = sys.argv[1:]
    as_js = "--js" in argv
    where = "--where" in argv
    show_origin = "--origin" in argv
    name = take(argv, "--name") or DEFAULT_NAME
    need = [k.strip() for k in (take(argv, "--need") or "").split(",") if k.strip()]
    owned = [k.strip() for k in (take(argv, "--authored") or "").split(",") if k.strip()]
    args = [a for a in argv if not a.startswith("--")]
    wrong = mistakes(name)
    if wrong:
        refuse(wrong)
    cfg, src = resolve(args[0] if args else None, name)
    if old_files():
        print(f"{' and '.join(OLD_NAMES)} are no longer read — copy what you still need into "
              f"{DEFAULT_NAME} (see product.example.yaml)", file=sys.stderr)
    gaps = unmet(cfg, need)
    if gaps:
        for k in gaps:
            print(f"{k} is not set in {name} — this cannot run without it. Write it there; _common/product.example.yaml shows the form", file=sys.stderr)
        sys.exit(2)
    borrowed = inherited(owned, name)
    if borrowed:
        user = user_layers(name)[0]
        trigger_of = dict(unpaired(user))
        for k in borrowed:
            if k in trigger_of:
                t = trigger_of[k]
                why = AUTHORED_WHY.get((k, t), AUTHORED_RULE).format(key=k, trigger=t, value=lookup(user, t))
                print(f"{k} is not set in {name}, while {t} is — {why}. Write {k} beside {t} "
                      f"— the schema and what each value governs are in _common/defaults.yaml "
                      f"— and run again.", file=sys.stderr)
                continue
            print(f"{k} is not set in {name} — the value in play came from the plugin's own "
                  f"defaults, which nobody on your team chose. Writing on one puts a shape into "
                  f"your tracker that no one decided on. Set it — the schema and what each value "
                  f"governs are in _common/defaults.yaml — and run again.", file=sys.stderr)
        print("", file=sys.stderr)
        for line in origin(name):
            print(f"  {line}", file=sys.stderr)
        sys.exit(3)
    if show_origin:
        for line in origin(name):
            print(line)
    elif where:
        print(src)
    elif as_js:
        print("const CFG = " + json.dumps(cfg, ensure_ascii=False) + ";")
    else:
        print(json.dumps(cfg, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
