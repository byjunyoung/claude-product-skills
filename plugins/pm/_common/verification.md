# Verifying a build in the browser

The rules every skill follows once it is clicking through a running build — `/pm:qa` against what the work was accepted on, `/fig:design-qa` against the design. Each skill decides **what** is checked; this file decides **how** a check is run, judged and evidenced, so that the two never disagree about what "verified" means. It ships byte-identical in both plugins.

## Access

- Confirm the address and the data scope. Do not touch scope the request said to leave alone.
- **Never enter login or authentication details on the user's behalf** — not a test password, not a temporary one. Ask for the screen to be brought up, then take over.
- Before verification starts, record the current state — total counts, the values of the items about to be touched. It is the reference for before-and-after comparison and for restoring.

## The window

- The browser window the checks run in is the one the user can see: bring it to the front and name its tab after what is being verified, so whoever is watching knows which window to look at.
- Recordings are 16:9 — the window's inner size measured before recording starts (1440×810 is a sensible default), not assumed from the outer size.
- A width the window cannot reach (wider than the screen, or narrower than the browser allows) is checked in a same-origin frame of that exact size inside the page, scaled down to fit when wider. Say in the report which widths were checked that way.

## Data handling

- **Do not create or delete.** Go as far as the modal appearing, the required-field guard, and cancel.
- A check that has to press save runs with writes blocked in the page: wrap the page's request function so every non-read request is refused, press save, and read the result on screen. Count the refused requests and put the number in the report — zero writes sent is a claim the report makes, so it is counted rather than assumed.
- If a value was changed, **restore it before saving**, or leave without saving. Any change that could not be restored is recorded on the spot and carried into the report.
- Content changed only on screen to produce a state (a long name injected to see it wrap) is said to be screen-only in the report; the server value is untouched.

## Ways of catching what gets missed

Run these whether or not the checklist names them.

| Check | How | What it catches |
|---|---|---|
| **First action after entry** | Refresh, then switch tab, filter or search immediately | The first click swallowed whole — manual QA keeps missing it because the second works |
| **Cross-path comparison** | The same data through another route (filter vs search vs detail) | A value or image blank on one retrieval path only |
| **Count comparison** | Totals before and after a save or a toggle | Items lost or duplicated |
| **Round-trip reflection** | Change it in the detail, come back to the list | The save works but the list never picks it up |
| **Failure evidence** | When an error appears, capture the request and the console with it | Which request failed with which code |
| **Cross-list consistency** | Two screens that handle the same items | Items present on one side only |
| **Input guards** | Type into a value that is supposed to be fixed | A no-edit rule the screen does not enforce |

## Verdicts

Each line ends in exactly one of these:

| Verdict | Means |
|---|---|
| **pass** | The sentence is true on screen, in the state it describes |
| **defect** | It is false, reproduced at least twice with the conditions varied |
| **intermittent** | False once, not reproduced — kept, with the conditions it was seen under |
| **needs confirmation** | The screen and the baseline disagree, and no baseline says which is right — or a decision may have overtaken the line |
| **not verified** | Could not be reached — no account, no data, out of scope — with the reason |
| **conditional** | Passes only in part because a state could not be produced yet; becomes pass or defect once it is |

- **One failure is not a defect.** Reproduce twice, varying the conditions; separate an implementation problem from a data problem by checking the same item through another path.
- **Before calling a defect, check that no later decision removed or changed what the line asks for** — the parent's notes, the change log of the spec entry, the tracker's recent comments. A line the team has since decided against is *needs confirmation*, not a defect, and the report says which decision overtook it.
- State-dependent checks are confirmed **only after producing that state** (an unsaved-changes warning is verified by leaving with a value changed). A state that cannot be produced yet makes the line *conditional*, never *pass*.
- **A state only someone else can produce is asked for before it is written off.** Where a check needs something the screen cannot produce — a record made on the server, a value changed there, a setting switched on — whoever can produce it is asked during the round, with the request shown to the user before it goes to anyone. *not verified* and *conditional* are what the line ends in when that request went unanswered, with the request as the reason; neither stands in for making it.

## Evidence — every line, whatever the verdict

Every line gets evidence **taken at the moment it is observed**, saved to disk. A pass needs it as much as a defect: a report whose passes carry no picture reads as "I looked at everything", and going back later means touching the data a second time.

| The line | Evidence |
|---|---|
| Something is done and the screen responds (a click, a save, a modal, a search) | A recording of the whole step, from the state before to the result, or one capture per step that shows something |
| Something is only looked at | One capture, cropped to the part that matters, plus one wider shot so the reader can tell where on the page it is |
| Something is measured (a width, a height, a gap) | The measured value drawn onto the screen next to the element — outlined, labelled — and captured; the number in the report is the one on the picture |
| A defect | Every reproduction step that shows something, and the request result or console line where there is one |

- Name the files `{line}-{step}-{what it shows}` so the report can point at them and they sort in reading order.
- Where the evidence is a request result rather than something visible, capture the screen it came from anyway and put the request on the evidence line.

## A defect, written down

Defects end up filed as issues, so they are written into the issue template's fields one-to-one from the start. What is common to the whole round — project and version, build, environment (server, account permissions, data scope), the baseline documents — goes at the head of the report once, not per defect.

    {number} · {summary — one line, a noun phrase}
    · Severity: one of the configured severity labels
    · Frequency: one of the configured frequency labels
    · Reproduce: 1) … 2) … 3) …
    · Expected: … (baseline: which document, which part)
    · Actual: …
    · Evidence: files in step order · request results · count changes

Severity is cut by the size of the consequence — data loss or work stopped; core behaviour impossible or the baseline violated; information missing or lists disagreeing; copy, icons, legibility. Do not drop frequency: an intermittent defect that reads as "always" burns engineering time on reproduction. Write the verdict in plan language, and keep engineering detail on the evidence line.

A defect raised and later withdrawn stays in the report as withdrawn, with what overtook it — the reader who saw it raised needs to see it go.
