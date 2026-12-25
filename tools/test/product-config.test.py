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
