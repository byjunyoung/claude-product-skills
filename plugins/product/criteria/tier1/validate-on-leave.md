---
id: validate-on-leave
tier: 1
applies: "a form or an editable table whose values are checked"
severity: warning
source: "author's decision, 2026-11; help users recognize, diagnose and recover from errors, https://www.nngroup.com/articles/ten-usability-heuristics/"
---

## Rule

A field is checked when focus leaves it; the space for its error line is reserved so the row height holds

## Look at

- When each check runs, in the spec or the states drawn. A value that breaks a rule, or conflicts with another field, should be reported as soon as focus leaves the field, not at the save button.
- A field that is only empty is the exception: wait until saving, so that moving through a form does not leave a trail of messages.
- Where the message sits: directly under its own field, not gathered at the foot of the form or table.
- The height of the row with and without the error. It should be the same number, because the line for the message is always reserved.

## Why

Checked only on saving, a mistake made in the first field comes back after the last one, when the person has moved on. When there is no room kept for the message, it pushes its row taller, and in a table of prices one cell suddenly stands out of line with its neighbours and everything below it jumps. Moving all the messages under the table keeps the rows still but puts each one far from the cell it is about.
