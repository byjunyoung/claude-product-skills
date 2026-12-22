#!/usr/bin/env python3
"""Build a QA completion report (one HTML page) from a round's report.json.

    python3 qa-report.py report.json report.html --single-file
    python3 qa-report.py report.json report.html

With --single-file the evidence is written into the page — each file once, read from beside
report.json — so the one HTML file opens anywhere and can be sent to someone who does not have the
folder. It comes out about a third larger than the evidence it carries, and the script prints its
size. Its top bar carries a Share button: Download saves a copy named after the report, and Copy
link is there once report.json carries share_url.
Without the flag the page reads its evidence from the paths given in the JSON, relative to the
HTML file, so the evidence folder has to stay beside it, and there is no button. Every section is always written, in the same order; an empty list
is written as "none" rather than left out, because a reader cannot tell a missing section from a
section with nothing in it.

report.json — every field this script reads. Strings are shown as written; nothing is translated.
Inside any string, [text](https://…) becomes a link — for a ticket or a comment named mid-sentence.

A cell that holds more than one thing is written as a list, one thing per item, and comes out as
bullets: wherever a field below is marked "…" | ["…"], a list is accepted in place of the string. A
line's steps and a defect's steps come out numbered. A string still comes out as one paragraph, so a
report.json written before lists were accepted builds as it did; the script warns when a line's or a
defect's cell — or one item of its list — is longer than LONG characters, because a paragraph that
long in a table column is what a reader gives up on.

An evidence entry is a path, or {"file": path, "caption": what the picture shows}. The caption is
printed under the thumbnail and in the appendix, beside a mark saying whether the file is a
recording or a capture (told from its extension); evidence without one is counted in a warning.

{
  "labels": {...},                 # optional: overrides for any heading or word below (see LABELS)
  "title": "…",                    # what was verified, in the team's words
  "share_url": "https://…",        # optional: where the report is published; adds Copy link to Share (--single-file)
  "kicker": "…",                   # the line above the title — release or milestone, "QA completion report"
  "ticket": {"id": "#123", "url": "…"},
  "meta": ["dev-server", "build abc123", "2026-01-31", "run by …", "reviewed by …"],
  "verdict": {"value": "pass" | "conditional" | "fail", "text": "the recommendation, one sentence"},
  "summary": {
    "cards": [{"value": "16", "label": "QA lines", "tone": "pass" | "fail" | ""}],
    "points": ["three to five sentences"]
  },
  "context": {
    "scenario": "the user scenario, as the ticket has it",
    "background": "one or two sentences: why this work exists",
    "requirements": [{"id": "R1", "title": "…", "url": "…", "change": "…",
                      "tasks": [{"id": "#45", "url": "…"}], "lines": [1, 2]}],
    "note": "optional — e.g. a requirement no line checks"
  },
  "done_note": "optional — one line above the table, e.g. where the conditions are written",
  "done": [{"text": "…", "ticket": {"id": "#45", "url": "…"} | null,
            "status": "met" | "not met" | "after release" | "out of scope", "note": "…" | ["…"]}],
  "scope": {"checked": ["…"], "not_checked": ["… — why"], "removed": ["… — the decision"]},
  "method": [["label", "text" | ["…"]]],   # server and build, account, browser and widths, write blocking, verdict rule, evidence rule
  "lines": [{"n": 1, "group": "…", "expected": "the line as written",
             "steps": ["what was done, one action per item"],        # optional; numbered
             "actual": "what was seen" | ["one observation per item"],
             "notes": ["anything else — the build, what was restored, where it was handed"],  # optional
             "verdict": "pass" | "defect" | "intermittent" | "needs confirmation" | "not verified" | "conditional",
             "requirement": "R1", "tasks": [{"id": "#45", "url": "…"}],
             "evidence": [{"file": "evidence/1-1-what.png", "caption": "what it shows"} | "evidence/1-1-what.png"]}],
  "defects": [{"id": "D1", "summary": "…", "status": "open" | "withdrawn" | "fixed",
               "severity": "…", "frequency": "…", "steps": ["…"], "expected": "…" | ["…"], "actual": "…" | ["…"],
               "evidence": [{"file": "…", "caption": "…"} | "…"], "history": "…" | ["…"]}],
  "deviations": ["…"],
  "risks": [{"risk": "…" | ["…"], "impact": "…" | ["…"], "owner": "…"}],
  "history": [["when", "what"]],
  "history_note": "optional"
}
"""
import base64
import html
import json
import mimetypes
import re
import sys
import urllib.parse
from pathlib import Path

MDLINK = re.compile(r'\[([^\]]+)\]\((https?://[^)\s"]+)\)')
LABELS = {
    "s1": "Summary", "s2": "What was checked, and why", "s3": "Done conditions against results",
    "s4": "Scope", "s5": "Environment and method", "s6": "Traceability — requirement → line → result → evidence",
    "s7": "Defects and items needing confirmation", "s8": "Deviations from plan, and residual risk",
    "s9": "Sign-off and history", "sa": "Appendix — evidence, in line order",
    "scenario": "User scenario", "req_id": "ID", "req": "Requirement", "change": "What changes",
    "tasks": "Tasks", "lines": "QA lines", "none": "none",
    "cond": "Done condition", "status": "Status", "grounds": "Grounds",
    "checked": "Checked", "not_checked": "Not checked, and why", "removed": "Lines removed",
    "expected": "Expected (the line as written)", "actual": "Actual", "verdict": "Verdict",
    "did": "Steps", "saw": "Seen", "notes": "Notes", "recording": "Recording", "capture": "Capture",
    "trace": "Requirement · task", "evidence": "Evidence",
    "trace_note": "Expected is the QA line as written on the ticket; actual is what was done and what the screen showed. Select a picture to enlarge it.",
    "defect": "Defect", "summary": "Summary", "history": "History", "no_defects": "No open defects.",
    "severity": "Severity", "frequency": "Frequency", "steps": "Reproduce",
    "deviations": "Deviations from plan", "risks": "Residual risk", "risk": "Risk", "impact": "Impact", "owner": "Handed to",
    "pass": "pass", "conditional": "pass with conditions", "fail": "fail",
    "share": "Share", "download": "Download", "download_hint": "Download this report as one file, with its evidence inside",
    "copy_link": "Copy link", "copied": "Link copied",
}
RECORDED = {".gif", ".apng", ".mp4", ".webm", ".mov"}  # evidence that moves; anything else is a capture
LONG = 160  # a line's or a defect's cell, or one item of its list, past this many characters is warned about
TONE = {"pass": "pass", "met": "pass", "fixed": "pass",
        "defect": "fail", "fail": "fail", "not met": "fail", "open": "fail",
        "conditional": "later", "after release": "later", "intermittent": "later", "needs confirmation": "later",
        "withdrawn": "muted", "not verified": "muted", "out of scope": "muted"}


def main(src: str, dst: str, single: bool = False) -> None:
    d = json.loads(Path(src).read_text())
    base = Path(src).resolve().parent if single else Path(dst).resolve().parent
    L = {**LABELS, **d.get("labels", {})}
    A = lambda t: html.escape(str(t), quote=True)

    def E(t):
        return MDLINK.sub(lambda m: f'<a href="{m.group(2)}" target="_blank">{m.group(1)}</a>', html.escape(str(t), quote=False))

    def link(x):
        if not x:
            return ""
        return f'<a href="{A(x["url"])}" target="_blank">{E(x["id"])}</a>' if x.get("url") else E(x["id"])

    def badge(v):
        return f'<span class="b {TONE.get(v, "muted")}">{E(L.get(v, v))}</span>'

    def img(p, cls="thumb", cap=""):
        if single:  # the bytes sit once in EV at the foot of the page; every picture of a file points at them
            return f'<img class="{cls}" data-k="{A(p)}" alt="{A(cap or p)}" title="{A(p)}">'
        u = A(urllib.parse.quote(p))
        return f'<img class="{cls}" src="{u}" data-full="{u}" alt="{A(cap or p)}" title="{A(p)}" loading="lazy">'

    def evid(x):  # an entry is a path, or {"file", "caption"} — always handed on as (path, caption)
        return [(e["file"], e.get("caption", "")) if isinstance(e, dict) else (e, "") for e in x.get("evidence", [])]

    def kind(p):
        rec = Path(p).suffix.lower() in RECORDED
        return f'<span class="k{" rec" if rec else ""}">{E(L["recording" if rec else "capture"])}</span>'

    def shot(p, cap):
        return f'<figure class="ev">{img(p, cap=cap)}<figcaption>{kind(p)}{E(cap)}</figcaption></figure>'

    def cell(v, tag="ul"):  # a list is one thing per item; a string is the paragraph it always was
        if isinstance(v, (list, tuple)):
            return f'<{tag} class="tight">' + "".join(f"<li>{E(i)}</li>" for i in v) + f"</{tag}>" if v else ""
        return E(v) if v else ""

    def part(k, body):
        return f'<div class="part"><div class="pl">{E(L[k])}</div>{body}</div>'

    def ul(items):
        return '<ul class="tight">' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>" if items else f'<p class="note">{E(L["none"])}</p>'

    def table(head, rows):
        return ("<table><thead><tr>" + "".join(f"<th>{E(h)}</th>" for h in head) + "</tr></thead><tbody>"
                + "".join(rows) + "</tbody></table>") if rows else f'<p class="note">{E(L["none"])}</p>'

    def sec(k, n, body):
        return f'<section id="s{k}"><h2><i>{n}</i>{E(L["s" + str(k)])}</h2>{body}</section>'

    v = d["verdict"]
    S = [f'''<header><div class="kicker">{E(d.get("kicker", ""))}</div><h1>{E(d["title"])}</h1>
<div class="meta"><span>{link(d.get("ticket"))}</span>{"".join(f"<span>{E(m)}</span>" for m in d.get("meta", []))}</div>
<div class="verdict {TONE.get(v["value"], "muted")}">{E(L["verdict"])} <b>{E(L.get(v["value"], v["value"]))}</b> — {E(v["text"])}</div></header>''']

    sm = d["summary"]
    cards = "".join(f'<div class="card {A(c.get("tone", ""))}"><b>{E(c["value"])}</b><span>{E(c["label"])}</span></div>' for c in sm["cards"])
    S.append(sec(1, 1, f'<div class="cards" style="grid-template-columns:repeat({max(len(sm["cards"]), 1)},1fr)">{cards}</div>{ul(sm["points"])}'))

    c = d["context"]
    rows = []
    for r in c.get("requirements", []):
        ln = ", ".join(str(x) for x in r.get("lines", [])) or f'<span class="warn">{E(L["none"])}</span>'
        title = f'<a href="{A(r["url"])}" target="_blank">{E(r["title"])}</a>' if r.get("url") else E(r["title"])
        rows.append(f'<tr><td>{E(r["id"])}</td><td>{title}</td><td>{cell(r.get("change", ""))}</td>'
                    f'<td>{" · ".join(link(t) for t in r.get("tasks", [])) or E(L["none"])}</td><td>{ln}</td></tr>')
    body = (f'<p class="lead"><span class="lbl">{E(L["scenario"])}</span> {E(c.get("scenario", ""))}</p>'
            + (f'<p>{E(c["background"])}</p>' if c.get("background") else "")
            + table([L["req_id"], L["req"], L["change"], L["tasks"], L["lines"]], rows)
            + (f'<p class="note">{E(c["note"])}</p>' if c.get("note") else ""))
    S.append(sec(2, 2, body))

    rows = [f'<tr><td>{(link(x["ticket"]) + " ") if x.get("ticket") else ""}{E(x["text"])}</td><td>{badge(x["status"])}</td><td>{cell(x.get("note", ""))}</td></tr>'
            for x in d.get("done", [])]
    S.append(sec(3, 3, (f'<p>{E(d["done_note"])}</p>' if d.get("done_note") else "") + table([L["cond"], L["status"], L["grounds"]], rows)))

    sc = d.get("scope", {})
    S.append(sec(4, 4, '<div class="cols">' + "".join(
        f'<div><h3>{E(L[k])}</h3>{ul(sc.get(k, []))}</div>' for k in ("checked", "not_checked", "removed")) + "</div>"))

    S.append(sec(5, 5, '<table class="kv"><tbody>' + "".join(
        f"<tr><th>{E(k)}</th><td>{cell(t)}</td></tr>" for k, t in d.get("method", [])) + "</tbody></table>"))

    rows = []
    for x in d["lines"]:
        th = "".join(shot(p, c) for p, c in evid(x)) or f'<span class="warn">{E(L["none"])}</span>'
        act = cell(x.get("actual", ""))
        if x.get("steps") or x.get("notes"):  # the cell is split only when there is more than one kind of thing in it
            act = ((part("did", cell(x["steps"], "ol")) if x.get("steps") else "") + (part("saw", act) if act else "")
                   + (part("notes", cell(x["notes"])) if x.get("notes") else ""))
        rows.append(f'<tr id="q{x["n"]}"><td class="n">{x["n"]}</td><td><div class="grp">{E(x.get("group", ""))}</div>{E(x["expected"])}</td>'
                    f'<td>{act}</td><td>{badge(x["verdict"])}</td>'
                    f'<td class="tr">{E(x.get("requirement", ""))}<br>{" · ".join(link(t) for t in x.get("tasks", []))}</td><td class="ev">{th}</td></tr>')
    S.append(sec(6, 6, f'<p class="note">{E(L["trace_note"])}</p><table class="trace"><thead><tr><th>#</th><th>{E(L["expected"])}</th>'
                       f'<th>{E(L["actual"])}</th><th>{E(L["verdict"])}</th><th>{E(L["trace"])}</th><th>{E(L["evidence"])}</th></tr></thead><tbody>{"".join(rows)}</tbody></table>'))

    df = d.get("defects", [])
    blocks = []
    for x in df:
        det = "".join(f"<tr><th>{E(L[k])}</th><td>{cell(x[k])}</td></tr>" for k in ("severity", "frequency") if x.get(k))
        if x.get("steps"):
            det += f'<tr><th>{E(L["steps"])}</th><td>{cell(x["steps"], "ol")}</td></tr>'
        det += "".join(f"<tr><th>{E(L[k])}</th><td>{cell(x[k])}</td></tr>" for k in ("expected", "actual", "history") if x.get(k))
        ev = "".join(shot(p, c) for p, c in evid(x))
        blocks.append(f'<div class="defect"><h3>{E(x["id"])} · {E(x["summary"])} {badge(x["status"])}</h3><table class="kv"><tbody>{det}</tbody></table>'
                      f'<div class="evs">{ev}</div></div>')
    open_n = sum(1 for x in df if x.get("status") == "open")
    S.append(sec(7, 7, ("" if open_n else f'<p>{E(L["no_defects"])}</p>') + "".join(blocks)))

    rows = [f'<tr><td>{cell(r["risk"])}</td><td>{cell(r.get("impact", ""))}</td><td>{E(r.get("owner", ""))}</td></tr>' for r in d.get("risks", [])]
    S.append(sec(8, 8, f'<div class="cols2"><div><h3>{E(L["deviations"])}</h3>{ul(d.get("deviations", []))}</div>'
                       f'<div><h3>{E(L["risks"])}</h3>{table([L["risk"], L["impact"], L["owner"]], rows)}</div></div>'))

    S.append(sec(9, 9, '<table class="kv"><tbody>' + "".join(f"<tr><th>{E(w)}</th><td>{E(t)}</td></tr>" for w, t in d.get("history", []))
                       + "</tbody></table>" + (f'<p class="note">{E(d["history_note"])}</p>' if d.get("history_note") else "")))

    gal = "".join(f'<figure>{img(p, "full", c)}<figcaption><a href="#q{x["n"]}">{x["n"]}</a> · {kind(p)}{E(c or Path(p).name)}'
                  + (f' <span class="fn">{E(Path(p).name)}</span>' if c else "") + "</figcaption></figure>"
                  for x in d["lines"] for p, c in evid(x))
    S.append(sec("a", "A", f'<div class="gallery">{gal}</div>' if gal else f'<p class="note">{E(L["none"])}</p>'))

    nav = "".join(f'<a href="#s{k}">{n} {E(L["s" + str(k)].split(" —")[0])}</a>' for k, n in
                  [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), ("a", "A")])
    title = html.escape(f'{d["title"]} — {d.get("kicker", "")}'.strip(" —"), quote=False)
    bare, dense = [], []
    long = lambda v: any(len(str(i)) > LONG for i in (v if isinstance(v, (list, tuple)) else [v or ""]))
    for x in d["lines"]:
        if not x.get("evidence"):
            print(f"warning: line {x['n']} has no evidence", file=sys.stderr)
        for p, c in evid(x):
            if not (base / p).exists():
                print(f"warning: line {x['n']}: {p} not found beside {src if single else dst}", file=sys.stderr)
            if not c:
                bare.append(str(x["n"]))
        if any(long(x.get(k)) for k in ("steps", "actual", "notes")):
            dense.append(f"line {x['n']}")
    dense += [str(x["id"]) for x in df if any(long(x.get(k)) for k in ("steps", "expected", "actual", "history"))]
    if bare:
        print(f"warning: {len(bare)} evidence files have no caption — lines {', '.join(dict.fromkeys(bare))}", file=sys.stderr)
    if dense:
        print(f"warning: {len(dense)} cells hold a paragraph over {LONG} characters — write each as a list, one thing per item "
              f"(a line: steps, actual, notes): {', '.join(dense)}", file=sys.stderr)
    embed = ""
    if single:
        ev = {}
        for p in [p for x in d["lines"] + d.get("defects", []) for p, _ in evid(x)]:
            f = base / p
            if p not in ev and f.is_file():
                kind = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
                ev[p] = f"data:{kind};base64,{base64.b64encode(f.read_bytes()).decode()}"
        ico = lambda d: (f'<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" '
                         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        down, up, chain = "M8 2v8m0 0L4.5 6.5M8 10l3.5-3.5M2.5 12.5h11", "M8 10V2m0 0L4.5 5.5M8 2l3.5 3.5M3 8v5.5h10V8", "M6.5 9.5l3-3M7 4.5l1-1a2.5 2.5 0 013.5 3.5l-1 1M9 11.5l-1 1A2.5 2.5 0 014.5 9l1-1"
        url = d.get("share_url")
        nav += (f'<div id="sharewrap"><button id="share" type="button" aria-haspopup="menu" aria-expanded="false">{ico(up)}{E(L["share"])}</button>'
                f'<div id="sharemenu" role="menu" hidden><button id="dl" type="button" role="menuitem" title="{A(L["download_hint"])}">{ico(down)}{E(L["download"])}</button>'
                + (f'<button id="cl" type="button" role="menuitem" data-url="{A(url)}" data-done="{A(L["copied"])}">{ico(chain)}<span>{E(L["copy_link"])}</span></button>' if url else "")
                + "</div></div>")
        embed = ("<script>const EV=" + json.dumps(ev).replace("</", "<\\/")
                 + ';document.querySelectorAll("img[data-k]").forEach(i=>{if(EV[i.dataset.k])i.src=EV[i.dataset.k]})</script>')
    Path(dst).write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head>'
                         f'<body><nav>{nav}</nav><main>{"".join(S)}</main><div id="lb"><img alt=""><div></div></div>{embed}<script>{JS}</script></body></html>')
    if single:
        print(f"{dst}: {Path(dst).stat().st_size / 1048576:.1f} MB, {len(ev)} evidence files inside")


CSS = '''
:root{--ink:#1d1d1f;--sub:#6e6e73;--line:#e3e3e8;--pass:#1a7f37;--passbg:#e8f5ec;--fail:#c62828;--failbg:#fdecea;--later:#9a6700;--laterbg:#fff4d6}
*{box-sizing:border-box}body{margin:0;font:14px/1.65 -apple-system,"Apple SD Gothic Neo","Segoe UI",sans-serif;color:var(--ink);background:#f5f5f7;word-break:keep-all;overflow-wrap:anywhere}
nav{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 32px;display:flex;gap:14px;flex-wrap:wrap;font-size:13px}
nav a{color:var(--sub);text-decoration:none}nav a:hover{color:var(--ink)}
#sharewrap{margin-left:auto;position:relative}#share{font:inherit;font-weight:600;color:#fff;background:var(--ink);border:0;border-radius:6px;padding:3px 12px;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
#sharemenu{position:absolute;right:0;top:calc(100% + 6px);min-width:170px;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 6px 20px rgba(0,0,0,.12);padding:4px}#sharemenu[hidden]{display:none}
#sharemenu button{display:flex;align-items:center;gap:8px;width:100%;font:inherit;color:var(--ink);background:none;border:0;border-radius:5px;padding:7px 10px;cursor:pointer;text-align:left;white-space:nowrap}#sharemenu button:hover{background:#f2f2f5}
main{max-width:1240px;margin:0 auto;padding:24px 32px 80px}
header,section{background:#fff;border:1px solid var(--line);border-radius:12px;padding:24px 32px;margin-bottom:20px}
.kicker{color:var(--sub);font-size:13px}h1{margin:4px 0 10px;font-size:28px}
.meta{display:flex;flex-wrap:wrap;gap:6px 18px;color:var(--sub);font-size:13px}
.verdict{margin-top:16px;padding:12px 16px;border-radius:8px;font-size:15px}
.verdict.pass{background:var(--passbg);color:var(--pass)}.verdict.fail{background:var(--failbg);color:var(--fail)}.verdict.later{background:var(--laterbg);color:var(--later)}
h2{margin:0 0 14px;font-size:19px;display:flex;align-items:center;gap:10px}h2 i{font-style:normal;background:var(--ink);color:#fff;border-radius:6px;font-size:12px;padding:2px 8px}
h3{font-size:14px;margin:0 0 6px}.lead{font-size:15px}.lbl{color:var(--sub);font-size:13px;margin-right:6px}.note{color:var(--sub);font-size:13px}.warn{color:var(--later);font-weight:600}
.cards{display:grid;gap:10px;margin-bottom:14px}.card{border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.card b{display:block;font-size:24px}.card span{color:var(--sub);font-size:12px}.card.pass b{color:var(--pass)}.card.fail b{color:var(--fail)}
.tight{margin:0;padding-left:18px}.tight li{margin:3px 0}td .tight li:first-child{margin-top:0}
.part+.part{margin-top:8px}.pl{color:var(--sub);font-size:11px;font-weight:600;margin-bottom:2px}
.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px}.cols2{display:grid;grid-template-columns:1fr 1.4fr;gap:24px}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
thead th{background:#fafafa;color:var(--sub);font-weight:600;white-space:nowrap}table.kv th{width:170px;color:var(--sub);font-weight:600}
.b{display:inline-block;padding:1px 8px;border-radius:99px;font-size:12px;font-weight:600;white-space:nowrap}
.b.pass{background:var(--passbg);color:var(--pass)}.b.fail{background:var(--failbg);color:var(--fail)}.b.later{background:var(--laterbg);color:var(--later)}.b.muted{background:#eee;color:var(--sub)}
.trace td.n{font-weight:700;width:28px;white-space:nowrap}thead th,table.kv th,.b,.card b{word-break:normal;overflow-wrap:normal}.trace .grp{color:var(--sub);font-size:12px}.trace td.tr{white-space:nowrap;font-size:12px}
.trace td:nth-child(2){width:25%}.trace td:nth-child(3){width:40%}.trace td.ev{width:168px}
.thumb{display:block;width:144px;height:81px;object-fit:cover;object-position:top left;border:1px solid var(--line);border-radius:4px;cursor:zoom-in}
figure.ev{width:144px;margin:0 0 10px}figure.ev:last-child{margin-bottom:0}.evs{display:flex;flex-wrap:wrap;gap:12px;margin-top:10px}.evs figure.ev{margin:0}
.k{display:inline-block;border:1px solid var(--line);border-radius:4px;padding:0 5px;margin-right:5px;font-size:11px;font-weight:600;color:var(--sub);white-space:nowrap}
.k.rec{background:var(--ink);border-color:var(--ink);color:#fff}.fn{color:#a1a1a6}
.defect{border:1px solid var(--line);border-radius:8px;padding:14px 16px;margin-bottom:12px}
.gallery{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}figure{margin:0}figure img.full{width:100%;border:1px solid var(--line);border-radius:6px;cursor:zoom-in}
figcaption{font-size:12px;line-height:1.45;color:var(--sub);margin-top:4px}a{color:#0066cc}
#lb{position:fixed;inset:0;background:rgba(0,0,0,.85);display:none;align-items:center;justify-content:center;z-index:9;cursor:zoom-out}
#lb img{max-width:94vw;max-height:90vh;border-radius:6px}#lb div{position:absolute;bottom:16px;color:#ddd;font-size:13px}
@media (max-width:900px){.cols,.cols2{grid-template-columns:1fr}.cards{grid-template-columns:repeat(3,1fr)!important}}
@media print{nav,#lb{display:none}body{background:#fff}section,header{break-inside:avoid;border:0}}'''
JS = ('document.addEventListener("click",e=>{const t=e.target,lb=document.getElementById("lb");'
      'if(t.dataset&&(t.dataset.full||t.dataset.k)){lb.querySelector("img").src=t.dataset.full||t.src;lb.querySelector("div").textContent=t.alt;lb.style.display="flex"}'
      'else if(t.closest("#lb")){lb.style.display="none"}});'
      'document.addEventListener("keydown",e=>{if(e.key==="Escape")document.getElementById("lb").style.display="none"});'
      # Share opens a menu. Download saves this page as it was written: the pictures' bytes stay once, in EV, and are
      # not serialised per <img>; the menu is closed in the copy. Copy link is there only when report.json carries share_url.
      'const sb=document.getElementById("share"),sm=document.getElementById("sharemenu");if(sb){'
      'const shut=()=>{sm.hidden=true;sb.setAttribute("aria-expanded","false")};'
      'sb.addEventListener("click",e=>{e.stopPropagation();sm.hidden=!sm.hidden;sb.setAttribute("aria-expanded",String(!sm.hidden))});'
      'document.addEventListener("click",e=>{if(!e.target.closest("#sharewrap"))shut()});'
      'document.addEventListener("keydown",e=>{if(e.key==="Escape")shut()});'
      'document.getElementById("dl").addEventListener("click",()=>{shut();const c=document.documentElement.cloneNode(true);'
      'c.querySelectorAll("img[data-k],#lb img").forEach(i=>i.removeAttribute("src"));c.querySelector("#lb").removeAttribute("style");'
      'const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["<!DOCTYPE html>"+c.outerHTML],{type:"text/html"}));'
      'a.download=(document.title.replace(/[\\\\/:*?"<>|]+/g," ").trim()||"report")+".html";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)});'
      'const cl=document.getElementById("cl");if(cl)cl.addEventListener("click",async()=>{const u=cl.dataset.url,s=cl.querySelector("span"),w=s.textContent;'
      'try{await navigator.clipboard.writeText(u)}catch(_){const x=document.createElement("textarea");x.value=u;document.body.appendChild(x);x.select();document.execCommand("copy");x.remove()}'
      's.textContent=cl.dataset.done;setTimeout(()=>{s.textContent=w;shut()},1200)})}')

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--single-file"]
    if len(args) != 2:
        sys.exit(__doc__.split("\n\n")[0] + "\n\nusage: qa-report.py report.json report.html [--single-file]")
    main(args[0], args[1], single="--single-file" in sys.argv[1:])
