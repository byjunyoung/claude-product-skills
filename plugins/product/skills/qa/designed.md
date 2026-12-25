# As designed

What sits where and how far apart, what the words say, which states there are and how each looks, what changes with the width. Where a click leads and what is saved belong to the other pass.

## 1. The baseline

`qa.baseline.design` at `none` or null: this pass does not run, unless the request has a design. Otherwise the design is the one the request, the task or the spec links to, or the feature's file in `design.dir`: *Which one* in `${CLAUDE_PLUGIN_ROOT}/_common/design-source.md`, steps 1 and 2. None found: say so, and this pass does not run.

**Which version.** A `version-id` in the link that was given, or in the design link of the task. Otherwise the live file, and the head of the report says so: a design that was edited since is then judged against its newest state. A version's *name* without its id cannot be opened: ask for the link, once.

An HTML design is read as it is now, or at a commit that was named (`git show <commit>:<path>`). Pictures are what they are, and the report says of when.

**The spec** is found by section 2 of `${CLAUDE_PLUGIN_ROOT}/skills/review/usability.md`, which looks at `qa.baseline.prd.ref` first, read by `qa.baseline.prd.type`. It adds the screen rules: which states, words that are fixed, limits on a length. An entry that is not confirmed still serves, and is marked `baseline unconfirmed`. No spec: the design alone judges what it draws.

Take every screen and state by feature, not a sample. Elements that the design or the spec has removed are on the list too: finding one still there is a common defect.

### Reading an HTML design or pictures

Of an HTML design, words come from `html-design.py list`, and every size, gap and colour from the page in the browser, by the computed style, beside the build's at the same width. All of them count as measured.

Of pictures, what is there, its order, its states and its words can be compared. **A size, a gap or a colour cannot**: such a line is *needs confirmation*, unless the picture is of the same screen at the same width and the difference can be seen with the two beside each other. Then it is said as seen, with no number.

### Reading a Figma file

The Figma file is never written here. Load `figma:figma-use` before `use_figma`; texts come from `${CLAUDE_PLUGIN_ROOT}/_common/scripts/text-walk.js`, sent as `const ROOT_ID = "<frame id>";` and then the whole file.

### Reading a pinned version, in Figma

A version can only be read as an image. The token is in the variable that `tools.figma_token_env` names (null: `FIGMA_TOKEN`), with the scope `file_content:read`. The person makes and sets it; never ask for it here, and never print it.

```bash
TOKEN_VAR={tools.figma_token_env}
[ -n "$(printenv "$TOKEN_VAR")" ] || { echo "no token in $TOKEN_VAR"; exit 1; }
printf 'header = "X-Figma-Token: %s"\n' "$(printenv "$TOKEN_VAR")" | curl -s -K - \
  'https://api.figma.com/v1/images/{fileKey}?ids={frame id},{frame id}&version={version id}&format=png'
```

File key: letters and digits. Version id: digits only. Frame ids: digits, `:` and `;`. Anything else in one of them is not an id; do not put it in the command.

It answers with an address per frame; download each. An id that comes back `null` was not there at that version. That frame, or all of them where there is no token or the answer is an error, is read from the live file, **and named as such**.

### What comes from where

| | Pinned version | Live file |
|---|---|---|
| What is there, in what order, which state, how it looks | From the image | From a screenshot |
| Words | Read off the image, and compared with the text of the live file. Where the two differ, the image is the baseline | From the text |
| **A size, a gap, a colour value** | **Not from the image.** From the live file's frame, only where that frame still looks like the image, and marked `live file` beside the number. Where it does not, the number is *needs confirmation* | From the frame |

## 2. The lines

Per screen, each a sentence that will be true or false, naming its frame or rule. No screen misses one of the four:

- **Layout**: position, order, alignment, gaps, sizes that the design fixes
- **Words**: every label, placeholder, message and button, character for character
- **States**: each one drawn, produced on the page before it is judged. A state nobody drew is *needs confirmation*
- **Widths and lengths**: each width drawn, and the longest real value where something can wrap or be cut

What cannot be seen, for want of a login or data, is said in the plan.

The four are what a screen is looked at for, not four rows each. **The same difference on several screens is one line and one defect** that names them all: a colour, a weight, a heading they share.

## 3. Comparing

- **Measured, not guessed**: the element's box read from the page, its number drawn beside it on the screen, and captured. A difference of less than one pixel is none
- **A colour is compared by its value, not by eye**: what the browser computes for the element beside the fill in the live file, or beside the computed colour of an HTML design. The same when each channel (red, green, blue, 0 to 255) is within 1, which is rounding, and the opacity within 0.01. Two layers that only look the same together are compared as they look, and the line says so
- Text: size and line height as above, a weight as its number (Regular 400, Medium 500, Bold 700). A font that is missing on the computer running the check is named first, since widths then differ for that reason alone
- Words are compared as text read from the page
- Data on a server is not the design's example data. A different name in a row is no defect; a different format is
- The design and the spec disagree, or the design and the task disagree: neither wins, it is *needs confirmation*, with both quoted. Where a dated decision settles it, that decision is the baseline, and the line quotes it
