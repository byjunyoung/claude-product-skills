#!/usr/bin/env python3
"""What the documents of /product:deck promise, checked where a machine can.

    python3 tools/test/deck-skill.test.py
"""
import re
from skill_docs import P, Skill

k = Skill("deck")
k.common(["setup.md", "check.md", "pitfalls.md"])
s, setup, check = k.text, k.docs.get("setup.md", ""), k.docs.get("check.md", "")
script = P / "_common/scripts/deck-base.js"
code = script.read_text(encoding="utf-8") if script.exists() else ""

k.check("reads the settings", "resolve-config.py" in s and "deck.assets_dir" in s)
k.check("the seat is checked before the questions", -1 < s.find("whoami` first") < s.find("## Procedure") + 400)
helpers = set(re.findall(r"^(?:async )?function (\w+)", code, re.M))
table = set(re.findall(r"^\| `(\w+)`", setup, re.M))
named = {n for n in re.findall(r"`(\w+(?:Slide|Mock|Section|Badge|Styles|Fonts|Sample|Text|Rect|Line|Lines|Wrapped))`", k.all)}
k.check("every builder named is in the script or made by setup", bool(named) and bool(table) and named <= helpers | table, str(named - helpers - table))
k.check("a deck without a template of its own takes one from Figma's panel", "Templates panel" in s and "Templates panel" in setup)
k.check("the template is applied through the browser, and handed over only where that fails",
        "Add all slides" in setup and "Applying a template" in s and "Applying a template" in setup and "ask the person" in setup and "no tool can" not in k.all)
k.check("applying is confirmed by reading the file", "slide count" in setup and "getLocalTextStylesAsync" in setup)
k.check("may drive the browser", all(any(t.endswith("chrome__" + x) for t in k.tools()) for x in ("navigate", "computer", "find", "tabs_context_mcp", "tabs_create_mcp", "tabs_close_mcp")))
k.check("what is deleted at the end is in the preview", re.search(r"preview.{0,400}delet", s, re.S | re.I) is not None)
go, write = s.find("(go / changes)"), s.find("create_new_file`, ")
k.check("the go comes before the file is made", -1 < go < write, f"{go} {write}")
k.check("setup measures without writing, and asks before it writes", "getLocalPaintStylesAsync" in setup and "(go / changes)" in setup)
k.check("measurements of another template are not written over", "another folder" in setup)
k.check("the checks run on the helpers", "isWrapped" in check and "relTo" in check)
k.check("no count or story from one deck", bool(k.all) and not re.search(r"\b(26 slides|27 images|store1|fig10|7 stores)\b", k.all))
k.check("may call what it names", all(any(t.endswith(x) for t in k.tools()) for x in ("use_figma", "create_new_file", "upload_assets", "get_screenshot", "whoami")))
k.done()
