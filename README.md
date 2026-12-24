<img src=".github/social-preview.png" alt="fig · pm — Claude Code skills for product work, not code work" width="100%">

# fig · pm — Claude Code skills for designers and PMs

[한국어](README.ko.md) · **English**

Most Claude Code plugins are aimed at the codebase. These two are aimed at the work beside it — the Figma file you draw in, and the spec you write next to it. One repository, installed separately.

| Plugin | What it does |
|---|---|
| **fig** | Everything around drawing a screen — the to-draw list before, the audit and sync after |
| **pm** | Write and verify product specs, then draft, file and reconcile the tasks |

**You do not write any code to use these.** You type `/fig:lint` the way you already type anything else to Claude, and it answers in words. A command to run or a settings file to edit turns up here and there — hand either to Claude rather than typing it yourself, and it does it and tells you what it found.

<sub>**New to Claude Code?** It is Anthropic's assistant, and it runs in a terminal, a desktop app, or your editor. Install it from [claude.com/claude-code](https://claude.com/claude-code) first — a *plugin* like these two adds commands to it, and a *marketplace* is where it downloads them from.</sub>

**Install** — in a terminal, or hand the line to Claude:

```
claude plugin marketplace add byjunyoung/claude-product-skills && claude plugin install fig@byjunyoung
```

Add `pm@byjunyoung` the same way if you write specs. The rest of the setup is in [Getting started](#getting-started).

Neither needs the other. Most of what follows is about `fig`; `pm` has [its own section](#pm--product-docs), and what changes when you run both is in [Where the two meet](#where-the-two-meet).

[What it solves](#what-it-solves) · [Who it's for](#who-its-for) · [Getting started](#getting-started) · [**fig**](#fig--the-design-file) · [**pm**](#pm--product-docs) · [Where the two meet](#where-the-two-meet) · [Configuration](#configuration) · [Troubleshooting](#troubleshooting) · [Where it fits](#where-it-fits) · [Design principles](#design-principles)

<details>
<summary>If any of the words below are new — ten of them, one line each</summary>

| Word | What it means here |
|---|---|
| **Claude Code** | Anthropic's assistant, running in a terminal, a desktop app or your editor. Everything here happens inside it |
| **plugin** | A bundle of commands you add to Claude Code. `fig` and `pm` are two of them |
| **marketplace** | Where Claude Code downloads plugins from. `byjunyoung` is this repository's |
| **skill / slash command** | One command, typed as `/fig:lint`. A skill is the instructions Claude follows when you type it |
| **settings file** | One text file holding your team's rules — how screens are named, how far apart they sit. `/fig:setup` writes your first one |
| **`null`** | A setting deliberately left empty. The check that needed it is skipped rather than guessed at |
| **token** | Two things here. An *access token* is a key you generate in a tool's own settings so a skill can talk to it directly — Figma and GitHub each have one. A *colour token* is a named colour a design system shares (a *variable* in Figma): `/fig:lint` checks hand-typed colours against them and `/fig:tokens` binds colours to them |
| **connection** | A tool linked to Claude — Notion, Slack, GitHub. A skill can only reach what is connected |
| **tracker** | Wherever engineering keeps its tickets — GitHub, Jira, Linear. `pm` files into it |
| **canonical page** | The Figma page that is the current truth, as opposed to the working copies beside it |

</details>

## What it solves

**In the design file.** It rarely breaks when one person owns it. It breaks when there are several people, hundreds of screens, and a few months of history. Four things recur.

- **Duplication residue** — duplicate a screen to make a new one and the original's settings come along. An unused display toggle stays on, rendering an empty slot with nothing in it. It's invisible at zoomed-out scale
- **Stale canonical page** — engineering has already shipped, but the canonical Figma page still shows the old screen. The next person plans against it
- **Broken arrows** — move a screen and its flow arrows don't follow. Redrawing by hand costs enough that people leave them
- **The screen nobody drew** — "what shows up in this case?" You find out that screen doesn't exist when engineering asks

None of the four is catchable by eye, and by the time you do catch one, engineering has already asked. `fig` measures for them instead.

**In the document beside it.** Two more, and they cost the same day twice.

- **The request nobody sorted** — it arrived across a thread, a call and a hallway. Nothing separates what was decided from what somebody assumed, so the spec starts on sand and the same questions come back a week later
- **Ambiguity that survives review** — the unit a decision is made in, what a filter acts on, how a "primary" item is chosen, what a state transition means. A spec reads fine with any of those blank, and each one returns as a question halfway through the build

`pm` writes the first into a context table where fact, assumption and undecided are labelled apart, and refuses to publish a spec that left the second unanswered.

---

## Who it's for

Designers, and whoever writes the spec next to them.

Teams where one file is edited by several people over a long time. It doesn't matter whether you're drawing new screens or revising old ones.

- Teams sharing a file that has grown to hundreds of screens
- Anyone who repeats the cycle of drawing a feature's screens and handing them to engineering
- Anyone who has to keep handed-off designs and the canonical Figma page in step
- Teams that have file conventions but no way to check whether they're followed

Here's where it attaches when you're drawing something new. The official plugins draw what's inside a screen; this bundle handles what comes before and after.

```
Before   Lay out the section skeleton, stub missing states as dashed placeholders — that stub list is your to-draw list
During   Catch settings that tagged along when you duplicated a screen to make a variant
After    Wire up transition arrows and state groups, then pass the audit before handing off
```

Where it isn't the right tool:

- A one-off job of a screen or two is faster by hand
- Building a component library from scratch belongs to the official `figma-generate-library`

---

## Getting started

The short version first, then what it needs, then each step in full.

### Your first five minutes

Follow whichever one you installed. With both, start at the top — what the two do together is in [Where the two meet](#where-the-two-meet).

**fig — the file you draw in**

```
1  Install                     two lines in a terminal, once per machine
2  /fig:setup <Figma file URL>  it reads how your file already names and spaces things,
                               and writes what it found into a settings file on your machine
3  /fig:lint                    the audit. It reads the page and reports back
4  Read the report              and decide what is worth fixing
```

**pm — the doc, and the tasks out of it**

```
1  Install                     two lines in a terminal
2  /pm:setup                    it starts local — folders for specs, tasks and a daily log,
                               and a settings file. A tracker attaches now or later
3  Paste one request            at the end of setup — a thread, an email, anything —
                               and it sorts that into a context table: fact, assumed, undecided
4  Read the table               the rows left empty are the interview you still owe someone
```

**Neither writes into your tools without asking.** `fig` writes nothing to Figma at all; `pm` writes to your doc tool or tracker, or leaves a draft in chat, only after a preview and an explicit go. What step 2 writes is local and shown first — one settings file, and for `pm`, the folders and README of its local start. One `pm` skill writes without a preview: `/pm:log` puts the day's file into your own log folder, because it is built to run with nobody watching. It runs only when called by name — by you, or a scheduler you set up — never on Claude's own initiative.

**With `fig` you find out at step 3 whether this is for you; with `pm`, at step 4.** The `fig` report names specific screens: this one sits outside its section, this arrow points at empty space, this duplicate kept a setting nobody wanted. If almost everything comes back flagged, that is not your file being a mess — it is the rules from step 2 being wrong, and [Troubleshooting](#troubleshooting) says which one to loosen. The `pm` table is the other way round: the empty cells are the result — each one is something nobody has decided, and together they tell you whether there is enough here to write a spec against.

**You never have to open the settings file yourself.** Tell Claude what to change in your own words — "stop checking screen names", "the gap between screens is 160, not 120" — and it edits the file for you.

The rest of this section has each step in full. From there, [**fig**](#fig--the-design-file) is the loop that runs around drawing one feature, and [**pm**](#pm--product-docs) takes a request through to a filed ticket.

### Prerequisites

| What | Why |
|---|---|
| **Claude Code** | These are Claude Code plugins |
| **The Figma MCP plugin** (`plugin:figma`) | Every `fig` skill reads and writes Figma through it. Confirm it answers before going further |
| **A Figma file** | `/fig:setup` infers conventions by measuring a file you already work in. An empty one, or a first one, takes the starter path instead — four rules proposed in plain words, then the first skeleton laid on a page |
| **`python3` with PyYAML, and `node`** | Config resolution runs on the host. `node` is for `fig`'s audit scripts, which are syntax-checked with `node --check`, and on the `pm` side only for the importer that brings in an existing Notion log |
| **A Figma personal access token** *(optional)* | A key you generate in Figma yourself (Settings → Security), which lets a skill ask Figma directly instead of going through the app. `/fig:handoff` and `/fig:sync` read a saved version back through the same API — handoff where `handoff.version` is on, sync where `sync.named_version` is set (scope `file_versions:read`) — and handoff reads each *Ready for dev* mark back where `handoff.ready_for_dev` is on (scope `file_content:read`). `/fig:design-qa` reads the design at the version a handover pinned through it (scope `file_content:read`), and without a token reads the live file and says so. With no token, `/fig:handoff` asks for the version's link to be pasted instead and never hands over unpinned; `/fig:sync`, which has no link to pin, reports that the version could not be confirmed |
| **The `gh` command** *(pm, where the tracker is GitHub)* | GitHub's own command-line tool, installed on your machine and logged in separately from Claude. The GitHub side runs on it, not on Claude's connection. Log in with the account that can see the tracker — a personal account looking at a company repository sees nothing — and give it board access once with `gh auth refresh -s read:project` |

`pm` needs none of the Figma side. If you only write specs, install it alone.

**You don't have to check any of this by hand.** Step 2 tests every row of this table on
your own machine and names whatever is missing.

### What each skill needs

Everything under `fig` runs on `plugin:figma`. These skills want something more.

| Skill | Also needs |
|---|---|
| `/fig:proto` `/fig:code` `/fig:design-qa` | **Claude in Chrome** — they drive a real browser |
| `/fig:handoff` `/fig:sync` | **Claude in Chrome** — optional, only to save a named version in Figma's web app, and for handoff to mark the sections Ready for dev where `handoff.ready_for_dev` is on (off by default); without it they hand the step back to you, with the name to use or the sections to mark |
| `/fig:prep` `/fig:draw` `/fig:handoff` `/fig:design-qa` | **Notion** — only where a config key points at a Notion page |
| `/fig:handoff` `/pm:setup` `/pm:task` | **GitHub** — only where `task_tracker.type` / `task.mirror.type` is `github`. Two logins are involved: Claude's connection, and the `gh` command the tracker is read through — `/pm:task` uses `gh` alone. The check covers both, and names the account `gh` is on |
| `/fig:handoff` | **Notion search, or GitHub issue search** — read-only, and only where no task page is passed to the run: handoff looks in the tracker `task_tracker.ref` names for the task, and lists what it found and asks, when it finds none or several; it uses the Notion/GitHub connection above |
| `/fig:design-qa` | **Write access to a folder** — only where `qa.report_dir` names one, to save the report there as a markdown file after your go. Left `null`, the report stays in the response and no report file is written |
| `/fig:design-qa` `/pm:task draft` | **A chat tool** — only where the request source is a thread. For `pm`, `sources.chat_type` names it; `/fig:design-qa` takes the tool from the link. Slack ships |
| `/pm:log` | **The tracker**, where the tasks are kept there alone — for GitHub that is the `gh` command, which a scheduled run has to be allowed to call. **A calendar and a chat tool** — both optional, named by `sources.calendar_type` and `sources.chat_type`; Google Calendar and Slack ship. Named as `none` they are skipped and the log says so. A scheduler on your own machine, if you want it unattended |
| `/pm:prd` | **Notion** — only where `prd.target` is `notion`. **Web search** — only where `prd.precedent.enabled` is true (the default), and only for a feature entry drafted for the first time. **A screen-reference connector** — optional, only for the services `prd.precedent.reference_sources` names. **Slack and Figma** — optional, only to read a thread or a design file among the material you hand it |
| `/pm:release-notes` | **Claude in Chrome** — it records the real screen. **A chat tool** — named by `sources.chat_type`, to read the release notice and leave the reply as a draft; Slack ships. **The tracker** that `task.mirror.type` names — or `task.record.type`, where there is no mirror — to read the tickets. **Notion** — only where `release.notes.target` is `notion`. **Figma** — optional, for menu names and for a still where a screen cannot be run safely |
| `/pm:qa` | **Claude in Chrome** — it checks each line on the running build, with every write the page would send blocked. **The tracker** that `task.mirror.type` names — or `task.record.type`, where there is no mirror — to read the ticket's QA lines, done conditions and comments, and, after you have reviewed the report and said go, to tick the lines that passed or leave the mark `qa.close` names. **Write access to a folder** — the report folder, `qa.report_dir` or one it asks for. **Background sessions** — optional: the `claude` command and messages between sessions, to open the session that takes the defects. Without them it gives you the text to paste into a new session yourself. **Claude's artifact tools** — optional, only when you ask for a link to the report; without them you send the file. **Notion** — only where the spec it reads is kept there |
| `/fig:draw` | **A screen-reference connector** — optional, only for the services `references.sources` names, and only when a new pattern has to be defined |
| `/fig:draw` `/fig:sketch` `/fig:design-qa` `/fig:handoff` | **pm** — optional. Installed alongside (0.38.0 or later), its PRD and its markdown task files are read and written. Without it, they still run, and say what they could not borrow |

The connection rows are conditional: point the config at `none` or at markdown and the skill still runs, it just writes somewhere else. The Claude in Chrome rows for `/fig:proto`, `/fig:code`, `/fig:design-qa`, `/pm:release-notes` and `/pm:qa` are not — those open a browser.

Notion, GitHub, markdown, Slack and Google Calendar come with support built in; the rows read the same for any other tool your settings name.

**Once a config names a tool, it stops being optional.** The same check reads the config: a tracker set to `github` makes GitHub required, `prd.target: notion` makes Notion required, and a later run that cannot reach one stops on its name instead of coming back thin. On a machine with no config yet nothing beyond the host can be required — the summary says so, and `/pm:setup` re-runs the check with the answers it has just been given.

**A skill cannot call a tool it was never given.** If a connection is missing, the skill does not fail loudly; it simply cannot reach it. That is the most common reason a first run looks like it did nothing.

**The built-in support is for the claude.ai connections** — Notion, Slack and GitHub as claude.ai connects them. A tool this plugin has never seen — Linear, Jira, Confluence, Teams, a Notion behind your own server — is not a dead end: name it in your settings and `/pm:setup` writes the support for it from the tools actually connected on your machine, into `pm-adapters/` next to your settings, marking what it could not verify. What that support has to cover is written down in [`trackers/README.md`](plugins/pm/_common/trackers/README.md) and [`sources/README.md`](plugins/pm/_common/sources/README.md) — for whoever wants to read or edit one.

### 1. Install

```bash
claude plugin marketplace add byjunyoung/claude-product-skills
claude plugin install fig@byjunyoung
claude plugin install pm@byjunyoung      # only if you write specs
```

`claude plugin list` should now show `fig@byjunyoung`. Updating later takes both halves — the catalogue, then the copy you have installed, which stays pinned to its version until you say so:

```bash
claude plugin marketplace update byjunyoung
claude plugin update fig        # and pm, if it is installed. restart to apply
```

### 2. Point it at your work

Which entry point you take depends on what you installed. Each one **begins by checking this
machine** — `python3` and PyYAML, `node`, and which connections actually answer — and stops
there if something required is absent, rather than running on and coming back thin.

| You installed | Run | What it reads |
|---|---|---|
| `fig` | `/fig:setup <your figma file URL>` | how your file already names frames, spaces sections and draws arrows |
| `pm` | `/pm:setup` | where your specs and tasks live — local files by default — and a tracker's schema where you name one |
| `fig`, and you will use `/fig:deck` | nothing to run first — `/fig:deck` measures it on first use | your team's slide template |

**What the first run is like.** Each setup opens by saying what it will produce and how long it
takes, shows its steps, and names each one as it begins — read-only until it writes, and what
it writes you see first: one settings file, plus, for `pm`'s local start, a few folders and a
README. Questions come in your words, with options and a recommendation, and "leave it blank"
is always one of them: a blank is `null`, written with the question beside it for whoever can
answer — or, where the plugin's own default already answers it, the line left out. It ends on
a first result rather than a file — `pm` drafts a context table from one message you paste,
`fig` audits one page — and names the commands to run next.

**fig.** Nothing is written to Figma — this step only reads. It counts how the file already
names frames, spaces sections, and styles arrows, takes the dominant value as the convention,
and **leaves anything it can't settle as `null` rather than guessing.** A thin sample or a split
vote produces a `null`, and it asks you about those rather than filling them in.

Then it asks what no file can show: the screen width, where the PRD is, and where the handover
line goes. With `pm` installed alongside and keeping its files locally, as it does by default,
leaving those last two blank is the answer that uses `pm`'s — a blank leaves the line out of the
file, while a written `null` for the PRD would say there is none. The draft holds what it
observed and what you answered, nothing else; every other setting stays with the plugin's
defaults, so a later change to one still reaches you.

With nothing to observe — a first file, a team with no conventions yet — it proposes a starter
set instead: four rules in plain words, three questions, a config that says on every line that
it was chosen rather than measured, and then the first section and placeholders laid on a page
with `/fig:prep`, so the rules are visible on the canvas before anything is drawn.

The draft lands in `~/.claude/figma-conventions.yaml`, which survives uninstalling and
reinstalling the plugin. Pass `out: ./figma-conventions.yaml` instead for a project-local one.

Read the line comments before you accept it. They carry the evidence — `24/69 (35%)` means the
value turned up in 24 of 69 observations, which is why that one came back `null`.

**pm.** Starts local. It asks where your specs, tasks, chat and calendar live, and local files
are the recommended answer: it lays out one markdown repository — specs, tasks, a daily log, and
a README saying what lives where — that needs no other tool, with git as the audit trail. The
settings file goes into that repository as `pm-conventions.yaml` (pass `out` to put it
elsewhere), and it holds only what you answered. A setting nobody asked about stays out of the
file, so the plugin's own defaults keep applying, later changes to them included. From then on,
run the skills in Claude Code opened in that repository — the settings file is read only there.

Then a tracker, only where you named one. It reads the schemas of your doc tool and your
tracker, and asks only what no schema answers. Property names, select options, labels, board
field ids and user mappings are read from the live schema rather than guessed at. Before it
writes, it asks what filing and reconciling tasks will need — which ticket carries the done
conditions, whether progress is counted from them — so the next command does not stop on a
question nobody was asked. A tracker that arrives later attaches the same way: run `/pm:setup`
again and name it.

Where the doc tool and the tracker are reachable from different machines — the doc tool from
home, the tracker only on the office account — run it with `side: record` on one and
`side: mirror` on the other; each writes only its half of the same file. **Anything you cannot
answer is `null`**, and the file keeps the question beside it as a comment for whoever can.

And a tool it has never seen — Linear, Jira, Teams — is not a dead end: name it in your
settings and it writes the support from what is connected. What it could not try out is marked
unverified, and the mark comes off the first time a `/pm:task` run makes that call work; a marked
write that fails stops the run and names the call.

**deck.** On first use, `/fig:deck` measures your team's slide template into `./deck-assets` — a folder in the
project you run it from, the default of `deck.assets_dir`. Run it from another folder and it measures again there;
a team sharing one template across projects can point `deck.assets_dir` at a shared folder, such as `~/.claude/deck-assets`.
The plugin ships no template values at all, because deck backgrounds carry company wordmarks
and can't be distributed. It runs the first time you use `/fig:deck`, and again whenever you tell it the template was revised.

### 3. Judge the first audit (fig)

`/fig:setup` finishes by running `/fig:lint` for you. **Read the result by its false-positive rate, not its violation count.**

If nearly every frame is flagged, the config is wrong and the file is fine — go loosen whichever pattern is doing the flagging, or set it to `null` to switch that check off. A handful of violations that you recognise as real means it's calibrated.

That's setup done. [**fig**](#fig--the-design-file) covers the loop from here.

---

## fig — the design file

`fig` is for a Figma file several people share. Three rhythms: the cycle of drawing and handing off one feature, the per-release pass that keeps the canonical page current, and a health check you can run any time.

### The cycle — drawing one feature through handoff

```
/fig:setup    First time in a file, observe its conventions and draft a config
/fig:prep     Lay out the section skeleton, stub missing states as placeholders
/fig:sketch   Agree the direction in text first — when a screen looks or behaves differently
/fig:draw     Fill each stub — following your file's own pattern, cloned from canonical
/fig:arrows   Wire transition arrows and state groups
/fig:lint     Audit structure, flow, components, and colour tokens in one pass — the whole page, or one section you name
/fig:handoff  Gate the passing sections, hand over the links, leave one line in the task
```

`prep` comes first because it builds the to-draw list. A list screen needs an empty state; a form needs a validation-failure state. Stub those as dashed placeholders and the gaps become visible. The point is that they surface before engineering asks.

<img src=".github/prep-stubs.png" alt="Three finished screens above five dashed placeholder frames, each named for the state it stands for" width="100%">

Where a screen is about to look or behave differently, `sketch` comes before any of that. It agrees the direction in the conversation — the decisions one at a time, then a rough text wireframe of each state and a tree of which follows which — and writes nothing, to Figma or anywhere else: once agreed, each part already has a home in the spec, the stubs and the arrows. It is just as useful with no drawing planned, to settle a direction before a spec gets written.

`draw` fills them in, but not in isolation — it clones the screen the stub belongs to, so what lands is the actual final screen, not a component floating on its own. It reuses whatever the design system already has for that state before inventing anything, and where one fact is genuinely still undecided, it draws the rest for real and pins the open question as an annotation on the one node it affects, rather than leaving the whole frame blank. Its copy comes from the PRD (a markdown file, a Notion page, or `pm`'s own where `pm` is installed), the running system or the file's own precedent — never from what sounds plausible.

Before it draws anything, though, it asks a question that is easy to skip: **how does this file build this kind of thing already?** Inconsistency is rarely carelessness — draw an alert row today and another one a fortnight from now and both will be defensible, but they will not be the same, because nothing in the file said how that row is arranged here. A design system holds the parts; what it does not hold is the arrangement. So `draw` looks for that rule on a page of its own — a **pattern page**, alongside the one holding your repeated states — and where a rule exists it follows it, where two screens already agree it writes the rule down, and where nothing answers it stops and has you decide, because that decision binds every screen after this one rather than just this one.

`lint` is the gate you have to pass. It never writes to the file, so running it repeatedly is safe.

### Per release — bringing the canonical page current

```
/fig:sync     Full audit of what made it into canonical → apply → archive
```

Working copies and the canonical page use identical screen names, so a name alone cannot say whether a change made it across. The audit pairs each working screen with the canonical one of the same name and judges on three signals together: the text inside the pair, the screen's height, and its component links. Text only the working screen has, missing from canonical, means the change did not make it. Text only canonical has may be later work that landed there since, so it is marked for checking rather than counted as missing, and applying never removes it without asking. A change none of the three can see — a colour that leaves the height and the components as they were — goes undetected, and the report says so. A working screen whose name fails the file's own frame rule (`naming.frame_pattern`) is asked about rather than guessed at; `/fig:prep` normalises names first. With no rule set (`null` — deliberately left empty), screens pair by exact name.

When the structure matches, it edits values rather than replacing the whole screen. Node ids survive, so deep links from specs and tickets keep working.

### Any time — a file health check

```
/fig:lint     Structure, flow, component and colour-token audit (zero writes)
/fig:tokens   Bind the colours lint flags to design system tokens (after a go)
```

`lint` never touches the file. Run it when you inherit a file someone else has been in, or when you reopen something old, and you'll know where it stands. `tokens` is the repair for the colours it flags: it writes, so it first shows which token each colour maps to and what that changes, and binds only after your go.

### Two side branches

```
/fig:proto      Before engineering starts, rebuild the design as a single HTML page that really accepts input and saves
/fig:code       Apply the design to a frontend repo
/fig:design-qa  Check a shipped screen came out as designed, and report each difference
/fig:deck       Turn a document into a deck (measures the template on first use)
```

`proto` isn't a click-through demo. Enter a value, save it, and it shows up in the list. Clicking through surfaces ordering problems that a static design hides.

`deck` moves one source document into a presentation flow and builds a Figma Slides deck. It uses the team template's coordinates, colors and type as-is — when a content shape isn't in the catalog it never invents a layout, it fits the nearest archetype by trimming content or splitting the slide. `/fig:deck` measures those values into local assets on first use (a new mirror file in Figma, which it names at the end so you can delete it, and a go before each Figma write), and they stay out of the published plugin since template backgrounds carry company wordmarks.

`design-qa` checks that what shipped came out as designed — what sits where, the words, each state, each width — against the design and the spec's screen rules. Whether the work does what its ticket accepted it for is a different question, and `/pm:qa`'s. `draw` and `sketch` take a document passed to the run; `design-qa` takes none and starts at `qa.baseline.prd`; left unset, that means `pm`'s PRD where `pm` is installed. The rule is that a finding reads "this breaks rule X in document Y", never "this looks off" — anything without a baseline is filed as needs-checking rather than a defect. It judges against the design at the version the last handover pinned, reading the last hand-over line from the record `qa.baseline.tasks` names or, left unset, from `pm`'s task file where `/fig:handoff` wrote it; where there is no pin, no hand-over line or no token, it reads the file as it stands now, and the report says which. Past decisions come from `qa.baseline.tasks` (a tracker as a type and a reference, `null` to skip). The report goes to the response, and also to a markdown file in `qa.report_dir` after a preview and a "go" — `null`, the default, writes no report file.

<img src=".github/qa-report.png" alt="Two findings side by side: a defect citing the spec row it breaks, and an observation with no baseline filed as a question" width="100%">

`code` separates what the design owns (numbers, colors, copy, states) from what the code owns (file structure, naming, state management), so neither overwrites the other.

### What it looks like

<img src=".github/arrows-before-after.png" alt="Before and after running /fig:arrows on a section: the same four screens gain a labelled transition arrow and dashed state links" width="100%">

### The whole flow

```mermaid
flowchart TD
    setup["fig:setup<br/>observe → config"]
    prep["fig:prep<br/>section skeleton · missing screens"]
    sketch["fig:sketch<br/>text wireframe of each state · writes nothing"]
    draw["fig:draw<br/>pattern → clone canonical → fill each stub"]
    arrows["fig:arrows<br/>flow arrows · state groups"]
    tokens["fig:tokens<br/>bind colours to tokens"]
    lint{"fig:lint<br/>audit gate · zero writes"}
    proto["fig:proto<br/>working prototype"]
    handoff["Handoff"]
    code["fig:code<br/>apply to frontend"]
    sync["fig:sync<br/>canonical page after release"]
    qa["fig:design-qa<br/>compare the build with the design"]

    setup --> prep --> sketch --> draw --> arrows --> lint
    lint -- violations --> prep
    lint -- unbound colours --> tokens --> lint
    lint -- pass --> proto
    lint -- pass --> handoff
    handoff --> code
    handoff --> qa
    handoff -. after release .-> sync
    sync --> lint
```

### The skills

| Command | What it does |
|---|---|
| `/fig:setup` | Observe a file's conventions and draft a config · ask what the file cannot show — the screen width, where the PRD is, where the handover line goes |
| `/fig:read` | Collect the page and screen inventory |
| `/fig:prep` | Normalize names · place into sections · stub missing screens |
| `/fig:sketch` | Agree the direction before anything is drawn — one decision at a time, a rough text wireframe of each state, a transition tree. Writes nothing |
| `/fig:draw` | Draw a screen or fill a stub — after `/fig:sketch` where the screen changes, following the file's own pattern, cloned from its nearest canonical screen, with copy from the PRD |
| `/fig:arrows` | Create and re-sync flow arrows |
| `/fig:lint` | Read-only audit gate (zero writes) |
| `/fig:handoff` | Pick from the lint-passed sections · pin the version · hand over the links · one line in the task — `pm`'s markdown task file, a Notion page or a GitHub issue — or printed where there is none · last, mark them Ready for dev where `handoff.ready_for_dev` is on (off by default) |
| `/fig:tokens` | Bind the colours `/fig:lint` flags to design system tokens — the mapping shown first, binding after a go |
| `/fig:sync` | Full canonical-page audit → apply → archive |
| `/fig:proto` | Working single-file HTML prototype |
| `/fig:code` | Apply the design to a frontend repo |
| `/fig:design-qa` | Check a shipped screen against the design at the version the handover pinned and the PRD's screen rules (a markdown file, a Notion page, or `pm`'s) — layout, copy, states, widths — and report each difference with screenshots |
| `/fig:deck` | Turn a source document into a Figma Slides deck |

`/fig:diff` → (removed — Dev Mode's *Compare changes* shows what changed, on a Dev Mode seat and between a frame and its own version history rather than two separate frames; no written AS-IS/TO-BE record)

`/fig:deck-setup` → `/fig:deck` (measuring the slide template is now its first step)

`/fig:qa` → `/fig:design-qa` (it keeps the design half; checking the work against its ticket — QA lines, done conditions, the completion report — moved to `/pm:qa`)

### What `/fig:lint` looks at

| Area | What it catches |
|---|---|
| Structure | Screens outside any section · screens past section bounds · overlapping screens · naming violations · section number vs. placement mismatch · a screen whose colours resolve in a light/dark mode nobody set · a control cut off by its own container or hanging off the screen |
| Inside a screen | A child no longer where its auto-layout spacing puts it · a one-line row stretched down a stack · a bordered part doubling the border of the box it fills · and, once you name your field and floating components, fields stacked with no space · a label riding beside a shorter control · a part laid over a dialog instead of using the dialog's own |
| Flow | Arrows cutting through unrelated screens · arrowheads pointing at empty space · screens on no flow at all · labels covering an arrowhead or another line · a dashed state link that leans sideways instead of running straight down |
| Components | Variants stacked on top of one another inside a set · a component buried under the one placed beside it · settings that tagged along in a duplicate, leaving an empty slot rendered |
| Colour tokens | A colour typed in by hand where the design system already has a token for it |

<img src=".github/lint-catches.png" alt="A tidy-looking section with three numbered violations marked: an arrow crossing an unrelated screen, an arrowhead in empty space, and a screen on no flow" width="100%">

Arrowhead direction isn't catchable by distance alone. An arrow can sit 12px away and still point into empty space if its last segment runs parallel to the target edge. So the audit checks perpendicularity separately. The start of an arrow is held to the same standard: it is measured to the frame's edge itself, so a start point floating out in empty space no longer passes for being "on" the edge.

Sections nested inside other sections are read too — frames and arrows in a sub-section go through the same checks as the rest. Only the section-name checks (numbering and pattern) look at top-level sections alone.

Name a section (its link or its name) and the audit reads that section and whatever is nested in it, nothing else; a link to a screen inside a section reads the section holding it. A section that overlaps its neighbour is still reported, since the overlap is about both; checks that only make sense across the whole page — which screens belong to a section, and in what order — are skipped, and the report says so. A name that matches no section, or several, is asked about rather than guessed; a link to a section that is not on the page is a blocking finding, and a section listed in `pages.exclude_sections` is left out with a note.

Some findings are the design: a carousel's next slide parked past the screen's edge, a map image cropped by its card. Nothing on the layer tells those from an accident, so the check stays as it is — instead, tell lint the finding is intended. It shows you the entry, and after your go records an exception for that one layer, with your reason, in the file's config (`files.<fileKey>.lint.exceptions`). From then on lint lists it as excepted instead of counting it, and `/fig:handoff` passes the reason on to engineering. It matches that check on that layer only: a clone, or a new cut on the same screen, is judged afresh.

The component audit works without any written convention. It derives the usage distribution from how other screens in the same file use that component, and compares against it.

The inside-a-screen checks catch what a rebuilt screen leaves behind. Move a screen from one design system's parts to another's and every frame can still sit where it should, while inside it the fields touch — a field that kept its spacing as a margin in code has none of its own in the file — a list row fills a box it was never meant to, and a button is laid over a dialog that has its own. Each screen looks fine at the zoom it is reviewed at. Three of the checks are geometry and run on any file; the other three need to know which of your components are form fields and which are meant to float (`layout_audit.field_pattern`, `layout_audit.overlay_pattern`), and are skipped until you say. All six are warnings: they hold up `/fig:draw`, which clones screens and so carries their insides, but not `/fig:prep` or `/fig:arrows`, which never draw what a screen holds.

The two overlap checks read coordinates alone, so they run on a file with no config at all — and they run on a component page, which the frame-overlap check above never looked at. A set with no auto-layout drops each new variant on the last one's coordinates: the top variant draws fine and the rest are simply not visible, which is why review keeps letting it through.

The mode check catches a duplicated screen that looked right only because of where it used to sit. A colour tied to a token with several modes (light and dark, say) renders in whatever mode the screen, any section it sits in, or its page names, and in the token's default where none does. Move a screen off a page that set light onto one that sets nothing, and it comes back dark, with nothing on the node looking wrong. So any screen using such a token has to name its mode somewhere above it, even when the default is what it wants.

The colour-token check looks for a colour typed in by hand where a design-system token — a named colour the system shares, a *variable* in Figma — would have done. A colour applied through a style counts as on the system, the same as one bound to a token. One that matches a token exactly, opacity included — a token meant for that property, one a designer could pick there — holds its section back from handoff: engineering copies the hex, and the screen stops following the theme. One that is only close to a token, or near none, goes along as a warning, because snapping it changes the colour and that is a designer's call. So does an exact match whose only token is meant for something else (a text-only colour on a rectangle's fill): the check offers the nearest token meant for that place if one is close, and otherwise says no token can be used there — then the fix is the token's settings, not the screen. The tokens it knows are the ones this file already uses plus its own; a library token nobody in the file has used yet cannot be seen from a script. A file with no colour tokens at all skips the check and says so, rather than flagging every fill. Something loose on the canvas, outside every section, only ever gets a warning, since handoff works section by section. Colours inside a component instance belong to the component and are checked on the page where it is made: the report counts them and points there — to the page in this file that holds the component, or, for a library component, to the library that publishes it. Arrows, labels, placeholders and sections are left out. Binding them is `/fig:tokens`.

---

## pm — product docs

A separate plugin covering the document and the work that comes out of it.

| | |
|---|---|
| `/pm:setup` | Lay out a local start, then read a tracker's schema when one attaches, ids included |
| `/pm:prd` | Write a requirements doc against a format, in language its readers can act on |
| `/pm:task` | Three modes. `draft` turns a request thread into a task with its context table — a markdown file by default; `publish` files that task as a ticket in the engineering tracker, once one is attached; `sync` reconciles the planning list against that tracker. Where the tasks are kept in the tracker alone, `draft` files the ticket and `sync` checks the tracker against its own rules |
| `/pm:qa` | Check finished work on a dev or staging server against its ticket's QA lines and done conditions, with you, one line at a time and one parent at a time, with evidence for every line; what only someone else can set up asked for rather than skipped; defects handed to a separate session that files them; a completion report; the ticket ticked and signed off only after you review it |
| `/pm:release-notes` | Turn engineering's release notice into notes the people who run the product can act on, with a recording of each changed screen |
| `/pm:log` | Record a day's work as a file, from your task records — or from the tracker, where the tasks are kept there alone — run by name, by you or a scheduler |
| `/pm:log-review` | Turn a period of those files into accomplishment statements |

The three task skills are now modes of one skill, so the old names map as `/pm:task-draft → /pm:task draft`, `/pm:task-publish → /pm:task publish` and `/pm:task-sync → /pm:task sync`.

`/pm:review` → (removed — withdrawn in 0.50.0, with no successor)

### The cycle — a request through to a filed ticket

```
/pm:setup          First time, lay out the local start; attach a tracker when there is one
/pm:task draft     Sort a request thread into the task's context rows
/pm:prd            Write the entries the work will be built and judged against
/pm:task publish   File it as a ticket, once a tracker is attached and the scope has settled
/pm:task sync      Every so often, reconcile the whole list against the tracker
```

`/pm:task draft` comes before `/pm:prd` because the context table is what tells you whether there is enough here to write a spec at all. The rows that stay empty are the interview you still owe someone.

<img src=".github/context-table.png" alt="A request thread on the left, sorted into named context rows on the right, with fact, assumed and TBD labelled apart" width="100%">

`/pm:task publish` takes one task and `/pm:task sync` takes the list, because the two fail differently. One task fails by being filed wrong. A list fails by drifting — unfiled, duplicated, wrong parent, resurrected, naming a release the tracker has since moved it out of, still saying a task is a quarter done when every box on it has been ticked, or sitting in a status with a field that status calls for left blank. Diagnosing drift means reading both sides first, which is why `sync` shows you the diagnosis and waits rather than writing.

Where your task list carries how far along something is and when it started, those move with the tick that changed them: `publish` writes them in the same approval as the edit, and `sync` counts them from the checklist rather than estimating. A progress figure nobody moved is the kind of drift that surfaces in a status meeting instead of in a diff, so neither skill invents one — with those properties unnamed in the config, the check is simply off.

The release a task is tied to moves the same way, in one direction only. The tracker's milestone is the answer; a version column on your list, named in `task.properties.version`, is a copy both skills keep current rather than a second place to decide it.

**A ticket carries what counts as done.** Two sections decide it — the done conditions and the QA checklist — and they start life in the ticket rather than as a copy of the record: the record answers why the work is happening, the ticket answers what finishes it, and the boxes are ticked where engineering works. `/pm:task publish` drafts both from the spec entry and the design before it asks anything, and it drafts them as a coverage pass — every row of the behaviour table, every state and case, every rule and exception either produces a condition or is named in the preview as skipped, so a thin draft is visible instead of silent. Before the preview, the draft is read the way engineering will read it — two lines that cannot both come out true, something started with nothing saying when it stops, a stage of the work standing in for a requirement, a verdict left to another ticket — and what the spec left open for engineering travels onto the ticket, under `contract.sections.open` where that is set, rather than staying in a document engineering may not open. An agent that did not draft the contract then reads it against the spec entries for what never became a line. A type with its own fields or save rule gets its own step, through to the saved result, and something hidden or blocked for now is written as the behaviour it returns to, never as it stands. `task.contract.level` says which ticket carries them, the task or the parent it hangs under; put them where review happens, because a condition and the step confirming it, split across two tickets, cannot be checked against each other. To write them as a run of their own — at the parent, say, once its tasks are known — `/pm:task publish <record> --contract` writes only the contract's own sections and files nothing else. A contract that outgrows a glance is grouped by scenario — the same groups, in the same order, in both sections — because eighty lines in one list get read as a first screenful and a scroll to the end; past `contract.split_offer_at` groups the preview also offers to split the parent into one per scenario. A ticket filed before its requirement exists says so in that section rather than looking finished.

**And a ticket is written for the people who will act on it.** Most of who opens one does not read the system it is built on — whoever draws the screens, whoever decides what is in this release, whoever answers for it once it ships. So the title names the outcome rather than the internals' own word for it, and a clause number or a spec path sits under the notes heading instead of inside the condition it explains. Where the record's title is the one written in that vocabulary, the preview offers a plainer one beside it rather than renaming anything quietly. Plain is not licence to write a sentence, though: a title is a noun phrase naming the work, in the grammar the list's other rows already use and in the written, official register even where those rows are not — a symptom stated as a sentence is what a defect is called. `/pm:task sync` reports the same drift across a list and stops there: rewording sentences other people wrote, on one approval, is the edit neither skill makes.

**The task side assumes nothing about your tracker.** Out of the box there is none: a task is a markdown file under `./tasks`, and `/pm:task publish` and `/pm:task sync` say the tasks are kept as records only and stop, naming `task.mirror` as the setting that attaches a tracker. A team that plans and builds in one place sets `task.mirror.type: none` and gets the same answer — the right one, not an error. Where that one place is the tracker itself — the ticket is the task, and no second list is kept — it is written the other way round, `task.record.type: none` with the tracker as the mirror: `/pm:task draft` sorts the request and files the ticket into the sections the tracker's template already has, `/pm:task publish` updates it and writes its contract, `/pm:task sync` checks the tracker against its own rules — a task with no parent where one is required, a milestone on the wrong level, a field its column calls for left blank — and `/pm:log` reads the day from what people did on their tickets. A parent these skills create is named for the work it covers and starts under the milestone `task.hierarchy.backlog_milestone` names, because which release it goes into is not the filer's call. A team that plans in one tool and builds in another names both, and matching runs on one property holding the ticket's url — for a markdown task, the `ticket` line its file already carries. A back-link in the ticket body is never trusted for matching: it can point at a source that was already discarded, and that is how duplicates and resurrected tickets happen.

**Your tracker's own conventions outrank this config, so they are read rather than copied.** Where `task.policy.doc` names the rules a tracker is run by, and `task.template` names the ticket skeleton everyone else files on, both are read at run time and both win. A ticket then comes out shaped like its neighbours — the template's headings, in the template's order, carrying the labels the rules require — rather than shaped like whatever the config last remembered. Copying either one into config is how a config goes quietly stale: a section gets renamed, a rule changes at a meeting the file was not in, and nothing tells the file. Where a configured section name is no longer in the template, the run names both and stops, instead of writing a second section beside the first — two sections holding the same thing is the failure nobody spots. Tickets already filed are not rewritten behind your back — the contract writer leaves every section it does not own byte for byte — but they are not stranded either. `/pm:task publish` offers to bring one back to the template, moving whole blocks rather than re-drafting them and asking where every orphaned piece of content should go, under its own preview and its own "go" — and `/pm:task publish <record> --template` does only that, on the ticket the record already links to. `/pm:task sync` surveys the rest and reports, naming that command for each ticket it finds off template; the same edit across a whole list, on one approval, is the one thing neither skill will do.

**It doesn't care where the doc lives.** The structure is the same everywhere; `prd.target` only changes how it's published.

```
markdown   local files. the default — no other tooling required
git        writes markdown, then branch and PR
notion     Notion pages. copies the prd.notion template, or creates under prd.notion.parent
```

Seven things it holds to.

**No leftover vagueness.** The unit a decision is made in, what a filter or sort acts on, how a "primary" item is chosen, what a state transition means — a feature doesn't hold together without these, so they get concrete values. If any field could have been settled from the material and was left as TBD, verification fails. A hedge — *for now*, *enough*, *about* — is the same blank written as a word, and fails the same way.

**A product doc is not an engineering doc.** Anything in `forbidden_terms` appearing in the body is rejected. It writes *what* is required and leaves *how* to engineering or to a TBD.

**It writes for whoever reads the spec, not for whoever builds the thing.** That term list reads names, and a sentence carrying none of them can still describe a machine — *the view switches depending on whether an active job exists* passes every string check there is and tells a designer nothing. So the sentences get read separately, against one question: does this say what a person sees, or what the system decided? A number arrives with its meaning beside it, a table cell says what happens instead of naming it and holds one piece of information, and a word the reader may not have is explained where it first appears. A concept the field already has a standard name for is called by that name and defined once in a terms table; a rule that branches gets a situation-against-outcome table, a flowchart and a worked timeline rather than paragraphs; and the register is written, not spoken. None of which is allowed to change the document — values, decisions and structure stay exactly where they were, and only the wording moves.

**Every entry has a unit, a shape and a budget.** Before anything is written it decides what the entries are: a feature is one thing a person sets out to do, a policy is a rule that holds whichever screen it is met on, and a rule two features share lives once, in the policy they both name. Each section then holds one kind of thing at a set size — a background of a few sentences with no history of how a decision was reached, a core requirement in one sentence, rules as one table per topic with a single line under it saying why, references one line per source or decision and only the decisions in force. A fact appears once in an entry's body; one that runs over is cut by what its reader would not act on — never by dropping a decision — and is split only where it turns out to hold two units; a long entry that is one unit stays whole. An entry that was already over its budget is not rebuilt when somebody extends it: the overrun is reported, and the change touches only what was asked.

**A document with no blank left in it can still be wrong.** So the finished entries are read against each other, and then against the thing they describe: two that contradict, a condition with two branches and one outcome, a case row holding two conditions in one cell, a threshold nobody can count, a rule written only in the direction where something is switched on, a state with a way in and no way out, something hidden that another entry still needed to finish its job. Roles and the product's own state names come first, because two entries that look like they disagree are as often one thing under two names — which the entry holding that vocabulary settles and guessing does not. Last, an entry saying *this is how it works today* is read against what actually ships. Whatever turns up is quoted from both sides with the fact that would settle it, and nothing is reconciled toward the code: a build drifts from an approved decision as easily as a document drifts from a build. And a change to a product people already use is read backward too, to what was there before it — the records, accounts and locations that exist on the day it ships, and what each of them shows. An entry that is new, or whose behaviour changed, is then read by two agents that did not write it.

**It asks what engineering will ask, before the handover.** Engineering reads a spec once more from the system's side when it starts to build, and the questions that read raises — a value the screen shows that the system does not know, where a setting is kept, a category the system draws differently, an outside service or two actions at once — mostly have answers that change what a person sees. So they are asked of each new entry while it is still cheap to change, answered from the code where the material has it. An answer somebody would see goes into the entry in the reader's words; an unknown that decides whether the entry can be built becomes a one-line open item owned by engineering, which the ticket carries; an answer nobody sees stays out. It prepares engineering's review rather than replacing it.

**It stops before writing.** Verification is read-only, publishing happens only after a preview and an explicit go, and even then in stages — skeleton, then user groups, then feature entries.

### Before a release — checking the work is finished

A ticket's QA lines and done conditions are the contract the work was accepted on, so they are what says it is finished — not its tasks being closed, and not somebody having had a look. `/pm:qa` reads them from the ticket `task.contract` names, along with its children and its comments, and ties each requirement to the tasks that built it and the lines that check it; whatever it cannot tie is reported as a gap rather than guessed. Before it clicks anything it reads where the tracker says the parent is — its board column, or its status — and, where `qa.ready_stages` lists the stages that mean waiting for QA or in it, leaves out a parent that is still being built and says why; left `null`, the stage is shown and nothing is left out on it. Then it sorts the lines — run now, needs a person, needs a request, after a wait, round two, overtaken by a later decision — and shows you that plan.

The round is run with you, not ahead of you: each line is announced, checked and shown with its verdict and evidence as it goes, and where several parents were named, one parent's report is yours to answer before the next parent starts. A line that needs something only someone else can produce — a record made on the server, a value changed there, a setting switched on — is asked for while its parent is being checked, in a request you see before it goes anywhere, and ends as *not verified* only when that request went unanswered.

Each line is checked on the server in a browser window you can watch, with every write the page would send blocked, and each gets its evidence whatever its verdict: a recording where something is done, a picture where something is only looked at, the measured value drawn onto the screen where something is measured. The completion report is one HTML page with the same sections every time, and one file: the evidence is written into it, so it opens wherever it lands. To pass it on, you send that file yourself. It has the same sections — summary, what was checked and why, done conditions against results, scope, method, a table tracing each requirement to its line, result and evidence, defects, deviations and residual risk, sign-off. It is written as a document, not as the notes taken during the round: in the trace table each line shows what was done as numbered steps, what was seen as one bullet per observation, and anything else — the build, what was put back — as notes under them, and each piece of evidence sits over a caption saying what it shows and whether it is a recording or a capture. Only after you have read it does anything go back to the tracker: ticking the lines that passed, and the one mark your team uses to say QA is done, each where `qa.close` switches it on, in one preview and after a go.

A defect does not stop the round. `/pm:qa` neither files nor fixes one: it writes down how to reproduce it, what was expected and what happened, and hands that to a separate Claude session — one for the whole round, named in the plan before anything starts, so you can say no to it. That session defines the ticket with `/pm:task`, asks you there before filing it, and fixes it only if you say the fix is yours to make. When a fix reaches the server, the round runs that line again itself before the verdict changes, and the report keeps both. Something that may not be a defect is asked of you first.

How a check is run, judged and evidenced is written once, in `_common/verification.md`, and `/fig:design-qa` follows the same file.

### After a release — telling the people who run it

Engineering's release notice lists tickets. The people who run the product read it and still cannot say what changes on their screens, or whether a customer has to hear about it before it lands. `/pm:release-notes` takes that notice and writes, per feature, the change as a sentence, a short recording of the real screen, where it is, who it reaches, and what they have to do — one of three actions, "nothing" included, never left blank.

The notes go to a markdown file by default, or into a release-notes table on the product's spec page where `release.notes.target` is `notion`. The notice's thread gets a short reply linking to them, saved as a draft for you to send. Each feature is read ticket first, then spec, then design, so the menu names match the screen. The recording runs in a browser with every write request blocked, so it changes no data. The notes and the reply each go through their own preview and go.

### The log side — what you actually did

Two of the skills are not about the spec. They keep a record of your own work, read from the same task records — the `./tasks` files by default, or the tracker your settings name.

```
every workday   /pm:log          one file a day — facts, quotes, evidence. called by name
now and then    /pm:log-review   a period of those files → accomplishment statements
```

**The log is on from the start, and nothing runs until `/pm:log` is called by name** — by you, or by a scheduler you set up; Claude never starts it on its own. It is built to run with nobody watching, so it writes the day's file into your own log folder without a preview, and only reads everything else. `log.enabled: false` turns it off.

They are split on purpose. The daily run records only what happened and never rates it; the review asks you the three things a file cannot know — your role, what the result can be measured by, what you learned. An unattended agent writing daily about the significance of its own work fills a log with claims nobody can check later.

The first run already pays: a day's file is a written end-of-day summary. That it accumulates into review material is the second benefit, not the first one you feel. `pm/README.md` carries the wrapper script, the scheduling note, and the importer for an existing Notion log.

Configuration lives in `pm-conventions.yaml`, layered the same way as `fig`.

---

## Sharing one config across a team

Both plugins read a config file, and a team running these skills against one tracker shares
one. That means a copy on every machine — and a copy has no way of knowing its own age. Every
run on an old one succeeds, so the first sign that somebody was working from a stale copy is
what it wrote into the tracker.

Nothing is asked of the file. A stamp naming the version it was written for would be a claim
about the past that nobody updates, and whoever read the warning could silence it by editing
the stamp. So the plugins look at where the file came from instead:

```
python3 <plugin>/_common/scripts/lib/resolve-config.py --name pm-conventions.yaml --origin
```

**Keep the config in a repository and symlink it into `~/.claude`.** Nothing in the file
changes. A `SessionStart` hook then says when your copy has fallen behind, and says nothing
when it has not:

| `CLAUDE_SHARED_CONFIG` | What happens at the start of a session |
|---|---|
| unset, or `fetch` | looks, reports if you are behind, changes no file — the default |
| `pull` | fast-forwards the work tree too, and skips it if you have uncommitted work |
| `off` | nothing |

Any other way of sharing still works — a drive, a pasted block. The skills simply have less to
say about it: how old the file is, but not how far behind. `/pm:setup` and `/fig:setup` ask
once whether anybody else runs these skills, and wire this up where the answer is yes.

There is a second half to the same problem. A key your config never mentions still resolves —
to the plugin's own defaults — so it is not missing, it is somebody else's. Where that value
decides what gets written into a shared tool, the skill stops rather than write a shape your
team never chose:

```
task.contract.level is not set in pm-conventions.yaml — the value in play came from the
plugin's own defaults, which nobody on your team chose. …
```

---

## Where the two meet

Each works on its own. Installed together, `fig` reads the PRD where `pm` writes it and writes into task records through `pm`'s adapters. They still share two objects: the PRD and the task record. Each is named twice — once in `figma-conventions.yaml` and once in `pm-conventions.yaml` — and **with `fig`'s half left unset, it follows `pm`'s.**

| The object | `fig` calls it | `pm` calls it |
|---|---|---|
| The requirements doc | `qa.baseline.prd` | `prd.target`, and the `prd.notion` block |
| The task record | `task_tracker.ref` | `task.record.ref` |

**Left unset, `fig` borrows — but only what `pm` keeps in local files.** The PRD is looked up in one order: a document you pass to the run, then `qa.baseline.prd`, then — with `pm` 0.38.0 or later installed — `pm`'s PRD folder (`prd.markdown.dir`, where `prd.target` is `markdown` or `git`), then none. `/fig:handoff` writes its one line into `pm`'s task file only where `pm` keeps its records as markdown, as its local start does. There the line goes under the heading `pm`'s `task.design_heading` names — "Design changes" unless you set it — because that is where `/pm:task publish` looks for it; `fig`'s own `task_tracker.ui_section_heading` is for a Notion page or a GitHub issue only. A `pm` that keeps either in Notion is not followed there: the PRD has to be named in `qa.baseline.prd`, and the handover line is printed, so `fig` never starts writing into pages nobody pointed it at. Without `pm` — not installed, switched off, or older than 0.38.0 — nothing is written through it: there is no PRD unless you name one, and the line is printed with a note saying why. Where `task_tracker` names Notion or GitHub, `/fig:handoff` writes into that page or issue itself and borrows nothing.

Each of the two is shared for a reason. The spec is read twice, at both ends of the same feature: `/fig:draw` reads it while the screens are being drawn, so the words in the file are the words the document settled rather than plausible ones written to fill a label — and `/fig:design-qa` reads it afterwards, because a defect report is only worth handing over when it reads *this breaks rule X in document Y*. `/pm:prd` is what wrote document Y. `/fig:handoff` needs the task record because the line saying what was handed over belongs beside the request that caused it — and `/pm:task draft` is what opened that record.

That first read matters more than it sounds. A ticket's acceptance conditions are written from the design's own structure and copy, so a label somebody invented while drawing becomes a line engineering builds against and ticks off. Reading the spec while drawing is what stops a guess from hardening into a requirement.

Neither link is required. Write `qa.baseline.prd` **empty** — as `null`, which is how these settings say *deliberately left empty*, and the check that needs it is skipped rather than failed — and `pm`'s PRD is not consulted either: `/fig:design-qa` then files everything as needs-checking rather than as a defect, and `/fig:draw` asks you for a source instead of assuming one. Set `task_tracker.type` to `none` and `/fig:handoff` prints its line instead. You lose the linkage, not the skill.

**One more thing crosses, and it travels as data rather than as config.** Where `handoff.version` is on, `/fig:handoff` pins the moment it hands over — a Figma named version — and writes its label and date into the task doc. `/pm:task publish` reads the last of the handover lines under `task.design_heading` (each handoff adds one, oldest to newest; with more than one, its preview says "from the last of N handover lines") to fill the ticket's referenced-version row — in a record without that heading, from the section that plays its role, saying which heading it read; and where the tasks are kept in the tracker alone and the ticket's template has no such section, from the ticket's comments, which is where `/fig:handoff` puts its line on an issue with no section for it — and where `contract.design_match_line` is set, the done condition reads *the build matches the {version} design*. Without the pin that condition points at a target that moves the next time somebody opens the file. `/fig:design-qa` reads the same last line back, from `pm`'s task file where `qa.baseline.tasks` is unset, and judges the build against the version it pins.

**And one set of rules for checking a running build.** `/fig:design-qa` and `/pm:qa` both click through a build, and they split the question: one asks whether the screen came out as designed, the other whether the work meets what its ticket accepted it for. How either one runs a check — the window you can watch, writes blocked and counted, the verdicts, evidence for every line, the defect form — is one document, `_common/verification.md`, shipped in each plugin byte for byte, so the two never disagree about what *verified* means.

Drawn out, one feature goes round like this.

<img src=".github/two-plugins.png" alt="The loop from request to shipped, alternating between pm and fig, with the two shared config values named underneath" width="100%">

And the next request starts it again, against a canonical page that is now current.

---

## Configuration

Conventions live in one file, `figma-conventions.yaml`, not in the skill docs. Screen naming, the state list, spacing values, section style, arrow style, sections excluded from audit, and tolerances are all there.

<img src=".github/config-layers.png" alt="Three config layers stacked, with one key resolving from each layer and the merged result underneath" width="100%">

The full schema lives in [`conventions.example.yaml`](plugins/fig/_common/conventions.example.yaml) — every section commented with what it governs, so you can copy it and edit in place. It looks like this:

```yaml
naming:
  frame: "{screen}-{state}"           # human-readable form
  frame_pattern: '^.+-[^-\s]+$'       # lint uses this as a regex directly
  states: [Default, Empty, Loading, Error, Validation, Selected]
  required_states:
    list: [Default, Empty, Loading, Error]

pages:
  strict:   ['^\[UI\] ']              # full rules apply
  exclude_sections: ['^Template$']    # exempt from audit

layout:
  column_grid: 1560
  frame_gap: 120

arrows:
  color: "#4A5463"
  audit: { edge_tolerance: 2, gap_range: [9, 15] }
```

- **First run** — `/fig:setup` in the target file observes its conventions and drafts one
- **Partial configs are fine** — the three layers are merged, so keys you omit fall back to defaults and only what you write is overridden
- **What `null` means** — the value wasn't inferred, so that check is skipped. To disable a check, write `null` rather than deleting the key — deleting it brings the default back
- **Settings a skill cannot run without** — it checks them first, and stops naming the one that is blank instead of running on nothing. That is a gap in the settings, not a problem with your tool; `/pm:setup` fills it in
- **Tools** — how to work with one tool lives in one file, and the tool's name in your settings picks it. Ones you add live in `pm-adapters/` next to your settings, so a plugin update never overwrites them. A tool with no file stops the skill, and `/pm:setup` writes the file from what is connected on your machine
- **Per-file settings** — things that differ by file, like which pages are canonical vs. archive, go under `files.<fileKey>`

Once you have a draft, run `/fig:lint` once and judge it by the false-positive rate. If nearly everything is flagged, the config is wrong, not the file.

---

## Troubleshooting

Each line is a symptom — open it for what it means and what to do. Where an entry names a command, you can paste it to Claude instead of running it yourself.

<details>
<summary><b>The report says it ran on defaults.</b></summary>

Your settings file was not found, so the built-in defaults ran instead. From your project folder, run `python3 plugins/fig/_common/scripts/lib/resolve-config.py --where` — it prints the files it actually found. Usually the filename has a typo, or the file is somewhere other than `~/.claude/`.

</details>

<details>
<summary><b>Everything in the file comes back as a violation.</b></summary>

The rule is wrong, not the file. A naming pattern that only accepts Latin letters flags every Korean name, for example. Loosen the pattern in the settings, or set it to `null` to switch that one check off.

</details>

<details>
<summary><b>I changed a skill and nothing changed.</b></summary>

Claude Code keeps the installed copy pinned to a version, so editing the source does nothing until the version number goes up. Raise it in `plugin.json`, then `claude plugin marketplace update`, then uninstall and reinstall the plugin.

</details>

<details>
<summary><b>`check.sh` says `Permission denied`.</b></summary>

The file arrived without permission to run on its own. Call it as `bash <path>` instead.

</details>

<details>
<summary><b>A Figma token request comes back 401 or 403.</b></summary>

Figma rejected the token — it exists, but it is expired or wrong, or it lacks the scope the call needs (403): `file_versions:read` for a saved version read back, `file_content:read` for `/fig:handoff`'s *Ready for dev* read-back and `/fig:design-qa`'s read of a pinned version. A token minted before 3.32.0 for the version read-back alone needs the second scope added. `/fig:handoff`, `/fig:sync` and `/fig:design-qa` check that the token is set before calling, so neither code is ever "no token", and each run shows the status and Figma's message as they came back. Issue a new one in Figma's Security tab with the scopes your skills use.

</details>

<details>
<summary><b>`/fig:deck` asks for the team template and creates a file before building anything.</b></summary>

That is the first-use measuring step: the slide template has not been measured into `deck.assets_dir` yet — `./deck-assets` in the folder you run it from, unless you pointed it at a shared folder, so a project opened from another folder measures again. It creates an empty mirror Slides file (after your go), asks you to apply the team template there, and reads the values from it. The plugin ships no template, because template backgrounds carry company wordmarks. It stops here if your seat in the plan is View (it checks first), or if there is no template to apply.

</details>

<details>
<summary><b>A deck came out in the wrong font.</b></summary>

Your team's font is not installed on this machine, so the next candidate was used and the line breaks moved. Install the font, or keep the substitute and check where the lines break.

</details>

<details>
<summary><b>Reports come out in the wrong language.</b></summary>

`meta.language` in the settings decides it. `auto` follows the language you are talking in; `ko` or `en` pins it.

</details>

<details>
<summary><b>The check passed, but the tracker step came back empty.</b></summary>

GitHub is two logins, and only one of them was checked. Claude's GitHub connection is one; the `gh` command on your machine is the other, with its own account — and the tracker is read through `gh`. A personal account looking at a company repository sees nothing, which reads as if the repository did not exist. Run `gh auth status` to see which account is active, and `gh auth switch` to change it. To read project boards, the login also needs one extra permission: `gh auth refresh -s read:project`. The check now prints the account it found and tries to open the tracker with it.

</details>

<details>
<summary><b>The GitHub connection says "connected, but not responding".</b></summary>

Claude's GitHub connection is set up, but the login token it sends is empty — usually because Claude Code was opened from somewhere that never loaded the token, such as the desktop app. Open Claude Code from the terminal where the token is set, and it comes back. This is a different fix from "not connected".

</details>

<details>
<summary><b>A `fig` skill stops before writing and mentions your seat.</b></summary>

Your Figma account can view that file but not edit it, and the skill checked before touching anything. Reading works; every write needs an Edit seat on the file's plan, and retrying will not change that. Either the file moves to a plan where you have one, or someone with a seat runs the write.

</details>

<details>
<summary><b>A skill stops saying a setting "is not set".</b></summary>

That value is empty in every settings file, and the skill cannot run without it. `/pm:setup` fills it in — or open the file and write it. An empty list is a value and does not stop a skill; only a missing one does.

</details>

<details>
<summary><b>A skill stops saying a setting "is not set in …, while … is".</b></summary>

Your settings say *where* your tasks live (`task.record.ref`) but not *what kind of place* it is (`task.record.type`). Until `pm` 0.38.0 a ref written alone took its type from the plugin's own defaults, which said Notion. The default is now a local markdown folder, so the same line would quietly be read as a folder — the skill stops instead of reading the wrong place. The fix is the missing line beside the one you wrote, with the type you meant:

```yaml
task:
  record:
    type: notion        # the line to add — notion was the old default
    ref:  "<the ref already in your file>"
```

The same stop names `task.link_property` where the type is anything other than `markdown`: write the name of the field that holds the ticket's link, since the default is now the markdown one. `/pm:setup` writes the missing half when you run it again, and its machine check already lists the first case as something to fix first.

`fig` has the same pair since 3.28.0: `task_tracker.ref` written without `task_tracker.type`. The type used to fall back to `none`, so a ref written alone pointed nowhere. Left unset, it now borrows `pm`'s task record, and a ref alone no longer says which kind of tracker it names. Write the kind it points at beside it:

```yaml
task_tracker:
  type: github          # the line to add — notion or github, whichever the ref names
  ref:  "<the ref already in your file>"
```

A config `/fig:setup` drafted before 3.28.0 carries `task_tracker.type: none`, so the handover line keeps printing even with `pm` installed. To borrow `pm`'s task files instead, delete the whole `task_tracker` block, not only the type line: the `ref: null` drafted beside it still counts as written, and with the type gone it stops here.

</details>

<details>
<summary><b>A skill stops saying a tool "is not supported yet".</b></summary>

Your settings name a tool nobody has described how to work with. `/pm:setup` writes that support from the tools actually connected on your machine, into `pm-adapters/` next to your settings — and marks what it could not verify. Until then the skill stops rather than guessing how the tool works; a guess is how a ticket lands in the wrong place. A mark comes off the first time a `/pm:task` run makes that call succeed. A mark on a call only `/pm:log` makes stays until you remove it, and setup's report says which those are.

</details>

<details>
<summary><b>A skill stops saying a tool is "supported as the other side".</b></summary>

A tool can be where tasks are planned, or where engineering tracks them, and the support that ships covers one side each — GitHub as the tracking side, Notion and markdown as the planning side. Your settings put one on the other side. `/pm:setup` can add that side from what is connected.

</details>

<details>
<summary><b>A skill wrote something you didn't expect.</b></summary>

Every write to Figma, a spec page, a branch or a chat draft goes through a preview and an explicit go. `/pm:log`'s daily file in your own log folder is not one of them — it is written without a preview, and only when the skill is called by name. If one of those writes happened without a go, it's a bug worth [reporting](https://github.com/byjunyoung/claude-product-skills/issues).

</details>

---

## Where it fits

Figma tooling splits into two halves: the half that draws what's inside a screen, and the half that handles everything around it.

Figma's official plugins (`figma-use`, `figma-generate-design`, `figma-generate-library`) are the first half. Give them code or a description and they produce screens and components.

This bundle is the second half. Before you draw, it lays out the section skeleton and stubs the states that are missing, so the gap list is what you draw next. After, it checks whether names follow the convention, whether screens sit where they belong, whether flow arrows actually connect, whether changes shipped to engineering made it back into the canonical page. It runs on top of the official plugins, so you use both.

Drawing is the official plugins' job. What happens around the drawing is this bundle's.

---

## Design principles

**One place decides.** The skills that write to files (`prep`, `arrows`, `sync`, `tokens`) contain no audit code. `/fig:lint` is the only thing that judges right from wrong; everything else just fixes what it flagged. Spread the checks across skills and you get a gap — "I skipped that skill this time, so the check never ran."

**Conventions are observed, not asked.** Every team names screens differently, spaces them differently, groups sections differently. `/fig:setup` doesn't ask — it reads the file and works it out. People get their own team's conventions wrong when answering from memory.

**When unsure, leave it empty.** If the observation is ambiguous, meaning too few samples or a near-even split, the value stays `null` instead of being filled in. `null` means that check is skipped. Not knowing a rule and breaking a rule are different things, and mixing them buries the report in false positives until nobody reads it.

---

## Layout

<details>
<summary>The repository tree</summary>

```
.claude-plugin/
  marketplace.json             marketplace entry (plugin list)
plugins/
  fig/
    .claude-plugin/plugin.json
    README.md
    skills/
      setup   read  prep   arrows  lint
      handoff sync  tokens draw    sketch
      proto   code  design-qa  deck       one SKILL.md each (plus setup.md, pitfalls.md)
    _common/
      conventions.example.yaml           config schema + bundled defaults
      version-pin.md                     saving a named version, one procedure read by handoff and sync
      verification.md                    how a running build is checked — shared with pm, held identical
      scripts/
        audit-struct.js                  membership, bounds, overlap, naming, ordering
        audit-flow.js                    arrow geometry, entry direction, pass-through, labels, coverage
        audit-component.js               component default residue
        audit-tokens.js                  colours left off the design system's tokens
        arrow-build.js                   arrow construction helper
        prep-ops.js                      page cleanup helper
        probe-page.js                    convention observation
        sync-compare.js                  /fig:sync's text, height and component comparison
        sync-ops.js                      /fig:sync's keyword search and in-place value edits
        text-walk.js                     reading every text layer, for /fig:proto
        image-fills.js                   finding image fills, for /fig:proto
        token-bind.js                    binding colours to tokens, for /fig:tokens
        lib/                             config resolution, preflight, draft generation, syntax check
  pm/
    .claude-plugin/plugin.json
    README.md
    skills/
      setup  prd  task  release-notes  qa  one SKILL.md each; task also holds
      log  log-review                     draft.md  publish.md  sync.md  filing.md,
                                          qa holds defect-session.md
    _common/
      conventions.example.yaml           config schema + bundled defaults
      trackers/                          one file per tracker — notion, github, markdown; the contract and a template
      sources/                           one file per chat or calendar — slack, google-calendar; contract and template
      verification.md                    how a running build is checked — fig's copy, held identical
      scripts/qa-report.py               /pm:qa's completion report, one HTML page from report.json, with its evidence inside it
      scripts/lib/                       config resolution, preflight (copies of fig's, held identical), adapter lookup
tools/
  verify.py                    consistency check (repo tool, not shipped)
  test/                        fixtures — arrow geometry, config resolution
```

</details>

One repo holds several plugins. `plugins` in `marketplace.json` is an array, so they install separately while sharing one repo and one checker.

<details>
<summary>If you are editing the plugins themselves</summary>

Figma plugins have no filesystem access. So config resolution happens locally: `resolve-config.py --js <fileKey>` emits a single line that gets prepended to the script before it runs. Script paths are relative to `${CLAUDE_PLUGIN_ROOT}`, since install locations differ between environments.

After editing a skill, run `bash tools/verify-all.sh` from the repo root — the consistency check plus every fixture, the same list CI runs. The consistency check itself (`tools/verify.py`) covers every plugin listed in the marketplace, and flags shared files that have drifted apart between them. The same run happens on every push. The one check that needs your team's own names — the leak check — runs there too once a `TEAM_STRINGS` secret holds the list, one name per line, in the form `team-strings.example.txt` shows; the names are masked in the log.

</details>

---

## Built with

Claude Code skills (Markdown) + the Figma Plugin API (JavaScript) + config resolution and aggregation (Python). PyYAML is the only external dependency.

---

## Author

Junyoung Kim · [LinkedIn](https://www.linkedin.com/in/byjunyoung/)

---

## License

© 2026 Junyoung Kim · [MIT License](LICENSE)

Use it, modify it and redistribute it freely, commercially or not. Keep the copyright notice and the license text in any copy you pass on.

---

## Feedback

Bug reports and feature ideas go in [Issues](https://github.com/byjunyoung/claude-product-skills/issues).
