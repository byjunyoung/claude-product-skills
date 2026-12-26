# coherence — reading the entries against each other, and as engineering will

`/product:review` reads this document too, and grades by the item numbers.

## Does it hold together — run in this order

**0. Every role and every state it names is defined.** Roles are looked up in the user-group table, the product's own state names in their policy entry, not in `structure.cases`. A word with nothing behind it is reported as *not defined anywhere*, never as a contradiction.

**1. Entries that contradict each other.** Quote both, and say which fact would settle it.

**2. The case nobody wrote.** Also a row that holds two cases in one cell: split it into two rows under the same case name.

**3. A number with no rule around it.** What resets it, the boundary, the unit.

**4. The other half of the switch.** What is left behind when something is turned off, deleted or undone.

**5. What it does outside the screen it is written for.** What somebody the entry never mentions sees.

**6. An entry that says this is how it works today, against what works today.** Only on entries describing what already ships, where the material includes the code or a running build; otherwise say the check did not run. Quote both sides and name the fact that would settle it. **Report; do not reconcile**: rewriting an entry to match the code is how an approved decision disappears. A temporary state found in the build is not written as a rule: it goes in open items, with what ends it and who owns that.

**7. A state with a way in and no way out.** Where every way out waits on a signal from the very thing that stopped, ask for one that does not.

**8. Hiding something another entry still holds on to.** How the job that needs it ends now.

**9. What is already there on the day it ships.** What existing records and accounts show and do on day one. On a product nobody uses yet, skip it.

**What to do with what it finds.** Rewrite whatever the material settles, bar item 6, where which side gives way is somebody's decision. What needs a person becomes a question: together where independent, **one at a time where an answer changes the next**. What cannot be answered now is a TBD **carrying who decides it and by when**.

## What engineering will ask

Only on entries proposing something not built yet, each only where it applies.

1. **Every value the screen shows has a source**
2. **Where a value is kept, and who writes it**
3. **Where the product's categories and the system's part ways**
4. **Other systems, and two things at once**
5. **What is already there**, and whether it can be carried into the new rule

| The answer | Where it goes |
|---|---|
| Changes what a person sees or does | Into the entry, in the reader's words |
| Is unknown, and decides whether the entry can be built as written | An open item: `prd.tbd_label` with `(engineering, needed by …)`, in the cell it decides or as one row of the entry's open items |
| Changes nothing anybody sees | Nowhere in the spec |

## Two fresh readers

For every entry that is new or behaves differently; not for a change of wording. Two agents that did not write it read it, in parallel, neither seeing the other:

| Reader | Reads as |
|---|---|
| First-time user | The user group the entry serves, walking each job from start to finish |
| Checker | This document, every item in order |

Give each the draft entries, with the user groups and policy entries they name. Leave out the references, the decision log, this conversation and any problem you suspect. Nothing is written to the spec's folder before the go, so the draft goes to them in a temporary file, and the checker also gets this document. They open nothing else and write nothing.

Each returns at most fifteen findings, most serious first. A finding quotes the sentence or names what is missing, then says what a builder would guess and what a person would meet if the guess is wrong. No consequence, no finding.

Merge the two lists. One reader finding it is enough. Settle what the material settles, ask what needs a person, drop the rest with a reason, and show all three in the preview. After a fix, only the entries that changed are read again.

If no agent can be started, say this check did not run.
