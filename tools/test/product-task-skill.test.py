#!/usr/bin/env python3
"""What the documents of /product:task promise, checked where a machine can: the commands they
print are run in an empty folder with no settings at all.

    python3 tools/test/product-task-skill.test.py
"""
import os, re, shlex, subprocess, sys, tempfile
from pathlib import Path
import yaml
from skill_docs import P, Skill

k = Skill("task")
k.common(["tracker-alone.md", "draft.md", "contract.md", "publish.md", "template-pass.md", "filing.md", "sync.md"])
draft, contract, publish, filing, sync, alone, tpass = (
    k.docs.get(f + ".md", "") for f in ("draft", "contract", "publish", "filing", "sync", "tracker-alone", "template-pass"))
trackers = {f.name: f.read_text(encoding="utf-8") for f in (P / "_common/trackers").glob("*.md")}
LIB = P / "_common/scripts/lib"
rows = k.block("task.context_rows")


def commands(text, needle):
    """Every command holding `needle`, its backslash continuations joined."""
    out, cur = [], ""
    for line in text.splitlines():
        cur += line.rstrip("\\").strip() + " "
        if not line.endswith("\\"):
            if needle in cur:
                out.append(cur.strip())
            cur = ""
    return out


def run(cmd, home, cwd):
    env = {n: v for n, v in os.environ.items() if not n.startswith("GIT_")}
    env.update(HOME=str(home), PYTHONPATH=str(Path(yaml.__file__).parents[1]))  # PyYAML may sit under the real HOME
    argv = shlex.split(cmd.replace("${CLAUDE_PLUGIN_ROOT}", str(P)))
    return subprocess.run([sys.executable] + argv[1:], cwd=cwd, env=env, capture_output=True, text=True)


# --- names are the settings' ---
k.check("every context row is in the draft document", bool(draft) and not [r for r in rows if r not in draft], str([r for r in rows if r not in draft]))
labels = set(re.findall(r'--row "([^"=]+)=', draft + trackers["markdown.md"]))
k.check("every --row label is one of the settings'", bool(labels) and labels <= set(rows), str(labels - set(rows)))
new = (commands(draft, "markdown-tracker.py new") or [""])[0]
unset = [f for f in k.block("task.required_fields.always") if f"--set {f}=" not in new]
k.check("a draft sets every field a record must have", bool(new) and not unset, str(unset))
for name, text in k.docs.items():
    for key in re.findall(r"`(?:task\.)?((?:ticket|contract)\.link_rows\.\w+)`", text):
        try:
            k.block("task." + key); ok = True
        except (KeyError, TypeError):
            ok = False
        k.check(f"{name}: {key} is a setting", ok)
bad = []
for key in set(re.findall(r"`(task\.[a-z_]+(?:\.[a-z_]+)*)`", k.all)):
    v = k.defaults
    for part in key.split("."):
        if not isinstance(v, dict):
            break  # inside a value the team fills in: a map of their own keys
        if part not in v:
            bad.append(key); break
        v = v[part]
k.check("every task setting named exists", not bad, str(bad))

# --- with no settings at all ---
with tempfile.TemporaryDirectory() as t:
    home, cwd = Path(t, "home"), Path(t, "work"); home.mkdir(); cwd.mkdir()
    first = (commands(k.text, "resolve-config.py") or ["python3 none"])[0]
    r = run(first, home, cwd)
    k.check("the first settings call works with no settings file", r.returncode == 0, r.stderr[:200])
    cmd = new.replace("{task.record.ref}", "./tasks").replace("{task.link_property}", "ticket").replace("{title}", "Repeat a booking")
    cmd = re.sub(r"(?<!\$)\{[^}]*\}", "x", cmd)
    r = run(cmd, home, cwd) if new else None
    files = list((cwd / "tasks").glob("*.md")) if (cwd / "tasks").exists() else []
    body = files[0].read_text(encoding="utf-8") if files else ""
    k.check("the default draft makes one file with every context row", len(files) == 1 and all(f"| {x} |" in body for x in rows), (r.stderr if r else "no command")[:200])
    for section in ("done", "qa"):
        for c in commands(contract, "append-under"):
            if f"{{contract.sections.{section}}}" in c and files:
                run(re.sub(r"(?<!\$)\{[^}]*\}", "- [ ] one line", c.replace("{path}", str(files[0])).replace(f"{{contract.sections.{section}}}", k.block(f"task.contract.sections.{section}"))), home, cwd)
    body = files[0].read_text(encoding="utf-8") if files else ""
    k.check("the default contract lands in that file", all(f"## {k.block('task.contract.sections.' + s)}" in body for s in ("done", "qa")) and body.count("- [ ] one line") == 2, body[-300:])

    # a tracker is named, but not which ticket carries the contract
    (home / ".claude").mkdir()
    (home / ".claude/product.yaml").write_text("task:\n  mirror: { type: github, ref: someone/something }\n", encoding="utf-8")
    second = [c for c in commands(k.text, "resolve-config.py") if "task.contract.level" in c]
    r = run(second[0], home, cwd) if second else None
    k.check("a tracker needs its contract level said", bool(r) and r.returncode == 3 and "task.contract.level" in r.stderr, str(r and (r.returncode, r.stderr[:200])))

# --- order and guards ---
stop = k.text.find("no tracker to file them into")
k.check("plain publish with no tracker stops first and names the way on",
        0 < stop < k.text.find("--need task.mirror.ref") and "--contract" in k.text[stop:stop + 400])
for name, text, write in (("draft", draft, "new --dir"), ("contract", contract, "append-under"), ("publish", publish, "## 6. Write")):
    k.check(f"{name}: the go comes before the write", -1 < text.find("(go / changes)") < text.find(write), f"{text.find('(go / changes)')} {text.find(write)}")
k.check("a ticket that exists is looked for on every page", re.search(r"every page", filing) is not None and "exact title" in filing)
k.check("the link is written back before anything else is attached", "before" in filing and "link property" in filing)
k.check("a group nobody gave leaves no brackets", "brackets" in filing)
k.check("null and none are one thing", re.search(r"`none` (?:and|or) `?null`?", k.text) is not None)
k.check("scope starts at all", k.block("task.record.scope") == "all" and "assignee_map" in sync)
k.check("a finding is recognised by layer and criterion", "criterion" in draft and "layer" in draft and "/product:draw" in draft)
k.check("the version a build must match comes from the person", "the person" in contract and "handover line" not in k.all)
k.check("sync writes nothing by itself", "No automatic writes" in sync)
k.check("the template pass is one ticket at a time", "one ticket" in tpass)
k.check("with the tracker alone nothing is written back", "nothing is written back" in alone.lower())

report = (P / "skills/review/report.md").read_text(encoding="utf-8")
head = report.split("1. **Header**", 1)[1].split("2. **Rules**", 1)
k.check("a review can become a task: address and date in its header", "address" in head[0] and "date" in head[0])
k.check("a review can become a task: a layer id on every rules line", "node id" in head[1].split("3. **Usability**", 1)[0])
k.done()
