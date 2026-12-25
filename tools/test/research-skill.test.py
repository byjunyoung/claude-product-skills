#!/usr/bin/env python3
"""What the documents of /product:research promise, checked where a machine can. The choice of a
method is judged, and is proved by the runs in skills/research/proof/.

    python3 tools/test/research-skill.test.py
"""
import re

from skill_docs import P, Skill

k = Skill("research")
k.common([])
s, c = k.text, k.check
c("writes nothing outside the folder", not [t for t in k.tools() if re.search(r"use_figma|notion-(create|update)|slack_send", t)])
c("the pool is read before anything is recommended", -1 < s.find("methods.py") < s.find("recommend a pair"))
c("the decision comes before the questions, and they before the method",
  -1 < s.find("## 1. The decision") < s.find("## 2. The questions") < s.find("## 3. The method"))
c("a method the person named is held against the question", "came with a method" in s)
c("says what to do when nothing in the pool fits", "Nothing in the pool fits" in s)
c("invented participants are refused", "never stands in for a participant" in s)
# named here, not read from defaults.yaml: plain YAML loading reads a bare `off:` as false
settings = ("research.dir", "research.methods.off", "research.methods.extra_dirs")
c("names every setting of its block", not [x for x in settings if x not in k.all])
c("the shipped pool is described where the methods are", "Cannot answer" in (P / "methods" / "README.md").read_text(encoding="utf-8"))
k.done()
