# The tracker alone

For `task.record.type: none` beside a tracker in `task.mirror`. The team plans where engineering tracks, so **the ticket is the task**. Its address is its only identity, and nothing is written back, because there is nowhere to write it.

The second settings call becomes:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --need task.mirror.ref --authored task.contract.level
```

without `--authored …` for `--template` and `sync`. Read the mirror's adapter only.

## How the settings read

- **A status is a board column.** `task.properties.status_initial` is the column a new ticket starts in, and `task.required_fields` is keyed by column names. `task.status_map` is not read
- **A field is where the tracker keeps it**: project and priority are labels (`task.label_map`), the group is in the title, the dates are board fields, the version is the milestone at `task.hierarchy.milestone_on`, and progress is the ticked share of the contract, counted on the spot
- **A person is a username.** With `task.properties.default_assignee` at null, recommend whoever is running this, as the tracker's own tool reports it. The right side of `task.assignee_map` says who the team is, for `task.record.scope: members`
- Not read: `task.link_property`, `task.field_owner`, `task.record.ref`, `task.ticket.link_rows.record`

## draft

Steps 1 and 2 of `draft.md` run as written. The table is this run's working material: shown in the preview, written nowhere. Before the preview read what publishing reads: the rule document, the template, `filing.md`.

Look for an open ticket that carries the source already. Open: offer to extend it. Closed: a new ticket that names it.

| Row of the table | Where it goes in the ticket |
|---|---|
| Request source and link | A line in the links section |
| Initial request, background, goal | The summary, in two or three sentences: what is asked, and why |
| Scope In, Scope Out | The same summary, as the boundary |
| Undecided | A line each among the done conditions, led by `task.labels.tbd`, with its owner |

An empty row writes nothing, and no heading is added that the template does not have. The task's own done conditions follow `publish.md`, section 3. The parent is settled first (`filing.md`), and creating one is its own preview and go.

The preview is the ticket preview of `publish.md` with the table above it. Applying is `filing.md`: labels, create, milestone, board. Then read the ticket back, and say whether a contract is still to be written, and on which ticket.

To extend a ticket, show each section before and after, and edit only those. Never untick a box, and never reword somebody else's line for style.

## publish

It starts from a ticket that exists. Handed anything else, name `/product:task draft`.

| `publish.md` reads | Here it is |
|---|---|
| The record's properties | The ticket's title, labels, people, parent, milestone and board fields |
| The spec link | The spec row of the links section, on the ticket or on its parent |
| The design link | The section headed `task.design_heading`, or else the comments, oldest first. Say which |
| The change summary | Nothing: the ticket's own history is that |

Plain `publish` is *Updating a ticket*, and only the board moves with it. `--contract` and `--template` run as written. The preview has no write-back part, and the body no link to a record.

## sync

One side is read, so nothing is matched and nothing copied. It is a check of the tracker against its own rules. `mine` is the tickets of whoever runs this. With `task.record.scope: members`, those with at least one person of the team. Closed tickets are read, since a duplicate is often one of them; only open ones are judged.

Of the table in `sync.md` these rows run: duplicate, parent (an open task with none is one, where `task.hierarchy.parent_required` is true), rules, required field blank, dates blank, end date past, reads as internals, off the template, held by the rules. Nothing here creates a task's ticket.
