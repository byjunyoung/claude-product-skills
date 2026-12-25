#!/usr/bin/env python3
"""What the documents of /product:prd promise, checked where a machine can, and the one way every
skill finds a spec.

    python3 tools/test/prd-skill.test.py
"""
import re
from skill_docs import P, Skill

k = Skill("prd")
k.common(["entries.md", "coherence.md", "voice.md", "publish.md"])
entries, coherence, publish = (k.docs.get(f, "") for f in ("entries.md", "coherence.md", "publish.md"))

names = [n for part in k.block("prd.structure").values() for n in part]
gone = [n for n in names if n not in entries]
k.check("every name in prd.structure is in entries.md", bool(entries) and not gone, str(gone))
OLD_NAMES = ("Detailed behaviour", "Account and access scope", "Representative scenarios", "Expectations and asks")
k.check("no name the settings do not have", k.text and not [n for n in OLD_NAMES if n.lower() in k.all.lower()])
k.check("the behaviour table has the settings' columns", re.search(r"action │ given │ when │ then", entries) is not None)
quiet = [x for x in k.keys("prd") if not x.startswith("prd.structure.") and x not in k.all and x.split("prd.", 1)[1] not in k.all]
k.check("every shipped prd setting is named", not quiet, str(quiet))

nums = [int(n) for n in re.findall(r"^\*\*(\d)\. ", coherence, re.M)]
k.check("the coherence items are 0 to 9, in order", nums == list(range(10)), str(nums))
k.check("engineering's five questions are there", len(re.findall(r"^\d\. \*\*", coherence, re.M)) == 5)
go, write = k.text.find("(go / changes)"), k.text.find("publish.md`](publish.md) for")
k.check("the go comes before the write", -1 < go < write, f"{go} {write}")
k.check("an entry's number is never reused", "never renumbered or reused" in entries)
k.check("the file's front matter has no status", "`title`, `product`, `domain`" in publish and "no `status`" in publish)
k.check("a spec in Notion is written down where others look", "qa.baseline.prd" in publish)
k.check("a term the product defines may be used", "terms table" in k.text and "prd.forbidden_terms" in k.text)

lookup = (P / "skills/design-review/usability.md").read_text(encoding="utf-8").split("## 2. ", 1)[1].split("## 3. ", 1)[0]
k.check("the lookup names the settings, the files and the ways to choose",
        all(x in lookup for x in ("qa.baseline.prd", "prd.target", "prd.markdown.dir", "`product`", "index.md", "ask which")))
review = Skill("design-review")
k.check("review may open a spec in Notion", "mcp__claude_ai_Notion__notion-fetch" in review.tools())
for other in ("wireframe", "draw"):
    k.check(f"{other} looks a spec up as review does, and names who writes one",
            "section 2" in Skill(other).all and "/product:prd" in Skill(other).all)
k.check("a spec of one feature needs no more domains than it has", "one feature" in k.text)
k.check("readers get the draft outside the spec folder", "temporary file" in k.docs["coherence.md"])
k.done()
