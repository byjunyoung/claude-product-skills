#!/usr/bin/env python3
"""What the document of /product:wireframe promises, checked where a machine can.

    python3 tools/test/wireframe-skill.test.py
"""
import re, sys
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "plugins" / "product"
f = P / "skills" / "wireframe" / "SKILL.md"
s = f.read_text(encoding="utf-8") if f.exists() else ""
failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


check("SKILL.md is there, 200 lines or fewer", 0 < s.count("\n") <= 200, str(s.count("\n")))
desc = re.search(r"^description:\s*(.*)$", s, re.M)
check("the description is 500 characters or fewer and lists its triggers",
      bool(desc) and len(desc.group(1)) <= 500 and 'Triggers - "/product:wireframe"' in desc.group(1))
check("has both invoke sections", "## When to invoke" in s and "## When NOT to invoke" in s)
check("no old plugin names", s and not re.search(r"/(fig|pm):|figma-conventions|pm-conventions|borrow-pm", s))
skills = {p.parent.name for p in (P / "skills").glob("*/SKILL.md")}
check("names only skills there are", s and set(re.findall(r"/product:([a-z-]+)", s)) <= skills)
paths = set(re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", s))
check("every plugin path resolves", paths and all((P / x).exists() for x in paths), str(paths))
tools = re.search(r"^allowed-tools:\s*(.*)$", s, re.M)
check("allowed-tools has nothing that writes to Figma or a file",
      bool(tools) and not re.search(r"use_figma|generate_|create_|\bWrite\b|\bEdit\b", tools.group(1)))
order = [s.find(x) for x in ("criteria.py", "## The shape")]
check("the criteria are read before the first decision", -1 < order[0] < order[1], str(order))
check("a recommendation names its criterion or says it is a preference", "`preference`" in s and "criterion's id" in s)
check("an option that breaks a criterion says so", "breaks" in s)
check("acceptance is not a go", "not a go" in s)

# Triggers are owned by one skill each.
said = {}
for p in (P / "skills").glob("*/SKILL.md"):
    line = re.search(r"^description:.*?Triggers - (.*)$", p.read_text(encoding="utf-8"), re.M)
    for t in re.findall(r'"([^"]+)"', line.group(1) if line else ""):
        said.setdefault(t.lower(), []).append(p.parent.name)
check("no two skills share a trigger", not [t for t, w in said.items() if len(w) > 1], str({t: w for t, w in said.items() if len(w) > 1}))

print()
if failures:
    print(f"{len(failures)} failed — " + ", ".join(failures)); sys.exit(1)
print("wireframe skill · PASS")
