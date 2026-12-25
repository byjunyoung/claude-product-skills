#!/usr/bin/env python3
"""Fixtures for product's resolve-config.py — defaults alone, the product.yaml layers, the
unknown-key exit and the notice about the old config files.

    python3 tools/test/product-config.test.py

HOME is pointed at a temp dir, so the machine's own ~/.claude config cannot leak into a fixture.
Moving HOME also moves python's user site-packages, so the real user base is pinned back with
PYTHONUSERBASE. GIT_* is dropped because a resolver run can call git.
"""
import json, os, re, site, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugins" / "product" / "_common" / "scripts" / "lib" / "resolve-config.py"

failures = []


def run(cwd, home, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(HOME=str(home), PYTHONUSERBASE=site.getuserbase())
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          cwd=cwd, env=env, capture_output=True, text=True)


def parse(r):
    """The JSON on stdout, or an empty skeleton with the reason printed."""
    try:
        return json.loads(r.stdout)
    except ValueError:
        print("      no JSON on stdout — stderr: " + r.stderr.strip())
        return {"naming": {}, "meta": {}}


def write(path, text):
    path.write_text(text, encoding="utf-8")


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


# the list of free-key maps is written twice, since an install has no tools/ — read as text, the two must agree
free_maps = [re.findall(r'"([^"]+)"', re.search(r"^FREE_KEY_MAPS = \((.*?)^\)", f.read_text(encoding="utf-8"), re.M | re.S).group(1))
             for f in (SCRIPT, REPO / "tools" / "verify.py")]
check("FREE_KEY_MAPS is the same in the resolver and verify.py", free_maps[0] == free_maps[1] != [], str(free_maps))

with tempfile.TemporaryDirectory() as tmp:
    home, cwd = Path(tmp) / "home", Path(tmp) / "proj"
    (home / ".claude").mkdir(parents=True)
    cwd.mkdir()

    # the key these fixtures override, and what the shipped defaults.yaml says for it
    FLOOR = " --> "

    # no override anywhere → the floor's value, not null, not an error
    r = run(cwd, home); cfg = parse(r)
    check("no override: defaults resolve", r.returncode == 0 and cfg["naming"].get("arrow_delimiter") == FLOOR, r.stderr)
    check("no override, no old files: nothing on stderr", r.stderr == "", r.stderr)

    # ~/.claude/product.yaml covers the floor; ./product.yaml covers that
    write(home / ".claude" / "product.yaml", 'naming: { arrow_delimiter: "/" }\n')
    check("home layer wins over defaults", parse(run(cwd, home))["naming"].get("arrow_delimiter") == "/")
    write(cwd / "product.yaml", 'naming: { arrow_delimiter: "_" }\n')
    check("project layer wins over home", parse(run(cwd, home))["naming"].get("arrow_delimiter") == "_")

    # the layers used, floor first; --where names the strongest of them
    layers = [Path(p) for p in parse(run(cwd, home))["meta"].get("layers", [])]
    check("three layers in order",
          [p.name for p in layers] == ["defaults.yaml", "product.yaml", "product.yaml"]
          and [p.parent.name for p in layers] == ["_common", ".claude", "proj"], str(layers))
    out = run(cwd, home, "--where").stdout.strip()
    check("--where names the strongest layer", bool(layers) and out == str(layers[-1]), out)

    # a mistyped key is named, with the file it sits in
    write(cwd / "product.yaml", 'naming: { arow_delimiter: "_" }\n')
    r = run(cwd, home)
    check("unknown key: exit 4 naming it",
          r.returncode == 4 and "naming.arow_delimiter" in r.stderr and "product.yaml" in r.stderr
          and r.stdout == "", f"rc={r.returncode} {r.stderr}")

    # also in the home layer, when the project layer is clean
    write(cwd / "product.yaml", 'naming: { arrow_delimiter: "_" }\n')
    write(home / ".claude" / "product.yaml", 'nonsense: 1\n')
    r = run(cwd, home)
    check("unknown key in the home layer: exit 4", r.returncode == 4 and "nonsense" in r.stderr, r.stderr)
    write(home / ".claude" / "product.yaml", 'naming: { arrow_delimiter: "/" }\n')

    # members under a key the defaults leave null are not unknown
    write(cwd / "product.yaml", 'component_audit: { body_offset: { left: 1 } }\n')
    r = run(cwd, home)
    check("member under a null default accepted", r.returncode == 0, r.stderr)

    # a key under a free map is not unknown
    write(cwd / "product.yaml", 'files: { AbC123: { naming: { arrow_delimiter: "." } } }\n')
    r = run(cwd, home)
    check("free-key map member accepted", r.returncode == 0, r.stderr)
    check("files.<fileKey> override applies",
          parse(run(cwd, home, "AbC123"))["naming"].get("arrow_delimiter") == ".")

    # a criterion's grade is named by its id
    write(cwd / "product.yaml", "criteria: { severity: { some-id: blocking } }\n")
    r = run(cwd, home)
    check("criteria.severity.<id> accepted", r.returncode == 0, r.stderr)

    # the messages that point at the schema point at defaults.yaml
    bare = Path(tmp) / "bare"
    (bare / ".claude").mkdir(parents=True)
    r = run(bare, bare, "--authored", "naming.arrow_delimiter")
    check("--authored names defaults.yaml", r.returncode == 3 and "_common/defaults.yaml" in r.stderr, r.stderr)

    # broken YAML names the file
    write(cwd / "product.yaml", 'naming: { arrow_delimiter: "\n')
    r = run(cwd, home)
    check("broken yaml: non-zero, names the file",
          r.returncode != 0 and "product.yaml" in r.stderr and "Traceback" not in r.stderr, r.stderr)

    # what a person can write wrong is refused in one line that names the file and the key
    def refused(label, text, *says, args=(), lines=1):
        write(cwd / "product.yaml", text)
        r = run(cwd, home, *args)
        check(label, r.returncode == 4 and r.stdout == "" and "Traceback" not in r.stderr
              and len(r.stderr.splitlines()) == lines and all(s in r.stderr for s in (str(cwd / "product.yaml"), *says)),
              f"rc={r.returncode} {r.stderr}")

    def accepted(label, text, holds=lambda cfg: True, args=()):
        write(cwd / "product.yaml", text)
        r = run(cwd, home, *args)
        check(label, r.returncode == 0 and holds(parse(r)), f"rc={r.returncode} {r.stderr}")

    # a repeated block: YAML keeps the last one and drops the first without a word
    refused("a repeated block is refused, naming key and line",
            "task:\n  policy: { doc: a }\nlog:\n  enabled: true\ntask:\n  design_heading: b\n", "task ", "line 5")
    refused("a repeated key inside a block is named by its path",
            "naming:\n  arrow_delimiter: a\n  arrow_delimiter: b\n", "naming.arrow_delimiter", "line 3")
    refused("off written bare and quoted is the same key twice",
            "criteria:\n  off: []\n  'off': []\n", "criteria.off", "line 3")
    accepted("the same name in two blocks is not a repeat",
             "section_style: { fill: '#111111' }\nplaceholder_style: { fill: '#222222' }\n")
    accepted("a key that overrides a merged-in block is not a repeat",
             "section_style: &s { fill: '#111111', stroke_weight: 2 }\nplaceholder_style: { <<: *s, fill: '#222222' }\n",
             lambda c: c["placeholder_style"]["fill"] == "#222222" and c["placeholder_style"]["stroke_weight"] == 2)

    # below a file key the names are the schema's
    refused("a typo under files.<fileKey> is refused",
            "files: { AbC: { nameing: { frame: x }, pages: { cannonical: null } } }\n",
            "files.AbC.nameing", "files.AbC.pages.cannonical", lines=2)
    refused("files inside a file's entry is refused", "files: { AbC: { files: { D: { label: x } } } }\n", "files.AbC.files")
    accepted("label, a free map and a null default are fine under a file key",
             "files: { AbC: { label: Store, task: { status_map: { Ready: Next } }, pages: { canonical: { match: name } } } }\n",
             lambda c: c["meta"]["file_label"] == "Store" and c["pages"]["canonical"] == {"match": "name"}, args=("AbC",))
    accepted("a file key made of digits is found",
             "files: { 123: { label: Store } }\n", lambda c: c["meta"]["file_label"] == "Store", args=("123",))

    # a value of the wrong shape
    for label, text in (("a list", "- naming\n"), ("an empty list", "[]\n"), ("plain text", "naming\n")):
        refused(f"{label} as the whole file", text)
    refused("a file key with nothing under it", "files: { AbC: }\n", "files.AbC", args=("AbC",))
    refused("a word where files go", "files: AbC\n", "files ", args=("AbC",))
    for label, text, key in (("a list for criteria", "criteria: [x]\n", "criteria "),
                             ("a list for severity", "criteria: { severity: [x] }\n", "criteria.severity"),
                             ("a word for severity", "criteria: { severity: blocking }\n", "criteria.severity"),
                             ("off without brackets", "criteria: { off: short-placeholder }\n", "[short-placeholder]"),
                             ("extra_dirs without brackets", "criteria: { extra_dirs: mine }\n", "[mine]"),
                             ("a map where a list goes", "naming: { states: { a: b } }\n", "naming.states"),
                             ("a map where one value goes", "naming: { frame: { a: b } }\n", "naming.frame"),
                             ("a number for a whole block", "layout: 100\n", "layout "),
                             ("a block whose lines are still commented out", "naming:\n#  frame: x\n", "naming "),
                             ("the same one level down", "prd:\n  structure:\n#    cases: []\n", "prd.structure"),
                             ("the same under a file key", "files: { AbC: { layout: 100 } }\n", "files.AbC.layout")):
        refused(label, text, key)
    accepted("an unquoted date is the text that was typed",
             "meta: { profile: 2026-01-01 }\nlint: { exceptions: [ { tag: x, date: 2026-13-45 } ] }\n",
             lambda c: c["meta"]["profile"] == "2026-01-01" and c["lint"]["exceptions"][0]["date"] == "2026-13-45")
    accepted("a date as a name is text too", "task: { assignee_map: { 2026-01-01: a } }\n",
             lambda c: c["task"]["assignee_map"] == {"2026-01-01": "a"})

    # null is an answer where a comment says so: a list, one value, a map the user names, three blocks
    for key in ("naming: { states: null }", "naming: { frame_pattern: null }", "files: null",
                "task: { required_fields: null }", "task: { label_map: null }", "criteria: { severity: null }",
                "placeholder_style: { font: null }", "qa: { baseline: { prd: null, tasks: null } }"):
        accepted(f"null accepted — {key}", key + "\n")
    accepted("an empty file is no settings", "# nothing yet\n")

    # a missing PyYAML is one sentence. The advice does not name a .json, which nothing reads
    fake = Path(tmp) / "fake"
    fake.mkdir()
    write(fake / "yaml.py", "raise ImportError\n")
    r = subprocess.run([sys.executable, str(SCRIPT)], cwd=cwd, capture_output=True, text=True,
                       env={**os.environ, "HOME": str(home), "PYTHONPATH": str(fake)})
    check("no PyYAML: one line, no .json advice", r.returncode == 1 and "pip3 install pyyaml" in r.stderr
          and ".json" not in r.stderr and len(r.stderr.splitlines()) == 1, r.stderr)

    # step 2: what review reads
    write(cwd / "product.yaml", "naming: { required_states: { modal: [Default] } }\n")
    r = run(cwd, home); check("a new screen type is accepted", r.returncode == 0, r.stderr)
    write(cwd / "product.yaml",
          "files: { AbC: { lint: { exceptions: [ { tag: '[clip]', node: 12:34, reason: r, date: '2026-12-25' } ] } } }\n")
    r = run(cwd, home, "AbC")
    check("unquoted node in a rules exception is refused", r.returncode == 4 and "quotes" in r.stderr, r.stderr)
    LINT = "files: { AbC: { lint: { exceptions: [ %s ] } } }\n"
    write(cwd / "product.yaml", LINT % "{ tag: '[clip]', node: '12:34', reason: r, date: '2026-12-25' }")
    r = run(cwd, home, "AbC"); check("a whole rules exception is accepted", r.returncode == 0, r.stderr)
    for entry, says in (("{ tag: '[clip]', node: '12:34', date: '2026-12-25' }", "reason"),
                        ("{ tag: '[clip]', node: '12:34', reason: r }", "date"),
                        ("{ node: '12:34', reason: r, date: '2026-12-25' }", "tag"), ("'12:34'", "tag, node, reason, date")):
        write(cwd / "product.yaml", LINT % entry)
        r = run(cwd, home, "AbC")
        check(f"a rules exception written as {entry[:44]} is refused, naming what it lacks", r.returncode == 4 and says in r.stderr, r.stderr)
    write(cwd / "product.yaml", "files: { AbC: { criteria: { observations: ./x.md } } }\n")
    r = run(cwd, home, "AbC")
    check("observations under a file is refused", r.returncode == 4 and "observations" in r.stderr, r.stderr)
    write(cwd / "product.yaml", "pages: { strict: '^x ' }\n")
    r = run(cwd, home); check("list advice quotes the value", '["^x "]' in r.stderr, r.stderr)

    # old files present, no product.yaml → one line, still resolves
    (cwd / "product.yaml").unlink(); (home / ".claude" / "product.yaml").unlink()
    for old in ("figma-conventions.yaml", "pm-conventions.yaml"):
        write(home / ".claude" / old, "naming: { arrow_delimiter: '+' }\n")
        r = run(cwd, home)
        check(f"{old} is not read, and says so",
              r.returncode == 0 and parse(r)["naming"].get("arrow_delimiter") == FLOOR
              and r.stderr == "figma-conventions.yaml and pm-conventions.yaml are no longer read — "
                              "copy what you still need into product.yaml (see product.example.yaml)\n", r.stderr)
        write(cwd / "product.yaml", 'naming: { arrow_delimiter: "_" }\n')
        check(f"{old} beside a product.yaml: no line", run(cwd, home).stderr == "")
        (cwd / "product.yaml").unlink(); (home / ".claude" / old).unlink()

print()
print("FAIL — " + ", ".join(failures) if failures else "PASS")
sys.exit(1 if failures else 0)
