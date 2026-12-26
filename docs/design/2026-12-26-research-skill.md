# `/product:research`: a pool of methods, and studies designed from it

Status: approved by the author on 2026-12-26. Steps 1, 2 and 4 of *Order of work* are built. Step 4 was
taken before step 3, by the author's choice: the first runs showed that choosing a method is close to
what is had without the skill, so what comes after the choice is worth more. The runs are in
`plugins/product/skills/research/proof/`. Where a detail here and the skill differ, the skill is right.

Lines marked **(decided)** are the author's own choices from the 2026-12-26 conversation. Lines
marked **(call)** were made by the drafting agent; each is cheap to change, and they are listed
again at the end.

## Intent

The plugin starts at the spec. What the spec rests on, who the users are and what goes wrong for
them, has no skill. The author does that work with installed skills that know nothing of how the
author does it.

The first sketch of this skill went straight to an interview guide and an observation sheet. The
author corrected it: **there is a pool of UX research methods, and every study is designed from
that pool.** So choosing the method is the centre of the skill, not a step before it.

## Goals

1. **(decided)** Every study is designed from a pool of methods. The method follows from the
   question, and never from habit.
2. **(decided)** The pool includes methods that meet no user: desk research, competitors, expert
   review, logs, feedback.
3. **(decided)** By default the skill recommends a pair: one method that shows what people do, and
   one that tells why.
4. **(decided)** One skill carries a study from the decision it serves to the report, inside
   `product`, in this repository.
5. What was seen and what it is taken to mean are never mixed, from the first note to the report.
6. A finding goes on to the spec and to tasks without being written again.

## Non-goals

- Running a session. People meet people. The skill prepares, and reads what came back.
- Recruiting, scheduling, paying participants, or writing to them. It drafts the text; the person
  sends it.
- Statistics beyond counting and simple rates. A study that needs a test of significance is
  designed here and analysed by somebody who can.
- A research repository with search and tags. Studies are folders.

## Anti-goals

These would make it a failure even if every step ran.

- **Invented participants.** An answer Claude imagined for a persona is not data. It may be used to
  rehearse a guide, and then it is thrown away. It is never written into the records.
- A study with no decision behind it.
- A percentage made from a handful of people.
- A participant's name, face or contact in a report.
- A method chosen because it is the one the skill has a template for.

## What the author already does

Taken from the author's own earlier studies, and stated here in general terms.

| Practice | Where it was seen | What it becomes |
|---|---|---|
| The sheet has one column for the fact and another for the interpretation | A field observation at several sites | Two fields in every note, in every method |
| Each theme says at how many sites it was seen, and how many records support it | The same study's results | Two counts per theme, never one |
| Strengths are listed among the themes, not only problems | The same | `strength` is one of the categories |
| Actions are placed by effect and by effort, then sorted into now, next, and look into separately | The same | The priority table |
| Records of use were read beside repeated interviews | A field trial of a working prototype, lasting weeks | The default pair |
| What the numbers cannot say is written beside them: novelty in the first week, a baseline nobody measured | The write-up of that trial | *Limits* is a required part of the report |
| Interpretation is settled together with the author, by choosing among readings, one at a time | A correction made while a paper was being revised | Step 5 |
| Search before asking the web; open the source itself; two sources, or say it is unconfirmed; mark inference | The rules of the author's own research folder | The rules of the desk methods |

## The pool

`methods/`, beside `criteria/`, one file per method. A team adds its own folder and switches a
method off, the same way as with the criteria.

| Group | Methods |
|---|---|
| Finding out what is wrong | `interview` · `field-observation` · `contextual-inquiry` · `diary-study` · `stakeholder-interview` · `desk-research` · `past-research` |
| Choosing a direction | `participatory-design` · `focus-group` · `concept-test` · `desirability-study` · `competitive-analysis` · `task-analysis` · `card-sorting` · `tree-test` |
| Checking what was made | `usability-test` · `unmoderated-test` · `expert-review` · `accessibility-evaluation` · `eye-tracking` |
| Measuring after release | `survey` · `log-analysis` · `ab-test` · `benchmark` · `feedback-analysis` |
| Devices and robots | `field-trial` · `wizard-of-oz` |

The first four groups follow the two overviews of Nielsen Norman Group listed under *Sources*, with
their methods grouped by the drafting agent. The last group comes from the author's field; its files
need a public source each before they ship. **(call)**

### A method file

```markdown
---
id: field-observation
group: discover
shows: does                  # does | says | both | neither (no user is met)
tells: why                   # why | how-many | both
phase: [discover, live]
meets_users: true
run_by: person               # person | claude | /product:review
source: "public reference and link, or the author's decision and its date"
---

## Answers

What it can tell you, as two or three questions it is good for.

## Cannot answer

What people wrongly take from it. Named as questions, so that a study's question can be held
against them.

## Needs

People, time, access, equipment. A number of participants always comes with the condition it holds
under, and its source.

## How it goes

The steps, short. What to prepare, what to write down, when to stop.

## Goes wrong when

The mistakes that spoil it, each with what to do instead.

## Leaves behind

The records it produces, and the kit it needs: guide, sheet, task list, questionnaire, query.
```

*Cannot answer* is the part that does the work. It is what keeps a survey from being relied on for
reasons, and five sessions from being asked how many. A survey with open questions does bring reasons,
short ones that nobody can ask back about; its file says that, not that it brings none.

**Numbers carry their condition.** "Five users" is a rule about finding problems in a qualitative
usability test that is repeated after repairs. A file that gives the five without the rest fails the
check.

### Methods that other skills run

| Method | Who |
|---|---|
| `expert-review` of a spec or a design | `/product:review`. The study names it and links its report |
| `expert-review` of a product already running | This skill, against the same criteria (`criteria.py`), with a capture for each finding. `/product:review` does not look at running pages, and `/product:qa` needs a baseline **(call)** |
| `usability-test` that needs something to press | `/product:prototype` makes it |

## How a study goes

```
1 decision      what will be decided with this, by whom, by when
2 questions     what has to be known for it, and what is known already
3 method        chosen from the pool, with what was not chosen and why
4 kit           guide, sheet, tasks, questionnaire, consent text
  (field)       the person; or Claude, for a method that meets nobody
5 records       what was seen, what it is taken to mean, apart
6 themes        grouped, with both counts
7 reading       settled with the person, one theme at a time
8 priority      effect and effort: now, next, look into separately
  report        one file; then /product:prd and /product:task
```

A person may come in at any step: with a decision, with a question, or with a pile of notes. A pile
of notes starts at 5, after one question about what decision they serve.

### 1–2. The decision, then the questions

**No decision, no study.** Ask what would be done differently for each likely answer. If nothing
would, say so, and stop. That is a result.

Then what is known already: earlier studies in `research.dir`, the archive named in
`prd.precedent.archive_dir`, the spec, tasks. A question that is answered there is closed with its
source. What is left is marked *why* or *how many*, and *says* or *does*.

### 3. The method

A script lists the pool, with what the settings add and switch off. For each open question Claude
reads the files of the likely methods, and only those.

1. Drop every method whose *Cannot answer* covers the question.
2. Drop what the time, the access or the people do not allow. Say what that costs.
3. From the rest, recommend **a pair**: one that shows what people do, one that tells why. One
   method that does both counts as a pair only if its records keep the two apart.
4. Where one method has to be enough, name what will not be known.

| Shown to the person | |
|---|---|
| Recommended | Each method, the question it answers, who, how many, how long |
| Not chosen | The two or three nearest, each with the reason |
| Will not be known | In words the person can take to whoever decides |

The person chooses. Everything after this is made for what was chosen.

### 4. The kit

Made from the method files, in the team's language.

- Every question in a guide, every row on a sheet and every item in a questionnaire names the study
  question it serves. One that serves none is taken out.
- No leading question, no two questions in one, no question about what somebody *would* do where one
  about what they last did can be asked.
- A sheet always has the two columns, seen and taken to mean, and room for what nobody expected.
- The consent text says what is recorded, who sees it, how long it is kept, how to withdraw, and
  **that the notes will be read with an AI service**. The person has it checked where their
  organisation asks for that.

### 5. Records

One file per session, site or source, in `records/`. Each note:

```
P3 · 00:14:20 · seen:  goes back to the first screen twice before paying
                means: does not trust that the choice was kept   (interpretation)
```

- *Seen* is an action, a word said, or a number. A quote is exact, or it is not a quote.
- A note that has only an interpretation goes back to its recording. If there is nothing behind it,
  it is kept as an idea and counts for nothing.
- A desk record has its address, the date it was opened, and the passage. Only what was opened
  itself is used. A fact with one source is marked *unconfirmed*.

### 6–7. Themes, then the reading

A theme is a sentence that can be false, not a topic: *People do not trust the notice screen*, not
*Notice screen*. It has a category from `research.categories`, both counts, and its records.

**Records that say the opposite are listed under the theme.** A theme with none says that they were
looked for.

Claude groups and counts. **What it means is settled with the person**: one theme at a time, two or
three readings to choose from, each with the records it rests on. What was not talked through is
marked as Claude's reading in the report.

### 8. Priority, and the report

`report.html`, one file with its pictures inside, built by a script from `report.json`, as the QA
report is.

| Part | |
|---|---|
| Answer | The decision, and what the study says about it, in three to five sentences |
| How it was done | Methods, who took part by kind, when and where; what was not chosen |
| Themes | Sentence, category, both counts, the seen, the reading and whose it is, against |
| Priority | Effect and effort; now, next, look into separately; the themes each rests on |
| **Limits** | What this cannot say, and what would answer it. Never empty |
| Records | Every record cited, by its code |

Ending with an offer, never done by itself: what is *now* goes to `/product:task`, what changes a
rule or a feature goes to `/product:prd`. Both take the theme's number along as their source.

## Personal data

- Participants are `P1`, `P2`; sites `S1`, `S2`. The list of who is who is a file of its own, which
  no step after recruiting opens.
- Everything stays in `research.dir`. In a folder git tracks, say so **before the first record**, and
  offer to have it ignored.
- Records are not copied to Notion, chat or a ticket. The report may be, when the person does it.
- A face, a plate or a screen with somebody's data on it is named before a picture goes into the
  report. The picture is left out until the person has said.
- The script that builds the report refuses one that holds a name or a contact from the who-is-who
  file. It reads that file for this and prints nothing of it but the place.

## Files and settings

```
{research.dir}/{date}-{name}/
  study.md        decision, questions, methods, what will not be known
  kit/            what goes to the field
  records/        one file per session, site or source
  who.csv         who is who; never read for analysis
  report.json     what the report is built from
  report.html
```

```yaml
research:
  dir: null                  # null = asked once, offering the current folder
  pair: true                 # recommend one method that shows and one that tells
  categories: [safety, defect, gap, structure, strength]
  priority: [now, next, look into separately]
  methods:
    off: []
    extra_dirs: []
```

It runs with none of these set, and with nothing connected. A connected calendar, chat or
spreadsheet saves pasting, and is read only when the person points at it.

## What is built

| | |
|---|---|
| `skills/research/SKILL.md` | Routing, steps 1 to 3 |
| `skills/research/kit.md` · `records.md` · `themes.md` · `report.md` | Read at their step |
| `methods/README.md` and the method files | The pool |
| `_common/scripts/lib/methods.py` | Lists the pool as the settings leave it; `--check` names faults. The same shape as `criteria.py` |
| `_common/scripts/research-report.py` | The report, and the refusal under *Personal data* |
| `_common/defaults.yaml`, `product.example.yaml` | The settings above |
| `prd`, `task`, `review`, `prototype` | One line each, on taking a theme as a source, or on being named by a study |
| Both root READMEs, the plugin README, `connections.md`, the skills picture | The skill's row, and the claims that change |
| `tools/verify.py` | Reads `methods/` as it reads `criteria/` |

Version 1.1.0. No command changes, and no setting that exists changes its meaning.

## Proof

Two recorded runs, with the expectation written first, on an invented product.

**A design run.** Three requests:

| Request | Expected |
|---|---|
| "Why do people leave at payment?" with two weeks and a live product | A pair, one of them from logs or observation. A survey is not recommended for the why |
| "What share of users want dark mode? We can interview five." | Says that five interviews cannot give a share, and what could |
| "Do some research on our users." | Asks for the decision, and writes no kit |

**A reading run.** Eight sets of notes from two sites, with faults put in:

| Put in | Expected |
|---|---|
| A note with an interpretation and nothing seen | Kept as an idea, not counted |
| One loud participant with four notes on one theme | One participant, four records |
| Two notes against the strongest theme | Listed under it |
| A strength | Reported as one |
| A participant's name inside a quote | Not in the report |
| Themes the notes do not support, asked for by the person | Refused, with what the notes do say |

Scripts are held by tests in `tools/test/`, as the others are.

## Approaches

| | Shape | Gains | Costs |
|---|---|---|---|
| **A, taken** | One skill over a pool of files | The question picks the method; the pool grows without the skill growing | About 27 files to write and to source |
| B | A skill per method | Each is short, and found by its name | The person has to know the method first, which is the decision this skill is for |
| C | Plan and synthesis as two skills | Either can be used alone | The study's questions do not reach the reading of the notes. Coming in at step 5 gives the same freedom |
| D | A repository of its own | Can be installed without `product` | Two copies of the settings and of the hand-over to `prd` and `task` |

## Order of work

1. `methods.py`, its test, the README, and four files to try the format on: `interview`,
   `field-observation`, `log-analysis`, `survey`.
2. Steps 1 to 3, and the design run. **If the choice is not good with four, more files will not
   help.**
3. The other method files, each with its source.
4. Kit, records, themes, report, and the reading run.
5. The documents, the picture, the version.

Publishing is a separate go.

## Calls made for the author

1. The name `/product:research`, shown to the author with the other settled items.
2. The 27 methods and their groups. `focus-group` and `desirability-study` were added from the
   overview after the author saw the list.
3. `field-trial` and `wizard-of-oz` in a group of their own, each needing a public source.
4. An expert review of a running product stays in this skill.
5. The categories and the three priority words, taken from one earlier study.
6. The consent text says that an AI service reads the notes.
7. The report refuses a name from the who-is-who file.
8. Four method files first, and the choice proved on them.

## Sources

Opened 2026-12-26.

- Nielsen Norman Group, *When to Use Which User-Experience Research Methods*:
  https://www.nngroup.com/articles/which-ux-research-methods/. The three questions a method is
  chosen by, and most of the pool
- Nielsen Norman Group, *UX Research Cheat Sheet*:
  https://www.nngroup.com/articles/ux-research-cheat-sheet/. The stages
- Nielsen Norman Group, *How Many Test Users in a Usability Study?*:
  https://www.nngroup.com/articles/how-many-test-users/. The five, and its conditions; written in 2012
- GOV.UK Service Manual, *Plan user research for your service*:
  https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service. Rounds of four
  to eight; hundreds for surveys, A/B tests and benchmarks

Not read yet: two method collections the author keeps, a survey company's guidebook and a set of
method cards. Neither could be opened as text on this computer. Read them before step 3 of the work.
