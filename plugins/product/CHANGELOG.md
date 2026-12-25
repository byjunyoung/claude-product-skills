# product

## 0.3.0 — 2026-12-25

- **The criteria a screen is judged against are written down, one file each, with the script that reads them.** Until now "is this good to use" lived in one person's head and was argued again on every screen. `criteria/` holds the author's own design decisions, told as general cases, a few well-known principles the author has no decision on yet, and a Korean pack that loads only for Korean copy. Every one ships as a warning. `product.yaml` can switch a rule off, change its grade, add a team's own folder of rules or accept one place, through the new `criteria` settings; an id no rule has stops the run and is named, so a misspelled switch cannot look like it worked. No skill reads them yet

## 0.2.0 — 2026-12-25

- **The defaults are filled in, so a fresh install has something to check with no settings file.** The two old plugins shipped a blank wherever teams might differ, and a blank is a skipped check. `_common/defaults.yaml` now declares the settings of every skill being carried over and ships the author's convention wherever it can be written without naming a product: page roles, shared-state and pattern pages, form fields and floating parts, the epic and contract shape of a ticket. What only one product, person or tracker can fill in stays `null`, and `_common/product.example.yaml` shows each of those with an invented value. Settings read only by the old handoff, release-notes, sync, setup and read skills are gone with them, as are `naming.separator` and `meta.version`, which stood in while the lookup was built. The lookup's messages no longer name a setup command; they point at the example file. `docs/design/2026-12-25-defaults-sorted.md` in the repository records the call made on every setting and why

## 0.1.0 — 2026-12-25

- **The scaffold: a manifest, the shared browser-check rules, and a settings lookup that runs on the shipped defaults alone.** Today's plugins need a settings file before they check much; this one starts from `_common/defaults.yaml`, and a single `product.yaml` holds only what differs. A key the defaults do not declare stops the run and is named, so a typo cannot pass as a setting. The old `figma-conventions.yaml` and `pm-conventions.yaml` are not read, and a run says so. No skill yet, and not listed in the marketplace
