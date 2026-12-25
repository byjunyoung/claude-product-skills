# contract — when the work is finished

Two sections: what has to be true (**done conditions**), and how somebody confirms it (**QA steps**). They are ticked where the work is checked, so they are written in one place:

| `task.contract.level` | Written into |
|---|---|
| no tracker, whatever it says | **The record itself** |
| `task` | The task's ticket |
| `parent` | The parent's ticket, for the whole feature. Read the spec entries of every task under it |
| `none` or null, with a tracker | Nowhere. Say so and stop |

It is a run of its own (`--contract`), and part of filing where the level is `task`. At `parent`, one parent holds many tasks, and rewriting its contract with each of them would hide the change nobody then reads.

## 1. Cover the material first

Read the spec entries the record links to, the policy entries those name, and the design: which screens and states are drawn and where the flow goes, not how it looks. No spec link on the record: look one up the way section 2 of `${CLAUDE_PLUGIN_ROOT}/skills/review/usability.md` starts, and confirm the entry. Then go **row by row**, since a draft from a general impression reads well and hides what it left out:

- Every row of the behaviour table, of the states and cases, and every rule and exception
- **Every type** whose fields or rules differ: a line each. Types that behave alike share one that names them
- Every state that is drawn and has no line yet
- **The round trip**: after something is made, changed or deleted, everywhere it has to show

A row that gives no condition is **named with its reason**: covered by another line, outside this task, or nothing settles it. The last is a gap in the spec. Count those apart, and where two or more kinds are empty for it, offer to fill the entry first with `/product:prd`. Where nothing settles anything, draft nothing.

## 2. Done conditions

- About the user or the screen, with a result somebody can see. How it is built is not written
- **One condition a line, one reading a line.** For a search or a filter, say for each field whether it matches exactly or in part
- **It comes out true or false.** "Works properly" does not
- **Behaviour, states, limits and words are written out. Measurements are not**: *the message goes away after three seconds* is a condition, *it sits 16 above the edge* is the design's to say. A value written twice goes out of date, and ten values listed read as if the rest were free
- **A temporary state is never the condition.** Write what was decided, and what it waits on: *once the server accepts an empty limit, the field shows for every type*. Not sure whether it is temporary: ask
- **What is not decided stays open in the wording.** An entry's `TBD` gives no condition of its own, and no other line may settle it in passing: word the line so that it comes out true either way, or leave the case out and name it. With *can a cancelled booking be repeated* still open, "a booking that is not cancelled has Repeat" has decided it
- **An item the spec leaves to engineering** gives no condition. It goes under `task.contract.sections.open`, one line: entry, what is open, needed by when. Null: into the preview and the report

**The design's version.** A line such as "the build matches the {version} design" is written only where `task.contract.design_match_line` is set and **the person has given the version**: never a name you made up, since a line nobody can check gets ticked. With it goes one QA step per screen, `task.contract.design_match_step`, states included. More than `task.contract.design_match_max` of those: offer to split the task.

## 3. QA steps

Written from the done conditions, once those are settled.

- Where you start → what you do → what you see, the whole path every time. "Same as above" hides the step that differs
- **Every condition has a step that confirms it.** One that can be reached in several ways, by role, device or an empty account, has several
- The result is what to look at: *the tab lists only past bookings*, not *the tab opens*
- **A type with its own fields or its own rule is saved and found again**, in a step of its own
- Nothing that needs a look inside the system

## 4. Read it as the person who builds it

- Two lines that cannot both be true, within the contract or against an entry
- Something that starts and never says when it stops
- A stage of the work in place of a requirement: *the design is handed over*
- A verdict left elsewhere: *as settled in the other ticket*
- **A condition the design does not show**, an element, a message or a state: look on the frame it belongs to. List it as the condition, the frame and what is missing. The condition stays; the design is what is behind. What a still picture cannot show is not a gap

What the material settles, fix. What it does not, ask about, with both lines quoted.

**Then one reader who did not write it.** An agent gets the draft, the entries, the policies they name and the rows skipped with their reasons, and not this conversation or any suspicion. It writes nothing and returns at most fifteen findings, most serious first: a sentence of an entry no line carries, a line no entry supports, a condition no step confirms, a type or role treated as one, a line two people would check differently, a temporary state written as decided. Each quotes both sides and says what would pass QA and still be wrong. Settle, ask, or drop with a reason; the preview shows which. Skip it for a change of wording. If no agent can be started, say so.

## 5. Group it

Beyond a handful of lines, one group per thing a person sets out to do, in the order they meet them, with **the same groups in the same order in both sections**. What several share is written once, in a group of its own, first. No line is dropped or merged to make groups even. More than `task.contract.split_offer_at` groups: offer to split the parent, one per scenario, and write it grouped either way.

## 6. Preview and go

```
[contract]   goes into: {the record's path, or #n and its title}
read         {entries} · {design, or none}
covered      behaviour n/n · states n/n · rules n/n · round trip n
             not covered: {row}: {reason}
not in the design   {condition} -> {frame}: {what is missing}, or "not checked"
second reader       fixed n · asked n · dropped n: {finding}: {reason}
left to engineering {entry}: {what} (by {when})
--- the sections in full ---
shall I proceed? (go / changes)
```

**Nothing to write?** Say what was read and did not settle it, then offer both: write the requirement first, or keep the place with `task.contract.incomplete_note`, as a quote and never as a checkbox. `task.contract.allow_tbd: true` takes the second without asking.

## 7. Write

The sections of `task.contract.sections` that have a name, in that order. `requirements`, where it is named, holds a line and a link per spec entry, never a copy of it.

**Into the record**, one call per section, the whole section between the quoted marks. Never inside the command: a shell drops quotation marks and runs what stands between backticks.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py append-under --path '{path}' --heading "{contract.sections.done}" --line - <<'TEXT'
{conditions}
TEXT
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py append-under --path '{path}' --heading "{contract.sections.qa}" --line - <<'TEXT'
{steps}
TEXT
```

Groups are `### {name}` inside it. The links stay where the record has them. A record in another tool: its adapter's *line under a heading*.

**Into a ticket**: read its body, replace only the contract's sections and leave every other byte as it is. Missing ones go where the template has them, or else where the order of `task.contract.sections` puts them. The links section gets the rows of `task.contract.link_rows` that have a value.

**A record that has a contract from before the tracker** moves it, each line with its tick, and the ticket's address takes its place in the record. Two copies would each be ticked by somebody.

**A contract that is there already is reconciled, not overwritten.** A line that did not change keeps its tick, one whose meaning changed loses it, one that was dropped is removed and the preview says so, a new one arrives unticked. In a record, make those changes in place with an edit; `append-under` would write the section twice over.

Read it back, and report the number of conditions and steps, where they are, and what was not covered.
