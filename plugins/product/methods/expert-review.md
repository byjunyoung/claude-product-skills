---
id: expert-review
group: evaluate
shows: neither
tells: why
phase: [direction, evaluate, live]
meets_users: false
run_by: claude
source: "https://www.nngroup.com/articles/ux-expert-reviews/ and https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/, read 2026-12-26"
---

## Answers

- What in this breaks a known principle?
- What can be mended before anybody's time is spent on a test?
- What is good and has to stay?

## Cannot answer

- **Whether people really stumble there.** It foretells trouble, and is wrong both ways.
- **What people need.**
- **How bad it is in numbers.**

## Needs

- Written criteria. Those of this plugin are in its `criteria` folder.
- Somebody who did not make it. For a heuristic evaluation, 3 to 5 reviewers who work apart, 1 to 2 hours each ([NN/g](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/)). Claude is one reviewer, however often it looks.
- For a spec or a design, `/product:review` does this; name its report in the study. This is for a product that is running.

## How it goes

1. Settle what is looked at, for whom, on which device.
2. Go through it once to know it.
3. Go through it again against each criterion, with a picture of each finding.
4. Give each its place, the criterion, how grave it is, and what to do.
5. Write down what works.

## Goes wrong when

- A finding has no criterion under it. That is taste.
- Everything is grave.
- It is reported as what users do.

## Leaves behind

- A record for each finding: what is there, picture, criterion. What it would do to somebody is written as a reading.
- A list of what to try with people.
