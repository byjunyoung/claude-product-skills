# `product` step 1 — foundations Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A `plugins/product` directory that the repository checker understands, that resolves its
config from shipped defaults with no override file present, and that loads the author's judgment
criteria — with no skill moved yet.

**Architecture:** The checker stops naming `fig` and `pm` and learns to check a plugin directory
that is not yet in `marketplace.json`, so `product` can be built beside the two live plugins on one
long-lived branch. `product` gets its own copy of the config resolver pointed at a `defaults.yaml`
floor and a single `product.yaml` override, and a small loader that turns `criteria/*.md` into the
JSON list `review`, `sketch` and `verify` will read in later steps.

**Tech Stack:** Markdown; Python 3.9 with PyYAML (already required); the existing fixture style in
`tools/test/*.test.py` (plain scripts printing `PASS`/`FAIL`, exit 1 on any failure, discovered by
`tools/verify-all.sh`).

**Spec:** `docs/design/2026-12-25-one-plugin-rebuild.md` — *Order of work* step 1, *Defaults instead
of a config*, *Criteria*, and the appendix. This plan covers step 1 only; steps 2–7 each get their
own plan once the step before is merged into the branch.

## Global Constraints

- Branch: all work lands on `rebuild/product`, cut from `main`. Each task is a PR into that branch.
  Nothing here is merged to `main`; `main` keeps shipping `fig` 4.1.0 and `pm` 0.61.0.
- `plugins/fig` and `plugins/pm` are not edited in this step, except where a task says so.
- `product` is **not** added to `.claude-plugin/marketplace.json` in this step.
- `plugins/product/.claude-plugin/plugin.json` carries version `0.1.0` while it is being built; it
  becomes `1.0.0` in step 7. Each task that changes `plugins/product` raises the minor version in
  `plugin.json` and adds a `plugins/product/CHANGELOG.md` entry in the heading format
  `plugins/fig/CHANGELOG.md` uses; the checker fails a version with no entry.
- Skill text, docs and comments are English. Commit messages are Korean, `type(scope): …`.
- No company name, person's name, file key, document id or brand value under `plugins/` or
  `tools/`, nor in this plan or its tests — use invented values (`#123ABC`, "a product file").
- Copy `tools/team-strings.local.txt` from the main clone into the worktree before running the
  checker, or the team-strings check passes locally and fails in CI.
- `bash tools/verify-all.sh` passes before every push. It takes over two minutes; never chain it
  with another command using `&&`.
- Tests that call `git` run with every `GIT_*` variable removed from the environment.
- After any commit made by a subagent, run `git branch -v` and confirm the branch moved.
- Every usability criterion ships at severity `warning`.

## Review Focus

Inputs the spec implies and no happy-path test reaches, most likely first. Each is pinned by a test
in the task named.

1. A `product.yaml` with a mistyped key — the person expects to be told the key's name, not to have
   it silently ignored (Task 2).
2. Old `figma-conventions.yaml` / `pm-conventions.yaml` present and no `product.yaml` — the person
   expects one line saying those files are no longer read and that `setup` converts them (Task 2).
3. A criterion id in `criteria.off` that does not exist — the person expects the id named and a
   non-zero exit, not a run with everything still on (Task 4).
4. A criteria file with broken frontmatter — the person expects the file's path, not a traceback
   (Task 4).
5. A half-made plugin directory (a `plugin.json` and nothing else) — the checker must report it and
   finish, not crash and hide every other result (Task 1).

---

### Task 1: The checker stops naming plugins and checks an unregistered one

**Files:**
- Modify: `tools/verify.py` (constants at 29–49, `check_plugin` 116–345, `SKILL_REF`/`RENAME_FROM` 386–391, `main` 418–543)
- Test: `tools/test/verify.test.py` (new cases appended, using its `case`/`write` helpers)

**Interfaces:**
- Produces: `verify.py` checks every directory `plugins/<name>/` holding `.claude-plugin/plugin.json`.
  One listed in `marketplace.json` is *registered*; any other is *unregistered*.
- Produces: per-plugin file names read from two maps in `verify.py`:
  `TEAM_FILE = {"fig": "figma-conventions.yaml", "product": "product.yaml"}` (default
  `<name>-conventions.yaml`) and `SCHEMA_FILE = {"product": "defaults.yaml"}` (default
  `conventions.example.yaml`), both relative to `_common/` for the schema.
- Produces: the summary line prints `unregistered: <names>` when there are any.

Rules for an unregistered plugin: every check runs except (a) the three-README skills-table check,
(b) the `plugin.json` ↔ `marketplace.json` description comparison, (c) the root README command-set
comparison, and (d) the `SHARED` byte-identical comparison, which compares registered plugins only.
An unregistered plugin with no `skills/` or no `SKILL.md` is a WARN, not a FAIL.

- [ ] **Step 1: Create the branch**

```bash
git switch -c rebuild/product origin/main
cp <main clone>/tools/team-strings.local.txt tools/ 2>/dev/null || true
```

- [ ] **Step 2: Write the failing cases** in `tools/test/verify.test.py`

```python
PJ = '{"name": "product", "version": "0.1.0", "description": "d"}\n'

def plant_unregistered(r):
    write(r, "plugins/product/.claude-plugin/plugin.json", PJ)
    write(r, "plugins/product/CHANGELOG.md", CHANGELOG_010)   # one 0.1.0 entry, in plugins/fig/CHANGELOG.md's heading format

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
```

- [ ] **Step 3: Run and confirm they fail**

Run: `python3 tools/test/verify.test.py`
Expected: the five new cases print `FAIL`; every earlier case still prints `PASS`.

- [ ] **Step 4: Change `tools/verify.py`**

- `check_plugin(name, root, yaml, registered: bool)`; the README-table block runs only when
  `registered`; the missing-`skills/` and no-`SKILL.md` branches append to `warns` when not.
- The manifest block (`plugin.json` exists, parses, names the plugin, has a version) moves above
  the `skills/` check, so a plugin with a broken manifest and no skills is still reported for both.
- The schema path becomes `common / SCHEMA_FILE.get(name, "conventions.example.yaml")`.
- `SKILL_REF` and `RENAME_FROM` are built inside `main()` from the names of all plugins found
  (registered and not) and passed to `check_references`; the literal `fig|pm` goes.
- `main()` adds every `plugins/*/` with a `plugin.json` that the marketplace loop did not visit,
  calling `check_plugin(..., registered=False)`; `check_references` receives all of them.
- The `SHARED` loop and the root-README command comparison iterate registered roots only.
- The two `fails.append(f"[fig] …")` lines in the marked-block loop use the plugin's own name.
- The last line of output gains ` · unregistered: a, b` when the list is not empty.

- [ ] **Step 5: Run the cases, then the whole suite**

Run: `python3 tools/test/verify.test.py` → every case `PASS`.
Run: `bash tools/verify-all.sh` → `PASS`, and no `unregistered:` in the summary (nothing is planted
in the real tree yet).

- [ ] **Step 6: Commit**

```bash
git add tools/verify.py tools/test/verify.test.py
git commit -m "chore(tools): 검사기가 플러그인 이름을 박아 두지 않고 미등록 플러그인도 본다"
```

---

### Task 2: `plugins/product` scaffold and its config lookup

**Files:**
- Create: `plugins/product/.claude-plugin/plugin.json`, `plugins/product/CHANGELOG.md`, `plugins/product/README.md`
- Create: `plugins/product/_common/verification.md` (copied byte-for-byte from `plugins/pm/_common/verification.md`)
- Create: `plugins/product/_common/scripts/lib/resolve-config.py` (from the `pm` copy, changed as below)
- Create: `plugins/product/_common/defaults.yaml` (this task: the two keys the tests need; Task 3 fills it)
- Test: `tools/test/product-config.test.py`

**Interfaces:**
- Consumes: Task 1's `SCHEMA_FILE["product"] = "defaults.yaml"` and unregistered-plugin handling.
- Produces: `python3 plugins/product/_common/scripts/lib/resolve-config.py [--js] [--where] [--need k,…] [fileKey]`
  with the flags and exit codes of today's script. Layers, weakest first:
  `_common/defaults.yaml` → `~/.claude/product.yaml` → `./product.yaml`.
- Produces: exit code `4` with the offending key paths on stderr when a user layer holds a key the
  defaults do not declare. What counts as declared follows `verify.py`'s team-config check exactly:
  members of the maps in its `FREE_KEY_MAPS` are accepted, and so is any member under a key the
  defaults leave `null`.
- Produces: one stderr line, exit code unchanged, when no `product.yaml` exists in either place and
  `~/.claude/figma-conventions.yaml` or `~/.claude/pm-conventions.yaml` does:
  `figma-conventions.yaml and pm-conventions.yaml are no longer read — run /product:setup to convert them into product.yaml`.

`plugin.json`: `name` `product`, `version` `0.1.0`, `displayName` `product — from spec to shipped`,
the author/license/homepage/repository fields as in `plugins/fig/.claude-plugin/plugin.json`, and a
`description` of one sentence saying it is being built and is not installable yet. No hooks
directory: the shared-config hook is not carried over.

Changes to the copied resolver, and nothing else: `plugin_name()` returns the manifest's name
whatever it is (the `in ("fig", "pm")` test and the path fallback go; no manifest → `"product"`);
`DEFAULT_NAME = "product.yaml"`; the floor path is `../../defaults.yaml`; the two messages that
name `conventions.example.yaml` name `defaults.yaml`; the unknown-key exit and the old-files line
above. The module docstring's "lives as a copy in each plugin" sentence is removed.

- [ ] **Step 1: Write the failing test** — `tools/test/product-config.test.py`, in the style of
  `tools/test/resolve-config.test.py` (temp `HOME`, `PYTHONUSERBASE` pinned, a `check` helper).
  The scaffold's `defaults.yaml` for this task is exactly:

```yaml
meta: { version: 1 }
naming: { separator: "-", required_states: null }
files: {}
```

```python
# no override anywhere → the floor's value, not null, not an error
r = run(cwd, home); cfg = parse(r)
check("no override: defaults resolve", r.returncode == 0 and cfg["naming"]["separator"] == "-")

# ~/.claude/product.yaml covers the floor; ./product.yaml covers that
write(home / ".claude" / "product.yaml", 'naming: { separator: "/" }\n')
check("home layer wins over defaults", parse(run(cwd, home))["naming"]["separator"] == "/")
write(cwd / "product.yaml", 'naming: { separator: "_" }\n')
check("project layer wins over home", parse(run(cwd, home))["naming"]["separator"] == "_")

# --where names exactly the files used, floor first
out = run(cwd, home, "--where").stdout
check("--where lists three layers in order",
      [Path(l).name for l in out.split()] == ["defaults.yaml", "product.yaml", "product.yaml"])

# a mistyped key is named
write(cwd / "product.yaml", 'naming: { seperator: "_" }\n')
r = run(cwd, home)
check("unknown key: exit 4 naming it", r.returncode == 4 and "naming.seperator" in r.stderr)

# a key under a free map is not unknown
write(cwd / "product.yaml", 'files: { AbC123: { naming: { separator: "." } } }\n')
check("free-key map member accepted", run(cwd, home).returncode == 0)
check("files.<fileKey> override applies",
      parse(run(cwd, home, "AbC123"))["naming"]["separator"] == ".")

# broken YAML names the file
write(cwd / "product.yaml", 'naming: { separator: "\n')
r = run(cwd, home)
check("broken yaml: non-zero, names the file",
      r.returncode != 0 and "product.yaml" in r.stderr and "Traceback" not in r.stderr)

# old files present, no product.yaml → one line, still resolves
(cwd / "product.yaml").unlink(); (home / ".claude" / "product.yaml").unlink()
write(home / ".claude" / "figma-conventions.yaml", "naming: { separator: '+' }\n")
r = run(cwd, home)
check("old config is not read, and says so",
      r.returncode == 0 and parse(r)["naming"]["separator"] == "-"
      and "no longer read" in r.stderr and "/product:setup" in r.stderr)
```

- [ ] **Step 2: Run and confirm it fails**

Run: `python3 tools/test/product-config.test.py`
Expected: FAIL — the script path does not exist.

- [ ] **Step 3: Create the scaffold files and the resolver as specified above**

`README.md` is a stub of three short sections — what the plugin is (one paragraph from the spec's
*Intent*), the three layers (the block from *Defaults instead of a config*), and a line that it is
unreleased. `CHANGELOG.md` has one entry, `0.1.0`, naming the scaffold.

- [ ] **Step 4: Run the test, then the whole suite**

Run: `python3 tools/test/product-config.test.py` → all `PASS`.
Run: `bash tools/verify-all.sh` → `PASS`, summary shows `unregistered: product`.

- [ ] **Step 5: Commit**

```bash
git add plugins/product tools/test/product-config.test.py
git commit -m "feat(product): 뼈대와 설정 조회 — 기본값만으로 돌고 product.yaml 하나로 덮는다 (0.1.0)"
```

---

### Task 3: The shipped defaults, sorted from the author's settings

**Files:**
- Modify: `plugins/product/_common/defaults.yaml` (the full schema with values)
- Create: `plugins/product/_common/product.example.yaml` (every product-specific key, commented out, with what it governs)
- Create: `docs/design/2026-12-25-defaults-sorted.md` (the table the author reads in the PR)
- Modify: `CLAUDE.md` step 4 of *After changing anything under `plugins/`* (lines 36–41)
- Modify: `tools/test/product-config.test.py` (its inline expectations read the real `defaults.yaml`)
- Test: `tools/test/product-defaults.test.py`

**Interfaces:**
- Consumes: Task 2's resolver and floor path.
- Produces: `defaults.yaml` whose key set is the union of `plugins/fig/_common/conventions.example.yaml`
  and `plugins/pm/_common/conventions.example.yaml`. A top-level map present in both (`meta`, `qa`)
  is merged. A key that is being retired is absent from `defaults.yaml` and has a row saying so.
- Produces: `docs/design/2026-12-25-defaults-sorted.md`, one markdown table with exactly these
  columns: `key | was | ships as | value | reason`. `ships as` is one of `default`, `example`,
  `null`, `retired`, `author decides`.

Inputs, read on the machine that holds them and never copied into the repository:
`~/.claude/figma-conventions.yaml` and `~/.claude/pm-conventions.yaml` (the author's own settings).

The sorting rule, applied to every leaf key, in this order:

1. The author's settings and the old example agree → `default`, that value.
2. The author's settings give a value and it can be written without naming a product, a person, a
   document, a brand colour or a measured pixel value from one file → `default`, written as the
   general form (a pattern, a word list, a boolean, a grade).
3. The value only makes sense for one product (a file key, an environment address, a tracker field
   id, a label map, a canonical page's name) → `example`: `null` in `defaults.yaml`, and a
   commented entry in `product.example.yaml` with an invented value.
4. The old example and the author's settings are both `null` → `null`, with the reason the check
   cannot run without the person's value.
5. The same leaf path exists in both old examples with two different non-null defaults →
   `author decides`; `defaults.yaml` takes the `pm` value until the author answers in the PR.
6. A key the spec removes (`borrow-pm` wiring such as `qa.baseline.prd`, the shared-config
   distribution keys) → `retired`.

- [ ] **Step 1: Write the failing test** — `tools/test/product-defaults.test.py`

```python
old = leaf_paths(load("plugins/fig/_common/conventions.example.yaml")) \
    | leaf_paths(load("plugins/pm/_common/conventions.example.yaml"))
new = dict(leaf_kv(load("plugins/product/_common/defaults.yaml")))
rows = table("docs/design/2026-12-25-defaults-sorted.md")   # {key: (was, ships_as, value, reason)}

check("every old key has a row", not (old - rows.keys()), sorted(old - rows.keys())[:8])
check("every row names a real kind",
      all(r[1] in {"default", "example", "null", "retired", "author decides"} for r in rows.values()))
check("every row has a reason", all(r[3].strip() for r in rows.values()))
check("retired keys are gone",
      not [k for k, r in rows.items() if r[1] == "retired" and k in new])
check("default keys carry a value",
      not [k for k, r in rows.items() if r[1] == "default" and new.get(k) is None])
check("example and null keys are null",
      not [k for k, r in rows.items() if r[1] in ("example", "null") and new.get(k) is not None])
check("nothing in defaults.yaml lacks a row", not (new.keys() - rows.keys()))
ex = Path("plugins/product/_common/product.example.yaml").read_text()
check("every example key is shown in product.example.yaml",
      not [k for k, r in rows.items() if r[1] == "example" and k.split(".")[-1] not in ex])
check("fewer nulls than the 52 the two old files shipped",
      sum(v is None for v in new.values()) < 52)
```

`leaf_paths`, `leaf_kv` are imported from `tools/verify.py`; `table()` splits rows on `|` and skips
the header and rule lines. Free-key maps are compared by the map's own path, not its members.

- [ ] **Step 2: Run and confirm it fails**

Run: `python3 tools/test/product-defaults.test.py`
Expected: FAIL — `docs/design/2026-12-25-defaults-sorted.md` not found.

- [ ] **Step 3: Sort every key and write the three files**

Each key keeps the comment it had in the old example, edited where the default changed. The file's
header comment states the three layers and that deleting a key restores the default.

- [ ] **Step 4: Rewrite `CLAUDE.md` step 4**

Replace the sentence "Where a convention cannot be assumed at all, the key ships `null` and the
check is skipped, rather than firing on every file that does it differently." with:

> A convention that can be stated without naming a product ships as the default, so a fresh install
> checks something. Only what belongs to one product — a file key, an address, a field id — ships
> `null`, with an invented example in `product.example.yaml`.

and add `product` to that file's sentence about `conventions.example.yaml` being the schema's guide
(for `product` it is `_common/defaults.yaml`).

- [ ] **Step 5: Run the tests, then the whole suite**

Run: `python3 tools/test/product-defaults.test.py` and `python3 tools/test/product-config.test.py` → all `PASS`.
Run: `bash tools/verify-all.sh` → `PASS`. The team-strings check must have run, not warned: the
output has no `team-strings` WARN line.

- [ ] **Step 6: Commit and open the PR with the table in its body**

```bash
git add plugins/product/_common docs/design/2026-12-25-defaults-sorted.md CLAUDE.md tools/test
git commit -m "feat(product): 기본값을 채워서 낸다 — 제품 이름 없이 말할 수 있는 관례는 기본값으로 (0.2.0)"
```

The PR body lists every `author decides` row first. Those rows are the only thing in this plan the
author must answer.

---

### Task 4: Criteria — the format, the first twenty, the loader

**Files:**
- Create: `plugins/product/criteria/README.md` (the format, the tiers, how a team changes them)
- Create: `plugins/product/criteria/tier1/<id>.md` × 16, `plugins/product/criteria/ko/ko-punctuation.md`,
  `plugins/product/criteria/tier2/<id>.md` × 3
- Create: `plugins/product/_common/scripts/lib/criteria.py`
- Modify: `plugins/product/_common/defaults.yaml` (the `criteria:` block), `docs/design/2026-12-25-defaults-sorted.md` (its rows)
- Test: `tools/test/criteria.test.py`

**Interfaces:**
- Consumes: Task 2's resolver — `criteria.py` runs it and reads the `criteria` block.
- Produces, in `defaults.yaml`:

```yaml
criteria:
  off: []            # ids switched off
  severity: {}       # id: warning | blocking
  extra_dirs: []     # folders of a team's own criteria, same format
  exceptions: []     # - { id, node, reason }   accepted for one place
```

- Produces: `python3 plugins/product/_common/scripts/lib/criteria.py [--locale ko] [--check]`
  → stdout JSON `{"criteria": [ {id, tier, rule, applies, look_at, why, source, severity} … ],
  "exceptions": [ … ]}` sorted by tier then id. Exit `0`; `2` naming any id in `off`, `severity` or
  `exceptions` that no file defines; `1` under `--check` with one line per fault.
- A criteria file is YAML frontmatter (`id`, `tier`: `1`|`2`|`locale`, `locale` when tier is
  `locale`, `applies`, `severity`, `source`) and three sections, `## Rule`, `## Look at`, `## Why`.
  `id` equals the file's stem. A criterion with `tier: locale` is returned only when `--locale`
  names its `locale`.

Ids and rule sentences are the seventeen rows of the spec's appendix, verbatim. Tier 2 ids:
`way-out` (user control and freedom), `seen-not-remembered` (recognition rather than recall),
`status-shown` (visibility of system status); their `source` is
`https://www.nngroup.com/articles/ten-usability-heuristics/` and their `## Why` says the author has
no decision on record for it yet.

`applies`, `## Look at` and `## Why` for Tier 1 are written from the author's own record of each
correction, which is private; carry over what went wrong and what to check, never who, where or
which product. `source` holds `author's decision, YYYY-MM` and, where the appendix links one, the
principle and its URL. The two appendix sources marked *to confirm* are opened; a source that
cannot be opened and read is left out, and the entry keeps the author's decision alone.

`--check` faults, one line each, all reported in a single run: a missing frontmatter field or
section; `id` differing from the file stem; a duplicate id; `severity` other than `warning` in a
file under `plugins/product/criteria/`; `tier: locale` with no `locale`; the text `to confirm`
anywhere in a file; frontmatter that does not parse (the file's path, no traceback).

- [ ] **Step 1: Write the failing test** — `tools/test/criteria.test.py` (temp `HOME` and cwd, as in
  `product-config.test.py`)

```python
out = run(); ids = [c["id"] for c in out["criteria"]]
check("nineteen without a locale", len(ids) == 19 and "ko-punctuation" not in ids)
check("twenty with --locale ko", len(run("--locale", "ko")["criteria"]) == 20)
check("every criterion carries all seven fields besides id",
      all(c[k] for c in out["criteria"]
          for k in ("tier", "rule", "applies", "look_at", "why", "source", "severity")))
check("everything ships at warning", {c["severity"] for c in out["criteria"]} == {"warning"})
check("shipped files pass --check", proc("--check").returncode == 0)

write(cwd / "product.yaml", "criteria: { off: [label-collision] }\n")
check("off removes exactly that one",
      set(ids) - {c["id"] for c in run()["criteria"]} == {"label-collision"})

write(cwd / "product.yaml", "criteria: { severity: { state-has-an-exit: blocking } }\n")
check("a team may raise a grade",
      {c["id"]: c["severity"] for c in run()["criteria"]}["state-has-an-exit"] == "blocking")

write(cwd / "product.yaml", "criteria: { off: [no-such-id] }\n")
r = proc(); check("unknown id: exit 2 naming it", r.returncode == 2 and "no-such-id" in r.stderr)

write(cwd / "mine" / "team-rule.md", GOOD.replace("ID", "team-rule"))
write(cwd / "product.yaml", "criteria: { extra_dirs: [mine] }\n")
check("a team's own criterion loads", "team-rule" in [c["id"] for c in run()["criteria"]])

write(cwd / "mine" / "empty-state-group.md", GOOD.replace("ID", "empty-state-group"))
r = proc("--check"); check("duplicate id is a fault", r.returncode == 1 and "empty-state-group" in r.stdout)

write(cwd / "mine" / "empty-state-group.md", "---\nid: [broken\n---\n")
r = proc("--check")
check("broken frontmatter names the file",
      r.returncode == 1 and "mine/empty-state-group.md" in r.stdout and "Traceback" not in r.stdout + r.stderr)

write(cwd / "product.yaml",
      "criteria: { exceptions: [ { id: grid-before-fill, node: '1:2', reason: 'drawn on purpose' } ] }\n")
check("exceptions are passed through", run()["exceptions"][0]["node"] == "1:2")
```

`GOOD` is a complete criteria file with `ID` in place of the id, written in Korean in its `## Why`
section so the loader is proved on non-ASCII text.

- [ ] **Step 2: Run and confirm it fails**

Run: `python3 tools/test/criteria.test.py`
Expected: FAIL — `criteria.py` does not exist.

- [ ] **Step 3: Write `criteria/README.md`, the twenty files and `criteria.py`**

The loader reads `plugins/product/criteria/**/*.md` except `README.md`, then each `extra_dirs`
entry resolved against the directory of the config file that named it (the project's `product.yaml`
when both layers name one). Files are read as UTF-8.

- [ ] **Step 4: Run the test, then the whole suite**

Run: `python3 tools/test/criteria.test.py` → all `PASS`.
Run: `python3 plugins/product/_common/scripts/lib/criteria.py --check` → exit 0, no output.
Run: `bash tools/verify-all.sh` → `PASS`.

- [ ] **Step 5: Commit**

```bash
git add plugins/product tools/test/criteria.test.py docs/design/2026-12-25-defaults-sorted.md
git commit -m "feat(product): 판단 기준 스무 건과 읽는 도구 — 끄기·등급·예외·팀 기준 추가 (0.3.0)"
```

---

## After the four tasks

- `plugins/product` holds no skill; `/product:*` commands do not exist yet. That is step 2
  (`review`), which gets its own plan.
- Left for the author in this step: the `author decides` rows of Task 3's table, and a read of the
  twenty criteria files' `## Why` sections, since they restate the author's own corrections.
