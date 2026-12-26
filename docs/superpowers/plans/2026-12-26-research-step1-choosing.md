# `/product:research`, step 1: choosing the method

**Goal:** the skill can take a request as far as a chosen, explained set of methods, and a recorded run shows whether the choice is any good.

**Spec:** `docs/design/2026-12-26-research-skill.md`, *Order of work* 1 and 2. Steps 3 to 5 get a plan of their own, once this one has shown that the choice works.

**Architecture:** the pool is read by `methods.py`, which borrows its config lookup and its file parser from `criteria.py`. `SKILL.md` holds the decision, the questions and the choice.

## Constraints

- Four methods only: `interview`, `field-observation`, `log-analysis`, `survey`
- Every number in a method file has its condition and its source beside it
- Settings that no built step reads are not added yet: only `research.dir` and `research.methods`
- The skill says that it stops at the study plan. It promises no kit and no report
- The expectation of the run is committed before the skill, and not changed afterwards
- Nothing is pushed

## Tasks

1. **Expectation.** `skills/research/proof/README.md`. Commit
2. **The reader.** `tools/test/methods.test.py` first, seen to fail; then `criteria.py` takes the block and the sections as arguments, and `methods.py` uses them. `python3 methods.py` prints `{"methods": [{id, group, shows, tells, phase, meets_users, run_by, file, good_for, cannot, source}]}`; `--check` names faults. Exit 0 done, 1 a file cannot be used, 2 a setting names a method that is not there
3. **Four method files and `methods/README.md`**, passing `--check`
4. **`SKILL.md`**, steps 1 to 3, with `tools/test/research-skill.test.py`
5. **Settings and documents**: `defaults.yaml`, the table, `product.example.yaml`, the three READMEs, changelog, version
6. **The run.** Each request to an agent that has not seen the expectation; the same requests to one without the skill. Record what failed. If the choice is not good, stop and say so

## Inputs most likely to break it

| Input | Expected | Held by |
|---|---|---|
| The person names the method themselves, and it does not fit the question | The skill says so before it follows | Run, request 4 |
| A team's own method with the id of a shipped one | Refused, both files named | Test |
| Every method that fits is switched off | Says that the pool has none, and what is missing | Test of the text |
| A number in a method file with no source | `--check` names the line | Test |
| No `product.yaml` | Runs | Test |
