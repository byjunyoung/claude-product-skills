"""The checks every skill of product shares. Imported by the skill tests; not a test itself."""
import re, sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
P = REPO / "plugins" / "product"
OLD = r"/(fig|pm):|figma-conventions|pm-conventions|pm-adapters|borrow-pm|task_tracker"


class Skill:
    """One skill's documents. `text` is SKILL.md, `docs` every document beside it by file name."""

    def __init__(self, name):
        self.name, self.failures, self.dir = name, [], P / "skills" / name
        self.docs = {f.name: f.read_text(encoding="utf-8") for f in sorted(self.dir.glob("*.md"))}
        self.text = self.docs.get("SKILL.md", "")
        self.all = "\n".join(self.docs.values())
        self.defaults = yaml.safe_load((P / "_common" / "defaults.yaml").read_text(encoding="utf-8"))

    def check(self, label, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
        if not cond:
            self.failures.append(label)

    def common(self, companions):
        """companions: the documents that must be beside SKILL.md, each named in it."""
        c, s = self.check, self.text
        c("SKILL.md is there, 200 lines or fewer", 0 < s.count("\n") <= 200, str(s.count("\n")))
        d = re.search(r"^description:\s*(.*)$", s, re.M)
        c("the description is 500 characters or fewer and lists its triggers",
          bool(d) and len(d.group(1)) <= 500 and f'Triggers - "/product:{self.name}"' in d.group(1), str(len(d.group(1))) if d else "")
        c("has both invoke sections", "## When to invoke" in s and "## When NOT to invoke" in s)
        missing = [f for f in companions if f not in self.docs]
        c("every companion is there", not missing, str(missing))
        c("SKILL.md names each document beside it", bool(s) and not [f for f in self.docs if f != "SKILL.md" and f not in s])
        c("no old plugin names", bool(s) and not re.findall(OLD, self.all), str(re.findall(rf".*(?:{OLD}).*", self.all)[:3]))
        real = {p.parent.name for p in (P / "skills").glob("*/SKILL.md")}
        used = set(re.findall(r"/product:([a-z-]+)", self.all))
        c("names only skills there are", bool(s) and used <= real, str(used - real))
        paths = set(re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]*\w)", self.all))
        c("every plugin path resolves", bool(paths) and all((P / x).exists() for x in paths), str([x for x in paths if not (P / x).exists()]))
        links = [(f, l) for f, t in self.docs.items() for l in re.findall(r"\]\((?!https?:|#|\{)([^)#]+)", t)]
        c("every link between documents resolves", not [x for x in links if not (self.dir / x[1]).exists()], str(links))
        said = {}
        for f in (P / "skills").glob("*/SKILL.md"):
            line = re.search(r"^description:.*?Triggers - (.*)$", f.read_text(encoding="utf-8"), re.M)
            for t in re.findall(r'"([^"]+)"', line.group(1) if line else ""):
                said.setdefault(t.lower(), []).append(f.parent.name)
        twice = {t: w for t, w in said.items() if len(w) > 1}
        c("no two skills share a trigger", not twice, str(twice))

    def tools(self):
        m = re.search(r"^allowed-tools:\s*(.*)$", self.text, re.M)
        return {t.strip() for t in m.group(1).split(",")} if m else set()

    def block(self, dotted):
        v = self.defaults
        for k in dotted.split("."):
            v = v[k]
        return v

    def keys(self, dotted):
        """Every key path under a block, down to a value that is not a map."""
        v = self.block(dotted)
        if not isinstance(v, dict):
            return [dotted]
        return [k for n in v for k in self.keys(f"{dotted}.{n}")]

    def done(self):
        print()
        if self.failures:
            print(f"{len(self.failures)} failed — " + ", ".join(self.failures))
            sys.exit(1)
        print(f"{self.name} skill · PASS")
