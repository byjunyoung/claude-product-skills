# Without Figma — slides in an HTML file

Read in place of `setup.md` and `pitfalls.md` when the deck is an HTML file, and of `check.md` but for its *Wording*. One file that opens on a double click, scrolls slide by slide, moves with the arrow keys, and prints to PDF at one slide a page.

## The template

The first of these that is there:

1. `{slides.assets_dir}/template.html`: the team's own, made once
2. `${CLAUDE_PLUGIN_ROOT}/skills/slides/template.html`: a plain one that ships with the plugin. White, one accent, the computer's own font. Say that it is this one

**A team's look, from what it has**: a PDF, pictures of slides, a brand page. Copy the shipped template, change the values in `:root` and nothing in the layouts, show it with three sample slides, and keep it as the first of the two after a go. A colour is read from the source where that states it. Taken off a picture it is an estimate, and said to be.

## The slides

Each is a `<section data-slide="<number> <title>" class="slide <archetype>">`. The archetypes, each with a sample in the template:

| Class | For |
|---|---|
| `cover` | The first slide. The last as well only where nothing better ends the talk: a decision that is asked for does. Who gives it and when is asked, or left out |
| `statement` | One sentence that carries the talk |
| `text` | A title and up to five lines |
| `columns` | Two to four things side by side |
| `figures` | One to three large numbers, each with what it counts and its source |
| `table` | Up to seven rows |
| `picture` | One picture, large, with a line under it |
| `steps` | An order of things, up to five |

- **No value outside the template**: no `style` attribute, no new colour, no new size. Content that does not fit is cut or split, never made smaller
- The title stays in one place on every slide but `cover` and `statement`
- Pictures are put into the file as data, each looked at first. **A design or a prototype made here is a source**: take the picture with `shot` of `browser.py` (`${CLAUDE_PLUGIN_ROOT}/_common/connections.md`), at a window small enough that its words can be read on the slide, or of one part of it. Nothing is cut through the middle of a row A chart is a table, a figure, or a picture the source has
- Delete the samples that were copied and not used

## Building and checking

Copy the template to the path agreed in the preview, `<name>-slides.html` beside the document it is made from unless said otherwise, then write the slides in batches of five. After each batch, and at the end:

1. Serve the folder and open it, as `design-source.md` in `${CLAUDE_PLUGIN_ROOT}/_common/` says, and run `${CLAUDE_PLUGIN_ROOT}/_common/scripts/html-measure.js`. **A `[clip]` is not left**: it means words that nobody in the room will see
2. Look at every slide once, at the size it will be shown
3. No line that is a single word, no line broken inside a word
4. The *Wording* part of `check.md`, over the whole text

Without a browser connected, `${CLAUDE_PLUGIN_ROOT}/_common/connections.md` has what comes in its place.

**As PDF**: from the browser's print dialog, *Save as PDF*, with background graphics on. The page size is set in the file. The person does this step; say how. Whether it comes to one page a slide can be seen here first, from a browser's own `--headless --print-to-pdf`.
