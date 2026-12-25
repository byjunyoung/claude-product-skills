# One plugin, stage verbs, the author's criteria built in

Status: design, 2026-12-25. Nothing here is built. It replaces the two-plugin shape (`fig` 4.1.0,
`pm` 0.61.0) with one plugin, and it waits on the author's approval before a plan is written.

Lines marked **(decided)** are the author's own choices from the 2026-12-25 conversation. Lines
marked **(call)** were made by the drafting agent after the author said to use its judgment; each
is cheap to change and is listed again at the end.

## Intent

The two plugins were written for a team sharing one Figma file and one tracker, so every rule that
could differ between teams was pushed into a config file and the skill text was kept neutral. Two
things have changed.

- Nobody shares them any more. Since 2026-12-24 the team config is one person's settings, and from
  2027 each designer keeps their own. The neutrality is now paid for by one user and used by none.
- The neutral shape is also why the plugins are hard to pick up. A review of comparable public
  skills on 2026-12-25 found the plugins deeper than any of them on measuring a real file and
  judging against a baseline with evidence, and far behind on reach and on first use: they need a
  config file and a setup run before they do anything, where the widely used skills ship one
  person's strong defaults and run at once.

A review of all 21 skills the same day found one gap that both changes point at. Every skill
checks a file against a rule or a build against a design. None asks whether the screen is good to
use, and several send that question on to a skill that does not take it (`/fig:code` → `/fig:lint`;
`/fig:design-qa` → `/pm:qa` → *needs confirmation*).

So the rebuild does three things at once: it arranges the skills in the order the work happens,
it ships the author's judgment as the default instead of an empty config, and it gives the
usability question an owner.

## Goals

1. **(decided)** One plugin whose skills are named for the stages of the work.
2. **(decided)** Opinionated and public: the author's workflow and criteria are the defaults, it
   runs with no setup, and another team changes it with an override file.
3. **(decided)** The author's judgment criteria are written into the plugin, drawn from four
   sources: what the author has repeatedly corrected, the former team guide and config, public
   principles, and direct interview. The first three feed 1.0.0. The interview has not been held;
   the author asked the drafting agent to judge instead, so new rules arrive through the
   observation loop under *What `review` reports* **(call)**.
4. A usability finding has the same standing as a rule violation: a named criterion, evidence, a
   severity, and a place in the report.
5. Fewer, shorter skills. 21 become 9, and the defects the review found are fixed in the skill
   that absorbs each one, not carried over.

## Non-goals

- Generating a UI or a visual style from nothing. `ui-ux-pro-max` and `impeccable` do that, and
  this plugin stays with a file that already has a design system and a spec.
- Scoring a running web page against the ten heuristics. `impeccable critique` already does it,
  with a detector and browser evidence. `review` here looks at a Figma design against its spec and
  the criteria; `verify` may name that skill as a companion and does not copy it.
- Team features: shared config distribution, per-member reports, notifying other people's hooks.
- New tracker or chat adapters. The adapter contract stays as it is.

## Anti-goals

These would make the rebuild a failure even if every skill ran.

- A setup step that must be run before the first skill does something useful.
- Criteria that read like a generic checklist. A rule the author never applied does not go in the
  first tier, however respectable its source.
- A finding with no criterion and no evidence. It is an *observation*, kept apart and never graded.
- `review` repairing what it finds. Detection and repair stay apart, as they are today.
- A company name, a person's name, a file key or a brand value in anything under `plugins/`.

## Constraints

- Same repository, new major version. Old tags stay installable; history is not rewritten.
- Skill text and docs are English; triggers keep their Korean phrases. Commits are Korean.
- `tools/verify-all.sh` passes on every PR, and the team-strings check keeps running in CI. The
  checker itself has `fig` and `pm` written into it and only looks at registered plugins, so it is
  reworked in step 1 before it can vouch for anything here.
- The root `CLAUDE.md` rule "where a convention cannot be assumed, the key ships `null` and the
  check is skipped" contradicts goal 2 and is rewritten in step 1: a general convention ships as a
  default, and only what belongs to one product stays out.
- Writes stay behind a preview and a go, one per write. Reads are free.
- Figma writes need an editing seat; the author's personal Figma is view-only, so anything that
  writes is proved on the work machine.
- The official Figma skills are loaded where they are today (`figma:figma-use` before `use_figma`).

## Approaches

| | Shape | Gains | Costs |
|---|---|---|---|
| A | One plugin, stage verbs | The flow is in the names; one install; the `fig`↔`pm` borrowing layer goes away; 21 → 9 | Every command name changes; a spec-only user installs the Figma half too |
| B | Keep `fig` and `pm`, merge inside, add `review` | Smallest change; most tests survive as they are | The borrowing layer and the duplicated `_common` files stay; from outside nothing looks rebuilt |
| C | One entry skill that routes verbs to reference files | Lowest idle context; the shape the most-installed skills use | A stage is no longer reached by describing it in plain words; one file carries all routing |

**Chosen: A (decided).** It is what "rebuilt around my workflow" means, and the cost that argued
against it — a team guide and team config to rewrite — ended on 2026-12-24. C's context saving is
taken a different way: each skill's body is kept short and its long parts move to reference files
read on demand.

## The plugin

Name: `product` **(call)** — commands read `/product:plan`, `/product:review`. It matches the
repository name and says what the skills are for rather than which tool they touch.

Version: `1.0.0` **(call)**. `fig` and `pm` are frozen at their last versions with a one-line
notice pointing here, and leave `marketplace.json` when `product` 1.0.0 ships **(call)**.

### Skills

| Skill | Takes over | What changes |
|---|---|---|
| `plan` | `pm:prd` | Renamed. The spec's state table, detailed behaviour and rules stay the baseline `review` and `verify` read |
| `task` | `pm:task` | Draft, publish, sync as today, with the *When NOT to invoke* section it lacks. Findings from `review` and `verify` enter here as a draft source |
| `sketch` | `fig:sketch` | As is. Reads the criteria before recommending an option, so a recommendation cites the rule it rests on |
| `draw` | `fig:prep` + `fig:draw` + `fig:arrows` + the binding half of `fig:tokens` | One skill that writes to the file: stub, draw, wire, bind. It owns every repair `review` reports, including component default residue, which has no owner today |
| `review` | `fig:lint` + the detecting half of `fig:tokens` + **new usability judgment** | The one read-only gate. Two tracks in one report, kept apart: *rules* (measured against file conventions) and *usability* (judged against criteria) |
| `build` | `fig:proto` + `fig:code` | Two modes: a working prototype, or a branch and a PR |
| `verify` | `fig:design-qa` + `pm:qa` | Two passes over one target, one report: *as designed* and *as accepted*. A discomfort neither baseline covers is written as a usability finding against a criterion instead of ending as *needs confirmation* |
| `deck` | `fig:deck` | As is, with the *When NOT to invoke* section it lacks |
| `log` | `pm:log` + `pm:log-review` | The period review becomes a mode |

Nine skills. Not carried over **(author's decision, 2026-12-25)**: `fig:handoff`, `pm:release-notes`,
`fig:sync`, `fig:setup`, `pm:setup` and `fig:read`. *(Changed the same day, by the author: release notes came back in a lighter form, as `whats-new`, with a GIF for every entry as a condition; the skills were renamed, `build` was split and Figma became optional. The README and the changelog have the state that ships.)* The plugin now has one user and nobody to hand
work to, and none of the six had a typed invocation on record. They stay in the tags of the old
plugins and can come back as skills if a second user needs them. What each one guarded moves as
follows: `review` ends with a verdict — passes, or blocked and by what — which is the gate
`handoff` used to apply; the defaults make a setup run unnecessary; the rest is dropped.

Each `SKILL.md` aims at 200 lines or fewer **(call)**; modes, traps and long
procedures move to files beside it.

### Defaults instead of a config

Today the shipped defaults are mostly `null` — 72 keys with the two example files merged — and a `null`
key means a skipped check, so a fresh install checks little until `setup` has run. After the
rebuild the shipped defaults carry values, and an override file is only for what differs.

```
1  defaults       shipped in the plugin: the author's conventions, written as general rules
2  the file       what can be read from the Figma file or repo at run time is read, not configured
3  product.yaml   optional; one file, only the keys that differ
```

Merge order is the one `resolve-config.py` has today: shipped defaults, then `~/.claude`, then the
project's own file, which wins; `files.<fileKey>` overrides stay.

- **Where the default values come from.** The author's own settings file, which is private. In
  step 1 each of its keys is sorted by one test — *can this be stated without naming a product?*
  Yes: it becomes a shipped default, written as the general rule. No: it goes to
  `product.example.yaml` as a commented example. The sorted table is part of the step 1 PR, for
  the author to read **(call)**.
- **What is read from the file at run time** is what is read that way today (the tokens and
  library a screen actually uses). Everything else that is particular to one file is
  written by hand into the override file, from `product.example.yaml` **(call)**.
- The old `figma-conventions.yaml` and `pm-conventions.yaml` are not read. The author's own
  are carried into `product.yaml` once, by hand; the resolver says so when it finds the old files
  and no new one **(call)**.

- One override file replaces `figma-conventions.yaml` and `pm-conventions.yaml` **(call)**.
- `_common` exists once. The five files `verify.py` holds byte-identical across the two plugins —
  `verification.md`, `resolve-config.py`, `preflight.py`, `hooks/shared-config.py`, `hooks/hooks.json`
  — become one copy each, and `borrow-pm.py` is removed: the spec and the task record are found by
  the same lookup every skill uses.
- The `SessionStart` hook that distributes a shared config is removed with the team features it
  served **(call)**.
- A value that only one product has — a default sort order, where a delete button sits, which
  widths to check — ships as a commented example in `product.example.yaml`, never as a default.

### Criteria

The judgment `review`, `sketch` and `verify` use lives in `criteria/`, one rule per entry:

```
id          short and stable, cited by every finding
rule        one sentence that a screen makes true or false
applies     when the rule is in play (a form, a table, an empty state, Korean copy)
look at     what to read in the file or the spec to judge it
why         what went wrong without it, told without names
source      a public principle with its link, or "author's decision, YYYY-MM"
severity    the default grade, which a team may change
```

The appendix gives id, rule and source. The other four fields are written in step 1 from the
author's own record of each correction, which is private and is generalized as it is carried over.

**Every usability criterion ships at warning grade (call).** `review`'s verdict is *blocked* on a blocking
finding from either track, so at 1.0.0 only the rules track can block; a team that wants a
criterion to block raises its grade. A judged finding should earn the right to stop work from use,
not from a first guess.

Tiers:

- **Tier 1 — the author's rules.** Seventeen to start (appendix), each traced to a correction the
  author made between 2026-09 and 2026-12. These are on by default and are what makes the plugin
  opinionated.
- **Tier 2 — public principles the author's record does not yet cover** **(call)**: user control
  and freedom (undo, a way out), recognition rather than recall, and visibility of system status,
  from the NN/g ten heuristics. On by default at warning grade only, and marked as carrying no
  decision history.
- **Locale packs.** Rules that hold for one language load only when the file's copy is in it. The
  first is Korean copy punctuation.
- Accessibility numbers (contrast, target size) are checked where the file gives the values;
  the full audit stays with a dedicated skill.

A team turns a rule off by id, changes its grade, or adds its own entries in `product.yaml`. An
exception accepted for one screen is recorded with its reason, the way `lint` records one today,
and `review` drops a finding the record covers and says how many it dropped.

### What `review` reports

- Two tracks under separate headings: rule violations found by the scripts, usability findings
  judged by the agent. They rest on different kinds of evidence and are never merged into one count.
- Every usability finding carries: criterion id, the frame and node it is on, a capture or a
  measured value, the spec entry it touches where there is one, severity, and the fix as a decision
  — the recommended change, the other option, and what happens if it is left.
- Something that looks wrong and matches no criterion is listed as an *observation* with no grade.
  Three of the same observation across runs is the cue to propose a new criterion; the plugin never
  adds one by itself.
- Before recommending that something be removed or hidden, `review` reads the spec entry's
  background and says where that job would be done instead.
- The report ends with what was not looked at and why, as `design-qa` does today.

## Defects folded in

Found by the 2026-12-25 review and fixed where the skill is rebuilt, not before:

- Component default residue is blocking and has no repair owner → `draw` owns it.
- The common-page annotation rule differs between `prep`, `draw` and `lint` → one statement in `draw`, read by `review`.
- `design-qa` is told to read numbers from a pinned version that can only be read as an image → `verify` says which values come from the image and which from the live file, and marks the second.
- `tokens` both stops at a scan and sends a scan-only request to `lint` → detection is `review`'s, binding is `draw`'s.
- `read` names a config key it has no way to look up → not carried over.
- The spec's table names differ between the example config and the skill → one set, in `plan`.
- `release-notes` restates the write-blocking rules `verification.md` owns → not carried over.
- `log` keeps natural-language triggers while model invocation is off → the description says how it runs.
- Overlapping triggers (`lint`/`design-qa`/`qa`, `tokens`/`lint`) → rewritten once for nine skills, each phrase owned by one.
- `_common/README.md` states a skill count and lists half the scripts → regenerated, no count.

## Order of work

Each step is its own PR and passes `verify-all`.

All of it lands on one long-lived branch through stacked PRs and reaches `main` once, at step 6
**(call)**. `main` keeps shipping `fig` and `pm` until then, and both READMEs change once.

1. Rework `tools/verify.py` so no plugin name is written into it and it checks
   `product` beside the other two while the marketplace does not list it yet; rewrite the root `CLAUDE.md` rule named under *Constraints*.
   Then scaffold `plugins/product`: one `_common`, the sorted defaults, the criteria format and
   Tier 1 with all seven fields, the override lookup, and tests for the lookup. No skill moves yet.
2. `review`, built first because it is the new part and the one the rest lean on: the rules track
   from `lint`, then the usability track, proved on a fixture file with seeded problems.
3. `draw`, then `sketch`.
4. `plan`, `task`, `log`, `deck`.
5. `build`, `verify`.
6. Remove `plugins/fig` and `plugins/pm` and their `marketplace.json` entries, leaving a notice in
   the root READMEs and a last line in each CHANGELOG; the old versions remain in the tags
   **(call)**. Release 1.0.0, and bring every outside surface current in the same release: both root READMEs and their pictures, the plugin README, the GitHub release, the
   plugin-directory submission made on 2026-11-05 under the old names, the portfolio page, and the
   author's personal skills and settings that name `/fig:` or `/pm:` commands.

## Done when

- On a machine with no config file, `/product:review <figma url>` runs and reports.
- On the fixture file, `review` finds every seeded rule violation, by test.
- The usability track is judged by an agent and cannot be a CI test. It is proved by a recorded
  run: a fixture with seeded problems, the expected findings written beforehand, and the run's
  report kept beside them, made on the machine with an editing seat. CI tests what is mechanical —
  loading criteria, turning one off, the report's shape **(call)**.
- A `product.yaml` that turns one criterion off removes exactly that criterion's findings.
- No file under `plugins/product` matches the team-strings list.
- Nine skills, `verify-all` green, both READMEs describing the same thing.

## Left to the builder

- How the fixture file is made and where its seeded problems are recorded.
- Which existing tests move unchanged and which are rewritten for the new paths.
- The exact key names in `product.yaml`, kept as close to today's as the merge allows.
- Whether a mode is an argument or is read from the request, skill by skill.
- The wording of the freeze notice and the release title.

## Calls made for the author

Change any of these by saying so; none is built on yet.

1. Plugin name `product`, version `1.0.0`.
2. `fig` and `pm` leave the marketplace when 1.0.0 ships rather than living on beside it.
3. One override file, `product.yaml`.
4. Token binding moves into `draw`; `log-review` becomes a mode of `log`.
5. Tier 2 is three NN/g heuristics at warning grade.
6. Curation of the criteria: of twenty candidates, seventeen are Tier 1 rules, two became
   procedure (`review` checks where a removed job goes; `draw` uses real or plainly fake data),
   and one is product-specific and ships only as an example.
7. `review` is built first.
8. A 200-line ceiling per `SKILL.md`.
9. No interview before 1.0.0; criteria grow from repeated observations.
10. Every usability criterion starts at warning grade.
11. Defaults are sorted from the author's private settings by the "without naming a product" test.
12. One long-lived branch, merged to `main` once; `fig` and `pm` folders removed at 1.0.0.
13. The old config files are not read and are carried over once by hand; the shared-config hook is removed.
14. The usability track is proved by a recorded run, not a CI test.

## Appendix — Tier 1 criteria

Every source with a link was opened.

| id | Rule | Source |
|---|---|---|
| `empty-state-group` | An empty state keeps its picture, message and action together, centred as one group | author's decision, 2026-11; [proximity](https://www.nngroup.com/articles/gestalt-proximity/) |
| `control-follows-motion` | A control for a physical axis is laid out along that axis | author's decision, 2026-09; [natural mappings](https://www.nngroup.com/articles/natural-mappings/) |
| `grid-before-fill` | Empty space is not removed by breaking the outer alignment of columns; a shared frame is re-measured on every screen that uses it | author's decision, 2026-09 |
| `extend-existing-surface` | A new kind of item goes where its kind already appears; a new place needs a written reason | author's decision, 2026-09; [consistency and standards](https://www.nngroup.com/articles/ten-usability-heuristics/) |
| `field-name-is-value-name` | A field is named for its value, in the word used elsewhere on screen; explanation goes to help text; one meaning has one name | author's decision, 2026-12; consistency, match with the real world (same article) |
| `field-needs-writer-and-reader` | A field with no confirmed person who fills it and no confirmed place it is read does not go in | author's decision, 2026-12; aesthetic and minimalist design (same article) |
| `dependent-default` | An input whose floor comes from another field is filled with that floor, and a value a person raised is left alone | author's decision, 2026-11; error prevention (same article) |
| `validate-on-leave` | A field is checked when focus leaves it; the space for its error line is reserved so the row height holds | author's decision, 2026-11; help users recognize and recover from errors (same article) |
| `same-info-same-form` | The same information is drawn with the same part and colour in a list and its detail; a status badge is not repeated on every item | author's decision, 2026-12; consistency (same article) |
| `standard-button-names` | A button takes the conventional name for its action; an entry point is named for its purpose and its methods sit in the menu under it | author's decision, 2026-12; consistency (same article) |
| `label-collision` | A proposed label is checked against the labels already on that screen and against precedent in the file | author's decision, 2026-10 |
| `removal-sweeps-dependents` | When a feature is removed or moved, each element that depended on it is re-justified or removed with it | author's decision, 2026-12 |
| `state-has-an-exit` | A state meant to pass states how it ends as well as how it starts, including when the signal never comes | author's decision, 2026-10; visibility of system status (same article) |
| `business-words` | Field names, options and buttons are noun phrases in the words the work uses; guidance and errors are one plain sentence | author's decision, 2026-10; match with the real world (same article) |
| `short-placeholder` | A placeholder is one example; guidance is one line saying what to do; what the screen handles itself is not explained | author's decision, 2026-10 |
| `help-from-users-view` | Help text rests only on what that screen's user can see or do | author's decision, 2026-09 |
| `ko-punctuation` (Korean pack) | Screen copy does not join items with a spaced middle dot or put a dash inside a sentence | author's decision, 2026-10; [Korean orthography, punctuation appendix](https://korean.go.kr/kornorms/regltn/regltnView.do?regltn_code=0001), clauses 5 and 15 |
