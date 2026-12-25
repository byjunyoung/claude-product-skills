# Bind — typed colours onto tokens

Two scripts in `${CLAUDE_PLUGIN_ROOT}/_common/scripts/`. `audit-tokens.js` finds, `token-bind.js` binds, and both leave the same colours alone, so nothing is bound that the scan did not list. Their full input and return shapes are in the comment at the head of each file; read it before the first call.

```
scan ──> choose a token for each colour ──> dry run ──> preview ──> go ──> bind ──> scan again
                                              ^            |
                                              +-- changes accepted, layer by layer
```

## 1. Scan

`audit-tokens.js` with `const MODE = "collect";`, and `const SECTION = "<id>";` for one section. Of what it returns:

- `unbound` — one row per colour and use, with how many, where, its `grade`, and `tokens`: the ones that may go there
- `inInstance` — colours inside components. Not repaired here: they are reported, with where the component lives
- `collections` — which library the page's tokens come from, most used first
- `note` — print it

**Which library**: the one `design_system.library` names. On `auto`, the one in the top `collections` row, not one that is merely connected: a file moving between two versions has both. For names, and for tokens nobody has used here yet, `search_design_system`; it gives names and never colours.

## 2. Choose

| Grade | Means | Do |
|---|---|---|
| 1 | The same colour and opacity as a token that may go there | Propose it |
| 2 | Close, or the same colour at another opacity | Show both colours. **Never bound without the person accepting it** |
| 3 | Nothing close, or its tokens are for another use | Report it. It may be a colour that needs a token, or one that should not be here |

- Offer only keys in the row's `tokens`. Others are for another use, a border's for a text, and are refused
- Two tokens that look alike and mean different things: say what each means, and ask
- A token is known by the colour this file shows for it, not by its name

## 3. Dry run, preview, go

1. `token-bind.js` with `const MAPPING = [{ hex, variableKey }, …];` and `const DRY_RUN = true;`. It must be given: without it the script stops.
2. Some layers come back as `skip` with a `change`: the colour would look different there, for one because that screen is in another mode. Ask about those layers by name. For the ones accepted, add `{ hex, variableKey, accept: true, nodes: [ids] }` after the plain entry.
3. Dry run again. **The preview is this result**: each colour and its token with how many, every visible change layer by layer, every token marked `unchecked` (not in this file yet, so what it looks like is not known), and what stays as it is.
4. After the go, run **the `mapping` that dry run returned**, unchanged, with the same `SECTION` and `const DRY_RUN = false;`. It names every layer, so nothing drawn since is touched, and an accepted change that would now look different from the preview is skipped.

A large page is split by section or by colour, each part with its own dry run, preview and go.

## 4. Check

- Scan again in the default mode. No colour that was mapped is left, but for the layers in `skipped`
- `bound` matches the preview's `wouldBind`, plus the `unchecked` ones that turned out to fit. Any other difference is in `skipped`, with its reason; one that is not is a fault to report
- `changed` lists what looks different now, and each was accepted

Reported and left: colours inside components, colours that come from a style, arrows, labels and stubs, hidden layers, excluded sections.
