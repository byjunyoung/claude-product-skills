---
name: review
description: Reviews a Figma design page read-only before it goes to engineering or right after something wrote to it, in two tracks — rule violations the scripts measure and usability findings judged against written criteria — and ends in a verdict of PASS, GATE PASS or BLOCKED. Triggers - "/product:review", "review this design", "audit this page", "is this ready to build", "which colours are hand-typed", "디자인 검토해줘", "검수해줘", "사용성 검토", "규칙 위반 검사해줘", "개발 넘겨도 되는지 봐줘".
allowed-tools: AskUserQuestion, Bash, Read, Edit, Write, mcp__plugin_figma_figma__use_figma, mcp__plugin_figma_figma__get_metadata, mcp__plugin_figma_figma__get_screenshot, mcp__claude_ai_Notion__notion-fetch
---

# product:review — two tracks and a verdict, read-only

**Part of a plugin.** The scripts and criteria this skill reads ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own — stop and say the plugin itself is needed, rather than improvising what the scripts or the criteria say.

Takes one design page and answers one question: **can this be built as it stands?** It looks twice, on two kinds of evidence.

```
rules      scripts measure the file      placement, arrows, component defaults, colours off their tokens
usability  the agent judges the screen   against the written criteria, one finding per broken rule
-------------------------------------------------------------------------------------------------
verdict    PASS · GATE PASS · BLOCKED
```

**Why two tracks, kept apart**: a measured violation is true or false, and a judged one is argued from a rule. Reported as one list, the judged ones borrow certainty they do not have and the measured ones look like opinions. So they are run, listed and counted separately, and only the verdict reads both.

**Why it only detects**: detection and repair are separate jobs. A check that also fixes is skipped when the fix is not wanted, and a fix made while checking has had no check of its own. Everything this skill finds is repaired elsewhere, behind that work's own go.

**Zero writes to the file.** `use_figma` runs read-only scripts that `return` a report and never change a node. Load `figma:figma-use` before calling `use_figma`. The only things this skill ever writes are on disk, and only when asked: an exception the person records, and observations the person chooses to keep (step 5).

## When to invoke

- "review this design", "audit this page", "check for rule violations", "is this ready to build" — on its own
- **Right after anything wrote to the canvas** — frames created, duplicated or moved, arrows drawn or redrawn, a page tidied. A clone or a move is the main cause of frames left loose on the page or outside their section, and a screenshot of one frame catches neither
- **Right after a screen was built by duplicating another** — the component defaults a copy carries over are found by measurement alone; the eye keeps missing them
- "which colours here are typed by hand?", "what would binding change?" — a scan, answered by the rules track without binding anything (`rules.md`, *Running it*)
- Before a design is given to engineering: `BLOCKED` is the reason not to

## When NOT to invoke

- Repairing anything it finds — tidying a page, redrawing arrows, resetting an instance, binding colours to tokens. Those are writes, and belong to `/product:draw`
- Drawing a screen → `/product:draw`. Agreeing its direction before one is drawn → `/product:sketch`
- Writing or correcting the spec the screens are read against → `/product:plan`
- Checking a running build against the design — that is the skill that verifies, and it reads a dev or staging server, not only the file
- A general critique with no file to read. This skill judges a Figma page against written criteria; an opinion on a screenshot is a different conversation

## Inputs

- `figma_url` (required): the page to review. For several pages, split the calls per page and run them in parallel
- `track` (optional): `rules`, `usability`, or both. Omitted, both run. Within the rules track the narrower scopes still work: `structure`, `flow`, `components`, `tokens`
- `section` (optional): a section link or a section name. Only that section and the sections nested in it are reviewed, at any depth. A link carries the section's id in `node-id` (Figma writes `1-2` for `1:2`; use `1:2`). A link to a frame or another node inside a section is resolved to the section holding it — its nearest SECTION ancestor, read with a read-only call before anything runs — and the report names that section. A node in no section narrows nothing, so ask whether the whole page was meant. A name that matches no section, or several, is asked about rather than chosen
- `reference_page` (optional): an existing production page to derive component usage from. Omitted, the page in the same file that uses the most of the same components is chosen

## Where the rules come from

Nothing is written into this document. Patterns, tolerances, the state lists and the criteria's switches all come from the settings, in three layers:

```
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --js <fileKey>
```

`defaults.yaml` in the plugin → `~/.claude/product.yaml` → `./product.yaml`, each covering the one before, then the file's own block under `files.<fileKey>`. With no `product.yaml` at all the review still runs, on the defaults, and the report's header says `defaults only`.

- **A setting of `null` skips its check**, and the report lists the skipped checks under *Not looked at*
- **A mistake in `product.yaml` stops the lookup** with one line naming the file and the setting. Show that line and stop; do not review on half a config
- The usability criteria are files under `${CLAUDE_PLUGIN_ROOT}/criteria/`, one rule each, and `${CLAUDE_PLUGIN_ROOT}/criteria/README.md` says how a team switches one off, regrades it or adds its own

## Procedure

1. **Settle the page and resolve the config.** Take the file key and the page from the URL, resolve `section` to one section id where it was given, and get `CFG` for that file key. A lookup that exits non-zero ends the run with its message.
2. **Rules track** — follow `rules.md`: run the four read-only scripts, judge the required states (✋), and confirm anything suspected on a screenshot of the whole section. Skip this step when `track` is `usability`.
3. **Usability track** — follow `usability.md`: load the criteria for this file, read each section's screens, judge each criterion where it applies, and write each finding with its seven parts. Skip this step when `track` is `rules` or one of its narrower scopes.
4. **Report** — follow `report.md`: Rules, then Usability, then what was excepted, what could not be looked at and why, and the verdict with one count line per track.
5. **Only if asked, write.** An exception the person names, or observations the person chooses to keep, each behind a preview and a go, and never into Figma. Then re-run what produced the finding and show the result.

The two tracks read the same page and do not depend on each other, so their calls can go out together. A track that fails — a script error, a criteria file at fault — is reported as failed, with its message; the other track's findings still stand, and no verdict is given.

## Constraints

- **Never a clean result from one frame's screenshot.** Measured metadata first, a screenshot of the whole section second. A frame rendered alone cannot show a parent or canvas-position error
- **Never a finding without its evidence.** A rules finding is what a script returned, with its grade read from the result. A usability finding names its criterion, its node and what was seen. Neither is inferred from a name or a guess
- **Never a guess where something could not be judged.** An interaction, a state nobody drew, a spec that was not found: each goes under *Not looked at*, with the reason
- **Grades are read, not decided.** A script sets a rules finding's grade; a criterion's `severity`, as the settings left it, sets a usability finding's. Every shipped criterion is a `warning` until a team raises it, so on the defaults only the rules track can block
- **One verdict, two counts.** The tracks are never summed, and an observation never changes the verdict
- **Nothing is proposed that was not asked for** — no exception, no new criterion written anywhere, no repair. The report says which job repairs each finding and stops there

## Notes

- This skill answers "what is wrong, and how sure are we". Why a screen should be laid out or connected a certain way is in the comments of `defaults.yaml` and in each criterion's *Why*
- The proof that it finds what it should is under `proof/`: the rules track by test, the usability track by a recorded run on a page with known problems
