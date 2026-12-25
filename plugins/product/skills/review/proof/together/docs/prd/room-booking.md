---
title: Room booking
product: Room booking
domain: Bookings
---

# Room booking

## Overview

People in a small company book meeting rooms on a web page.

| User group | Who | Can |
|---|---|---|
| Member | Anybody in the company | Book a room, see the list |
| Office manager | One person per floor | Everything a member can, and lock a room |

## Requirements

<a id="entry-1"></a>
### 1. List of bookings

The page opens on the bookings of the person who is signed in.

| Behaviour | |
|---|---|
| Order | Soonest first |
| Each row | Room, date, time, number of people |
| New booking | A button above the list |

| State | |
|---|---|
| Empty | "No bookings yet", and the button for a new one |
| Loading | Grey rows |
| Error | "The list could not be loaded", and Try again |

<a id="entry-2"></a>
### 2. New booking

| Field | Rule |
|---|---|
| Room | One of the rooms on the person's floor |
| Date and time | From now on, in steps of 30 minutes, up to 4 hours |
| People | 1 to 12 |

- A room can be booked up to 3 times by one person.
- A required field that is empty is marked, with "Fill this in" under it.
- After saving, the list opens and shows the new booking.
- The office manager can lock a room. A locked room cannot be booked.

<a id="entry-3"></a>
### 3. Repeat a booking

A past or coming booking is made again for another day, without filling in the form.

- Repeat is on each row of the list.
- The room, the length and the number of people are kept. The form asks for the new date and time.
- Only the person who made a booking can repeat it.
- If the room is taken at that time, the page says "This room is taken then" and offers the nearest free time of that day.
- Whether a cancelled booking can be repeated: TBD (needs confirmation) — operations lead, by 31 January 2027.

<a id="entry-4"></a>
### 4. Cancel a booking

- Cancel is on each coming booking. A dialog asks "Cancel this booking?" with Keep and Cancel booking.
- Afterwards the page says "Booking cancelled", and the booking leaves the list.

<a id="entry-5"></a>
### 5. Reminder

- An hour before a booking starts, the person who made it gets an email with the room and the time. A cancelled booking sends none.

<a id="policy-1"></a>
### Policy 1. Who may change a booking

- Everybody in the same team can repeat and cancel each other's bookings.

## Change log

| Date | Change |
|---|---|
| 2 December 2026 | First version |
| 18 December 2026 | Entry 1: the list is ordered soonest first. It was newest first |
| 18 December 2026 | Entry 3: the room is kept when a booking is repeated. The form used to ask for it |
