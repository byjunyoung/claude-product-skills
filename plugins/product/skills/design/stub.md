# Tidy and stub — names, sections, places, and what is missing

Uses `${CLAUDE_PLUGIN_ROOT}/_common/scripts/prep-ops.js`: the CFG line, the whole file, then the calls.

| Function | What it does |
|---|---|
| `createSection(name, x, y, w, h)` | A section in `section_style`, sent behind everything so it covers nothing |
| `absorb([[frameId, sectionId], …])` | Moves frames into a section, keeping each where it is on the canvas. Set the new position after |
| `resizeSection(section)` | Fits the section to what it holds, plus `layout.section_resize_margin`, and returns the neighbours it now covers. An empty list is what you want. `w, h` after it make room for content still to come |
| `renumber(dryRun)` | Gives the `NN.` numbers again in canvas order, passing over excluded sections and protected numbers. `renumber(true)` only lists the new names, for the preview |
| `placeholder(section, name, desc, w, h, x, y)` | A dashed frame in `placeholder_style` |

`absorb` groups the frame inside the section and ungroups it. `appendChild` checks fonts, and refuses a frame holding text in a font that is only on somebody's computer; this way does not. If it is refused even so, move the frame over the section, select it, and ask the person to nudge it: Figma takes it in.

## Names and sections

- **A frame** is named as `naming.frame` says: the screen, then its state from `naming.states`. Read the screen's picture before naming it. Never make up a state name
- **A section holds one feature**, on every part of the page. Not one feature here and one kind of screen there, and never modals gathered apart from the screens that open them
- **A section's number follows the order a person goes through the features.** All sections look the same: colour never carries a meaning
- Where the page already has sections, follow how they are named and styled

## Where things go in a section

```
row 1      the main path, left to right: entry -> steps -> done
row 2      what branches off, under the screen it comes from
column     the states of one screen, straight down under it, nothing between
```

- **States of one screen stay together.** A dialog that opens from the screen goes to the next column or row, never between the screen and its states: the line joining them is straight and would run through it
- The gap between stacked states is `layout.frame_gap`; when that is `null`, the gap the section already has; when it has none, ask. **Never 0: a line joining two frames that touch has no length**
- Where a labelled arrow runs between two columns, the space between the screens is at least `arrows.trunk` plus `arrows.trunk_to_target_min`, whatever the other gaps are.
- Columns are `layout.column_grid` apart. Sections of one area share a row, tops level, `layout.section_gap_same_row` apart; the next area starts a row below, by `layout.domain_row_gap`. A `null` one is measured off what is there, and said in the preview
- **When arrows cross or run long, move the screens**, not the arrows
- A section does not grow by itself. Resize it after adding to it (with `layout.section_resize_margin` at `null` there is no margin: measure the one the page uses, and pass the size with it added), and if it now covers a neighbour, push that neighbour along by the row's gap and check again

## States that repeat on many screens

**Drawn once, on the common page** (`naming.common_page_pattern`, frames starting `naming.common_frame_prefix`), and nowhere else. A screen that draws none of its own uses that one; it needs no copy and no note saying so.

**Judge by what is on the screen, not by the name.** A state that still shows the screen's own table, filters or header belongs to that screen, however general "Empty" sounds. Only a message that replaces the whole page and carries nothing of it is common. A list's empty state is nearly always the first kind. When it could be either, ask.

Copies already scattered over the screens may be gathered: list them, check each is a stub and not a drawn screen, then remove them behind the go, with the lines that pointed at them.

## What is missing

**Read a finished page first.** How many states does one screen have there, which, and is there a picture of the dialog with something chosen? That is this product's habit, and it outranks a general list. If this file has no finished page, look in the file it was branched from or the product's main one. Say which page was read, or that none was found.

Then two questions for each screen:

1. **Which states does it owe?** `naming.required_states`, by type. A screen is often two types at once — a list with an editing panel is a list and a form — so take every row that applies.
2. **Where does each control lead?**

| On the screen | There should be |
|---|---|
| Delete | A confirmation with a way out, and what the person sees after |
| A row or card that can be pressed | What it opens |
| A form that can be left half filled | What happens on leaving |
| An upload | A failure, and a wrong kind of file |
| A stated limit | The limit reached |

The preview lists each missing one with what it was worked out from. Then:

- **Something already answers what it looks like** — the spec, or a screen like it — → draw it (`screen.md`), if drawing was asked for
- **Nothing does** → a stub, whose text says what is not decided: `TBD (needs confirmation): …`. Never write a rule nobody made as if it were settled

**A stub is work owed.** The report counts it as missing, not as done.
