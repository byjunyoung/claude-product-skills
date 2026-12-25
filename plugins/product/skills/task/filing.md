# filing — putting a ticket in the tracker

Read by `publish.md` and `sync.md`. The calls are the mirror adapter's.

## The parent

Only where `task.hierarchy.parent_kind` is set. Null: tasks are a flat list.

Read the open parents of this task's project, **every page of them**, and pick by title. Do not filter by group: older parents often lack it, and those are the ones a new task belongs under.

- **One clear match**: use it, and say which
- **Several**: the person picks
- **None**: make one, name one, or go without, which is offered only where `task.hierarchy.parent_required` is false. Say what going without costs: with `task.hierarchy.milestone_on: parent` the task can carry no version

A new parent is its own preview and go. It is **named for the work**, one feature or scenario, never for the gap: "other work" is a parent nothing under it shares and nobody closes. Its title is `task.hierarchy.parent_title`, its body `task.template.parent`. It carries the project's label, without which the next run cannot find it, and whatever the rule document asks of its kind. `task.ticket.default_labels` belong to tasks.

## Titles

`task.ticket.title` and `task.hierarchy.parent_title`, filled in. **Where a value is empty, its brackets go with it**: `[Task] Repeat-booking button`, not `[Task] [] Repeat-booking button`.

## Labels

From two places, and the preview says which: the settings (`task.ticket.default_labels`, the mapped project and priority), and the rule document. A label the tracker does not have is **reported, never created**: labels are other people's filters.

## Create

1. **Look for the ticket first**, by the exact title about to be sent, among **all of the project's tickets, every page, open and closed**. A title that was reworded since says the same work in other words: name it and ask. A match stops the run and offers to link that one
2. Create it. If the call fails, look again before trying again: an error does not mean nothing was written
3. **Write its address into the record's link property at once, before the ticket is attached to anything.** Attaching is what fails halfway, and a ticket with no link in the record is filed again by the next run

## Attach

- Under its parent, where the tracker has such a relation
- On the board that `task.mirror_extras` names, with its project field and dates. Dates are the task's; a parent's are never touched
- **In the right column**: the one `task.status_map` gives for the record's status. No entry: the board's own default. **A placeholder goes to the backlog**, whatever the status says. The backlog is the column `task.status_map` gives for its first status; with no map, leave the board's own default and say so

What is under `task.mirror_extras` is read as the adapter explains it, never interpreted here. After this the column belongs to whoever `task.field_owner.status` says.

## Milestone

On the level `task.hierarchy.milestone_on` names, only for a project in `task.hierarchy.milestone_projects`. **With `parent` it is never set on a task.**

- A new parent starts in `task.hierarchy.backlog_milestone`, where its project has one that exists and is open. Which release it goes into is decided by the people planning the release; if the person says that was agreed, their answer wins
- Otherwise offer the ones that are open. Create one only where `task.hierarchy.milestone_format` has a form for this project
- Where `task.properties.version` is named, copy the milestone into the record, or `task.properties.version_unset`. A parent whose milestone moved changes every record under it: list them in the same preview
