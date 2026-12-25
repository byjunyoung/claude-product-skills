#!/usr/bin/env python3
"""Fixtures for product's criteria.py — the shipped criteria, a team's changes to them, and the
faults --check names.

    python3 tools/test/criteria.test.py

HOME is a temp dir and PYTHONUSERBASE is pinned, as in product-config.test.py.
"""
import json, os, shutil, site, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LIB = REPO / "plugins" / "product" / "_common" / "scripts" / "lib"
SCRIPT = LIB / "criteria.py"

GOOD = """---
id: ID
tier: 1
applies: a form
severity: warning
source: team decision, 2026-01
---

## Rule

Every form says what it is for.

## Look at

The title of the form.

## Why

제목이 없으면 무엇을 입력하는 화면인지 알 수 없다.
"""

failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


with tempfile.TemporaryDirectory() as tmp:
    home, cwd = Path(tmp) / "home", Path(tmp) / "proj"
    (home / ".claude").mkdir(parents=True)
    cwd.mkdir()

    def proc(*args):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(HOME=str(home), PYTHONUSERBASE=site.getuserbase())
        return subprocess.run([sys.executable, str(SCRIPT), *args],
                              cwd=cwd, env=env, capture_output=True, text=True)

    def run(*args):
        r = proc(*args)
        try:
            return json.loads(r.stdout)
        except ValueError:
            print("      no JSON on stdout — stderr: " + r.stderr.strip())
            return {"criteria": [], "exceptions": [{}]}

    # what ships
    out = run(); ids = [c["id"] for c in out["criteria"]]
    check("nineteen without a locale", len(ids) == 19 and "ko-punctuation" not in ids, ids)
    check("twenty with --locale ko", len(run("--locale", "ko")["criteria"]) == 20)
    check("another locale brings no Korean rule", len(run("--locale", "ja")["criteria"]) == 19)
    check("every criterion carries all seven fields besides id",
          all(c[k] for c in out["criteria"]
              for k in ("tier", "rule", "applies", "look_at", "why", "source", "severity")))
    check("everything ships at warning", {c["severity"] for c in out["criteria"]} == {"warning"})
    order = [(c["tier"], c["id"]) for c in out["criteria"]]
    check("sorted by tier then id", order and order == sorted(order), order)
    r = proc("--check")
    check("shipped files pass --check, silently", (r.returncode, r.stdout, r.stderr) == (0, "", ""), r.stdout + r.stderr)

    # a team's changes
    write(cwd / "product.yaml", "criteria: { off: [label-collision] }\n")
    check("off removes exactly that one",
          set(ids) - {c["id"] for c in run()["criteria"]} == {"label-collision"})

    # YAML reads a bare `off:` as a boolean; quoted or not, it is the same key
    write(cwd / "product.yaml", "criteria: { 'off': [label-collision] }\n")
    check("a quoted off is the same key", len(run()["criteria"]) == 18)

    write(cwd / "product.yaml", "criteria: { off: [ko-punctuation] }\n")
    check("a locale rule can be off in a run without that locale", len(run()["criteria"]) == 19)
    check("and is off in a run with it", len(run("--locale", "ko")["criteria"]) == 19)

    write(cwd / "product.yaml", "criteria: { severity: { state-has-an-exit: blocking } }\n")
    check("a team may raise a grade",
          {c["id"]: c["severity"] for c in run()["criteria"]}.get("state-has-an-exit") == "blocking")

    write(cwd / "product.yaml", "criteria: { severity: { state-has-an-exit: blocker } }\n")
    r = proc(); check("a grade that does not exist is not used", r.returncode == 2 and "blocker" in r.stderr, r.stderr)

    EXC = "files: { AbC: { criteria: { exceptions: [ %s ] } } }\n"
    for where in ("criteria: { off: [no-such-id] }", "criteria: { severity: { no-such-id: warning } }",
                  EXC % "{ id: no-such-id, node: '1:2', reason: x, date: '2026-12-25' }"):
        write(cwd / "product.yaml", where + "\n")
        r = proc("AbC")
        check(f"unknown id in {where[:30]}: exit 2 naming it",
              r.returncode == 2 and "no-such-id" in r.stderr and r.stdout == "", r.stderr)

    write(cwd / "product.yaml", "criteria: { of: [label-collision] }\n")
    r = proc()
    check("a config the resolver refuses is refused here", r.returncode == 4 and "criteria.of" in r.stderr, r.stderr)

    # an accepted place belongs to one Figma file, so it is written under that file's key
    write(cwd / "product.yaml", EXC % "{ id: grid-before-fill, node: '1:2', reason: 'on purpose', date: '2026-12-25' }")
    check("per-file exception is returned for that file", run("AbC")["exceptions"][0].get("node") == "1:2")
    check("and not for another file", run("XyZ")["exceptions"] == [])
    check("nor with no file named", run()["exceptions"] == [])
    write(cwd / "product.yaml",
          "criteria: { exceptions: [ { id: grid-before-fill, node: '1:2', reason: r, date: '2026-12-25' } ] }\n")
    r = proc()
    check("top-level exception is refused, saying where it goes",
          r.returncode == 4 and "files.<fileKey>" in r.stderr and len(r.stderr.splitlines()) == 1, r.stderr)
    write(cwd / "product.yaml", EXC % "{ id: grid-before-fill, node: 12:34, reason: r, date: '2026-12-25' }")
    r = proc("AbC")
    check("unquoted node id is refused", r.returncode == 4 and "quotes" in r.stderr and "Traceback" not in r.stderr, r.stderr)
    write(cwd / "product.yaml", EXC % "way-out")
    r = proc("AbC")
    check("an exception that is only a rule's name is refused", r.returncode == 2 and "id, node, reason, date" in r.stderr
          and len(r.stderr.splitlines()) == 1, r.stderr)
    for missing in ("reason", "date", "node"):
        entry = {"id": "grid-before-fill", "node": "'1:2'", "reason": "r", "date": "'2026-12-25'"}
        del entry[missing]
        write(cwd / "product.yaml", EXC % ("{ " + ", ".join(f"{k}: {v}" for k, v in entry.items()) + " }"))
        r = proc("AbC")
        check(f"an exception without a {missing} is refused", r.returncode == 2 and missing in r.stderr, r.stderr)
    write(cwd / "product.yaml", "files: { AbC: { criteria: { off: [way-out] } } }\n")
    check("per-file off applies to that file only",
          "way-out" not in [c["id"] for c in run("AbC")["criteria"]] and "way-out" in [c["id"] for c in run()["criteria"]])
    write(cwd / "product.yaml", "files: { AbC: { criteria: { extra_dirs: [mine] } } }\n")
    r = proc("AbC")
    check("extra_dirs under a file is refused", r.returncode == 4 and "extra_dirs" in r.stderr, r.stderr)
    (cwd / "product.yaml").unlink()
    check("ko-KR loads the Korean pack", "ko-punctuation" in [c["id"] for c in run("--locale", "ko-KR")["criteria"]])

    # a team's own criteria
    write(cwd / "mine" / "team-rule.md", GOOD.replace("ID", "team-rule"))
    write(cwd / "mine" / "README.md", "# Ours\n")
    write(cwd / "product.yaml", "criteria: { extra_dirs: [mine] }\n")
    mine = [c for c in run()["criteria"] if c["id"] == "team-rule"]
    check("a team's own criterion loads", len(mine) == 1 and mine[0]["why"].startswith("제목이 없으면"), mine)

    # the folder is found from the file that names it
    (cwd / "product.yaml").unlink()
    write(home / ".claude" / "product.yaml", "criteria: { extra_dirs: [ours] }\n")
    write(home / ".claude" / "ours" / "home-rule.md", GOOD.replace("ID", "home-rule"))
    check("a folder named in the home layer is read beside it", "home-rule" in [c["id"] for c in run()["criteria"]])
    write(cwd / "product.yaml", "criteria: { extra_dirs: [mine] }\n")
    got = [c["id"] for c in run()["criteria"]]
    check("both layers name one: the project's is read", "team-rule" in got and "home-rule" not in got)
    (home / ".claude" / "product.yaml").unlink()

    write(cwd / "product.yaml", "criteria: { extra_dirs: [mine, nowhere] }\n")
    r = proc("--check"); check("a folder that is not there is a fault", r.returncode == 1 and "nowhere" in r.stdout)
    write(cwd / "product.yaml", "criteria: { extra_dirs: [mine] }\n")

    # faults
    write(cwd / "mine" / "empty-state-group.md", GOOD.replace("ID", "empty-state-group"))
    r = proc("--check"); check("duplicate id is a fault", r.returncode == 1 and "empty-state-group" in r.stdout)

    write(cwd / "mine" / "empty-state-group.md", "---\nid: [broken\n---\n")
    r = proc("--check")
    check("broken frontmatter names the file",
          r.returncode == 1 and "mine/empty-state-group.md" in r.stdout and "Traceback" not in r.stdout + r.stderr)
    r = proc()
    check("without --check a broken file still stops the run",
          r.returncode == 1 and "mine/empty-state-group.md" in r.stderr and r.stdout == "")

    check("and says where and why", "line 2: " in r.stderr and "expected" in r.stderr, r.stderr)

    # each fault on its own line, all in one run
    write(cwd / "mine" / "no-field.md", GOOD.replace("ID", "no-field").replace("applies: a form\n", ""))
    write(cwd / "mine" / "no-section.md", GOOD.replace("ID", "no-section").replace("## Look at", "## Look"))
    write(cwd / "mine" / "other-name.md", GOOD.replace("ID", "some-name"))
    write(cwd / "mine" / "no-locale.md", GOOD.replace("ID", "no-locale").replace("tier: 1", "tier: locale"))
    write(cwd / "mine" / "unread.md", GOOD.replace("ID", "unread").replace("2026-01", "2026-01 (*to confirm*)"))
    r = proc("--check"); lines = r.stdout.splitlines()
    for name, says in (("empty-state-group", "frontmatter"), ("no-field", "applies"), ("no-section", "Look at"),
                       ("other-name", "some-name"), ("no-locale", "locale"), ("unread", "to confirm")):
        hit = [l for l in lines if f"mine/{name}.md" in l]
        check(f"--check names {name}.md once, with the reason", len(hit) == 1 and says in hit[0], r.stdout)
    check("and nothing else", r.returncode == 1 and len(lines) == 6, r.stdout)

    # YAML turns an unquoted date, or a bare `no`, into something that is not text
    for f in (cwd / "mine").glob("*.md"):
        f.unlink()
    for field, old, new in (("applies", "applies: a form", "applies: 2026-01-01"),
                            ("source", "source: team decision, 2026-01", "source: 2026-01-01"),
                            ("locale", "tier: 1", "tier: locale\nlocale: no")):
        write(cwd / "mine" / "not-text.md", GOOD.replace("ID", "not-text").replace(old, new))
        r = proc("--check"); lines = r.stdout.splitlines()
        check(f"{field} that is not text is one fault, naming file and field",
              r.returncode == 1 and len(lines) == 1 and "mine/not-text.md" in lines[0] and f"`{field}`" in lines[0],
              r.stdout + r.stderr)
        r = proc()
        check(f"{field} that is not text stops a normal run without a traceback",
              r.returncode == 1 and "mine/not-text.md" in r.stderr and "Traceback" not in r.stderr, r.stderr)

    # a file saved with a byte-order mark reads like any other
    write(cwd / "mine" / "not-text.md", "\ufeff" + GOOD.replace("ID", "not-text"))
    r = proc("--check"); check("a byte-order mark does not break the frontmatter", r.returncode == 0, r.stdout + r.stderr)

    # a wrong shape is one sentence from the lookup, and a wrong item inside a list is one here
    for text, says, code in (("criteria: [x]", "criteria ", 4), ("criteria: { severity: [x] }", "criteria.severity", 4),
                             ("criteria: { off: short-placeholder }", "criteria.off", 4),
                             ("criteria: { extra_dirs: mine }", "criteria.extra_dirs", 4),
                             ("criteria: { off: [[label-collision]] }", "criteria.off", 2),
                             ("criteria: { extra_dirs: [5] }", "criteria.extra_dirs", 1),
                             ("files: { AbC: { criteria: { exceptions: [ { id: [x] } ] } } }", "criteria.exceptions", 2)):
        write(cwd / "product.yaml", text + "\n")
        r = proc("AbC")
        check(f"{text}: one line, no traceback", r.returncode == code and says in r.stderr
              and len(r.stderr.splitlines()) == 1 and r.stdout == "", f"rc={r.returncode} {r.stderr}")
    write(cwd / "product.yaml", "criteria: { extra_dirs: [mine] }\nmeta: { profile: 2026-13-45 }\n")
    r = proc(); check("a date that does not exist, elsewhere in the file, does not stop it", r.returncode == 0, r.stderr)

    # what the lookup says on a run that works is passed on
    (cwd / "product.yaml").unlink()
    write(home / ".claude" / "pm-conventions.yaml", "log: {}\n")
    r = proc(); check("the old-files line is seen", r.returncode == 0 and "no longer read" in r.stderr, r.stderr)
    (home / ".claude" / "pm-conventions.yaml").unlink()

    # a missing PyYAML is one sentence
    write(Path(tmp) / "fake" / "yaml.py", "raise ImportError\n")
    r = subprocess.run([sys.executable, str(SCRIPT)], cwd=cwd, capture_output=True, text=True,
                       env={**os.environ, "HOME": str(home), "PYTHONPATH": str(Path(tmp) / "fake")})
    check("no PyYAML: one line", r.returncode == 1 and "pip3 install pyyaml" in r.stderr
          and len(r.stderr.splitlines()) == 1, r.stderr)
    write(cwd / "product.yaml", "criteria: { extra_dirs: [mine] }\n")

    # a team may ship its own rule blocking; only the plugin's own files are held to warning
    for f in (cwd / "mine").glob("*.md"):
        f.unlink()
    write(cwd / "mine" / "team-rule.md", GOOD.replace("ID", "team-rule").replace("severity: warning", "severity: blocking"))
    check("a team's own file may be blocking", proc("--check").returncode == 0)

    # the same rule for the plugin's own files, on a copy of the plugin with one grade changed
    copy = Path(tmp) / "product"
    shutil.copytree(REPO / "plugins" / "product", copy)
    f = copy / "criteria" / "tier2" / "way-out.md"
    if f.exists():
        write(f, f.read_text(encoding="utf-8").replace("severity: warning", "severity: blocking"))
    (cwd / "product.yaml").unlink()
    SCRIPT = copy / "_common" / "scripts" / "lib" / "criteria.py"
    r = proc("--check")
    check("a shipped file above warning is a fault", r.returncode == 1 and "way-out.md" in r.stdout, r.stdout + r.stderr)

print()
print("FAIL — " + ", ".join(failures) if failures else "PASS")
sys.exit(1 if failures else 0)
