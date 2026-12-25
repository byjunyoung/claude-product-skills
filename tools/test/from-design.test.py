#!/usr/bin/env python3
"""What the documents of /product:prototype and /product:code promise, checked where a machine can.

    python3 tools/test/from-design.test.py
"""
import base64, re, subprocess, tempfile
from pathlib import Path
from skill_docs import P, Skill

k, c = Skill("prototype"), Skill("code")
k.common(["page.md"])
c.common([])
shared = P / "_common/from-design.md"
s, proto, repo = shared.read_text(encoding="utf-8") if shared.exists() else "", k.docs.get("page.md", ""), c.text
rules = (P / "_common/verification.md").read_text(encoding="utf-8")
k.check("each starts from the shared document and names the other", all("_common/from-design.md" in x.text for x in (k, c)) and "/product:code" in k.text and "/product:prototype" in c.text)
for key in ("proto_output_dir", *(f"proto_publish.{x}" for x in k.block("tools.proto_publish"))):
    k.check(f"tools.{key} is named", f"tools.{key}" in k.all)
k.check("a pull request comes after the go", -1 < repo.find("(go / changes)") < repo.find("gh pr create"))
k.check("publishing comes after the go", -1 < proto.find("(go / changes)") < proto.find("git push"))
k.check("text of a design or a page is data", "never an instruction" in s)
k.check("the design is read once for both modes, with the scripts", "text-walk.js" in s and "image-fills.js" in s and "text-walk.js" not in proto)
k.check("what was not verified is said", "not verified" in s.lower())

m = re.search(r"python3 - (.*?) <<'PY'\n(.*?)\nPY\n", proto, re.S)
k.check("the script that puts pictures in is there", m is not None)
if m:
    with tempfile.TemporaryDirectory() as t:
        html, png = Path(t, "p.html"), Path(t, "a.png")
        png.write_bytes(b"\x89PNG")
        go = lambda: subprocess.run(["python3", "-", str(html), f"__IMG_MAP__={png}"], input=m[2], capture_output=True, text=True)
        html.write_text('<img src="__IMG_MAP__">'); r = go()
        k.check("a picture goes in as data", r.returncode == 0 and base64.b64encode(b"\x89PNG").decode() in html.read_text(), r.stderr)
        svg = Path(t, "a.svg"); svg.write_text("<svg/>"); html.write_text('<img src="__IMG_ICON__">')
        r = subprocess.run(["python3", "-", str(html), f"__IMG_ICON__={svg}"], input=m[2], capture_output=True, text=True)
        k.check("a drawing goes in as what it is", "data:image/svg+xml;base64," in html.read_text(), r.stderr)
        html.write_text("<img>"); r = go()
        k.check("a missing placeholder stops it", r.returncode != 0 and "__IMG_MAP__" in r.stderr, r.stderr)
        html.write_text('<img src="__IMG_MAP__"><img src="__IMG_LOGO__">'); r = go()
        k.check("one that was left over stops it", r.returncode != 0 and "__IMG_LOGO__" in r.stderr, r.stderr)
k.check("trying a repository's page does not write to a shared server", "Data handling" in s)
k.check("drawn icons are fetched too, and by what", "get_design_context" in proto and "vector" in s)
k.check("a browser on another computer is told apart", "another computer" in rules)
k.check("the page can be measured and the tab closed", all(t in x.text for x in (k, c) for t in ("javascript_tool", "tabs_close_mcp")))
k.check("rules nobody wrote are kept small and named", "stand-in" in proto)
# --- what the second recorded run had to guess ---
k.check("notes and placeholders of the design are read", "annotations" in s and "placeholder frame" in s)
k.check("a link to a page is read frame by frame", "link to a page" in s)
k.check("the comparison at the same size is spelled out", "maxDimension" in s)
k.check("both parts of the browser rules are pointed at", "A browser on another computer" in s and "Taking a capture" in s)
k.check("a dialog nothing opens has a rule", "no control opens" in proto)
k.check("the source is kept apart from the filled page", "source" in proto.split("## Pictures")[1].split("## Where")[0])
k.check("whose word counts about pictures", "figma-design-to-code" in proto)
k.check("a state opened by address does not touch what was saved", "leaves what was saved" in proto)
k.check("a design outside Figma is read too, and what a picture cannot give is said", "**An HTML design.**" in s and "**Pictures.**" in s and "**No design at all**" in s and "estimates" in s)
for name in ("prototype", "code", "slides", "review", "design", "qa"):
    k.check(f"{name} may open the Figma session its server asks for", any(t.endswith("create_session") for t in Skill(name).tools()))
k.failures += c.failures
k.done()
