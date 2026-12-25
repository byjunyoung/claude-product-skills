#!/usr/bin/env python3
"""What the documents of /product:worklog promise, checked where a machine can.

    python3 tools/test/worklog-skill.test.py
"""
import os, re, subprocess, sys, tempfile
from pathlib import Path
import yaml
from skill_docs import P, Skill

k = Skill("worklog")
k.common(["daily.md", "review.md"])
daily, review = k.docs.get("daily.md", ""), k.docs.get("review.md", "")
k.check("it may be called by speaking, as its triggers say", k.text and "disable-model-invocation" not in k.text)
k.check("the review can ask, the daily never does",
        "AskUserQuestion" in k.tools() and daily and "AskUserQuestion" not in daily and "Never ask" in daily)
k.check("it writes to no other system", k.tools() and not [t for t in k.tools() if re.search(r"send|create|update|delete|draft", t)])

sections, rsections = k.block("worklog.sections"), k.block("worklog.review.sections")
k.check("sections are maps from a fixed key to a heading", isinstance(sections, dict) and isinstance(rsections, dict))
if isinstance(sections, dict) and isinstance(rsections, dict):
    k.check("the team's tasks and company work are off by default", sections["team_tasks"] is None and rsections["company"] is None)
    k.check("every daily section has a rule, by its key", not [s for s in sections if f"| `{s}` |" not in daily],
            str([s for s in sections if f"| `{s}` |" not in daily]))
    k.check("every review section has a rule, by its key", not [s for s in rsections if f"| `{s}` |" not in review],
            str([s for s in rsections if f"| `{s}` |" not in review]))
quiet = [x for x in k.keys("worklog") if not x.startswith(("worklog.sections.", "worklog.review.sections.")) and x not in k.all]
k.check("every shipped log setting is named", not quiet, str(quiet))
k.check("what counts as finished comes from the settings", k.block("task").get("done_statuses") == ["Done", "Closed"]
        and "task.done_statuses" in daily and "task.done_statuses" in review)

# --- a later run keeps what the person typed: the documented comparison is run ---
m = re.search(r"```bash\n(cp [^\n]*)\n```.*?```bash\n(diff [^\n]*)\n```", daily, re.S)
k.check("the file is copied before it is changed, and compared after", m is not None)
if m:
    with tempfile.TemporaryDirectory() as t:
        day, old = Path(t, "day.md"), Path(t, "before.md")
        sub = lambda c: c.replace("{file}", str(day)).replace("{before}", str(old))
        typed = "- [Button](https://t.example/1) in progress, the operations lead said it is urgent"
        day.write_text(f"## My tasks\n\n{typed}\n- a plain line\n", encoding="utf-8")
        subprocess.run(sub(m[1]), shell=True, check=True)
        day.write_text("## My tasks\n\n- [Button](https://t.example/1) done\n- a plain line\n- new\n", encoding="utf-8")
        lost = subprocess.run(sub(m[2]), shell=True, capture_output=True, text=True).stdout
        k.check("words typed after a linked line show up as lost", typed in lost, lost)
        k.check("a line that stayed, and a new one, do not", "plain" not in lost and "new" not in lost, lost)
k.check("only values are changed in a linked line", "updated in place" not in daily and re.search(r"only the values", daily) is not None)

# --- every tool the shipped settings name has its calls ---
for role in ("calendar", "chat"):
    env = dict(os.environ, HOME=tempfile.gettempdir(), PYTHONPATH=str(Path(yaml.__file__).parents[1]))
    r = subprocess.run([sys.executable, str(P / "_common/scripts/lib/adapter.py"), "--kind", "sources", "--type",
                        k.block("sources")[role + "_type"], "--role", role], capture_output=True, text=True, env=env)
    k.check(f"the shipped {role} type has an adapter", r.returncode == 0, r.stderr[:200])
k.check("no channels set means chat is skipped whole", re.search(r"chat_channels`[^.]*null[^.]*skip", daily) is not None)
k.check("a status is compared with an earlier day", "before the day" in daily)
k.check("what was not read is not a zero", "not read" in daily and "`null`" in daily.split("## 5.")[1])
k.check("the first run does not fill earlier days", "no earlier file" in daily)
k.check("the review writes after the go", -1 < review.find("(go / changes)") < review.find("On go"))
k.done()
