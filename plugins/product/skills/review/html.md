# An HTML design, or pictures

Read by `SKILL.md`, step 2, in place of `rules.md` when the design is not in Figma. `${CLAUDE_PLUGIN_ROOT}/_common/design-source.md` describes the file and how to open it. What is measured is less than in Figma, and the report says what fell away.

## An HTML file

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/html-design.py check <file> [--section "<name>"]
```

It prints `{ pass, findings, waived, notes }`, a finding being `{ tag, grade, node, msg }` with the screen's name as its node. Read the grade; print every note. A non-zero exit prints one line: show it, and the track has failed.

| Tag | Grade | Says |
|---|---|---|
| `[duplicate name]` | blocking | Two screens share a name, so nothing that names it can be trusted |
| `[membership]` | blocking | A screen in no section |
| `[arrow]` | blocking | A control leads to a screen that is not there |
| `[coverage]` | blocking | Nothing leads to this screen, or from it. Counted per screen, not per state |
| `[unbound]` | blocking where a token is that colour, a warning otherwise | A colour typed outside the tokens |
| `[naming]` · `[external]` | warning | A name off the pattern; something loaded from an address |

**In a browser** (none connected, or it cannot reach this computer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`, *No browser connected*): open the file and send `${CLAUDE_PLUGIN_ROOT}/_common/scripts/html-measure.js`. It adds `[clip]` (blocking: something is cut off or hangs over an edge) and `[overlay]` (a warning: two texts share a place). What is meant to scroll carries `data-scroll`, and what is meant to lie on top `data-over`; a mark put there to silence a finding is one.

**Missing required states** (✋) are judged as *The ✋ mark* in `rules.md` says, one of the two parts of it read here (the other is *Exceptions*), from `naming.required_states`. A kind of screen that is not in that setting, a dialog for one, has none. A screen with `data-stub` counts as missing, and its `data-open` is quoted.

**Not measured for an HTML file**: component defaults, colour modes, layer names, and the inside of a layout. Say so under *Not looked at*.

**An exception** goes under `files."<path>".lint.exceptions` or `.criteria.exceptions`, the path as it is typed from the project's folder, with the screen's name in `node`. Otherwise as *Exceptions* in `rules.md` says. A screen that was renamed leaves its exception stale: compare with `html-design.py list`.

## Pictures

No rules track: nothing in a picture can be measured. Its count line reads `not run`, with `pictures only` as the reason. Missing required states are judged, and go under *Usability*.

The usability track runs, with the file's name in place of a node id. A criterion that needs a number, a token or what a press leads to is *Not looked at*. Words are read off the picture, and the report says so.
