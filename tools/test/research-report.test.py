#!/usr/bin/env python3
"""Fixtures for research-report.py — what it counts, what it refuses, what it leaves out.

    python3 tools/test/research-report.test.py
"""
import base64, copy, json, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugins" / "product" / "_common" / "scripts" / "research-report.py"
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


HEAD = "---\ncode: {0}\nmethod: {1}\ndate: \"2026-01-05\"\nkind: \"{2}\"\n{3}---\n\n| id | at | seen | means |\n|---|---|---|---|\n"
RECORDS = {
    "P1": HEAD.format("P1", "interview", "left at payment", "") +
          "| P1-01 | | \"I had to ask \\| the others\" | waits for others |\n| P1-02 | | closed the page | |\n"
          "| P1-03 | | came back an hour later | |\n| P1-04 | | | seemed cross |\n",
    "P2": HEAD.format("P2", "interview", "paid at once", "") + "| P2-01 | | paid, then told them | |\n",
    "S1": HEAD.format("S1", "field-observation", "lobby, Saturday", "") + "| S1-01 | 13:10 | puts the phone away | |\n",
}
REPORT = {
    "title": "Why people leave", "decision": {"what": "redesign or not", "by": "", "when": "2026-01-08"},
    "answer": ["They leave to ask the others."], "method": [["Interviews", "2 people"]], "not_chosen": ["Survey — reasons not known yet"],
    "categories": ["gap", "strength"], "priority": ["now", "next"],
    "themes": [{"id": "T1", "says": "People leave to ask the others", "category": "gap",
                "records": ["P1-01", "P1-02", "P1-03", "S1-01"], "against": ["P2-01"],
                "reading": {"text": "The step assumes one person decides", "by": "claude"}}],
    "ideas": ["P1-04"],
    "actions": [{"when": "now", "do": "Hold the room for a while", "effect": "high", "effort": "medium", "themes": ["T1"]}],
    "limits": [{"cannot": "How many people do this", "would": "Log analysis"}],
}

with tempfile.TemporaryDirectory() as t:
    study = Path(t)
    (study / "records").mkdir()
    for code, text in RECORDS.items():
        (study / "records" / f"{code}.md").write_text(text)
    (study / "shot.png").write_bytes(PNG)
    out = study / "report.html"

    def build(change=lambda d: None):
        d = copy.deepcopy(REPORT)
        change(d)
        (study / "report.json").write_text(json.dumps(d))
        out.unlink(missing_ok=True)
        r = subprocess.run([sys.executable, str(SCRIPT), str(study / "report.json"), str(out)], capture_output=True, text=True)
        return r, out.read_text() if out.exists() else ""

    r, page = build()
    check("builds", r.returncode == 0 and page, r.stderr)
    check("one loud person is one person", "1 participant · 1 site · 4 records" in page)
    check("the text comes from the record, not from the JSON", "I had to ask | the others" in page)
    check("what speaks against a theme is under it", "paid, then told them" in page)
    check("the reading says whose it is", "read by Claude, not yet settled" in page)
    check("the idea is there, apart", "seemed cross" in page and page.find("seemed cross") > page.find("The step assumes"))
    check("the limits are there", "How many people do this" in page and "Log analysis" in page)
    check("sources are listed by kind", "left at payment" in page and "lobby, Saturday" in page)
    check("nothing is loaded from an address", 'src="http' not in page and "<link" not in page)

    r, page = build(lambda d: d["themes"][0].update(against=[]))
    check("nothing against is said to have been looked for", "Looked for, none found" in page)

    exp = {"says": "It is the deposit", "records": ["P1-02"], "found": "Nobody left over it"}
    r, page = build(lambda d: d.update(expected=[exp]))
    check("what was expected and not found is shown with its rows, apart from the findings",
          r.returncode == 0 and page.find("It is the deposit") > page.find("The step assumes") and page.count('href="#P1-02"') == 2, r.stderr)
    check("no such part where nothing was expected", "Expected, and not carried" not in build()[1])
    r, page = build(lambda d: d.pop("not_chosen"))
    check("what was not chosen is left out where nobody knows it", r.returncode == 0 and "Not chosen" not in page, r.stderr)

    r, page = build(lambda d: d.update(labels={"gap": "빠진 것", "now": "지금", "high": "높음"}))
    check("a category, a priority and a grade are shown in the team's words", all(w in page for w in ("빠진 것", "지금", "높음")), r.stderr)

    def refused(label, word, change):
        r, page = build(change)
        check(label, r.returncode == 1 and word in r.stderr and not page and "Traceback" not in r.stderr, r.stderr)

    refused("a record that is not there", "P9-01", lambda d: d["themes"][0]["records"].append("P9-01"))
    refused("a reading counted as something seen", "P1-04", lambda d: d["themes"][0]["records"].append("P1-04"))
    refused("one record for and against", "P1-01", lambda d: d["themes"][0]["against"].append("P1-01"))
    refused("nothing said about against", "against", lambda d: d["themes"][0].pop("against"))
    refused("a theme with no record", "T1", lambda d: d["themes"][0].update(records=[]))
    refused("no limits", "limits", lambda d: d.update(limits=[]))
    refused("a share from a handful of people", "T1", lambda d: d["themes"][0].update(says="60% of users leave to ask"))
    refused("an expected finding resting on no record there is", "P9-01", lambda d: d.update(expected=[{**exp, "records": ["P9-01"]}]))
    refused("a category that is not in the list", "misc", lambda d: d["themes"][0].update(category="misc"))
    refused("an action on no theme there is", "T9", lambda d: d["actions"][0].update(themes=["T9"]))
    refused("a priority that is not in the list", "someday", lambda d: d["actions"][0].update(when="someday"))

    (study / "who.csv").write_text("code,name,contact\nP1,Alma Quist,555-0100\nP2,김민지,min@example.com\n")
    r, page = build()
    check("names that are not in it do not stop it", r.returncode == 0, r.stderr)
    for label, text in (("a name", "Told by Alma Quist"), ("a contact written another way", "call 555 0100"), ("a Korean name", "김민지님이 말함")):
        r, page = build(lambda d: d["answer"].append(text))
        check(f"{label} from who.csv is refused, and not repeated",
              r.returncode == 1 and not page and "answer" in r.stderr and "Quist" not in r.stderr and "0100" not in r.stderr and "김민지" not in r.stderr, r.stderr)
    r, page = build(lambda d: d["answer"].append("민지 씨가 말함"))
    check("a given name alone is a warning", r.returncode == 0 and "warning" in r.stderr and "민지" not in r.stderr, r.stderr)
    (study / "records" / "P2.md").write_text(RECORDS["P2"].replace("paid, then", "Alma Quist paid, then"))
    r, page = build()
    check("a name inside a cited record is refused, by the record's id", r.returncode == 1 and "P2-01" in r.stderr, r.stderr)
    (study / "records" / "P2.md").write_text(RECORDS["P2"])

    pic = {"file": "shot.png", "caption": "the pay page"}
    r, page = build(lambda d: d["themes"][0].update(pictures=[pic]))
    check("a picture nobody cleared is left out, and said", r.returncode == 0 and "data:image" not in page and "shot.png" in r.stderr, r.stderr)
    r, page = build(lambda d: d["themes"][0].update(pictures=[{**pic, "cleared": True}]))
    check("a cleared one is inside the page", "data:image/png" in page)

    (study / "records" / "P2.md").write_text(RECORDS["P2"].replace("P2-01", "P1-01"))
    r, page = build()
    check("an id under the wrong source is refused", r.returncode == 1 and "P2.md" in r.stderr, r.stderr)

print()
if failures:
    print(f"{len(failures)} failed — " + ", ".join(failures)); sys.exit(1)
print("research-report · PASS")
