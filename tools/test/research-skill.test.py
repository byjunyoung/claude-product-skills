#!/usr/bin/env python3
"""What the documents of /product:research promise, checked where a machine can. The choice of a
method is judged, and is proved by the runs in skills/research/proof/.

    python3 tools/test/research-skill.test.py
"""
import re

from skill_docs import P, Skill

k = Skill("research")
k.common(["kit.md", "records.md", "themes.md", "report.md"])
s, c = k.text, k.check
c("writes nothing outside the folder", not [t for t in k.tools() if re.search(r"use_figma|notion-(create|update)|slack_send", t)])
c("the pool is read before anything is recommended", -1 < s.find("methods.py") < s.find("recommend a pair"))
c("the decision comes before the questions, and they before the method",
  -1 < s.find("## 1. The decision") < s.find("## 2. The questions") < s.find("## 3. The method"))
c("a method the person named is held against the question", "came with a method" in s)
c("says what to do when nothing in the pool fits", "Nothing in the pool fits" in s)
c("invented participants are refused", "never stands in for a participant" in s)
# named here, not read from defaults.yaml: plain YAML loading reads a bare `off:` as false
settings = ("research.dir", "research.categories", "research.priority", "research.methods.off", "research.methods.extra_dirs")
c("names every setting of its block", not [x for x in settings if x not in k.all])
c("the consent text says that an AI service reads the notes", "read with an AI service" in k.docs.get("kit.md", ""))
c("who is who is not opened by the skill", "Do not open `who.csv`" in k.docs.get("records.md", ""))
c("the finding that was hoped for is held to the same test", "not what was hoped for" in s and "The theme that was expected" in k.docs.get("themes.md", ""))
c("the shipped pool is described where the methods are", "Cannot answer" in (P / "methods" / "README.md").read_text(encoding="utf-8"))
k.done()
