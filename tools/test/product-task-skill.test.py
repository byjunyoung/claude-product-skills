#!/usr/bin/env python3
"""What the documents of /product:task promise, checked where a machine can: the commands they
print are run in an empty folder with no settings at all.

    python3 tools/test/product-task-skill.test.py
"""
import json, os, re, subprocess, sys, tempfile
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
    """Every command holding `needle`: continuations joined, a here-document kept with it."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        cur = lines[i]
        while cur.endswith("\\") and i + 1 < len(lines):
            i += 1
            cur = cur[:-1].rstrip() + " " + lines[i].strip()
        here = re.search(r"<<'(\w+)'", cur)
        if here:
            while i + 1 < len(lines):
                i += 1
                cur += "\n" + lines[i]
                if lines[i] == here[1]:
                    break
        if needle in cur:
            out.append(cur.strip())
        i += 1
    return out


def run(cmd, home, cwd):
    env = {n: v for n, v in os.environ.items() if not n.startswith("GIT_")}
    env.update(HOME=str(home), PYTHONPATH=str(Path(yaml.__file__).parents[1]))  # PyYAML may sit under the real HOME
    env["CLAUDE_PLUGIN_ROOT"] = str(P)
    cmd = re.sub(r"^python3 ", f"'{sys.executable}' ", cmd)
    return subprocess.run(["bash", "-c", cmd], cwd=cwd, env=env, capture_output=True, text=True)


# What somebody else may have written: a shell would drop, expand or run parts of it.
TEXT = 'It reads "Save", costs $10 and `touch RAN` $(touch RAN2) isn\'t run'

# --- names are the settings' ---
k.check("every context row is in the draft document", bool(draft) and not [r for r in rows if r not in draft], str([r for r in rows if r not in draft]))
new = (commands(draft, "markdown-tracker.py new") or [""])[0]
try:
    given = json.loads(new.split("\n", 1)[1].rsplit("\n", 1)[0])
except (IndexError, ValueError):
    given = {"set": {}, "rows": {}}
k.check("every row given is one of the settings'", list(given["rows"]) == list(rows), str(list(given["rows"])))
unset = [f for f in k.block("task.required_fields.always") if f not in given["set"]]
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
    cmd = re.sub(r"(?<!\$)\{[\w.]+\}", lambda m: json.dumps(TEXT)[1:-1], cmd)
    r = run(cmd, home, cwd) if new else None
    files = list((cwd / "tasks").glob("*.md")) if (cwd / "tasks").exists() else []
    body = files[0].read_text(encoding="utf-8") if files else ""
    k.check("the default draft makes one file with every context row", len(files) == 1 and all(f"| {x} |" in body for x in rows), (r.stderr if r else "no command")[:200])
    k.check("a request's words are not touched, and nothing in them runs", body.count(TEXT) >= len(rows) and not list(cwd.glob("RAN*")), body[:600])
    for section in ("done", "qa"):
        for c in commands(contract, "append-under"):
            if f"{{contract.sections.{section}}}" in c and files:
                run(re.sub(r"(?<!\$)\{(?:conditions|steps)\}", lambda m: "- [ ] " + TEXT, c.replace("{path}", str(files[0])).replace(f"{{contract.sections.{section}}}", k.block(f"task.contract.sections.{section}"))), home, cwd)
    body = files[0].read_text(encoding="utf-8") if files else ""
    k.check("the default contract lands in that file", all(f"## {k.block('task.contract.sections.' + s)}" in body for s in ("done", "qa")) and body.count("- [ ] " + TEXT) == 2, body[-300:])

    # the tracker is the only place a task lives
    (cwd / "product.yaml").write_text("task:\n  record: { type: none }\n  mirror: { type: github, ref: someone/something }\n  contract: { level: task }\n", encoding="utf-8")
    r = run(first, home, cwd)
    k.check("with the tracker alone the first settings call works", r.returncode == 0, r.stderr[:300])
    for c in commands(alone, "resolve-config.py"):
        r = run(c, home, cwd)
        k.check("and so does the second", r.returncode == 0, r.stderr[:300])
    (cwd / "product.yaml").unlink()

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
gh = trackers["github.md"]
create = filing.split("## Create", 1)[1].split("\n2. ", 1)[0]
k.check("a ticket that exists is looked for among all of them, open and closed", "every page" in create and "newest" not in create, create[-300:])
reading = gh.split("## Reading", 1)[1].split("## ", 1)[0]
k.check("both full lists take every page and leave pull requests out", reading.count("--paginate --jq") + reading.count("--paginate \\") >= 2 and reading.count(".pull_request | not") == 2)
k.check("a parent is not looked for by a form its title may not have", "test(" not in reading and "{parent_kind}" not in reading)
inline = re.findall(r'--(?:body|title) +"\{[^"]*"|--body +"[^"]*"', gh)
k.check("no ticket text is put inside a command", not inline, str(inline))
k.check("an open item is not settled by a done condition", re.search(r"not decided.{0,200}true either way", contract, re.S | re.I) is not None)
k.check("a spec entry leads to its tasks", "`spec`" in trackers["markdown.md"].split("## Reading the list", 1)[1].split("## Writing back", 1)[0])
k.check("the backlog column is defined", re.search(r"backlog is the column.{0,60}first status", filing) is not None)
k.check("a contract kept in the record moves with its ticks", re.search(r"moves? .{0,80}tick", contract, re.S) is not None)
k.check("a new task shows up under its spec entry", "Linked tasks" in draft)
k.check("the link is written back before anything else is attached", "before" in filing and "link property" in filing)
k.check("a group nobody gave leaves no brackets", "brackets" in filing)
k.check("null and none are one thing", re.search(r"`none` (?:and|or) `?null`?", k.text) is not None)
k.check("scope starts at all", k.block("task.record.scope") == "all" and "assignee_map" in sync)
k.check("a finding is recognised by layer and criterion", "criterion" in draft and "layer" in draft and "/product:draw" in draft)
k.check("the version a build must match comes from the person", "the person" in contract and "handover line" not in k.all)
k.check("sync writes nothing by itself", "No automatic writes" in sync)
k.check("the template pass is one ticket at a time", "one ticket" in tpass)
k.check("with the tracker alone nothing is written back", "nothing is written back" in alone.lower())

report = (P / "skills/design-review/report.md").read_text(encoding="utf-8")
head = report.split("1. **Header**", 1)[1].split("2. **Rules**", 1)
k.check("a review can become a task: address and date in its header", "address" in head[0] and "date" in head[0])
k.check("a review can become a task: a layer id on every rules line", "node id" in head[1].split("3. **Usability**", 1)[0])
k.done()
