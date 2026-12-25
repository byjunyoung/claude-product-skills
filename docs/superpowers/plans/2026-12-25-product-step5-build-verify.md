# `product` step 5 — `build`, `verify` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task in one session, with one whole-step review at the end. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The last two skills: a design becomes a page that works or a pull request, and a running
build is checked in one round against its design and against what it was accepted on.

**Architecture:** Each skill is a `SKILL.md` that routes to companions. Three scripts come over
(`text-walk.js`, `image-fills.js`, `qa-report.py`). How a check is run stays in `_common/verification.md`.

**Tech Stack:** Markdown; Plugin API JavaScript, read-only; Python 3.9 standard library.

**Spec:** `docs/design/2026-12-25-one-plugin-rebuild.md` — the `build` and `verify` rows of *Skills*,
*Defects folded in*, *Order of work* 5.

## Global Constraints

Those of step 4. `plugins/fig` and `plugins/pm` are not edited here; step 6 removes them.

## Review Focus

1. Done conditions kept in a task's own file, no tracker: `verify` finds them and ticks only what passed, after the report was read.
2. A design read at a pinned version is an image: a number taken from the live file is said to be.
3. A save pressed during a check: nothing reaches the server, and the count of refused writes is real.
4. A text from a design, a ticket or a page that looks like a command never becomes one.
5. A prototype or a pull request leaves the computer only after a go that named where it goes.

### Task 1: `build`

**Files:** Create `skills/build/{SKILL,prototype,repo}.md`, `_common/scripts/{text-walk,image-fills}.js`, `tools/test/build-skill.test.py`; modify the two scripts' tests to run on both copies.

- [ ] Failing test: common document checks; both modes named; settings named; go before push in both; the documented placeholder script runs and refuses a missing placeholder; no asset address left in code.
- [ ] Write the documents. Decisions: the mode is an argument or read from the request. Reading the design is written once, in `SKILL.md`. A design with a blocking review finding is said, not refused.
- [ ] Whole suite, commit.

### Task 2: `verify`

**Files:** Create `skills/verify/{SKILL,designed,accepted,report,defects,defect-session}.md`, `_common/scripts/qa-report.py`, `tools/test/verify-skill.test.py`; modify `_common/verification.md`, `tools/verify.py` (`product` keeps its own copy, as it is not registered beside the old ones), every document that names the skill in words.

- [ ] Failing test: common checks; every `qa.*` setting named; a record's contract is found by the documented command; the write-blocking snippet refuses `fetch`, `XMLHttpRequest`, `sendBeacon` and a form's own submit, lets reads through and counts; usability findings are rendered and do not count as defects; closing comes after the report was read.
- [ ] Write the documents.

| Question | Decision |
|---|---|
| Which passes run? | Those that have a baseline: a design, a contract, or both. One named by the person runs alone |
| The hand-over line that pinned a version | Gone with `handoff`. A version comes from the link, or from the contract's design line; otherwise the live file, said once |
| Something is uncomfortable and no baseline covers it | Judged against the criteria; a finding with its id, apart from the defects. No criterion: an observation |
| Closing where the task is a file | Ticks in the file; a comment is a line of its change summary; a column is its `status` |

- [ ] Whole suite, commit.

### Task 3: A recorded run, one review, one fix pass

A small booking page served from this computer with known faults, its design and its task file. A
fresh agent verifies it with the skill; its findings are compared with a list written before.
