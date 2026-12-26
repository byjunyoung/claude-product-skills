<img src=".github/social-preview.png" alt="product — skills for designers and PMs, from the spec to the shipped screen" width="100%">

# product — skills for designers and PMs, from the spec to the shipped screen

[한국어](README.ko.md) · **English**

One plugin for designers and PMs. It covers the work around the code: writing down what to build, drawing it, reviewing the two together, making it run, and checking what shipped. It works with Figma if you have it, and without it if you do not.

It is opinionated. The way one designer works and judges a screen is the default, so it runs the moment it is installed. What differs in your team goes into one short settings file.

**You do not write any code to use it.** You type `/product:review` the way you type anything else to Claude, and it answers in words. Where a command to run or a file to edit turns up, hand it to Claude.

**Install** — in a terminal, or hand the lines to Claude:

```
claude plugin marketplace add byjunyoung/product-skills
claude plugin install product@byjunyoung
```

Coming from `fig` or `pm`? They are now this plugin: [Coming from fig and pm](#coming-from-fig-and-pm).

<details>
<summary>If any of the words below are new</summary>

| Word | What it means here |
|---|---|
| **Claude Code** | Anthropic's assistant, running in a terminal, a desktop app or your editor. Install it from [claude.com/claude-code](https://claude.com/claude-code) first |
| **plugin** | A bundle of commands you add to Claude Code |
| **marketplace** | Where Claude Code downloads plugins from. `byjunyoung` is this repository's |
| **skill** | One command, typed as `/product:review` |
| **spec** | The document that says what to build |
| **criterion** | One written rule for judging a screen |
| **done conditions** | What has to be true when a task is finished |
| **settings file** | One text file with what differs in your team. You can go without |
| **`null`** | A setting deliberately left empty. The check that needs it is skipped, not guessed at |
| **colour token** | A named colour a design system shares (a *variable* in Figma) |
| **access token** | A key you make in a tool's own settings, so that a skill can talk to it directly |
| **connection** | A tool linked to Claude, such as Notion, Slack or Figma |
| **tracker** | Where engineering keeps its tickets, such as GitHub Issues |

</details>

---

## The skills

They are named for the stages of the work, and each finds what the one before it wrote.

```mermaid
flowchart LR
    research["research<br/>what people do,<br/>and why"] --> prd
    prd["prd<br/>the spec"] --> wireframe["wireframe<br/>agree the direction<br/>in text"]
    wireframe --> design["design<br/>the screens"]
    prd --> review["review<br/>the spec and the design,<br/>together"]
    design --> review
    review -->|repairs| design
    review -->|what has to change| task["task<br/>who does what,<br/>done when"]
    prd --> task
    research --> task
    review --> prototype["prototype<br/>a page you can press"]
    review --> code["code<br/>a pull request"]
    code --> qa["qa<br/>as designed,<br/>as accepted"]
    task --> qa
    qa -->|defects| task
    qa --> notes["whats-new<br/>what changed,<br/>with a GIF of each"]
```

| Skill | What it does |
|---|---|
| `/product:research` | Plans a user research study and carries it to its report: which of its methods fit the question (talking, watching, testing, counting, or reading what is there when you can meet nobody), the interview guide or the survey, and later your notes sorted into what was seen and what it means. Meeting people stays with you |
| `/product:prd` | Writes the spec from whatever you have, offers an answer for every gap, and checks the result for contradictions and missing cases |
| `/product:task` | Turns a request, a thread or a finding into a task, with its done conditions, and files it in your tracker if you have one |
| `/product:wireframe` | Agrees how a screen should look and work, one question at a time, with rough pictures in text. Writes nothing |
| `/product:design` | Draws the screens and makes every change to them, on a Figma page or in an HTML file: missing screens, what leads where, colours on their tokens, repairs of what a review found |
| `/product:review` | Reviews the spec and the design together, and changes neither: gaps and contradictions, rules, usability, what one has and the other lacks. Then lists the tasks that have to change with them |
| `/product:prototype` | Turns a design into one page you can press and type into |
| `/product:code` | Puts a design into your product's code, as a pull request (a proposed change) |
| `/product:qa` | Checks a running build against its design and against the done conditions of its task, with a picture for every line |
| `/product:whats-new` | A short release note: tells the people a release reaches what changed: where, for whom, what they have to do, and a GIF of the real screen for every change |
| `/product:slides` | Makes a presentation from a document or numbers, on your own template: in Figma Slides, or as an HTML file that prints to PDF |
| `/product:worklog` | Writes one file a day of what moved and what was decided, and later turns a period of them into sentences for a self-review |

You can start anywhere. With no spec, `review` says that it read none and reviews the design alone. With no tracker, tasks are files in your folder.

**Nothing is written into your tools without asking.** Figma, a spec, a ticket, a branch: each is shown first and waits for your go. `worklog` is the exception. It writes its own file on your computer, so that it can run on a schedule.

### Your first five minutes

```
1  Install                              the two lines above
2  /product:review <a Figma page, a spec, or both>    it reads and changes nothing
3  Read the report                      each finding says what was seen, and what to do
4  /product:design, with that report    it shows the repairs, you say go
```

Nothing at hand yet? Paste a request, a thread or an email, and ask `/product:task` to turn it into a task. What nobody has decided stands out at once.

### With Figma, and without

| | With Figma | Without |
|---|---|---|
| `design` | Draws on your Figma page | Draws in an HTML file in your folder, which opens on a double click |
| `review` | Every rule and criterion | The same for an HTML file, except what only Figma has: component defaults, colour modes, the inside of a layout. Of pictures, usability only |
| `prototype` `code` | Read the page | Read the HTML file, or pictures, whose sizes are estimates |
| `qa` | Compares with the page, or an older version of it | Compares with the HTML file. Of pictures no number is taken |
| `slides` | Figma Slides | An HTML file that prints to PDF |

What you hand over decides. With nothing handed over it looks at what is connected, and says which it takes before it starts. The other skills do not need a design at all.

---

## What `/product:review` looks at

Hand it a spec, a design or both. It looks for the one you did not hand over, and says what it found. There is one verdict: `PASS`, `GATE PASS` (nothing blocks, warnings are open) or `BLOCKED`.

**The spec.** Two rules that cannot both be true, a case nobody wrote, a number nobody can count, something that starts and never ends, and the questions engineering will ask.

**The spec against the design.** What the spec has and no screen shows, what a screen has and the spec never mentions, and what the two say differently.

**The tasks that follow.** When either has moved, the tasks still say the old thing, and whoever builds reads the task. The report lists each line that no longer holds, why, and how it would read. `/product:task` makes the changes, after showing them. This part never changes the verdict.

**Rules of the design.** Scripts measure these, so the answer is the same every time. The table is for a Figma page.

| Where | What is caught |
|---|---|
| The page | A screen outside its section, screens over each other, two screens with one name, a missing empty or error state |
| Inside a screen | A button that is cut off, a layout stretched by hand, a border drawn twice |
| The flow | An arrow to nowhere or through another screen, a screen nothing leads to |
| Components | A switch left as the library had it, showing an empty slot |
| Colours | A colour typed by hand where a token exists |

<img src=".github/lint-catches.png" alt="Mistakes on a Figma page that are hard to see at a distance and that the rules track reports" width="100%">

**Usability.** Each screen is judged by the criteria in [`plugins/product/criteria`](plugins/product/criteria/README.md): the author's own decisions first, most of them begun as a correction to a real design, then well-known principles. A finding names its criterion, what was seen, the fix to decide on, and what happens if nothing is done. No criterion, no finding.

| Criterion | In short |
|---|---|
| `empty-state-group` | The picture, the message and the button of an empty list stay together |
| `field-name-is-value-name` | A field has the name its value has everywhere else |
| `status-shown` | After every action the screen says what happened |
| `way-out` | Whatever changes something can be undone, cancelled or left |

You can switch one off, make it blocking, accept one exception, or add your own.

---

## How well it works

What a script does is held by tests, which run on every change. What an agent judges cannot be, so those skills keep recorded runs, with what was expected written down before, and what the run does not show.

| Skill | Run | Where |
|---|---|---|
| `review` | A page with planted problems | [`review/proof`](plugins/product/skills/review/proof/README.md) |
| `design` | Repairing that page, compared layer by layer | [`design/proof`](plugins/product/skills/design/proof/README.md) |
| `prd`, `task`, `worklog` | One finds what the other wrote, with no settings | [`prd/proof`](plugins/product/skills/prd/proof/README.md) |
| `review` | A spec, a design and five tasks with 18 planted problems, no Figma | [`review/proof/together`](plugins/product/skills/review/proof/together/run-2026-12-25.md) |
| `design`, `prototype`, `slides` | From a short spec to screens, a working page and slides, no Figma | [`design/proof`](plugins/product/skills/design/proof/without-figma.md) |
| `whats-new` | A notice of five changes, one with no screen to record | [`whats-new/proof`](plugins/product/skills/whats-new/proof/README.md) |
| `prototype`, `qa` | A build with planted faults, and a prototype | [`qa/proof`](plugins/product/skills/qa/proof/README.md) |
| `slides` | Five slides from this README, on a template Figma offers | [`slides/proof`](plugins/product/skills/slides/proof/README.md) |

They are small, and set up by the author. Each says what went wrong as well.

---

## What you need

**No connection is needed.** Every skill finishes its work with files in your folder.

| | What | For |
|---|---|---|
| **Needed** | Claude Code | Everything |
| | `python3` with PyYAML (a small add-on that reads settings) | Everything. Missing, a skill stops and says what to install |
| **Worth having** | Claude in Chrome (a browser extension) | Claude opens a screen, presses it and takes the pictures. Without it, it uses a browser on your computer by itself, or you press and tell it what you saw |

The browser is the one to add first. The rest are worth it only if your work is there already:

| If you use | Which skills | With it | Without it |
|---|---|---|---|
| **Figma** (the `figma` plugin, from Anthropic's own marketplace) | `design` `review` `prototype` `code` `qa` `slides` `wireframe` `prd` `task` | Designs are read and drawn in Figma. Drawing needs an edit seat | An HTML file in your folder, or pictures |
| **GitHub** (the `gh` command, logged in) | `task` `code` `prototype` `review` `qa` `worklog` `whats-new` | Tasks become issues, and code becomes a pull request | Tasks stay files. You get the branch, and the text for the pull request |
| **Notion** | `prd` `task` `review` `design` `wireframe` `qa` `worklog` `whats-new` | Specs, tasks and what's new are kept there | Files in your folder |
| **Slack** | `prd` `task` `qa` `worklog` `whats-new` | A thread is read from its link, and the log has the day's messages | You paste the thread. The log says chat was not read |
| **Google Calendar** | `worklog` | The log has the day's meetings | The log says the calendar was not read |

One extra: with a Figma access token, `qa` can compare with an older version of a design. Without it, it uses the design as it is now and says so.

If your settings name a tool and it does not answer, the skill says so before it starts, and asks whether to connect it or to write a file this time.

Another tool, such as Jira or Linear? Ask Claude to write the support for it. [`trackers/README.md`](plugins/product/_common/trackers/README.md) says what it has to cover. Until then the skill stops on that tool's name and never guesses.

---

## Settings

You can go without. When something is different in your team, say it in your own words: "our screens stand 160 apart", "stop checking arrows", "specs live in Notion". Claude writes it into the file.

```
1  the plugin's defaults        the author's way of working
2  ~/.claude/product.yaml       yours, for all your projects
3  ./product.yaml               this project's, and it wins
```

<img src=".github/config-layers.png" alt="Three layers of settings, each covering the one above it, and the values a skill reads in the end" width="100%">

- Write only what differs. Everything else keeps following the plugin
- `null` switches a check off. Deleting the line brings the default back
- One Figma file can have settings of its own, under `files:`
- A misspelled name stops the run and is named, so that nothing is quietly ignored

[`defaults.yaml`](plugins/product/_common/defaults.yaml) holds every setting with a comment on what it does. [`product.example.yaml`](plugins/product/_common/product.example.yaml) shows the ones only you can fill, such as an address or a page id.

To share settings in a team, put `product.yaml` in the project's repository.

---

## Coming from fig and pm

They are now one plugin. An installed copy of either stops loading once Claude Code refreshes this marketplace, since they are no longer in it. Their files stay in the repository's [history](https://github.com/byjunyoung/product-skills/commits/main).

```
claude plugin marketplace update byjunyoung
claude plugin install product@byjunyoung
claude plugin uninstall fig@byjunyoung
claude plugin uninstall pm@byjunyoung
```

| Before | Now |
|---|---|
| `/pm:prd` | `/product:prd` |
| `/pm:task` | `/product:task` |
| `/fig:sketch` | `/product:wireframe` |
| `/fig:prep` `/fig:draw` `/fig:arrows` `/fig:tokens` | `/product:design` |
| `/fig:lint` | `/product:review`, which judges usability and reads the spec as well |
| `/fig:proto` | `/product:prototype` |
| `/fig:code` | `/product:code` |
| `/fig:design-qa` `/pm:qa` | `/product:qa`, in one round |
| `/fig:deck` | `/product:slides` |
| `/pm:log` `/pm:log-review` | `/product:worklog` |
| `/fig:setup` `/pm:setup` | Not needed: it runs on its defaults |
| `/pm:release-notes` | `/product:whats-new`. Fewer settings, and nothing has to be connected |
| `/fig:handoff` `/fig:sync` `/fig:read` | Gone, with nothing in their place |

`figma-conventions.yaml` and `pm-conventions.yaml` are no longer read, and each run says so while they are there. Hand them to Claude and ask it to move what you still need into `product.yaml`. Most of the names are the same. `task_tracker` is gone, `task` does its job.

---

## When something looks wrong

<details>
<summary><b>Almost everything on the page is reported.</b></summary>

Your file follows other rules than the defaults, for names above all. Tell Claude how your screens are named and spaced, or switch that check off with `null`.

</details>

<details>
<summary><b>A run stops and names a setting.</b></summary>

A name in `product.yaml` is misspelled, written twice, or needs a second one beside it. The line says which file and which setting. Show it to Claude and ask for the correction.

</details>

<details>
<summary><b>A tool "is not supported yet".</b></summary>

Your settings name a tool the plugin has no description of, or use it for a side it does not cover: GitHub ships as the place engineering tracks work, Notion and files as the place it is planned. Ask Claude to write the missing part from what is connected.

</details>

<details>
<summary><b>The tracker step came back empty.</b></summary>

`gh` is usually logged in to another account than the one that can see the tracker. Ask Claude to run `gh auth status`.

</details>

<details>
<summary><b>A Figma token is refused (401 or 403).</b></summary>

401: the token is wrong or has expired. 403: it lacks the scope `file_content:read`, or its account cannot open the file.

</details>

<details>
<summary><b>I updated, and nothing changed.</b></summary>

An installed plugin stays at its version. Run `claude plugin marketplace update byjunyoung`, then `claude plugin update product@byjunyoung`, and restart Claude Code.

</details>

<details>
<summary><b>Something was written without a go.</b></summary>

Apart from `worklog`'s own file, that is a bug. Please [report it](https://github.com/byjunyoung/product-skills/issues).

</details>

---

## The ideas behind it

**One place decides.** `review` is the only skill that says what is wrong with a spec or a design, and `qa` the only one that says it of a build. The others repair. So a check is never skipped because another skill was used.

**No finding without a rule.** "This looks off" is not a finding. "This breaks that rule, and here is where" can be checked, and argued with.

**What was not looked at is said.** A report that is silent about what it skipped passes for a clean one.

**An empty setting beats a guess.** Not knowing a rule and breaking a rule are different things. Mix them, and nobody reads the report.

**No tool is a condition.** A tracker, a design tool, a chat: each is used where you have it, and a file in your folder does where you do not.

In Figma it works on top of Figma's official skills, which draw what is inside a screen. This plugin decides what to draw, by which rules, and whether it is right.

---

## For whoever edits the plugin

<details>
<summary>The repository, and how a change is checked</summary>

```
.claude-plugin/marketplace.json     what can be installed from here
plugins/product/
  skills/<name>/SKILL.md            one folder per skill, its longer documents beside it
  skills/<name>/proof/              recorded runs
  criteria/                         one file per criterion
  _common/
    defaults.yaml                   every setting, with its default
    product.example.yaml            the settings only a team can fill
    design-source.md                where a design is, and how each kind is read
    connections.md                  what each connection adds, and what stands in for it
    from-design.md                  what a prototype and a pull request share
    verification.md                 how a running build is checked
    trackers/  sources/             one document per tool: its calls, and what it cannot do
    scripts/                        read by Figma, or run on this computer
docs/design/                        why it is built this way
tools/verify.py  tools/test/        the checks
```

Figma's sandbox cannot read files, so settings are resolved on this computer and sent along with each script (`resolve-config.py --js <fileKey>`). Paths start at `${CLAUDE_PLUGIN_ROOT}`, since every installation has its own.

`bash tools/verify-all.sh` runs every check, and the same script runs on every push. What it cannot do is read a sentence and say whether it is still true. [`CLAUDE.md`](CLAUDE.md) lists what to open after a change.

</details>

---

Junyoung Kim · [LinkedIn](https://www.linkedin.com/in/byjunyoung/) · [Issues](https://github.com/byjunyoung/product-skills/issues) · [MIT License](LICENSE)
