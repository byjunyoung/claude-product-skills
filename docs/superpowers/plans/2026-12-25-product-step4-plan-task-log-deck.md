# `product` step 4 — `plan`, `task`, `log`, `deck` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task in one session, with one whole-step review at the end (the author's choice for steps 2 onward). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The four skills around the drawing work move into `product`, and with no settings file at
all a spec, its tasks and a day's log are written to folders beside the project, where the other
skills find them.

**Architecture:** Two Python scripts and the adapter documents come over once and serve `log`,
`task` and `plan`. Each skill is a `SKILL.md` that routes to companions read on demand. The section
names in `defaults.yaml` are the only ones; documents follow them.

**Tech Stack:** Markdown; Python 3.9 standard library plus PyYAML; Figma Slides plugin JavaScript;
Node's test runner with fake `figma` globals.

**Spec:** `docs/design/2026-12-25-one-plugin-rebuild.md` — the `plan`, `task`, `log` and `deck` rows of
*Skills*, *Defects folded in*, *Order of work* 4.

## Global Constraints

- Branch `rebuild/product`. Nothing is merged to `main`. `plugins/fig` and `plugins/pm` are not
  edited; `product` stays out of `.claude-plugin/marketplace.json`.
- Each task that changes `plugins/product` raises the minor version and adds a CHANGELOG entry.
- English in skill text, docs and comments; Korean commit messages, `type(scope): …`.
- No company, person, file key, document id or brand value; examples are invented and neutral.
- `/product:<name>` is written only for a skill on this branch. `/fig:` and `/pm:` are not written.
  `verify` and `build` are named in words.
- `SKILL.md` is 200 lines or fewer; its description is 500 characters or fewer, one sentence, then
  ` Triggers - "/product:<name>", …`, none shared with another skill.
- A write to a tracker, a document tool, git or Figma is behind a preview and a go. `log`'s daily
  file is the one write without: it is local, and the person asked for it by running the skill.
- A default works with no `product.yaml`, or stops before writing and says which setting it needs.
- Dated anecdotes and counts from one team's work are left out; the warning they support stays.
- Slow checks run side by side; no test is left out.

## Review Focus

1. A log file the person has typed into is updated later the same day: nothing they wrote is lost (Task 1).
2. Two products in `./docs/prd`: `review` asks which, and does not judge against the wrong spec (Task 2).
3. A ticket that already exists for a record: publishing again makes no second one, including when the
   parent is beyond the first page of a list (Task 3).
4. Done conditions with no tracker: they are written somewhere `verify` can read (Task 3).
5. A slide copied from a sample lands in the deck's row, not loose on the page (Task 4).

---

### Task 1: The record scripts, the adapters, and `log`

They land together: `verify.py` fails an adapter that names a tool no skill may call, and `log` is
the skill that calls them.

**Files:**
- Create: `plugins/product/_common/scripts/lib/{adapter,markdown-tracker}.py` (from `plugins/pm`)
- Create: `plugins/product/_common/{trackers,sources}/*.md` (from `plugins/pm`)
- Create: `plugins/product/skills/log/{SKILL,daily,review}.md`, `tools/test/log-skill.test.py`
- Modify: `tools/test/{adapter,markdown-tracker}.test.py` (run on both copies)
- Modify: `plugins/product/_common/{defaults.yaml,product.example.yaml}`, `tools/test/product-defaults.test.py`,
  `docs/design/2026-12-25-defaults-sorted.md`, `plugins/product/README.md`

**Interfaces:**
- Produces: `adapter.py` and `markdown-tracker.py` with today's commands (`new`, `moved`, `set-link`,
  `append-under`, `slug`, `list`), reading `product.yaml` by default.
- Produces: settings `log.sections` and `log.review.sections` as maps of fixed key → heading;
  `task.done_statuses`, a list, default `[Done, Closed]`; `adapters.dirs` default
  `["~/.claude/product-adapters", "./product-adapters"]`.

- [ ] **Step 1: Write the failing tests**

| Test | Assertion |
|---|---|
| `adapter reads product.yaml with no --name` | a custom `adapters.dirs` there is used |
| `a null type is none` | exit 0, nothing to load |
| `moved on a missing folder` | `method: none`, exit 0 |
| `every record adapter says what moved on a day` | a section of that name in each document with `roles: record` |
| `set-link changes one line` | front matter `status` changes, every other byte is kept |
| `log: invocation matches the description` | no `disable-model-invocation` beside spoken triggers |
| `log: daily never asks` | `daily.md` has no question to the person; `AskUserQuestion` is allowed, for the review |
| `log: every shipped log key is named, and every named key ships` | both directions |
| `log: every default section has a rule` | read out of `defaults.yaml` |

  and the common document checks of `sketch-skill.test.py` (size, both invoke sections, old names,
  paths, triggers).
- [ ] **Step 2: Run them.** Expected: FAIL, files missing.
- [ ] **Step 3: Move the scripts and adapters.** `adapter.py`'s default name becomes `product.yaml` and a
  config error is printed, not swallowed. `github.md` lists parent candidates with the paginated
  call. `markdown.md` documents the field update. `notion.md` gains *what moved on a day*.
- [ ] **Step 4: Write `log`.** `SKILL.md` ≤ 120 lines: principles, which mode, settings, the closing
  summary. `daily.md` ← log:38-133; `review.md` ← log-review:15-23, 33-99.

| Question | Decision |
|---|---|
| May it be called by speaking? | Yes; the flag goes. The design kept it and changed the description, which would have cost the period review its phrases |
| Which mode? | An argument; otherwise a period with "review" or "accomplishments" is the review, the rest is daily |
| Team sections | Left out of the default, collected when a team adds them. The same for *Company building* |
| No chat channels set | Chat is skipped whole; no search across the workspace |
| First run | No back-filling where there is no earlier file |
| Text the person typed | Kept. A run adds and corrects its own lines, matched by address or path |
| `log.out.dir: null` | Refuses with the setting's name, since an unattended run cannot ask |

- [ ] **Step 5: Whole suite, README row, commit** — `feat(product): 하루 기록과 기간 정리를 log 하나로 옮긴다`

### Task 2: `plan`, and one way to find a spec

**Files:**
- Create: `plugins/product/skills/plan/{SKILL,entries,coherence,voice,publish}.md`, `tools/test/plan-skill.test.py`
- Modify: `plugins/product/skills/review/{SKILL,usability}.md` (the lookup; `notion-fetch` allowed)
- Modify: `plugins/product/skills/{sketch,draw}/SKILL.md` (name `/product:plan`), `README.md`, `defaults.yaml` comments

**Interfaces:**
- Consumes: `markdown-tracker.py slug` and its record listing.
- Produces: `./docs/prd/<product>.md`, or `<product>/index.md` with a file per domain, front matter
  `product:` and `domain:`; entries under a numbered heading, `### 3. <name>`, which a finding cites.
- Produces: the lookup, stated once in `usability.md` section 2 and pointed to by the others.

- [ ] **Step 1: Write the failing test**: common document checks; every name in `prd.structure` is in
  `entries.md` and none of the six old ones is; every `prd.*` key is named in a document; the go comes
  before the write; the lookup names front matter `product`, `index.md` and the case of several files;
  `review` may call `notion-fetch`.
- [ ] **Step 2: Run it.** Expected: FAIL.
- [ ] **Step 3: Write the five documents.** `SKILL.md` ← prd:1-105, 139-143, 162-173, 225-229, 247;
  `entries.md` ← 107-137, 251-285; `coherence.md` plus 194-221; `voice.md` with neutral examples;
  `publish.md` ← 231-245, 287-294.

| Question | Decision |
|---|---|
| Section and table names | As `defaults.yaml` has them. Columns are fixed in `entries.md`: action, given, when, then |
| *Writing principles*, *Design*, *Change log* | Each gets its content rule; the first is three to five fixed lines |
| Properties of an entry | A small table under its heading. The file's front matter has no `status` |
| Finding a spec | `qa.baseline.prd.ref`; else the files under `prd.target`: one is used, several are matched by `product` or asked about; a folder is read as `index.md` plus the domain. What was tried is reported |
| Spec in Notion | After publishing, offer to write its address to `qa.baseline.prd`: nothing else can find it |
| Git | A branch from the default one, named from the slug, reused if it exists; only spec files are committed |
| A banned term the product itself uses | Allowed when the spec's terms table defines it |
| Before the spec | A sketch agreed in the same conversation is taken as settled material |

- [ ] **Step 4: Whole suite, README row, commit** — `feat(product): 기획서 쓰기를 plan으로 옮기고 찾는 길을 하나로 맞춘다`

### Task 3: `task`

**Files:**
- Create: `plugins/product/skills/task/{SKILL,tracker-alone,draft,contract,publish,template-pass,filing,sync}.md`
- Create: `tools/test/product-task-skill.test.py`
- Modify: `plugins/product/skills/review/report.md`, `tools/test/review-skill.test.py`, `defaults.yaml`, `README.md`

**Interfaces:**
- Consumes: the scripts and adapters of Task 1; a finding of `/product:review`.
- Produces: `./tasks/<slug>.md` with `## Context`, `## Change summary` and, by `publish --contract`, the
  sections `task.contract.sections` names. `verify` reads the last.
- Produces: in a review report, the page's address and the date in the header, and a layer id on
  every rules line.

- [ ] **Step 1: Write the failing tests**

| Test | Assertion |
|---|---|
| `row labels are the defaults'` | each label in `draft.md` and `markdown.md` is in `task.context_rows` |
| `draft sets every required field` | each of `required_fields.always` has a `--set` or a stated reason not to |
| `the default draft` | in an empty folder with an empty HOME, the documented command makes `./tasks/*.md` with every context row |
| `the default contract` | `append-under` puts done conditions and QA lines in that file |
| `plain publish with no mirror stops` | before anything is asked or written, naming `--contract` |
| `a mirror needs its contract level` | type and ref alone → exit 3 naming `task.contract.level` |
| `a link row exists at the level it is written` | for every `link_rows.*` named |
| `a report can become a task` | `report.md` asks for the address, the date and a layer id per rules line |

- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write the documents**, by the survey's split: `SKILL.md` ≤ 170 lines, `publish.md`
  613 → about 170 with `contract.md` and `template-pass.md` taken out of it.

| Question | Decision |
|---|---|
| Done conditions with no tracker | Written into the record by `publish --contract` |
| Must a team state `contract.level`? | Only when a mirror is set: it decides which ticket changes |
| Null and `none` | The same thing everywhere |
| `scope` | Default `all`; `members` needs `assignee_map` and says so |
| An empty group | Its brackets are left out of the title |
| A finding as a source | One record each, unless the person groups them. Duplicates are looked for by layer address and criterion id. What `/product:draw` can repair now goes there; an observation only when asked |
| The version a build must match | One sentence: the person gives it. The keys stay, off |
| New adapters | Written by the person from `_template.md` |

- [ ] **Step 4: Whole suite, README row, commit** — `feat(product): 일감 초안과 발행을 task로 옮기고 완료 조건을 파일에도 남긴다`

### Task 4: `deck`

**Files:**
- Create: `plugins/product/skills/deck/{SKILL,setup,check,pitfalls}.md`, `plugins/product/_common/scripts/deck-base.js`
- Create: `tools/test/{deck-skill.test.py,deck-base.test.js}`
- Modify: `README.md`

- [ ] **Step 1: Write the failing tests**: no `getNodeById(`; a cloned slide's parent is its sample's row;
  `appendChild` comes before a position in every helper; the line count works for PERCENT, PIXELS, AUTO
  and mixed sizes; a font that fails to load is named; no colour, font or size in the script; `SKILL.md`
  runs the resolver; every builder it lists is in the script or in what `setup.md` produces; common
  document checks.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write it.** The checks of deck:89-132 move to `check.md`. With no template of their own the
  person picks one in Figma's Templates panel and `setup.md` measures that; nothing is invented. What
  is deleted at the end (samples, the upload frame) is in the preview. The seat is checked first.
- [ ] **Step 4: Whole suite, README row, commit** — `feat(product): 발표 자료 스킬을 옮기고 피그마가 거부하는 호출을 고친다`

### Task 5: The recorded run and the review

**Files:** Create: `plugins/product/skills/plan/proof/{README,run-YYYY-MM-DD}.md`

- [ ] **Step 1: Write down what is expected**, for an invented booking product: an empty folder, an empty
  HOME, no settings.
- [ ] **Step 2: A fresh agent, given a short brief and the skills**, runs `plan`, `task` draft and
  `publish --contract` for one entry, turns one finding of step 3's recorded review into a task, then
  runs `log`, then `log` again after a line was typed into the file. Local files only.
- [ ] **Step 3: Another fresh agent** is asked only "which spec and which done conditions apply to this
  screen?" and must find both by the documented lookup, then again with a second product in the folder.
- [ ] **Step 4: Check by script**: every section is there, the typed line is kept, nothing was written
  outside the folder.
- [ ] **Step 5: Whole-step review by one fresh reviewer, one fix pass, whole suite, push.**

Not proved here, and said so in the record: a real tracker, a real chat or calendar, and a deck built in
Figma, which needs a template and an editing seat.

## Not in this step

- `verification.md` still names two old skills. Only `verify` uses it, so it is rewritten with it (step 5).
- `import-notion-export.mjs` converts one person's old logs and is not moved.
- `preflight.py` is not moved: with a default that needs nothing, each skill checks only the connector it is
  about to use.
- The root READMEs and the marketplace (step 6).
