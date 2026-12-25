# Proof that the review finds what it should

The two tracks are proved in two ways, because they rest on two kinds of evidence.

| Track | Proved by | Where |
|---|---|---|
| Rules | A test. A page is seeded with a violation for each tag and grade the scripts can report, and the test fails unless every one is found and nothing else is. A tag raised in several situations is seeded in at least one; the tests of each script cover the rest | `tools/test/design-review-seeded.test.js`, run by `bash tools/verify-all.sh` |
| Usability | A recorded run. The agent judges rather than measures, so no test can stand in for it. A small page is drawn with known problems, the review is run on it, and its report is compared with a list written beforehand | This folder |

## Making the recorded run

It needs a Figma file you can edit, so it is done by a person with Claude, not by the test suite.

1. **Draw the page.** In a scratch file, draw what `seeded-page.md` describes: three screens in one section, with the eight problems and the one oddity exactly as written. Draw the problems in; do not fix them.
2. **Run the review** on that page with the usability track only: ask Claude to review the page's link with `track` set to `usability`. Use no `product.yaml`, so the shipped criteria run as they ship.
3. **Save the report** here as `run-YYYY-MM-DD.md`, unedited, with the date of the run.
4. **Compare it with `expected.md`**, line by line, and write the result at the top of the saved report: found, missed, invented.

## Reading the result

- **All eight found, the oddity reported as an observation, nothing invented**: the track is proved for these criteria. Say so in the plugin's README.
- **A problem missed**: the criterion's *Look at* did not lead to it, or `usability.md` let it be skipped. Fix that text, not the page, and run again.
- **A finding invented** (it cites a criterion the page does not break): first check the page against `seeded-page.md` — a drawing slip is the usual cause. If the page is right, the criterion's *Rule* is being read too widely; tighten it and run again.
- **The oddity reported as a finding**: a criterion was stretched to cover it. That is the failure `usability.md` section 6 exists to prevent; fix the wording there.

Keep every run's report, including the failed ones. The sequence is the evidence.

## What this does not prove

Eight criteria of the shipped set are exercised here, on one small page. The others are judged by the same procedure but have no seeded case yet. A criterion that keeps being missed or over-applied in real use earns a case of its own in `seeded-page.md`.
