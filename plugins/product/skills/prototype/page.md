# prototype — a page that works

One HTML file: styles, script and pictures inside it, no address it loads from, the computer's own fonts. It opens on a double click. Close to the design in looks, exact in words and behaviour. For a pixel-exact show, use pictures of the design instead.

Settle as well: one flow or all (one core flow is worth more), whether what is made is still there after a reload (for anything that creates, yes, until the tab is closed), and the width.

## Building

- **One object holds the truth.** A choice that changes something else, or a new row, draws the screen again; typing only updates the object, or the cursor is lost
- One listener on the page, by `data-action` and `data-field`
- Saving checks everything, marks what is wrong beside its field and goes to the first. Where the design leaves the rules or the wording open, only the checks without which the page makes no sense, with stand-in wording, named at the end as yours. A combination that is not allowed cannot be chosen, and is checked again on saving
- What was saved appears in the list. Dialogs are there where one is drawn, and open from the control that makes sense. **One that no control opens** in the design is joined to the nearest control with that meaning, and named at the end as a guess; with none near, it opens by address, as below
- Example rows are the design's own. A form opens as its `Default` is drawn. A new row's date is today's, in the form the examples have
- **What a still design cannot say** is settled plainly, and named at the end in one line as yours: search while typing, capitals and accents ignored; a message until the next thing is done; grey rows for half a second
- A state no press leads to, such as empty, loading or an error, opens by an ending of the address (`#empty`). Say which there are. It is for looking at: it leaves what was saved in the ordinary page as it was, and what is done there is not kept
- **Text a person types is put in as text** (`textContent`), never as markup
- Colours, gaps and corners are named once, at the top

## Pictures

`figma:figma-design-to-code` says not to put pictures inside the code. That is for a repository; in this one file they go inside.

Pictures: each node `image-fills.js` listed, whole, so that what is laid over it comes along, saved from `get_screenshot`. Icons and drawings: the files whose addresses `get_design_context` gives, saved at once, since the addresses expire. Write `__IMG_<NAME>__` where it goes, with the right ending on each file (`.png`, `.svg`), then put them in by script, **into a copy**: the source with its placeholders is kept beside it, in a temporary folder, since the script writes over the file it is given and the next change is made in the source. Typing the data by hand wastes a session:

```bash
python3 - <page.html> __IMG_MAP__=map.png __IMG_PHOTO__=photo.png <<'PY'
import base64, mimetypes, pathlib, re, sys
page = pathlib.Path(sys.argv[1]); s = page.read_text(encoding="utf-8")
for pair in sys.argv[2:]:
    token, name = pair.split("=", 1)
    if token not in s: sys.exit(f"not in the page: {token}")
    s = s.replace(token, f"data:{mimetypes.guess_type(name)[0] or 'image/png'};base64," + base64.b64encode(pathlib.Path(name).read_bytes()).decode())
left = re.findall(r"__IMG_\w+?__", s)
if left: sys.exit(f"no picture given for: {', '.join(left)}")
page.write_text(s, encoding="utf-8")
PY
```

A picture that is left out is asked about first.

## Where it goes

`tools.proto_output_dir`, as `<name>-prototype.html`, the name of the feature in short English words. Null: ask. Show the path. A file that is there already is another version of somebody's: ask before replacing it.

The page has `<link rel="icon" href="data:,">`, or the console shows an error for a missing icon. The browser tools do not open a file directly: serve its folder with `python3 -m http.server <port> --bind 127.0.0.1`, and stop that server afterwards.

## Publishing

Only when asked, and never offered as a next step. `tools.proto_publish.repo` at null: it stays here; ask where it should go.

1. Preview: the repository, the address, **who can open it there** (`tools.proto_publish.visibility`; null reads as `private`), what is on the screens that is not public yet, and the card added to `tools.proto_publish.landing` (null: none). A repository whose real visibility differs from the setting stops this: `gh repo view <repo> --json visibility`. Private does not always make the published page private, so say what the host does. Close with `shall I proceed? (go / changes)`. An earlier go covers an earlier version only
2. Bring the copy at `tools.proto_publish.local` up to date (null: clone it into a temporary folder), put the file in `<short-english-name>/index.html`, add the card in the form of its neighbours, commit those files only
3. `tools.proto_publish.account` may differ from the active one (null: the active one). `gh auth switch` changes it for the whole computer, so switch, `git push` and switch back in one command, back also when the push failed
4. Read it back at `tools.proto_publish.pages_url`, which can take a few minutes. Null: skip that, and say so
