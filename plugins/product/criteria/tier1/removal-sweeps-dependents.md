---
id: removal-sweeps-dependents
tier: 1
applies: "a change that removes, hides or moves a feature, a column or a field"
severity: warning
source: "author's decision, 2026-12"
---

## Rule

When a feature is removed or moved, each element that depended on it is re-justified or removed with it

## Look at

- List what existed because of the thing removed: filters, sort orders, search targets, buttons, help text, empty and error states.
- For each, a reason to stay that does not mention the removed thing. Without one, it goes too.
- A filter or sort on a value that no longer appears on the screen.
- What is left, compared with other screens of the same kind. Is there now more of something here than anywhere else?

## Why

Taking out one feature leaves its helpers behind. A list of orders lets people choose which columns to see, and some filters appear only with their column. Remove the column chooser alone, and those filters are either stranded or always on, so the list ends up with a long row of filters for values it does not show. Each leftover looks deliberate to whoever opens the screen next.
