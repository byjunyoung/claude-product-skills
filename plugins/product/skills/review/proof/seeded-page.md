# The seeded page

A small booking tool for meeting rooms, invented for this proof. Draw it in one section named `01. Bookings`, on a page of its own. The copy is Korean, so the language rules apply. Sizes are a guide; the problems are in what is drawn and written, not in the pixels.

Every problem below is meant to break exactly one shipped criterion. Draw each one as described. Everything not listed as a problem should be drawn plainly and correctly, so it gives no finding: names are short noun phrases, a word is used with one meaning on a screen, and a status is shown the same way wherever it appears except where a problem says otherwise.

## Screen 1 — the bookings list

**`Bookings-Default`** — a table of bookings.

- Title `예약`, and a filled button `새 예약` at the top right.
- Columns: `회의실`, `날짜`, `시간`, `인원`, `상태`.
- Three rows. In the `상태` column each row shows its status as a small mark and a word, with no coloured pill around them: a filled tick and `확정`, a clock and `승인 대기`, a dash and `취소됨`.

**`Bookings-Empty`** — the same screen with no bookings.

- **Problem 1.** The illustration and the line `아직 예약이 없습니다` sit centred in the middle of the table area. The button that starts a booking, `새 예약`, is not with them: it is only at the top right of the page, far from the picture and the message.

## Screen 2 — the booking form

**`BookingForm-Default`** — a form to make or change one booking.

- Title `예약 만들기`.
- Field `회의실`, a dropdown.
- Field `날짜` and field `시간`.
- **Problem 2.** The field for the number of people is named `사용 규모`. The list calls the same value `인원`.
- Field `목적`, a text field.
- **Problem 3.** Its placeholder reads `예: 주간 회의, 면접, 신입 교육, 고객 미팅 등 예약 목적을 최대한 자세히 적어 주세요`.
- Under the form, one help line. **Problem 4.** It reads `회의실 · 날짜 · 시간은 시작 30분 전까지 바꿀 수 있습니다`.
- Two buttons at the bottom right: an outlined `취소`, and a filled one. **Problem 5.** The filled button, which saves the booking, is named `반영`.

**`BookingForm-DeleteConfirm`** — the form with a dialog over it.

- The dialog's title is `예약을 삭제할까요?` and its body is `삭제한 예약은 되돌릴 수 없습니다`.
- **Problem 6.** The dialog has one button, a filled red `삭제`. There is no cancel button, and no close mark in its corner.

## Screen 3 — one booking

**`BookingDetail-Waiting`** — a booking that needs approval.

- Title `3층 대회의실`. **The oddity** (not a problem under any criterion): this title is set in a lighter weight than the titles of the other two screens.
- Rows of facts: `날짜`, `시간`, `인원`.
- **Problem 7.** The status row shows `승인 대기` as plain grey text, with no mark. In the list the same status is a clock and the word.
- A notice box. **Problem 8.** It reads only `승인을 기다리는 중입니다`. It does not say who approves, when the wait ends, or what happens to the booking if nobody approves it.
- One outlined button at the bottom, `목록으로`.

## What is deliberately not drawn

- No error or validation state of the form, and nothing showing what the screen says after saving. Those criteria cannot be judged from this page, and a correct report says so.
- No spec. A correct report says no spec was read.
