# The daily log

**Never ask.** Nobody may be there. What is missing is skipped and named in the closing summary. There is no preview either: the target is a file in the person's own folder, and every other system is only read.

## 1. The date

Today in local time, from the shell (`date +%Y-%m-%d`), never from memory. Everything below uses this one value. A day the person names replaces it.

## 2. Where the tasks are

The tasks are read from `task.record`. Where `task.record.type` is `none` or null, they are read from `task.mirror`. Where that is `none` as well, skip section 3 and say so.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --kind trackers --type {type} --role {record or mirror}
```

It prints the document that holds the calls for that tool. Read it whole. Pass `none` for a null type. A refusal means the tool, or that side of it, is not supported yet: skip section 3, say it in those words, and never improvise the calls or fall back to a tool the settings do not name.

Unless the record is markdown, read the tracker's **current** field names before the first query. Names drift, and a query with an old name returns nothing, which looks exactly like a quiet day.

## 3. What moved

Ask the adapter for *what moved on a day*. **By last edited, never by created**: work in progress was created weeks ago.

- **Mine**: assigned to `worklog.me.tracker_user_id`. Where that is null, nothing says whose a task is: put them all under the `tasks` section, and say they were not told apart. Never guess from a name or from who edited last.
- **The team's**: everyone else's. **Only where `worklog.sections.team_tasks` names a heading**; otherwise do not collect them. Names come from `worklog.people`, and an id that is not there is looked up once in the tracker's own directory, or shown as it is.

Per task:

- **Title with its address**: the ticket's url, or the file's path for a markdown record. A later review joins months of entries by it, and titles get rewritten.
- **Status, as a change where there was one.** Look for the same address in the last ten files in `worklog.out.dir` from before the day being written: `in progress → done` says something `done` does not. Not found there: write the state alone.
- Priority, project, group, progress and due date, where the task has them.
- A task whose status is one of `task.done_statuses` and got there today also goes into the front matter's `completed`.

For a **markdown record** the read is `markdown-tracker.py moved`. Name its `method` in the summary where the day could not be read exactly: `git` covers committed changes only, `mtime` goes by file times that a clone rewrites, and `none` means there are no task files yet, which is not a failure. A path that no longer exists was removed or renamed; say so and do not open it.

For a **tracker holding the only copy**, keep a ticket only where a person did something to it that day. Automation touching a ticket is not work on it.

**Say when a read could have missed something.** A day read incompletely must never look like a quiet one.

## 4. The day around it

Calls come from the adapters for `sources.calendar_type` and `sources.chat_type` (`--kind sources`, `--role calendar` or `chat`). A type of `none` or null, or `sources.chat: false`, skips that source.

- **Calendar**: `worklog.sources.calendar`, in local time, by start. Time, title, one or two key people. No working location, birthdays, out of office, or meetings the person declined. Null skips it.
- **Chat**: the day in `worklog.sources.chat_channels`, plus messages the person sent or was mentioned in. Where `worklog.sources.chat_channels` is null, that means skip chat whole: nobody asked for their workspace to be searched. Keep decisions, questions and answers, feedback, shared material and open threads. Drop chatter, bots and reactions.
- **Own notes**: `worklog.sources.notes_channel`, a channel only the person writes in. Drop what the apps in `worklog.sources.notes_exclude_apps` posted. **Carry the text across, not a link to it**: chat expires, this file does not. Null skips it.

Two things are cheap to catch now and gone later:

- **What others said**: messages *about* the person's work — thanks, praise, criticism, a proposal accepted. Sender, words as written, link. Being mentioned is not enough.
- **Decisions**: ones the person made or took part in, with the reason **as the source states it**. No reason there, no reason here.

## 5. The file

`{worklog.out.dir}/YYYY/MM/YYYY-MM-DD.md`. The front matter holds the fields in `worklog.out.front_matter`: counts are counts, `completed` lists title and address, `sources` names what was read (`tasks`, `calendar`, `chat`, `notes`). **A source that was not read is no zero**: its count is `null`, and its section says `not read` instead of `worklog.empty_line`, or a day nobody looked at passes for a quiet one. Then the sections of `worklog.sections`, in the order the settings give, each with something in it or with `worklog.empty_line`.

| Key | What goes in |
|---|---|
| `did` | Three to six lines: the person's own work, and the discussions they drove |
| `meetings` | One line each, with the decision or the point of it |
| `tasks` | Section 3's tasks |
| `team_tasks` | Section 3's team tasks, each with its owner |
| `decisions` | What was decided, and the stated reason. One line each |
| `said` | Sender, quote, link |
| `evidence` | Links to what the day produced: a change request, a design, a document, a release note |
| `notes` | Own notes as written, with time and link |
| `follow_ups` | Open threads, each with what it waits on |
| `tomorrow` | One to three unticked boxes, from what is unresolved |

**The file may be there already**, from this morning or with things typed by hand. Read it whole, and keep a copy in a temporary folder before touching it:

```bash
cp '{file}' '{before}'
```

- In a line with an address that this run also has, **only the values change**: status, priority, progress, due date. Every other word stays, since the person may have added to a line this skill wrote. Where it is not clear which part is the value, leave the line alone and add a new one under it
- Every other line stays exactly as it is, in its place, ticks included. It may have been typed by hand, and nothing marks which were
- New lines go after what is in the section, and only if the section does not already say it
- `worklog.empty_line` goes away once its section has something

Then compare, whatever was changed:

```bash
diff '{before}' '{file}' | grep '^<'
```

It lists every line that is no longer as it was. Each has to be a count in the front matter, `worklog.empty_line`, or a line where nothing but one of those values differs. **Anything else is put back from the copy.**

## 6. The days behind

Look back `worklog.backfill.business_days` business days, no further, so that a long absence does not turn into a quarter's worth of writing. **Where there is no earlier file in `worklog.out.dir` at all, skip this**: someone's first run should not leave them three empty days.

- **No file for a day**: write it, from the same sources for that date.
- **A file with a section still at `worklog.empty_line`** or blank: fill that section if a source has something now. Touch nothing else on the page.

Say how far back it looked and what it filled.
