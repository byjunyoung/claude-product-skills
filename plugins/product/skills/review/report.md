# The report

Read by `SKILL.md`, step 5. The tracks rest on different kinds of evidence — some measured, some judged — so each has its own heading and its own count line. They are never added together.

## Order

1. **Header** — the design's label or name, its kind (Figma, HTML, pictures), the page and its address or path, the date, the sections in scope, **the spec that was read, by its path or address and its `product`** (or `no spec read`), and which settings ran: `meta.profile`, and the layers the lookup read (`defaults only` when no `product.yaml` was found). Under it, the verdict's word and **two sentences**: what stands in the way, and what has to be decided first.
2. **Spec** — the findings of `spec.md`, blocking first, by entry.
3. **Rules** — the script findings by category (structure, inside a screen, flow, components, colour tokens), blocking first and warnings beneath them, never interleaved. Each line: tag, frame, node id (an HTML design has the screen's name and nothing more), one-line reason, and the job that repairs it in words. Then the missing required states (✋), kept apart from the script findings, each marked `type settled` or `type unclear`. Print every `note` a script returned, each on its own line.
4. **Usability** — the findings, blocking first, each with its seven parts (`usability.md`, section 4). Then the observations, one line each.
5. **Spec against design** — the findings of `match.md`, blocking first, and how many rows of each side were matched.
6. **Tasks** — as `tasks.md`, section 3, says: first those somebody is working on. Then those that still fit, in one line, and how the list was read.
7. **Excepted** — every finding an exception let through, from either track, with its recorded reason and date.
8. **Stale exceptions** — exceptions of either track whose layer is no longer in the file, or whose criterion is switched off, each with which of the two it is (`usability.md`, section 7). Leave the heading out when there are none.
9. **Not looked at, and why** — always present. What a track was not run on, a check a `null` setting skipped, a criterion that could not be judged from a still frame, a section the settings exclude, a page with no section for the flow and component checks to read, a spec that was not found, and the line that contrast and touch-target sizes are not measured.
10. **Verdict** — below, and after it nothing but one question: whether to change the tasks. Where there are observations to keep, that is asked after the answer.

**A heading whose track did not run is left out**; the track is named under *Not looked at* with the reason, and its count line reads `not run`. The verdict is still given, on the tracks that ran, and the header says which those were: a `PASS` or `GATE PASS` on one track, or on a design with no spec, does not say the work can be built.

## The verdict

Exactly one of three words, on a line of its own, followed by one count line per track:

```
GATE PASS
spec — blocking: N · warning: N
rules — blocking: N · warning: N · excepted: N
usability — blocking: N · warning: N · excepted: N · observations: N
match — blocking: N · warning: N
tasks — to change: N · new: N · waiting: N · still fit: N
```

| Verdict | When |
|---|---|
| `PASS` | No blocking finding and no warning, in any track |
| `GATE PASS` | No blocking finding in any track; at least one warning is open |
| `BLOCKED` | At least one blocking finding, in any track |

- **Tasks never change the verdict.** They follow from the spec and the design, and changing them is what comes next
- Excepted findings and observations count towards neither grade. They are counted so nobody takes the page for clean.
- A missing required state is blocking where the screen's type is settled and a warning where it is unclear, and is counted in the rules line.
- A script's `note` never changes a count or the verdict.
- **Two cases have no verdict.** The section asked for is excluded by `pages.exclude_sections`, so nothing was audited: print the script's note in its place, never `PASS`. Or a track stopped on an error (settings that do not parse, a criteria file at fault): it has no count, so print the error line in its place, since half a review is not a pass.
- The verdict is about the sections in scope. Say in the header when that was less than the page.

## Language

The report is written in `meta.language` (the language of the conversation when that is `auto`). Tags, criterion ids, node ids and the three verdict words stay as they are, so they can be searched for.

## After the report

Nothing is written unless the person asks.

- **The tasks to change** — asked about once, and handed to `/product:task`.
- **The spec** — what `spec.md` and `match.md` found is settled in `/product:prd`.
- **A new task** — a finding that waits for a decision, another person or a build can become one with `/product:task`. The page's address, the date and the node id are in the report so that it can be found again. What can be repaired now goes to `/product:design`.
- **An exception** — when the person says a finding is intended. See *Exceptions* in `rules.md` and section 7 of `usability.md`.
- **Observations kept** — when `criteria.observations` names a file (it does by default; `null` keeps none) and there were observations, ask once whether to keep them. On a go, append one line per observation to that file: the date, the file's label, the frame, and what was seen. Create the file if it is not there. Without a go, nothing is appended.
- **A criterion proposed** — when that file now holds three lines about the same thing, say so and offer a draft criterion: a file in the format `${CLAUDE_PLUGIN_ROOT}/criteria/README.md` describes, shown in full in the conversation. The person places it in a folder their `criteria.extra_dirs` names. A criterion is never written into the plugin's own folder, and never added without being read.
