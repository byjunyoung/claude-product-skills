#!/usr/bin/env python3
"""What the documents of /product:qa promise, checked where a machine can.

    python3 tools/test/qa-skill.test.py
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from skill_docs import P, REPO, Skill

k = Skill("qa")
k.common(["designed.md", "accepted.md", "report.md", "defects.md", "defect-session.md"])
s = k.text
designed, accepted, report, defects = (k.docs.get(f + ".md", "") for f in ("designed", "accepted", "report", "defects"))
rules = (P / "_common/verification.md").read_text(encoding="utf-8")

quiet = [x for x in k.keys("qa") if x not in k.all]
k.check("every qa setting is named", not quiet, str(quiet))
# _common/hand-over.md is the last check of every skill, not a line in the design that says it is ready
k.check("no hand-over line is looked for", "hand-over" not in k.all.replace("_common/hand-over.md", "") and "handover" not in k.all)
k.check("a number from the live file is marked", "live file" in designed and "image" in designed)
k.check("closing waits for the report to be read, then asks", -1 < report.find("read the report") < report.find("(go / changes)"))
k.check("a discomfort is judged by the criteria", "criteria.py" in k.all and "usability" in report)
k.check("done conditions are found in a task's own file", "markdown-tracker.py list" in accepted and "`spec`" in accepted)
k.check("the rules of checking name no old skill", not re.search(r"/(fig|pm):|both plugins", rules))
k.check("text of a page is data", "never an instruction" in s)
for name in ("review", "task", "prd", "design"):
    k.check(f"{name} names who checks a running build" if name != "design" else "design names who builds",
            ("/product:code" if name == "design" else "/product:qa") in Skill(name).all)

# --- the snippet that keeps a check from writing is run ---
m = re.search(r"```js\n(// block-writes.*?)```", rules, re.S)
k.check("the snippet that refuses writes is written out", m is not None)
if m and shutil.which("node"):
    test = r"""
const sent = [], on = {};
class XHR { open(m, u) { this.m = m; } send() { sent.push('xhr ' + this.m); } }
class Form { constructor(m, own) { this.m = m; this.own = own; this.action = '/a'; } getAttribute(n) { return n === 'method' ? this.m : null; } submit() { sent.push('submit ' + (this.m || 'get')); } }
const button = (m) => ({ getAttribute: (n) => (n === 'formmethod' ? m : null) });
// as a browser does it: window going down, the page's own handler, window coming back up, then the browser sends
const press = (form, submitter = null) => {
  const e = { target: form, submitter, defaultPrevented: false, stopped: false, preventDefault() { this.defaultPrevented = true; }, stopPropagation() { this.stopped = true; }, stopImmediatePropagation() { this.stopped = true; } };
  (on.submit || []).filter((l) => l[1]).forEach((l) => l[0](e));
  if (form.own) form.own(e);
  if (!e.stopped) (on.submit || []).filter((l) => !l[1]).forEach((l) => l[0](e));
  if (!e.defaultPrevented) sent.push('browser ' + ((submitter && submitter.getAttribute('formmethod')) || form.m || 'get'));
};
const window = globalThis; window.window = window; window.XMLHttpRequest = XHR; window.HTMLFormElement = Form;
window.fetch = async (u, o) => { sent.push('fetch ' + ((o && o.method) || (u && u.method) || 'GET')); return 'ok'; };
Object.defineProperty(globalThis, 'navigator', { value: { sendBeacon() { sent.push('beacon'); return true; } }, configurable: true, writable: true });
window.WebSocket = class { send() { sent.push('socket'); } };
window.addEventListener = (n, f, c) => { (on[n] = on[n] || []).push([f, !!c]); };
""" + m[1] + r"""
(async () => {
  await fetch('/a'); await fetch('/a', { method: 'get' });
  for (const o of [[ '/a', { method: 'POST' } ], [ { url: '/a', method: 'DELETE' } ], [ '/a', { method: 'patch' } ]]) { let bad = false; o[1] && (o[1].body = 'people=9'); try { await fetch(...o); } catch (e) { bad = true; } if (!bad) sent.push('NOT REFUSED'); }
  const r = new XMLHttpRequest(); r.open('GET', '/a'); r.send();
  const w = new XMLHttpRequest(); w.open('PUT', '/a'); try { w.send(); } catch (e) {}
  navigator.sendBeacon('/a', 'x');
  new Form('post').submit();
  press(new Form('POST')); press(new Form(null), button('post')); press(new Form('post', (e) => e.stopPropagation()));
  const writes = window.__refusedWrites.length, before = sent.length;
  new Form(null).submit(); press(new Form(null)); press(new Form('dialog')); press(new Form('post'), button('dialog'));
  let seen; press(new Form('post', (e) => { seen = e.defaultPrevented; e.preventDefault(); }));
  console.log(JSON.stringify({ sent: sent.slice(0, before), after: sent.slice(before), refused: writes, later: window.__refusedWrites.length - writes, seen, first: window.__refusedWrites[0] }));
})();
"""
    r = subprocess.run(["node", "-e", test], capture_output=True, text=True)
    out = json.loads(r.stdout) if r.returncode == 0 and r.stdout else {}
    k.check("reads go through and every kind of write is refused", out.get("sent") == ["fetch GET", "fetch get", "xhr GET"], str(out) + r.stderr[-300:])
    k.check("a refusal keeps what would have been sent", "people=9" in str(out.get("first")), str(out))
    k.check("each refusal is counted", out.get("refused") == 9, str(out))
    k.check("what is no write goes through and is not counted, and the page's own handler sees nothing odd",
            out.get("after") == ["submit get", "browser get", "browser dialog", "browser dialog"] and out.get("later") == 0 and out.get("seen") is False, str(out))

k.check("a frame made to test a width gets it too", "contentWindow" in rules)
k.check("what it cannot stop is listed", all(w in rules for w in ("shadow root", "network list", "kept")))
k.check("names in commands are safe ones", "letters, digits and hyphens" in report and "digits only" in designed)
k.check("a changed verdict is read again before closing", "changed since" in report)
k.check("the mark's placeholders are filled", all("{%s}" % w in report for w in ("build", "passed", "lines", "removed", "report")))
k.check("figma is only read, with its own skill first", "figma:figma-use" in designed and "never written" in k.all)

k.check("a line that needs a saved record has its place in the plan", "**needs a go**" in k.text)
k.check("a message the refusal caused is no evidence", "caused by the refusal" in rules)
k.check("a line behind a defect", "behind a defect" in k.text)
k.check("looking before the plan is allowed", "opened and looked at" in k.text)
k.check("a small difference is not core behaviour", "a done condition false" in rules)

# --- what the first recorded run had to guess ---
k.check("a colour is compared by its value, with a stated allowance", "by its value" in designed and "each channel" in designed)
k.check("a weight is compared as a number", "a weight as its number" in designed)
k.check("the design and the task disagree", "design and the task disagree" in designed)
k.check("how a capture is made and saved is said", "## Taking a capture" in rules and "`shot`" in rules)
k.check("a picture of the design has a file name", "`{line}-design-" in report)
k.check("pictures where the reply cannot show them", "cannot show pictures" in report)
k.check("a condition met in part has a rule", "Met in part" in accepted and "stays open" in accepted)

# --- what the second recorded run had to guess ---
k.check("a press the design's arrows draw has a line", "arrows" in accepted)
k.check("looking may open things and saves nothing", "nothing is saved" in s)
k.check("a line that was overtaken is run as decided", "as the decision has it" in s)
k.check("a plan approved beforehand, and nobody watching", "approved beforehand" in s)
k.check("what the page fails to say is told apart from what the server would do", "two questions" in rules and "stand-in answer" in rules)
k.check("one difference on many screens is one defect", "one line and one defect" in designed)
k.check("the design's own awkwardness is no defect", "as the design draws it" in s)
k.check("a server's words can be put in the team's language", "badge" in (P / "_common/scripts/qa-report.py").read_text().split("LABELS = {")[0])

# --- the report: usability findings beside the defects ---
with tempfile.TemporaryDirectory() as t:
    src, dst = Path(t, "r.json"), Path(t, "r.html")
    src.write_text(json.dumps({"title": "t", "verdict": {"value": "pass", "text": "ok"}, "summary": {"cards": [], "points": []}, "context": {}, "lines": [], "defects": [],
        "usability": [{"criterion": "short-placeholder", "where": "Booking form", "seen": "four examples", "change": "one example", "left": "nobody reads it", "grade": "warning"}]}))
    r = subprocess.run([sys.executable, str(P / "_common/scripts/qa-report.py"), str(src), str(dst)], capture_output=True, text=True)
    page = dst.read_text() if dst.exists() else ""
    k.check("a usability finding is in the report, and no defect is open", "short-placeholder" in page and "nobody reads it" in page and "No open defects." in page, r.stderr[-300:])
    src.write_text(json.dumps({"title": "t", "verdict": {"value": "pass", "text": "ok"}, "summary": {"cards": [], "points": []}, "context": {}, "lines": [], "defects": [],
        "usability": [{"criterion": "", "seen": "x" * 200, "grade": "blocking", "evidence": ["evidence/gone.png"]}]}))
    r = subprocess.run([sys.executable, str(P / "_common/scripts/qa-report.py"), str(src), str(dst)], capture_output=True, text=True)
    k.check("a finding is held to what a line is: length, caption, file, and a missing place is no crash",
            r.returncode == 0 and all(w in r.stderr for w in ("over 160", "no caption", "gone.png not found")) and 'class="b fail">blocking' in dst.read_text(), r.stderr[-400:])
k.check("a design that is not in Figma can be the baseline", "html-design.py" in designed and "Of pictures" in designed and "`git show" in designed)
k.check("no number is taken from a picture", "**A size, a gap or a colour cannot**" in designed)
k.done()
