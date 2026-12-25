#!/usr/bin/env python3
"""What the documents of /product:log promise, checked where a machine can.

    python3 tools/test/log-skill.test.py
"""
import re
from skill_docs import Skill

k = Skill("log")
k.common(["daily.md", "review.md"])
daily, review = k.docs.get("daily.md", ""), k.docs.get("review.md", "")
k.check("it may be called by speaking, as its triggers say", k.text and "disable-model-invocation" not in k.text)
k.check("the review can ask, the daily never does",
        "AskUserQuestion" in k.tools() and daily and "AskUserQuestion" not in daily and "Never ask" in daily)
k.check("it writes to no other system", k.tools() and not [t for t in k.tools() if re.search(r"send|create|update|delete|draft", t)])

sections, rsections = k.block("log.sections"), k.block("log.review.sections")
k.check("sections are maps from a fixed key to a heading", isinstance(sections, dict) and isinstance(rsections, dict))
if isinstance(sections, dict) and isinstance(rsections, dict):
    k.check("the team's tasks and company work are off by default", sections["team_tasks"] is None and rsections["company"] is None)
    k.check("every daily section has a rule, by its key", not [s for s in sections if f"| `{s}` |" not in daily],
            str([s for s in sections if f"| `{s}` |" not in daily]))
    k.check("every review section has a rule, by its key", not [s for s in rsections if f"| `{s}` |" not in review],
            str([s for s in rsections if f"| `{s}` |" not in review]))
quiet = [x for x in k.keys("log") if not x.startswith(("log.sections.", "log.review.sections.")) and x not in k.all]
k.check("every shipped log setting is named", not quiet, str(quiet))
k.check("what counts as finished comes from the settings", k.block("task").get("done_statuses") == ["Done", "Closed"]
        and "task.done_statuses" in daily and "task.done_statuses" in review)
k.check("a later run keeps what the person typed", "typed by hand" in daily)
k.check("no channels set means chat is skipped whole", re.search(r"chat_channels`[^.]*null[^.]*skip", daily) is not None)
k.check("the first run does not fill earlier days", "no earlier file" in daily)
k.check("the review writes after the go", -1 < review.find("(go / changes)") < review.find("On go"))
k.done()
