# Checking a deck

A script that changes nothing, after each batch, and once over the whole deck. The helpers are in `deck-base.js`. What the numbers are compared with is in `template-spec.md`.

## Structure

| Check | Wrong when |
|---|---|
| **Where values come from** | A title position, a content height, a size, a card colour or an opacity is not in the spec. How many different ones there are matters less than one that is in no archetype |
| **Broken lines** | `isWrapped(text)`: the line broke by itself, often inside a Korean, Japanese or Chinese word |
| **Last line** | One word alone, or under a quarter of the width. Not a short whole sentence |
| **On the slide** | By `relTo(slide, node)`, a node is outside the slide, or over a margin |
| **Overlap** | Two texts, or two columns, share an area |
| **Empty cards** | A large gap between the end of the content and the edge of its card, or cards of one row at different heights |
| **Alignment** | Centred text that is neither a diagram's label nor a quote: it came along from another archetype |
| **Reading** | Body text in the template's dimmed colour. Compute the contrast; under 4.5 to 1 it is for captions only. Body lines closer than 1.5 of the size where a paragraph runs to three lines or more |
| **Crowding** | More than about 40 layers on a slide: usually a table moved over whole |
| **Items** | The source has more than the slide shows, or the number in a title is not the number below it |
| **Order** | Beside the source's contents, a section is skipped and come back to, or missing without being named as left out |
| **Colour** | One colour means two things, or marks a category instead of a state |
| **Titles** | Two slides share one, or nearly |

Then look. At the first batch, for how the template came out, and at the end at the whole deck in one picture: is each picture large enough to read, does a title inside a picture repeat the slide's, did the right font load.

## Wording

Take all the text out and read it in one go.

- **Nothing that points at a place in the deck**: "as on the previous slide" is false after one move. Name the thing
- **Nothing that works only in the source**: section numbers, stage codes, ticket numbers
- Two sentences are not joined by a dot or a dash, and a condition is not put in brackets
- One name per thing, all through
- Nothing translated word for word, no passive where somebody did it
- Every figure counted again, and the same on every slide that gives it
- No claim larger than its evidence
- **Lines broken where the meaning breaks**, never inside a unit. Not one sentence per line: that cuts sentences to fit a column. Where lines will not come out even, shorten the sentence
- The wording's register is one, layer by layer: titles assert, body is short, quotes stay as they were said
