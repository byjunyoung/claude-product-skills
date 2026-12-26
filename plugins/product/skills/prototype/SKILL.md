---
name: prototype
description: Makes one page you can press and type into, where input, checks, saving and errors really work, from a Figma design, an HTML design, pictures or a spec entry, and proves it in a browser. Triggers - "/product:prototype", "make a working prototype", "make this design clickable", "let me try this flow", "프로토타입 만들어줘", "시제품 만들어줘", "실제로 눌러보게 해줘", "클릭되게 만들어줘".
allowed-tools: AskUserQuestion, Bash, Read, Write, Edit, Glob, Grep, Skill, mcp__plugin_figma_figma__get_design_context, mcp__plugin_figma_figma__get_screenshot, mcp__plugin_figma_figma__get_metadata, mcp__plugin_figma_figma__get_variable_defs, mcp__plugin_figma_figma__create_session, mcp__plugin_figma_figma__use_figma, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__tabs_close_mcp, mcp__claude-in-chrome__browser_batch, mcp__claude-in-chrome__javascript_tool, mcp__claude-in-chrome__read_console_messages
---

# product:prototype — a page that works

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own: stop and say the whole plugin is needed, rather than improvising what the scripts do.

One HTML file that opens on a double click. It is close to the design in looks, exact in words, and behaves for real. For a pixel-exact show, use pictures of the design instead.

| Document | Holds | Read |
|---|---|---|
| [`${CLAUDE_PLUGIN_ROOT}/_common/from-design.md`](../../_common/from-design.md) | What counts as done, reading the design, proving it in a browser | before starting |
| [`page.md`](page.md) | What the page has to do, its pictures, where it goes, publishing | before building |

## When to invoke

- The way a screen or a flow behaves has to be felt, shown or tried by somebody
- A usability test of `/product:research` needs something to press. What its tasks touch has to work; the rest may be still

## When NOT to invoke

- Putting a design into the product's own code → `/product:code`
- Changing the design itself → `/product:design`; agreeing on a direction → `/product:wireframe`
- Comparing what is on a server with its design → `/product:qa`

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py <fileKey or the HTML design's path, where there is one>
```

A non-zero exit prints one line; show it and stop.

## Procedure

The four steps of `from-design.md`, with `page.md` as the third.

## Ends with

**Last, `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`**, with the design or the spec open beside the page.

Where it is, what was operated and what it showed, what is left out, what was interpreted or estimated, wording that looks wrong in the design, and what the spec does not have.
