#!/usr/bin/env python3
"""Fixtures for plugins/pm/_common/scripts/qa-report.py — the folder page and the single file.

    python3 tools/test/qa-report.test.py

Each case writes a small report.json with one evidence file beside it and runs the script as a
subprocess.
"""
import base64, json, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugins" / "pm" / "_common" / "scripts" / "qa-report.py"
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
    check("the single file carries Share with Download under it", 'id="share"' in page and "Share</button>" in page and "Download</button>" in page)
    check("with no share_url there is no Copy link", 'id="cl"' not in page)
    linked = t / "round" / "linked.json"
    linked.write_text(json.dumps({**REPORT, "share_url": "https://example.com/r/1"}))
    subprocess.run([sys.executable, str(SCRIPT), str(linked), str(out), "--single-file"], capture_output=True, text=True)
    check("share_url puts Copy link in the menu, carrying the link", 'id="cl"' in out.read_text() and 'data-url="https://example.com/r/1"' in out.read_text())
    check("the folder page has no such button, since it could not carry its evidence", 'id="share"' not in (t / "round" / "report.html").read_text())

    r = subprocess.run([sys.executable, str(SCRIPT), str(src)], capture_output=True, text=True)
    check("a missing argument prints the usage with the flag", r.returncode != 0 and "--single-file" in r.stderr, r.stderr)

sys.exit(1 if failures else 0)
