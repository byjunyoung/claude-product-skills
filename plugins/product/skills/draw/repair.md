# Repairs — what a review finding needs

One row for every tag `/product:design-review` can print, and what the usability track finds. The functions are in `${CLAUDE_PLUGIN_ROOT}/_common/scripts/`: `repair-ops.js` unless another file is named.

Before planning, read the finding's node again. A review is a picture of a moment: the layer may have been moved, renamed or deleted since. If it has gone, say so and take the finding off the list.

| Finding | What repairs it | What the person decides |
|---|---|---|
| `[membership]` | `absorb` (`prep-ops.js`) into the section of its feature. Outside a section nothing else about it was checked, so plan its name, layers and arrows in the same preview | Which section, when more than one fits |
| `[bounds]` | `resizeSection` (`prep-ops.js`) where the frame is in the right section; `absorb` into the right one where it is not | — |
| `[frame overlap]` · `[split state]` · `[section overlap]` | Move by the layout rules in `stub.md` | — |
| `[naming]` | `rename`, to the form in `naming.frame` | The state's name, when the screen does not show it |
| `[duplicate name]` | `rename` one of the two. Repair this first and review again: every other finding may be about the wrong one | Which of the two keeps the name |
| `[layer name]` | `rename`, after what the layer is. The finding gives the screen and three names at most, so read the layers' ids and look at them first: `Card header`, never `Frame 1` to `Frame A`. A layer that groups nothing is better removed than named | — |
| `[order]` | `renumber` (`prep-ops.js`), previewed with `renumber(true)` | — |
| `[default]` | `setProperty`, with the value the finding calls the convention | Whether this screen differs on purpose |
| `[mode]` | `setMode` on the frame | Which mode, unless every other screen of the section is in the same one |
| `[clip]` | Make room first: let the container hug or grow, then widen it. Shorten the copy only if there is no room to make. Never hide the part or turn clipping off | The shorter copy |
| `[variant stack]` | `spread` on the component set | The gap, when `layout.frame_gap` is `null` |
| `[library overlap]` | `spread` on the section | The same |
| `[annotation]` | Remove the pins that are not an open question, by the rule in `screen.md` | Nothing, but every pin is listed with its text: once gone it cannot be read |
| `[arrow]` · `[state]` · `[coverage]` · `[label]` | `wire.md`. An arrow whose screen is gone is asked about, not deleted | Where a screen nothing reaches is entered from |
| `[unbound]` | `bind.md` | Every colour that would change by being bound |
| `[stale layout]` · `[stretched row]` · `[double border]` · `[stacked fields]` · `[field align]` · `[overlay]` | `screen.md`. Correct the setting the finding measured — spacing, sizing, alignment, which layer carries the border — and not the position that came out of it | — |
| Missing required state ✋ | A stub by `stub.md`, then the screen by `screen.md` | Whether the state exists at all |
| `[section]` | Nothing. The section asked for is not on the page: check the link | — |
| A usability finding, by its criterion's id | Its *recommended change*, drawn as `screen.md` says. Where the finding offers two ways, preview the first and name the other | Which way; and any copy the finding does not give |

## How `repair-ops.js` behaves

- **Leaving out `dryRun` plans and writes nothing.** The preview is that call's return value; the write is the same call with `false`, after the go.
- **One refusal stops the batch.** `refused` says why, in words that can be put to the person. Correct the job and plan again; do not write the rest without it.
- `setMode` takes the collection's name, or its id where two share a name: the refusal prints both.
- `setProperty` takes the name as the review prints it. The full key has an `#id` after the name; when two properties share a name, `propertiesOf(id)` lists both.
- `rename` on a screen also renames the arrows, labels and state lines that carry its name, and lists them. Where two screens had the same name, no arrow says which it meant: those come back in `lines`, unchanged, and the person says whose they are. `spread` moves only what covers something.

## What is not a repair

- **Repairing one finding by breaking another rule.** Review again after the write, as every run does.
- **A finding the person wants to keep.** Leave the layer alone and say that `/product:design-review` records it as an exception, with a reason.
- **Anything beside the finding.** Something else that looks wrong is mentioned, not repaired.
