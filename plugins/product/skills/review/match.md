# The spec against the design

Read by `SKILL.md`, step 3, when both were read. Neither is taken to be right. A design is often newer than its spec, and a spec often knows cases nobody drew.

## Go through both, row by row

**From the spec**: every behaviour with a visible result, every state and case, every rule that shows (a limit, a lock, a message), every type whose fields differ, of the entries in scope. For each, the screen it is on.

**From the design**: every screen, every control, every message and fixed label. For each, the entry it belongs to.

A total goes into the report on both sides: `spec rows found on a screen: 14 of 17`. A draft from a general impression reads well, and hides what it left out.

| Tag | What it is | Grade |
|---|---|---|
| `[not drawn]` | The spec has it and no screen shows it | blocking for a state, a message or a control. A warning where a still picture could not show it anyway |
| `[not in the spec]` | A screen has it and no entry speaks of it | warning. Blocking where it does something: saves, deletes, sends, costs |
| `[differs]` | Both have it and say different things: a word, a limit, an order, who may do it | blocking |

## Which side gives way

- **Where a dated decision settles it**, say so and quote it: the change log, an entry's references, a decision in a task
- **Otherwise it is a question**, with a recommendation and what it rests on
- **Something in the design alone is not a mistake for being there.** Before recommending that it goes, do what section 5 of `usability.md` says: read why it might be there, and say where its job is done instead
- An open item of the spec that a screen has already answered is `[differs]`: the drawing has decided what a person was meant to

## Not reported twice

A missing required state that the rules track found, and that the spec asks for as well, is one finding, in the rules track, naming the entry. A criterion broken because the design left the spec stays under usability, and names the entry in its *spec entry* part.

A finding carries the tag, the grade, both sides quoted (`none` where one is empty), the screen by name and id, the entry, the recommendation, and what is built if nobody notices.
