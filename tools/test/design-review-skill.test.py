#!/usr/bin/env python3
"""The shape of product's review skill — what its four documents have to say for the report to
come out in two tracks with a verdict.

    python3 tools/test/design-review-skill.test.py

A sentence cannot be tested for truth; these hold the parts another skill, or a person reading the
report, relies on by name.
"""
import re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
D = REPO / "plugins" / "product" / "skills" / "design-review"

failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def text(name):
    p = D / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


s, rules, u, r = (text(n) for n in ("SKILL.md", "rules.md", "usability.md", "report.md"))
check("the four documents exist", all((s, rules, u, r)))
check("SKILL.md is 200 lines or fewer", 0 < s.count("\n") <= 200, str(s.count("\n")))
check("has both invoke sections", "## When to invoke" in s and "## When NOT to invoke" in s)
check("names its three companions", all(f in s for f in ("rules.md", "usability.md", "report.md")))
everything = s + rules + u + r
check("no old plugin names", not re.search(r"/(fig|pm):", everything), str(re.findall(r"/(?:fig|pm):[\w-]+", everything)[:5]))
real = {p.parent.name for p in D.parent.glob("*/SKILL.md")}
check("names only skills there are", set(re.findall(r"/product:([a-z-]+)", everything)) <= real, str(set(re.findall(r"/product:([a-z-]+)", everything)) - real))
check("sends repairs to the skill that makes them", "/product:draw" in s)
check("nothing that writes to Figma is named", "token-bind" not in everything and "arrow-build" not in everything)
tools = re.search(r"^allowed-tools:\s*(.*)$", s, re.M)
check("allowed-tools carries the Figma read tools and no other Figma tool",
      bool(tools) and "use_figma" in tools.group(1) and "get_screenshot" in tools.group(1)
      and not re.search(r"generate_|create_new_file", tools.group(1)))

check("the three verdicts are named", all(f"`{v}`" in r for v in ("PASS", "GATE PASS", "BLOCKED")))
check("two count lines, never one",
      "rules — blocking: N · warning: N · excepted: N" in r
      and "usability — blocking: N · warning: N · excepted: N · observations: N" in r)
check("the report has its fixed parts",
      all(h in r for h in ("Rules", "Usability", "Excepted", "Stale exceptions", "Not looked at")))
check("an observation is written only on a go", "criteria.observations" in r and re.search(r"\bgo\b", r) is not None)
check("a proposed criterion is never written into the plugin", "criteria.extra_dirs" in r)

check("a finding's seven parts are listed",
      all(w in u for w in ("criterion id", "node id", "evidence", "spec entry", "grade", "recommended", "if left")))
check("observations carry no grade", "observation" in u and "no grade" in u)
check("criteria are loaded for the file", "criteria.py" in u and "<fileKey>" in u and "--locale" in u)
check("a removal is checked against the spec first", "background" in u and re.search(r"remov|hid", u) is not None)
check("what cannot be judged is said, not guessed", "not looked at" in u.lower())
check("a stale exception is listed, not counted", "stale" in u.lower())

check("the rules track keeps its severity table", "## Severity" in rules and "| `[membership]` | blocking |" in rules)
check("the colour scan is answered here", 'MODE = "collect"' in rules or 'MODE="collect"' in rules)
check("no retired setting is named", "guide_source" not in everything and "task_tracker" not in everything)

# found by the whole-step review
check("frames in no section are still read by the usability track", "in no section" in u)
check("a track that had no section to read says so", "no section" in rules and "no section" in r)
check("the language pack follows the screens' text, not the report language",
      "`<tag>` is `meta.language`" not in u and "language the screens' own text is written in" in u)
check("stale has one definition, for both tracks, and a way to check it",
      "matched nothing" not in r and "getNodeByIdAsync" in u and "lint.exceptions" in u)
check("the layer holding an exception list is found from every layer read",
      "meta.layers" in rules and "--where" not in rules)
check("the spec is found before anything is judged",
      "qa.baseline.prd" in u and u.index("qa.baseline.prd") < u.index("## 3."))
check("text is read with a tool that returns it, not from layer names", "`use_figma`" in u.split("## 3.")[0] and "characters" in u.split("## 3.")[0])
check("the component script's own inputs are listed", all(f"const {k} =" in rules for k in ("MODE", "PAGE", "STAT")) and "see C-1" not in rules)
check("an exception on a finding that covers several screens drops one screen", "several screens" in u.split("## 7.")[1])
check("the proof says who judges, and what the seeded test covers", "A person judges" not in text("proof/README.md") and "each tag and grade" in text("proof/README.md"))
check("both cases without a verdict are named together", "Two cases have no verdict" in r)
check("a verdict on one track says so", "one track" in r)
check("criteria about a change have a rule for a page with no before", "about a change" in u)
seeded, expected = text("proof/seeded-page.md"), text("proof/expected.md")
ids = set(re.findall(r"^\| \d+ \| `([a-z-]+)`", expected, re.M))
shipped = {p.stem for p in (REPO / "plugins" / "product" / "criteria").rglob("*.md")}
check("the proof names eight shipped criteria", len(ids) == 8 and ids <= shipped, str(ids - shipped))
check("the seeded page breaks only what it lists",
      "몇 명이 사용하나요" not in seeded + expected and "badge" not in seeded + expected
      and seeded.count("`취소`") == 1 and "입력 내용 반영하기" not in seeded + expected)
one = u.split("**In a folder**")[1].split("\n")[0]
check("a lone spec of another product is asked about, not used", "With one, use it. " not in one and "another product" in one)
check("the report's header names the spec that was read", "spec" in r.split("1. **Header**")[1].split("2. **Rules**")[0])

print()
print("FAIL — " + ", ".join(failures) if failures else "PASS")
sys.exit(1 if failures else 0)
