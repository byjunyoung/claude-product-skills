# contract — when the work is finished

Two sections: what has to be true (**done conditions**), and how somebody confirms it (**QA steps**). They are written in one place:

| `task.contract.level` | Written into |
|---|---|
| no tracker, whatever it says | **The record itself** |
| `task` | The task's ticket |
| `parent` | The parent's ticket, for the whole feature. Read the spec entries of every task under it |
| `none` or null, with a tracker | Nowhere. Say so and stop |

It is a run of its own (`--contract`), and part of filing where the level is `task`. At `parent` it is never rewritten along with a single task.

## 1. Cover the material first

Read the spec entries the record links to, the policy entries those name, and the design. No spec link on the record: look one up the way section 2 of `${CLAUDE_PLUGIN_ROOT}/skills/review/usability.md` starts, and confirm the entry. Then go **row by row** through the behaviour table, the states and cases, the rules and exceptions, the states that are drawn, and **the round trip**: after something is made, changed or deleted, everywhere it has to show.

**Every row is read; not every row becomes a line.** The entry is linked and holds the detail, and a list nobody gets through is ticked unread. A row becomes a line when getting it wrong would stop the work from being accepted: what the person set out to do, what could lose their work, what must not be possible, and a state they will really meet. The rest (an order, a tag, a cut-off word, the wording of a message) joins the line of the same screen or stays with the entry.

Count the rows that gave no line by reason: joined to another line, left to the entry, outside this task, or nothing settles it. **Name the last ones, and any left to the entry that somebody could miss.** What nothing settles is a gap in the spec, and where two or more kinds are empty for it, offer to fill the entry first with `/product:prd`. Where nothing settles anything, draft nothing.

## 2. Done conditions

- About the user or the screen, with a result somebody can see, true or false. How it is built is not written
- **One outcome a line, one reading a line.** What is seen together on one screen is one outcome: *the card lists the linked items by option, with nothing to edit*. For a search or a filter, name the fields and how they match in the same line
- **Often one to three for a change to one screen.** A whole feature takes more. Well over that: look for lines that say one outcome twice, or repeat the entry
- **Behaviour, states, limits and words are written out. Measurements are not**: *the message goes away after three seconds* is a condition, *it sits 16 above the edge* is the design's to say
- **A temporary state is never the condition.** Write what was decided, and what it waits on: *once the server accepts an empty limit, the field shows for every type*. Not sure whether it is temporary: ask
- **What is not decided stays open in the wording.** An entry's `TBD` gives no condition of its own, and no other line may settle it in passing: word the line so that it comes out true either way, or leave the case out and name it. With *can a cancelled booking be repeated* still open, "a booking that is not cancelled has Repeat" has decided it
- **An item the spec leaves to engineering** gives no condition. It goes under `task.contract.sections.open`, one line: entry, what is open, needed by when. Null: into the preview and the report

**The design's version.** A line such as "the build matches the {version} design" is written only where `task.contract.design_match_line` is set and **the person has given the version**: never a name you made up. With it goes one QA step per screen, `task.contract.design_match_step`, states included. More than `task.contract.design_match_max` of those: offer to split the task.

## 3. QA steps

- Where you start → what you do → what you see, the whole path every time. Never "same as above"
- **Every condition is confirmed by a step, and one step may confirm several**: what is looked at in one place is one step. **But a step starts once and is judged once**: opening another screen, or doing it again another way, is the next step, since a step that half passes cannot be ticked. A second walk is for a different result, by role, device or an empty account, not for another value of the same field
- **Often two to five for a change to one screen.** A step that needs a fault made for it, a slow network or a server that refuses, is written where work could be lost by it. Otherwise the entry has the state
- The result is what to look at: *the tab lists only past bookings*, not *the tab opens*
- Nothing that needs a look inside the system

## 4. Read it as the person who builds it

Look for lines that cannot both be true, for a stage of the work in place of a requirement (*the design is handed over*), and for a verdict left elsewhere (*as settled in the other ticket*). What the material settles, fix. What it does not, ask about, with both lines quoted.

**A condition the design does not show** is listed as the condition, the frame and what is missing. The condition stays; the design is what is behind.

**Then one reader who did not write it.** An agent gets the draft, the entries, the policies they name and the rows that gave no line with their reasons, and not this conversation or any suspicion. It writes nothing and returns at most fifteen findings, each quoting both sides. A detail the entry already has is not a finding. Settle, ask, or drop with a reason; the preview shows which. Skip it for a change of wording. If no agent can be started, say so.

## 5. Group it

Beyond a handful of lines, one group per thing a person sets out to do, in the order they meet them, with **the same groups in the same order in both sections**. What several share is written once, in a group of its own, first. More than `task.contract.split_offer_at` groups: offer to split the parent, one per scenario, and write it grouped either way.

## 6. Preview and go

```
[contract]   goes into: {the record's path, or #n and its title}
read         {entries} · {design, or none}
rows         read n · a line n · joined n · left to the entry n · outside n · unsettled n
             {each unsettled row, and any left to the entry worth knowing}
not in the design   {condition} -> {frame}: {what is missing}, or "not checked"
second reader       fixed n · asked n · dropped n: {finding}: {reason}
left to engineering {entry}: {what} (by {when})
--- the sections in full ---
shall I proceed? (go / changes)
```

**Nothing to write?** Say what was read and did not settle it, then offer both: write the requirement first, or keep the place with `task.contract.incomplete_note`, as a quote and never as a checkbox. `task.contract.allow_tbd: true` takes the second without asking.

## 7. Write

The sections of `task.contract.sections` that have a name, in that order. `requirements`, where it is named, holds a line and a link per spec entry, never a copy of it.

**Into the record**, one call per section, the whole section between the quoted marks. Never inside the command.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py append-under --path '{path}' --heading "{contract.sections.done}" --line - <<'TEXT'
{conditions}
TEXT
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py append-under --path '{path}' --heading "{contract.sections.qa}" --line - <<'TEXT'
{steps}
TEXT
```

Groups are `### {name}` inside it. The links stay where the record has them. A record in another tool: its adapter's *line under a heading*.

**Into a ticket**: read its body, replace only the contract's sections and leave every other byte as it is. Missing ones go where the template has them, or else where the order of `task.contract.sections` puts them. The links section gets the rows of `task.contract.link_rows` that have a value. Groups are headed one level below the section they stand in, `#### {name}` under a `###`; where the ticket has groups already, theirs is followed.

**A record that has a contract from before the tracker** moves it, each line with its tick, and the ticket's address takes its place in the record.

**A contract that is there already is reconciled, not overwritten.** A line that did not change keeps its tick, one whose meaning changed loses it, one that was dropped is removed and the preview says so, a new one arrives unticked. In a record, make those changes in place with an edit; `append-under` would write the section twice over.

Report the number of conditions and steps, where they are, and what nothing settles.
