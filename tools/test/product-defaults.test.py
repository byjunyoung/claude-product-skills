#!/usr/bin/env python3
"""product's shipped defaults against the two old example configs they were sorted from, the table
that records each call, and product.example.yaml.

    python3 tools/test/product-defaults.test.py

Keys are compared leaf by leaf. A free-key map (verify.py's FREE_KEY_MAPS) is one key, at the map's
own path, and is null when every member is.
"""
import os, re, site, subprocess, sys, tempfile
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools"))
from verify import FREE_KEY_MAPS, leaf_kv  # noqa: E402

COMMON = REPO / "plugins" / "product" / "_common"
TABLE = REPO / "docs" / "design" / "2026-12-25-defaults-sorted.md"
KINDS = {"default", "example", "null", "retired", "author decides"}

failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def leaves(cfg):
    """{leaf path: value}, each free-key map folded to its own path."""
    out = {}
    for k, v in leaf_kv(cfg):
        own = next((m[:-1] for m in FREE_KEY_MAPS if k.startswith(m)), None)
        if own is None:
            out[k] = v
        elif v is not None:
            out[own] = {**(out.get(own) or {}), k[len(own) + 1:]: v}
        else:
            out.setdefault(own, None)
    return out


def table(path):
    """{key: (was, ships_as, value, reason)}, and the keys that appear twice. A `|` inside a cell
    is written `\\|`."""
    rows, twice = {}, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if cells[0] == "key" or set(cells[0]) <= set("-: "):
            continue
        key = cells[0].strip("`")
        if key in rows:
            twice.append(key)
        rows[key] = tuple(cells[1:])
    return rows, twice


old = [leaves(load(REPO / "plugins" / p / "_common" / "conventions.example.yaml")) for p in ("fig", "pm")]
old_keys = old[0].keys() | old[1].keys()
new = leaves(load(COMMON / "defaults.yaml"))
rows, twice = table(TABLE)
kind = lambda *names: [k for k, r in rows.items() if r[1] in names]

check("every row has the five columns", all(len(r) == 4 for r in rows.values()),
      [k for k, r in rows.items() if len(r) != 4])
check("no key has two rows", not twice, twice)
check("every old key has a row", not (old_keys - rows.keys()), sorted(old_keys - rows.keys())[:8])
added = {k for k, r in rows.items() if r[0] == "new"}
check("a row is an old key or says it is new, never both", rows.keys() - old_keys == added,
      sorted((rows.keys() - old_keys) ^ added)[:8])
check("every row names a real kind", all(r[1] in KINDS for r in rows.values()))
check("every row has a reason", all(r[3] for r in rows.values()))
check("retired keys are gone", not [k for k in kind("retired") if k in new])
check("every other key is declared", not [k for k in rows if k not in new and k not in kind("retired")],
      [k for k in rows if k not in new])
check("default keys carry a value", not [k for k in kind("default") if new.get(k) is None],
      [k for k in kind("default") if new.get(k) is None])
check("example and null keys are null", not [k for k in kind("example", "null") if new.get(k) is not None],
      [k for k in kind("example", "null") if new.get(k) is not None])
check("nothing in defaults.yaml lacks a row", not (new.keys() - rows.keys()), sorted(new.keys() - rows.keys())[:8])

# a null with nothing to show for it is off by choice, and choosing that is deliberate: anything a
# product, person or tracker has to fill in is an `example`, shown in product.example.yaml
OFF_BY_CHOICE = {f"task.ticket.link_rows.{k}" for k in ("spec", "design", "version")} \
    | {f"task.contract.design_match_{k}" for k in ("line", "step", "max")} \
    | {"log.sections.team_tasks", "log.review.sections.company"}
check("a null row is off by choice, anything to fill in is an example", set(kind("null")) == OFF_BY_CHOICE,
      sorted(set(kind("null")) ^ OFF_BY_CHOICE))

nulls = lambda cfg: sum(v is None for v in cfg.values())
unset = lambda cfg: sum(v is None or v == {} or v == [] for v in cfg.values())
merged = {**old[0], **old[1]}
check("fewer nulls than the two old files shipped", nulls(new) < nulls(merged), f"{nulls(new)} vs {nulls(merged)}")
check("fewer keys without a value (null or empty)", unset(new) < unset(merged), f"{unset(new)} vs {unset(merged)}")

# product.example.yaml: "# " comes off a setting, "##" is explanation
text = (COMMON / "product.example.yaml").read_text(encoding="utf-8")
check("product.example.yaml is all comments", yaml.safe_load(text) is None)
shown_text = "\n".join(l[2:] for l in text.splitlines() if l.startswith("# "))
shown = leaves(yaml.safe_load(shown_text) or {})
filled = lambda k: any((s == k or s.startswith(k + ".")) and v is not None for s, v in shown.items())
check("every example key is shown with a value", not [k for k in kind("example") if not filled(k)],
      [k for k in kind("example") if not filled(k)])

# taken out of its comments, the example is a product.yaml the lookup accepts
with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / "product.yaml").write_text(shown_text, encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(HOME=tmp, PYTHONUSERBASE=site.getuserbase())
    r = subprocess.run([sys.executable, str(COMMON / "scripts" / "lib" / "resolve-config.py"), "AbC123"],
                       cwd=tmp, env=env, capture_output=True, text=True)
    check("the example resolves once uncommented", r.returncode == 0, r.stderr)

print()
print("FAIL — " + ", ".join(failures) if failures else "PASS")
sys.exit(1 if failures else 0)
