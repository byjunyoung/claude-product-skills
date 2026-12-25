# The period review

Reads the daily files of a period and writes a short list of what the person accomplished, in sentences that survive being pasted into a self-review or a CV. It works from those files alone. It does not go back to the tracker or to chat: what was not captured is missing, and the honest answer is to say so.

- **The person decides what mattered.** A daily file knows a status changed, not whether it was important, how much of it was theirs, or what it can be measured by. Those are asked. No answers, no statements.
- **Numbers come from the person.** With none, the sentence carries `worklog.review.unknown_metric`. A vague figure is worse than a missing one: it gets read back as fact by someone who can challenge it.
- **It does not rate the work**, or compare it with anyone's.

## 1. The period

A month (`2026-08`), a quarter (`2026-Q3`), a year or a range. None given: ask for one first.

Read the front matter and body of every file of the period in `worklog.out.dir`. Say how many there are and how many working days have none, **before** asking anything: a review of eleven days out of twenty-two is a review of eleven days. No files at all: stop and say so.

## 2. One piece of work, not many days

Group the entries of the `worklog.sections.tasks` section by address (the url, or the path). An address on many days is one piece of work. **Fall back to the exact title** only for entries without an address, and say which groups were joined that way: a renamed task splits in two, and two tasks that shared a name merge. An entry with neither stands alone; count them.

From the files alone, each group has: first and last date, the number of days it appears, whether and when it reached one of `task.done_statuses`, every link collected for it, and the quotes in `worklog.sections.said` that name it.

## 3. Which to write up

Order them by what makes one worth writing: it finished, it ran for days, it left evidence, someone said something about it. Propose the first `worklog.review.max_items` (null: all) and list the rest without asking about them. The person strikes or adds.

## 4. The interview

**One item at a time, its three questions together.** Splitting them turns ten items into thirty rounds, and the review is abandoned halfway. Use AskUserQuestion where the likely answers are known.

| Asked | Why the files cannot say |
|---|---|
| Role | They record who a task was assigned to, not whether that person led it, did part of it or reviewed it |
| Measure | What the result is counted in: items, time, a share, an incident avoided |
| Learned | A tool, a method, a piece of knowledge about the field |

"None" is an answer.

## 5. The sentences

`worklog.review.sentence` picks the form. `xyz`: accomplished *what*, measured by *which figure*, by doing *what*, with the figure inside the sentence. `plain`, or null: what was done and what changed.

Start with the outcome, not the activity. Name the role where it was anything but leading. Two lines at most, then a line of its own with the dates and the evidence links.

Each item goes under one heading of `worklog.review.sections`:

| Key | What goes in |
|---|---|
| `projects` | Work that shipped or finished |
| `collaboration` | Work whose point was other people: mentoring, reviews, bringing teams together |
| `documentation` | Guides, specs, systems others now use |
| `learned` | The answers to *learned*, one short line each |
| `feedback` | Quotes, word for word, with their links |
| `company` | Work for the company outside the projects |

Where two fit, the one that names the contribution wins over the one that names the thing made. Where the fitting one is null, use the nearest that has a heading.

## 6. Preview, then write

`worklog.review.out` says where. An item goes to the year it **ended** in, so a period across New Year writes two files. Null: the result stays in the conversation, and there is nothing to approve.

Read the file first. **An item is already there if its evidence or address is.** It is left as it is unless the person's answers change it, and then the preview shows the old line and the new.

Show every new entry in full under its heading, each entry that would change, and the file it goes to. Close with `shall I proceed? (go / changes)`.

On go, add the entries under their headings, creating the file and headings that are missing. Read it back and check that nothing that was there has moved or gone.

End with what `SKILL.md` asks for, and with every sentence still carrying `worklog.review.unknown_metric`, so the person knows what to come back and fill.
