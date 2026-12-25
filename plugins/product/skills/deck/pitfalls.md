# What goes wrong

By the moment it does. The rules for writing to Figma itself are in `figma:figma-use-slides`.

## The outline

- **The archetype is chosen by the number of items**, not the other way round. With four columns the fifth item disappears and nobody notices. Split the slide first; dropping items is the person's call
- **One section of the source is not one slide.** Four short sentences given the largest type in the deck is the usual result. Look at which slides have the largest type, and ask whether that is what belongs there
- **A table does not move over as it is.** Take its grouping column, make three to five groups of it, and give the colour to the groups' headings, not to every row
- **Picture for some items and not for others** makes the one with a picture look like the point. Fewer items, more pictures, or another archetype
- **Text only, slide after slide**, tires people. Ask of each what it is shown as: a picture from the source, a small diagram, a large figure. A quote and the opening and closing slides may stay text
- **A shape the catalog does not have** leads to a made-up layout and smaller type. Cut the content to the nearest archetype
- **A line under the title out of habit**: many templates have no place for one. Look before adding it to every slide

## Layout

- Content starts where the archetype says, not right under the title. The gap is meant
- **Text longer than its place**: take the position of a taller archetype with the same columns, and say which. Still too long: cut the sentence
- **A title and its text placed separately** overlap once the size changes. Put both in one vertical auto-layout frame
- Columns with titles of different lengths: start all texts at one height, or each below its title. One of the two, in the whole deck
- A card is as tall as its content. Shrunk, it goes to the middle of its band, not the top
- **Changing where the title is changes the picture's size.** Work out by how much and look at it before doing it to all
- "Too much text" is first a matter of order: card, thin rule, status label, a second size. Not of deleting sentences

## Pictures

- A box with other proportions than its picture leaves wide margins. Size the box to the picture
- **A crop of the right proportions can still cut a row in half.** Cut at the edge of a block, and look
- A chart on white, on a dark slide, goes on a white card. All of them, or none
- Hashes do not work in another file. Upload again there
- A crop is fine for photographs. A screen with its header or button cut off has lost its point

## Text

- **Languages without spaces break inside a word.** Find the broken lines, break them by hand where the meaning does, and set paragraph spacing to 0, since every hand-made break counts as a paragraph
- Widths added up word by word come out narrower than the real line. Set the text, check it, and take a little off the width until it holds
- For a last line with one word: the narrowest width that keeps the number of lines makes them even
- Sentence ends in Korean or Japanese cannot be found by a pattern. List them

## Working in the file

- **A copy may land in another parent than its original.** Put it where it belongs, then place it. `newSlide()` does this
- **A position is relative to the parent.** `relTo` gives it; an absolute one put into `x` moves the node off the slide
- **Pairs are fixed before anything moves.** Matching labels to boxes by position while moving them picks up the one just moved
- A caption reused as a title stays centred. Copy a title
- The list of slides can be out of date after adding or deleting. Keep your own list from before, and read the row's children in a new call
- Opacities and accent colours multiply with every round of changes. Count them at the end
