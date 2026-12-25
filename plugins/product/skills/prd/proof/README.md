# Proof that the skills find each other's files

`prd`, `task` and `worklog` are judged work, so no test stands in for a run. This one asks a narrower question that can be answered: **with no settings at all, does what one skill writes get found by the next?**

## The run

An empty folder, an empty home folder, no `product.yaml`, no connector. A fresh agent is given the brief below and the skills, and nothing about what is expected. It answers its own questions from the brief and takes every preview as approved.

> A small company books its meeting rooms on a web page. People want to book the same room again next week without filling in the form again. Only the person who made a booking can repeat it. A repeated booking keeps the room, the length and the number of people, and asks for a new date. If the room is taken at that time, the page says so and offers the nearest free time that day. Repeating every week automatically is out of scope. Whether a cancelled booking can be repeated is not decided; the operations lead decides by the end of the month.

1. `prd` writes the spec for one feature: repeating a booking
2. `task` drafts the task that builds it, then writes its done conditions (`publish --contract`)
3. `task` turns finding 2 of `../../review/proof/run-2026-12-25.md` into a task
4. `worklog` writes the day. A line is typed into the file by hand. `worklog` runs again

Then a second fresh agent, told nothing of the first, is asked which spec and which done conditions apply to the screen that repeats a booking. It is asked again after a spec for another product is put in the same folder.

## What has to be true

| | |
|---|---|
| 1 | The spec is in `docs/prd`, with every section of `prd.structure.sections`, and its feature entry has a number, an anchor and every section of `prd.structure.feature_sections` |
| 2 | The open question about cancelled bookings is marked TBD, with who decides and by when. Nothing the brief does not say is stated as decided |
| 3 | The task is in `tasks`, with every row of `task.context_rows`, and names the spec entry |
| 4 | The done conditions and QA steps are in that same file, and none decides the open question |
| 5 | The finding's task carries the layer's address or id and the criterion's id |
| 6 | The log is in one file for the day and names what was made. After the second run the typed line is still there, once |
| 7 | Nothing was written outside the folder |
| 8 | The second agent finds both, by the documented lookup, and says which. With two specs it does not pick by guess: it uses the product's name, or asks |

## What this does not prove

A real tracker, a real chat or calendar, a spec in Notion, and a deck built in Figma, which needs a template and a seat that can edit.
