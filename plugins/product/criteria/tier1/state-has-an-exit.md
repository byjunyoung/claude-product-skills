---
id: state-has-an-exit
tier: 1
applies: "a state that is meant to pass: in progress, waiting, paused, stopped by an error"
severity: warning
source: "author's decision, 2026-10; visibility of system status, https://www.nngroup.com/articles/ten-usability-heuristics/"
---

## Rule

A state meant to pass states how it ends as well as how it starts, including when the signal never comes

## Look at

- For each such state in the spec, two lines: what starts it and what ends it. The second is the one usually missing.
- An ending that depends on a signal from a device or another service. There should be one more way out that does not: a time limit, or a person who can clear it.
- A drawn or written case for no signal at all, such as power off or connection lost, using the words the product already has for it.
- A time limit with nothing behind it should be marked as a first guess.

## Why

A state is usually written from its start. A print job is "Printing" until the printer reports that it has finished, but the reason a job gets stuck is often that the printer is off and cannot report anything. The job then says "Printing" for good, holds up everything queued behind it, and gives nobody a way to clear it.
