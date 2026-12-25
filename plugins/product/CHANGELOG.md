# product

## 0.2.0 — 2026-12-25

- **The defaults are filled in, so a fresh install has something to check with no settings file.** The two old plugins shipped a blank wherever teams might differ, and a blank is a skipped check. `_common/defaults.yaml` now declares the settings of every skill being carried over and ships the author's convention wherever it can be written without naming a product: page roles, shared-state and pattern pages, form fields and floating parts, the epic and contract shape of a ticket. What only one product, person or tracker can fill in stays `null`, and `_common/product.example.yaml` shows each of those with an invented value. Settings read only by the old handoff, release-notes, sync, setup and read skills are gone with them, as are `naming.separator` and `meta.version`, which stood in while the lookup was built. The lookup's messages no longer name a setup command; they point at the example file. `docs/design/2026-12-25-defaults-sorted.md` in the repository records the call made on every setting and why

## 0.1.0 — 2026-12-25

- **The scaffold: a manifest, the shared browser-check rules, and a settings lookup that runs on the shipped defaults alone.** Today's plugins need a settings file before they check much; this one starts from `_common/defaults.yaml`, and a single `product.yaml` holds only what differs. A key the defaults do not declare stops the run and is named, so a typo cannot pass as a setting. The old `figma-conventions.yaml` and `pm-conventions.yaml` are not read, and a run says so. No skill yet, and not listed in the marketplace
