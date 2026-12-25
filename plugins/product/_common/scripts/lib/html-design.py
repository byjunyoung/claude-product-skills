#!/usr/bin/env python3
"""Screens drawn as one HTML file — lists them, and measures what can be measured without a browser.

    python3 html-design.py list  <file.html>                    → sections, screens, their words, links, open questions
    python3 html-design.py check <file.html>                    → {"pass", "findings", "waived", "notes"}
    python3 html-design.py check <file.html> --section "01. X"  → that section only

../../design-source.md describes the file. A finding has the shape and the grades of the Figma audits:
{ tag, grade, node, msg }, with the screen's name as its node. Settings come from resolve-config.py under
the file's path as it was given, so files."design/x.html".lint.exceptions belongs to that file.

Exit codes
    0   done, whatever was found
    1   the file cannot be read as screens, or the section asked for is not in it
    otherwise the config lookup failed, and its own message and exit code are passed on
"""
import argparse, json, re, subprocess, sys
from html.parser import HTMLParser
from pathlib import Path

VOID = set("area base br col embed hr img input link meta source track wbr".split())
WORDS = ("placeholder", "alt", "aria-label", "title")
HEX = r"#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3,4}\b"
COLOUR = re.compile(HEX + r"|(?:rgba?|hsla?)\([^)]*\)")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sections, self.loose, self.css, self.styles, self.outside = [], [], [], [], []
        self.stack, self.section, self.screen, self.in_style = [], None, None, False

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        kind = None
        if "data-section" in a and self.section is None:
            self.section = {"name": a["data-section"], "screens": []}
            self.sections.append(self.section)
            kind = "section"
        elif "data-screen" in a and self.screen is None:
            self.screen = {"name": a["data-screen"], "stub": "data-stub" in a, "to": [], "open": [], "text": []}
            (self.section["screens"] if self.section else self.loose).append(self.screen)
            kind = "screen"
        s = self.screen
        if s is not None:
            to = a.get("data-to") or (a["href"][1:] if tag == "a" and re.match(r"#.", a.get("href", "")) else "")
            if to and to not in s["to"]:
                s["to"].append(to)
            if a.get("data-open"):
                s["open"].append(a["data-open"])
            s["text"] += [a[w] for w in WORDS if a.get(w)]
            if tag == "input" and a.get("value"):
                s["text"].append(a["value"])
        if a.get("style"):
            self.styles.append((s and s["name"], a["style"]))
        src = a.get("href") if tag == "link" else a.get("src")
        if src and re.match(r"(https?:)?//", src):
            self.outside.append((s and s["name"], src))
        if tag == "style":
            self.in_style = True
        if tag not in VOID:
            self.stack.append((tag, kind))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if tag not in [t for t, _ in self.stack]:
            return
        while self.stack:
            t, kind = self.stack.pop()
            if kind == "screen":
                self.screen = None
            elif kind == "section":
                self.section = None
            if t == tag:
                return

    def handle_data(self, data):
        if self.in_style:
            self.css.append(data)
        elif self.screen is not None and data.strip():
            self.screen["text"].append(" ".join(data.split()))


def norm(c):
    """One spelling per colour: lower-case hex of eight digits, or the text itself where it is not worked out."""
    c = c.lower()
    if c[0] == "#":
        h = c[1:]
        h = "".join(x * 2 for x in h) if len(h) < 6 else h
        return "#" + (h if len(h) == 8 else h + "ff")
    n = re.findall(r"[\d.]+%?", c)
    if c.startswith("rgb") and len(n) in (3, 4) and not any(x.endswith("%") for x in n[:3]):
        alpha = float(n[3].rstrip("%")) / (100 if n[3].endswith("%") else 1) if len(n) == 4 else 1
        return "#" + "".join(f"{min(255, round(float(x))):02x}" for x in n[:3]) + f"{round(alpha * 255):02x}"
    return re.sub(r"\s+", "", c)


def colours(css):
    """(tokens, typed): custom properties that hold a colour, and every colour written anywhere else."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    tokens, typed = {}, []
    for name, value in re.findall(r"([-\w]+)\s*:\s*([^;{}]+)", css):
        found = COLOUR.findall(value)
        if name.startswith("--"):
            if found and value.strip() == found[0]:
                tokens.setdefault(norm(found[0]), name)
        else:
            typed += found
    return tokens, typed


def audit(page, sections, cfg, whole):
    out, notes = [], []
    add = lambda tag, grade, node, msg: out.append({"tag": tag, "grade": grade, "node": node, "msg": msg})
    every = [s for sec in page.sections for s in sec["screens"]] + page.loose
    mine = [s for sec in sections for s in sec["screens"]] + (page.loose if whole else [])
    names = [s["name"] for s in every]
    for n in sorted({s["name"] for s in mine if names.count(s["name"]) > 1}):
        add("[duplicate name]", "blocking", n, f"{names.count(n)} screens have this name")
    if whole:
        for s in page.loose:
            add("[membership]", "blocking", s["name"], "in no section")
    naming = cfg.get("naming") or {}
    for key, items in (("frame_pattern", [s["name"] for s in mine]), ("section_pattern", [s["name"] for s in sections])):
        if not naming.get(key):
            notes.append(f"naming.{key} is null: those names were not checked")
            continue
        for n in items:
            if not re.search(naming[key], n):
                add("[naming]", "warning", n, f"does not fit naming.{key}")
    for s in mine:
        for t in s["to"]:
            if t not in names:
                add("[arrow]", "blocking", s["name"], f"leads to {t}, and there is no such screen")
    # states of one screen are reached together, so coverage is counted per screen and not per state
    screen = lambda n: n.rsplit("-", 1)[0]
    joined = {screen(x) for s in every for t in s["to"] if t in names for x in (s["name"], t)}
    if len({screen(n) for n in names}) > 1:
        for g in dict.fromkeys(screen(s["name"]) for s in mine):
            if g not in joined:
                add("[coverage]", "blocking", next(s["name"] for s in mine if screen(s["name"]) == g), "nothing leads to this screen or from it")
    tokens, typed = colours("".join(page.css))
    uses = [(None, c) for c in typed] if whole else []
    here = {s["name"] for s in mine}
    for node, css in page.styles:
        if node in here or (whole and node is None):
            uses += [(node, c) for c in COLOUR.findall(css)]
    if not tokens:
        notes.append("no colour token (a --name in the page's styles): typed colours were not checked")
    else:
        for node, c in dict.fromkeys(uses):
            t = tokens.get(norm(c))
            add("[unbound]", "blocking" if t else "warning", node, f"{c} is typed by hand; " + (f"{t} is that colour" if t else "no token is that colour"))
        if not whole:
            notes.append("the page's own styles belong to no section: typed colours in them were not checked")
    for node, src in page.outside:
        if node in here or (whole and node is None):
            add("[external]", "warning", node, f"loads {src}: the file does not stand alone")
    return out, notes


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("list", "check"))
    p.add_argument("file")
    p.add_argument("--section")
    a = p.parse_args()
    try:
        text = Path(a.file).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"{a.file}: cannot be read ({e})")
    page = Page()
    page.feed(text)
    page.close()
    if not page.loose and not any(s["screens"] for s in page.sections):
        sys.exit(f"{a.file}: no element has data-screen, so it holds no screens this can read")
    sections = page.sections
    if a.section:
        sections = [s for s in sections if s["name"] == a.section]
        if not sections:
            sys.exit(f"{a.file}: no section is named {a.section}")
    if a.mode == "list":
        result = {"sections": sections, "loose": [] if a.section else page.loose}
    else:
        r = subprocess.run([sys.executable, str(Path(__file__).with_name("resolve-config.py")), a.file], capture_output=True, text=True)
        if r.returncode:
            sys.stderr.write(r.stderr or r.stdout)
            sys.exit(r.returncode)
        cfg = json.loads(r.stdout)
        found, notes = audit(page, sections, cfg, not a.section)
        waive = {(e["tag"], e["node"]): e["reason"] for e in (cfg.get("lint") or {}).get("exceptions") or []}
        key = lambda f: (f["tag"], f["node"])
        result = {"pass": not [f for f in found if key(f) not in waive], "findings": [f for f in found if key(f) not in waive],
                  "waived": [{**f, "reason": waive[key(f)]} for f in found if key(f) in waive], "notes": notes}
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
