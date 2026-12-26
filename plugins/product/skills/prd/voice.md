# voice — the language a spec comes out in

The reader knows the product better than anyone, just not its internals. Changing how a sentence reads never changes a value or a decision.

## The rules

**A rule says what a person sees and does**, not what the system decided on their behalf.

| Written from the inside | Written from the reader's side |
|---|---|
| The view switches depending on whether an active session exists | While a call is going on, the screen stays on the call |

**A number is written with its meaning beside it.** "Locks after 3 failures" becomes *three wrong tries in a row locks it, and one correct entry clears the count*.

**A cell in the behaviour or cases table says what happens**, not a noun standing in for it. Not *Restore*, but *the list goes back to how it was*.

**A table cell holds one piece of information.** *Repeats every 30 minutes until it is fixed* is three, so it gets three columns: *repeat │ every 30 min │ until resolved*. A list of the values one attribute can take stays in one cell.

**Where a rule branches, it is laid out, not narrated**, in three pieces: a table of situation against outcome, one row per case; a flowchart of the order the rule is checked in; and one worked timeline walking a concrete sequence of events through the rule, with times.

**A word the reader may not have is explained where it first appears**, in three or four words, inside the sentence.

**The team's own term, and a name the field already has** (a threshold, a grace period), are kept, not replaced by an invented one. Use the form established in the document's language. Such terms go in the terms table. Engineering's private jargon is rewritten.

**A spec is written, not spoken.** *Ping the operator* → *notify the operator*; *the room goes dark* → *the room cannot be booked*. This changes how a sentence ends, not its words: keep the everyday word rather than a dense nominal compound. A cell that reads long is split into columns or rows, never compressed.

**The same holds in the cells, the open items and the evidence lines:**

- A cell of a rules or open-items table ends as a short noun phrase or a value: *whether the guest pays the deposit up front* → *time of the deposit payment*
- An open item names what is to be settled and leaves the person to the owner column. It is not a question and not an instruction: *block the change on the server* → *blocking the change on the server*
- An evidence line states its fact and its date, not how something looks to the writer: *it shows up as paid on screen* → *displayed as paid*
- A definition, a condition or a source is not bracketed inside a rule sentence or a cell. It gets its own column, its own sentence or a references line. The date and source closing an evidence line, and a TBD's owner, are the format's own
- A step from one thing to another is written out (*A is merged into B*), never chained with an arrow inside a sentence

## What stays out

Whatever would change nothing for the person deciding scope, drawing the screen or answering for the product.

| Found during research | What the entry carries |
|---|---|
| Where a fact comes from inside the system: a table, a lookup, a service | The fact as the person meets it. The source, if worth keeping, is one line under references |
| A value no screen shows and nobody chooses | Nothing. If engineering needs telling, that is the ticket's job |
| A value an operator enters and changes on a screen, as it stands today | Only the rule for changing it: the range, who sets it, when a change takes effect. Not *the large room seats 12* but *capacity is set per room and applies from the next booking* |
| A list of examples: vendors, models, codes | The kind of thing it is, unless the reader picks from exactly that list on the screen |
| How a decision was reached | Nothing in the background. The decision in force gets one line under references |
