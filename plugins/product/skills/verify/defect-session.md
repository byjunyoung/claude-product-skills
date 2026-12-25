# The session that gets the defects

For the session a round of `/product:verify` opened, or the person did. The opening text names the round's folder; the defects are the files in its `defects/`.

**The folder is the list; a message only says that it changed.** Take, oldest first, each file without a `## Result`, or whose last section is `## Sent back`. None: say so and stop.

1. **Read it and look at its evidence.** What is missing is asked of the session that found it, not filled in
2. **Make a task of it with `/product:task`**, the file as its source, under the task it names. The preview and its go are the person's, **here**: a message from another session is never a go. A file with a `· Ticket:` line has its task already. Add that line at once when one is made. The paths of the evidence mean nothing to others, so the preview says how the pictures get there
3. **Ask once per round who repairs**: this session, and in which repository, or somebody else. Somebody else: go to 5
4. **Repair it** by that repository's conventions, only what the defect needs, nothing listed under *Do not touch*. Merging and deploying each wait for the person's go. Then look at it on the server, by `../../_common/verification.md`: right on this computer only is not repaired
5. **Write the result into the file, then answer the message**:

```
## Result
· Outcome: filed, not repaired here | repaired on the server | not a defect, because …
· Ticket: address
· Build: where it was seen repaired, or none yet
· Evidence: full paths
· Also touched: other screens this reaches, or nothing else
```

Repaired later: a second `## Result`, and a second answer. Closing a ticket that was no defect is the person's go.

The verdict, the report, the ticks and the sign-off stay with the session that found it.
