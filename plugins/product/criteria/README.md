# Criteria

A criterion (one rule for judging a screen) says what makes a screen good or bad to use. Each one is a file in this folder. A review quotes the criterion's id (its short name), so you can always open the file and see what was checked and why.

These are opinions, and they are meant to be. Most of them began as a correction the author made to a real design. The examples in them are invented; what went wrong is not.

## Where they come from

| Folder | What is in it | When it is used |
|---|---|---|
| `tier1/` | The author's own decisions | Always |
| `tier2/` | Well-known principles the author has no decision on yet | Always |
| `ko/` | Rules for one language, here Korean | Only when the screen's copy (its wording) is in that language |

Every criterion here is a warning: it is reported, and it does not stop the work. A team can make one blocking, which does.

## What is in a file

The top of the file, between two lines of `---`, holds five short entries. The rest is three sections of ordinary text.

```markdown
---
id: photo-has-caption
tier: 1
applies: "a photo in an article"
severity: warning
source: "our team's decision, 2026-01"
---

## Rule

Every photo has a caption that says what it shows.

## Look at

- The text under each photo.

## Why

Without one, readers guess what the photo has to do with the article.
```

| Part | What it says |
|---|---|
| `id` | The short name, the same as the file's name without `.md` |
| `tier` | `1` for a decision of your own, `2` for a public principle, `locale` for a rule of one language. With `locale`, add a line such as `locale: ko` |
| `applies` | When the rule is in play: a form, a table, an empty state (a list with nothing in it) |
| `severity` | `warning` or `blocking` |
| `source` | Whose decision it is and when, or the public principle and its link |
| Rule | One sentence that is true or false of a screen |
| Look at | What to read, in the design file or in the spec (the document that says what to build), to judge it |
| Why | What goes wrong without it |

## Changing them for your team

Write the change in `product.yaml` (a plain text settings file, in your project's folder or in `~/.claude`). You can also tell Claude what you want changed and let it write the file.

```yaml
criteria:
  # switch a rule off
  off: [short-placeholder]
  # make one stop the work
  severity:
    state-has-an-exit: blocking
  # add your own rules: a folder of files like the one above,
  # beside this product.yaml
  extra_dirs: [our-criteria]

# accept one place as it is. It goes under the Figma file it belongs to — the name is the file
# key, the part after figma.com/design/ in the file's address
files:
  "AbC123":
    criteria:
      # the rule, the layer's id in that file, the reason, and the day it was accepted
      exceptions:
        - { id: grid-before-fill, node: "12:34", reason: "the short card is on purpose", date: "2026-01-01" }
```

- A rule's id that does not exist stops the run and is named, so a misspelling cannot pass unnoticed.
- To replace a shipped rule with your own version, switch it off and give yours another id. Two files with one id are refused.
- An accepted place is written under its Figma file, as above, because a layer's id only means something in one file. Written anywhere else it is refused, with a sentence saying where it goes.
- Keep the layer's id and the date in quotes. Without them `12:34` is read as a number, and the run stops to say so.
- A rule can also be switched off, or given another grade, for one Figma file only: write `off` or `severity` under that file's `criteria`.

## When a review sees something no rule covers

It is reported as an observation, with no grade. If you say to keep them, each is added as one dated line to `review-observations.md` in your project (the `criteria.observations` setting names the file; `null` keeps none). When three lines say the same thing, the review offers a draft rule for it. You decide whether it becomes one, and you put the file in your own folder.

After adding files, ask Claude to check them. The command it runs is `python3 _common/scripts/lib/criteria.py --check`, from the plugin's folder, with the full path to that script when run from your project. It prints one line for each thing wrong and nothing when all is well.
