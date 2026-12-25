# `product` step 2 — `review` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task in one session, with one whole-step review at the end (the author's choice for steps 2 onward). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `/product:review <figma url>` runs on a machine with no config file and reports two
tracks — rule violations found by scripts, usability findings judged against the criteria — ending
in a verdict.

**Architecture:** The four audit scripts and their tests come over from `fig` unchanged except
where a default now carries a value. The skill is a short `SKILL.md` with three files beside it:
the rules track (what was `lint`, with the colour scan that was the first half of `tokens`), the
usability track (new), and the report. Accepted exceptions for both tracks live under
`files.<fileKey>`, because a node id means something in one file only.

**Tech Stack:** Markdown; Figma Plugin API JavaScript run through `use_figma`; Python 3.9 with
PyYAML; Node's built-in test runner for the script tests, as `tools/test/audit-*.test.js` use today.

**Spec:** `docs/design/2026-12-25-one-plugin-rebuild.md` — the `review` row of *Skills*,
*Criteria*, *What `review` reports*, *Defects folded in*, *Done when*.

## Global Constraints

- Branch `rebuild/product`. Nothing is merged to `main`. `plugins/fig` and `plugins/pm` are not
  edited; `product` stays out of `.claude-plugin/marketplace.json`.
- Each task that changes `plugins/product` raises the minor version and adds a CHANGELOG entry.
- English in skill text, docs and comments; Korean commit messages, `type(scope): …`.
- No company, person, file key, document id or brand value anywhere; invented values only.
- A skill document names another skill in the form `/product:<name>` only if that skill exists on
  this branch — `verify.py` fails a reference to one that does not. Until `draw` exists, say
  "the skill that draws" in words. `/fig:` and `/pm:` names are not written in `plugins/product`.
- `SKILL.md` is 200 lines or fewer; its description is 500 characters or fewer, one sentence, then
  ` Triggers - "/product:review", …` with English and Korean phrases.
- Every usability criterion stays at `warning`. `review` writes nothing to Figma.
- `bash tools/verify-all.sh` passes before every push (over two minutes; never chained with `&&`),
  with `tools/team-strings.local.txt` present.

## Review Focus

1. A node id written without quotes in an exception (`node: 12:34`) — YAML reads it as a number;
   the person expects to be told to quote it, not to have the exception silently miss (Task 1).
2. An exception that names a criterion switched off, or a node that no longer exists — the report
   says so instead of counting it as dropped (Task 4).
3. A page with no section matching the conventions — the rules track says what it could not
   judge; the usability track still runs on the frames it can see (Task 4).
4. `--locale ko-KR` — the Korean pack loads (Task 1).
5. A screen type the defaults do not list (`modal`) added to `naming.required_states` — accepted,
   not stopped as an unknown key (Task 1).

---

### Task 1: Exceptions and small config gaps, before anything reads them

**Files:**
- Modify: `plugins/product/_common/scripts/lib/resolve-config.py`, `plugins/product/_common/scripts/lib/criteria.py`
- Modify: `plugins/product/_common/defaults.yaml`, `plugins/product/_common/product.example.yaml`, `plugins/product/criteria/README.md`, `docs/design/2026-12-25-defaults-sorted.md`
- Modify: `tools/verify.py` (`FREE_KEY_MAPS` only)
- Test: `tools/test/product-config.test.py`, `tools/test/criteria.test.py`

**Interfaces:**
- Produces: `criteria.py [--locale <tag>] [--check] [fileKey]`. With a `fileKey`, `off`,
  `severity` and `exceptions` are read from the config resolved for that file. `extra_dirs` is
  read at the top level only and is refused under `files.<fileKey>` with one sentence.
- Produces: an exception is `{ id, node, reason, date }`, all four required, all text. It is
  accepted only under `files.<fileKey>.criteria.exceptions`; at the top level it is refused with a
  sentence saying where it goes. The rules track keeps `files.<fileKey>.lint.exceptions` as
  `{ tag, node, reason, date }` — the key name stays so the scripts' `waivers` block carries over
  unchanged.
- Produces: a `node` or `date` that YAML read as something other than text is refused, naming the
  entry and saying to put it in quotes. The same check covers `lint.exceptions`.
- Produces: `naming.required_states.` joins `FREE_KEY_MAPS` in both files.
- Produces: `--locale` matches on the primary subtag (`ko-KR` loads the `ko` pack).
- Produces: the "takes a list" advice prints the value in quotes.

- [ ] **Step 1: Failing tests**

```python
# criteria.test.py
write(cwd/"product.yaml", "files: { AbC: { criteria: { exceptions: [ { id: grid-before-fill, node: '1:2', reason: 'on purpose', date: '2026-12-25' } ] } } }\n")
check("per-file exception is returned for that file", run("AbC")["exceptions"][0]["node"] == "1:2")
check("and not for another file", run("XyZ")["exceptions"] == [])
write(cwd/"product.yaml", "criteria: { exceptions: [ { id: grid-before-fill, node: '1:2', reason: r, date: d } ] }\n")
r = proc(); check("top-level exception is refused, saying where it goes", r.returncode != 0 and "files.<fileKey>" in r.stderr)
write(cwd/"product.yaml", "files: { AbC: { criteria: { exceptions: [ { id: grid-before-fill, node: 12:34, reason: r, date: '2026-12-25' } ] } } }\n")
r = proc("AbC"); check("unquoted node id is refused", r.returncode != 0 and "quotes" in r.stderr and "Traceback" not in r.stderr)
write(cwd/"product.yaml", "files: { AbC: { criteria: { exceptions: [ { id: grid-before-fill, node: '1:2' } ] } } }\n")
r = proc("AbC"); check("an exception without a reason is refused", r.returncode != 0 and "reason" in r.stderr)
write(cwd/"product.yaml", "files: { AbC: { criteria: { off: [way-out] } } }\n")
check("per-file off applies", "way-out" not in ids(run("AbC")) and "way-out" in ids(run()))
write(cwd/"product.yaml", "files: { AbC: { criteria: { extra_dirs: [mine] } } }\n")
r = proc("AbC"); check("extra_dirs under a file is refused", r.returncode != 0 and "extra_dirs" in r.stderr)
check("ko-KR loads the Korean pack", "ko-punctuation" in ids(run("--locale", "ko-KR")))
# product-config.test.py
write(cwd/"product.yaml", "naming: { required_states: { modal: [Default] } }\n")
check("a new screen type is accepted", run(cwd, home).returncode == 0)
write(cwd/"product.yaml", "files: { AbC: { lint: { exceptions: [ { tag: '[clip]', node: 12:34, reason: r, date: '2026-12-25' } ] } } }\n")
r = run(cwd, home, "AbC"); check("unquoted node in a rules exception is refused", r.returncode == 4 and "quotes" in r.stderr)
write(cwd/"product.yaml", "pages: { strict: '^x ' }\n")
r = run(cwd, home); check("list advice quotes the value", "['^x ']" in r.stderr or '["^x "]' in r.stderr)
```

- [ ] **Step 2:** `python3 tools/test/criteria.test.py`, `python3 tools/test/product-config.test.py` → the new checks FAIL.
- [ ] **Step 3:** Implement. Shape checks stay in the resolver; `criteria.py` adds the fileKey argument and the required-fields check. Rewrite the `criteria:` comment in `defaults.yaml`, the example, and the *exceptions* section of `criteria/README.md`; add the rows to the sorted table.
- [ ] **Step 4:** Both tests and `product-defaults.test.py` PASS; `criteria.py --check` exits 0.
- [ ] **Step 5:** Commit — `feat(product): 예외는 Figma 파일마다 적고, 따옴표 없는 노드 번호는 짚어 알려 준다 (0.6.0)`

---

### Task 2: The audit scripts come over

**Files:**
- Create: `plugins/product/_common/scripts/audit-struct.js`, `audit-flow.js`, `audit-component.js`, `audit-tokens.js`, `plugins/product/_common/scripts/lib/check.sh` — copied from `plugins/fig/_common/scripts/`
- Modify: `tools/test/audit-struct.test.js`, `audit-clip-waivers.test.js`, `audit-flow.test.js`, `audit-component.test.js`, `audit-tokens.test.js` — each runs once per plugin that has the script
- Modify: `tools/test/verify.test.py` (the case expecting `WARN  [product] no skills/` removes the folder in its copy first; kept for Task 3)

**Interfaces:**
- Produces: the same script inputs and outputs as today — `CFG`, optional `SECTION`, `MODE`,
  `PAGE`, `STAT` → `{ pass, findings: [{ tag, grade, node, msg }], waived?, note? }`.
- `token-bind.js`, `arrow-build.js`, `prep-ops.js` are not copied; they belong to step 3.

Changes to the copies, and nothing else:
1. Header comments that name `/fig:` skills name the job in words.
2. `audit-struct.js`: `annotations.max_per_screen` and `annotations.same_text_screens` set to
   `null` skip the pin warning, as the config comment says. Today `|| 2` and `|| 3` put the
   default back.

- [ ] **Step 1:** In each of the five test files, replace the hard-coded script path with a loop over `["fig", "product"]`, skipping a plugin that has no such script, and prefix each test name with the plugin. Add to `audit-struct.test.js`, for `product` only: `annotations: { max_per_screen: null }` with five pins on one screen → no `[annotation]` finding.
- [ ] **Step 2:** `node --test tools/test/audit-struct.test.js` → the `fig` tests PASS, no `product` tests run yet.
- [ ] **Step 3:** Copy the five files; make the two changes. `bash plugins/product/_common/scripts/lib/check.sh` → every script parses.
- [ ] **Step 4:** `node --test tools/test/audit-*.test.js` → every test PASS under both names; `python3 tools/verify.py` → marked blocks identical within `product`.
- [ ] **Step 5:** Commit — `feat(product): 검수 스크립트 넷을 옮긴다 — 꺼 둔 주석 경고는 실제로 꺼진다 (0.7.0)`

---

### Task 3: The skill

**Files:**
- Create: `plugins/product/skills/review/SKILL.md` (≤ 200 lines)
- Create: `plugins/product/skills/review/rules.md` — the checks, the `## Severity` table, exceptions, how a script is run
- Create: `plugins/product/skills/review/usability.md` — how a screen is judged
- Create: `plugins/product/skills/review/report.md` — the report and the verdict
- Modify: `tools/test/lint-grades.test.js` (also checks `product`: tags the four scripts emit ↔ rows of `rules.md`'s `## Severity`)
- Modify: `plugins/product/_common/defaults.yaml`, `product.example.yaml`, the sorted table (one new key, below)
- Modify: `plugins/product/README.md` (a skills table with its first row)
- Test: `tools/test/review-skill.test.py`

**Interfaces:**
- Consumes: Task 1's `criteria.py [--locale] [fileKey]`; Task 2's scripts.
- Produces: `/product:review <figma url> [track] [section]` — `track` is `rules`, `usability` or
  both (default); the rules track still takes the old scopes `structure`, `flow`, `components`,
  `tokens`.
- Produces: the verdict line, last in the report, exactly one of
  `PASS` (nothing open) · `GATE PASS` (no blocking finding; warnings open) · `BLOCKED` (a blocking
  finding in either track), followed by
  `rules — blocking: N · warning: N · excepted: N` and
  `usability — blocking: N · warning: N · excepted: N · observations: N` on their own lines.
- Produces: `criteria.observations` in `defaults.yaml`, default `"./review-observations.md"`;
  `null` keeps none.

What each file decides:

`SKILL.md` — when to invoke and when not (not for a running build: that is the skill that
verifies; not for binding colours or any repair: that is the skill that draws); inputs; the
procedure in five steps: settle the page and resolve config for the file key → rules track
(`rules.md`) → usability track (`usability.md`) → report (`report.md`) → record an exception or an
observation only when the person says so, behind a preview and a go.

`rules.md` — `lint`'s *What it checks*, *Severity*, *Exceptions* and *Running it*, carried over
with these changes: a scan-only request for colours is answered here (`audit-tokens.js`,
`MODE="collect"`), which removes the old loop where each of two skills sent it to the other; every
finding names the job that repairs it in words; the line telling the reader to set `guide_source`
goes; the common-page annotation rule is stated once, here.

`usability.md` —
1. Load criteria: `criteria.py --locale <meta.language> <fileKey>`.
2. For each section in scope, take one screenshot and read the frame tree's text and layer names.
3. A criterion is judged only where its `applies` holds; where it cannot be judged from what was
   read (an interaction, a state not drawn), it goes to *not looked at*, never to a guess.
4. A finding carries: criterion id · frame name and node id · the evidence (what is in the capture,
   or a measured value) · the spec entry it touches, when `qa.baseline.prd` or `prd` leads to one ·
   grade · the fix as a decision: the recommended change, the other option, what happens if left.
5. Before recommending that something be removed or hidden, read the spec entry's background and
   say where that job is done instead; with no spec, say that it was not checked.
6. Something that looks wrong and fits no criterion is an *observation*, with no grade.
7. An exception drops a finding only when both the criterion id and the node id match; an
   exception whose criterion is off or whose node is gone is listed as stale, not counted.
8. Accessibility numbers are not measured in this step; the report says so under *not looked at*.

`report.md` — two headings, never one count: **Rules** (by category, blocking first, as `lint`
reports today) and **Usability** (findings, then observations). Then *Excepted*, *Stale
exceptions*, *Not looked at and why*, the verdict. When `criteria.observations` is set and the
person says go, each observation is appended as one dated line; three lines on the same subject in
that file is the cue to propose a criterion — as a draft file for the person to place in a folder
named by `criteria.extra_dirs`, never written into the plugin.

- [ ] **Step 1: Failing test** — `tools/test/review-skill.test.py`

```python
d = REPO / "plugins/product/skills/review"
s = (d / "SKILL.md").read_text()
check("SKILL.md is 200 lines or fewer", s.count("\n") <= 200)
check("has both invoke sections", "## When to invoke" in s and "## When NOT to invoke" in s)
check("names its three companions", all(f in s for f in ("rules.md", "usability.md", "report.md")))
check("no old plugin names", not re.search(r"/(fig|pm):", "".join(p.read_text() for p in d.glob("*.md"))))
check("no write tool for Figma beyond use_figma reads", "token-bind" not in s)
r = (d / "report.md").read_text()
check("the three verdicts are named", all(v in r for v in ("PASS", "GATE PASS", "BLOCKED")))
check("two count lines, never one", "rules — blocking:" in r and "usability — blocking:" in r)
u = (d / "usability.md").read_text()
check("a finding's seven parts are listed", all(w in u for w in ("criterion id", "node id", "evidence", "spec entry", "grade", "recommended", "if left")))
check("observations carry no grade", "observation" in u and "no grade" in u)
check("criteria are loaded for the file", "criteria.py" in u and "<fileKey>" in u)
```

- [ ] **Step 2:** `python3 tools/test/review-skill.test.py` → FAIL, the folder does not exist.
- [ ] **Step 3:** Write the four files; add the key; extend `lint-grades.test.js`; update `verify.test.py`'s no-skills case to delete the folder in its copy.
- [ ] **Step 4:** `python3 tools/test/review-skill.test.py`, `node --test tools/test/lint-grades.test.js`, `python3 tools/test/verify.test.py` → PASS. `python3 tools/verify.py` → `product 1 skills`, 0 violations.
- [ ] **Step 5:** Commit — `feat(product): review — 규칙과 사용성을 두 갈래로 보고 판정으로 끝낸다 (0.8.0)`

---

### Task 4: Proof on a seeded page

**Files:**
- Create: `tools/test/review-seeded.test.js`
- Create: `plugins/product/skills/review/proof/README.md`, `proof/seeded-page.md`, `proof/expected.md`

**Interfaces:**
- Consumes: Task 2's scripts; Task 1's `criteria.py`.

The rules track is proved by test. `review-seeded.test.js` builds one fake page with the inline
node builders the audit tests use, seeded with one violation per tag in `rules.md`'s `## Severity`
table that a script can emit, runs the four `product` scripts on it with the shipped defaults, and
asserts the set of tags found equals the set seeded. A second page with no section the
conventions recognize asserts a `note` and no crash. A third run with one seeded node listed in
`lint.exceptions` asserts that finding moves to `waived`.

The usability track is judged by an agent and is proved by a recorded run, not a test.
`proof/seeded-page.md` describes a small page to draw — three screens with eight problems, each
breaking one named criterion, plus one thing that breaks none. `proof/expected.md` lists the
findings and the one observation a correct run reports, written before any run. `proof/README.md`
says how to make the run and where to keep its report (`proof/run-YYYY-MM-DD.md`).

- [ ] **Step 1:** Write `review-seeded.test.js`; run → FAIL where a seeded tag is not yet produced by the fake page.
- [ ] **Step 2:** Fix the fake page until every seeded tag is found and nothing unseeded is; a tag that cannot be produced by any fake tree is listed in the test with the reason, not dropped.
- [ ] **Step 3:** Write the three `proof/` files.
- [ ] **Step 4:** `node --test tools/test/review-seeded.test.js` → PASS. `bash tools/verify-all.sh` → PASS.
- [ ] **Step 5:** Commit — `test(product): 심어 둔 위반을 규칙 검사가 모두 찾는지 테스트로 증명한다 (0.9.0)`

---

### Task 5: The recorded run — needs the author

Drawing the seeded page and running `/product:review` on it needs a Figma file and an editing
seat, which only the author's work machine has, and creating a file is an outside write. This
task is done when the author says go: draw `proof/seeded-page.md` in a scratch file, run the
skill, save the report as `proof/run-YYYY-MM-DD.md`, and compare it with `proof/expected.md`. A
finding missed or invented is fixed in `usability.md` or in the criterion's *Look at*, and the run
is repeated.

Until then the step is complete in code and unproved in judgment, and the plugin's README says so.

---

## After this step

- One whole-step review on the most capable model, one fix wave, then step 3 (`draw`, `sketch`).
- Carried to step 3: finding messages name the repairing skill in words; they become
  `/product:draw` once it exists.
- Not done here, by decision: accessibility numbers (contrast, target size); renaming
  `lint.exceptions`; `verify` reading the task record for a design link.
