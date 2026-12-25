#!/usr/bin/env python3
"""What the documents of /product:build promise, checked where a machine can.

    python3 tools/test/build-skill.test.py
"""
import base64, re, subprocess, tempfile
from pathlib import Path
from skill_docs import Skill

k = Skill("build")
k.common(["prototype.md", "repo.md"])
s, proto, repo = k.text, k.docs.get("prototype.md", ""), k.docs.get("repo.md", "")
k.check("both modes are named", "`prototype`" in s and "`code`" in s)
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
        html.write_text("<img>"); r = go()
        k.check("a missing placeholder stops it", r.returncode != 0 and "__IMG_MAP__" in r.stderr, r.stderr)
        html.write_text('<img src="__IMG_MAP__"><img src="__IMG_LOGO__">'); r = go()
        k.check("one that was left over stops it", r.returncode != 0 and "__IMG_LOGO__" in r.stderr, r.stderr)
k.done()
