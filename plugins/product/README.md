# product

## What it is

One plugin (an add-on for Claude Code) for the work around the code, with its skills (commands you ask Claude to run) named for the stages of the work. It is opinionated and public: the author's way of working and judging a screen is the default, so it runs with no setup, and another team changes it with an override file (a short file listing what differs).

Install it by typing this to Claude Code:

```
/plugin install product --marketplace byjunyoung/product-skills
```

## Three layers of settings

```
1  defaults.yaml            shipped in the plugin: the author's conventions, written as general rules
2  ~/.claude/product.yaml   optional; your own settings, for all your projects
3  ./product.yaml           optional; this project's settings, and it wins
```

Each layer covers the one above it. `product.yaml` (a plain text settings file) holds only the settings that differ, in `~/.claude` (your own Claude folder), in the project's folder, or in both. A mistake in it, such as a misspelled name, a block written twice or a missing bracket, stops the run with a line saying which file and which setting.

Apart from these layers, a few values are read from the design file while the work runs: the tokens (named colours and sizes) a screen uses, and the library (shared components) they come from.

## Skills

| Skill | What it does |
|---|---|
| `/product:review` | Reviews a spec and its design together, without changing either. **The spec**: contradictions, missing cases, numbers nobody can count, what engineering will ask. **The design**: rules that scripts measure, and usability judged against the written criteria in `criteria/`. **The two together**: what one has and the other lacks. The report ends in one verdict: `PASS`, `GATE PASS` (nothing blocks, warnings are open) or `BLOCKED`. Then it lists the tasks that no longer say what the spec and the design say, with the line as it is and as it would read |
| `/product:design` | Draws screens and makes every change to them, after showing it and getting a go: on a Figma page, or in one HTML file in your folder where there is no Figma. It names and groups the screens, marks what is missing, draws a screen by copying the nearest finished one, says what leads where, and binds typed colours to tokens. It also repairs what `/product:review` found, and ends by running that review on its own work |
| `/product:wireframe` | Agrees how a screen should look and work before anything is drawn. It lists what has to be decided, asks one question at a time, and shows each moment of the screen as a rough picture in text. Each recommendation says what it rests on: a written criterion, the spec (the document that says what to build), or only a preference. It writes nothing |
| `/product:research` | Plans a user research study. It starts from what you have to decide, turns that into questions, and chooses the methods from a written pool (`methods/`): talking, watching, testing, counting after release, trying a device out, or reading what is there when nobody can be met. It says what each can and cannot answer, what it left out and what you will still not know. It then writes the interview guide, the observation sheet or the survey, or carries out the reading and counting itself. When you bring your notes back it separates what was seen from what it is taken to mean, counts people and not mentions, and builds a report as one HTML file. Meeting people stays with you. |
| `/product:prd` | Writes the spec, the document that says what to build, from whatever material you have. It fills every gap with a recommended answer you can accept or change, then checks the result for contradictions, missing cases and the questions engineering will ask. By default it writes plain files in your project's folder, where the other skills find them |
| `/product:task` | Turns a request, a thread or a review finding into a task: a file of its own in your project's folder. Asked for them, it writes the done conditions (what has to be true when the work is finished) and the steps that check them. If engineering works in a tracker (GitHub Issues, say), it files the task there and later compares the two lists. It shows everything before writing |
| `/product:prototype` | Makes one page you open with a double click, where typing, saving and errors really work, from a Figma page, an HTML design, pictures or a part of the spec. It takes words and pictures as they are, adds no behaviour nobody asked for, and tries the result in a browser before calling it done |
| `/product:code` | Puts a design into your product's code: a branch and a pull request (a proposed change) that follow how that code is written. Checked in a browser first, and merged by somebody else |
| `/product:qa` | Checks a build on a test server in one round: against its design (layout, words, states, widths) and against the done conditions of its task. Every line gets a picture. The report is one file, and nothing is ticked before you have read it. It runs with you, line by line, and does not save anything on the server |
| `/product:whats-new` | Writes a short *What's new* from finished tasks, a notice or a list, for the people who use or run the product. Each change says where it is, what is different, who it reaches and what they have to do, and **shows the real screen in a GIF**. A script refuses notes with a GIF missing. They are a file with its GIFs beside it, or a Notion page. A short message to go with them on request, as a draft at most |
| `/product:slides` | Makes a presentation from a document or a set of numbers. The outline is agreed first, and colours, sizes and positions come from a template, never made up. In Figma Slides it measures your template, or one you pick there. Without Figma it makes an HTML file that prints to PDF, on your template or the plain one that ships here |
| `/product:worklog` | Writes one file a day from your tasks, calendar and chat: what moved, what was decided, what others said, each with its link. Asked for a period, it reads those files, asks you about the few things worth keeping, and writes sentences for a self-review or a CV. It reads other tools and writes only on your computer |

They all run with no settings file. For the first three, hand Claude a Figma link, or a spec, and ask it to review it. The rules track is proved by tests on a page with planted violations. The usability track is judged, not measured, so its proof is a recorded run on a page with known problems, kept under `skills/review/proof/`. The first run, on 2026-12-25, found all eight planted problems and invented none. It covers eight of the twenty criteria, on one small page.

`/product:design` was then run on a copy of that page with four more problems added. Of ten findings that blocked the page, nine were repaired. The tenth waits for a person to decide what counts as a wrong entry. A script compared every layer before and after and found nothing changed that the preview had not named. The record, with what it does not show, is under `skills/design/proof/`.

The other skills keep their runs in the same way: `skills/prd/proof/` for the spec, the task and the log, and `skills/qa/proof/` for a build with planted faults and a prototype. `skills/slides/proof/` has a short deck made from the root README.

## What it runs and sends

No connection is needed: files in your folder do where one is not there. [`_common/connections.md`](_common/connections.md) lists what each one adds.

Everything runs on your computer, with `python3` and `bash`. Your files, designs and tickets are read by Claude as anything else you give it.

- **Figma** is reached through the Figma connection you have made, and only when there is one. `/product:qa` also calls Figma's own address (`api.figma.com`) with your `FIGMA_TOKEN`, only to read an older version of a design
- **GitHub** is reached with the `gh` command as you are logged in, only where your settings name it, or when you ask `/product:code` for a pull request. Publishing a prototype is asked about separately, naming who can open it
- **Notion, Slack and Google Calendar** are reached only through connections you have made, and only where your settings name them
- **The browser** is yours, with the logins it has. No password is typed for you. `/product:slides` uses it to apply a slide template in Figma. With no browser connected, one installed on your computer is started with an empty profile and closed again. HTML designs and slides are opened in it from an address on your own computer, which nobody else can reach

Nothing is sent anywhere else, and nothing is collected. It replaces two earlier plugins, `fig` and `pm`; the [repository README](https://github.com/byjunyoung/product-skills#coming-from-fig-and-pm) says which command became which.
