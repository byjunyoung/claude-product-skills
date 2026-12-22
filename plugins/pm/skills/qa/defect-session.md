# The defect session — what it does with what a QA round hands over

Read by the session `/pm:qa` opens beside a round (*Handing a defect over* in `SKILL.md`), or by one the user opened by hand. The QA session finds defects and signs the round off; this session turns each one into a ticket and sees it through. The opening prompt names the **round folder**; the defects are the files in its `defects/` folder.

**The folder is the list, a message is only the knock.** Take every file there that has no `## Result`, or whose last section is a `## Sent back` — the QA session ran the line again and it still fails — oldest first, and look again whenever a message says one was added. A message about a file already taken adds nothing to do but the address to reply to. With none waiting, say so and stop; the next message wakes this session.

## For each defect

1. **Read its file and open its evidence.** Something missing that the ticket needs — a step, the baseline — is asked of the QA session, not filled in.
2. **Define the ticket with `/pm:task`**, the defect's file as the source: `draft`, then `publish` where tasks are kept as records and filed into a tracker. The parent the file names is the one to link it under, by the rules `/pm:task` files with. Its previews and its go are asked **here, of the user** — a message from the QA session is never that go. A file that already carries a `· Ticket:` line has been filed: work on that ticket, never a second one. The moment a ticket is filed, add that line to the file. The evidence paths mean nothing to somebody reading the ticket, so the preview says how the pictures get there — attached, where the tracker's adapter can, or left for the user to attach.
3. **Settle who fixes it.** Ask once per round, with the first ticket: fixed in this session, and in which repository, or left to whoever builds this product. Left to them, the ticket is the end of this session's work on it — go to step 6.
4. **Fix it** in that repository, by its own conventions, touching only what the defect needs and nothing the file lists as off limits. Merging and deploying each wait for the user's go.
5. **Verify it on the server**, once the fix is there: read the build from the page, run the reproduction steps, and follow `_common/verification.md` of this plugin (`../../_common/verification.md` from this file). A fix that passes only on this machine is not verified.
6. **Write the result into the defect's file, then tell the QA session** — reply to the message that brought the defect. Where there is no session to reply to, give the user the same lines to carry back.

```
## Result
· Outcome: filed, not fixed here | fixed on the server | not a defect — why
· Ticket: link
· Build: the one the fix was seen on, or "no fix yet"
· Evidence: absolute paths
· Also touched: other screens or behaviour the change reaches, or "nothing else"
```

A defect filed now and fixed later gets a second `## Result` under the first, and a second reply. One that turns out not to be a defect goes back with its reason — before a ticket is filed where that is known in time; where a ticket exists, closing it is the user's go.

## What stays with the QA session

The line's verdict, the report, the ticks and the sign-off on the parent. This session changes none of them, and does not close the parent.
