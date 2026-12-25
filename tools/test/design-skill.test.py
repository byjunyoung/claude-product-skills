#!/usr/bin/env python3
"""What the documents of /product:design promise, checked where a machine can.

    python3 tools/test/design-skill.test.py
"""
import re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
P = REPO / "plugins" / "product"
D = P / "skills" / "design"
SCRIPTS = P / "_common" / "scripts"
failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


NAMES = ("SKILL.md", "stub.md", "screen.md", "wire.md", "bind.md", "repair.md")
docs = {n: (D / n).read_text(encoding="utf-8") if (D / n).exists() else "" for n in NAMES}
s = docs["SKILL.md"]
everything = "\n".join(docs.values())
check("the six documents exist", all(docs.values()), str([n for n in NAMES if not docs[n]]))
check("SKILL.md is 200 lines or fewer", 0 < s.count("\n") <= 200, str(s.count("\n")))
desc = re.search(r"^description:\s*(.*)$", s, re.M)
check("the description is 500 characters or fewer and lists its triggers",
      bool(desc) and len(desc.group(1)) <= 500 and 'Triggers - "/product:design"' in desc.group(1), str(len(desc.group(1)) if desc else 0))
check("has both invoke sections", "## When to invoke" in s and "## When NOT to invoke" in s)
check("names its five companions", all(n in s for n in NAMES[1:]))
check("no old plugin names", not re.search(r"/(fig|pm):|figma-conventions|pm-conventions", everything))
SKILLS = {p.parent.name for p in (P / "skills").glob("*/SKILL.md")}
named = set(re.findall(r"/product:([a-z-]+)", everything))
check("names only skills there are", named <= SKILLS, str(named - SKILLS))
tools = re.search(r"^allowed-tools:\s*(.*)$", s, re.M)
WANT = ("Skill", "Read", "Bash", "use_figma", "get_metadata", "get_screenshot", "search_design_system", "whoami")
check("allowed-tools has what the work needs", bool(tools) and all(re.search(rf"\b(mcp__\w+__)?{w}\b", tools.group(1)) for w in WANT))

# Every `${CLAUDE_PLUGIN_ROOT}` path resolves; verify.py looks at SKILL.md only.
paths = set(re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", everything))
check("every plugin path resolves", paths and all((P / x).exists() for x in paths), str([x for x in paths if not (P / x).exists()]))

# A row or sentence that names a script and calls a function of it: the function is there.
defined = {f.name: set(re.findall(r"^(?:async )?function (\w+)", f.read_text(encoding="utf-8"), re.M)) for f in SCRIPTS.glob("*.js")}
every = set().union(*defined.values())
called = set(re.findall(r"`(\w+)\([^`]*\)`", everything)) - {"whoami", "clone", "getNodeByIdAsync"}
check("every function a document calls exists", called and called <= every, str(called - every))
for name in ("stub.md", "wire.md"):
    table = [l for l in docs[name].split("\n") if re.match(r"\| `\w+\(", l)]
    script = {"stub.md": "prep-ops.js", "wire.md": "arrow-build.js"}[name]
    fns = {re.match(r"\| `(\w+)\(", l).group(1) for l in table}
    check(f"{name} lists the functions of {script}", fns and fns <= defined.get(script, set()), str(fns - defined.get(script, set())))

# A rule stated twice drifts. Each of these belongs to one document.
ONCE = {
    "SKILL.md": ["**A run is finished when", "**A new screen nothing links to**", "`pages.readonly`"],
    "stub.md": ["**Never 0", "**Drawn once, on the common page", "`naming.required_states`"],
    "screen.md": ["**One kind of annotation", "`pages.canonical`", "**The spec**"],
    "wire.md": ["**A state line never bends", "**As many arrows in a call"],
    "bind.md": ["**Never bound without the person accepting it"],
}
for home, sentences in ONCE.items():
    for text in sentences:
        where = [n for n in NAMES if text in docs[n]]
        check(f"stated once, in {home}: {text.strip('*`')}", where == [home] or (text.startswith("`") and home in where and len(where) == 1), str(where))

html = (D / "html.md").read_text(encoding="utf-8") if (D / "html.md").exists() else ""
check("without Figma the same five works are done in an HTML file", "[`html.md`](html.md)" in s and all(f"| `{w}` |" in html for w in ("stub", "screen", "wire", "bind", "repair")))
tags = set(re.findall(r'"(\[[a-z ]+\])"', (SCRIPTS / "lib/html-design.py").read_text(encoding="utf-8") + (SCRIPTS / "html-measure.js").read_text(encoding="utf-8").replace("'", '"')))
check("every finding about an HTML design has its repair", tags and all(f"`{t}`" in html for t in tags), str([t for t in tags if f"`{t}`" not in html]))
check("the review it runs is of the design alone", s.count("`track: design`") == 2)

print()
if failures:
    print(f"{len(failures)} failed — " + ", ".join(failures)); sys.exit(1)
print("draw skill · PASS")
