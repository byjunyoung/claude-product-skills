# The GIF of a change

Read by `SKILL.md`, step 4. One for each entry, of the running screen: the release's own build before it is out, the live page afterwards. No sound, and no text laid over it.

## What it shows

- **The change and nothing else.** Start one step before it, on the screen a person knows; do it; stay on the result for a second. `whats_new.recording_seconds` is the shortest and the longest it may be
- **One thing per GIF.** Two changes are two entries
- What was there before is not shown. The line *What changes* says it
- A window of about 1200 by 750, or as wide as a phone where that is where it is used. On a wide page a smaller window does more than a larger picture

## Before it

- Follow *Access* and *Data handling* in `${CLAUDE_PLUGIN_ROOT}/_common/verification.md`. **On a server others share, writes are refused first**, by the script there, and a save is shown as far as its answer allows: the filled form, the press, or the dialog that is then cancelled. A change that only shows after a real save needs a test account and a go for that one record
- Only test data in the picture. A real name or address on the screen: another screen, or another account
- The person signs in. Never type a password for them

## Making it

**With a script**, for a page that needs no login, or where the person signs in in the window it opens (`--window`, then a `wait`). Nothing is installed for it:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/browser.py steps.json
```

```json
[{"open": "http://127.0.0.1:8000/shops.html"}, {"size": [1200, 750]},
 {"record": "1-online-orders.gif"},
 {"click": "text=Online orders"}, {"wait": "document.body.innerText.includes('Orders are off')"},
 {"stop": true}]
```

Go through the steps once without `record`. `{"pause": 1.5}` holds a picture that has to be read, or makes a short one long enough. The script slows them down so that they can be followed, puts a ring where it is pressed, and prints how long it came out.

**With the connected browser** (`gif_creator`), where its login is needed: start, a screenshot, the steps, a screenshot, stop, export with `download` on, the click marks on, and the labels, the progress bar and the watermark off. It keeps the last 50 pictures only. The file lands in the browser's download folder: move it. A browser on another computer puts it there, so use the script.

**On a phone, in an app, or behind something neither can reach**: ask the person for a recording, and say what to do in it, step by step. One that is a video is turned into a GIF where `ffmpeg` is there; otherwise ask for a GIF.

## Afterwards

- **Look at it.** The first picture, the middle and the last: nothing cut off, nothing private, the change plain to see
- Over 5 MB: shorter first, then `"width": 720`
- The file is named `<number>-<short name>.gif`, and the text in its brackets says what happens in it, for somebody who cannot see it
- Say what was typed or saved on the server, or that nothing was

**It cannot be made**: the entry has the line `GIF missing: <what is in the way>` in its place, and the check fails on it. That is meant. Ask for what is missing, and finish the notes then.
