# Working in this repository

A skill and the documents describing it drift apart silently: the skill runs either way, and the
document only fails when somebody trusts it. So changing a skill is not finished when the skill
works — it is finished when the sentences that describe it are still true.

## After changing anything under `plugins/`

1. **Changelog and version together.** A line in `plugins/product/CHANGELOG.md` saying what changed and
   why, and the version in `plugins/product/.claude-plugin/plugin.json` raised. `verify.py` fails if a
   version has no entry — an installed version nobody can read the reason for is the worst of the two.
2. **Open the documents that carry a claim about what you changed.** Which ones, by what you touched:

   | Changed | Open |
   |---|---|
   | What a skill does | its row in `plugins/product/README.md`, and in both root READMEs |
   | What a skill needs — a tool, a token, a connector | `_common/connections.md`, root READMEs: *What you need*, and *What it runs and sends* in `plugins/product/README.md` |
   | A rule or a criterion `/product:review` judges by | root READMEs: *What `/product:review` looks at* |
   | What one skill writes and another reads | the documents of both, and the picture in the root READMEs' *The skills* |
| Something a picture shows (`.github/*.html`) | re-render it with `bash tools/render-images.sh <name>` |
   | How a design outside Figma is read or drawn (`_common/design-source.md`) | the `html.md` of `design`, `review` and `slides`, `qa/designed.md`, and root READMEs: *With Figma, and without* |
   | A default that ships on or off | wherever a README states that default — a promise turned off in code stays a promise in prose |
   | A config key a document names | `_common/defaults.yaml`, whose comments are the guide to the settings |

3. **Both root READMEs, every time.** `README.md` is the original and `README.ko.md` is the same
   document, not a summary of it. Write the English first, then carry the change over.
4. **Generalize it before it ships.** Whatever prompted the change is one team's instance of it,
   not its definition. A rule goes in as the general shape — a canonical page and an archive of it,
   a tracker that may be any tool, a state list each team writes for itself — and the value that
   made you think of it goes in `product.example.yaml` as an example, or nowhere. A
   convention that can be stated without naming a product ships as the default, so a fresh install
   checks something. Only what belongs to one product — a file key, an address, a field id — ships
   `null`, with an invented example in `product.example.yaml`. This is the step with no checker
   behind it: the string check below sees names, never framing.
5. `bash tools/verify-all.sh` — every check CI runs. A `pre-push` hook runs this same script and
   blocks the push on failure, so a missed CHANGELOG entry is caught here rather than in a follow-up
   commit after CI fails. It only fires once this clone has run `git config core.hooksPath .githooks`
   — do that once per clone, since git does not read hooks from a versioned path on its own.

## What the checker catches, and what it cannot

`tools/verify.py` catches the mechanical half: a skill missing from a README's skills table, a
command in one language's README and not the other, a section count that has drifted apart, a config
key that does not exist (in every document under a skill folder, under `_common` and under
`criteria/`), a skill reference that does not exist (in those documents, in `_common` scripts and in
the settings files, including a command of a plugin that is gone, unless the text says what it is called now), a version with no
changelog entry, a team's own value left in a shipped file (every text file of the plugin; outside it, the files
*Conventions* lists),
a plugin description that differs between
`plugin.json` and the marketplace, and the blocks pasted into more than one script under `_common/scripts`
(`sections-deep`, `scaffolding`, `scope-of`, `paint-scope`, `token-fit`), which must stay byte-identical across every script that
carries them — a drift names the file and the reference file it differs from. A description that runs over its length limit fails.
A plugin under `plugins/` that the marketplace does not list yet is checked too, except that it may
have no skills and the READMEs need not introduce it.

It cannot read a sentence and tell whether it is still true. Every drift found by hand on
2026-09-01 was of that kind — a README still promising a Figma write that had turned out to be
impossible, a token described as one skill's when a second had started needing it, a lint table
naming one component check when there were three. Nor can it see framing: a rule written around the
way one team happens to work passes every string check there is. A green `verify-all` means nothing
was left undeclared — steps 2 and 4 are what make it true, and true for somebody else's team.

## Conventions

- Commit messages are Korean, in the form `type(scope): what changed, in a sentence`; the body says
  why, and what was tried. Documents and code comments are English.
- The READMEs are read by designers and PMs, not by engineers. A term gets three or four words of
  explanation the first time it appears — `null`, a token, a tracker — and a command that shows up in
  the prose is one the reader can hand to Claude instead of typing. Deep material (troubleshooting
  entries, the repository tree, anything aimed at whoever edits the plugins) sits inside `<details>`
  so the page stays short for the person reading it for the first time.
- Prose never carries a skill count — it goes stale the day a skill is added, and `verify.py` fails
  on one. List the skills, or say "the skills".
- `defaults.yaml` is a schema **and** a guide: a new key arrives with the comment explaining what
  it governs and what happens when it is `null`.
- What an agent judges is proved by a recorded run under `skills/<name>/proof/`: the expectation is
  written before the run and not changed after it, and the record says what failed.
- Anything belonging to one team — a brand colour, a product name, a document id — never ships.
  `tools/team-strings.local.txt` is what the check reads; it is gitignored, so a fresh clone skips
  that check and says so. It covers the files inside a plugin, and the ones outside it that are just
  as public: this file, the scripts in `tools/`, and the documents under `docs/`. Where a file holds
  example values — the root READMEs, the diagram sources under `.github/`, the Python fixtures in
  `tools/test/` — only the entries marked `!`, which identify a team, are looked for.
