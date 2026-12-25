# product

## What it is

One plugin (an add-on for Claude Code) that will replace `fig` and `pm`, with its skills (commands you ask Claude to run) named for the stages of the work. It is opinionated and public: the author's way of working and judging a screen is the default, so it runs with no setup, and another team changes it with an override file (a short file listing what differs).

## Three layers of settings

```
1  defaults.yaml            shipped in the plugin: the author's conventions, written as general rules
2  ~/.claude/product.yaml   optional; your own settings, for all your projects
3  ./product.yaml           optional; this project's settings, and it wins
```

Each layer covers the one above it. `product.yaml` (a plain text settings file) holds only the settings that differ, in `~/.claude` (your own Claude folder), in the project's folder, or in both. A mistake in it, such as a misspelled name, a block written twice or a missing bracket, stops the run with a line saying which file and which setting.

Apart from these layers, a few values are read from the design file while the work runs: the tokens (named colours and sizes) a screen uses, and the library (shared components) they come from.

## Status

Unreleased. It is still being built and cannot be installed yet.
