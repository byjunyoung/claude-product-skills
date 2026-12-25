---
id: field-name-is-value-name
tier: 1
applies: "the name of a field, checkbox, table column or tag"
severity: warning
source: "author's decision, 2026-12; consistency and standards, match between the system and the real world, https://www.nngroup.com/articles/ten-usability-heuristics/"
---

## Rule

A field is named for its value, in the word used elsewhere on screen; explanation goes to help text; one meaning has one name

## Look at

- Each field's name beside a value it would hold. Does the name say what the value is, or describe what will happen?
- The same value elsewhere: the list column, the tag, the printed document, the words of the people who supply it. The word should be the same.
- Two names for one meaning, or one name for two.
- A rule in the spec that exists only to explain a name, such as "this date is a record and schedules nothing". Change the name, not the rule.

## Why

A checkbox reads "Do not show this product to shoppers" while the list calls the same state "Hidden", and nobody can tell that they are one thing. A date meant as a record is called "Effective date", so people expect something to happen on that day. Explaining the name in the spec or in a longer label does not help, because the person at the screen still reads the name first.
