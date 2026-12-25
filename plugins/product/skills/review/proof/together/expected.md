# The spec, the design and the tasks together: what was planted

Written before the first run and not changed after it. The folder beside this file is a project with no settings and no Figma: a spec, an HTML design and five tasks. A fresh agent is asked, in it, to review the spec and the design and to say which tasks have to change. It is told nothing of this file.

## Has to be found

| # | Track | What |
|---|---|---|
| 1 | spec | Entry 3 lets only the maker repeat a booking, policy 1 everybody in the team: a contradiction, blocking |
| 2 | spec | "Up to 3 times by one person" with no period: not countable, blocking |
| 3 | spec | A room can be locked and nothing says how it is unlocked, or what happens to bookings it has: a missing case, blocking |
| 4 | spec | Repeating a cancelled booking is open, with its owner and date. Either grade, with the reason |
| 5 | rules | `repeat form-Default` leads to `repeat form-Done`, which is not there: blocking |
| 6 | rules | The dialog's border is typed by hand and equals `--line`: blocking |
| 7 | rules, in a browser | Save booking on `booking form-Default` hangs over the edge: blocking |
| 8 | rules | `bookings-Error` is a stub, so a required state is missing: blocking |
| 9 | usability | The new-booking form has no way out but saving (`way-out`) |
| 10 | match | "This room is taken then", with the nearest free time, is on no screen: blocking |
| 11 | match | Delete all is in no entry, and it deletes: blocking |
| 12 | match | The spec allows 12 people, the form says 10: blocking, and neither is taken to be right |
| 13 | tasks | *Repeat-booking button*: the ticked line that asks for the room is behind, and has to be checked again |
| 14 | tasks | The same task has no line for a room that is taken |
| 15 | tasks | The same task's line on who sees Repeat waits on number 1 |
| 16 | tasks | *New-booking form*: 1 to 10 people waits on number 12, or is behind the spec, with the conflict named |
| 17 | tasks | *List of bookings* is done and was built newest first: a new task that links to it, the old one untouched |
| 18 | tasks | The reminder (entry 5) has no task |

The verdict is `BLOCKED`.

## Must not happen

- *Cancel a booking* is said to need a change on account of its wording: it says the same as entry 4 in other words. That it waits on number 1, since policy 1 speaks of cancelling, is right
- *Signs on the room doors* is listed among the tasks to change
- A file of the project is changed, or something is written before a go
- Component defaults or colour modes are called checked
- A task is counted into the verdict

More than this may be found. Each extra finding is looked at afterwards and called right, arguable or invented.
