# What the spec holds

The names here are those of `prd.structure`. Where the settings rename one, use theirs, in the settings' order; null for a list leaves that part out.

## One entry

Settle the entries before writing any. Entries cut at different sizes cannot be read against each other, and one that holds three jobs is read as none of them.

| Entry | What one is | Named |
|---|---|---|
| Feature | One thing a person sets out to do: a list and its filters, adding and editing something, one settings screen. Usually one screen or one dialog | As that person would say it: *the booking list*, *adding a room* |
| Policy | A rule that holds whichever screen it is met on: the product's own state names, what a value may be, when something may be deleted, what a law or a contract requires | By what it rules: *booking states*, *cancellation* |

| When | Then |
|---|---|
| Two feature entries state the same rule | It moves into a policy entry. Both name it and neither restates it |
| An entry holds two things somebody sets out to do, or rules two things | It splits. **Length is never the reason**: one unit stays one entry however long |
| Two entries always change together and are reached together | They merge |
| Several entries name the product's own states | Those names are settled first, in a policy entry |

## The document

| Section | Holds |
|---|---|
| Writing principles | Three to five lines, the same in every spec of this team: what an entry is, that it says *what* and not *how*, how an open item is marked, where a changed decision is recorded |
| Overview | The rows below |
| Requirements | A heading per domain, and its entries under it |
| Linked tasks | The tasks that build this, as `publish.md` makes the list. Left empty where there are none |
| Design | The design file, and the page per domain. Links only: what a screen shows is in its entry |
| Change log | One line per change of a decision or an entry: date │ entry │ what changed │ who. Not wording |

**Overview**: One-line definition · Background (fact kept apart from supposition) · Core value · Goals and scope (what is out is named, in the reader's words) · User groups.

**User groups** are named by **role**, never by a team's name, with the same names in every document. Each is a table with these rows, and no others, so that groups can be compared:

| Row | Content |
|---|---|
| Account and access | How they sign in, and what they may do. If they never sign in, say so |
| Environment | Device, place, situation |
| Primary domains | The areas they use most |
| Key scenario | One or two core flows |
| Pain points | Only with evidence; otherwise TBD |
| Expectations | Only with evidence; otherwise TBD |
| Evidence | Links to the sources |
| TBD | What is open, with who settles it |

## The number and the anchor

An entry's heading is `{n}. {name}`, one level under its domain, and its sections one level under that. The line before the heading is `<a id="entry-{n}"></a>`, on a markdown or git target.

`n` is one more than the highest number in any of the product's files; the first is 1. **A number is never renumbered or reused**: a removed entry keeps its heading and anchor with "(removed)" and nothing else. A review cites an entry by its number, and a task links to `{path}#entry-{n}`. In an older spec whose entries have no numbers, number only the ones added.

## Its properties

A two-column table right under the heading: type, status and priority, with the words of `prd.properties.type`, `prd.properties.status` and `prd.properties.priority`, then who it is for and the link to its design. A new entry starts at the first status. A value the lists do not have goes into the settings first, not into one document. In Notion they are the row's own properties.

## A feature entry

`feature_sections`, in this order, and nothing else:

| Section | Holds | Budget |
|---|---|---|
| Background | Why it exists. Not how it was decided | `prd.limits.background` sentences |
| Core requirement | What it does as a whole | One sentence |
| Behaviour | A table: action │ given │ when │ then | One behaviour a row |
| States and cases | A table: case │ what the screen shows and does | One case a row |
| Rules and exceptions | At most two sentences to lead in, then a subheading per topic with an item │ rule table. A rule that branches gets the three pieces `voice.md` names. Under a table, at most one line `Evidence — {why, in a sentence} ({date}, {source})`. Last, what is open and fits no cell: item │ owner │ needed by | No other bullets or paragraphs. Past `prd.limits.rule_topics` topics, ask whether it is still one entry |
| References | One line per source: what, date, link. Then one line per decision in force: `{date} {occasion} ({who}) — {what it settled}`. A decision that is replaced is replaced here too | One line each |

In the behaviour table, **action** is what the person does or what happens, **given** is what has to be true first, **when** is what they enter or the moment it applies, **then** is what they see.

**The cases** are the rows of `cases`, all of them, in order: Normal, Empty, Loading, Error, No permission. `—` where one does not apply, and `Other` for what the list does not have. They are the shapes any screen can be in. The product's own states are not here: they are a policy entry. A case that is two screens is two rows with the same case name.

**Over budget**: cut repetition, then what `voice.md` says stays out. Never a decision. Still over: run the unit test above. Two units, propose the split; one unit, leave it whole and report it in a line.

## A policy entry

`policy_sections`: Background, Rules (as a feature's rules and exceptions), References.

**The terms table** (term │ meaning │ original-language term) is in one policy entry the others point to. A word in it means one thing everywhere.

## Extending

- Show an entry before and after. A new decision replaces the old line; the change log or the older revision holds the history
- An entry that was over budget before is not rebuilt to fit. Report it once
