# Without Figma — the same work in an HTML file

Read in place of the other five documents when the design is an HTML file. `${CLAUDE_PLUGIN_ROOT}/_common/design-source.md` has the form of the file and its marks. The five kinds of work are the same, and so are the preview and the go.

## Before the first screen

**The settings**: `python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py <the file's path>`. `naming`, `layout.frame_gap` and `design.dir` are used. **Read as well**, since they hold for any design: in `stub.md` *Names and sections* and *What is missing*, and in `screen.md` section 3, where words and values come from.

1. **Look for what the product already has.** A running page, a repository with styles or components, screenshots, an earlier file in `design.dir`. **Nothing at all**: the first screen is the one that holds the most, usually the list. It is previewed as a wireframe, and the others are copied from it
2. **The tokens come first.** From the product's own styles, under their own names. With nothing to take them from, propose a small set — text, dimmed text, surface, canvas, line, one accent, danger, and one spacing step — show it in the preview, and say it is a proposal
3. **The width of a screen** from the product, or asked: a phone's or a desktop's. Not both unasked

## The five kinds of work

| Work | In the file |
|---|---|
| `stub` | One `data-section` per feature, one `data-screen` per state, named by `naming.section` and `naming.frame`. A missing state is an empty screen with `data-stub` and its question in `data-open`, shown in words inside the frame |
| `screen` | **Copy the nearest finished screen, whole, and change only what the target describes.** A stub's name and place are kept |
| `wire` | `data-to` on the control that leads there, with the screen's name. Under each section a line per path, in words: `New booking → booking form → bookings, with the new row` |
| `bind` | Every colour is a `--name`. Where a typed colour is a token's, use it. Where it is only near one, the person chooses |
| `repair` | By the finding's tag, below |

| Finding | What repairs it |
|---|---|
| `[duplicate name]` · `[naming]` | Rename, and every `data-to` that names it, in the same change |
| `[membership]` | Move the screen into its feature's section |
| `[arrow]` · `[coverage]` | Correct the name, or connect it. Where a screen nothing reaches is entered from is the person's to say |
| `[unbound]` | `bind`, above |
| `[external]` | Put the picture or the style into the file |
| `[clip]` | Make room first, then widen. A shorter text only when there is no room, and the person words it |
| `[overlay]` | Correct the layout. `data-over` only for what is meant to lie on top, a menu or a message |
| A usability finding | Its *recommended change* |

## Writing it

- What is not decided is drawn with a plausible value and carries `data-open` with the question. One with no place on any screen is not drawn: it goes on the section
- The preview lists the screens and what is in each, by name, and the path of the file. **A file that is there already is changed in place**: only the screens named. Read it first, since the person may have edited it
- After writing, run `html-design.py check` and look at the whole section in the browser once
- Then `/product:review` on the file, and `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`, as after every run

When the work moves to Figma later, hand this file over as the picture to draw from, and say in the report that the HTML is no longer the current one.
