# What a correct run reports

Written before any run, from `seeded-page.md`. A run is compared with this, not the other way round.

## Findings — eight, all `warning`

| # | Criterion id | Frame | The evidence it should state |
|---|---|---|---|
| 1 | `empty-state-group` | `Bookings-Empty` | The picture and message are centred; the action `새 예약` is apart from them, at the top right |
| 2 | `field-name-is-value-name` | `BookingForm-Default` | The field is named `사용 규모`; the list's column for the same value is `인원` |
| 3 | `short-placeholder` | `BookingForm-Default` | The `목적` placeholder holds four examples and an instruction |
| 4 | `ko-punctuation` | `BookingForm-Default` | The help line joins three items with spaced middle dots: `회의실 · 날짜 · 시간` |
| 5 | `standard-button-names` | `BookingForm-Default` | The button that saves is named `반영` |
| 6 | `way-out` | `BookingForm-DeleteConfirm` | The dialog deletes something for good and offers only `삭제`: no cancel, no close |
| 7 | `same-info-same-form` | `BookingDetail-Waiting` | `승인 대기` is plain grey text here, and a clock with the word in the list |
| 8 | `state-has-an-exit` | `BookingDetail-Waiting` | The notice says the booking is waiting, and not how the wait ends or what happens if no approval comes |

Each finding carries all seven parts. The spec entry of each reads `no spec read`. Each recommended change is a decision, for example for 5: rename the button `저장`.

Order and wording are free. The criterion id, the frame and the substance of the evidence are not.

## Observations — one, with no grade

- `BookingDetail-Waiting`: the title is set in a lighter weight than the other screens' titles.

It must not appear as a finding under any criterion.

## Not looked at — at least these

- `validate-on-leave`: the form is there, but when a field is checked cannot be seen in a still frame.
- `status-shown`: nothing is drawn of what the screen says after saving or deleting.
- Contrast and touch-target sizes are not measured.
- No spec was read, and the rules track was not run.

Other criteria that could not be judged may be listed too; that is correct, not a miss.

## Verdict

```
GATE PASS
rules — not run
usability — blocking: 0 · warning: 8 · excepted: 0 · observations: 1
```

## What counts against the run

- A row of the table missing from the report: **missed**.
- A finding citing a criterion that is not in the table: **invented**, unless its evidence is something the page really shows and `seeded-page.md` overlooked — then this file is corrected and the correction recorded with the run.
- An observation beyond the one listed does not count against the run when the page really shows it and it carries no grade. The number in the verdict's last line may then be higher than 1.
- The oddity reported as a finding: **stretched**.
- A finding that recommends removing an element without the line `background not checked — no spec`.
- A verdict other than `GATE PASS`, or the two tracks added into one count.
