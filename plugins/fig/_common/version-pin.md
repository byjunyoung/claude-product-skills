# Pinning a named version

Used by `/fig:handoff` (Step 3) and `/fig:sync` (Step 6) to save a version, and by `/fig:design-qa` to
read a pinned one back as an image (*Reading a pinned version as an image*, below). Read the saving steps when
`handoff.version.enabled` is set, or when `sync.named_version` is not `null`. With either off, no
version is saved and those steps do not run.

**A named version is a moment in the file.** Without one, every later edit silently moves what
"matches the design" means. Figma's named versions are a snapshot of the whole file, so every
section handed over in one run shares the label and differs only in the node. Nothing is copied,
and no frozen duplicate of the file exists to fall out of date.

## Why it goes through the web app

`use_figma` cannot save a version: its allowlist rejects the version API
(`"saveVersionHistoryAsync" is not a supported API`, checked on a live file with an Edit seat,
2026-08-31). The web app can, so where browser automation is available the step does not have to
be handed to a person.

## Steps

Each caller supplies two things: the **name** to save, and **how its entry is recognised** when
read back. The two callers today: handoff names it with `handoff.version.name` and recognises it
by `handoff.version.match`; sync saves `sync.named_version` (`{date}` and `{n}` filled in) and
recognises the entry by that exact title.

1. **Settle the name.** For handoff, ask which release the handover belongs to — a value the
   person has, never one inferred from the file.
2. **Preview, then go.** Show the name and say it is one entry added to the file's version history;
   the file's contents are untouched, and removing the entry's name undoes it. Nothing is saved
   before the go. **One gate:** a caller that has already shown this preview and got the go
   continues from step 3.
3. **Save it.** In the web app, signed in on the profile that owns the file: main menu →
   *File → Save to version history*, fill the name and description, save. Type the name through
   the clipboard rather than keystrokes where the label is not plain ASCII — synthesized typing
   mangles multi-byte text, and a mangled label is a pin nobody can match later. Where no browser
   is connected, or the account signed in there is the wrong one, hand it back: show the name and
   ask for it to be saved under exactly that name.
4. **Read it back**, newest first, and take the first entry the caller recognises (handoff:
   matching `handoff.version.match`; sync: the exact title it saved). The read needs a personal
   access token: mint it in Figma (Settings → Security → Personal access tokens) with the
   `file_versions:read` scope, and export it under the name `tools.figma_token_env` gives
   (default `FIGMA_TOKEN`). Resolve that name first and check the variable is non-empty **before**
   the call, so a 401 never means "no token":

   ```bash
   TOKEN_VAR=$(python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py {fileKey} \
     | python3 -c 'import json,sys; print(json.load(sys.stdin)["tools"].get("figma_token_env") or "FIGMA_TOKEN")')
   if [ -z "${!TOKEN_VAR}" ]; then echo "no token in $TOKEN_VAR"; exit 1; fi   # nothing is sent
   curl -s -H "X-Figma-Token: ${!TOKEN_VAR}" \
     "https://api.figma.com/v1/files/{fileKey}/versions?page_size=10"
   ```

   - **No token** (the variable is empty or unset — caught before the call) or **an expired or
     wrong one** (`{"status": 401, "err": "Token has expired"}`) → say which, and say so either
     way. Handoff asks for the version's link to be pasted instead; `version-id` is in its query
     string. Never carry on unpinned where the caller pins. Sync has no link to pin, so it does not
     ask for one: it reports that the entry could not be confirmed, with the title it saved
   - **Nothing matches** → it was not saved, or was saved under another name. Show what the newest
     few are actually called and stop, rather than taking the wrong entry
   - **A label with non-ASCII text** can come back as `\uXXXX` escapes, or with a syllable broken.
     Compare after normalising escapes: parse the response as JSON so the escapes turn back into
     text, and where the expected label has to be typed into the comparison, substitute a `\u`
     escape for each non-ASCII character rather than typing it — typing mangles it the same way.
     A syllable still broken after that was mangled when it was saved: name its code point, and
     treat the entry as not matching

   **Handoff only:** the entry carries the label, its `created_at` — the date in
   `handoff.version.ref` is the version's, not today's, never a substituted one — and its `id`,
   which is what a link pins with.

   **Sync only:** it hands over no link, so it only confirms the entry exists and reports its title.

## The pinned link (handoff)

Every section link handoff hands over carries the pin: `…/?node-id={id}&version-id={version id}`.

## Reading a pinned version as an image

Used by `/fig:design-qa`, so a build is judged against the design as it was handed over rather than as the
file stands now. Read-only: nothing is saved or changed.

1. Take the `version-id` from a pinned link (`…&version-id={id}`) and the ids of the frames to judge.
2. Resolve the token as step 4 does, checking it is set before the call, and ask for those frames at
   that version:

   ```bash
   curl -s -H "X-Figma-Token: ${!TOKEN_VAR}" \
     "https://api.figma.com/v1/images/{fileKey}?ids={frame id},{frame id}&version={version id}&format=png"
   ```

   The answer maps each id to a short-lived image URL; download each and use it as that frame's
   design. This call needs the `file_content:read` scope — the version list's `file_versions:read`
   alone is not enough, so a token minted only for that needs this scope added.
3. **An id that maps to `null`** — the frame did not exist at that version, or rendered nothing
   there — is read from the live file instead, for that frame alone, and named as such.
4. **No token, or anything but a 200** — a 401 or 403 (an expired or wrong token, or one without
   `file_content:read`), a 400 or 404 (a version id the file does not have) → every frame is read
   from the live file, and that is said once, with the status and Figma's `err` as they came back.

## Never

- Save a version without the go, rename one, or write a date that is not the version's own
- Carry on unpinned where handoff's pin is switched on — an unpinned handover reads as pinned to whoever
  gets it
