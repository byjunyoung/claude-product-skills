# The tasks that have to change

Read by `SKILL.md`, step 4. A spec or a design moves, and the tasks go on saying what they said. Whoever builds reads the task, and whoever checks ticks its lines, so the old decision ships and passes.

**This finds and proposes. It changes no task.** `/product:task` does that, with its own preview and go.

## 1. Find them

The settings say where tasks are kept: `task.record.type`, or `task.mirror.type` where the record is `none`. The calls are in that tool's file, never improvised:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --kind trackers --type {type} --role record
```

With the record at `none`, `--role mirror`. Exit 3 or 4: the tool cannot be read here. Say so, and this track is not run.

- **The tasks of an entry** are those that link to it. Where the tool holds the spec's address and not the entry's, take the tasks of the spec and tell them apart by what they cover
- **The tasks of a design** are those that link to its page, its frame or its file
- **A task linked to nothing, whose title or text is plainly about a screen or entry in scope**, is listed as *perhaps*, and never counted among the others
- Finished ones are read as well (`task.done_statuses`): that is how work already done against the old decision is noticed

Say how the list was read and whether that was all of it. A tool that can only be searched gives part of it.

## 2. Hold each against the spec and the design

Read its scope, its done conditions, its QA steps, its open questions and its links. Where the contract is on another ticket (`task.contract.level`), read it there. Then:

| Kind | How it shows | What is proposed |
|---|---|---|
| `behind` | A line says something the spec or the design no longer says | The line as it is, and as it would read |
| `line missing` | An entry or a drawn state of its scope has no line | The line to add, and the QA step that confirms it |
| `line without ground` | A line that no entry and no screen supports any more | Take it out, or ask: it may be a decision nobody carried back into the spec |
| `answered` | A question it lists as open has an answer now | The answer, and the lines it opens up |
| `waits` | It rests on something this review found open or contradictory | Which finding, and which line. No new wording yet |
| `link` | Its spec entry was renumbered or removed, or the design it names is another version | The right link |
| `scope` | The change makes it another piece of work, or two | Split it, or move part of it |
| `finished before the change` | It is done, and what was built is now different | A new task that links to it. **A finished task is not reopened or reworded** |
| `no task` | An entry in scope that has to be built, and no task for it | A new task, with the entry |

- **What the spec says today is the measure, not what a finding hopes it will say.** Where a finding of this review would change the line again, it is `waits`. So a line that says 10 where the spec says 12 and the design 10 waits: the review has just said that nobody knows which is right
- **A tick is not taken lightly.** A line that changes and was ticked says so: it has to be checked again
- A line that only words the same thing differently is left alone
- Lines missing from a finished task are named in the new one, as something to look at first: they may be built and never written down
- A task that still fits is counted and named in one line, so that nobody wonders whether it was read

## 3. What each carries

```
{title} ({#number, or the file's path}) · {status} · {kind}
  now      "{the line, quoted}"
  because  {entry and its sentence, or the screen}
  becomes  "{the line as proposed}"
  touches  {ticked: check again | someone is working on it | nothing yet}
```

`line missing` and `no task` have `none` after *now*. `waits` is one line: the line of the task, and the finding it waits on. A task without QA steps is not given any here: only the line is proposed.

Those somebody is working on come first: a change costs them most.

**Tasks are counted, not lines, and each once**: *to change* where at least one line can change now, *new* for a task to be made, *waiting* where every open line waits, *still fit* for the rest. A *perhaps* stands under its own line and is in no count. One that was read and has nothing to do with the scope is not mentioned.

Then one question, once: whether to change these tasks. On a yes, hand the list to `/product:task`, which shows each change and waits for its go. Tasks that wait on a finding are left out until it is settled.
