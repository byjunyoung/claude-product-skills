#!/usr/bin/env python3
"""browser.py, the browser that stands in where none is connected: every step, on a page made here.

A computer with no browser of the Chromium family runs the first part only, and says so.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugins/product/_common/scripts/lib/browser.py"
MEASURE = REPO / "plugins/product/_common/scripts/html-measure.js"
failures = []


def check(name, ok, detail=""):
    if not ok:
        failures.append(name)
    print(("ok    " if ok else "FAIL  ") + name + (f"  — {detail}" if detail and not ok else ""))


def run(steps, *flags):
    text = steps if isinstance(steps, str) else json.dumps(steps)
    r = subprocess.run([sys.executable, str(SCRIPT), "-", *flags], input=text, capture_output=True, text=True, timeout=90)
    return r.returncode, [json.loads(line) for line in r.stdout.splitlines()], r.stderr


def done():
    print()
    print("FAIL" if failures else "ALL PASS")
    sys.exit(1 if failures else 0)


code, _, err = run("{not json")
check("steps that do not parse are said", code == 1 and "cannot be read" in err, err)
code, _, err = run({"open": "x"})
check("steps that are no list are said", code == 1 and "a list" in err, err)
code, _, err = run([], "--browser", "/nowhere/browser")
check("no browser is exit 3", code == 3, f"{code} {err}")

code, _, err = run([])
if code == 3:
    print("skip  no browser on this computer: the steps were not run")
    done()
check("it starts and closes with nothing to do", code == 0, err)
if code:
    done()

with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    (d / "page.html").write_text("""<!doctype html><meta charset="utf-8"><title>Test</title>
<style>body{margin:0;height:3000px} article{width:300px;height:200px;position:relative} #wide{width:400px}</style>
<article data-screen="a-Default"><input id="name"><button id="save" onclick="out.textContent = document.querySelector('#name').value + '!'">Save</button>
<button style="display:none">Hidden</button><button id="wide">Wide</button></article>
<p id="out"></p><button id="low" style="position:absolute;top:2500px" onclick="document.title='low'">Low</button>
<button id="ask" onclick="document.title = confirm('Sure?') ? 'yes' : 'no'">Ask</button><button id="bad" onclick="nope()">Bad</button>
<script>document.querySelector('#name').addEventListener('keydown', (e) => { if (e.key === 'Enter') setTimeout(() => { document.title = 'entered'; }, 300); });</script>""", encoding="utf-8")
    url = (d / "page.html").as_uri()
    code, out, err = run([
        {"open": url}, {"size": [800, 600]}, {"eval": "[innerWidth, innerHeight]"},
        {"click": "#name"}, {"type": "Café 1"}, {"key": "Enter"}, {"wait": "document.title === 'entered'"},
        {"click": "text=Save"}, {"eval": "document.querySelector('#out').textContent"},
        {"click": "text=Low"}, {"eval": "document.title"},
        {"click": "#ask"}, {"eval": "document.title"}, {"dialogs": "dismiss"}, {"click": "#ask"}, {"eval": "document.title"},
        {"click": "#bad"}, {"run": str(MEASURE)},
        {"shot": str(d / "all.png"), "full": True}, {"shot": str(d / "part.png"), "of": "article"}, {"shot": str(d / "view.png")},
    ])
    vals = [o["value"] for o in out if "value" in o]
    check("every step was done", code == 0 and all(o.get("ok", True) for o in out), f"{err} {out[-1:]}")
    if code == 0:
        check("the size is the page's own", vals[0] == [800, 600], str(vals[0]))
        check("typing and pressing reach the page", vals[1] == "Café 1!", str(vals[1]))
        check("what is far down is scrolled to and pressed", vals[2] == "low", str(vals[2]))
        check("a dialog does not stop the run, and is answered as said", vals[3:5] == ["yes", "no"], str(vals[3:5]))
        check("the dialog's words are printed", any(o.get("text") == "Sure?" for o in out))
        check("an error of the page is printed", any(o.get("console") == "error" and "nope" in o["text"] for o in out))
        check("html-measure.js finds what hangs over an edge", "[clip]" in json.dumps(vals[5]), str(vals[5]))

        def size(p):
            b = p.read_bytes()
            return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
        check("a picture of the whole page, a part, the window", size(d / "all.png")[1] >= 3000 and size(d / "part.png") == (300, 200) and size(d / "view.png") == (800, 600),
              str([size(d / f) for f in ("all.png", "part.png", "view.png")]))
    code, out, _ = run([{"open": url}, {"click": "text=Hidden"}, {"eval": "1"}])
    check("nothing visible to press ends the run and says what", code == 1 and len(out) == 2 and "Hidden" in out[-1]["why"], str(out))
    code, out, _ = run([{"open": "http://127.0.0.1:9/"}])
    check("a page that does not open is said", code == 1 and "why" in out[-1], str(out))
done()
