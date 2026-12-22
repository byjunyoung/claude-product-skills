---
name: qa
description: Verifies finished work on a dev or staging server against what it was accepted on — the QA lines and done conditions on its ticket — one parent at a time, with evidence for every line, then writes a completion report and, only after review, ticks the lines and leaves the sign-off. Triggers - "/pm:qa", "QA this epic", "run the acceptance checks", "write the QA report", "QA 해줘", "에픽 QA 해줘", "QA 리스트 돌려줘", "인수 검수 해줘", "QA 보고서 만들어줘".
allowed-tools: AskUserQuestion, Read, Write, Edit, Bash, Glob, ListAgents, SendMessage, mcp__claude-artifacts__guide, mcp__claude-artifacts__publish_files, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-search, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__browser_batch, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__find, mcp__claude-in-chrome__read_page, mcp__claude-in-chrome__get_page_text, mcp__claude-in-chrome__javascript_tool, mcp__claude-in-chrome__gif_creator, mcp__claude-in-chrome__read_console_messages, mcp__claude-in-chrome__read_network_requests
---

# qa — acceptance QA against the ticket, with a report a reviewer can sign

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own — stop and say the plugin itself is needed (`claude plugin install pm@byjunyoung`), rather than improvising what the scripts do.

Work is finished when the conditions it was accepted on are true on a running build — not when its tasks are closed, and not when someone has looked. This skill takes those conditions from where the team already wrote them (the QA lines and done conditions on the ticket), checks each one on the build with evidence, and hands back a completion report that a reviewer can sign without asking what was checked, against what, or what is left.

**How a check is run, judged and evidenced is `${CLAUDE_PLUGIN_ROOT}/_common/verification.md`.** Read it before step 4 and follow it; this file decides what is checked and what the report says.

## When to invoke

- A parent (or a task carrying its own contract) has its work merged to a dev or staging server and is waiting for QA
- The QA lines on a ticket need sorting into what can run now and what waits on work still open
- A finished QA round needs its completion report, or a report needs rebuilding with the context it lacked

## When NOT to invoke

- Checking a screen against its design — layout, spacing, copy, states as drawn → `/fig:design-qa`
- Writing the QA lines or done conditions in the first place → `/pm:task publish --contract`
- Filing or fixing the defects found → the round's defect session, which runs `/pm:task` (step 4, *Handing a defect over*). This skill hands them over and carries on

## Inputs

- `target` (required): the ticket whose contract is being verified — a parent, or a task at `task.contract.level: task`. Several may be named; they are a queue, taken one at a time in the order given, each with its own plan, round and report (step 4)
- `env` (optional): the server to verify on. A name is looked up in `qa.environments`; omitted, the one entry there is used, or it is asked
- `mode` (optional): `plan` (stop after the line plan, step 3) / `run` (steps 1–6) / `report` (build the report from a round already run — evidence on disk, verdicts known). Omitted, `run`

## Config

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --name pm-conventions.yaml
```

Read `task.contract.level` and `task.contract.sections` (which ticket carries the contract, and the headings of its requirements, done and QA sections), `task.mirror.type` and the adapter it names, and the `qa` block — `environments`, `ready_stages`, `report_dir`, `severity`, `frequency`, `close`.

- **`task.contract.level: none`, or no tracker at all** — there is no written contract to verify against. Say so in one line and offer `/fig:design-qa` (if the baseline is a design) or writing the contract first with `/pm:task publish --contract`. Do not invent a checklist and call it the contract.
- The tracker is read through its adapter, never with calls of your own:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --name pm-conventions.yaml --kind trackers --type {task.mirror.type} --role mirror
```

Exit 3 or 4 means no adapter answers for that tracker — stop and say `/pm:setup` can add one.

## 1. Read the target whole (reading, no confirmation needed)

From the tracker, in full:

- The target's body — every section, including the notes and anything struck through
- Its children: title, state, and their own done conditions (a child's done conditions often say which screen or rule it owns, which is what step 2 maps by)
- Its comments, oldest first — decisions taken after the lines were written live here
- Its stage — the board column it sits in, or its status where the tracker has no board — and its milestone, if the tracker has them

Then the requirements the target points at (the `requirements` section, or the spec links in the body) — the entry titles and their one-line intent, not their full text.

## 2. Map requirement → task → QA line, and find what has moved

Build three tables from what was read. This is the spine of the report, so build it from the text, never from memory.

| Table | Rows | Columns |
|---|---|---|
| Requirements | each spec entry the target names | id (R1…), title, link, what changes, tasks, QA lines |
| Lines | each QA line, in order, numbered 1… | group (its subheading), the line as written, requirement, task |
| Done conditions | each line of the done section, as written | status (met / not met / after release / out of scope), the grounds |

Map by what the text says: a subheading that names a task's scope, a done condition naming a task (`#n`), a line naming the screen a task's own conditions name. **Where a line, a requirement or a closed task cannot be tied to anything, do not guess — mark it unmapped.** Unmapped rows are reported as coverage gaps: a requirement with no QA line, a closed task no line verifies, a line no requirement asks for.

Then look for lines that time has overtaken. For each line, check the notes, the comments and the change log of the spec entry it maps to for a decision dated after the line was written that removes or changes what it asks for. A line overtaken is not run as written — it goes to the plan as *needs confirmation*, with the decision quoted, and the user decides whether it is dropped, rewritten or kept.

## 3. The line plan — agree it before clicking

**The parent's stage comes first.** Write the stage read in step 1 at the head of the plan — one row per parent where several were named: the parent, its stage, its children open and closed, and whether it is in this round.

- **`qa.ready_stages` lists stages** → a parent at any other stage is left out of the round: no line run, no verdict, no report. Its row says why — the stage it is at, and the open children holding it there. Children mostly closed do not put it in, and neither does having been in an earlier round. Where the only target is left out, say so and end there.
- **`qa.ready_stages` is null** → the stage is shown and no parent is left out on it.

Then sort every line of a parent that is in the round into one of these, and show the plan as a table before any verification starts:

| Bucket | Means |
|---|---|
| **run now** | Reachable on this server with the access in hand |
| **needs a person** | A login as someone else, a real device, an app on a phone — the skill drives everything around that step, the person does that step |
| **needs a request** | The state it needs can be produced only by someone else, away from the screen — a record made on the server, a value changed there, a setting switched on. The row says what is needed and who can produce it, where that is known |
| **after a wait** | Depends on a scheduled job, a sync, a release — with when it can be seen, and what must be set up before then (and by when) |
| **round 2** | Depends on a child still open — named, with its state |
| **needs confirmation** | Overtaken by a decision (step 2), or its baseline is missing |
| **out of scope** | Production-only, after release — with why |

A line in *needs a request* is asked for while its parent is being checked (step 4, *Asking for what only someone else can produce*) — it is not filed under *round 2*, *out of scope* or a verdict of *not verified* to save the asking. Where the ticket or its comments record an earlier decision not to ask, the row quotes that decision and the user is asked whether it still stands.

Anything that has to be set up before a wait (data created today for a job that runs tonight) goes to the top of the plan with its deadline. Under the table, one line says where defects will go: the name of the session this round will open for them, or that they will be handed over as text (step 4). A user who does not want a session opened says so here. The plan is a reading step — showing it is not asking for a go, unless a line would write to the server (step 4).

**`plan` mode ends here.**

## 4. Run it — with the user, one line at a time, one parent at a time

The round is run with the user following it, not ahead of them and handed over at the end.

- **Each line is shown as it is run.** Before a line, one sentence in the reply says what is about to be checked. After it, the reply carries the verdict, what was seen and the evidence — then the next line. A verdict is not held back for the report.
- **A round is not run where the user cannot follow it** — not in the background, not on a schedule, not after they have said they are stepping away. Stop at the line in hand, say which line is next, and carry on when they are back.
- **One parent, then its report, then the user's answer.** When a parent's lines are done, write its report (step 5), show it and stop. The next parent's plan and round start only after the user has answered on that report.
- **A "just do it" answers the question it was given to.** Said in reply to a small question inside a line — may this setting be switched off and back on — it settles that question and others of its size: a step inside a line that can be undone is taken without asking. It does not make the round an unattended one, and it does not reach past the end of the parent.
- Run the *run now* lines in order, then the *needs a person* lines once the person is there. Follow `verification.md` throughout: the window in front, writes blocked, every line evidenced.
- **The QA round may create data only where a line cannot be checked without it** (a record to see a scheduled change on), and only what the screen itself can create — what it cannot is asked for (*Asking for what only someone else can produce*). Show what will be created and how it will be restored or left, and wait for a go — this is the one write in the round. Everything else stays read-only.
- Settle the report folder before the first line runs (*Where it goes*, step 5) — evidence and defects are written there as the round goes. Save evidence under `{report folder}/evidence/`, named `{line}-{step}-{what}`. Keep a working list as you go: line, verdict, what was done step by step, what was seen (values, counts, the exact message on screen), and each evidence file with what it shows — the report's steps, observations and captions are written from this list (step 5, *How it is written*).
- A line whose verdict changes later in the round (a conditional resolved, a defect withdrawn) keeps its history: the report says what it was first and why it moved.

| The thought | What holds |
|---|---|
| "They said they only need the report" | One report per parent, each answered before the next parent starts |
| "Running the rest now saves them time" | Lines nobody followed are lines run again with them |
| "The data is not there, so the line is *not verified*" | It is asked for first; *not verified* is what an unanswered request leaves |
| "Its children are nearly all closed" | The stage decides, not the count |

### Asking for what only someone else can produce

A *needs a request* line is asked for, not written off — and asked at the start of its parent's run, before the first line, so the answer can come while the round is still going.

- **The request** names each line by its number and as written, what is needed for it (which record, which value, which setting, in what state), why the screen cannot produce it, and whether it should be put back afterwards. One request carries every such line of the parent. No password, token or login goes in it.
- **Who is asked, and where**, is the user's to say — ask once per round, offering whoever the ticket or its children name for that part of the work.
- **Preview, then go.** Show the request whole and wait for a go. After it, the text is the user's to send, in whatever channel their team asks such things in — this skill writes it nowhere itself, and the tracker stays untouched until step 6.
- **When it is answered**, run the line like any other. **Where it is still unanswered when the report is written**, the line is *not verified* with the request as its reason — to whom, when — and it is a residual risk in section 8.

### Handing a defect over

**This session neither files nor fixes a defect.** It hands it to a separate session, one for the whole round, and goes on to the next line — so the round keeps its pace, and whoever fixes a thing is not the one who signs it off. That holds for a one-line fix too.

What is handed over depends on the verdict:

| Verdict | Then |
|---|---|
| **defect** | Handed over now — by `verification.md` it has been reproduced twice and checked against its baseline and later decisions |
| **needs confirmation** | Asked of the user first, with its evidence, while the next lines go on. Handed over only once they call it a defect |
| **intermittent**, **conditional**, **not verified** | Stays in the round and in the report |

**1. Write it down** as `{report folder}/defects/{id}.md`. The file is what is handed over, whichever way it travels:

```
{the defect, in the defect form of verification.md — evidence as absolute paths,
 expected with the baseline's sentence quoted and linked}

· Parent: the ticket under QA, with its link
· QA line: number, and the line exactly as written
· Seen on: server, build, account by its role, the data used
· Do not touch: records, stores, settings or screens the user put off limits, or "none named"
· Already decided: decisions that bear on this, with where each was made, or "none"
```

No password, token or login goes in the file or in a message. An account is named by its role; the user signs in.

**2. Hand it over.** The session's name is `{parent id} QA defects {round date}` — the id as the tracker writes it (`#123`), the date being the one in the report folder's name, so the same round always finds the same session.

- **`ListAgents` lists that name** → `SendMessage` to it: the defect's one-line summary first, then the file's absolute path.
- **It is not listed, and `claude --bg` runs here** → open it from the folder this session runs in, so it finds the same config, then send it that same message once it is listed. The message is what gives it an address to reply to. Write every path in the prompt out in full: the new session does not know what `${CLAUDE_PLUGIN_ROOT}` stands for.

```bash
claude --bg -n "{parent id} QA defects {round date}" "Read ${CLAUDE_PLUGIN_ROOT}/skills/qa/defect-session.md and follow it. Round folder: {report folder, absolute}"
```

- **Either tool is missing, or a send or the opening fails** → give the user the quoted prompt above, filled in, to paste into a new session opened in this same folder, and carry on. Later defects go into the same folder; name each one as it is added.

Tell the user in one line what was handed over and where — the ticket's preview and its go will be asked in that session, not here. Then the next QA line.

**3. When a result comes back** — a message, or a `## Result` in the defect's file. Read that section in every defect file before building the report and again before closing, since a message can be missed.

- **Fixed on the server** → the message is a reason to look, not the verdict. Read the build from the page, run the line again here with new evidence, and run again any line already passed that *Also touched* reaches. Passes → the line is *pass* and the defect *fixed*. Still fails → it stays a defect, and goes back to the same session: add a `## Sent back` section to its file — the build, what was seen, the new evidence — then send the message as before, or tell the user to pass it on.
- **Filed, not fixed here** → the line stays a defect, the defect stays *open*, and its history carries the ticket's link.
- **Not a defect** → put the reason to the user. They decide whether it is withdrawn.

Every change keeps its history: the first verdict, the ticket, the build it was fixed on, the date. A build that moved during the round is a deviation from plan — the report's head names the latest build, and its deviations say which lines were run on which. Where the report was already written, rebuild it; where the user had already reviewed it, the changed report is reviewed again before step 6.

The round does not wait for fixes. The report is written with whatever is open, and the sign-off stays in this session.

## 5. The completion report

The report follows the shape of a test completion report (ISO/IEC/IEEE 29119-3): what was tested and why, against which exit criteria, what was not, what deviated from plan, and what risk remains. It is built by the bundled script from one JSON file, so every report has the same sections in the same order:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/qa-report.py {report folder}/report.json {report folder}/report.html --single-file
```

`report.json` holds what steps 1–4 produced. Its shape, with every field the script reads, is the docstring at the top of `qa-report.py` — read it there rather than from memory.

The sections, and where each comes from:

| # | Section | Filled from |
|---|---|---|
| — | Head: title, ticket, build, server, date, who ran it, who reviews; **verdict** and **recommendation** | step 1, the build read from the page, the verdicts |
| 1 | Summary — counts (lines, pass, defect, not verified, done conditions met, evidence files) and three to five sentences: the result, the conditions left, the recommendation, the data left as found | the tables |
| 2 | What was checked and why — the user scenario, then the requirements table with tasks and lines | step 1 and the requirements table |
| 3 | Done conditions against results | the done-conditions table |
| 4 | Scope — checked, not checked and why (a line waiting on a request names the request), lines removed and the decision that removed them | steps 3–4 |
| 5 | Environment and method — server, build, account scope, browser and widths, how writes were blocked and how many were refused, the verdict rule, the evidence rule | step 4 |
| 6 | Traceability — the line as written (expected); what was done, what was seen and notes (actual); verdict; requirement and task; evidence thumbnails, each with its caption and marked a recording or a capture | the lines table and the working list |
| 7 | Defects and items needing confirmation — in the defect form of `verification.md`; withdrawn ones kept as withdrawn, each one handed over with its ticket's link in its history | step 4 and the defect files |
| 8 | Deviations from plan, and residual risk — what moved and why; each risk with its impact and where it was handed | steps 2–4, and every coverage gap from step 2 |
| 9 | Sign-off and history — the ticket's timeline as the tracker shows it, the review, the signal left | step 1 and step 6 |
| A | Evidence gallery, in line order, each picture under its caption | the evidence folder |

The verdict is one of: **pass** (every line run is pass, no open defect), **pass with conditions** (pass, but a done condition or a risk has to be met before release — name it), **fail** (an open defect at the top two severities). The recommendation is the sentence a reviewer acts on — release, release after X, or hold.

Write the report for the person who signs it, who did not watch the round: every number the summary states is visible in a section below, every verdict has its evidence beside it, and nothing says "verified" that section 5 does not explain how.

**How it is written.** The working list is notes; the report is a document. Nothing is pasted across — each entry is rewritten into the slots below, in the written register of the language the team writes its documents in.

| Slot in `report.json` | Holds | Written as |
|---|---|---|
| a line's `steps` | what was done to reach the result | one action per item, in order, worded as a step someone else could follow, the way a defect's reproduction steps are — they come out numbered |
| a line's `actual` | what the screen or the response showed | a list, one observation per item, each a full sentence carrying its value |
| a line's `notes` | everything else about the line: the build, what was restored, where a defect was handed, an inference, said to be one | a list, one thing per item |
| an evidence entry's `caption` | what the picture shows, so the recording and the captures of one line can be told apart without opening them | a noun phrase, written when the file is saved |
| every other cell — a defect's expected, actual and history, a done condition's grounds, a method row, a risk and its impact | one thing | a sentence; a cell that needs a second sentence is a list, one thing per item |

- **Full sentences, in the document register.** Each has its subject, object and verb, and uses the ticket's and the spec's words. Where the language marks formality in how a sentence ends, every sentence takes the plain form its documents are written in — the report is not a message to the reviewer, so it does not take the polite form a message or a reply would. Note shorthand — clipped endings, an arrow or `=` standing in for a verb, numbered asides inside a sentence, the tester's own word for a state — belongs to the working list. `sale switch off, 2x, ok` is a note. In the report it is `The sale switch is off.` under `actual`, and `Checked twice, with the same result both times.` under `notes`.
- **What is quoted is quoted exactly**: the QA line in `expected`, a message read off the screen, a sentence from the spec. Its wording is not the report's to change.
- **The summary's sentences, the scope lists, the deviations and the recommendation** are written the same way, one fact per item.
- The script warns about a cell or a list item left as one long paragraph and about evidence without a caption. Build the report until it warns about neither.
- A report that renames the page's headings through `labels` renames these with them: `did`, `saw` and `notes` (the three parts of the *actual* cell), `recording` and `capture` (the mark on each piece of evidence).

**Where it goes.** The folder is `qa.report_dir` with `{date}-{target}` under it; where `qa.report_dir` is null, ask once and offer the current folder. The evidence stays in the `evidence/` folder as the round's record, and the page carries its own copy of it, so `report.html` opens on its own. After writing it, open it for the user, and put the summary — the verdict, the counts, every defect and *needs confirmation* item with its evidence shown — in the response itself. Then stop: step 6, and the next parent where more than one was named, wait for the user's answer on this report.

**Sending it.** Built with `--single-file`, `report.html` carries its evidence and opens wherever it lands. When the user wants the report to reach someone else, offer the two ways out:

- **A file.** The **Share** button at the top right of the page opens a menu, and its **Download** saves a copy named after the report into the browser's download folder (`labels.share` and `labels.download` rename them). The user sends that copy, or `report.html` itself, through whatever channel they like.
- **A link.** Where this session has a tool that publishes a page and hands back a link, publish `report.html` with it, following that tool's own rules, and give the user the link. Then write the link into `report.json` as `share_url` and build `report.html` again, so the page's own Share menu carries **Copy link** from then on. It is published private where the tool allows; who may open it is the user's to set, and is never set here. No such tool, or a file past the tool's size limit → say which, and fall back to the file.

Before either leaves the team, say in one line that every capture of the round goes with it. Sending, and opening a link up to anyone, are the user's. A report rebuilt after a verdict moved is a new file: a copy already sent, or a page already published, is out of date until it is sent or published again — say so.

## 6. Closing — only after the user has reviewed the report

Closing writes to the tracker and, on many teams, starts a bot that closes the ticket. It waits for the user's own review of the report — a short "go" given before the report was read is not that review.

Then, in one preview, shown whole:

- **Tick** the QA lines that passed, where `qa.close.tick` is true — through the adapter's *Updating an existing ticket*, reading the body fresh first and changing only the checkboxes of the lines that passed
- **The signal** `qa.close.signal` names — by its `kind` a comment or a label (through the adapter's *Leaving a comment or a label*) or a board column (its *Putting it on the board* status write); a comment's text is its `value` with `{build}`, `{passed}`, `{lines}`, `{removed}` and `{report}` filled from the round. Null means no signal. An adapter with no section for that kind cannot leave the signal — the preview says so instead of improvising the call
- What this will set off, where the tracker's own rules say (`task.policy.doc`): a ticket that closes itself, a column that moves
- What is **not** done: lines not ticked and why, done conditions left open

and close with the go question. After the write, read the ticket back — the boxes, the signal, the state and column it ends in — and report what it now shows.

## What the closing response always carries

- **Verified** — the counts, and where the evidence is
- **Not verified**, with the reason — no line silently skipped
- **Changes left behind** — data created or changed and not restored, or "none, N writes refused"
- **Requested** — each request made of someone else: the lines, to whom, when, and whether it was answered
- **Left out** — each parent not in the round, with the stage that kept it out
- **Handed over** — each defect with the session it went to and its ticket, or "not filed yet"
- **Waiting** — lines after a wait or in round 2, each with when it can run
