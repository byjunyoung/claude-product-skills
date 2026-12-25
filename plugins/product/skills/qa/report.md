# The report, and closing

## Where it goes

`{qa.report_dir}/{date}-{target}/`, with `evidence/` and `defects/` in it. `{target}` is the ticket's number or a short name of letters, digits and hyphens, never a title copied out: it goes into commands. Null: ask once, offering the current folder. Settle it before the first line. Files are `{line}-{step}-{what it shows}`; a picture of the design is `{line}-design-{frame}`, and one that shows both is `{line}-{step}-design-beside-page`. In a folder that git tracks, say that captures may show real people's data, and offer to have it ignored.

## Building it

From one file, so that every report has the same parts in the same order:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/qa-report.py '{folder}/report.json' '{folder}/report.html' --single-file
```

The fields are described at the top of that script; read them there. It warns about a cell that is one long paragraph and about evidence without a caption: build until it does not.

| Part | From |
|---|---|
| Head | The target, the server, the build **as read from the page**, date, who ran it. For the design: the version with its id, or `live file` and why |
| Summary | The counts, both passes apart, and three to five sentences |
| What was checked, and why | The scenario; requirements with their tasks and lines |
| Done conditions | Each with its result and the grounds |
| Scope | Checked; not checked and why; removed, with the decision |
| Environment and method | Login by its role, browser and widths, how writes were refused and how many |
| Lines | As written; steps, seen, notes; verdict; evidence. `group` says which pass: *As designed: Booking form* |
| Defects | In the form of `verification.md`. Severity in the words of `qa.severity`, frequency in those of `qa.frequency`, fields as in `qa.report_fields`; null grades leave the grades out, and null fields make it a plain sentence with its evidence |
| Usability findings | `usability`: criterion, where, seen, change, left, grade. Observations after them |
| Deviations, risks | What moved and why; each risk with who has it |
| History, evidence | The task's own, and every picture |

**The verdict**: `pass`, every line that was run passed and no defect is open. `conditional`, passed, but something has to be true before release: name it. A line left *not verified* or *needs confirmation*, or judged *intermittent* or *conditional*, makes it at best this. `fail`, an open defect of the first two grades of `qa.severity`; with no grades, any open defect that breaks a done condition. An open defect below that is `conditional`.

**It is a document, not your notes.** For somebody who was not there: whole sentences in the written register of the team's language, one thing per item, what is quoted quoted exactly. *Sale switch off, 2x, ok* becomes *The sale switch is off* and, as a note, *Checked twice, with the same result*.

Show the summary, every defect and every finding in the reply as well, **with the pictures themselves**, the design's frame beside the page. Where the reply cannot show pictures, as in a terminal, open the report in the person's browser, and give each defect the path of its picture. Then wait. The file carries all its evidence: say so before it goes to anybody outside the team. Sending it is the person's. A report built again after a verdict changed is a new file, and the one that was sent is out of date.

## Closing

Only after the person has **read the report**. A go said before that is not one. **A verdict that changed since they read it**, after a repair say, means a new report, and that one is read first. Then one preview, whole:

- **Ticks**, where `qa.close.tick` is true: the QA steps that passed, and done conditions all of whose lines passed. The body is read fresh, and only those boxes change
- **The mark**, `qa.close.signal`, by its `kind`. Null: none. In a comment, `{build}`, `{passed}`, `{lines}`, `{removed}` and `{report}` are filled in from the round, and the preview shows it filled

| | In a ticket, by the adapter | In a task's own file |
|---|---|---|
| Ticks | *Updating an existing ticket* | An edit of those boxes |
| `comment` | *Leaving a comment or a label* | A line under *Change summary* |
| `column` | *Putting it on the board* | Its `status` |
| `label` | *Leaving a comment or a label* | None: say so |

- What that sets off, by `task.policy.doc`: a ticket that closes itself, say
- What is **not** done: boxes left open, and why

Close with `shall I proceed? (go / changes)`. Afterwards read it back, and say what it now shows. With `qa.close.tick` false and no mark, nothing is written: the report is the end.
