# The spec track — the document read as a whole

Read by `SKILL.md`, step 2. The spec is found the way section 2 of `usability.md` says, unless one was handed over. Any document that says what to build is one: a file, a folder, a page. It need not have been written by `/product:prd`. **Headings it does not have are not findings.** What is asked is whether somebody could build from it.

Read the user groups, the entries in scope, the policy entries they name, the terms and the change log. Entries out of scope are read only where one in scope refers to them.

## What is looked for

Run `${CLAUDE_PLUGIN_ROOT}/skills/prd/coherence.md` over the entries, every item in order, and then its *What engineering will ask*. It is the same document the spec was written against, so the two never disagree on what a gap is. Items 0 and 6 to 9 say when they apply. Its *What to do with what it finds* is for whoever writes: here nothing is settled or rewritten.

| Tag | What it is | Grade |
|---|---|---|
| `[contradiction]` | Items 1 and 6: two sentences that cannot both be true, or a sentence against what the product does today | blocking |
| `[missing case]` | Items 2, 4, 5, 7, 8 and 9: a branch, an ending or an undoing that somebody will meet and no entry covers | blocking where a person is left stuck, loses something or is told something untrue, or where undoing the wrong guess means changing what is already saved. A warning otherwise |
| `[not countable]` | Item 3: a number with no rule around it | blocking |
| `[undefined]` | Item 0: a role, a state or a term nothing defines | blocking where an entry's rule turns on it, a warning otherwise |
| `[open]` | An open item. One without which the entry cannot be built at all | blocking |
| `[open]` | Any other: the rest can be built, and the answer added. Nobody named to decide it, or no date, is said in the finding | warning |
| `[vague]` | 'Appropriately', 'as needed', 'and so on', 'for now': a value nobody has written down | warning |
| `[engineering]` | A question of *What engineering will ask* that the spec leaves open | warning |
| `[no source]` | A fact, a figure or a quote with no source | warning |

**An open item that says so is honest, and still blocks where the entry cannot be built without it.** The finding is about the work, not about the writer.

## Two readers who did not write it

As `coherence.md` says under *Two fresh readers*, for every entry in scope that is new or changed since it was last reviewed. They get the text as it stands. Everything in scope counts as new where nothing says when it was reviewed. No agent can be started: say so under *Not looked at*. In a review the change log is left out of what they get as well, the temporary file with the text is deleted afterwards, and of the checker's copy of `coherence.md` the part on fresh readers is left out, or it starts readers of its own. What the two found and you did not take up stands under the findings, a line each with the reason.

## What a finding carries

- The tag, the grade, and the entry by its number and heading
- **The sentence, quoted.** For a contradiction both, each with where it is. For something missing, the sentence it should follow
- What a builder would guess, and what a person meets if the guess is wrong. No consequence, no finding
- What would settle it: a recommendation from the material, or the question and who it goes to

One gap that shows in several entries is one finding that lists them.
