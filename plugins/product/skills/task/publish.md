# publish — a record into a ticket

The ticket carries **a summary and links, not a copy of the record**. Two copies means one is edited and they drift. The one part that starts here is the contract, which has a document of its own.

## 1. Read

Both adapters first, then the record: its properties and its body, whose change summary and links are what the questions start from. The design link is under `task.design_heading`; where no section has that heading, use the one that holds the link and say which.

- Its project has no entry in `task.label_map.project`: stop. This project is not filed, and a guessed label is harder to find than a missing ticket
- The link property is empty: a new ticket. Filled: *Updating a ticket*, below

## 2. Ask once

One grouped question for what is still missing, and never for what the record or the spec already says: the summary where the title does not settle it, what changed, the spec and design links, other links, and the milestone where *Milestone* in `filing.md` says to ask.

**No setting of a ticket is left blank without a reason.** Type, labels, priority, person, milestone, parent, column, dates: each from the record, then from how this project's recent tickets of the same kind are filled, then from this question. Where the record and the project's habit disagree about the person, show both. A tracker that takes one person and a record with several: ask which.

The parent: `filing.md`.

## 3. The body

```
### {sections.project}    Project: {label} · Version: {milestone, or not set}
### {sections.summary}    what this covers, and where it stops
### {sections.done}       this task's own completion
### {sections.links}      {link_rows.spec}: {entry name} ({url}) · {link_rows.design}: {screen} — {url}
                          {link_rows.version}: {the version the person gave} · {link_rows.record}: {record}
### {sections.schedule}   Start · End
```

The names are `task.ticket.sections`, and the rows `task.ticket.link_rows`; a null one is dropped, and so is a row with no value. At `task.contract.level: task` the contract's sections (`contract.md`) stand in place of `done`.

**With a template, the template is the skeleton**: its headings, in its order. Fill what a slot maps to, and leave the rest with the template's own hints, named in the preview. Add no heading it does not have.

- **The summary is a boundary, not the title again.** What is in, what is out, and which ticket has it. Where the title says it all, write nothing
- **A task's own done conditions are not the contract.** They are what its holder has to produce: the entry updated, the states drawn, this slice built
- **`task.ticket.done_defaults` are a start, never the finished line.** Name the target, *the repeat-booking entry gains its rule for closed rooms*, or drop the line. Every undecided item of the record gets a line. At least one has to be specific to this task; where none is, ask what it produces
- The spec row carries the entry's name, not only its address. The design link goes in exactly as it was given
- No line points at the parent, where the tracker shows it anyway

## 4. Preview and go

Everything that will be written, on both sides, in one message:

```
[ticket]     {repo} · parent #{n} {title}, or none
title        {task.ticket.title, filled in}
labels       {label} ({settings, or the rule that requires it}) · missing in the tracker: {label}
person       {username} ({record, or the project's habit}) · column {column} · dates {start} to {end}
blank        {setting}: {the rule that wants it so}
template     {name, or none} · left for a person: {sections}
done         {n} specific · {n} from the defaults
contract     {on this ticket: contract.md's own preview} / {on #n: written, or still to write}
--- the body in full ---
[record]     {link property}: the ticket's address · {spec link} · {change summary} · {version}
shall I proceed? (go / changes)
```

A task filed before its requirement exists is a **placeholder**: the contract's note goes in, `task.contract.incomplete_label` where one is set, and it is seated in the backlog. Say that it needs `/product:task publish <record> --contract` before work starts.

## 5. After the go, nothing new

If something has to change while writing, preview that and ask again.

## 6. Write

`filing.md`, in its order: look for the ticket, labels, create, the link property into the record, attach, milestone. Then into the record:

- The spec link, only if it is new: `set-link --key spec` for a file; elsewhere the property the record already has for it, and with none a line under `task.design_heading`
- The change summary, only if it is new: one dated line under what is there

The done conditions are not copied back. They are in the ticket.

**Report**: the ticket, its parent, where the contract is or that it is still to be written, and what went into the record.

## Updating a ticket

1. Read the ticket's body first, ticked boxes included
2. Steps 1 to 4, without the parent, which it has. Ask whether to replace the whole body or only the summary and the links
3. **Work in progress**: reconcile the contract as `contract.md` section 7 says. A tick somebody made is never lost
4. **A placeholder being filled** loses its note and its label, and its column goes back to `task.status_map`. Say that work can start
5. **Record and board move in the same go.** What the ticks changed changes the progress and the dates too, on both sides where the settings name them. A date is the day it happened, not today
6. Write. The version in the record follows the milestone, never the other way
7. Where the body still does not match the template, offer `--template`: another change, another go
