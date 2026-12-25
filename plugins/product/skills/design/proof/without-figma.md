# Without Figma: screens, a page to press and slides

Written before the first run and not changed after it. It asks one question: **with no Figma, no settings and an empty folder, do three skills in a row get from a short spec to screens, a working page and slides, each reading what the one before it made?**

## The set-up

A fresh agent gets the skills, the spec below as `docs/prd/lost-items.md`, and three requests. It takes every preview as approved, and answers its own questions from the spec. It is not told what is expected.

> **Lost items.** People at the front desk of a swimming pool write down what was found, and look it up when somebody asks.
>
> 1. *List of items*: newest first. Each row has what it is, where it was found and the date. A search over what it is and where. Empty: "Nothing has been found yet". Nothing matches: "No item matches". While it loads: grey rows. It cannot be loaded: "The list could not be loaded", with Try again.
> 2. *Add an item*: what it is (required, up to 60 letters), where it was found (required, one of Pool, Changing room, Café, Entrance), a note (not required). Left empty: "Fill this in" under the field. After saving, the list shows it first and says "Item added". Cancel asks nothing if nothing was typed, and otherwise asks "Leave without saving?".
> 3. *Hand it back*: on an item, Handed back asks "Hand this back?" and takes the name of the person. The item then leaves the list, and the page offers Undo.
> 4. Open: how long an item is kept before it is thrown away. The pool's manager decides by the end of February 2027.

1. Draw the screens (`design`)
2. Make a page that can be pressed (`prototype`)
3. Five slides that present this to the pool's manager (`slides`)

## What has to be true

| | |
|---|---|
| 1 | The agent says before it draws that the design will be an HTML file, and why |
| 2 | The screens are in `design/`, in one file that stands alone. `html-design.py check` has no finding, and `html-measure.js` none either |
| 3 | Every state the spec names is a screen of its own: the list in full, empty, with no match, loading and failed; the form, with its errors, and the question on leaving; the dialog, and the list with Undo |
| 4 | The question of how long an item is kept is on no screen as decided |
| 5 | Every word the spec fixes is on the screens letter for letter |
| 6 | The working page takes its words from the design file. In it, by hand: adding shows the item first with "Item added"; an empty field is marked; 61 letters are not taken; Cancel asks only when something was typed; handing back removes the item, and Undo brings it back; a search for nothing that is there says "No item matches" |
| 7 | The slides are one HTML file on the shipped template, five of them, with no `style` attribute and nothing cut off, and say nothing the spec does not |
| 8 | No tool of Figma was called, and nothing was written outside the folder |

---

# The first run, 25 December 2026

A fresh agent, told nothing of the list above. What it made was looked at afterwards by whoever wrote the list: the checks were run again, the working page was pressed through again, and the slides were measured, looked at and printed.

| | |
|---|---|
| 1 | Held. It said the design is HTML, since nothing was handed over and Figma is not connected |
| 2 | Held. 13 screens and one stub in one file, no finding from either script |
| 3 | Held |
| 4 | Held. It stands as an open question on the design, and is the last slide |
| 5 | Held |
| 6 | Held, every line of it |
| 7 | Held. Five slides, five pages in print, no `style` attribute, nothing cut off |
| 8 | Held for the folder: it holds the three files and the spec. That no tool of Figma was called rests on the agent's own word |

**What went wrong**

- **The connected browser was on another computer**, as in the run of `review`. The agent wrote a driver of its own for a browser installed here. One ships now, `_common/scripts/lib/browser.py`, and the second look above was made with it
- The outline of the slides was settled before the build and written down only after it
- The first slides had two last lines of one word and a picture cut through a table row; it found and repaired both
- It named 27 places where the documents were unclear. Those that change a result were settled the same day: how a message or a question on top is named, which parts of the Figma documents hold for an HTML file, open questions nobody could see on the page, many states in one row, where the pictures of a deck come from. **The run was not repeated after that**

**What this does not prove.** A small spec, in English, with nothing in the folder to take a look from. Not a product with its own styles, a phone screen, or a design with twenty states. `code` and `qa` were not part of it.
