#!/usr/bin/env python3
"""What /product:release-notes promises: above all, that no entry goes without a GIF that moves."""
import re, struct, subprocess, sys, tempfile
from pathlib import Path
from skill_docs import P, Skill

k = Skill("release-notes")
k.common(["recording.md"])
rec = k.docs.get("recording.md", "")
k.check("a GIF is a condition, in the skill and in its settings", "**Every entry has a GIF" in k.text and "are not finished" in k.text)
k.check("both ways of recording are there, and what comes when neither can", "browser.py" in rec and "`gif_creator`" in rec and "GIF missing:" in rec)
k.check("writes are refused before a recording on a shared server", "Data handling" in rec and "writes are refused first" in rec)
k.check("nothing is sent", not [t for t in k.tools() if re.search(r"send_message$|schedule", t)] and "Never sent" in k.text)
quiet = [x for x in k.keys("release") if x not in k.all]
k.check("every setting is named", not quiet, str(quiet))
k.check("three actions ship", len(k.block("release.actions")) == 3)

CHECK = P / "_common/scripts/lib/release-notes.py"


def gif(n):
    frame = b"\x2c" + struct.pack("<4HB", 0, 0, 1, 1, 0) + b"\x02\x02\x44\x01\x00"
    return b"GIF89a" + struct.pack("<2H3B", 1, 1, 0x80, 0, 0) + b"\0" * 6 + frame * n + b"\x3b"


def entry(n, src="1.gif", alt="It opens", todo="Know it — it is new", labels=("Where", "What changes", "Who", "To do")):
    pic = f"![{alt}]({src})\n\n" if src else ""
    return f"### {n}. A change\n\n{pic}" + "\n".join(f"- {l}: {v}" for l, v in zip(labels, ("Shops", "It opens.", "Everybody", todo))) + "\n\n"


with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    for name, data in (("1.gif", gif(3)), ("2.gif", gif(2)), ("still.gif", gif(1)), ("cut.gif", gif(3)[:-9]), ("png.gif", b"\x89PNG" + b"0" * 40)):
        (d / name).write_bytes(data)

    def run(text, *more):
        (d / "n.md").write_text(text, encoding="utf-8")
        r = subprocess.run([sys.executable, str(CHECK), str(d / "n.md"), *more], capture_output=True, text=True, cwd=d)
        return r.returncode, r.stdout + r.stderr

    A = ("--actions", "Tell customers,Know it,None")
    code, out = run("# Notes\n\n" + entry(1) + entry(2, "2.gif") + "## Also changed\n\n- Faster\n", *A)
    k.check("finished notes pass", code == 0 and "2 entries" in out, out)
    code, out = run(entry(1))
    k.check("the actions come from the settings", code == 0, out)
    ko = ("어디", "바뀌는 것", "누구", "할 일")
    code, out = run(entry(1, alt="열립니다", todo="고객에게 알리기 — 막힙니다", labels=ko), "--actions", "고객에게 알리기,알아 두기,없음")
    k.check("notes in another language pass", code == 0, out)
    for what, text, says in (
        ("an entry with no GIF", entry(1) + entry(2, None), "2. A change: no GIF"),
        ("a line saying the GIF is missing", entry(1, None) + "GIF missing: no login\n", "no GIF"),
        ("a GIF inside a comment", "<!-- ![a](1.gif) -->".join(["### 1. A change\n\n", entry(1, None).split("\n\n", 1)[1]]), "no GIF"),
        ("a picture that is no GIF", entry(1, "shot.png"), "no GIF"),
        ("a file that is not there", entry(1, "gone.gif"), "not there"),
        ("a GIF that does not move", entry(1, "still.gif"), "does not move"),
        ("a GIF cut short", entry(1, "cut.gif"), "not a whole GIF"),
        ("another file called .gif", entry(1, "png.gif"), "not a whole GIF"),
        ("one GIF for two changes", entry(1) + entry(2), "as well"),
        ("a GIF with nothing said about it", entry(1, alt=""), "no text"),
        ("a missing line", entry(1).replace("- Who: Everybody\n", ""), "four lines"),
        ("an action nobody named", entry(1, todo="Wait"), "none of"),
        ("no entries", "# Notes\n\nNothing.\n", "no entry"),
    ):
        code, out = run(text, *A)
        k.check(f"refused: {what}", code == 1 and says in out, out)
k.done()
