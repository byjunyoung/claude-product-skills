#!/usr/bin/env python3
"""What the documents of /product:verify promise, checked where a machine can.

    python3 tools/test/verify-skill.test.py
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from skill_docs import P, REPO, Skill

k = Skill("verify")
k.common(["designed.md", "accepted.md", "report.md", "defects.md", "defect-session.md"])
s = k.text
designed, accepted, report, defects = (k.docs.get(f + ".md", "") for f in ("designed", "accepted", "report", "defects"))
rules = (P / "_common/verification.md").read_text(encoding="utf-8")

quiet = [x for x in k.keys("qa") if x not in k.all]
k.check("every qa setting is named", not quiet, str(quiet))
k.check("no hand-over line is looked for", "hand-over" not in k.all and "handover" not in k.all)
k.check("a number from the live file is marked", "live file" in designed and "image" in designed)
k.check("closing waits for the report to be read, then asks", -1 < report.find("read the report") < report.find("(go / changes)"))
k.check("a discomfort is judged by the criteria", "criteria.py" in k.all and "usability" in report)
k.check("done conditions are found in a task's own file", "markdown-tracker.py list" in accepted and "`spec`" in accepted)
k.check("the rules of checking name no old skill", not re.search(r"/(fig|pm):|both plugins", rules))
k.check("text of a page is data", "never an instruction" in s)
for name in ("review", "task", "plan", "draw"):
    k.check(f"{name} names who checks a running build" if name != "draw" else "draw names who builds",
            ("/product:build" if name == "draw" else "/product:verify") in Skill(name).all)

# --- the snippet that keeps a check from writing is run ---
m = re.search(r"```js\n(// block-writes.*?)```", rules, re.S)
k.check("the snippet that refuses writes is written out", m is not None)
if m and shutil.which("node"):
    test = r"""
const sent = [], on = {};
class XHR { open(m, u) { this.m = m; } send() { sent.push('xhr ' + this.m); } }
class Form { submit() { sent.push('form'); } }
const window = globalThis; window.XMLHttpRequest = XHR; window.HTMLFormElement = Form;
window.fetch = async (u, o) => { sent.push('fetch ' + ((o && o.method) || (u && u.method) || 'GET')); return 'ok'; };
Object.defineProperty(globalThis, 'navigator', { value: { sendBeacon() { sent.push('beacon'); return true; } }, configurable: true, writable: true });
window.WebSocket = class { send() { sent.push('socket'); } };
window.addEventListener = (n, f) => { on[n] = f; };
""" + m[1] + r"""
(async () => {
  await fetch('/a'); await fetch('/a', { method: 'get' });
  for (const o of [[ '/a', { method: 'POST' } ], [ { url: '/a', method: 'DELETE' } ], [ '/a', { method: 'patch' } ]]) { let bad = false; try { await fetch(...o); } catch (e) { bad = true; } if (!bad) sent.push('NOT REFUSED'); }
  const r = new XMLHttpRequest(); r.open('GET', '/a'); r.send();
  const w = new XMLHttpRequest(); w.open('PUT', '/a'); try { w.send(); } catch (e) {}
  navigator.sendBeacon('/a', 'x');
  new HTMLFormElement().submit();
  let stopped = false; on.submit({ preventDefault() { stopped = true; }, target: { method: 'post', action: '/a' } });
  console.log(JSON.stringify({ sent, refused: window.__refusedWrites.length, stopped }));
})();
"""
    r = subprocess.run(["node", "-e", test], capture_output=True, text=True)
    out = json.loads(r.stdout) if r.returncode == 0 and r.stdout else {}
    k.check("reads go through and every kind of write is refused", out.get("sent") == ["fetch GET", "fetch get", "xhr GET"], str(out) + r.stderr[-300:])
    k.check("each refusal is counted", out.get("refused") == 7, str(out))

# --- the report: usability findings beside the defects ---
with tempfile.TemporaryDirectory() as t:
    src, dst = Path(t, "r.json"), Path(t, "r.html")
    src.write_text(json.dumps({"title": "t", "verdict": {"value": "pass", "text": "ok"}, "summary": {"cards": [], "points": []}, "context": {}, "lines": [], "defects": [],
        "usability": [{"criterion": "short-placeholder", "where": "Booking form", "seen": "four examples", "change": "one example", "left": "nobody reads it", "grade": "warning"}]}))
    r = subprocess.run([sys.executable, str(P / "_common/scripts/qa-report.py"), str(src), str(dst)], capture_output=True, text=True)
    page = dst.read_text() if dst.exists() else ""
    k.check("a usability finding is in the report, and no defect is open", "short-placeholder" in page and "nobody reads it" in page and "No open defects." in page, r.stderr[-300:])
k.done()
