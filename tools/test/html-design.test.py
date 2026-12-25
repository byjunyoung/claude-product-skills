#!/usr/bin/env python3
"""Screens drawn as an HTML file: what the script lists and what it reports.

    python3 tools/test/html-design.test.py
"""
import json, os, site, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "plugins/product/_common/scripts/lib/html-design.py"
failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def page(body, style=":root{--ink:#112233;--line:#ccc} p{color:var(--ink)}"):
    return f"<!doctype html><html lang=en><head><style>{style}</style></head><body>{body}</body></html>"


def run(html, mode="check", config=None, extra=()):
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "s.html").write_text(html, encoding="utf-8")
        if config:
            (t / "product.yaml").write_text(config, encoding="utf-8")
        r = subprocess.run([sys.executable, str(SCRIPT), mode, "s.html", *extra], cwd=t, capture_output=True, text=True,
                           env={**os.environ, "HOME": str(t), "PYTHONUSERBASE": site.getuserbase()})
        return r, (json.loads(r.stdout) if r.returncode == 0 else None)


def tags(out):
    return sorted((f["tag"], f["grade"], f["node"]) for f in out["findings"])


GOOD = page("""<section data-section="01. Bookings">
<article data-screen="list-Default"><p>Bookings</p><button data-to="form-Default">New</button></article>
<article data-screen="list-Empty"><p>No bookings yet</p></article>
<article data-screen="form-Default" data-open="Who may book?"><input placeholder="Name"><a href="#list-Default">Cancel</a></article>
</section>""")

r, out = run(GOOD)
check("a clean file passes", out and out["pass"] and out["findings"] == [], r.stderr + r.stdout)
r, out = run(GOOD, "list")
screens = out["sections"][0]["screens"] if out else []
check("the list has sections, screens and links", [s["name"] for s in screens] == ["list-Default", "list-Empty", "form-Default"]
      and screens[0]["to"] == ["form-Default"] and screens[2]["to"] == ["list-Default"], r.stdout)
check("the list has every word, a placeholder too", "No bookings yet" in screens[1]["text"] and "Name" in screens[2]["text"])
check("an open question is listed", screens[2]["open"] == ["Who may book?"])

r, out = run(page("""<section data-section="01. A"><article data-screen="a-Default"></article>
<article data-screen="a-Default"></article></section>"""))
check("one name twice blocks", ("[duplicate name]", "blocking", "a-Default") in tags(out), r.stdout)
r, out = run(page('<article data-screen="a-Default"></article>'))
check("a screen in no section blocks", ("[membership]", "blocking", "a-Default") in tags(out), r.stdout)
r, out = run(page('<section data-section="01. A"><article data-screen="a-Default"><b data-to="b-Default">x</b></article></section>'))
check("a link to no screen blocks", ("[arrow]", "blocking", "a-Default") in tags(out), r.stdout)
r, out = run(page("""<section data-section="01. A"><article data-screen="a-Default"><b data-to="b-Default">x</b></article>
<article data-screen="b-Default"></article><article data-screen="c-Default"></article></section>"""))
check("a screen nothing reaches blocks, and only that one", tags(out) == [("[coverage]", "blocking", "c-Default")], r.stdout)
r, out = run(page('<section data-section="A"><article data-screen="lonely"></article></section>'))
check("names off the pattern warn", [t[:2] for t in tags(out)] == [("[naming]", "warning")] * 2, r.stdout)
r, out = run(page('<section data-section="A"><article data-screen="lonely"></article></section>'),
             config="naming:\n  frame_pattern: null\n  section_pattern: null\n")
check("a null pattern skips its check and says so", out["pass"] and "naming.frame_pattern" in " ".join(out["notes"]), r.stdout)

ONE = '<section data-section="01. A"><article data-screen="a-Default" style="color:#123">x</article></section>'
r, out = run(page(ONE))
check("a typed colour equal to a token blocks", [t[:2] for t in tags(out)] == [("[unbound]", "blocking")] and "--ink" in out["findings"][0]["msg"], r.stdout)
r, out = run(page(ONE.replace("#123", "rgb(9, 9, 9)")))
check("one that is no token warns", [t[:2] for t in tags(out)] == [("[unbound]", "warning")], r.stdout)
r, out = run(page(ONE, "p{color:#000}"))
check("without tokens the colour check is skipped, and said", out["pass"] and any("no colour token" in n for n in out["notes"]), r.stdout)
r, out = run(page('<section data-section="01. A"><article data-screen="a-Default"><img src="https://x.test/a.png"></article></section>'))
check("something loaded from an address warns", ("[external]", "warning", "a-Default") in tags(out), r.stdout)
r, out = run(page('<section data-section="01. A"><article data-screen="a-Default"><p>&lt;b&gt; #112233</p></article></section>'))
check("a colour written as text is no colour", out["pass"], r.stdout)

WAIVE = 'files:\n  "s.html":\n    lint:\n      exceptions:\n        - { tag: "[coverage]", node: "c-Default", reason: "opened by a message", date: "2026-01-02" }\n'
r, out = run(page("""<section data-section="01. A"><article data-screen="a-Default"><b data-to="b-Default">x</b></article>
<article data-screen="b-Default"></article><article data-screen="c-Default"></article></section>"""), config=WAIVE)
check("an exception under the file's path is honoured", out and out["pass"] and out["waived"][0]["reason"] == "opened by a message", r.stderr + r.stdout)

r, out = run(GOOD, extra=("--section", "01. Bookings"))
check("one section can be asked for", out and out["pass"], r.stderr)
r, out = run(GOOD, extra=("--section", "09. No"))
check("a section that is not there stops the run", r.returncode == 1 and "09. No" in r.stderr, r.stderr)
r, out = run("<html><body><p>hi</p></body></html>")
check("a page with no screens is refused, not passed", r.returncode == 1 and "data-screen" in r.stderr, r.stderr)

print(f"\n{'FAILED ' + str(len(failures)) if failures else 'ALL PASS'}")
sys.exit(1 if failures else 0)
