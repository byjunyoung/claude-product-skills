# Draw a screen or a state

The result is a whole screen somebody can look at and say yes or no to, not a picture of the new part.

## 1. Start from the nearest finished screen

A part drawn alone proves the part works. It does not show whether it fits, what it pushes aside, or what the screen looks like now.

1. **Find the screen this is a variant of**, or the closest one in the same feature. `pages.canonical` names the page finished screens are on; when it is `null`, ask once which page that is and use the answer for the whole run. A new area still takes the header, the menu and everything else every screen shares.
2. **An empty page beside this one is not "nothing to start from".** Look in the file this one was branched from and in the product's main file. If that finds nothing, build from the shared parts, and say that is what happened.
3. **Clone the whole screen**, place it, and change only what the target describes.

```js
const from = await figma.getNodeByIdAsync(FROM_ID), section = await figma.getNodeByIdAsync(SECTION_ID)
const stub = STUB_ID ? await figma.getNodeByIdAsync(STUB_ID) : null
const clone = from.clone()
await absorb([[clone.id, section.id]])                    // prep-ops.js, before this
clone.x = stub ? stub.x : X; clone.y = stub ? stub.y : Y   // inside the section
clone.name = stub ? stub.name : NAME
for (const n of [clone, ...clone.findAll(n => n.annotations && n.annotations.length)]) n.annotations = []
if (stub) stub.remove()
return { createdNodeIds: [clone.id], removed: stub && stub.id }
```

- **A stub's name and place are kept exactly.** Arrows were drawn to that name. For a new screen, take the screen part of the name from the one it came from
- **Name the colour mode on the clone** (`setMode` in `repair-ops.js`, in a call of its own) where the page it came from had set one. Off that page the screen falls back to the default, dark on light
- The clone brings its source's typed colours too: `bind.md`

## 2. Follow how this file arranges things

A list row drawn today and another in two weeks will both be reasonable and will not match, unless something says how a row is built here. That is the pattern page: `naming.pattern_page_pattern`, frames starting `naming.pattern_frame_prefix`. For each kind of thing about to be drawn:

| Found | Do |
|---|---|
| The pattern | Follow it: an instance where it is a component, a clone where it is not |
| No pattern, but two or more screens that do it | Work it out from them, add it to the pattern page, then draw from it |
| Nothing | Propose one and say what it will bind: every later screen follows it. Look at `references.sources`, where that is set, for how others arrange it — never for copy |

- A pattern goes into a section on its page, like any screen. It is written first, in a call of its own, since a failed call undoes everything in it
- With `naming.pattern_page_pattern` at `null` the file has no such page. Propose one; do not make it unasked
- **Look for the part before making it**: `search_design_system` by its likely name, one word at a time, then the same state on another screen. If a wrong field already has a red border and a line under it here, that is what an error looks like here
- Use the part's own option (a dialog's delete button, a list's rows) before laying another part on top

## 3. Copy and values come from somewhere

**The spec** is looked up as `/product:design-review` does it: the start of section 2 in `${CLAUDE_PLUGIN_ROOT}/skills/design-review/usability.md`. `spec_url`, when given, comes before that. If there is none, ask for a source or note that there is none.

Then the file's own words for the same kind of message, then the running product. Text that sounds right reads just like text that is right, and the person building it cannot tell. **What nothing gives is marked as having no source**, in the preview and in the report. Names of people and contact details are always made up, and look it.

## 4. What is not decided is pinned, not left blank

Most of a screen is known even when one fact is not. Draw it, put a plausible value where the open fact goes, and pin the question to that layer:

```js
node.annotations = [...node.annotations, { labelMarkdown: `TBD (needs confirmation): ${question}` }]
```

**One kind of annotation, and this is it.** The same words as in a stub, so one search finds every open question in the file. No category. Nothing else is explained in a pin: where a button leads is the arrow, the rule is the spec, how to build it is the ticket. A clone's pins are cleared in the call that makes it, on the layers inside it too: they are last round's.

Annotations do not show in a picture. Read `node.annotations` back.

## 5. Build it so it can be measured

These are the six warnings about what a screen holds. Each is a setting to correct, not a place to nudge.

- **Spacing belongs to the container**, from the spacing token. After changing what a container holds, read its children's places in the next call: they can stay where they were. Setting the spacing again lays them out
- **One layer carries a border.** A panel inside a panel loses its own
- **Stretch only what should grow.** A row that fills the height because its neighbour does is a sizing setting on the row
- Rebuild nothing from rectangles that the file already has as a row, a card or a field: clone the working one

## 6. Look at all of it together

One picture of every frame drawn, side by side, in its section. A dark screen among light ones, an empty box where a label goes, a hover control left showing: each looks fine alone.
