# Tracker adapters — what one file has to answer

The skills here do not know any tracker. They know a **record** (where a task is planned) and
a **mirror** (where engineering tracks it), and they read the calls for each from one file:
`trackers/<type>.md`, where `<type>` is the word the config uses in `task.record.type` or
`task.mirror.type`. A team with one tool for both keeps `task.record.type: none` and names the
tool as the mirror; that file then answers a few more questions, listed below. Notion, GitHub and
markdown ship. Anything else is a file somebody writes, starting from [`_template.md`](_template.md).

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --kind trackers --type linear
```

That prints the file to read. Bundled files sit here; yours live in `adapters.dirs` (by
default `~/.claude/product-adapters/trackers/` and `./product-adapters/trackers/`), outside the plugin
so an update does not overwrite them. Later dirs cover earlier, so a file of yours named
`notion.md` replaces the bundled one. **Exit 3 means no adapter exists for that type**, and
every skill stops on it rather than improvising the calls.

## The two lines the scripts read

Near the top of the file:

```
connector: Google Drive        # the connector's name as `claude mcp list` prints it
roles: record                  # the sides this file answers for — record, mirror, or both
```

`connector:` names the connector to look for when a call is not there — the word a team writes in
the config (`gsheet`) and the connector's name are rarely the same. `roles:` is how
`adapter.py --role` refuses to hand a mirror-only file to a skill reading the record side: the
bundled GitHub file answers as a mirror, the Notion and markdown files as records, and a config
that puts one on the other side gets exit 4 with that sentence rather than a skill improvising
the missing half. `verify.py` fails a bundled adapter that lacks either line.

## The rule the bundled files keep

**Every call in an adapter was run, and every warning was hit.** The GitHub file says a 503
does not mean the issue was not created because that happened; the Notion file says search is
not a listing because rows went missing that way. An adapter written from documentation alone
has none of that, which is why this plugin does not ship one for a tool nobody here has used.
When you draft one, the same rule applies: the first version carries the calls that worked
today, and "Things that bite" grows as they bite.

## What the file has to answer

A skill reads the whole file before its first call, then looks for the answer it needs. The
headings are yours; the questions are not. A question the tool cannot answer is answered with
*how it cannot* — that sentence is what the coverage line in a report is built from.

### As the record — `task.record.type`

| Question | Who asks | What the answer carries |
|---|---|---|
| **The schema** — property names and types, the options of every select, the user list | writing the settings | The call, and which property could hold the mirror's url |
| **The list** — every record with title, project, group, priority, status, assignee, and the link property | a sync, `/product:worklog` | The call, and whether it is **exhaustive**. Where it is a search, say so and say what a search misses |
| **One record** — its properties and its body | a draft, publishing | The call. Which part of the body is the context table |
| **What moved on a day** — rows last edited on a date, split by assignee | `/product:worklog` | Filter on last-edited, never created. How the day filter is applied, and whether it is exact |
| **A new record** — with the properties the interview settled and the context table as its body | a draft | The call. Whether a database template is applied on create — usually not, which is what `task.notion.body_template` and its equivalents are for |
| **Writing the link property** | publishing, a sync | The call. This is the one property matching runs on, so say how to verify it landed |
| **Appending a change summary** — one dated line after what is already there | publishing | Append, never replace. How to catch the end of the existing text |
| **Appending a line under a heading** — the change summary, the done conditions, a design link | publishing | Append after what is already in that section; add the heading when it is missing; never a second heading |
| **A user directory** — id to display name | `/product:worklog` | The call, so a name is looked up rather than guessed |

### As the mirror — `task.mirror.type`

| Question | Who asks | What the answer carries |
|---|---|---|
| **Every ticket** — title, state, labels, parent, milestone, url, **open or closed** | a sync | The exhaustive read, and where a listing truncates silently. Closed tickets are where every `duplicate` and `resurrected` verdict lives, so a limit that drops the oldest drops the diagnosis |
| **Labels, board fields and their option ids, issue types, collaborators, milestones** | writing the settings | The queries. These are the ids no screen shows |
| **Creating a ticket** — title, body, labels, assignee | publishing, a sync | The call. What a network error after the write looks like, and how to confirm by exact title before retrying |
| **Creating a parent** and attaching a ticket under it | publishing, a sync | The calls, where the tracker has a hierarchy. Where it does not, say so and `task.hierarchy.parent_kind` stays `null` |
| **Seating on a board** — the project field, the status column, the dates | publishing, a sync | Which id each write takes; they are rarely the same id |
| **Milestones** — list open ones, create one, set it on the parent | publishing, a sync | Only where `task.hierarchy.milestone_projects` names a project |
| **Updating a ticket's body** | publishing, verifying a build | Read before overwrite. Keep the row that links back to the record |
| **Leaving a comment or a label** on a ticket that exists | verifying a build, where `qa.close.signal` is a comment or a label | The calls, how a comment's text is passed so it arrives as written, and how each is read back |

### As the mirror, where it is the only place a task lives — `task.record.type: none`

A team that plans where engineering tracks keeps no record, and the mirror's file answers what the record's would have. The side is still `mirror` — `roles:` does not change — and a file that leaves these out says so, which is what a skill reports instead of improvising.

| Question | Who asks | What the answer carries |
|---|---|---|
| **One ticket in full** — body, labels, assignees, parent, milestone, its board fields from the ticket's own id, and its comments | a draft, publishing, verifying a build | The calls. Where a line appended by another tool lands when the body has no section for it |
| **A ticket that already carries a link** | a draft | The call, and whether it is a search — an empty search is not evidence of absence |
| **What moved on a day** — tickets a person acted on within a date, per assignee | `/product:worklog` | How the day is bounded, what automation does to a last-updated filter, and what a past day cannot recover |
| **Who is running this**, and a username to a display name | tasks, `/product:worklog` | The calls, so an assignee is confirmed rather than assumed and a name is looked up rather than guessed |

### Always

**Things that bite** — one line per thing, each because it happened. A read straight after a
write that returns the old snapshot. A success return on an edit that matched nothing. Text
typed by hand that corrupts. This section is the adapter's value; an empty one is a draft.

## Writing one

List the tools the connector exposes, read their descriptions, and run the read-only ones — schema,
list, one record — against the real workspace. Answer each question above with the call that
returned, pasted as it was run. An answer that needs a write is marked `(unverified)` until a run
uses the call and it succeeds. Put the file in the last folder of `adapters.dirs`, as
`trackers/<type>.md`. A skill that meets an `(unverified)` call says so in its preview.

Start from [`_template.md`](_template.md).
