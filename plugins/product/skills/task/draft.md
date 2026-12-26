# draft — a request into a record

- **Only what the source says.** A cell that cannot be filled is asked about or left empty, never guessed. Interpretation carries `task.labels.assumption`, what nobody has settled `task.labels.tbd`
- **Where it is still open whether to build it at all**, the scope rows are provisional and say so

## 1. Read the source

At once, without asking. No source: ask which kind it is.

- **A chat thread**: the calls are in the adapter for the tool the link belongs to: `adapter.py --kind sources --type slack --role chat`. Where it cannot be read, ask for the text to be pasted; the row keeps the link
- **A finding of `/product:review`**: below
- **An action from a `/product:research` report**: the theme's sentence and its counts are the background, the action is the goal, and the source row carries the report's path with the theme's id (`T1`). A reading marked as Claude's carries `task.labels.assumption`. Nothing is taken from the records

### A review finding

- **What `/product:design` can put right now goes there**, not into a task.
- **One task per finding**, unless the person groups them. An observation becomes a task only when asked
- **The source row carries the layer's address and the criterion's id** (or the rule's tag, for a finding of the rules track), with the report's date. That pair is how the same finding is recognised next time. The page's address with the layer's node id is the layer's address
- Its evidence is the background, its recommended change the goal, *if left* the reason it matters. A recommendation is not a decision, so another option it names goes to *Undecided*

## 2. Sort it into the rows

`task.context_rows`, in their order. The defaults are the names under `rows` in section 6. A source that has no link: write where it came from. Dates and figures stay exactly as the source has them. *Scope Out* is what the source splits off or puts off, and each item of *Undecided* has its owner.

A main row that comes out empty is asked about. *Not decided yet* and *there is none* are different things to write.

**In a cell**: one item a line, led by `task.cell.bullet`, about `task.cell.max_chars` characters, ending on a noun. An owner follows `task.cell.owner_marker`: *confirm — engineering*.

## 3. Settle the properties

Infer a recommendation for each from the source and confirm them in **one grouped question**. One that stays open is left empty. None is settled silently.

| Property | From |
|---|---|
| title | The title rules in `SKILL.md` |
| project | `task.properties.projects`; null: ask |
| group | The feature it belongs to. The ticket's title and its parent use it |
| priority | `task.properties.priority`; null: leave it off |
| assignee | `task.properties.default_assignee`; null: ask |
| status | `task.properties.status_initial`; null: leave the line out |
| version | `task.properties.version_unset`, where `task.properties.version` is named. The tracker decides it later |

What `task.required_fields` asks for in the starting status and is still empty is named in the preview.

## 4. Look for one that exists

By the source's link: `grep -rlF -- '{link}' {task.record.ref}` for files, the adapter's search otherwise. For a finding, the layer's address and then the criterion's id. An open record: offer to extend it. A finished one: a new record, with the old one's link in the source row.

## 5. Preview and go

The place, the properties and the table, with guesses, provisional scope and open items named at the end. Close with `shall I proceed? (go / changes)`.

## 6. Write

**A file**, which is the default:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py new --dir {task.record.ref} --link-key {task.link_property} --from - <<'JSON'
{"title": "{title}",
 "set": {"project": "{project}", "group": "{group}", "priority": "{priority}",
         "assignee": "{assignee}", "status": "{task.properties.status_initial}"},
 "rows": {"Request source and link": "{source}", "Initial request": "{text}",
          "Background and problem (AS-IS)": "{text}", "Goal and measure (TO-BE)": "{text}",
          "Scope In": "{text}", "Scope Out": "{text}", "Undecided": "{text}"}}
JSON
```

**The words go in between the quoted marks, never inside the command itself**: a shell runs what it finds between backticks. It is JSON, so a quotation mark inside a value is escaped. One entry in `rows` per row of the settings, empty ones too, and none in `set` for a property that was left out. It prints the path. A spec or a design that is already known goes in now: `set-link --path '{path}' --key spec --value '{spec}'`, and `append-under --path '{path}' --heading "{task.design_heading}" --line '{link}'`. The spec is written as its path from this folder and the entry's anchor, `docs/prd/store-app.md#entry-3`. `/product:qa` finds the task by it.

**Any other record**: the adapter's calls. Read the tool's own properties and options just before writing, and use what it has now. In Notion the body starts from `task.notion.body_template`; null: the table alone.

**Extending**: an empty cell is filled; a filled one changes only where something new was said, shown cell by cell as before and after. A settled item leaves *Undecided* for the row it now belongs in. The source row is never replaced.

With a `spec` set, the entry's document gets this task under *Linked tasks*, by the rule in `${CLAUDE_PLUGIN_ROOT}/skills/prd/publish.md`, where that document is a file here. It is in the same preview.

End with the path or the address and what is still open.
