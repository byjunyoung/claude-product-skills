#!/usr/bin/env python3
"""Every skill ends by holding its files against each other: _common/hand-over.md, and what it must say.

    python3 tools/test/hand-over.test.py
"""
import pathlib
import sys

P = pathlib.Path(__file__).resolve().parents[2] / "plugins/product"
failed = []


def check(name, ok, got=""):
    print("ok  " if ok else "FAIL", name, "" if ok else got)
    if not ok:
        failed.append(name)


REF = "${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md"
for skill in sorted(p.parent for p in (P / "skills").glob("*/SKILL.md")):
    docs = "\n".join(p.read_text(encoding="utf-8") for p in skill.glob("*.md"))
    check(f"{skill.name}: goes through hand-over.md", REF in docs)

s = (P / "_common/hand-over.md").read_text(encoding="utf-8")
heads = [s.find(h) for h in ("## The set against itself", "## Newer beats older", "## When something has changed", "## A short request")]
check("its four parts, in order", heads == sorted(heads) and heads[0] > 0, str(heads))
part = s[heads[2]:heads[3]]
check("a change is listed before it is made", -1 < part.find("Look for what reads it") < part.find("before changing anything") < part.find("Afterwards search"))
check("the person's word stands above a criterion", "stands above a criterion" in s[heads[3]:])

print()
print(f"FAIL: {len(failed)}" if failed else "PASS")
sys.exit(1 if failed else 0)
