#!/usr/bin/env python3
"""No connection is a condition: every one a skill may call has a row saying what stands in for it.

The table in _common/connections.md is compared with the tools each SKILL.md allows, both ways, and the
READMEs' tables with that one. Whether the stand-in works is judged work, and proved by the runs.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
P = REPO / "plugins/product"
failures = []


def check(name, ok, detail=""):
    if not ok:
        failures.append(name)
    print(("ok    " if ok else "FAIL  ") + name + (f"  — {detail}" if detail and not ok else ""))


text = (P / "_common/connections.md").read_text(encoding="utf-8")
rows = {}
for line in text.splitlines():
    m = re.match(r"\| \*\*.+?\*\*.*?\(`([\w-]+)`\) \| (.+?) \| (.+?) \| (.+?) \|$", line)
    if m:
        rows[m[1]] = (set(re.findall(r"`([a-z-]+)`", m[2])), m[4].strip())
check("the table has rows", len(rows) >= 5, str(rows))
check("every row says what stands in", all(r[1] for r in rows.values()))

used, skills = {}, {}
for f in sorted((P / "skills").glob("*/SKILL.md")):
    s = f.read_text(encoding="utf-8")
    skills[f.parent.name] = s
    tools = re.search(r"^allowed-tools:(.*)$", s, re.M).group(1)
    for t in re.findall(r"mcp__([\w-]+?)__", tools):
        t = re.sub(r"^claude_ai_|^plugin_figma_", "", t)
        used.setdefault(t, set()).add(f.parent.name)
check("a connection a skill may call is in the table", set(used) <= set(rows), str(set(used) - set(rows)))
for c in sorted(used):
    check(f"{c}: the skills named are the skills that may call it", rows.get(c, (set(),))[0] == used[c],
          str(rows.get(c, (set(),))[0] ^ used[c]))
check("a row names only skills there are", all(r[0] <= set(skills) for r in rows.values()))
missing = [n for n, s in skills.items() if "_common/connections.md" not in s]
check("every skill points at it", not missing, str(missing))

names = {"figma": "Figma", "gh": "GitHub", "Notion": "Notion", "Slack": "Slack", "Google_Calendar": "Google Calendar"}
for readme in ("README.md", "README.ko.md"):
    r = (REPO / readme).read_text(encoding="utf-8")
    for key, label in names.items():
        m = re.search(rf"^\| \*\*{label}\*\*.*?\| ((?:`[a-z-]+` ?)+) \|", r, re.M)
        got = set(re.findall(r"`([a-z-]+)`", m[1])) if m else set()
        check(f"{readme}: {label} names the same skills", got == rows.get(key, (set(),))[0], str(got ^ rows.get(key, (set(),))[0]))

print()
print("FAIL" if failures else "ALL PASS")
sys.exit(1 if failures else 0)
