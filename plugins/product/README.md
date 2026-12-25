# product

## What it is

One plugin (an add-on for Claude Code) that will replace `fig` and `pm`, with its skills (commands you ask Claude to run) named for the stages of the work. It is opinionated and public: the author's way of working and judging a screen is the default, so it runs with no setup, and another team changes it with an override file (a short file listing what differs).

## Three layers of settings

```
1  defaults       shipped in the plugin: the author's conventions, written as general rules
2  the file       what can be read from the Figma file or repo at run time is read, not configured
3  product.yaml   optional; one file, only the keys that differ
```

The defaults are what arrives with the plugin. Next, anything the Figma file or the repo (the code's folder) can answer for itself is read while the work runs. Last, `product.yaml` (a plain text settings file) changes only what you write in it. It can sit in `~/.claude` (your own Claude folder) or in the project's folder, and the project's one wins.

## Status

Unreleased. It is still being built and cannot be installed yet.
