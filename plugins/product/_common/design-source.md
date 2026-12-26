# Where a design is, and how each kind is read

A design is screens somebody can look at. It may be in Figma, in an HTML file these skills draw, or in pictures. None of them is needed to begin: a skill that draws makes the HTML file.

## Which one

The first of these that answers. **Say in one line which it is and why, before the work starts.**

1. **What was handed over.** A Figma link: `figma`. An HTML file with `data-screen` in it: `html`. Images, a PDF, or the address of a page: `picture`. An HTML file without `data-screen`, which another tool made: `picture` too, except that its words and links are read from the file
2. **What the task or the spec links to**, or a file in `design.dir` for this feature
3. `design.type`, where it is `figma` or `html`
4. With `auto`: `figma` where the Figma tools are there and `whoami` shows a seat that can edit, `html` otherwise. To read only, this step does not run: nothing was found, so ask for the design

A link to Figma with no Figma tools connected is not replaced by a guess. Say that it cannot be opened, and offer both ways on: connect Figma, or hand over pictures of the frames.

## What each gives

| | `figma` | `html` | `picture` |
|---|---|---|---|
| Screens and their names | The frame tree | `html-design.py list` | One name per file, asked for where the name says nothing |
| Words | `text-walk.js` | `html-design.py list` | Read off the picture, and said to be |
| Sizes, gaps, colours | The layers | The page in a browser, by the computed style | **Not from a picture.** Said to be estimated, or not judged |
| Which screen leads where | Arrows | `data-to` and `href="#…"` | Asked, or from the spec |
| Open questions | Annotations, placeholder frames | `data-open`, `data-stub` | None |
| An older version | Figma's version id | The file at a commit, where it is in git | The file it is |
| Can be drawn in | With an edit seat | Yes | No: `/product:design` draws it as HTML first |

The key that settings use for a design under `files:` is Figma's file key, or the HTML file's path as it is typed from the project's folder, `design/bookings.html`.

## The HTML file

One file per feature, `{design.dir}/<feature>.html`, that opens on a double click and shows every screen at once, side by side, as a design page does. It is a drawing: nothing in it works. `/product:prototype` makes the one that does.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Bookings</title>
<link rel="icon" href="data:,">
<style>
  :root { --ink: #1c2024; --surface: #ffffff; --canvas: #eceef1; --space: 16px; }
  body { margin: 0; padding: 48px; background: var(--canvas); color: var(--ink); font: 16px/1.5 system-ui, sans-serif; }
  [data-section] { display: flex; align-items: flex-start; gap: 80px; margin-bottom: 160px; }
  [data-screen] { width: 390px; min-height: 844px; flex: none; background: var(--surface); position: relative; }
</style>
</head>
<body>
<section data-section="01. Bookings">
  <article data-screen="bookings-Default">
    <button data-to="booking form-Default">New booking</button>
  </article>
  <article data-screen="bookings-Empty" data-stub data-open="What does a new shop see first?"></article>
</section>
</body>
</html>
```

**Many states do not fit in one row.** Then `flex-wrap`, or a row for each screen with its states beside it: what belongs together stands together, and the whole can be taken in. A desktop screen is as high as a window, 900, unless its content is higher.

**What no state names is a screen of its own**: a message after saving, a filtered list, a question on top. It is named by what a person sees, `item added-Default`, owes no other state, and no state name is made up for it.

| Mark | Says |
|---|---|
| `data-section` | One feature's screens. Named by `naming.section` |
| `data-screen` | One screen in one state. Named by `naming.frame` |
| `data-to` | Pressing this leads to that screen, by its name |
| `data-stub` | The state is missing and nobody has drawn it. It still counts as missing |
| `data-open` | A question nobody has answered, on the element it is about, or on the section where it is about none. Under the section all of them stand in words too, or nobody looking at the page sees them |
| `--name` in `:root` | A token. Colours are typed there and nowhere else |

- The names stand above the screens in the page itself, so that a person looking at it can say which one they mean: `[data-screen]::before { content: attr(data-screen); position: absolute; top: -28px; }`
- Styles, pictures and scripts are inside the file, and fonts are the computer's own. Nothing is loaded from an address
- A product that has its own styles, a design system or components in code gives the tokens and the parts. Read them first, and copy the values under their own names

## Reading the HTML file

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/html-design.py list <file>
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/html-design.py check <file>
```

To look at it or measure it, serve its folder with `python3 -m http.server <port> --bind 127.0.0.1` and open that address in the connected browser, since the browser tools do not open a file directly. `${CLAUDE_PLUGIN_ROOT}/_common/scripts/html-measure.js` finds what is cut off or hangs over an edge: send the whole file through `javascript_tool`. Stop the server afterwards.

**To see a whole section**, wider than any window, `browser.py` with `full` (`connections.md`) takes the whole page; look at it for how the screens stand together, and at one screen at a time for what is in them.

**No browser connected**, or one on another computer that this address does not open in: `connections.md`, beside this file, has what comes in its place. The words, the names, the links and the colours are read from the file either way.
