#!/usr/bin/env python3
"""Is this What's new finished? Every entry has its GIF, its four lines and one of the actions.

    python3 whats-new.py <file.md> [--actions "Tell customers,Know it,None"]

An entry is a heading `### <number>. <title>` and what stands under it. Without --actions they are read
from the settings, with how long a GIF may run and the words to look for. A line that starts with `look:` is no failure. Prints one line per problem; exit 1 with any, 0 with none.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote


def frames(b):
    """How many pictures a GIF holds and how many seconds it runs, or None where the file is not one."""
    if b[:6] not in (b"GIF87a", b"GIF89a") or len(b) < 13:
        return None
    try:
        ms, at, n = 0, 13 + (3 * 2 ** ((b[10] & 7) + 1) if b[10] & 0x80 else 0), 0
        while b[at] != 0x3B:
            if b[at] == 0x21:
                if b[at + 1] == 0xF9:
                    ms += int.from_bytes(b[at + 4:at + 6], "little") * 10
                at += 2
            elif b[at] == 0x2C:
                n += 1
                at += 10 + (3 * 2 ** ((b[at + 9] & 7) + 1) if b[at + 9] & 0x80 else 0) + 1
            else:
                return None
            while b[at]:
                at += b[at] + 1
            at += 1
        return n, ms / 1000
    except IndexError:
        return None


def problems(path, actions, seconds=None):
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    parts = re.split(r"^### (\d+)\. +(.+)$", text, flags=re.M)
    out, labels, used = [], None, {}
    if len(parts) < 4:
        return ["no entry: a heading reads `### 1. <the change>`"], 0
    for n, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        name, body = f"{n}. {title.strip()}", re.split(r"^#{1,3} ", body, flags=re.M)[0]
        gifs = [(alt, src) for alt, src in re.findall(r"!\[([^\]]*)\]\(<?([^)>]+?)>?\)", body) if src.lower().endswith(".gif")]
        if not gifs:
            out.append(f"{name}: no GIF")
        for alt, src in gifs:
            f = path.parent / unquote(src)
            if not alt.strip():
                out.append(f"{name}: {src} has no text saying what it shows")
            if re.match(r"[a-z]+://", src):
                out.append(f"{name}: {src} is an address, not a file beside the notes")
            elif not f.is_file():
                out.append(f"{name}: {src} is not there")
            else:
                k = frames(f.read_bytes())
                if k is None:
                    out.append(f"{name}: {src} is not a whole GIF")
                elif k[0] < 2:
                    out.append(f"{name}: {src} does not move")
                elif seconds and not seconds[0] <= k[1] <= seconds[1]:
                    out.append(f"{name}: {src} runs {k[1]:.1f} seconds, and whats_new.recording_seconds says {seconds[0]} to {seconds[1]}")
                if used.setdefault(f.resolve(), name) != name:
                    out.append(f"{name}: {src} is the GIF of {used[f.resolve()]} as well")
        lines = re.findall(r"^- ([^:\n]+): *(.*)$", body, re.M)
        if len(lines) != 4 or not all(v.strip() for _, v in lines):
            out.append(f"{name}: needs four lines, each with something in it: where, what changes, who, to do")
            continue
        said = [k for k, _ in lines]
        labels = labels or said
        if said != labels:
            out.append(f"{name}: its lines are named {said}, and the first entry's {labels}")
        if not any(lines[3][1].startswith(a) for a in actions):
            out.append(f"{name}: what to do is none of {actions}")
    return out, len(parts) // 3


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--actions")
    a = ap.parse_args()
    path = Path(a.file)
    if not path.is_file():
        sys.exit(f"no such file: {path}")
    if a.actions:
        s = {"actions": [x.strip() for x in a.actions.split(",") if x.strip()]}
    else:
        r = subprocess.run([sys.executable, str(Path(__file__).with_name("resolve-config.py"))], capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stderr.strip() or "the settings cannot be read")
        s = json.loads(r.stdout).get("whats_new") or {}
    actions = s.get("actions") or []
    if not actions:
        sys.exit("whats_new.actions is empty: name what a reader may have to do")
    found, n = problems(path, actions, s.get("recording_seconds"))
    for p in found:
        print(p)
    said = re.sub(r"\]\([^)]*\)", "]", path.read_text(encoding="utf-8"))
    for w in s.get("forbidden_terms") or []:
        if re.search(rf"(?<![A-Za-z]){re.escape(w)}s?(?![A-Za-z])", said, 0 if w.isupper() else re.I):
            print(f"look: \"{w}\" is a word the readers do not use, unless the screen says it")
    print(f"{n} entries, {len(found)} to put right" if found else f"{n} entries, all finished")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
