# `product` step 3 — `draw` and `sketch` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task in one session, with one whole-step review at the end (the author's choice for steps 2 onward). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `/product:sketch` agrees a screen's direction in the conversation, citing the criterion a
recommendation rests on; `/product:draw` makes every change to the Figma file — tidy and stub,
draw, wire, bind — and has a repair for every finding `/product:review` can report.

**Architecture:** Three script libraries come over from `fig` with their known faults fixed, and one
new one repairs what had no owner. `draw` is one short `SKILL.md` that routes to five files beside
it, one per kind of work; it carries no audit of its own and ends every run on `review`. `sketch`
comes over nearly as it is, with the criteria added.

**Tech Stack:** Markdown; Figma Plugin API JavaScript run through `use_figma`; Node's built-in test
runner with fake `figma` globals; Python 3.9 for the document tests.

**Spec:** `docs/design/2026-12-25-one-plugin-rebuild.md` — the `sketch` and `draw` rows of *Skills*,
*Defects folded in*, *Order of work* 3.

## Global Constraints

- Branch `rebuild/product`. Nothing is merged to `main`. `plugins/fig` and `plugins/pm` are not
  edited; `product` stays out of `.claude-plugin/marketplace.json`.
- Each task that changes `plugins/product` raises the minor version and adds a CHANGELOG entry.
- English in skill text, docs and comments; Korean commit messages, `type(scope): …`.
- No company, person, file key, document id, brand value or measured pixel value; invented values only.
- `/product:<name>` is written only for a skill on this branch. `/fig:` and `/pm:` are not written.
  A skill still to come is named in words ("the skill that writes the spec").
- `SKILL.md` is 200 lines or fewer; its description is 500 characters or fewer, one sentence, then
  ` Triggers - "/product:<name>", …` with English and Korean phrases, none shared with another skill.
- `null` in a style or layout setting leaves that property alone. No script falls back to a number
  or colour written in its own code.
- Every write to Figma is behind one preview and one go. A go covers what was shown and no more.
- Slow checks run side by side, as separate processes; no test is left out.

## Review Focus

1. A frame moved from one section into another lands where it was on the canvas, not offset by the
   section it came from (Task 1).
2. A page with no `product.yaml` and layout settings all `null`: a section is still resized around
   its content and nothing is moved by a guessed distance (Task 1).
3. A component property reset on an instance whose property name appears twice, or no longer exists:
   refused with the names, nothing written (Task 2).
4. A brand-new screen that nothing links to yet: the run does not end on a blocking orphan it could
   have wired itself (Task 3).
5. A file the person can only view: said before the preview, not after a go (Task 3).

---

### Task 1: The three libraries that write

**Files:**
- Create: `plugins/product/_common/scripts/{prep-ops,arrow-build,token-bind}.js` (from `plugins/fig`)
- Modify: `tools/test/{prep-ops,arrow-build,arrow-roundtrip,token-bind}.test.js`
- Modify: `tools/test/verify.test.py` (its 39 cases run four at a time)
- Modify: `plugins/product/_common/scripts/audit-tokens.js` (the message that still says "handoff")

**Interfaces:**
- Produces: `prep-ops.js` → `absorb(jobs)`, `resizeSection(section, w, h)`, `renumber()`,
  `placeholder(section, name, desc, w, h, x, y)`, `createSection(…)`. `commonRef` is gone.
- Produces: `arrow-build.js` → `find`, `arrow`, `straight`, `trunkElbow`, `detour`, `stateLink`,
  `pill`, `hits`, `styleOf`, with `find` accepting a frame in any section on the page.
- Produces: `token-bind.js` with inputs `MAPPING`, `DRY_RUN`, `SECTION`, unchanged.

- [ ] **Step 1: Point the four tests at both copies** with `tools/test/each-plugin.js`. Behaviour that
  differs on purpose is asserted under `PLUGIN === "product"`; everything else holds for both.
- [ ] **Step 2: Write the failing tests for `product`**

| Test name | Assertion |
|---|---|
| `absorb keeps the canvas position from another section` | a frame at (10, 20) in a section at (100, 100), absorbed into one at (500, 0), ends at (−390, 120) relative to it |
| `absorb keeps the canvas position out of a nested section` | the same with the source two sections deep |
| `absorb leaves a frame already in the section alone` | x and y unchanged |
| `resizeSection with no margin set grows to the content only` | width = content width, and no number of the script's own |
| `resizeSection uses both margins` | `[10, 20]` gives 10 at the sides and 20 above and below |
| `a null style leaves the property alone` | with `section_style.fill`, `placeholder_style.fill` and `arrows.color` null, the setter for that property is never called |
| `there is no commonRef` | the name is not in the file |
| `an arrow can start in one section and end in another` | the vector's end points match both frames' canvas positions |
| `straight and trunkElbow go left as well as right` | the path leaves the near edge and stops `head_gap` short of the target |
| `stateLink refuses frames that touch` | throws, naming both, when the gap is 0 or less |

- [ ] **Step 3: Run them.** `node --test tools/test/prep-ops.test.js tools/test/arrow-build.test.js` —
  Expected: `product` cases FAIL because the script is not there.
- [ ] **Step 4: Copy the scripts and make the tests pass.** Position comes from
  `absoluteTransform`, read before the move. Marked blocks take `product`'s wording, so `verify.py`'s
  shared-block check holds. Comments naming a `/fig:` skill or a dropped one are reworded.
  `arrows.parallel_offset` is read and never used: remove the read, the key and its comment.
- [ ] **Step 5: Run `verify.test.py`'s cases four at a time** (`concurrent.futures.ThreadPoolExecutor(4)`,
  each case already has its own copy of the repository). Output stays in case order. Expected: the
  same 39 labels as before the change, and under a minute.
- [ ] **Step 6: Whole suite, then commit** — `feat(product): 피그마에 쓰는 스크립트 셋을 옮기고 위치 계산을 고친다`

### Task 2: A repair for every finding

**Files:**
- Create: `plugins/product/_common/scripts/repair-ops.js`
- Create: `plugins/product/skills/draw/repair.md`
- Create: `tools/test/repair-ops.test.js`

**Interfaces:**
- Consumes: `AuditResult` findings `{ tag, grade, node, msg }`, and `[clip]`'s `parts`.
- Produces: a preamble with
  - `propertiesOf(instanceId) → [{ key, name, type, value, default }]` — full keys, `#id` included
  - `setProperty(jobs: [{ node, name, value }], dryRun) → { set, refused }`
  - `setMode(jobs: [{ node, collection, mode }], dryRun) → { set, refused }`
  - `spread(parentId, gap, dryRun) → { moved, refused }` — children that cover each other are laid out in
    their present order, in the direction they already run
  - `rename(jobs: [{ node, name }], dryRun) → { renamed, refused }`

  Every one returns what it would do when `dryRun` is true, and writes nothing if any job is refused.

- [ ] **Step 1: Write the failing tests**

| Test name | Assertion |
|---|---|
| `setProperty finds the full key from the name review prints` | `Show icon` sets `Show icon#12:3` |
| `setProperty refuses a name that matches two properties, or none` | `refused` lists the candidates; `setProperties` never called |
| `setMode sets the mode by its name` | `setExplicitVariableModeForCollection` called with the collection and that mode's id |
| `setMode refuses a mode the collection does not have` | `refused` lists the modes there are |
| `spread leaves no two children covering each other, and keeps their order` | |
| `spread refuses a parent with auto-layout` | its layout already decides positions |
| `one refused job stops the whole batch` | nothing written |
| `a dry run writes nothing` | for all four |
| `repair.md has a row for every tag the scripts can report` | the tags are read out of `audit-*.js`, as `review-seeded.test.js` does |

- [ ] **Step 2: Run** `node --test tools/test/repair-ops.test.js` — Expected: FAIL, no such file.
- [ ] **Step 3: Write `repair-ops.js`.**
- [ ] **Step 4: Write `repair.md`**: one table, *finding → what repairs it → what the person decides*.

| Finding | Repaired by |
|---|---|
| `[membership]`, `[bounds]` | `absorb`, or `resizeSection` when the frame is where it belongs |
| `[frame overlap]`, `[split state]`, `[section overlap]` | move, by `stub.md`'s layout rules |
| `[naming]`, `[order]`, `[duplicate name]`, `[layer name]` | `rename` / `renumber`; a layer is named for what it is, never `Frame 1` → `Frame A` |
| `[default]` | `setProperty`. Value from the finding; the person confirms, since one screen may differ on purpose |
| `[mode]` | `setMode` on the frame. The person picks the mode, unless every sibling screen has the same one |
| `[clip]` | make room first (the container hugs or grows), then shorten the copy; never by hiding the part |
| `[variant stack]`, `[library overlap]` | `spread` |
| `[annotation]` | remove pins that are not an open question, each one listed in the preview |
| `[arrow]`, `[state]`, `[coverage]`, `[label]` | `wire.md` |
| `[unbound]` | `bind.md` |
| the six inside a screen | `screen.md`: fix the layout setting, not the position |
| missing state ✋ | `stub.md`, then `screen.md` |
| `[section]` | nothing to repair: the id asked for is not on the page |
| a usability finding | its *recommended change*, drawn as in `screen.md`; the finding's node is the target |

  Then: a finding the person says to leave is not repaired and not recorded here — `/product:review`
  records exceptions.
- [ ] **Step 5: Whole suite, then commit** — `feat(product): 검토가 짚은 것마다 고치는 방법을 둔다`

### Task 3: The `draw` skill

**Files:**
- Create: `plugins/product/skills/draw/{SKILL,stub,screen,wire,bind}.md`
- Create: `tools/test/draw-skill.test.py`
- Modify: `plugins/product/skills/review/{SKILL,rules,report}.md` ("the skill that draws" → `/product:draw`)
- Modify: `tools/test/review-skill.test.py` (the skills it may name: `review`, `draw`, `sketch`)
- Modify: `plugins/product/README.md`

**Interfaces:**
- Consumes: Task 1's and Task 2's functions by name; `/product:review`'s verdict and findings.
- Produces: `/product:draw`, with inputs `target` (link or stub), `work` (`stub` | `screen` | `wire` |
  `bind` | `repair`, worked out from the request when absent).

- [ ] **Step 1: Write the failing document test**, `draw-skill.test.py`: the six files exist;
  `SKILL.md` ≤ 200 lines, description ≤ 500; both invoke sections; no `/fig:` or `/pm:`; no skill
  named but `draw`, `review`, `sketch`; every function a document calls exists in the script it is
  attributed to; every `${CLAUDE_PLUGIN_ROOT}` path in all six resolves (`verify.py` checks only
  `SKILL.md`); `allowed-tools` has `Skill`, `use_figma`, `get_metadata`, `get_screenshot`,
  `search_design_system`, `whoami`; and each sentence listed as decided below is stated in exactly
  one file.
- [ ] **Step 2: Run it.** Expected: FAIL.
- [ ] **Step 3: Write `SKILL.md`** — when to invoke and not; the routing table; what holds for all five
  kinds of work; one procedure:

```
1 settings + seat    resolve-config.py; whoami — a View seat is said here, before anything is planned
2 read               the target, its section, what is there already
3 preview            every node touched, by name; what is added, changed, removed
4 go
5 write              in the order stub → screen → wire → bind, only the parts asked for
6 review             /product:review on the sections touched; repair what this run caused; report the rest
```

- [ ] **Step 4: Write the four companions** from the old skills' text, keeping the reasons and leaving
  out what is dropped. Sources: `stub.md` ← prep:53-164; `screen.md` ← draw:65-130, 157-235;
  `wire.md` ← arrows:34-263; `bind.md` ← tokens:39-132.

  Decided here, each stated once:

| Question | Decision | In |
|---|---|---|
| When is a run finished? | After wiring, not before: structure and flow have no finding this run caused. A drawn screen is also held to the six inside-a-screen warnings and `[unbound]`. A finding that was there before is reported, not repaired | `SKILL.md` |
| A new screen nothing links to | Wire it in the same run when the flow is known; otherwise ask for its entry point in the preview | `SKILL.md` |
| Annotations | One kind only: `TBD (needs confirmation): <question>`. A clone's pins are cleared as it is made. A shared state's page is its own reference, with no pin on each screen | `screen.md` |
| Shared Empty, Error, Loading | Drawn once on the common page where the file has one; not stubbed per screen | `stub.md` |
| Gap between stacked variants | `layout.frame_gap`; when `null`, the gap the section already uses; when there is none, ask. Never 0 | `stub.md` |
| Elbows in a state chain | None. Frames that are not in one column get an arrow, not a chain | `wire.md` |
| How many arrows per call | As many as stay safe to retry; no fixed number | `wire.md` |
| Which states a screen needs | `naming.required_states`; the old fallback table is dropped | `stub.md` |
| Read-only pages | Refused for all five kinds of work, not two | `SKILL.md` |
| The canonical page | `pages.canonical`; when `null`, asked once | `screen.md` |
| The spec | Looked up as `review`'s `usability.md` does, by reference and not by copy | `screen.md` |
| A colour near a token but not on it | Never bound without the person accepting that node | `bind.md` |

- [ ] **Step 5: Whole suite, README row, commit** — `feat(product): 그리고 잇고 고치는 일을 draw 하나로 모은다`

### Task 4: The `sketch` skill

**Files:**
- Create: `plugins/product/skills/sketch/SKILL.md` (from `plugins/fig/skills/sketch/SKILL.md`)
- Create: `tools/test/sketch-skill.test.py`
- Modify: `plugins/product/skills/draw/{SKILL,screen}.md` (names `/product:sketch`), `plugins/product/README.md`

- [ ] **Step 1: Write the failing test**: the checks of Task 3's test that apply to one file, and:
  `allowed-tools` has no write tool for Figma or disk beyond `Bash`; `criteria.py` is run before the
  decision list; the text says a recommendation cites a criterion's id **or** says it is a preference;
  acceptance is said not to be a go.
- [ ] **Step 2: Run it.** Expected: FAIL.
- [ ] **Step 3: Write it.** The six-part shape stays. Added: criteria are read first
  (`criteria.py <fileKey> --locale <locale>`, the key left out when there is no file); a
  recommendation that rests on one ends with its id in brackets; one that rests on none says
  "preference", so taste is not passed off as a rule; an option that breaks a criterion is offered
  only with that said beside it. The spec is looked up as in `review`.
- [ ] **Step 4: Whole suite, README row, commit** — `feat(product): 그리기 전에 방향을 맞추는 sketch를 옮긴다`

### Task 5: The recorded run

**Files:**
- Create: `plugins/product/skills/draw/proof/{README,run-YYYY-MM-DD}.md`

The practice file of step 2 already has eight known usability problems. Its address stays out of the
repository.

- [ ] **Step 1: Copy the practice section** to a new page, so step 2's page stays as its record. Add
  four rule problems to the copy: a frame outside its section, two frames overlapping, a screen no
  arrow reaches, a colour typed by hand beside a variable of the same value. Write down what is
  expected to change, before the run.
- [ ] **Step 2: A fresh agent runs `/product:review`** on the copy, both tracks, then `/product:draw` to
  repair what it reported. It is told only the page and the skills. The go for this one page is the
  approval of this plan; the agent's preview is kept with the run.
- [ ] **Step 3: Another fresh agent reviews the result.** Expected: no blocking finding; none of the eight
  usability findings remain; nothing changed on the page that the preview did not name. Compare the
  node lists before and after by script, not by eye.
- [ ] **Step 4: Record it** — repaired / not repaired / changed without being asked — with the agent's
  report as it was written. A miss is fixed in the skill and run again on a fresh copy.
- [ ] **Step 5: Whole-step review by one fresh reviewer, one fix pass, whole suite, push.**

## Not in this step

- Building a design system, components or variables from nothing: Figma's own skill does that.
- `text-walk.js` and `image-fills.js` go with `build` (step 5), `deck-base.js` with `deck` (step 4).
  `probe-page.js`, `sync-ops.js`, `sync-compare.js` and `borrow-pm.py` are not moved.
- The root READMEs and the marketplace (step 6).
