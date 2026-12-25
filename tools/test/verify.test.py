#!/usr/bin/env python3
"""Fixtures for tools/verify.py — does the checker read every file a skill can live in?
Each case copies the repository, plants one file, and runs the copy's own verify.py.

    python3 tools/test/verify.test.py
"""
import json, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def copy_repo(tmp) -> Path:
    """A throwaway copy of the repository. The machine's own team-strings file is dropped so every
    case starts from the same baseline; a case that needs one writes its own."""
    dst = Path(tmp) / "repo"
    shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns(".git", "node_modules", "node_modules.nosync", ".claude"))
    (dst / "tools" / "team-strings.local.txt").unlink(missing_ok=True)
    return dst


def verify(repo):
    r = subprocess.run([sys.executable, str(repo / "tools" / "verify.py")], cwd=repo, capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout + r.stderr


# Each case waits on its own run of the checker, so the runs go four at a time. The copy and the planting
# happen in order, in this thread; results are read in order at the end.
pool, runs = ThreadPoolExecutor(4), []


def case(label, plant, code, *contains):
    tmp = tempfile.TemporaryDirectory()
    repo = copy_repo(tmp.name)
    plant(repo)
    runs.append((label, code, contains, tmp, pool.submit(verify, repo)))


def settle():
    for label, code, contains, tmp, run in runs:
        rc, out = run.result()
        tmp.cleanup()
        ok = rc == code and all(s in out for s in contains)
        check(label, ok, f"exit {rc}, wanted {code}; missing {[s for s in contains if s not in out]}\n{out[-1500:]}")


def write(repo, rel, text, append=False):
    f = repo / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, "a" if append else "w", encoding="utf-8") as h:
        h.write(text)


case("clean copy passes", lambda r: None, 0)

case("stale reference in a mode file",
     lambda r: write(r, "plugins/pm/skills/prd/notes.md", "see /pm:nonexistent\n"),
     1, "plugins/pm/skills/prd/notes.md → /pm:nonexistent does not exist")

case("cross-plugin stale reference in _common",
     lambda r: write(r, "plugins/pm/_common/trackers/README.md", "\n→ /fig:nonexistent\n", append=True),
     1, "→ /fig:nonexistent does not exist")

case("stale reference in the example config",
     lambda r: write(r, "plugins/fig/_common/conventions.example.yaml", "\n# → /pm:nonexistent\n", append=True),
     1, "→ /pm:nonexistent does not exist")

case("unknown config key in a mode file",
     lambda r: write(r, "plugins/fig/skills/lint/extra.md", "`qa.nonexistent_key`\n"),
     1, "extra.md: `qa.nonexistent_key` is not in the schema")


def plant_team(r):
    write(r, "tools/team-strings.local.txt", "ZZTEAMZZ\n")
    write(r, "plugins/pm/skills/prd/notes.md", "ZZTEAMZZ\n")


case("team string in a mode file", plant_team, 1, "team value 'ZZTEAMZZ'")


def plant_team_criteria(r):
    write(r, "tools/team-strings.local.txt", "ZZTEAMZZ\n")
    write(r, "plugins/product/criteria/tier1/label-collision.md", "\nZZTEAMZZ\n", append=True)


case("team string in a criteria file", plant_team_criteria, 1,
     "[product] plugins/product/criteria/tier1/label-collision.md: team value 'ZZTEAMZZ'")


def plant_scan(rel, line, words):
    """Put `line` in the file, and `words` in the copy's own team-strings list."""
    def plant(r):
        write(r, "tools/team-strings.local.txt", words + "\n")
        write(r, rel, f"\n{line}\n", append=True)
    return plant


# spelled in two halves, since the scan reads this file too
ORDINARY, IDENT = "ZZORDI" + "NARYZZ", "ZZIDEN" + "TIFIERZZ"

for rel, line in (("plugins/product/_common/product.example.yaml", f"## {ORDINARY}"),
                  ("plugins/product/_common/defaults.yaml", f"# {ORDINARY}"),
                  ("plugins/product/_common/scripts/lib/criteria.py", f"# {ORDINARY}"),
                  ("plugins/product/CHANGELOG.md", ORDINARY),
                  ("plugins/product/README.md", ORDINARY)):
    case(f"team string in {rel}", plant_scan(rel, line, ORDINARY), 1,
         f"[product] {rel}: team value '{ORDINARY}'", " 1 violations")


def plant_manifest(r):
    f = r / "plugins/product/.claude-plugin/plugin.json"
    d = json.loads(f.read_text())
    d["homepage"] = f"https://example.com/{ORDINARY}"
    f.write_text(json.dumps(d))
    write(r, "tools/team-strings.local.txt", ORDINARY + "\n")


case("team string in product's plugin.json", plant_manifest, 1,
     f"[product] plugins/product/.claude-plugin/plugin.json: team value '{ORDINARY}'")

case("team string in a docs/ file", plant_scan("docs/design/2026-12-25-defaults-sorted.md", ORDINARY, ORDINARY), 1,
     f"[repo] docs/design/2026-12-25-defaults-sorted.md: team value '{ORDINARY}'")

case("identifier in a test file", plant_scan("tools/test/criteria.test.py", f"# {IDENT}", "!" + IDENT), 1,
     f"[repo] tools/test/criteria.test.py: team value '{IDENT}'")

case("an ordinary team string in a test file passes, since a fixture holds values",
     plant_scan("tools/test/criteria.test.py", f"# {ORDINARY}", ORDINARY), 0)

case("pm's changelog keeps the scope it had",
     plant_scan("plugins/pm/CHANGELOG.md", ORDINARY, ORDINARY), 0)

case("unknown config key in the criteria README",
     lambda r: write(r, "plugins/product/criteria/README.md", "\n`criteria.nonexistent_key`\n", append=True),
     1, "plugins/product/criteria/README.md: `criteria.nonexistent_key` is not in the schema")

case("no team strings file → skipped, not failed", lambda r: None, 0,
     "no tools/team-strings.local.txt — the team-value check is skipped")

case("a url containing /pm: is not a reference",
     lambda r: write(r, "plugins/pm/skills/prd/notes.md", "`https://example.com/a/pm:b`\n"), 0)

def set_description(text, desc):
    """Replace the frontmatter description (one line or folded) with a one-line value."""
    head, rest = text.split("\n---", 1)[0], text.split("\n---", 1)[1]
    head = re.sub(r"^description:.*?(?=^\S|\Z)", f"description: {desc}\n", head + "\n", flags=re.S | re.M).rstrip("\n")
    return head + "\n---" + rest


def plant_desc(r, skill, desc, dest=None):
    src = r / "plugins" / "pm" / "skills" / skill / "SKILL.md"
    text = set_description(src.read_text(), desc)
    if dest:
        text = re.sub(r"^name:.*$", f"name: {dest}", text, count=1, flags=re.M)
        shutil.copytree(src.parent, r / "plugins" / "pm" / "skills" / dest, dirs_exist_ok=True)   # dest may already be a real skill
        src = r / "plugins" / "pm" / "skills" / dest / "SKILL.md"
    src.write_text(text, encoding="utf-8")


case("long description fails",
     lambda r: plant_desc(r, "log-review", "a" * 600),
     1, "[pm:log-review] description is 600 characters (limit 500)")

with tempfile.TemporaryDirectory() as tmp:
    repo = copy_repo(tmp)
    plant_desc(repo, "log-review", "a" * 650, dest="task")
    rc, out = verify(repo)
    lines = [l for l in out.splitlines() if "[pm:task] description is" in l]
    check("override limit applies", not lines, "\n".join(lines))

case("a 750-character deck description fails even under its 700 override",
     lambda r: (r / "plugins/fig/skills/deck/SKILL.md").write_text(
         set_description((r / "plugins/fig/skills/deck/SKILL.md").read_text(), "a" * 750), encoding="utf-8"),
     1, "[fig:deck] description is 750 characters (limit 700)")


def plant_market_drift(r):
    f = r / "plugins" / "pm" / ".claude-plugin" / "plugin.json"
    d = json.loads(f.read_text())
    d["description"] += " (edited)"
    f.write_text(json.dumps(d, indent=2, ensure_ascii=False))


case("marketplace and plugin.json differ", plant_market_drift,
     1, "[pm] plugin.json and marketplace.json descriptions differ")

def plant_sections_deep_drift(r):
    f = r / "plugins" / "fig" / "_common" / "scripts" / "audit-flow.js"
    t = f.read_text(encoding="utf-8")
    start = t.index("// <sections-deep>")
    # Change one character inside the marked block only
    f.write_text(t[:start] + t[start:].replace("inherited = false", "inherited = true", 1), encoding="utf-8")


case("sections-deep copies differ", plant_sections_deep_drift,
     1, "[fig] sections-deep copy in audit-flow.js differs from audit-component.js")


def plant_probe_drift(r):
    """probe-page.js is not an audit-*.js script, and still carries the block."""
    f = r / "plugins" / "fig" / "_common" / "scripts" / "probe-page.js"
    t = f.read_text(encoding="utf-8")
    start = t.index("// <sections-deep>")
    f.write_text(t[:start] + t[start:].replace("inherited = false", "inherited = true", 1), encoding="utf-8")


case("a drifted sections-deep copy in probe-page.js fails, naming it and the reference file",
     plant_probe_drift,
     1, "[fig] sections-deep copy in probe-page.js differs from audit-component.js")


def plant_missing_marker(r):
    f = r / "plugins" / "fig" / "_common" / "scripts" / "audit-struct.js"
    f.write_text(f.read_text(encoding="utf-8").replace("// <sections-deep>", "// (marker removed)"), encoding="utf-8")


case("an audit script that lost its sections-deep marker fails", plant_missing_marker,
     1, "[fig] sections-deep marker missing from audit-struct.js")


def strip_scaffolding(r):
    # The real copies (audit-tokens.js, and the bind script after it) would join either case below,
    # so each case starts from scripts that carry none.
    pat = re.compile(r"// <scaffolding>\n.*?// </scaffolding>\n?", re.S)
    for f in (r / "plugins" / "fig" / "_common" / "scripts").glob("*.js"):
        t = f.read_text(encoding="utf-8")
        if pat.search(t):
            f.write_text(pat.sub("", t), encoding="utf-8")


def plant_scaffolding_drift(r):
    strip_scaffolding(r)
    d = r / "plugins" / "fig" / "_common" / "scripts"
    for name, body in (("audit-flow.js", "// one"), ("audit-struct.js", "// two")):
        f = d / name
        f.write_text(f.read_text(encoding="utf-8") + f"\n// <scaffolding>\n{body}\n// </scaffolding>\n", encoding="utf-8")


case("a drifted scaffolding copy fails", plant_scaffolding_drift,
     1, "[fig] scaffolding copy in audit-struct.js differs from audit-flow.js")


def plant_lone_scaffolding(r):
    strip_scaffolding(r)
    f = r / "plugins" / "fig" / "_common" / "scripts" / "audit-flow.js"
    f.write_text(f.read_text(encoding="utf-8") + "\n// <scaffolding>\n// one\n// </scaffolding>\n", encoding="utf-8")


case("a marked block carried by one file only passes", plant_lone_scaffolding, 0)

def plant_paint_scope_drift(r):
    f = r / "plugins" / "fig" / "_common" / "scripts" / "token-bind.js"
    t = f.read_text(encoding="utf-8")
    start = t.index("// <paint-scope>")
    f.write_text(t[:start] + t[start:].replace('id !== ""', 'id !== "-"', 1), encoding="utf-8")


case("a drifted paint-scope copy fails, so the bind cannot read a style the audit does not",
     plant_paint_scope_drift,
     1, "[fig] paint-scope copy in token-bind.js differs from audit-tokens.js")

def plant_token_fit_drift(r):
    f = r / "plugins" / "fig" / "_common" / "scripts" / "token-bind.js"
    t = f.read_text(encoding="utf-8")
    start = t.index("// <token-fit>")
    f.write_text(t[:start] + t[start:].replace('"ALL_SCOPES"', '"ALL_FILLS"', 1), encoding="utf-8")


case("a drifted token-fit copy fails, so lint cannot block a colour the bind would refuse",
     plant_token_fit_drift,
     1, "[fig] token-fit copy in token-bind.js differs from audit-tokens.js")

case("unknown config key in a _common document",
     lambda r: write(r, "plugins/pm/_common/trackers/README.md", "\n`task.nonexistent_key`\n", append=True),
     1, "[pm] plugins/pm/_common/trackers/README.md: `task.nonexistent_key` is not in the schema")


def plant_team_common(r):
    write(r, "tools/team-strings.local.txt", "ZZTEAMZZ\n")
    write(r, "plugins/pm/_common/trackers/README.md", "\nZZTEAMZZ\n", append=True)


case("team string in a _common document", plant_team_common,
     1, "[pm] plugins/pm/_common/trackers/README.md: team value 'ZZTEAMZZ'")

case("stale reference in a _common script comment",
     lambda r: write(r, "plugins/fig/_common/scripts/deck-base.js", "\n// see /fig:nonexistent\n", append=True),
     1, "→ /fig:nonexistent does not exist")

case("a rename map to a skill that exists passes",
     lambda r: [write(r, f, "\n`/pm:old-name → /pm:setup`\n", append=True) for f in ("README.md", "README.ko.md")],
     0)

case("a rename map to a skill that does not exist still fails",
     lambda r: write(r, "README.md", "\n`/pm:old-name → /pm:nonexistent`\n", append=True),
     1, "→ /pm:nonexistent does not exist")

case("a rename map with both ends backticked passes",
     lambda r: [write(r, f, "\n`/pm:old-name` → `/pm:setup`\n", append=True) for f in ("README.md", "README.ko.md")],
     0)

case("a bare stale name next to a backticked rename map still fails",
     lambda r: write(r, "README.md",
                     "\n`/fig:old-name` → `/fig:read`\n\nRun /fig:old-name to see it.\n", append=True),
     1, "→ /fig:old-name does not exist")

case("a removal note in either language passes",
     lambda r: [write(r, f, n, append=True) for f, n in (
         ("README.md", "\n`/fig:old-name` → (removed — nothing replaces it)\n"),
         ("README.ko.md", "\n`/fig:old-name` → (삭제 — 대체하는 스킬은 없다)\n"))],
     0)

case("a bare stale name next to a removal note still fails",
     lambda r: write(r, "README.md",
                     "\n`/fig:old-name` → (removed — nothing replaces it)\n\nRun /fig:old-name to see it.\n", append=True),
     1, "→ /fig:old-name does not exist")

PJ = '{"name": "product", "version": "0.1.0", "description": "d"}\n'
CHANGELOG_010 = "# product\n\n## 0.1.0 — 2026-12-25\n\n- **First entry.**\n"


def plant_unregistered(r):
    shutil.rmtree(r / "plugins" / "product", ignore_errors=True)      # the real one has skills by now
    write(r, "plugins/product/.claude-plugin/plugin.json", PJ)
    write(r, "plugins/product/CHANGELOG.md", CHANGELOG_010)


case("unregistered plugin with no skills is a warning",
     plant_unregistered, 0, "unregistered: product", "WARN  [product] no skills/")


def plant_unregistered_skill(r):
    plant_unregistered(r)
    write(r, "plugins/product/skills/review/SKILL.md",
          "---\nname: review\ndescription: d\n---\nsee /product:nope and /fig:lint\n")


case("unregistered plugin: a stale reference to its own skill fails",
     plant_unregistered_skill, 1, "→ /product:nope does not exist")


def plant_unregistered_ok(r):
    plant_unregistered(r)
    write(r, "plugins/product/skills/review/SKILL.md",
          "---\nname: review\ndescription: d\n---\nsee /fig:lint\n")


case("unregistered plugin: a skill absent from the READMEs passes",
     plant_unregistered_ok, 0, "unregistered: product")


def plant_unregistered_shared(r):
    plant_unregistered(r)
    write(r, "plugins/product/_common/verification.md", "different\n")


case("unregistered plugin is left out of the shared-copies comparison",
     plant_unregistered_shared, 0)

case("a plugin.json that does not parse is reported, and the run finishes",
     lambda r: write(r, "plugins/product/.claude-plugin/plugin.json", "{not json"),
     1, "[product] plugin.json failed to parse", "plugins ")

settle()
print()
if failures:
    print(f"{len(failures)} failed — " + ", ".join(failures)); sys.exit(1)
print("verify fixtures · PASS")
