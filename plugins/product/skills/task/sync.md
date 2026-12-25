# sync — the task list against the tracker

Reads both sides, says how they drifted, and changes only what is approved.

## What "right" means

- **One record, one ticket**, matched by the link property alone
- **A field has an owner.** `task.field_owner` says which side wins. One not listed there, or null, is reported and left
- **Whose work it is**: `task.record.scope` is `all` unless set. With `members`, a ticket counts only if one of its people is on the right side of `task.assignee_map`; without that map, say that `members` cannot be told and stop
- **Closed is closed.** A finished pair is never made again. A record is archived, never deleted
- **A ticket closed by the tracker's own automation is not a decision.** Ask, and name the rule that closed it
- **The version is the tracker's**, copied from the milestone at the level `task.hierarchy.milestone_on` names. None there: `task.properties.version_unset`. A finished record that never had a ticket stays blank
- **Progress is counted**, the ticked share of the contract, where `task.progress_source` is `contract` and `task.properties.progress` is named. Otherwise that check does not run
- `task.done_statuses` says which statuses are finished

## 1. Scope and scan

`mine` is one person's: the records whose assignee is `worklog.me.tracker_user_id`. Null: ask who, once. With no argument, the whole list.

Read both sides in full, closed tickets too. **A listing can be cut short without saying so**: as many rows as the limit asked for means there may be more. Where the record side can only be searched, use several differently worded searches, fetch each hit, and keep only real rows of the list.

**A part-read tracker makes duplicates**: a ticket that was not returned looks like one that was never filed. So then every *not filed* is a candidate, looked up by itself before it is proposed. **Say in the result how each side was read and whether that was all of it.**

## 2. Compare

| Found | How it shows | Proposed |
|---|---|---|
| Not filed | No link, not finished, its project is mapped | Create the ticket |
| Duplicate | One task filed twice | Keep one, close the other, fix the link |
| Parent | None, several or the wrong one | Offer the right one |
| Broken link | It leads nowhere or to another task | Find the pair by title and content, fix the link |
| Closed ticket, open record | | Close the record |
| Finished record, open ticket | A finished spec waiting for engineering looks like this | Report |
| Ticket, no record | Its record was deleted, or there never was one | Report. A record only if the person says so, one at a time |
| Outside the scope | Nobody of the team is on its ticket | Report, and leave its fields alone |
| Field differs | | Follow `task.field_owner` |
| Progress behind | Not the ticked share | Correct the record. Where the ticks are what is wrong, ask |
| Version behind | Not the milestone | Correct the record. A value it has no option for is reported |
| Dates blank | Work began, or ended, and no date says so | The day it happened, from the evidence. **Never today** |
| End date past | Neither side is finished | Report. Moving it hides that it slipped |
| Required field blank | `task.required_fields` for its status, or `progress_done` short of all | Where a row above fills it, that one. Otherwise report: whose it is and how urgent are a person's to say |
| Rules | A milestone on the wrong level, a required label missing | Correct it. A label the tracker does not have is reported |
| Reads as internals | A title against the rules in `SKILL.md` | Report. `/product:task publish` rewords one |
| Off the template | Its headings are not the template's | Report. `/product:task publish <record> --template` fixes one |
| Held by the rules | Flagged, waiting on a person | Report |

## 3. Propose, and apply what is approved

- **One at a time, each with its own go**: creating, closing, merging, a parent, a deleted record
- **Together, with one go**: plain fields such as a title, a priority, a version

A ticket is created by `filing.md`, with a short body and **no contract**: conditions are written with somebody watching. It goes to the backlog, and the result lists it as still needing `/product:task publish <record> --contract`. A parent whose closing the rules leave to a named person is reported, with who that is. A call that fails is counted and the rest go on.

```
[read]       record: {how}, all of it or not · tracker: {how}, all of it or not
[changed]    created n · linked n · merged n · fields n · versions n · progress n · failed n
[reported]   {kind}: {task}, one line each
[skipped]    {row}: {reason}
```

## Constraints

- **No automatic writes**: compare, propose, go, apply
- Never change a parent, recreate a finished pair, or make a record from a ticket unasked
- Never rewrite a ticket's body here
- Never say everything matches after a partial read
