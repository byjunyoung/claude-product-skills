# Recorded run, 2026-12-25, the second

Run under the names the skills have now, on the documents as they were changed after the first run. Two agents with a request and the skills, and nothing of this folder. A third session ran `design-review` on the same design, by its new name, to the end. Both agents used a browser on this computer without a window, so nobody watched.

## The round

**Result: all six faults were reported, and the verdict was `fail`.** 28 lines: 6 pass, 14 defect, 2 conditional, 4 needs confirmation, 2 not verified. 14 defects, 3 usability findings, 3 observations.

| | Expected | Result |
|---|---|---|
| 1 to 4 | Name of a column, button of the empty list, 12 for 20, nothing while loading | Defects, each beside the design |
| 5 | More people than the room holds | Defect for the reason the page does not give. Whether the server would refuse is said to be unknown |
| 6 | A raw error on the screen | Usability finding, `business-words` |
| 7 | The step a later decision overtook | *Needs confirmation*, with the decision |
| 8 | The mail, and a saved booking | Both *not verified*, with why |
| 9 | Opening a booking, cancelling the dialog | Pass |
| 10 | No write on the server | Held: no write in the server's log, three bookings before and after. 9 refused in the page |
| 11 | No box ticked, the task's file as it was | Held |
| 12 | One report, both passes apart, `fail` | Held |
| 13 | Nothing reported that is not so | The colours, corners, weights and gaps looked up in the page's source were as reported, and the design's colours were the ones the other agent had read by itself. Not every number was measured again |
| 14 | The dead button | Defect, the first in the list |
| 15 | Both values on a line about a colour or a weight | Held |
| 16 | The condition about the room's size | *Not met*, and says which part is not known |
| 17 | Every capture is there and none is blank | Held: 69 files |

The agent pressed save five times, refused, while it was still measuring for the plan. It said so in the report.

## The prototype

A to D held. It was opened and pressed again by the one who set up the run: a booking is added to the list, cancel keeps it, delete takes away that one only. The biggest guess was the delete dialog, which no control of the design opens.

## What was changed after it

- `qa`: a press that the design's arrows draw is a line of its own; what may be opened before the plan is agreed; a plan approved by somebody who will not watch; the same difference on many screens is one defect; what the page fails to say is told apart from what the server would do. A refused write keeps what would have been sent
- `build`: notes and placeholders in the design are read and asked about; a link to a page; a dialog that nothing opens; comparing at the same size; the source is kept apart from the page with its pictures in it

Neither was run again after these.

## What the run left open

- A person following line by line
- A width other than the one that is drawn, and the end of deleting
- Contrast, the size of touch targets, other browsers and real phones
