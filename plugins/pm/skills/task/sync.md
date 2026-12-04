# sync — reconcile the planning list against the engineering tracker

Brings a planning-side task list and the engineering tracker that mirrors it back to the same state, every run. This is not a bulk create: it reads both sides, diagnoses how they drifted, and writes only **after** a proposal has been approved. **Nothing is written automatically.**

Where `task.mirror.type` is `none` there is no second side and nothing to reconcile. *Config* in `SKILL.md` says so and stops before any of this runs — that is the correct answer for a single-tracker team, not an error.

Where it is the record that is `none` and the tracker is attached, there is still no second side, but there is something to check: the tracker against its own rules. *The tracker alone*, at the end, says which parts of the cycle run.

## What "correct" means — every verdict rests on these

On top of *Rules every mode follows* and *The tracker's own rules* in `SKILL.md` — matching on the link property alone above all:

- **The unit is one record to one ticket.** Where `task.hierarchy.parent_kind` is set, records map to tasks *under* a parent. **A parent relationship is never changed automatically** — propose it, report it, and change it only on an explicit approval.
- **Fields have owners.** `task.field_owner` says which side wins for each. A field not listed there is reported as a difference and left alone. "Two-way" means reading both sides to reconcile *existence, closure and duplication* — it does not mean copying every field back and forth.
- **The record list is one team's.** Where `task.record.scope` is `members`, a ticket belongs on the record side only if at least one of its mirror assignees is on the right-hand side of `task.assignee_map`. A ticket assigned wholly outside the map is somebody else's work seen from the mirror: it is never proposed as a record to create, and a record that already exists for one is reported as *outside scope* rather than synced. A mapped assignee beside an unmapped one is the ordinary shape of shared work — the record carries the mapped people only, and the unmapped name on the ticket is not an assignee mismatch. `all` turns this off and every ticket counts.
- **Closed means closed.** A closed ticket, whatever the reason, and an archived record, are both terminal. **A terminal pair is never recreated.** Archive rather than delete on the planning side, so the id survives.
- **The backlog boundary** is whatever `task.status_map` maps the initial status onto. No milestone means backlog; a milestone arrives when work starts, at the level `task.hierarchy.milestone_on` names.
- **The version a task is tied to is the mirror's, copied rather than decided.** Where `task.properties.version` names a record property, it holds the milestone the task's ticket sits under, read at the level `task.hierarchy.milestone_on` names — under `parent`, the parent's milestone, with a task's own ignored and reported as the policy drift it is. A milestone the tracker uses as a backlog bucket is copied by name like any other: whether that counts as a version is the rule document's call, and a record that says *backlog* tells a reader more than a blank one. No milestone at all writes `task.properties.version_unset`. **Which records carry one:** every open record, filed or not, and every filed record whatever its state — a finished ticket's milestone is history worth keeping. A closed record that never had a ticket stays blank, because a placeholder on finished work reads as a decision still pending
- **The rule document, where `task.policy.doc` names one, is also what tells this skill which of the two rules below are live on this tracker.**
- **The tracker's own template is what a ticket's shape is judged against**, where `task.template` names one. A ticket filed before the template existed, or by hand, or by an older version of these skills, sits there with headings nobody will revisit — the contract writer leaves everything it does not own byte for byte, so no later run reaches them. **This skill is the only thing that looks.** It looks and it reports; the sections hold prose somebody wrote, and rewriting them from here would be the bulk edit this whole design refuses.
- **Closing is not always this skill's to do.** Where the rules gate closing a parent on a person's sign-off — a comment, an approval, a named role — a close from here is reverted by whatever enforces them, and the reopen carries no record of why it was closed. Report it, say who can close it, and leave it open.
- **A ticket the tracker's own automation closed is not a decision.** Rules that close a ticket for going stale, or for breaking a convention, say nothing about whether the work is still wanted. The rule document names how such a close is marked; those never drive a record to closed on their own.
- **What a record must carry depends on its status.** Where `task.required_fields` names fields for a status, or for `always`, a record in that status with one of them blank is a drift — and `progress_done` short of 100% is one too. The check only finds the gap; filling it follows the rule for that field. A schedule date, a progress figure or a version comes from the evidence the rows below already read, never from the requirement that it be there. A project, a priority, a group or an assignee is somebody's decision, so a blank one is reported and nothing is proposed — `task.properties.default_assignee` says who files tasks by default, not who holds this one. With the map empty, nothing runs.
- **How far along a task is gets counted, never estimated.** Where `task.progress_source` is `contract`, the only progress figure either side may carry is the ticked fraction of the contract checklist — the one number that already exists on both sides of an approval. Dates come from the day something happened: the column moved, the first box was ticked, the last one was. **With `task.progress_source` null, or the property unnamed in `task.properties`, these diagnoses do not run at all** — a blank field is not a drift when nothing was configured to fill it, and a percentage invented to fill a gap is worse than the gap.

## When NOT to invoke

- Filling one record's context table → `/pm:task draft`
- Filing or updating one task → `/pm:task publish`
- Writing the requirements → `/pm:prd`

## The cycle

### 0. Scope

Taken from the argument. A request that asks in words for the person's own tasks counts as `mine`.

- **No argument** — every record in scope, the whole list. For whoever administers it
- **`mine`** — narrowed to the person's own records, filtered to one assignee

**A narrower scope is safer.** Most of the damage this skill could do is to someone else's task, and scope is what prevents it. `task.record.scope` sits underneath both: with `members`, a ticket held wholly by people outside `task.assignee_map` is out of the run whichever scope was asked for.

### 1. Scan (zero writes)

Read both sides in full where the tools allow it.

- **The mirror** — list every task and parent with title, status, milestone and url, and which parent each task sits under — where `task.properties.version` is named, that parent is where a task's version is read. Confirm open or closed separately where the board's status and the ticket's state can disagree. **A board listing can truncate without saying so** — compare the row count against the limit you asked for, and treat equal counts as a partial read
- **The record side** — query the task list for title, project, group, priority, status, assignee, the link property, and `task.properties.version` where one is named

**Where an exhaustive query is not available**, fall back to search plus fetch: enumerate candidates with several differently-worded queries, dedupe, fetch each, and **keep only the rows whose parent really is the task list** — a search will happily return a sub-page or a row from another database. For a large list, fan the fetches out to sub-agents that each return compact JSON, so the main context stays clear.

**Then say what that cost you.** A relevance-ranked search has no "that was all" signal, so rows that matched none of the queries are simply missing, with nothing to indicate it. Misses are structural.

Wrongly *creating* or *closing* something is normally not, because duplicate detection reads the mirror and every write waits for approval — **but that protection is only as good as the mirror read.** Where the mirror listing truncated, a ticket that exists but was not returned reads as `unfiled`, and the proposal is to create the duplicate. So a partial read on the mirror side downgrades every `unfiled` finding to a candidate: confirm each one against the mirror directly before it goes in the proposal. So:

- **The coverage line in the result is mandatory** — how the read was done, and whether it was exhaustive
- **Where full reconciliation actually matters**, ask for an export of the task list and re-run against the file

Match each record to its ticket by the link property. Never match on the ticket body.

The calls for each side are in its adapter — read both before scanning, as *Adapters* in `SKILL.md` says. They also carry what each tool cannot do, which is what the coverage line reports.

### 2. Diagnose — a rule broken is a drift

| Kind | How it shows | What is proposed |
|---|---|---|
| Unfiled | Link property empty, status not terminal, project mapped | Create the ticket |
| Duplicate | The same task filed twice in the mirror | Keep one, close the rest, consolidate the link |
| Parent | Task orphaned, multi-parented, or under the wrong one | Offer the right parent — **never change it silently** |
| Broken link | The link property points at a dead or wrong ticket | Re-infer the pair from title and content, then correct the link |
| Resurrected | Ticket closed but record still open | Reconcile to closed. **Do not recreate.** Closed by the tracker's own automation rather than by a person → ask first, and say which rule closed it |
| Ahead of the mirror | Record terminal, ticket still open | **Report, propose nothing.** Where `field_owner.status` is `mirror`, this is what a finished spec waiting on engineering looks like — the normal state, not a drift. Only raise it when the ticket has been open long enough to look forgotten |
| Record deleted | Ticket exists, record gone | Ask. Work may be in progress, so never auto-close |
| Ticket without record | A ticket in scope that no record has ever linked to | **Report, and ask before any of them is created.** The record is where a task is first written down, so a ticket with none is either work that never got a record or work the team has decided to run from the tracker alone — the list cannot tell which. One preview per record, and only on an explicit instruction to create; never proposed as a batch of "rows the mirror has that the record lacks" |
| Outside scope | A record whose ticket is assigned to nobody in `task.assignee_map` (`task.record.scope: members`) | **Report, propose nothing.** Name the ticket and who holds it. The record is someone else's work mirrored by mistake, and removing it is a person's call. None of its fields are synced in the meantime |
| Field mismatch | The owning side disagrees with the other | Correct toward `task.field_owner` |
| Progress stale | The record's progress differs from the ticked fraction of the contract checklist, or is blank where the ticket has one | Correct the record toward the checklist. **Where the checklist is the stale one** — boxes ticked before the work behind them actually finished — say which, and ask. Copying a number that was never true is how a task reads as done twice |
| Schedule blank | Work has started and no start date, or the pair is terminal and no end date — on either side | Fill it from the evidence: the day the column moved or the first condition was ticked, the day the last one was. **Never today's date**, which records only when this happened to run |
| Required field blank | A field `task.required_fields` asks of the record's status is empty, or `progress_done` is short of 100% | **Where a row in this table fills that field from evidence** — Schedule blank, Progress stale, Version stale — that row's proposal is the one made, once. **Otherwise report, propose nothing**, naming the field and the status that requires it. A record that keeps turning up here usually means a status was moved without the work behind it, which is worth saying |
| Schedule past | The end date has gone by and neither side is terminal | **Report, propose nothing.** A date that slipped is a decision somebody has to make, and moving it here makes the slip disappear instead of surfacing it |
| Version stale | The record's version differs from the milestone resolved for its ticket, or is blank where it should carry one | Correct the record toward the mirror. **Never the other way** — a milestone is moved on the tracker, where the people planning the release can see it, and a version edited on the record is exactly what this row exists to catch. A parent whose milestone moved shows here once for every task under it; they go in one batch. **A value the record's property cannot hold is reported rather than written** — adding the option is a schema change somebody should make where they can see the whole list. **And judge a milestone that looks wrong for the ticket by the ticket's project label, never by its title** — a title naming one product on a ticket filed under another is the ordinary case, not a drift, and only where the label disagrees as well is it worth asking before the copy. Only runs where `task.properties.version` is named |
| Policy | Milestone on the wrong level, or a label the rules require that the ticket does not carry | Correct per `task.hierarchy`, and per the rule document where one is configured. **A label the tracker does not have is reported, never created** |
| Reads as internals | A title, or a sentence a person acts on, written in the vocabulary of the system rather than of the people who act on it — the title rules in `SKILL.md` | **Report, and name the way out.** `/pm:task publish` rewords one ticket with a person watching. The same reword across a list is a bulk edit of sentences other people wrote, on one approval |
| Off template | The ticket's headings are not the template's — a section missing, a section the template never had, a different order | **Report, and name the way out.** `/pm:task publish <record> --template` fixes one ticket with a person watching. This skill does not, because the same edit across a list would rewrite a hundred tickets on one approval |
| Held by the rules | The tracker's enforcement has flagged the ticket — a violation, a decision it is waiting on | **Report, propose nothing.** It is waiting on a person, and that person is usually not the one running this |

### 3–4. Propose → approve, in two tiers

Group the proposed changes by how much damage a wrong one would do.

- **Confirmed one at a time** — creating, closing, deleting, merging duplicates, changing a parent, handling a deleted record. Each gets its own preview and its own "go"
- **Confirmed in a batch** — plain field updates such as a title, a priority or a version. One preview, one "go"

Only what was approved goes to step 5.

### 5. Apply

Run the approved changes and nothing else. A call that fails is counted under `errors` in the result and the rest go on — except a write still marked `(unverified)` in the adapter, which stops the run: report what was already applied, then name the call (*`(unverified)` marks* in `SKILL.md`).

**Creating follows `filing.md`** — the parent is resolved and confirmed rather than assumed, the ticket carries the configured title and labels, the milestone lands on the level `task.hierarchy.milestone_on` names, and the link property is written back afterwards — and its title follows the title rules in `SKILL.md`. A project with no entry in `task.label_map.project` is skipped, not guessed at.

This skill writes only a minimal ticket body and **does not add a link back to the record** — that is `/pm:task publish`'s job, done with a person in the loop. Where such a link is already in the body, leave it: it is not used for matching and it is not removed either.

**An off-template finding is never applied here**, whatever was approved elsewhere in the run. It is in the table so that a drift nothing else can see gets seen. The list is what a person works through afterwards, one ticket at a time, with `/pm:task publish <record> --template` — which runs exactly this edit, with its own preview, its own "go", and a question for every piece of content that has to move. Turning the same list into a batch is how a hundred tickets get rewritten on one approval, and the difference between the two is the person who is watching.

**The contract is left empty here**, whichever level `task.contract.level` names. Done conditions and a QA checklist are drafted from the spec and the design with somebody watching, which is the opposite of what a bulk reconciliation is for — a plausible condition nobody agreed to gets built. `task.contract.allow_tbd` does not gate this path: closing the gap between two lists is this skill's job, writing the contract is not. Report every ticket created here as still needing `/pm:task publish`, so an empty contract is visible rather than assumed filled.

### Result

```
[reconciled]
read      : {how} · coverage: {N rows surfaced, exhaustive or not}
created {n} · relinked {n} · resurrection blocked {n} · duplicates merged {n}
field-synced {n} · version-synced {n} · progress-synced {n} · skipped {n} · errors {n}
reported only: required blank {n} · off template {n} · reads as internals {n} · held by the rules {n} · ahead of the mirror {n} · schedule slipped {n}
```

The coverage line comes first on purpose. A count with no coverage reads as "everything is now consistent", which is the one claim this skill cannot make on a partial read.

## The tracker alone

Where `task.record.type` is `none` and a tracker is attached (`SKILL.md`, *The tracker alone*), this mode is a rule check. It reads one side, so there is no pair to match and nothing is copied anywhere; what it finds is a ticket that breaks a rule the config or the rule document states.

**Scope.** `mine` is the tickets assigned to the person running this, as the tracker's CLI reports them. With no argument and `task.record.scope: members`, it is the tickets with at least one assignee on the right-hand side of `task.assignee_map`; with `all`, every ticket the read returns. Closed tickets are read too — a duplicate is usually found against one — but only open ones are judged.

**Scan** the mirror as step 1 says, with the same care about truncation, and the same mandatory coverage line. The record side is not read.

**Diagnose** with the rows of step 2 that need no second side:

| Kind | Reads here as |
|---|---|
| Duplicate | As written |
| Parent | As written. With `task.hierarchy.parent_required: true`, an open task with no parent is this drift: offer the parent it belongs under, by `filing.md` — and where none fits, say so and ask, rather than proposing a new parent for every orphan in one batch |
| Policy | As written — a milestone on the wrong level, a required label missing. Also a parent with no milestone outside the backlog column, where its project is in `task.hierarchy.milestone_projects` |
| Required field blank | `task.required_fields`, keyed by board column, read off the ticket as `SKILL.md` says each field is found. **Report, propose nothing**, except where *Schedule blank* fills it |
| Schedule blank · Schedule past | As written, on the board's date fields |
| Reads as internals · Off template · Held by the rules | As written |

The rows that compare two sides do not run and are not counted: *Unfiled*, *Broken link*, *Resurrected*, *Ahead of the mirror*, *Record deleted*, *Ticket without record*, *Outside scope*, *Field mismatch*, *Progress stale*, *Version stale*.

**Propose, approve, apply** as steps 3–5 say, in the same two tiers. Nothing here creates a ticket: with no record there is nothing unfiled, and a parent an orphan needs is created through `filing.md` with its own preview.

```
[checked]
read      : {how} · coverage: {N tickets surfaced, exhaustive or not} · scope: {mine / members / all}
duplicates merged {n} · parents attached {n} · policy fixed {n} · dates filled {n} · skipped {n} · errors {n}
reported only: no parent {n} · required blank {n} · off template {n} · reads as internals {n} · held by the rules {n} · schedule slipped {n}
```

## Constraints

On top of *Rules every mode follows* in `SKILL.md`:

- **No automatic writes.** Diagnose → propose → approve → apply, always in that order
- **Never change a parent on your own.** Propose it and wait
- **Never recreate a terminal pair.** That is the resurrection this design exists to stop
- **Never close a parent where closing is gated on somebody's sign-off.** Name who can, and stop there
- **Never read an automated close as a cancelled task.** Ask, and say which rule closed it
- **Never rewrite a ticket's body to match a template.** The difference is reported and the person is pointed at `/pm:task publish <record> --template`, which does it one ticket at a time. This skill sees the drift precisely because nothing else does, and that is a reason to be careful with it, not licence
- **Never create a record from a ticket on your own.** A ticket without a record is reported and asked about, one at a time, and a ticket outside `task.record.scope` is not even a gap
- **Never write a version the tracker does not show.** The record copies the milestone; it does not propose one
- **Never state coverage you did not have.** Where the read was best-effort, the result says so
