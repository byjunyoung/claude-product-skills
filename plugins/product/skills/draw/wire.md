# Wire — arrows, labels and state lines

Uses `${CLAUDE_PLUGIN_ROOT}/_common/scripts/arrow-build.js`: the CFG line, the whole file, then the calls.

| Function | What it does |
|---|---|
| `find(section, name)` | A frame's place, read live. Looks in the other sections too when this one does not have it |
| `straight(section, from, to, opts)` | A straight arrow, out of the side the target is on |
| `trunkElbow(section, from, to, trunkX, opts)` | Out, along a shared trunk, across. Give every branch of one source the same `trunkX` |
| `detour(section, from, to, corridorY, opts)` | Up and over, when something is in the way |
| `arrow(section, name, points, opts)` | Any other path. `opts`: `dashed`, `bidirectional`, `stroke` |
| `hits(section, points, except)` | The frames a path would cross, in any section. Try `straight` first, and change it when this is not empty |
| `pill(section, arrowName, text, x, y)` | A label, centred on that point. After every arrow, or a line runs through the words |
| `stateLink(section, upper, lower, opts)` | The line joining two states of one screen |
| `styleOf(line)` | Everything about an existing line's look, dashes included, to hand to the one that replaces it |
| `lookOf(line)` | Its colour, weight and opacity only, as the `stroke` of a new line |

**The name is the data.** `Login-Default --> Home-Default`, `[label] Login-Default --> Home-Default`, `[state] List-Default ~ List-Empty`: redrawing works by reading names. An arrow is a child of the section it starts in. Connectors are a FigJam thing and fail in a design file.

## What gets an arrow

| What happens | Drawn as |
|---|---|
| A person does something and the screen changes | A solid arrow, labelled with what they did |
| A result that stays on the screen: a wrong field, nothing found | A state line, if it sits in the same column |
| The same, but the result is one frame several flows share | One dashed arrow, from one of them |
| Two states of one screen | A state line |

- **Several states of one screen going to the same place: one arrow, from the main one.** The others are in the flow through their state lines. A fan of arrows into one point tells nobody anything
- **One control leading to three or more places: one trunk, one label on it**, and an arrow to each
- Label with the words on the button, read from the screen. A guess is marked in the preview
- Solid, dashed and heads carry the meaning. Colour does not: there is one, `arrows.color`

The preview: `source --> target │ label │ solid or dashed │ new, moved or removed`.

## How a line runs

- From the middle of one side to the middle of the facing side, stopping `arrows.head_gap` short, and **meeting that side head-on**. Coming over the top it enters the top; running down along the left side leaves the head pointing at nothing
- Straight if it can be, one trunk if not, over the top if something is in the way
- When asked to start from a particular button, leave the side at that button's height. The review only checks that a line starts on the frame's edge, so this passes. If the button is not found, start from the middle and say so
- **Arrows already on the page set the look**: read one with `lookOf` and pass it as `stroke`. It leaves the dashes out, since they say what the new line means. The settings are for a page with none
- Two arrows between the same screens, one each way, are one arrow with two heads if they mean the same, or kept apart if not
- A branch with a label needs `arrows.trunk_to_target_min` between the trunk and the screen, or the label covers the head: move the screen if it is less
- A label sits on the part of the line only its own arrow uses, clear of the head; on a line coming down into a screen, in the band `arrows.label.offset_from_target` above it. If the review says it covers something, in this order: onto its own branch; to the first corner; send that arrow out of another side; for a short arrow, just above the line. Smaller type is last
- **As many arrows in a call as can safely be run again.** Read what is there before making more: two lines of one name confuse every later redraw

## State lines

- Straight down, from an upper state to the next one below, in one column with nothing between
- **A state line never bends.** Where the two are in different columns, or something sits between them, that is a layout to correct by `stub.md`. If it cannot be moved, use a dashed arrow
- The upper frame's name comes first

## Redrawing after things moved

1. Collect every line whose name holds an arrow or a state mark, in the section asked for, and those that end in it from others. An arrow that crosses sections follows only the one it starts in, so it is the first to be wrong.
2. The preview says how many change, and which look drawn by hand.
3. For each whose two screens exist: read `styleOf`, find the new path, remove the old line, draw the new one with that `stroke` and `bidirectional`, and put its label on top again.
4. **One whose screen is missing is not deleted.** Say which screen it wanted. If something nearby is plainly that screen with a new name, offer to rename the line.

## Screens nothing reaches

The review lists them as `[coverage]`. A state takes a state line to its neighbour. The result of an action takes an arrow from the action. A screen already joined by a state line is reached, so it needs nothing more. If no way in can be worked out, ask: that may be the finding. **A state line makes the review pass without answering it**, so a dialog or a result that nothing on any screen opens is listed as open even when a line now joins it.
