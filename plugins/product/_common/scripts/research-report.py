#!/usr/bin/env python3
"""Build a study's report (one HTML file, pictures inside) from report.json and the records beside it.

    python3 research-report.py {study}/report.json {study}/report.html

What was seen is never typed twice. report.json names records by their id, and this script takes their
words, and the counts, from records/*.md. So a quote cannot drift, and one person who said a thing four
times is counted as one person.

records/<code>.md — one file per person (P1), site (S1) or other source (D1 a document, L1 a query, V1 a
survey), with a table under a short head:

    ---
    code: P1
    method: interview
    date: "2026-01-05"
    kind: "left at payment in the last month"     # what they did, never who they are
    ---

    | id | at | seen | means |
    |---|---|---|---|
    | P1-01 | 04:10 | "I had to ask the others" | waits for others before paying |

`seen` is an act, a word said or a number. A row with nothing in it is an idea: it can be listed under
ideas, and no theme can count it. A `|` inside a cell is written `\\|`.

report.json
{
  "labels": {...},                  # optional: any heading or word of LABELS, and any category, priority,
                                    # effect, effort or method, in the team's language
  "title": "…", "kicker": "…",
  "decision": {"what": "…", "by": "…", "when": "…"},
  "answer": ["three to five sentences"],
  "method": [["label", "text"]], "not_chosen": ["method — why"],        # not_chosen is left out where nobody knows
  "categories": ["…"], "priority": ["now", …],        # copied from the settings research.categories, research.priority
  "themes": [{"id": "T1", "says": "a sentence that could be false", "category": "…",
              "records": ["P1-01"], "against": ["P5-01"],                 # against: [] says that it was looked for
              "reading": {"text": "…", "by": "person" | "claude"},
              "pictures": [{"file": "…", "caption": "…", "cleared": true}]}],   # cleared: the person said it may be shown
  "expected": [{"says": "what somebody was sure of", "records": ["P1-09"], "found": "what the records say about it"}],
                                    # optional: a finding that was hoped for and is not carried
  "ideas": ["P5-03"],
  "actions": [{"when": "now", "do": "…", "effect": "high", "effort": "low", "themes": ["T1"]}],
  "limits": [{"cannot": "…", "would": "what would answer it"}]
}

who.csv, if there is one, says who is who: a `code` column and any others. Nothing of it may be in the
report. This script reads it for that alone, and names the place it found, never the word.

Exit codes: 0 built, warnings on stderr. 1 not built, every reason on stderr.
"""
import base64
import csv
import html
import importlib.util
import json
import mimetypes
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABELS = {
    "s1": "Answer", "s2": "How it was done", "s3": "What was found", "s4": "What to do", "s5": "What this cannot say",
    "s6": "Ideas, not counted", "s7": "Records",
    "decision": "To be decided", "by": "By whom", "when": "By when", "open": "open", "none": "none", "not_chosen": "Not chosen",
    "source": "Source", "kind": "Who or what", "method": "Method", "date": "Date", "notes": "Notes",
    "participant": "participant", "participants": "participants", "site": "site", "sites": "sites",
    "other": "other source", "others": "other sources", "record": "record", "records": "records",
    "when_at": "At", "seen": "Seen", "against": "Against it", "no_against": "Looked for, none found", "reading": "What it is taken to mean",
    "person": "settled with the team", "claude": "read by Claude, not yet settled",
    "expected": "Expected, and not carried by the records", "do": "Action", "effect": "Effect", "effort": "Effort", "rests": "Rests on",
    "cannot": "Not known", "would": "What would answer it",
    "ideas_note": "Interpretations with nothing seen behind them. They count for no finding.",
}
SHARE = re.compile(r"\d\s*%|\bper ?cent\b|퍼센트|프로\b", re.I)
CONTACT = re.compile(r"[\w.+-]+@[\w-]+\.\w+|\b\d{2,3}[ -]\d{3,4}[ -]\d{4}\b")


def style():
    """The look of the QA report, so that the plugin's reports are one family."""
    spec = importlib.util.spec_from_file_location("qa_report", HERE / "qa-report.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CSS


def read_records(folder, bad):
    """({code: head}, {id: row}) of every file in records/."""
    sources, rows = {}, {}
    for path in sorted(folder.glob("*.md")):
        m = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(encoding="utf-8-sig"), re.S)
        head = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', m.group(1), re.M)) if m else {}
        code = head.get("code", "")
        if code != path.stem:
            bad.append(f"records/{path.name}: `code` in its head is not the file's name")
            continue
        sources[code] = head
        for line in m.group(2).splitlines():
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
            if len(cells) < 4 or cells[0] == "id" or set(cells[0]) <= set("-: "):
                if line.strip().startswith("|") and len(cells) != 4:
                    bad.append(f"records/{path.name}: a row has {len(cells)} cells, not 4 — write a | inside a cell as \\|")
                continue
            if not cells[0].startswith(code + "-"):
                bad.append(f"records/{path.name}: `{cells[0]}` is not one of its own ids — they begin with {code}-")
            elif cells[0] in rows or len(cells) != 4:
                bad.append(f"records/{path.name}: `{cells[0]}` " + ("is there twice" if cells[0] in rows else f"has {len(cells)} cells, not 4"))
            else:
                rows[cells[0]] = dict(zip(("id", "at", "seen", "means"), cells), code=code)
    if not sources:
        bad.append("records/ beside report.json has no record to read")
    return sources, rows


def private(path):
    """(whole entries, given names or surnames alone) of who.csv, for looking up only."""
    whole, part = set(), set()
    if not path.exists():
        return whole, part
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            for k, v in row.items():
                v = (v or "").strip() if isinstance(v, str) else ""
                if (k or "").strip().lower() == "code" or len(v) < 2:
                    continue
                whole.add(v)
                if re.fullmatch(r"[가-힣]{3,4}", v):
                    part.add(v[-2:])
                elif re.fullmatch(r"[^\W\d]+([ .'-]+[^\W\d]+)+", v):
                    part.update(w for w in re.split(r"[ .'-]+", v) if len(w) > 2)
    return whole, part


def holds(text, entry):
    digits = re.sub(r"\D", "", entry)
    if len(digits) >= 7 and digits in re.sub(r"(?<=\d)[ ().-]+(?=\d)", "", text):
        return True
    if re.search(r"[가-힣]", entry):
        return entry in text
    return bool(re.search(rf"(?<!\w){re.escape(entry)}(?!\w)", text, re.I))


def strings(v, at):
    """(where, text) of every string under a value."""
    if isinstance(v, dict):
        for k, x in v.items():
            yield from strings(x, f"{at}.{k}" if at else k)
    elif isinstance(v, list):
        for n, x in enumerate(v, 1):
            yield from strings(x, f"{at}[{n}]")
    elif isinstance(v, str):
        yield at, v


def check(d, sources, rows, who, bad, warn):
    themes, ids = d.get("themes") or [], set()
    for key in ("title", "answer", "themes", "limits"):
        if not d.get(key):
            bad.append(f"{key}: empty" + (" — a study that can say everything has not been read closely enough" if key == "limits" else ""))
    for t in themes:
        tid = str(t.get("id"))
        if tid in ids:
            bad.append(f"theme {tid}: there twice")
        ids.add(tid)
        if t.get("category") not in (d.get("categories") or []):
            bad.append(f"theme {tid}: category `{t.get('category')}` is not in categories")
        if not t.get("records"):
            bad.append(f"theme {tid}: no record")
        if not isinstance(t.get("against"), list):
            bad.append(f"theme {tid}: no `against` — list what speaks against it, or [] when it was looked for and there is none")
        for i in (t.get("records") or []) + (t.get("against") or []):
            if i not in rows:
                bad.append(f"theme {tid}: `{i}` is in no record")
            elif not rows[i]["seen"]:
                bad.append(f"theme {tid}: `{i}` has nothing seen in it. It is an idea, and counts for no theme")
        for i in set(t.get("records") or []) & set(t.get("against") or []):
            bad.append(f"theme {tid}: `{i}` stands both for it and against it")
        read = t.get("reading") or {}
        if not read.get("text") or read.get("by") not in ("person", "claude"):
            bad.append(f"theme {tid}: `reading` needs its text and by: person or claude")
        counted = any(i[0] not in "PS" for i in t.get("records") or [])
        if SHARE.search(f"{t.get('says')} {read.get('text')}") and not counted:
            bad.append(f"theme {tid}: a share, from people and visits alone. Say how many of them, or bring a source that counts")
    for n, a in enumerate(d.get("actions") or [], 1):
        if a.get("when") not in (d.get("priority") or []):
            bad.append(f"action {n}: `{a.get('when')}` is not in priority")
        if not a.get("themes") or set(a["themes"]) - ids:
            bad.append(f"action {n}: rests on {', '.join(sorted(set(a.get('themes') or []) - ids)) or 'no theme'}, and no theme has that id")
    for at, ids_ in [("ideas", d.get("ideas") or [])] + [("expected", x.get("records") or []) for x in d.get("expected") or []]:
        bad.extend(f"{at}: `{i}` is in no record" for i in ids_ if i not in rows)

    used = {i for t in themes for i in (t.get("records") or []) + (t.get("against") or [])} | set(d.get("ideas") or []) \
        | {i for x in d.get("expected") or [] for i in x.get("records") or []}
    texts = [x for x in strings(d, "") if not x[0].endswith(".file")]
    texts += [(f"record {i}", f"{rows[i]['seen']} {rows[i]['means']}") for i in sorted(used) if i in rows]
    texts += [(f"the head of records/{c}.md", " ".join(h.values())) for c, h in sources.items()]
    whole, part = who
    for at, text in texts:
        if any(holds(text, w) for w in whole):
            bad.append(f"{at}: holds a name or a contact from who.csv — take it out, there and in the record")
        elif any(holds(text, w) for w in part):
            warn.append(f"{at}: holds a word that is also part of a name in who.csv — read it")
        elif CONTACT.search(text):
            warn.append(f"{at}: holds what looks like a contact — read it")


def count(ids, L):
    codes = {i.split("-")[0] for i in ids}
    n = {"participant": sum(c[0] == "P" for c in codes), "site": sum(c[0] == "S" for c in codes),
         "other": sum(c[0] not in "PS" for c in codes), "record": len(set(ids))}
    return " · ".join(f"{v} {L[k if v == 1 else k + 's']}" for k, v in n.items() if v)


def build(d, sources, rows, base, warn):
    L = {**LABELS, **(d.get("labels") or {})}
    E = lambda t: html.escape(str(t if t is not None else ""), quote=True)
    W = lambda t: E(L.get(t, t))           # a word of the settings, as the team says it
    ul = lambda xs: '<ul class="tight">' + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul>" if xs else f'<p class="note">{E(L["none"])}</p>'
    table = lambda head, body: ("<table><thead><tr>" + "".join(f"<th>{E(L[h])}</th>" for h in head) + "</tr></thead><tbody>"
                                + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table>"
                                ) if body else f'<p class="note">{E(L["none"])}</p>'
    ref = lambda i: f'<a href="#{E(i)}" style="white-space:nowrap">{E(i)}</a>'

    def quoted(ids):
        return '<ul class="tight">' + "".join(f'<li>{E(rows[i]["seen"])} <span class="fn">{ref(i)}</span></li>' for i in ids) + "</ul>"

    def pictures(t):
        out = []
        for p in t.get("pictures") or []:
            f = base / p["file"]
            if not p.get("cleared"):
                warn.append(f"{p['file']}: left out — nobody has said that it may be shown (`cleared`)")
            elif not f.is_file():
                warn.append(f"{p['file']}: not found beside report.json")
            else:
                kind = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
                out.append(f'<figure><img class="full" src="data:{kind};base64,{base64.b64encode(f.read_bytes()).decode()}" alt="{E(p.get("caption"))}">'
                           f'<figcaption>{E(p.get("caption"))}</figcaption></figure>')
        return f'<div class="gallery">{"".join(out)}</div>' if out else ""

    dec = d.get("decision") or {}
    parts = [(1, f'<table class="kv"><tbody>' + "".join(f'<tr><th>{E(L[l])}</th><td>{E(dec.get(k) or L["open"])}</td></tr>'
              for l, k in (("decision", "what"), ("by", "by"), ("when", "when"))) + "</tbody></table>"
              + "".join(f'<p class="lead">{E(s)}</p>' for s in d["answer"]))]
    parts.append((2, '<table class="kv"><tbody>' + "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in d.get("method") or []) + "</tbody></table>"
                  + table(("source", "kind", "method", "date", "notes"),
                          [(E(c), E(h.get("kind")), W(h.get("method")), E(h.get("date")), sum(r["code"] == c for r in rows.values())) for c, h in sources.items()])
                  + (f'<h3 style="margin-top:16px">{E(L["not_chosen"])}</h3>{ul(d["not_chosen"])}' if d.get("not_chosen") else "")))
    found = []
    for t in d["themes"]:
        ag = quoted(t["against"]) if t["against"] else f'<p class="note">{E(L["no_against"])}</p>'
        found.append(f'<div class="defect" id="{E(t["id"])}"><h3>{E(t["id"])} · {E(t["says"])}</h3>'
                     f'<p class="note"><span class="b muted">{W(t["category"])}</span> {E(count(t["records"], L))}</p><table class="kv"><tbody>'
                     f'<tr><th>{E(L["seen"])}</th><td>{quoted(t["records"])}</td></tr><tr><th>{E(L["against"])}</th><td>{ag}</td></tr>'
                     f'<tr><th>{E(L["reading"])}</th><td>{E(t["reading"]["text"])} <span class="fn">{E(L[t["reading"]["by"]])}</span></td></tr>'
                     f'</tbody></table>{pictures(t)}</div>')
    for n, x in enumerate(d.get("expected") or []):
        found.append(("" if n else f'<h3 style="margin-top:18px">{E(L["expected"])}</h3>')
                     + f'<div class="defect"><h3>{E(x["says"])}</h3><p>{E(x["found"])}</p>{quoted(x.get("records") or [])}</div>')
    parts.append((3, "".join(found)))
    parts.append((4, "".join(f'<h3 style="margin-top:14px">{W(w)}</h3>' + table(("do", "effect", "effort", "rests"),
                  [(E(a["do"]), W(a.get("effect")), W(a.get("effort")), " ".join(ref(i) for i in a["themes"])) for a in d.get("actions") or [] if a["when"] == w])
                  for w in d.get("priority") or [])))
    parts.append((5, table(("cannot", "would"), [(E(x["cannot"]), E(x.get("would"))) for x in d["limits"]])))
    parts.append((6, f'<p class="note">{E(L["ideas_note"])}</p>' + ul([f'{rows[i]["means"] or rows[i]["seen"]} ({i})' for i in d.get("ideas") or []])))
    cited = [i for i in rows if any(i in t["records"] + t["against"] for t in d["themes"]) or any(i in (x.get("records") or []) for x in d.get("expected") or [])]
    parts.append((7, table(("record", "when_at", "seen", "reading"), [(f'<span id="{E(i)}">{E(i)}</span>', E(rows[i]["at"]), E(rows[i]["seen"]), E(rows[i]["means"])) for i in cited])))
    nav = "".join(f'<a href="#s{n}">{n} {E(L[f"s{n}"])}</a>' for n, _ in parts)
    body = "".join(f'<section id="s{n}"><h2><i>{n}</i>{E(L[f"s{n}"])}</h2>{b}</section>' for n, b in parts)
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{E(d["title"])}</title>'
            f'<style>{style()}</style></head><body><main><header><div class="kicker">{E(d.get("kicker"))}</div><h1>{E(d["title"])}</h1></header>'
            f'<nav><div>{nav}</div></nav>{body}</main></body></html>')


def main(src, dst):
    src = Path(src)
    bad, warn = [], []
    try:
        d = json.loads(src.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"{src}: {e}")
    sources, rows = read_records(src.parent / "records", bad)
    check(d, sources, rows, private(src.parent / "who.csv"), bad, warn)
    page = "" if bad else build(d, sources, rows, src.parent, warn)
    for w in warn:
        print(f"warning: {w}", file=sys.stderr)
    if bad:
        print("\n".join(bad), file=sys.stderr)
        sys.exit(1)
    Path(dst).write_text(page, encoding="utf-8")
    left = [i for i in rows if rows[i]["seen"] and f'id="{i}"' not in page]
    print(f"{dst}: {len(d['themes'])} themes from {len(sources)} sources. In no theme: {', '.join(left) or 'none'}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: research-report.py report.json report.html")
    main(*sys.argv[1:])
