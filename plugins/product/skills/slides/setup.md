# Measuring a template

Run from step 1 of `SKILL.md`. It turns a Slides template into local files, once, so that building a deck never has to read the template again.

**Never fill a gap.** Where something could not be measured, leave it out and say so. An archetype that is missing makes the deck use another; one that is guessed makes it drift.

## 1. A file to measure

The template file is often out of reach, and applying a template works anyway. So measure a copy:

1. The seat was checked in `SKILL.md`. Preview: a new, empty Slides file named `deck-template-mirror` in the person's drafts, which stays there until they delete it, the template that will be applied to it, by name, and one test slide per title position in it. Close with `shall I proceed? (go / changes)`
2. After the go: `figma:figma-create-new-file`, then `create_new_file` of type `slides`
3. Apply the template, as below: the team's, or any that Figma offers there. Ignore the theme the file started with

A template that can be opened is measured where it is, and the test slides still go into a file of their own.

### Applying a template

`use_figma` cannot do it. Figma's web app can, driven through the connected browser (Claude in Chrome), in a tab of its own:

1. Open the file's address. Where Figma passes it to the desktop app, *Open here instead*
2. In the *File* panel on the left, *New slide* opens the Templates panel. A team's own are listed above Figma's. Pick the template by its name, which the person has given or chosen from what is listed. Two of the same name: ask
3. *Add all slides*
4. **Confirm by reading the file, not the screen**, which may still be drawing: with `use_figma`, the slide count has gone up and `getLocalTextStylesAsync` returns the template's styles. The file may keep the ones it was made with beside them: the template's are those its samples use. Text still in Figma's default font means it is not applied
5. Close the tab

These are clicks on somebody's account, so only these. A dialog that asks for anything else, a purchase or access to a library, is the person's. **No browser connected, another account signed in, or the menu is not as described**: ask the person to do steps 2 and 3, say why, and wait. Never sign in for them.

## 2. Measure, writing nothing

Load `figma:figma-use` and `figma:figma-use-slides`. Read every sample slide:

| What | How |
|---|---|
| Canvas and margins | A slide's `absoluteBoundingBox`; the left and right edges its children most often have |
| Type scale | **The named text styles**, `getLocalTextStylesAsync`. Sizes found on the slides include ones changed by hand. A sample in such a size takes the nearest named style, and the spec says so |
| Colour | `getLocalPaintStylesAsync`, and the fills and strokes in use |
| Archetypes | Per slide: its name, what is on it, where the title and the content start |

A value is the template's when nine in ten of at least five samples have it. Split values are left out and reported.

## 3. The catalog

One sample, one archetype:

```
number · name · what it is for
title: top / left, centred in height / caption / none      content starts at · columns · width · gap
slots: title, subtitle, body, picture, figure, each with its position and size
```

**Count the title positions and the different heights at which content starts.** Several of each is normal, and the count is what the person weighs in step 4 of `SKILL.md`.

## 4. The files

In `slides.assets_dir`. **Files that are there already are another measurement**, perhaps of another company's template, since the default folder serves every project. Show whose they are (the spec's first line names its template), and offer another folder or to replace them. Close with `shall I proceed? (go / changes)`.

- **`template-spec.md`**: canvas and grid, type scale, colours that carry a meaning, the catalog, and which shape of content goes to which archetype
- **`template.js`**: what is put after `deck-base.js` in a build

```js
const FAMS = ['<family>', '<second choice>'];
const C = { bg: hx('#…'), text: hx('#…'), cardSurface: hx('#…') };
const T = { h1: { size: …, style: 'Bold', ls: …, lh: … } };     // ls and lh in percent
const SW = …, SH = …, MARGIN = …;
function titleSlide({ title, subtitle, bgImageHash }) { … }     // positions as measured
```

- **`template-assets/`**: pictures that cannot be drawn, such as the cover's background

The builders are made from `newSlide`, `addText`, `addRect`, `addImageRect` and `addLine`. The usual names, for the archetypes this template has:

| Builder | For |
|---|---|
| `titleSlide` | The cover |
| `sectionSlide` | A new part: one large sentence |
| `cardGridSlide` | Cards of a label and a statement |
| `autoCardSlide` | A tall card: status, title, lines of evidence |
| `imageDescSlide` | Screens or photographs with a description |
| `metricsSlide` | Large figures, each with its name |
| `timelineSlide` | Milestones |
| `closingSlide` | The end |
| `statusBadge` | A small status label |
| `phoneMock` | A phone around a tall screen |

**These files stay out of the plugin and out of a public repository.** A template's pictures carry a company's name and address.

## 5. Try it

Build one slide with a builder and compare its positions, sizes and colours with the sample. **Where they differ, the spec is wrong**, not the slide. Then one for each other title position: that is where it goes wrong most.

**Report**: the mirror file with its link, how many archetypes are in the catalog and what was left out, the title positions and starting heights, and whether the template's font is available here.
