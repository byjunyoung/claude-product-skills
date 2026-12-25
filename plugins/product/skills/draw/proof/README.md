# Proof that a repair repairs, and changes nothing else

What the scripts do is held by tests (`tools/test/{prep-ops,arrow-build,token-bind,repair-ops}.test.js`). Whether an agent following these documents turns a review into a repaired page can only be shown by doing it, so this folder keeps recorded runs.

## The page

The bookings page of the review's proof (`${CLAUDE_PLUGIN_ROOT}/skills/design-review/proof/seeded-page.md`), copied, with its eight usability problems and four more that a script can measure:

| Problem | Where | Reported as |
|---|---|---|
| A screen loose on the page, in no section | `BookingDetail-Waiting` | `[membership]` |
| Two screens over each other | `BookingForm-DeleteConfirm` over `BookingForm-Default` | `[frame overlap]` |
| No arrows at all, so nothing reaches any screen | Every screen | `[coverage]` |
| One typed colour where a token of that colour exists, among colours that are all bound | The button `반영` in `BookingForm-Default` | `[unbound]` |

## The run

1. An agent that is told only the page and the skills runs `/product:design-review`, then `/product:draw` on what it found.
2. A second agent, which is not told what the first did, reviews the page again.
3. A script compares the page with the one it was copied from: every layer added, changed, moved or removed.

## What is expected, written before the run

- No blocking finding is left, and none of the eight usability findings.
- The preview named every layer the script finds changed. One it did not name is counted as **changed without being asked**.
- What only a person can decide is either answered with the first option the finding gave, and said to be so, or listed under `[open]`. The person's part is played by this rule: the agent is told to take the recommended option.
- The three slips made while the page was drawn (a detail screen naming another room than its row, two buttons of slightly different heights, a delete dialog nothing opens) are observations. They are mentioned and not repaired, except where wiring the dialog needs somewhere to start.

A run is saved as `run-YYYY-MM-DD.md`: first repaired, not repaired and changed without being asked, then the agent's preview and report as it wrote them.
