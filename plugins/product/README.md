# product

## What it is

One plugin (an add-on for Claude Code) for the work around the code, with its skills (commands you ask Claude to run) named for the stages of the work. It is opinionated and public: the author's way of working and judging a screen is the default, so it runs with no setup, and another team changes it with an override file (a short file listing what differs).

Install it by typing this to Claude Code:

```
/plugin install product --marketplace byjunyoung/claude-product-skills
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
| `/product:design-review` | Reviews a Figma design page without changing it, in two tracks. **Rules**: scripts measure placement, flow arrows, component defaults and colours left off their tokens (the design system's named colours). **Usability**: each screen is judged against the written criteria in `criteria/`, and a finding names its rule, the layer, what was seen and the fix to decide on. The report ends in a verdict: `PASS`, `GATE PASS` (nothing blocks, warnings are open) or `BLOCKED` |
| `/product:draw` | Makes every change to a Figma design page, after showing it and getting a go. It tidies names and sections and marks what is missing, draws a screen by copying the nearest finished one, connects screens with arrows, and binds typed colours to tokens. It also repairs what `/product:design-review` found, and ends by running that review on its own work |
| `/product:wireframe` | Agrees how a screen should look and work before anything is drawn. It lists what has to be decided, asks one question at a time, and shows each moment of the screen as a rough picture in text. Each recommendation says what it rests on: a written criterion, the spec (the document that says what to build), or only a preference. It writes nothing |
| `/product:prd` | Writes the spec, the document that says what to build, from whatever material you have. It fills every gap with a recommended answer you can accept or change, then checks the result for contradictions, missing cases and the questions engineering will ask. By default it writes plain files in your project's folder, where the other skills find them |
| `/product:task` | Turns a request, a thread or a review finding into a task: a file of its own in your project's folder. Asked for them, it writes the done conditions (what has to be true when the work is finished) and the steps that check them. If engineering works in a tracker (GitHub Issues, say), it files the task there and later compares the two lists. It shows everything before writing |
| `/product:build` | Makes a design run. Either one page you open with a double click, where typing, saving and errors really work, or a branch and a pull request (a proposed change) in your product's code. It takes words and pictures from the design as they are, adds no behaviour nobody asked for, and tries the result in a browser before calling it done |
| `/product:qa` | Checks a build on a test server in one round: against its design (layout, words, states, widths) and against the done conditions of its task. Every line gets a picture. The report is one file, and nothing is ticked before you have read it. It runs with you, line by line, and does not save anything on the server |
| `/product:deck` | Builds a presentation in Figma Slides from a document or a set of numbers. The outline is agreed first. Colours, sizes and positions are measured from your template, or from one you pick in Figma, and never made up. It needs a seat that can edit. The template is applied in your browser, or by you where no browser is connected |
| `/product:log` | Writes one file a day from your tasks, calendar and chat: what moved, what was decided, what others said, each with its link. Asked for a period, it reads those files, asks you about the few things worth keeping, and writes sentences for a self-review or a CV. It reads other tools and writes only on your computer |

They all run with no settings file. For the first three, hand Claude a Figma link and ask it to review the page. The rules track is proved by tests on a page with planted violations. The usability track is judged, not measured, so its proof is a recorded run on a page with known problems, kept under `skills/design-review/proof/`. The first run, on 2026-12-25, found all eight planted problems and invented none. It covers eight of the twenty criteria, on one small page.

`/product:draw` was then run on a copy of that page with four more problems added. Of ten findings that blocked the page, nine were repaired. The tenth waits for a person to decide what counts as a wrong entry. A script compared every layer before and after and found nothing changed that the preview had not named. The record, with what it does not show, is under `skills/draw/proof/`.

The other skills keep their runs in the same way: `skills/prd/proof/` for the spec, the task and the log, and `skills/qa/proof/` for a build with planted faults and a prototype. `skills/deck/proof/` has a short deck made from the root README.

## What it runs and sends

Everything runs on your computer, with `python3` and `bash`. Your files, designs and tickets are read by Claude as anything else you give it.

- **Figma** is reached through the Figma connection you have made. `/product:qa` also calls Figma's own address (`api.figma.com`) with your `FIGMA_TOKEN`, only to read an older version of a design
- **GitHub** is reached with the `gh` command as you are logged in, only where your settings name it, or when you ask `/product:build` for a pull request. Publishing a prototype is asked about separately, naming who can open it
- **Notion, Slack and Google Calendar** are reached only through connections you have made, and only where your settings name them
- **The browser** is yours, with the logins it has. No password is typed for you. `/product:deck` uses it for one thing, applying a slide template in Figma

Nothing is sent anywhere else, and nothing is collected. It replaces two earlier plugins, `fig` and `pm`; the [repository README](https://github.com/byjunyoung/claude-product-skills#coming-from-fig-and-pm) says which command became which.
