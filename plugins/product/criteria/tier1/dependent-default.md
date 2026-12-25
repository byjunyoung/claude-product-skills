---
id: dependent-default
tier: 1
applies: "a form where one field's value sets the lowest value, or the only sensible value, of another"
severity: warning
source: "author's decision, 2026-11; error prevention, https://www.nngroup.com/articles/ten-usability-heuristics/"
---

## Rule

An input whose floor comes from another field is filled with that floor, and a value a person raised is left alone

## Look at

- The spec for rules of the form "B is at least so much of A". For each, does the screen fill in B once A is entered?
- What happens to B when A changes: it should follow when it is empty, below the new floor, or still the value that was filled in automatically. A value a person raised above the floor stays.
- An existing record that is only opened: nothing in it should change by itself.

## Why

When the floor is only checked, the form knows the right number and makes the person work it out. On a booking form where the deposit must be at least a tenth of the total, someone enters the total, types a deposit, and is told it is too low. Filling in the floor avoids the error altogether. Filling it in every time is the opposite mistake: it wipes out the larger deposit somebody had agreed with the customer.
