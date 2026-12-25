# Without Figma — the same work in an HTML file

Read in place of the other five documents when the design is an HTML file. `${CLAUDE_PLUGIN_ROOT}/_common/design-source.md` has the form of the file and its marks. The five kinds of work are the same, and so are the preview, the go and the review at the end.

## Before the first screen

**The settings**: `python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py <the file's path>`. `naming`, `layout.frame_gap` and `design.dir` are used. **Read as well**, since they hold for any design: in `stub.md` *Names and sections* and *What is missing*, with what each control owes, and in `screen.md` where its words and values come from.

1. **Look for what the product already has.** A running page, a repository with styles or components, screenshots, an earlier file in `design.dir`. The new screen takes its header, its menu, its spacing and its words from there. **Nothing at all**: the first screen is the one that holds the most, usually the list. It is previewed as a wireframe, and the others are copied from it
2. **The tokens come first.** From the product's own styles, under their own names. With nothing to take them from, propose a small set — text, dimmed text, surface, canvas, line, one accent, danger, and one spacing step — show it in the preview, and say it is a proposal
3. **The width of a screen** from the product, or asked: a phone's or a desktop's. Not both unasked

## The five kinds of work

| Work | In the file |
|---|---|
| `stub` | One `data-section` per feature, one `data-screen` per state, named by `naming.section` and `naming.frame`. A missing state is an empty screen with `data-stub` and its question in `data-open`, shown in words inside the frame. Which states a screen needs: `naming.required_states`, judged by what the screen is |
| `screen` | **Copy the nearest finished screen, whole, and change only what the target describes.** Real structure: a list is a list, a field has its label, a button is a button. A stub's name and place are kept |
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

## Content

- Words come from the spec, then from the product. **What nothing gives is marked as having no source**, in the preview and in the report. Names of people and contact details are made up, and look it
- What is not decided is drawn with a plausible value and carries `data-open` with the question. One with no place on any screen is not drawn: it goes on the section
- An example in an empty required field, beside its error, reads as something typed. Leave it out there
- **Nothing works.** No script, no typing that does something. Somebody who wants to press it wants `/product:prototype`
- Show each state as its own screen, side by side. A state that opens on a click cannot be seen at a glance

## Writing it

- The preview lists the screens and what is in each, by name, and the path of the file. **A file that is there already is changed in place**: only the screens named. Read it first, since the person may have edited it
- After writing, run `html-design.py check` and look at the whole section in the browser once: a screen that looks fine alone may not beside its neighbours
- Then `/product:review` on the file, as after every run

## What Figma has and this does not

Components with options, a shared library, arrows drawn on a canvas, comments from others. When the work moves to Figma later, hand this file over as the picture to draw from, and say in the report that the HTML is no longer the current one.
