# As accepted

## 1. The baseline

The done conditions and QA steps, from where the team wrote them. Their headings are `task.contract.sections`.

**No tracker** (`task.mirror.type` is `none` or null): in the task's own file.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py list --dir {task.record.ref}
```

Take the file the person named; else those whose `spec` is the entry of the screen (`${CLAUDE_PLUGIN_ROOT}/_common/trackers/markdown.md`, *Reading the list*); else those whose title fits, and ask. A record in another tool is read through its adapter, `--role record`.

**A tracker**: on the ticket `task.contract.level` names, the task's or its parent's. At `none` or null there is no contract.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --kind trackers --type {type} --role {record or mirror}
```

It prints the document with the calls. Exit 3 or 4: that tool is not supported yet; say so, and never improvise the calls.

A finished-looking task without a contract: say so, and offer `/product:task publish --contract`. This pass does not run.

## 2. Read the task whole

- The body with its notes and what is struck through, and the comments from the oldest: decisions made after the lines were written are there
- Its children with their states, where it is a parent, and its stage: the board's column or its status. **`qa.ready_stages` lists stages**: a task at any other one is left out of the round, whatever share of its children is closed, and the plan says at which stage it is and what holds it there. Null: the stage is shown, and nothing is left out for it
- The spec entries it names

## 3. The lines

Every QA step is a line, as it is written. Then go through the done conditions: one that no QA step confirms becomes a line of its own, marked so.

**A press that the design's arrows draw**, a button that opens the next screen, and that no QA step covers is a line as well, marked as coming from the design. A dead button is otherwise nobody's line.

Tie each line to its requirement and its task by what the text says. **What cannot be tied to anything is not guessed at.** It is a gap, and goes into the report: a requirement without a line, a finished task without one, a line nobody asked for.

A condition that carries `(assumed)`, or that rests on an item still open in the spec, is *needs confirmation* until somebody has settled it.

## 4. Running

- **The one write that may happen**: a record without which a line cannot be checked, made on the screen itself, with `qa.allow_write: true` and a go that says what is made and how it is put back. Everything else runs with writes refused
- **Met in part**: some of its lines passed, and another failed or could not be run. The condition stays open, its result says which part holds and which does not, and its verdict is the worst among its lines: defect, then not verified, then conditional
- A condition is met when all its lines passed. Its box is not ticked for having been read
