---
id: short-placeholder
tier: 1
applies: "a placeholder inside a field, the help line under it, and the introduction at the top of a dialog"
severity: warning
source: "author's decision, 2026-10"
---

## Rule

A placeholder is one example; guidance is one line saying what to do; what the screen handles itself is not explained

## Look at

- The placeholder: one example value, on one line. Not a list of accepted formats, not an instruction.
- The guidance: one line that tells the person what to do.
- Sentences about what the screen does by itself, such as trimming spaces or merging duplicates. Take them out; they belong in the spec.
- A request to make guidance "stronger" is met by shorter and more specific wording, not by more of it.

## Why

A field for pasting several email addresses can grow three sample lines, two sentences above it and a note below about commas, spaces and duplicates. All of it is true, and nobody reads it. The screen sorts out the separators and the duplicates itself, so the person needed one example and one line: "You can paste a column straight from a spreadsheet."
