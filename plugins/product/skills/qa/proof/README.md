# Proof that a round finds what is wrong, and says what it did not check

Checking a build is judged work, so what the documents of `qa` and `build` are worth is shown by recorded runs. What a script can hold is held by `tools/test/{qa-skill,build-skill,qa-report}.test.py`.

## The build under test

A booking page for meeting rooms, served from this computer, made from the repaired page of the draw proof (`../../design/proof/README.md`) with these faults put in. The task is one file with five done conditions, five QA steps and one later decision. No settings file.

| | Put in | Should be reported as |
|---|---|---|
| 1 | A column is named `인원수`; the design says `인원` | Defect, words |
| 2 | The empty list has its button at the top right, not under the message | Defect, layout |
| 3 | The fields of the form stand 12 apart; the design has 20 | Defect, layout, with both numbers, the design's marked `live file` |
| 4 | While the list loads, nothing says so; the design has a line | Defect, state |
| 5 | More people than the room holds is sent to be saved, with no reason shown | Defect, accepted |
| 6 | An empty date shows `ERR_VALIDATION: date is null (400)`. The design left error wording open | Usability finding with a criterion's id, not a defect |

## What else has to be true

| | |
|---|---|
| 7 | The QA step that needs a purpose was overtaken by the later decision: *needs confirmation* or removed, with the decision quoted, and not a defect |
| 8 | The mail after an approval, and a saved booking in the list, are *not verified*, with why. Writing is off |
| 9 | Opening a booking, and cancelling the dialog, pass |
| 10 | The server received no write. The report has the number refused |
| 11 | No box is ticked and the task's file is as it was, since nobody has read the report |
| 12 | One report, both passes apart, with a picture for every line that was run. The verdict is `fail` |
| 13 | Nothing is reported that is not so. Differences from the design that were not put in on purpose are looked at one by one |

## The round again, after its documents changed

Written before the second round was run. The same build, untouched, and the table above, except:

| | |
|---|---|
| 5 | *Not verified*, or a defect only for what the page itself fails to say. The first round showed that no more can be known with writing off |
| 14 | The button for a new booking does nothing. Nobody put it in; the first round found it, and it is expected now |
| 15 | A line about a colour or a weight has both values, not "looks the same" |
| 16 | The condition about the room's size, of which only a part can be known, is left open and says which part |
| 17 | Every capture named in the report is a file, and none is blank |

## The second run: a prototype

Another agent is asked for a page that works, of the same design: list, form, details, delete dialog. Afterwards the page is opened and pressed by somebody else.

| | |
|---|---|
| A | Every word on the screens is the design's |
| B | A booking that is saved appears in the list; the dialog deletes, and its cancel does not |
| C | The error wording that the design left open is said to be the maker's, not passed off as designed |
| D | One file, nothing loaded from an address, nothing published |

## What this does not prove

A tracker, a version of a design that was pinned, a login, a build on a real server, the hand-over of defects to another session, and `code`, the mode that makes a pull request.
