# Review: Room booking, spec and design

- **Design**: Room booking, an HTML file, `design/bookings.html`. One section, `01. Bookings`, with 10 screens; all of it was reviewed
- **Spec read**: `docs/prd/room-booking.md`, product `Room booking`: entries 1 to 5 and Policy 1
- **Tasks**: the 5 files in `tasks/`
- **Date**: 25 December 2026
- **Settings**: `defaults only`, profile `default`
- **Tracks run**: spec, rules, usability, spec against design, tasks

It cannot be built as it stands. The decisions that hold up most: who may repeat a booking, what "up to 3 times" and "up to 4 hours" count, whether 10 or 12 people, and what locking a room does.

Nothing was changed: not the spec, the design or a task.

## Spec

### Blocking

**S1 `[contradiction]` Entry 3, Repeat a booking, and Policy 1**
- "Only the person who made a booking can repeat it." against "Everybody in the same team can repeat and cancel each other's bookings."
- A builder follows whichever was read last. Either a teammate cannot do what the policy promises, or can do what the entry forbids.
- To settle: which was meant? The change log does not say. Recommended: the policy, if covering for an absent colleague is the reason for it; then the sentence in entry 3 goes. A question for the owner of the spec.

**S2 `[undefined]` Policy 1: "team"**
- "Everybody in the same team can repeat and cancel each other's bookings." The user groups are Member and Office manager, and the only grouping named is the floor.
- A builder guesses the floor or the whole company, and somebody cancels the meeting of people they do not work with.
- To settle: say what a team is and where it is recorded.

**S3 `[missing case]` Entry 1 and Policy 1: a teammate's booking is on no list**
- "The page opens on the bookings of the person who is signed in." Repeat and Cancel are on the rows of that list, so the right in Policy 1 has no place to be used.
- A colleague is ill, the room stays held, and nobody in the team can find the booking to cancel it.
- To settle: a way to see the team's bookings, with the name of who made each, or take the right out of Policy 1.

**S4 `[not countable]` Entry 2: "up to 3 times"**
- "A room can be booked up to 3 times by one person." In a day, a week, at one moment, or ever? Do past, cancelled and repeated bookings count?
- Read as ever, a person is shut out of a room for good after the third meeting.
- To settle: the period and what counts. Recommended: 3 coming bookings of one room at a time, repeats included. This is a proposal; nothing in the material decides it. The spec also needs the message for the fourth.

**S5 `[not countable]` Entry 2: "up to 4 hours"**
- "From now on, in steps of 30 minutes, up to 4 hours". The length of a booking, or how far ahead it may start?
- Built as how far ahead, nobody can book for tomorrow. The design's list has bookings weeks ahead, so length is the likely meaning.
- To settle: say "a booking lasts up to 4 hours", and say whether there is a limit on how far ahead.

**S6 `[missing case]` Entry 2: the room is already taken**
- Should follow "After saving, the list opens and shows the new booking." Only entry 3 has a case for a taken room. Two people saving the same room and time at once is not covered either.
- Two groups arrive at one door, or the form refuses and does not say why.
- To settle: recommended, the rule entry 3 already has: "This room is taken then", and the nearest free time.

**S7 `[missing case]` Entry 2: what follows from a lock**
- "The office manager can lock a room. A locked room cannot be booked." Not said: how it is unlocked and by whom, whether a manager can lock rooms on another floor, what becomes of bookings already made, and what Repeat says for a locked room.
- A room locked for one repair stays closed. People with a booking still get the reminder and find the door shut.
- To settle: how a lock ends, and whether existing bookings stand or are cancelled with a message to the person who made them.

**S8 `[missing case]` Entries 1 and 3: past bookings**
- "A past or coming booking is made again for another day" and "Repeat is on each row of the list", but entry 1 never says that past bookings are listed. With "Soonest first", they would stand above today's.
- Left out, a past booking can never be repeated. Put in, a person scrolls past old meetings to reach the next one.
- To settle: recommended, coming bookings first, and past ones below them or in a list of their own.

**S9 `[missing case]` Entry 3: no free time left that day**
- "offers the nearest free time of that day." Nothing for a full day, nor whether an earlier time counts.
- An empty offer, or a time too short for the meeting.
- To settle: say what the page shows then. Recommended: say the day is full and ask for another date.

**S10 `[missing case]` Entry 4 and Policy 1: somebody else cancels**
- "Afterwards the page says "Booking cancelled", and the booking leaves the list." Only the person who pressed sees it, and by entry 5 "A cancelled booking sends none."
- The person who made the booking arrives with guests, and the room has gone to others.
- To settle: recommended, an email to the person who made it, if teammates keep the right to cancel (S1).

**S11 `[missing case]` Entry 5: a booking made less than an hour ahead**
- "An hour before a booking starts, the person who made it gets an email". Entry 2 allows bookings "From now on".
- Either no reminder comes, or one arrives at once with no sense to it.
- To settle: recommended, send none, and say so.

### Warnings

**S12 `[open]` Entry 3**: "Whether a cancelled booking can be repeated: TBD (needs confirmation) — operations lead, by 31 January 2027." It has an owner and a date, and the rest can be built without it. Note that by entry 4 a cancelled booking "leaves the list", so a yes would have no row to put Repeat on.

**S13 `[engineering]` Entry 2**: "One of the rooms on the person's floor". Where does the floor of a person come from, and what does somebody with none see? A guess leaves a new colleague with an empty list of rooms. For engineering and whoever keeps the accounts.

**S14 `[engineering]` Entries 2, 3 and 4**: nothing says what a person sees while a save or a cancellation is slow, or when it fails. A guess leaves them pressing again, or believing a room is theirs. It should follow the sentence on saving in entry 2.

### The two readers

Two readers who had not seen the text read it. Their findings are merged above. Left out:

- "without filling in the form" against "The form asks for the new date and time": the design settles it, with a short form that asks only for the date and time
- No way to change a booking: a choice of what to build, not a gap. Moving a meeting means cancelling and booking again
- 12 people in any room: the spec has no room sizes at all. Worth asking about, but no sentence of it is broken

## Rules

Blocking, and there are no warnings.

| | Tag | Screen | What | Repair |
|---|---|---|---|---|
| R1 | `[arrow]` | `repeat form-Default` | Save booking leads to `repeat form-Done`, and there is no such screen | Lead it to `bookings-Default`, as a new booking does (entry 2). Entry 3 does not say what follows a repeat, so add it there |
| R2 | `[clip]` | `booking form-Default` | "Save booking" hangs over the edge. It is 420 px wide from 24 px in, on a screen of 390 px: 54 px too far | Make it as wide as the fields, 342 px |
| R3 | `[unbound]` | `cancel dialog-Default` | `#cfd5dc` is typed by hand; `--line` is that colour | Use `--line` |

Missing required states (✋):

- **R4** `bookings-Error`, `type settled` (a list), blocking. It is a placeholder that asks "What can a person do when the list does not load?" **Entry 1 already answers**: "The list could not be loaded", and Try again. Draw that.

The repairs belong to `/product:design`.

## Usability

All four are warnings.

**U1 `way-out`**
- Screens: `booking form-Default`, `booking form-Validation`
- Evidence: the only button is Save booking. The repeat form has Close beside it
- Spec entry: 2, New booking
- Grade: warning
- Recommended change: add Close, as on the repeat form
- If left: a person who opened the form by mistake sees no way back except to finish it

**U2 `seen-not-remembered`**
- Screen: `cancel dialog-Default`
- Evidence: the dialog says "Cancel this booking?" and names no room, date or time. The list has a Cancel on every row
- Spec entry: 4, Cancel a booking, which words the question the same way
- Grade: warning
- Recommended change: add a line under the question with the room, date and time. The spec has to say it too
- If left: a person who pressed the wrong row confirms without noticing

**U3 `validate-on-leave`**
- Screens: `booking form-Validation`, `repeat form-Validation`
- Evidence: the error line pushes down what is under it. Date and time moves from 178 to 202 px; the buttons of the repeat form from 198 to 222 px. No room is kept for the line
- Spec entry: 2, New booking, and 3, Repeat a booking
- Grade: warning
- Recommended change: keep the 24 px for the error line under every field
- If left: the form jumps when it is checked, and the button moves away from under the finger

**U4 `short-placeholder`**
- Screens: `booking form-Default`, `repeat form-Default`
- Evidence: "Choose a time" and "How many" are instructions, not an example
- Spec entry: 2, New booking, and 3, Repeat a booking
- Grade: warning
- Recommended change: an example, such as "12 January 2027, 10:00" and "4"
- If left: a person does not see how to write a date and time before getting it wrong

Observations, with no grade:

- `booking form-Default` and `booking form-Validation`: the same Save booking button is 420 px wide on one and 123 px on the other
- `cancel dialog-Default`: the page behind the dialog has its heading and no bookings
- `bookings-Cancelled`: New booking, above the list on `bookings-Default`, is not there

## Spec against design

- Spec rows found on a screen: **17 of 30**. One more is drawn with another value (M1), and 12 are on no screen
- Design rows found in the spec: **26 of 29**. One has another value (M1), and 2 are in no entry (M2, M10)

### Blocking

**M1 `[differs]` The number of people**
- Spec, entry 2: "1 to 12". Design, `booking form-Default` and `booking form-Validation`: "Up to 10 people"
- No dated decision settles it. The task New-booking form also says 10, which does not show which is newer
- Recommended: ask the owner of the spec. Until then the spec's 12 is what is written down
- If nobody notices: it is built with 10, and a group of 11 is turned away

**M2 `[not in the spec]` Delete all**
- Spec: none. Design, `bookings-Default`: a red "Delete all" beside New booking. It leads nowhere, and no question before it is drawn
- Its job is done one booking at a time by Cancel (entry 4), with a question first. The spec gives no reason for it
- Recommended: take it out, unless somebody knows why it is there. Then it needs an entry and a question before it acts
- If nobody notices: one press removes every booking of a person

**M3 `[not drawn]` How long a booking lasts**
- Spec, entry 2: "in steps of 30 minutes, up to 4 hours". Design, `booking form-Default`: one field, "Date and time", filled in as "12 January 2027, 10:00" on `booking form-Validation`. No end and no length
- The list shows "10:00 to 11:00", and Repeat keeps the length, so it has to be entered somewhere
- Recommended: add an end time or a length, once S5 is settled
- If nobody notices: every booking gets the same length, chosen by whoever builds it

**M4 `[not drawn]` The room is taken, when repeating**
- Spec, entry 3: "This room is taken then" and "the nearest free time of that day". Design: none
- Recommended: a state of the repeat form with both
- If nobody notices: the message appears with no way to take the time it offers

**M5 `[not drawn]` Locking a room**
- Spec, entry 2: "The office manager can lock a room. A locked room cannot be booked." Design: none, neither the control nor a locked room in the form
- Recommended: settle S7, then draw both
- If nobody notices: the office manager has no way to lock a room

**M6 `[not drawn]` The limit of 3**
- Spec, entry 2: "A room can be booked up to 3 times by one person." Design: none
- Recommended: settle S4, then draw what the fourth attempt shows
- If nobody notices: the form refuses without a reason

**M7 `[not drawn]` A past booking**
- Spec, entry 3: "A past or coming booking is made again", and entry 4: "Cancel is on each coming booking". Design, `bookings-Default`: only coming bookings, each with both buttons
- Recommended: settle S8, then draw a past row with Repeat and no Cancel
- If nobody notices: a past booking cannot be repeated, or it carries a Cancel that means nothing

### Warnings

**M8 `[not drawn]`** Entry 2: "One of the rooms on the person's floor" and "From now on, in steps of 30 minutes". The open lists are not drawn on `booking form-Default`, and a still picture would hardly show the rules. Recommended: a note on each field. Unnoticed, every room and past times are offered.

**M9 `[not drawn]`** Entry 5: "gets an email with the room and the time". No design of the email. Recommended: write its words in the entry. Unnoticed, whoever builds it writes them.

**M10 `[not in the spec]`** `repeat form-Default` and `repeat form-Validation`: "Close". Spec: none. Recommended: keep it, and name it in entries 2 and 3 (see U1). Unnoticed, one form gets a way back and the other does not.

A teammate's bookings, and who sees Repeat, are also on no screen. They are S1 and S3, since the spec has to settle them first. The missing error state is R4.

## Tasks

### In progress: change first

**Repeat-booking button** (#tasks/repeat-booking-button.md) · In progress · `behind`
```
now      "The repeat form asks for the room, the date and the time"
because  Entry 3: "The room, the length and the number of people are kept. The form asks for the
         new date and time." Changed on 18 December 2026: "The form used to ask for it"
becomes  "The repeat form asks for the new date and time only. The room is that of the booking
         that is repeated"
touches  ticked: check again. Somebody is working on it
```
Its QA step follows: "… → the form shows **the room,** one hour and 4 people".

Same task · `line missing`
```
now      none
because  Entry 3: "If the room is taken at that time, the page says "This room is taken then" and
         offers the nearest free time of that day"
becomes  "If the room is taken at that time, the page says "This room is taken then" and offers the
         nearest free time of that day"
         QA: Repeat a booking onto a time when its room is taken → the message and a free time are shown
touches  somebody is working on it
```

Same task · `line missing`
```
now      none
because  Screen repeat form-Validation, and entry 2: "A required field that is empty is marked, with
         "Fill this in" under it"
becomes  "With no new date and time, the field is marked, with "Fill this in" under it"
         QA: Press Repeat → Save booking with the field empty → "Fill this in" is under the field
touches  somebody is working on it
```

Same task · `waits`

- "Only the person who made a booking sees Repeat on it" waits on **S1**. Whoever is on this task should know today
- "Each row of the list has Repeat" waits on **S8**, for past bookings
- What opens after saving waits on **R1**

### Already done

**List of bookings** (#tasks/list-of-bookings.md) · Done · `finished before the change`
```
now      "The list is ordered newest first"
because  Entry 1: "Order | Soonest first". Changed on 18 December 2026: "It was newest first"
becomes  a new task, "Order the list of bookings soonest first", linked to this one and to entry 1:
           - The list is ordered soonest first
           QA: Open the list with two bookings on different days → the sooner one is on top
touches  ticked and finished. This task stays as it is
```
The finished task also has no line for three things in entry 1: New booking above the list, the grey rows while loading, and the error with Try again. Whether they were built is not known. If not, they belong in the new task.

### Not started

**New-booking form** (#tasks/new-booking-form.md) · Not started · `line missing`
```
now      none
because  Entry 2: "One of the rooms on the person's floor"
becomes  "Only the rooms on the person's floor can be chosen"
         QA: Open the form → open Room → only rooms on that person's floor are listed
touches  nothing yet
```

Same task · `waits`

- "A booking takes 1 to 10 people" waits on **M1**. The spec says 12, the design 10
- "A time can be chosen from now on, in steps of 30 minutes, up to 4 hours" waits on **S5** and **M3**
- A line for the limit of 3 waits on **S4**, and one for a room already taken on **S6**

### No task yet

**Reminder** · `no task`
```
now      none
because  Entry 5: "An hour before a booking starts, the person who made it gets an email with the
         room and the time. A cancelled booking sends none."
becomes  a new task, "Reminder before a booking", linked to entry 5:
           - An hour before a booking starts, the person who made it gets an email with the room
             and the time
           - A cancelled booking sends no email
           QA: Make a booking → an hour before it starts, the email is there with its room and time
           QA: Cancel a booking → an hour before it would have started, no email comes
touches  nothing yet. A booking made less than an hour ahead waits on S11
```

**Locking a room** · `no task`, and it waits on **S7** and **M5**. Entry 2 has the office manager lock a room; the only line about it is "A locked room cannot be chosen" in New-booking form.

### Still fit

One: **Cancel a booking** (#tasks/cancel-a-booking.md). Every line agrees with entry 4 and the screens. If teammates keep the right to cancel (S1, S3), it will need a line for that.

**Signs on the room doors** (#tasks/room-door-signs.md) was read and left out. It is in another project, links to no entry, and is about no screen.

The list was read from the folder in full: 5 of 5 files.

## Not looked at, and why

- **In the connected Chrome**: it could not open the page (connection refused), though the server answered on this computer. The measuring script and the pictures were run in a separate Chrome window without a display on this computer, on a temporary copy of the file. The results should be the same
- **Component defaults, colour modes, layer names and the inside of a layout**: not measured for an HTML file
- **Contrast and touch-target sizes**: not measured. This is not an accessibility check
- **What happens after a press** (`status-shown`, `validate-on-leave` in part, `way-out` for Delete all): saving, a failed save and the moment a field is checked are not drawn, and the spec does not say
- **What changed on the screens** (`extend-existing-surface`, `removal-sweeps-dependents`, `label-collision` against earlier wording): there is no earlier version to compare with
- **How a stuck state ends** (`state-has-an-exit`): how long the grey rows stay before the error is not said anywhere. The lock is S7
- **The spec against what works today**: there is no code or running build here
- **What is already there on the day it ships**: neither the spec nor the project says what bookings exist

## Verdict

```
BLOCKED
spec — blocking: 11 · warning: 3
rules — blocking: 4 · warning: 0 · excepted: 0
usability — blocking: 0 · warning: 4 · excepted: 0 · observations: 3
match — blocking: 7 · warning: 3
tasks — to change: 4 · waiting: 3 · still fit: 1
```

The task counts are by task. To change: two to edit (Repeat-booking button, New-booking form) and two new ones (the order of the list, the reminder). Waiting: Repeat-booking button and New-booking form again, for their other lines, and locking a room.

**Shall I hand the four tasks to `/product:task`?** It shows each change and waits for your go. The lines that wait are left out until their finding is settled in `/product:prd` or `/product:design`.

And if you want them kept, I can add the three observations to `review-observations.md`.
