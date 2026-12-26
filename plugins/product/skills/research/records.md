# Step 5: records

Notes come in as they are: typed in a hurry, a transcript, a sheet, an export. Each source becomes one file in `records/`, in the form at the top of `${CLAUDE_PLUGIN_ROOT}/_common/scripts/research-report.py`. Read it there; the report is built from these files.

What was handed over is not changed and not deleted. A record is a new file.

## What was seen, and what it is taken to mean

| | Seen | Taken to mean |
|---|---|---|
| Is | An act, a word said, a number | What somebody made of it, then or later |
| Example | *pressed back twice, then closed the page* | *was not sure that the choice had been kept* |

- **One thing in each row.** Two acts are two rows
- **A quote is word for word, in quotation marks, or it is not a quote.** Mend nothing in it. In a language the readers do not share it stays as it was said, with a translation after it in brackets, outside the quotation marks. A name inside one becomes `[name]`
- *Seemed annoyed*, *feels*, *does not like* belong on the right. If nothing on the left stands behind it, the left stays empty and the row is an idea. Do not make up an act to go with it
- What the note-taker wrote as their own thought stays theirs: put it on the right, not in the person's mouth
- **Keep what does not fit the question.** It gets a row like the rest
- Not legible, or two ways to read it, a date that cannot be right among them: ask, or leave it out and say so

## Names

Never into a record: not of the person, not of others they mention, no contact, no workplace that gives them away. The code stands for them. If the notes carry names and there is no `who.csv`, say so, and ask the person to keep that list themselves. **Do not open `who.csv`.** The script that builds the report reads it, and says where a name is left.

## Methods that Claude carries out

- **`log-analysis`**: one row for each query, the counts under *seen*, with dates and filter. A rate never without its count
- **`expert-review`**: a row for each finding, with the screen and the picture under *at* and what is there under *seen*. What it would do to somebody goes under *taken to mean*
- **`feedback-analysis`**: a row for each message used, with its date and source under *at*. Messages and people are counted apart
- **Documents and pages**, for `desk-research`, `past-research` and `competitive-analysis`: a row for each fact, with the address and the day it was opened under *at*. Only what was opened itself. One source only: write *unconfirmed*

## Before going on

Say how many sources and rows there are, which rows have nothing seen in them, and what was left out and why.
