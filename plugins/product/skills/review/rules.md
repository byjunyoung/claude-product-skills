# The rules track — what the scripts measure

Read by `SKILL.md`, step 2, for a page in Figma. The scripts audit placement, arrows, component usage and colours off their tokens, and return only violations. Nothing here is judged by eye except the item marked ✋.

**Checked whatever the settings say**: frame membership, out-of-bounds frames, section overlap, variant stacking, library sibling overlap, stale layout, stretched rows, double borders, arrow geometry, pass-through, orphans. Everything else reads its pattern or threshold from the settings, and **`null` skips that check**; the report says which were skipped for it.

## Severity — what is checked, and what blocks

**The scripts set the grades**; read them, do not judge again. **blocking**: engineering reading the file as it stands would build the wrong thing. **warning**: the file reads correctly and is untidy. The grade never narrows the audit: everything found is reported.

### A. Structure

| In the output | Grade | What it means |
|---|---|---|
| `[duplicate name]` | blocking | Two frames share a name, and a name lookup returns only one of them. Report it first, then narrow to one section with the `section` input and re-run before reading the rest |
| `[section]` | blocking | The section asked for is not on this page, so nothing was audited |
| `[membership]` | blocking | A frame directly on the page and in no section, on every page. `clone()` and `createFrame` put it there by default |
| `[bounds]` | blocking | A frame outside its own section's box |
| `[frame overlap]` | blocking | Screen frames of one section cover each other. A variant stack's deliberate adjacency does not count |
| `[section overlap]` | blocking | Two sections intersect |
| `[variant stack]` | blocking | Variants of one component set lie on one another, and only the top one renders |
| `[library overlap]` | blocking | A set or component overlaps the one beside it in the same section |
| `[clip]` | blocking | Inside a screen, painted content (text, or a visible fill or stroke) is cut by a box that a component defines, or a direct child hangs off the screen's edge. A frame the screen clips itself is not judged: a scrolling list, a carousel and a cropped image are drawn that way |
| `[mode]` | blocking | The screen's colours are bound to a collection with several modes (light and dark, say), and neither the screen, a section it sits in nor the page names one. Set the mode even where the default is wanted: only that survives the next move |
| `[split state]` | blocking | An unrelated frame stands between two states of one `[screen]`. Where the section has `[state]` chains, only pairs a chain joins are judged; otherwise states are told by name |
| Missing required state ✋, **type settled** | blocking | A state in `naming.required_states` for this kind of screen that nobody drew. See *The ✋ mark* |
| Missing required state ✋, **type unclear** | warning | The same, where the kind of screen cannot be told |
| `[naming]` · `[order]` | warning | A name off `naming.frame_pattern` or `naming.section_pattern`; a section's `NN.` number that disagrees with its place on the canvas, read row by row |
| `[layer name]` | warning | A layer in a screen still has Figma's own name (`Frame 427`). Layers inside an instance are left out: they are renamed in the library's file |
| `[annotation]` | warning | More than `annotations.max_per_screen` pins on a screen, or the same pin text on `annotations.same_text_screens` screens or more, which is mostly left over from cloning |

**Inside a screen.** Six more warnings, fixed on the screen itself and not by tidying the page:

| In the output | Grade | What it means |
|---|---|---|
| `[stale layout]` | warning | In an auto layout, the space between two children is more than 1px off its spacing. Wrapping layouts, space-between and absolutely placed children are left out |
| `[stretched row]` | warning | A one-line row drawn on this page fills the height of its vertical stack, at least twice and 24px past what its content needs. A row as tall as the one beside it, a table cell and a field's inner box are not reported |
| `[double border]` | warning | A bordered instance flush against both sides of the bordered frame it sits in |
| `[stacked fields]` | warning | Two or more fields (`layout_audit.field_pattern`) in a vertical auto layout with no spacing |
| `[field align]` | warning | A field laid out in a row, top-aligned, whose label's centre is more than 4px from its control's. Same pattern |
| `[overlay]` | warning | An instance wholly inside a sibling instance. What is meant to float (`layout_audit.overlay_pattern`) is left out; with the pattern `null` the check is skipped |

### B. Flow

| In the output | Grade | What it means |
|---|---|---|
| `[arrow] … orphan` · `… passes through` | blocking | The source or target frame does not exist, or the line crosses an unrelated frame |
| `[state] … orphan` · `… passes through` | blocking | The same two, on the dashed line between states |
| `[coverage] orphan frame` | blocking | A screen that appears in no `-->` and no `[state]` |
| `[arrow]` geometry | warning | The start is off the source's edge by more than `arrows.audit.edge_tolerance`, the head is outside `arrows.audit.gap_range` of the target, or the last segment does not enter the target head-on |
| `[state]` geometry | warning | Not two points in a vertical line without elbows, names not in order from top to bottom, or an end more than `arrows.audit.edge_tolerance` from the source's bottom edge, the target's top edge or its frame's width |
| `[label]` | warning | A label under its own arrow, within `arrows.audit.label_clear` of the arrowhead, or covering another arrow |

- Sections in `pages.exclude_sections` are left out of the audit and of coverage, and **still count as frames a line may not cross**
- **Frames on a common page** (`naming.common_page_pattern`) and **on a pattern page** (`naming.pattern_page_pattern`, arrangements rather than screens) are left out of coverage. With the setting `null` they come back as orphans. Patterns still belong in a section: loose ones are `[membership]`

### C. Component defaults

A placed or copied instance keeps the library's switched-on slots, captions and icons where the screen does not use them. They cannot be seen zoomed out: **never put a look at the picture in place of this check**, and always run it after a screen or a field was duplicated.

| In the output | Grade | What it means |
|---|---|---|
| `[default]` | blocking | A boolean property differs from how finished screens of the same file set it, most often an empty slot left switched on. Only properties settled one way count (`component_audit.min_samples`, `dominance`); one that varies is a choice |

### D. Colour tokens

| In the output | Grade | What it means |
|---|---|---|
| `[unbound]` … an exact token exists | blocking | A solid fill, stroke, text or effect colour bound to no variable, whose colour and opacity are exactly those of a token scoped for that property |
| `[unbound]` — near a token, none scoped for that property, or outside every section | warning | The nearest token scoped for that property is within `design_system.match_threshold_channel` on each channel (near), or none is. The same colour at another opacity is near, and with the setting `null` that is the only near one. A designer chooses, since binding changes the colour. Where the exact tokens are scoped for other properties, the fix is the token's scopes. Outside every section it is a warning even where a token matches exactly |

**The tokens compared** are the colour variables bound on the page and the file's own, each in its collection's default mode. So a colour that matches a token's other mode, or a library token this file has not used yet, comes back as near or none.

**Not read**: the inside of instances, and an instance's own paint unless it overrides the component's; arrows, labels, placeholders, and the paint of sections and component sets; `pages.exclude_sections`; hidden layers; gradients, images and videos; text in several colours; paints switched off. A paint bound to any variable, or applied through a style, passes.

Three grades are close calls: `[section overlap]`, `[label] covers` and `[arrow] arrowhead parallel`. If a file argues otherwise, move it and say so in the report.

**Who reads which.** `BLOCKED` turns on blocking findings alone. Work that has just tidied a page or drawn arrows is checked until structure and flow come back clean, warnings included, without the six inside a screen and the colours. Work that draws or clones a screen is held to the six as well.

**The job that repairs it**, named with every finding: structure → tidy the page; inside a screen → redraw the screen, or fix it by hand; flow → redraw the arrows; component defaults → reset the instance's properties; colour tokens → bind the colours. None is done here.

### The ✋ mark — a check the script does not do

Which states a screen needs depends on whether it is a list, a form or a search, and that takes reading it. Settle its type from a screenshot, compare with the matching list in `naming.required_states`, and list the missing states apart from the script's findings. If the type is ambiguous, do not decide: record it as "type unclear", a warning.

- A stub (a frame in `placeholder_style`) counts as missing, and the finding quotes the question written on it
- A state on the common page (`naming.common_page_pattern`) covers every screen that does not draw its own. With the setting `null` this does not apply

## Exceptions — a finding drawn on purpose

Some cuts are the design, such as a carousel's next slide parked past the screen's edge. No check is loosened for them; an exception records it.

- **Where it lives**: `files.<fileKey>.lint.exceptions` in `product.yaml`, a list of `{ tag, node, reason, date }`, with the node id and the date in quotes. Without them `12:34` is read as a number, and the config lookup stops to say so
- **What it matches**: the same tag on the same node id. For `[clip]` the node is the cut layer, from the finding's `parts`, and not the screen. The six warnings inside a screen take no exception. A cloned or redrawn layer has a new id and is judged again
- **What it does**: the finding moves from `findings` to `waived` with its reason, counts towards neither grade, and is listed under *Excepted*
- **When**: only when the person says so about a finding in this report ("this one is intended", "이건 예외"). It is never proposed, and never recorded to get a verdict through. Ask for the reason if none was given
- **Which file**: a list replaces the one beneath it when the layers merge. Read every file the lookup lists as read (meta.layers in its output). Where one already holds this list, the entry goes into that list and nowhere else. Where none does, ask: the person's own `~/.claude/product.yaml` or the project's `./product.yaml`
- **How**: preview the file, the layer and the exact entry. After a go, `Edit` in place under `files.<fileKey>` (a `lint:` key added there, or `files:` at the end), never a whole-file rewrite; `Write` only where the file does not exist, holding that block alone. Re-run the audit and show the finding under *Excepted*
- **Taking one back**: delete the entry, behind the same preview and go

## Running it

The scripts are in `${CLAUDE_PLUGIN_ROOT}/_common/scripts/`:

```
audit-struct.js       A. structure
audit-flow.js         B. flow
audit-component.js    C. components (MODE=collect / compare)
audit-tokens.js       D. colour tokens
```

1. **Get the settings line**: `python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --js <fileKey>` prints one `const CFG = {...};`
2. **Put the script together**, in this order, and hand it to `use_figma`:
   - for A, B and D, one `setCurrentPageAsync` line if the page is not the first. Never for C, which finds its page itself
   - the `CFG` line
   - for C only: `const MODE = "collect";` or `"compare"`; `const PAGE = "<part of the page's name>";`, the reference page when collecting and the page under review when comparing; and when comparing `const STAT = {...};`, the collect result as it came back
   - `const SECTION = "<section node id>";` when a section was asked for; in C, only when comparing
   - the whole script
3. **Several pages** are split, one page a script, with the calls in one message. C is two calls, since its two stages read two pages. `collect` has to come back first
4. **Judge the required states (✋), and look once at the whole section.** Where a violation is suspected, or something was cloned or moved, confirm it on a screenshot of the whole section node, never of one frame

After editing a script, check it with `${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/check.sh`; `node --check` alone rejects the top-level `await` and `return` that `use_figma` accepts.

### What comes back

`{ pass, findings }`, each finding `{ tag, grade, node, msg }`, with `node` `null` where there is none. `pass` is true when `findings` is empty. There may also be:

| Field | What to do with it |
|---|---|
| `parts: { node, msg }[]` | On a `[clip]` finding: one per cut layer, the ids an exception is recorded against |
| `waived` | Findings an exception matched, each with its `reason`. Already out of `findings` and `pass` |
| `unknown: string[]` | From C's compare: properties the collect pass never saw. An information line asking for another reference page, not a finding |
| `note` | Print it with the verdict, which it does not change. Where it says nothing was audited (an excluded section), print it in place of a PASS |

- **With `SECTION` set**, `[membership]` and `[order]` are skipped, since they belong to the whole page. Overlap with a neighbouring section is still reported, and a frame reached by an arrow from outside is no orphan
- **A page with no section**: the structure script reports each loose frame. Flow and component come back as `pass: true` having read nothing, and the colour script may return only its note. List flow and components under *Not looked at*, "no section on this page", and do not count them as passed
- **C**: where one reference page gives too few samples, take one with many forms and one with many lists, and add up their STAT. **With no page to collect from**, skip C and list it under *Not looked at* with that reason. A page that does not exist makes the script throw
- **D** skips a file with no colour tokens: a pass with a note. A note may also count hand-typed colours inside instances. For this file's own components, run D on the page the note names; for library components the fix is in the library
- **A scan-only request** ("which colours here are typed by hand?", "what would binding change?") is answered by D with `const MODE = "collect";`: report the colour, where it is used and the tokens that fit, and bind nothing. Binding belongs to `/product:design`
