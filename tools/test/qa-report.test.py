#!/usr/bin/env python3
"""Fixtures for qa-report.py, on pm's copy and product's — the folder page and the single file.

    python3 tools/test/qa-report.test.py

Each case writes a small report.json with one evidence file beside it and runs the script as a
subprocess.
"""
import base64, json, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
if len(sys.argv) < 2:
    sys.exit(max(subprocess.run([sys.executable, __file__, p]).returncode for p in ("pm", "product")))
SCRIPT = REPO / "plugins" / sys.argv[1] / "_common" / "scripts" / "qa-report.py"
failures = []
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


REPORT = {
    "title": "t", "verdict": {"value": "pass", "text": "ok"},
    "summary": {"cards": [], "points": []}, "context": {},
    "lines": [{"n": 1, "expected": "e", "actual": "a", "verdict": "pass", "evidence": ["evidence/1-1-a.png"]},
              {"n": 2, "expected": "e", "actual": "a", "verdict": "pass", "evidence": ["evidence/gone.png"]}],
    "defects": [{"id": "D1", "summary": "s", "status": "open", "evidence": ["evidence/1-1-a.png"]}],
}

with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    (t / "round" / "evidence").mkdir(parents=True)
    (t / "round" / "evidence" / "1-1-a.png").write_bytes(PNG)
    src = t / "round" / "report.json"
    src.write_text(json.dumps(REPORT))

    r = subprocess.run([sys.executable, str(SCRIPT), str(src), str(t / "round" / "report.html")], capture_output=True, text=True)
    page = (t / "round" / "report.html").read_text()
    check("the folder page points at the evidence beside it", r.returncode == 0 and 'src="evidence/1-1-a.png"' in page, r.stderr)
    check("the folder page carries no evidence bytes", "base64," not in page)

    (t / "elsewhere").mkdir()
    out = t / "elsewhere" / "share.html"
    r = subprocess.run([sys.executable, str(SCRIPT), str(src), str(out), "--single-file"], capture_output=True, text=True)
    page = out.read_text() if out.exists() else ""
    data = "data:image/png;base64," + base64.b64encode(PNG).decode()
    check("the single file is written away from the folder, reading evidence from beside report.json", r.returncode == 0 and data in page, r.stderr)
    check("a file shown three times is carried once", page.count(data) == 1, str(page.count(data)))
    check("no picture in the single file points at a path", 'src="evidence/' not in page)
    check("a missing evidence file is warned about, not fatal", "gone.png not found" in r.stderr and r.returncode == 0, r.stderr)
    check("the size is printed", "MB" in r.stdout, r.stdout)
    check("the contents bar comes after the title and the verdict, not above them", 0 < page.index("<main>") < page.index("</header>") < page.index("<nav>") < page.index("<section"))
    check("a jump to a section or a line stops below the bar", "scroll-margin-top" in page)
    linked = t / "round" / "linked.json"
    linked.write_text(json.dumps({**REPORT, "share_url": "https://example.com/r/1", "labels": {"download": "Save"}}))
    subprocess.run([sys.executable, str(SCRIPT), str(linked), str(out), "--single-file"], capture_output=True, text=True)
    check("neither page carries a Share button, and a share_url or label left in an older report.json is ignored",
          not any(w in p for p in (page, out.read_text(), (t / "round" / "report.html").read_text()) for w in ("share", "Download", "example.com/r/1")))

    # Cells written as lists, a line's steps and notes, and captioned evidence.
    (t / "round" / "evidence" / "3-1-save.gif").write_bytes(PNG)
    rich = t / "round" / "rich.json"
    rich.write_text(json.dumps({**REPORT, "method": [["Server", ["one", "two"]]],
        "lines": [{"n": 3, "expected": "e", "steps": ["open it", "save it"], "actual": ["the list shows it", "the count is 2"],
                   "notes": ["restored afterwards"], "verdict": "pass",
                   "evidence": [{"file": "evidence/3-1-save.gif", "caption": "saving the form"}, "evidence/1-1-a.png"]},
                  {"n": 4, "expected": "e", "actual": "x" * 200, "verdict": "pass", "evidence": [{"file": "evidence/1-1-a.png", "caption": "c"}]}],
        "defects": [{"id": "D1", "summary": "s", "status": "open", "steps": ["a", "b"], "actual": ["p", "q"],
                     "evidence": [{"file": "evidence/1-1-a.png", "caption": "the empty value"}]}]}))
    r = subprocess.run([sys.executable, str(SCRIPT), str(rich), str(t / "round" / "rich.html")], capture_output=True, text=True)
    page = (t / "round" / "rich.html").read_text()
    check("a line's steps come out numbered, under their own label", '<div class="pl">Steps</div><ol class="tight"><li>open it</li><li>save it</li></ol>' in page, r.stderr)
    check("a list in actual comes out as bullets, one per item", '<div class="pl">Seen</div><ul class="tight"><li>the list shows it</li><li>the count is 2</li></ul>' in page)
    check("notes sit apart from what was seen", '<div class="pl">Notes</div><ul class="tight"><li>restored afterwards</li></ul>' in page)
    check("a line with neither steps nor notes keeps its one cell, unlabelled", f'<td>{"x" * 200}</td>' in page)
    check("a list is accepted in any other cell", "<td><ul class=\"tight\"><li>one</li><li>two</li></ul></td>" in page and "<li>p</li><li>q</li>" in page)
    check("a caption is printed under its picture and is what the enlarged view shows", 'alt="saving the form"' in page and "</span>saving the form</figcaption>" in page)
    check("a recording and a capture are marked apart", '<span class="k rec">Recording</span>saving the form' in page and '<span class="k">Capture</span>the empty value' in page)
    check("the appendix carries the caption, then the file's name", 'saving the form <span class="fn">3-1-save.gif</span>' in page)
    check("evidence given as a bare path still shows", 'src="evidence/1-1-a.png"' in page)
    check("evidence without a caption is counted in one warning", "1 evidence files have no caption — lines 3" in r.stderr, r.stderr)
    check("a cell left as one long paragraph is warned about by line", "1 cells hold a paragraph over 160 characters" in r.stderr and "line 4" in r.stderr, r.stderr)
    packed = t / "round" / "packed.json"
    packed.write_text(json.dumps({**REPORT, "lines": [{"n": 5, "expected": "e", "actual": ["x" * 200], "verdict": "pass", "evidence": []}]}))
    r = subprocess.run([sys.executable, str(SCRIPT), str(packed), str(t / "round" / "packed.html")], capture_output=True, text=True)
    check("a long paragraph put into a one-item list is warned about all the same", "line 5" in r.stderr and "over 160" in r.stderr, r.stderr)
    r = subprocess.run([sys.executable, str(SCRIPT), str(rich), str(out), "--single-file"], capture_output=True, text=True)
    check("captioned evidence is carried into the single file", r.returncode == 0 and "data:image/gif;base64," in out.read_text(), r.stderr)

    r = subprocess.run([sys.executable, str(SCRIPT), str(src)], capture_output=True, text=True)
    check("a missing argument prints the usage with the flag", r.returncode != 0 and "--single-file" in r.stderr, r.stderr)

sys.exit(1 if failures else 0)
