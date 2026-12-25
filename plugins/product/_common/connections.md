# Connections: none is needed, and what each adds

Every skill finishes its work with files in the project's folder and nothing connected. A connection makes a step better or saves one. It is never a condition, and nobody is asked to set one up before starting.

## What each adds

| Connection | Skills | With it | Without it |
|---|---|---|---|
| **Claude in Chrome** (`claude-in-chrome`) | `design` `review` `prototype` `code` `qa` `slides` `release-notes` | Claude opens the page, presses it, measures it and takes the pictures | *No browser connected*, below |
| **Figma** (`figma`) | `design` `review` `prototype` `code` `qa` `slides` `wireframe` `prd` `task` | Designs are read and drawn where the team keeps them | An HTML file, or pictures: `design-source.md` |
| **Notion** (`Notion`) | `prd` `task` `review` `design` `wireframe` `qa` `worklog` `release-notes` | Specs, tasks and release notes are kept in Notion | Markdown files in the folder |
| **Slack** (`Slack`) | `prd` `task` `qa` `worklog` `release-notes` | A thread is read from its link; the log has the day's messages | The thread is pasted. The log says chat was not read |
| **Google Calendar** (`Google_Calendar`) | `worklog` | The log has the day's meetings | The log says the calendar was not read |
| **The `gh` command** (`gh`) | `task` `code` `prototype` `review` `qa` `worklog` `release-notes` | Tasks become issues; a pull request is opened | Tasks stay files. The branch is there, and the text of the pull request beside it |

**Worth having first: the browser, and only that.** It is the one connection whose work nothing else does as well. The others are worth it where the team already keeps its work there, and not otherwise.

## Three cases

**Nothing names it.** Use the right-hand column. One line says so where it changes what the person gets; it is not a warning, and not repeated.

**The request has a link that cannot be opened.** Say which one, and offer both ways on: connect it, or paste or export what is behind it. Go on with everything that does not rest on it. Never guess what a link says.

**The settings name it, and it does not answer.** The team keeps its work there, so a file written here in its place is a second copy nobody knows of. Say so before the work starts, and offer:

1. Connect it, and go on
2. Write a file in the folder this time. The report then names the file, and says that the team's own place does not have it yet

With nobody there to ask, what would be read is skipped and named, and what would be written goes into a file, by 2.

## No browser connected

The same holds for one that is connected and is on another computer: a page served here does not open in it (*A browser on another computer*, `verification.md`).

In this order, and the report says which it was:

1. **A browser installed on this computer**, driven by a script that ships here. Chrome, Chromium, Edge or Brave, with an empty profile of its own, closed at the end. It opens, presses, types, measures, saves pictures and records GIFs. Nobody can watch it, and the report says so

   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/browser.py steps.json
   ```

   The steps are a list: `[{"open": "http://127.0.0.1:8000/page.html"}, {"click": "text=Save"}, {"shot": "saved.png"}]`. `--help` names them all. It has no logins: for a page that needs one add `--window`, and a `wait` of a few minutes for what shows that the person has signed in there. Exit 3 means there is no such browser
2. **The person.** One step at a time: what to press, and what should be seen. They say what they saw, or paste a picture. The verdict is given on that, and marked *seen by the person*
3. **Not verified**, with the reason. What can be read from the file itself is still checked
