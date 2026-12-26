#!/usr/bin/env python3
"""Fixtures for product's methods.py — the shipped pool, a team's changes to it, and the faults
--check names.

    python3 tools/test/methods.test.py

HOME is a temp dir and PYTHONUSERBASE is pinned, as in criteria.test.py.
"""
import json, os, site, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugins" / "product" / "_common" / "scripts" / "lib" / "methods.py"

GOOD = """---
id: ID
group: discover
shows: does
tells: why
phase: [discover]
meets_users: true
run_by: person
source: "https://example.com/method"
---

## Answers

- What do people do first?

## Cannot answer

- How many people do it.

## Needs

- A place to stand.

## How it goes

1. Go there.

## Goes wrong when

- Nobody goes.

## Leaves behind

- Notes.
"""

failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


with tempfile.TemporaryDirectory() as tmp:
    home, cwd = Path(tmp) / "home", Path(tmp) / "proj"
    (home / ".claude").mkdir(parents=True)
    (cwd / "ours").mkdir(parents=True)
    mine, settings = cwd / "ours" / "shadowing.md", cwd / "product.yaml"

    def proc(*args):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(HOME=str(home), PYTHONUSERBASE=site.getuserbase())
        return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd, env=env, capture_output=True, text=True)

    def ids():
        r = proc()
        return [m["id"] for m in json.loads(r.stdout)["methods"]] if r.returncode == 0 else [r.stderr]

    # what ships, with no settings
    r = proc()
    pool = json.loads(r.stdout)["methods"] if r.returncode == 0 else []
    shipped = [m["id"] for m in pool]
    check("runs with no settings", r.returncode == 0, r.stderr)
    want = {"interview", "field-observation", "contextual-inquiry", "diary-study", "stakeholder-interview", "desk-research",
            "past-research", "participatory-design", "focus-group", "concept-test", "desirability-study", "competitive-analysis",
            "task-analysis", "card-sorting", "tree-test", "usability-test", "unmoderated-test", "expert-review",
            "accessibility-evaluation", "eye-tracking", "survey", "log-analysis", "ab-test", "benchmark", "feedback-analysis",
            "field-trial", "wizard-of-oz"}
    check("every method of the design is there, and no other", set(shipped) == want, want ^ set(shipped))
    check("only a method that meets nobody is Claude's to carry out",
          all(not m["meets_users"] for m in pool if m["run_by"] == "claude"))
    check("each says what it is good for, what it cannot answer, and where its file is",
          pool and all(m["good_for"] and m["cannot"] and Path(m["file"]).is_file() for m in pool))
    check("the pool has a method that shows and one that tells",
          {"does", "says"} <= {m["shows"] for m in pool})
    r = proc("--check")
    check("shipped files pass --check, silently", (r.returncode, r.stdout, r.stderr) == (0, "", ""), r.stdout + r.stderr)

    # a team's changes
    settings.write_text("research: { methods: { off: [survey] } }\n")
    check("off removes exactly that one", set(shipped) - set(ids()) == {"survey"}, ids())
    settings.write_text("research: { methods: { off: [no-such-method] } }\n")
    r = proc()
    check("an unknown id is exit 2, named", r.returncode == 2 and "no-such-method" in r.stderr, r.stderr)
    settings.write_text("research: { methods: { extra_dirs: [ours] } }\n")
    mine.write_text(GOOD.replace("ID", "shadowing"))
    check("a team's own method joins the pool", set(ids()) - set(shipped) == {"shadowing"}, ids())
    settings.write_text("research: { methods: { extra_dirs: [nowhere] } }\n")
    r = proc()
    check("a folder that is not there is named, by its setting",
          r.returncode == 1 and "nowhere" in r.stderr and "research.methods.extra_dirs" in r.stderr, r.stderr)
    settings.write_text("research: { methods: { extra_dirs: [ours] } }\n")
    settings.with_name("elsewhere").mkdir()

    # faults
    def fault(label, text, *words, path=mine):
        path.write_text(text)
        r = proc("--check")
        check(label, r.returncode == 1 and all(w in r.stdout for w in words) and "Traceback" not in r.stderr,
              r.stdout + r.stderr)
        path.unlink()

    ok = GOOD.replace("ID", "shadowing")
    for key, bad in (("shows", "feels"), ("tells", "maybe"), ("run_by", "robot"), ("group", "misc"),
                     ("meets_users", "sometimes"), ("phase", "[later]")):
        line = next(l for l in ok.splitlines() if l.startswith(key + ":"))
        fault(f"a {key} that does not exist is named", ok.replace(line, f"{key}: {bad}"), key, "shadowing.md")
    fault("a phase that is not a list is named", ok.replace("[discover]", "discover"), "phase")
    fault("a missing section is named", ok.replace("## Cannot answer", "## Other"), "Cannot answer")
    fault("a number in Needs with no source is named", ok.replace("- A place to stand.", "- 5 people."), "5 people")
    fault("so is one written as a word", ok.replace("- A place to stand.", "- Five people."), "Five people")
    fault("the id of a shipped method is refused", GOOD.replace("ID", "interview"), "already defined",
          path=cwd / "ours" / "interview.md")
    mine.write_text(ok.replace("- A place to stand.", "- 5 people, in a [repeated test](https://example.com)."))
    r = proc("--check")
    check("a number with a source passes", r.returncode == 0, r.stdout)

print()
if failures:
    print(f"{len(failures)} failed — " + ", ".join(failures)); sys.exit(1)
print("methods.py · PASS")
