# The template pass — one ticket back to the tracker's shape

Run with `--template`, or offered after an update. It is **one ticket, one person, one preview, one go**. `sync` finds such tickets and does not touch them: the same edit across a list would rewrite, on one approval, a hundred tickets other people wrote.

No link on the record, or no `task.template`: say so and stop.

**Does**: renames a heading that clearly corresponds · puts sections in the template's order, moved whole, so a tick stays a tick · drops an empty section the template does not have · adds an empty section it does have · names a label the rule document requires.

**Asks**: where a section with content and no place in the template should go. Under one of the template's, into the record, or left as it is. Leaving it is a real answer.

**Never**:

- Deletes a section that holds anything. An unticked checkbox is content
- Adds, empty, a section the rules gate a column on. The ticket would pass a gate it should not. Name it, and name `/product:task publish <record> --contract`
- Rewrites a sentence. It moves text

```
[template pass]  #{n} {title} · template: {name}
{heading}   renamed to {name} / moved to {position} / dropped, empty / added, empty
{heading}   NOT added: the rules gate {column} on it
labels      + {label} (required by {rule})
to place    "{section}", {n} lines: {where the person said}
shall I proceed? (go / changes)
```

The questions come before the go. Afterwards name what still differs from the template, and why.
