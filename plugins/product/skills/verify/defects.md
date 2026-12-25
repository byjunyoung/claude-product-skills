# A defect, handed over

This session finds and signs off. Repairing is another session's, so that the round goes on and nobody signs their own repair.

| Verdict | Then |
|---|---|
| **defect** | Written down and handed over now |
| **needs confirmation** | Put to the person with its evidence while the round goes on. Handed over when they call it a defect |
| **intermittent**, **conditional**, **not verified** | Stays in the report |

## 1. Write it down

`{folder}/defects/{id}.md`, in the defect form of `verification.md`, with full paths to the evidence and the baseline's sentence quoted, then:

```
· Task: the ticket or file under test, with its address
· Line: its number, and its text as written
· Seen on: server, build, login by its role, the data used
· Do not touch: what the person put off limits, or none named
· Already decided: decisions that bear on it, or none
```

No password, token or login name.

## 2. Hand it over

**The plan says how, and the person agreed there**: a session opened for the round, or text for them to pass on. Nobody asked for a session: do not open one.

Its name is `{target} QA defects {date}`, both as in the folder's name, so the same round finds the same session.

- `ListAgents` shows it: `SendMessage`, a summary in the first line and then the file's full path
- It does not, and one was agreed: open it from this folder. Write the paths out in full

```bash
claude --bg -n '{target} QA defects {date}' 'Read {plugin folder}/skills/verify/defect-session.md and follow it. Round folder: {folder}'
```

Then send it that summary too: a message gives it somebody to answer. Where that cannot be done, tell the person that results are only in the files, and have them say when one is there.

- Neither works: give the person that last text to paste into a new session

One line to the person: what went where. Then the next line of the plan.

## 3. When something comes back

A message, or a `## Result` in the defect's file. Read those before building the report and before closing: a message can be missed.

- **Repaired on the server**: a reason to look, not a verdict. Read the build from the page, run the line again with new evidence, and every passed line that *Also touched* reaches. Passed: the defect is *fixed*. Not: add `## Sent back` with the build and what was seen, and send it again
- **Filed**: the defect stays open, with its address
- **Not a defect**: the person decides, on the reason given

A build that changed during the round is a deviation: say which lines ran on which. The round does not wait for repairs.
