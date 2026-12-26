---
name: prd
description: Writes or extends the spec, the document that says what to build, from the material you have, with a recommended answer in every gap, checked for contradictions and missing cases, in markdown files by default or in a repo or Notion by setting. Triggers - "/product:prd", "write the spec", "write the PRD", "add a feature entry", "add a user group", "기획서 써줘", "PRD 작성", "PRD 보강", "기능 항목 추가", "사용자 그룹 추가".
allowed-tools: AskUserQuestion, Read, Write, Edit, Bash, Glob, Grep, Agent, WebSearch, WebFetch, mcp__plugin_figma_figma__get_metadata, mcp__claude_ai_Slack__slack_read_thread, mcp__claude_ai_Slack__slack_read_channel, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-search, mcp__claude_ai_Notion__notion-duplicate-page, mcp__claude_ai_Notion__notion-create-pages, mcp__claude_ai_Notion__notion-update-page, mcp__claude_ai_Notion__notion-query-data-sources
---

# product:prd — the document that says what to build

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own: stop and say the whole plugin is needed, rather than improvising what the scripts do.

The material is read first and turned into a **recommended answer** for every gap. The person takes them all with one "go", or writes a different answer to any of them.

**It is read by people who cannot open the code**: whoever draws the screens, settles the scope, runs the product. A requirement is worth what its sentence is worth to them.

| Document | Holds | Read |
|---|---|---|
| [`entries.md`](entries.md) | What one entry is, what each part of the spec holds, how long it may be | before drafting |
| [`voice.md`](voice.md) | The language it comes out in | before drafting, and at check 2 |
| [`coherence.md`](coherence.md) | Reading it for contradictions, missing cases and what engineering will ask | at check 8 |
| [`publish.md`](publish.md) | Where it is written, and how | at the preview |

## When to invoke

- The requirements of a new product or feature, for the first time
- Adding entries to a spec, or bringing it in line with what shipped
- Material exists (notes, designs, a thread) and no document does

## When NOT to invoke

- Agreeing how a screen looks or works, before anything is settled → `/product:wireframe`
- Drawing what the spec describes → `/product:design`, which takes its words from the published spec
- Finding out what is wrong with a spec that is there, or whether its design and its tasks still follow it → `/product:review`
- Writing down or filing a task → `/product:task`
- Checking a running build against what was asked → `/product:qa`

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py
```

A non-zero exit prints one line: show it and stop. With no settings file it writes `./docs/prd/<product>.md`, relative to the folder it runs in. `prd.target` picks the place: `markdown` files, `git` (the same files on a branch), `notion`; null asks.

A null setting skips what it governs. Say what was skipped.

## Procedure

**1. New or extend.** Settle it from the request. To extend, read the document first and show what is there and what will change. **Touch only what was asked for**: other problems are reported, not fixed.

**2. Gather.** Ask once what to start from, offering the places switched on in `sources` (`design`, `repo`, `docs`, `chat`). Read what comes back at once, without asking. A chat thread is read with the calls of the adapter for `sources.chat_type`. Look for what exists before making anything: earlier specs, research, personas, domains. One failed search is not "nothing there". Then:

- `prd.notion.reference_docs`, where set, are read for tone and format
- **A report of `/product:research` is evidence, not a decision.** A theme goes in as its sentence with its counts and the report's path. A reading marked as Claude's carries `prd.assumption_label`, and what stands under what the study cannot say stays open. Its records are not opened or copied
- **A wireframe agreed in this conversation is settled material.** Its decision table goes in as decided, not asked again
- **Domains**: as many as `prd.domains.range`, not overlapping. A spec of one feature has the one domain it belongs to. With `prd.domains.align_with_design` on and a design file at hand, they follow its pages, and the file wins over the count

**3. Decide the entries**, by the unit test in `entries.md`, before writing any. List them for the person.

**4. Draft**, with every slot filled. Your own inference carries `prd.assumption_label`. What the material cannot settle carries `prd.tbd_label`, **who decides it and by when**.

- **Resolve ambiguity into a definition.** Anything the material, the context or precedent can decide is written as a value. Never 'appropriately', 'as needed', 'and so on', 'for now', 'about'. A hedge is a value nobody has written down yet
- **Four things are never left blank**: the unit something is judged, counted or sent in; the fields of a filter, a search and a sort, with a list's default order and its tie-break; how a 'representative' or a 'priority' is picked; how a state changes and how it recovers
- **A new feature entry is checked against precedent**, where `prd.precedent.enabled` is on: `prd.precedent.archive_dir` first, then the services in `prd.precedent.reference_sources`, then the web. A service not connected is skipped and named. Precedent is a shape to compare, never a fact about that product's rules, and never reopens what this team decided. It goes into the recommendation, and into the entry's references as a `Precedent —` line

**5. Ask about the gaps in one pass**, each with a recommendation from the material, so a short answer finishes it. Drop what is already answered and say which. Put each question in the reader's words with one concrete case. **Then ask of each recommendation what adopting it would raise next**, and put that in the same pass: agree that something can be deleted, and two decisions appear that were on no form.

**6. Check**, writing nothing. Anything caught goes back to step 4.

1. **Terms**: a word from `prd.forbidden_terms` is rewritten in the product's words. **It may stay where the terms table defines it**: a product that sells tokens has to say so
2. **Voice**: every sentence, cell and open item against `voice.md`. Change the sentence, never the decision
3. **Shape**: every part `entries.md` names is there, in order, holding only what its row says
4. **Length and repetition**: the budgets in `entries.md`. Each fact once per entry; a rule two entries state moves to a policy entry. In a spec being extended, only what this change writes
5. **Evidence**: no fact, quote or number without a source
6. **Completeness**: no empty part; every blank is a TBD with an owner
7. **Vagueness**: the words and the four blanks of step 4. A TBD the material could have settled does not pass
8. **Coherence**: `coherence.md`, every item in order; what engineering will ask; and two fresh readers where an entry is new or behaves differently
9. **Language**: `meta.language`, and `prd.emoji`

**7. Preview and go.** Show the full text, **where it goes**, and what is **added, changed and deleted**, with the change-log line where the document keeps one. Close with `shall I proceed? (go / changes)`. A go covers what was shown. Not everything at once: the skeleton, then the user groups, then the entries a domain at a time.

**8. Write**, reading [`publish.md`](publish.md) for the target. Read back what was written.

## Ends with

```
[written]   the file or page, and the entries added or changed, by number
[settled]   what the interview decided
[open]      each TBD with its owner; engineering's apart, since they are the ones to raise first
[skipped]   settings that were null, sources not reached, checks that did not run
```

## Constraints

- Nothing is written before a go, a local file included
- No entry next to the one asked about is improved unasked
- No fact, quote, number or link is invented
- A decision is never dropped to make an entry shorter
