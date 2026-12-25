# product

## 0.1.0 — 2026-12-25

- **The scaffold: a manifest, the shared browser-check rules, and a settings lookup that runs on the shipped defaults alone.** Today's plugins need a settings file before they check much; this one starts from `_common/defaults.yaml`, and a single `product.yaml` holds only what differs. A key the defaults do not declare stops the run and is named, so a typo cannot pass as a setting. The old `figma-conventions.yaml` and `pm-conventions.yaml` are not read, and a run says so. No skill yet, and not listed in the marketplace
