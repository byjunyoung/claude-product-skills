# draft — a request source into a task's context table

Takes a **request source** — a chat thread, a document, a conversation someone relayed — and fills the context table of a task record. It sorts what was said into the rows your team uses, and keeps **fact, inference, and undecided** visibly apart. With no existing record it creates one; with one that exists it fills only what is empty. Filing the task in an engineering tracker is out of scope — that is `/pm:task publish`. The one exception is a team that keeps its tasks in the tracker alone: there the ticket is the record, and this mode files it — *The tracker alone*, at the end.

## Principles

- **Write only from what you were given. Never invent.** Every cell traces to something in the source. A cell you cannot fill is filled **by asking, or left empty** — not by guessing. Interpretation you added while sorting carries `labels.assumption`; what nobody has settled carries `labels.tbd`.
- **Properties are confirmed, not chosen.** Infer a recommendation for each property from the source, then let the user pick it in one short `AskUserQuestion` round. Never settle a property silently.
- **Product language.** No engineering vocabulary. Write as far as *what* is being asked for; *how* is undecided or delegated.
- **Cells are short.** A context table is a list of items, not a description. The sentence rules are in section 2.
- **Provisional stays provisional.** If whether to build the thing at all is still open, the scope rows are provisional and the preview says so.
- **Finished work stays finished.** A request that changes or adds to a task already closed becomes a new task that links back to it, never a reopened one. Reopening hides the follow-up inside a record whose history says it was done, and the count of work stops showing what was actually asked for.

## Configuration

Resolved as *Config* in `SKILL.md` says — `draft` needs `task.record.ref`, and no tracker.

`task.record.type` decides where the record lives, `task.context_rows` names the rows, and `task.properties` lists the values a record can take. Nothing is written into this document. A `null` means that lookup is skipped — say so in the result rather than stopping.

## Input and mode

What it takes: ① the source (a link or pasted content) ② optionally, an existing task record's URL.

    no record URL                  → [create]  make a record and fill the table
    record URL, empty cells        → [fill]    fill only the empty cells
    record URL, cells to revise    → [revise]  rewrite filled cells from new information

Fill and revise can happen in one run — empty cells get filled, and only the filled cells that new information actually touches get revised. If no source came in, ask which kind it is before anything else.

## 1. Read the source (zero writes)

Branch on the kind of link and read it. Do this first, without asking.

- **A chat thread** — read the whole thread, parent and replies, so the shape of the discussion is visible, not just the last message. For a threaded platform, resolve the thread root before reading. Attached images and video count only as filenames and context. The calls for the tool the link belongs to are in its source adapter — `adapter.py --kind sources --type slack --role chat` for a Slack permalink, the type from the link's domain or `sources.chat_type`. Exit 3 means no adapter for that tool: stop and say so rather than improvising the read. Where the adapter's read is not available in this session — the connector is absent, or its call fails on access — say so in one line, ask for the thread pasted as text, and go on from the paste. The same holds where that read is still marked `(unverified)`: a failed marked read keeps its mark and falls back to the paste rather than stopping the run (*`(unverified)` marks* in `SKILL.md`). The Request source row keeps the link.
- **A document page** — fetch the body.
- **Anything else** (a design link, pasted text) — take what you were given as the evidence.

## 2. Sort into the context table

Sort what you read into `task.context_rows`. Leave a row empty where nothing applies. The default rows and what belongs in each:

| Row | What goes in |
|---|---|
| Request source | The original link. In create mode, the link you were handed |
| Initial request | What is being asked for, in a sentence or two. Name who asked |
| Background (AS-IS) | Why the request came up — the incident, the symptom, the current limit. Dates and figures exactly as the source has them, and only if the source has them |
| Goal (TO-BE) | What should be different afterwards |
| Scope In | What this piece of work covers. Marked provisional if it is |
| Scope Out | What is being split off or deferred, grounded in something the source actually says |
| Undecided | The open decisions, with an owner where there is one |

- Break several items inside a cell onto their own lines, led by `cell.bullet`.
- **Do not invent a row the source does not support.** If a core row comes out empty, **ask** and fill it; what is still unsettled stays as `labels.tbd`. Peripheral rows may stay empty. Keep "not yet sorted", "not yet decided", and "does not exist" distinct from each other.

### Cell sentences — short and dry

A context table is scanned. Write items, not prose.

- One item per line, around `cell.max_chars`. Two clauses in a row means cut it
- End on a noun, no full stop
- Cut passive constructions and parenthetical insertions
- Attach an owner with `cell.owner_marker`, e.g. `confirm — engineering`
- The Undecided row is one line of the issue plus `labels.tbd`. Do not explain why it is undecided

| Drifting draft | Fixed |
|---|---|
| A and B are paired but C has no corresponding entry, so it is not confirmed which of them is in a usable state | A·B paired, C missing |
| A re-examination of the existing policy is required at this time | existing policy needs re-examination |
| That item requires confirmation through the engineering team | confirm — engineering |
| A decision on whether to do X as Y or as Z has not yet been made | X as Y or Z — TBD |

Finer points of style follow whatever writing standard applies where it is being written.

## 3. Preview → "go"

Show the target and the table as markdown. In create mode, show the properties you settled by interview **in the same preview**, and close the whole thing once with `shall I proceed? (go / changes)`. Where assumptions, provisional scope, or TBDs are mixed in, say so at the end of the preview.

## 4. Apply

### Fill

Replace the empty cells row by row, matching on the row label. A request-source row that is already filled is never touched.

### Revise

Rewrite a filled cell **only where new information arrived** — another source, a conversation, a decision. Never change existing content without evidence.

- Touch only the cells that change. Everything else, including the source row, stays.
- Move a newly settled fact into the row it now belongs in — something that was Undecided becomes Background or Scope, and comes out of Undecided. A resolved TBD is deleted.
- For a source that is not a link, note the origin in the cell itself.
- Preview a **per-cell before → after diff**, then go. Replace narrowly — the changed substring, not the whole row — and avoid matching on lines containing characters your document tool treats specially.

### Create

Before creating, look for a record that already carries the source link — only where the source is a link: pasted text has none, and an empty pattern matches every file. For a markdown record: `grep -rlF "{link}" {task.record.ref}`; a folder that does not exist yet means no match, not an error. For any other type, the adapter's search. Where one is found and is still open, offer fill or revise on it instead. Where it is closed — the record finished or archived, or the ticket it links to closed — do not offer to reopen it: create a new record, put the closed one's link in the Request source row beside the new source, and say in the preview which closed task this follows on from. The same holds when the source itself is a closed task's link, or names one as the thing to change.

Create the record in `task.record`, writing properties and body in a single write.

**Properties** — infer a recommendation from the source, then confirm them **in one grouped `AskUserQuestion`**. Never settle silently. A property with no basis for a recommendation is asked plain, and if it is still unsettled, left empty.

| Property | Value |
|---|---|
| Title | A noun phrase naming the work, by the title rules in `SKILL.md` — in the grammar the list's other records already use, read before writing one. Short, confirmed with the user |
| Project | One of `task.properties.projects`, recommended from context. Empty list means ask |
| Group | The feature grouping. Interview when unsure |
| Assignee | `task.properties.default_assignee`, or ask |
| Priority | One of `task.properties.priority` |
| Status | `task.properties.status_initial` |
| Version | `task.properties.version_unset`, where `task.properties.version` is named. A new record has no ticket and so no milestone to copy — not asked |
| Link to mirror | Left empty — `/pm:task publish` fills it |

**Markdown records** (`task.record.type` is `markdown`) are one call, with each property as `--set` under the lower-case key the record shape in `trackers/markdown.md` uses, and each context row as `--row`, in `task.context_rows` order. Report the printed path.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py new --dir {task.record.ref} \
  --title "{title}" --set project="{project}" --set status="{task.properties.status_initial}" \
  --set priority="{priority}" \
  --link-key {task.link_property} \
  --row "Request source={source}" --row "Initial request={text}"
```

Every other type: the calls are in the record's adapter — *Adapters* in `SKILL.md` says how to find it, and what to do when there is none.

**Read the tracker's own schema immediately before writing** and match the option names it currently has. Never trust option values pinned in this document or in the config — they drift.

**The body skeleton**, where `task.record.type` is `notion`, comes from `task.notion.body_template` where one is set. Where it is `null`, write the context table alone and say that no template was applied. Some tools do not apply a database template automatically, which is why the skeleton is written explicitly rather than assumed.

On Notion, write the context table in tag form with widths — the row-name column narrow and the content column taking the rest, e.g. 160 / 560 — and break a cell's items with `<br />`, each led by `cell.bullet`. The form is under *Things that bite* in `_common/trackers/notion.md`.

## 5. Verify

Read the record back — for a markdown record, `markdown-tracker.py list --dir {task.record.ref}` — and confirm the rows landed as intended and the table structure is intact. Report it in one line. In create mode, include the new record's URL.

## The tracker alone

Where `task.record.type` is `none` and a tracker is attached (`SKILL.md`, *The tracker alone*), there is no record to create, so the context rows become a ticket. Steps 1 and 2 run as written: the source is read and sorted into `task.context_rows`, fact, inference and undecided kept apart. The table is then the working material of this run, shown in the preview — it is not written anywhere as a table.

**Before step 3, read what `publish` reads:** the mirror's adapter, the rule document and the ticket template (`SKILL.md`, *The tracker's own rules*), then `filing.md`.

**Look for the ticket already there.** Where the source is a link, search the tracker for an open ticket that carries it, the way the adapter says. One that is open → offer to fill or revise that ticket instead. One that is closed → a new ticket that names it, never a reopened one (*Finished work stays finished*).

**The rows go into the sections the ticket already has.** A ticket's shape is the template's, and no heading is written that the template does not have (`publish.md`, step 5). So each row lands in the slot `task.ticket.sections` gives it:

| Row | Where it goes |
|---|---|
| Request source | A line in the links section (`sections.links`), the link as given |
| Initial request · Background · Goal | The summary (`sections.summary`), in two or three sentences: what is asked and why |
| Scope In · Scope Out | The same summary, as the boundary — what this ticket covers and where it stops |
| Undecided | One line each among the done conditions (`sections.done`), led by `labels.tbd`, with the owner where there is one. An open decision is something this task has to close |

A row that came out empty writes nothing. `labels.assumption` stays on any sentence that carries interpretation. The rest of the task's own done conditions are drafted as `publish.md` says under *A task's own done conditions are not the contract*.

**Properties** are confirmed in one grouped `AskUserQuestion`, as in *Create* above, read the way `SKILL.md` says a tracker-alone config reads: project and priority are the options `task.label_map` maps, the assignee is a username, the status is the column in `task.properties.status_initial`. The version is not asked — it follows the parent.

**The parent is resolved before the preview** — `filing.md`, *Resolve the parent*. Where one has to be created, that is its own preview → go, and it comes first.

**The preview** is the ticket preview of `publish.md` step 6, cut to what applies — repo, parent, title, labels with their source, assignee, column, dates, template, the body in full — with the context table above it, so what was sorted and where it went can be read together. Assumptions, provisional scope and TBDs are named at the end. One `shall I proceed? (go / changes)`.

**Apply** follows `filing.md`: *Labels*, *Create* with its duplicate check, *Milestone*, *Attach to the board*. Nothing is written back, because there is nowhere to write it. **Verify** by reading the ticket back — body, labels, parent, board fields — and report its url.

**The contract is not written here.** With `task.contract.level: task`, say that the ticket still needs `/pm:task publish <ticket>` before work starts; with `parent`, say whether the parent already has a contract, and name `/pm:task publish <ticket> --contract` where it does not.

**Fill and revise** take a ticket url as the existing record. Read its body, show a per-section before → after, and on "go" edit only the sections that change — reading before overwriting, as the adapter says. A ticked box is never unticked and a line somebody else wrote is never reworded for style.

## When NOT to invoke

- Filing the task in an engineering tracker → `/pm:task publish`
- Reconciling many tasks across two trackers → `/pm:task sync`
- Writing the requirements themselves → `/pm:prd`
- Auditing a design file → `/fig:lint`
