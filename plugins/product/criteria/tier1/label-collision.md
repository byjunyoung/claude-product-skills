---
id: label-collision
tier: 1
applies: "a new or changed button name, menu item or message"
severity: warning
source: "author's decision, 2026-10"
---

## Rule

A proposed label is checked against the labels already on that screen and against precedent in the file

## Look at

- Every label already on the same screen or in the same dialog. Does the proposed one appear there with another meaning?
- Text that already says the same thing: the title, the line under it, the message shown just before this screen.
- Other screens of the same kind in the file, such as a dialog with nothing to save. How do they word it, and do they have that button at all?
- Read the design file itself, not only a screenshot of the built screen. The two can differ.

## Why

A label is usually judged alone, and sounds right alone. In a dialog for a shop's opening hours, "Close" is suggested for the button that dismisses it, but the dialog already has "Open" and "Close" for the shop itself, so one word now does two things a few lines apart. The file may also already hold a dialog of that kind that is dismissed without any such button, which would have settled the question.
