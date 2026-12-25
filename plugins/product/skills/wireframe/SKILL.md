---
name: wireframe
description: Agrees how a screen should look and work in the conversation before anything is drawn, one decision at a time, with a recommendation that says which written criterion it rests on, a rough text picture of each moment and what differs from today, writing nothing anywhere. Triggers - "/product:wireframe", "sketch this first", "wireframe this", "what would this screen look like", "와이어프레임 먼저", "스케치부터 해줘", "방향부터 맞추자".
allowed-tools: AskUserQuestion, Bash, Read, Glob, mcp__plugin_figma_figma__get_metadata, mcp__plugin_figma_figma__get_screenshot, mcp__claude_ai_Notion__notion-fetch
---

# product:wireframe — agree the direction before the file

**A list of rules does not show anybody a screen.** A description can be complete and still leave the person who asked unable to picture it, and a design file is an expensive place to find out they meant something else. So where a screen will look or behave differently, the direction is agreed here first, in text.

**Part of a plugin.** The scripts and criteria this skill reads ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own — stop and say the plugin itself is needed.

## When to invoke

- "sketch this first", "wireframe this", "what would this screen look like"
- A screen is about to change and nobody has pictured it yet
- Before a spec is written for a screen whose layout is not settled. A spec drafted first carries values chosen by whoever drafted it, and they read as decided

## When NOT to invoke

- A stub that already settles the layout, where the screen it comes from fixes the rest → `/product:design`
- Writing anything into the design file → `/product:design`
- A picture people can look at instead of text → `/product:design`
- Finding out what is wrong with a screen that exists → `/product:review`
- Writing the requirements down → `/product:prd`, which takes a wireframe agreed in the same conversation as settled

## Inputs

- `target` (required): the screen or the change, in words, or a link to a stub or to the screen as it is today
- `spec_url` (optional): what the direction has to fit

## Read first

Three things, before the first question. Say what was read in the first message, so the person can say *that is the wrong screen* early.

1. **Today's screen.** In Figma, its structure with `get_metadata`, and one picture; or its HTML file, a screenshot, or the running page, whichever there is (`${CLAUDE_PLUGIN_ROOT}/_common/design-source.md`). None of them: the person's description, and say so. For a new screen, the nearest one in the same feature: the new one takes its header, menu and frame from it.
2. **The spec**: `spec_url`, or the one `/product:review` would read, looked up as the start of section 2 in `${CLAUDE_PLUGIN_ROOT}/skills/review/usability.md` says. None is fine; say so.
3. **The criteria**: the rules this screen will be judged by once it is drawn.

```
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/criteria.py --locale <tag> <fileKey>
```

`<tag>` is the language of the screen's own words, `ko` for Korean. For an HTML design it is the file's path. With no design yet, leave it out. A non-zero exit prints one line: show it and stop, since the settings need fixing first. Keep the criteria whose `applies` fits this screen; the others are not mentioned.

## The shape — always this order

1. **The list of what has to be decided**, numbered, before the first question, so its size can be seen.
2. **One question at a time**, with two or three lines of context and a recommendation. If an answer opens a new question — something leaves a panel, so where does it go? — ask that before the next number.
3. **A table once it is settled**: item │ decision │ rests on.
4. **A rough picture in text for each moment the screen changes**: at rest, right after the action, while it runs, when it fails, when there is nothing. One line under each says what changed since the last.
5. **A tree of what leads to what**, and on which action.
6. **Two or three lines on what differs from today.**

Then ask once whether the wireframe is right. **A yes ends this skill. It is not a go for anything**: `/product:design` still shows its own preview and asks.

## What a recommendation rests on

Every recommendation ends with one of these, so taste is never taken for a rule:

| It rests on | Write |
|---|---|
| A criterion | The criterion's id in brackets, `[way-out]`, and in a few words what it says |
| The spec, or how this product already does it | Which entry, or which screen |
| Neither | `preference` |

- **An option that breaks a criterion may still be offered, with that said beside it**: which one it breaks, and what a person using the screen would run into. The choice is the person's. If they take it, the table says so, and the review will report it unless it is recorded there as an exception
- Do not stretch a criterion to win an argument. If it does not apply to this screen, the recommendation is a preference
- A criterion settles what is wrong, seldom what is best. Two options that both keep it are chosen between on other grounds

## Drawing in text

- **Words inside a box are plain English letters**, or single letters explained outside it. A Korean, Japanese or Chinese character takes two columns, and every right-hand edge after it moves
- Make the lines with a short script instead of counting columns
- A size is an estimate, and says so
- In the tree, vertical lines only at the left edge

## Nothing is saved, on purpose

Each part has a place of its own once it is agreed. A copy kept beside it is one nobody updates.

```
decision table   ->  the spec                   /product:prd
each moment      ->  a screen in the file       /product:design
tree             ->  the arrows                 /product:design
```

`/product:design` goes on from a wireframe agreed in the same conversation. In a later one it asks again, since a direction from last week is worth a moment's check. Anyone who needs the sketch elsewhere can copy it from the conversation.

## The report

```
[read]       the screen and the spec it started from
[settled]    the decision table
[moments]    the pictures and the tree
[differs]    what changes from today
[open]       what was put off, and the spec entry it belongs to
[next]       what can go to /product:design now, and what has to be settled first
```

## Connections

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

## Constraints

- **Nothing is written**: not to the design file, not to disk, not to a page
- One decision per question, with a recommendation and what it rests on
- **Never show a value as decided that the person did not decide.** A value put in to make the picture readable is marked as an example
- Never draw only the screen at rest. It changes when somebody touches it
