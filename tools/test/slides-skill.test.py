#!/usr/bin/env python3
"""What the documents of /product:slides promise, checked where a machine can.

    python3 tools/test/slides-skill.test.py
"""
import re
from skill_docs import P, Skill

k = Skill("slides")
k.common(["html.md", "setup.md", "check.md", "pitfalls.md"])
s, setup, check = k.text, k.docs.get("setup.md", ""), k.docs.get("check.md", "")
script = P / "_common/scripts/deck-base.js"
code = script.read_text(encoding="utf-8") if script.exists() else ""

k.check("reads the settings", "resolve-config.py" in s and "slides.assets_dir" in s)
k.check("the seat is checked before the questions", -1 < s.find("whoami` first") < s.find("## Procedure"))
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
html, page = k.docs.get("html.md", ""), (k.dir / "template.html")
page = page.read_text(encoding="utf-8") if page.exists() else ""
kinds = set(re.findall(r"^\| `(\w+)` \| (?!Up to \w+ lines)", html, re.M))
k.check("without Figma a deck is an HTML file, and no seat stops it", "html.md" in s and "slides.type" in s and "offer the HTML file" in s)
k.check("every archetype has a sample in the template", bool(kinds) and kinds == set(re.findall(r'class="slide (\w+)"', page)), str(kinds ^ set(re.findall(r'class="slide (\w+)"', page))))
body = page.split("</style>")[0].split("}", 1)[-1] if page else ""
k.check("the template's values are named once", bool(body) and not re.search(r"#[0-9a-fA-F]{3,8}\b", body), str(re.findall(r"#[0-9a-fA-F]{3,8}\b", body)[:3]))
k.check("the template stands alone and prints a slide a page", not re.search(r'(?:src|href)="(?:https?:)?//', page) and "@page" in page and "break-after: page" in page)
k.done()
