# Shipped defaults, sorted from the author's settings

Every setting of the two old plugins, `fig` and `pm`, and what became of it in `plugins/product/_common/defaults.yaml`, with the settings added since. A setting ships as a `default` when the convention can be written without naming a product, a person, a document, a brand colour or a distance measured off one file, or when the old default was already a neutral value that works; as an `example` when only one product, person or tracker can fill it, which means `null` in `defaults.yaml` and an invented value in `product.example.yaml`; as `null` when it is off by choice; and as `retired` when only a skill that is not carried over read it. The rows marked `author decides` come first and need an answer; the retired rows come last.

`was` is the old plugins' shipped value and `value` is what ships now. A setting neither old plugin had says `new` there. The author's own values are not shown. A map whose keys the user names is one row.

| key | was | ships as | value | reason |
|---|---|---|---|---|
| `prd.target` | `"markdown"` | default | `"markdown"` | Author's decision, 2026-12-25: a fresh install keeps plain files, which need no other tool connected; another backend is set in `product.yaml` |
| `task.record.type` | `"markdown"` | default | `"markdown"` | Author's decision, 2026-12-25: a fresh install keeps plain files, which need no other tool connected; another backend is set in `product.yaml` |
| `task.mirror.type` | `"none"` | default | `"none"` | Author's decision, 2026-12-25: a fresh install keeps plain files, which need no other tool connected; another backend is set in `product.yaml` |
| `task.ticket.link_rows.record` | `"Change summary"` | default | `"Change summary"` | Author's decision, 2026-12-25: a fresh install keeps plain files, which need no other tool connected; another backend is set in `product.yaml` |
| `qa.baseline.prd.type` | `"markdown"` | default | `"markdown"` | Author's decision, 2026-12-25: kept. It is the only place that can say, per design file, which spec that file is judged against |
| `qa.baseline.prd.ref` | `null` | example | `null` | Author's decision, 2026-12-25: kept. A document's location, written per design file under `files.<fileKey>`; null uses the spec `prd` points to |
| `meta.profile` | `"default"` | default | `"default"` | A person's name; the neutral word stays |
| `meta.language` | `"auto"` | default | `"auto"` | One person's language; `auto` follows whoever is talking |
| `naming.frame` | `"{screen}-{state}"` | default | `"{screen}-{state}"` | The author's settings and the old default agree |
| `naming.frame_pattern` | `"^.+-[^-\\s]+$"` | default | `"^.+-[^-\\s]+$"` | The author's settings and the old default agree |
| `naming.section` | `"NN. {domain} - {feature}"` | default | `"NN. {domain} - {feature}"` | The author's settings and the old default agree |
| `naming.section_pattern` | `"^\\d{2}\\. .+$"` | default | `"^\\d{2}\\. .+$\|^(Common\|공통)"` | The author's pattern: a number, or a section of shared states. The word for shared is accepted in English and Korean |
| `naming.states` | `["Default", "Empty", "Loading", "Error", "Validation", "Selected"]` | default | `["Default", "Empty", "Loading", "Error", "Validation", "Selected"]` | The author's settings and the old default agree |
| `naming.required_states` | `{"list": ["Default", "Empty", "Loading", "Error"], "form": ["Default", "Validation"], "search": ["Default", "Empty"]}` | default | `{"list": ["Default", "Empty", "Loading", "Error"], "form": ["Default", "Validation"], "search": ["Default", "Empty"]}` | The author's settings and the old default agree. The screen types are the person's to name, so a type added in `product.yaml` is accepted |
| `naming.arrow_delimiter` | `" --> "` | default | `" --> "` | The author's settings and the old default agree |
| `naming.state_chain_delimiter` | `" ~ "` | default | `" ~ "` | The author's settings and the old default agree |
| `naming.label_prefix` | `"[label] "` | default | `"[label] "` | The author's settings and the old default agree |
| `naming.state_chain_prefix` | `"[state] "` | default | `"[state] "` | The author's settings and the old default agree |
| `naming.common_page_pattern` | `null` | default | `"^(\\[[^\\]]+\\] ?)?(Common\|공통)"` | Shared states on one page with this name, in English or Korean, after any bracketed prefix |
| `naming.common_frame_prefix` | `null` | default | `"Common-"` | The author's prefix for frames on the shared page, in English |
| `naming.pattern_page_pattern` | `null` | default | `"^\\[(Pattern\|패턴)\\]\|^Patterns$"` | The author's page of arrangement rules, accepted in English and Korean |
| `naming.pattern_frame_prefix` | `null` | default | `"pattern/"` | The author's prefix for frames on the pattern page, as it is |
| `pages.strict` | `[]` | default | `["^\\[UI\\] "]` | The author's page prefix for finished screens; it names a role, not a product |
| `pages.free` | `[]` | default | `["^\\[Update\\] ", "^\\d+\\. .+ @", "^\\[(Pattern\|패턴)\\]"]` | The author's prefixes for release pages, numbered task pages with an owner, and pattern pages |
| `pages.readonly` | `[]` | default | `["^\\[Archive\\]"]` | The author's prefix for pages nobody edits |
| `pages.exclude_sections` | `[]` | default | `["^(Template\|템플릿)$", "^\\[?[Aa]rchive", "^9\\d\\."]` | The author's convention: templates, archives and the 90s band, with the template word in English and Korean. A name found only in some files stays out |
| `pages.protected_numbers` | `[]` | default | `["99", "00"]` | The author's two reserved number bands: kept aside, and outside the flow |
| `pages.canonical` | `null` | example | `null` | A page's name, and it differs file by file |
| `layout.column_grid` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.section_padding` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.frame_gap` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.section_gap_same_row` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.domain_row_gap` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.section_resize_margin` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.row_bucket` | `1000` | default | `1000` | The author's settings and the old default agree |
| `layout.reference_frame_width` | `1440` | default | `1440` | The author's settings and the old default agree |
| `section_style.fill` | `"#6B7280"` | default | `"#6B7280"` | A brand colour; the neutral grey stays, because a section cannot be drawn without one |
| `section_style.fill_opacity` | `0.04` | default | `0.04` | The author's settings and the old default agree |
| `section_style.stroke` | `"#6B7280"` | default | `"#6B7280"` | A brand colour; the neutral grey stays, because a section cannot be drawn without one |
| `section_style.stroke_weight` | `1` | default | `1` | The author's settings and the old default agree |
| `section_style.stroke_align` | `"INSIDE"` | default | `"INSIDE"` | The author's settings and the old default agree |
| `section_style.dash` | `[20, 20]` | default | `[20, 20]` | The author's settings and the old default agree |
| `section_style.corner_radius` | `72` | default | `72` | The author's settings and the old default agree |
| `placeholder_style.fill` | `"#FAFAFB"` | default | `"#FAFAFB"` | The author's settings and the old default agree |
| `placeholder_style.stroke` | `"#B3B3BF"` | default | `"#B3B3BF"` | The author's settings and the old default agree |
| `placeholder_style.stroke_weight` | `2` | default | `2` | The author's settings and the old default agree |
| `placeholder_style.dash` | `[10, 8]` | default | `[10, 8]` | The author's settings and the old default agree |
| `placeholder_style.font.family` | `"Inter"` | default | `"Inter"` | The author's settings and the old default agree |
| `placeholder_style.font.style` | `"Regular"` | default | `"Regular"` | The author's settings and the old default agree |
| `placeholder_style.font.size` | `28` | default | `28` | The author's settings and the old default agree |
| `placeholder_style.text_color` | `"#73787F"` | default | `"#73787F"` | The author's settings and the old default agree |
| `placeholder_style.text_prefix` | `"Placeholder — "` | default | `"Placeholder — "` | The author's settings and the old default agree |
| `arrows.color` | `"#4A5463"` | default | `"#4A5463"` | The author's settings and the old default agree |
| `arrows.stroke_weight` | `3` | default | `3` | The author's settings and the old default agree |
| `arrows.dash_conditional` | `[12, 8]` | default | `[12, 8]` | The author's settings and the old default agree |
| `arrows.head_gap` | `12` | default | `12` | The author's settings and the old default agree |
| `arrows.trunk` | `120` | default | `120` | The author's settings and the old default agree |
| `arrows.trunk_to_target_min` | `240` | default | `240` | The author's settings and the old default agree |
| `arrows.parallel_offset` | `24` | retired | — | The arrow script read it and never used it |
| `arrows.cap.start` | `"ROUND"` | default | `"ROUND"` | The author's settings and the old default agree |
| `arrows.cap.end` | `"ARROW_EQUILATERAL"` | default | `"ARROW_EQUILATERAL"` | The author's settings and the old default agree |
| `arrows.label.font.family` | `"Inter"` | default | `"Inter"` | The author's settings and the old default agree |
| `arrows.label.font.style` | `"Medium"` | default | `"Medium"` | The author's settings and the old default agree |
| `arrows.label.font.size` | `20` | default | `20` | The author's settings and the old default agree |
| `arrows.label.padding` | `[10, 5]` | default | `[10, 5]` | The author's settings and the old default agree |
| `arrows.label.corner_radius` | `8` | default | `8` | The author's settings and the old default agree |
| `arrows.label.fill` | `"#FFFFFF"` | default | `"#FFFFFF"` | The author's settings and the old default agree |
| `arrows.label.stroke` | `"#D9DBE3"` | default | `"#D9DBE3"` | The author's settings and the old default agree |
| `arrows.label.text_color` | `"#59616E"` | default | `"#59616E"` | The author's settings and the old default agree |
| `arrows.label.offset_from_target` | `[36, 60]` | default | `[36, 60]` | The author's settings and the old default agree |
| `arrows.audit.edge_tolerance` | `2` | default | `2` | The author's settings and the old default agree |
| `arrows.audit.gap_range` | `[9, 15]` | default | `[9, 15]` | The author's settings and the old default agree |
| `arrows.audit.label_clear` | `30` | default | `30` | The author's settings and the old default agree |
| `component_audit.min_samples` | `5` | default | `5` | The author's settings and the old default agree |
| `component_audit.dominance` | `0.9` | default | `0.9` | The author's settings and the old default agree |
| `component_audit.body_offset` | `null` | example | `null` | The size of one product's navigation shell, measured on its screens |
| `layout_audit.field_pattern` | `null` | default | `"Form\\.Item\|FormField"` | The author's pattern for a form field, plus the other common component name |
| `layout_audit.overlay_pattern` | `null` | default | `"Dropdown\|Tooltip\|Popover\|Toast\|[Mm]essage\|[Nn]otification"` | A list of parts that float on purpose, from common component names. Names found only in one file stay out |
| `annotations.max_per_screen` | `2` | default | `2` | The author leaves the old default in place |
| `annotations.same_text_screens` | `3` | default | `3` | The author leaves the old default in place |
| `design_system.library` | `"auto"` | default | `"auto"` | The author's settings and the old default agree |
| `design_system.token_prefixes` | `[]` | default | `[]` | The author's settings and the old default agree |
| `design_system.match_threshold_channel` | `8` | default | `8` | The author's settings and the old default agree |
| `references.sources` | `[]` | example | `null` | The name of an outside service a person has connected |
| `design.type` | new | default | `"auto"` | Figma is used where it is there, and nothing needs it |
| `design.dir` | new | default | `"./design"` | HTML designs sit beside the spec and the tasks |
| `slides.type` | new | default | `"auto"` | The same rule for a deck |
| `slides.assets_dir` | `"./deck-assets"` | default | `"~/.claude/deck-assets"` | The author shares one set of template measurements across projects |
| `prd.structure.sections` | `["Overview", "Requirements", "Linked tasks", "Design", "Change log"]` | default | `["Writing principles", "Overview", "Requirements", "Linked tasks", "Design", "Change log"]` | The author's headings in English; the author opens with the writing principles, which the old default did not have |
| `prd.structure.overview` | `["One-line definition", "Background", "Core value", "Goals and scope", "User groups"]` | default | `["One-line definition", "Background", "Core value", "Goals and scope", "User groups"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `prd.structure.user_group_rows` | `["Account and access", "Environment", "Primary domains", "Key scenario", "Pain points", "Expectations", "Evidence", "TBD"]` | default | `["Account and access", "Environment", "Primary domains", "Key scenario", "Pain points", "Expectations", "Evidence", "TBD"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `prd.structure.feature_sections` | `["Background", "Core requirement", "Behaviour", "States and cases", "Rules and exceptions", "References"]` | default | `["Background", "Core requirement", "Behaviour", "States and cases", "Rules and exceptions", "References"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `prd.structure.policy_sections` | `["Background", "Rules", "References"]` | default | `["Background", "Rules", "References"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `prd.structure.cases` | `["Normal", "Empty", "Loading", "Error", "No permission"]` | default | `["Normal", "Empty", "Loading", "Error", "No permission"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `prd.limits.background` | `3` | default | `3` | The author leaves the old default in place |
| `prd.limits.rule_topics` | `6` | default | `6` | The author leaves the old default in place |
| `prd.properties.type` | `["Feature", "Policy"]` | default | `["Feature", "Policy"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `prd.properties.status` | `["Draft", "Live", "Needs update", "Planned", "Archived"]` | default | `["Planning", "Development", "Live", "Archived"]` | The author's four stages, which follow the work from planning to archive, in English |
| `prd.properties.priority` | `["Core", "Important", "Nice-to-have"]` | default | `["Core", "Important", "Nice-to-have"]` | The author's settings and the old default agree |
| `prd.forbidden_terms` | `["API", "endpoint", "websocket", "polling", "payload", "token", "JWT", "OAuth", "schema", "migration", "cache"]` | default | `["API", "endpoint", "websocket", "polling", "payload", "token", "JWT", "OAuth", "schema", "migration", "cache", "엔드포인트", "웹소켓", "폴링", "페이로드", "토큰", "스키마", "마이그레이션", "캐시"]` | The author's list: the old English words plus their Korean forms, so the check works in either language |
| `prd.tbd_label` | `"TBD"` | default | `"TBD"` | The author leaves the old default in place |
| `prd.assumption_label` | `"(assumed)"` | default | `"(assumed)"` | The author leaves the old default in place |
| `prd.emoji` | `false` | default | `false` | The author leaves the old default in place |
| `prd.domains.range` | `[5, 7]` | default | `[5, 7]` | The author leaves the old default in place |
| `prd.domains.align_with_design` | `true` | default | `true` | The author leaves the old default in place |
| `prd.precedent.enabled` | `true` | default | `true` | The author leaves the old default in place |
| `prd.precedent.archive_dir` | `null` | example | `null` | A folder on one person's machine |
| `prd.precedent.reference_sources` | `[]` | example | `null` | The name of an outside service a person has connected |
| `prd.markdown.dir` | `"./docs/prd"` | default | `"./docs/prd"` | The author leaves the old default in place |
| `prd.markdown.front_matter` | `true` | default | `true` | The author leaves the old default in place |
| `prd.markdown.split` | `"product"` | default | `"product"` | The author leaves the old default in place |
| `prd.git.branch_prefix` | `"prd/"` | default | `"prd/"` | The author leaves the old default in place |
| `prd.git.open_pr` | `true` | default | `true` | The author leaves the old default in place |
| `prd.notion.template` | `null` | example | `null` | A page id |
| `prd.notion.parent` | `null` | example | `null` | A page id |
| `prd.notion.inline_db.users` | `null` | example | `null` | A database id |
| `prd.notion.inline_db.features` | `null` | example | `null` | A database id |
| `prd.notion.task_db` | `null` | example | `null` | A database id |
| `prd.notion.heading_style` | `"{color=\"gray_bg\"}"` | default | `"{color=\"gray_bg\"}"` | The author's settings and the old default agree |
| `prd.notion.reference_docs` | `[]` | example | `null` | A list of document ids |
| `sources.design` | `true` | default | `true` | The author leaves the old default in place |
| `sources.repo` | `true` | default | `true` | The author leaves the old default in place |
| `sources.docs` | `true` | default | `true` | The author leaves the old default in place |
| `sources.chat` | `true` | default | `true` | The author leaves the old default in place |
| `sources.chat_type` | `"slack"` | default | `"slack"` | The author leaves the old default in place |
| `sources.calendar_type` | `"google"` | default | `"google"` | The author leaves the old default in place |
| `adapters.dirs` | `["~/.claude/pm-adapters", "./pm-adapters"]` | default | `["~/.claude/product-adapters", "./product-adapters"]` | Renamed with the step that moved the adapters |
| `task.record.ref` | `"./tasks"` | default | `"./tasks"` | The author leaves the old default in place |
| `task.record.scope` | `"members"` | default | `"all"` | `members` cannot tell anybody apart until `task.assignee_map` is filled in, and a fresh install has none |
| `task.mirror.ref` | `null` | example | `null` | A repository name |
| `task.link_property` | `"ticket"` | default | `"ticket"` | The author leaves the old default in place |
| `task.design_heading` | `"Design changes"` | default | `"Design changes"` | A heading; the old one stays, because one team's ticket template decides any other |
| `task.policy.doc` | `null` | example | `null` | The address of one team's rule document |
| `task.template.task` | `null` | example | `null` | A path inside one tracker's repository |
| `task.template.parent` | `null` | example | `null` | A path inside one tracker's repository |
| `task.context_rows` | `["Request source", "Initial request", "Background (AS-IS)", "Goal (TO-BE)", "Scope In", "Scope Out", "Undecided"]` | default | `["Request source and link", "Initial request", "Background and problem (AS-IS)", "Goal and measure (TO-BE)", "Scope In", "Scope Out", "Undecided"]` | The author's rows in English; they ask for the link with the source and the measure with the goal |
| `task.cell.max_chars` | `30` | default | `30` | The author's settings and the old default agree |
| `task.cell.owner_marker` | `"—"` | default | `"—"` | The author's settings and the old default agree |
| `task.cell.bullet` | `"·"` | default | `"·"` | The author's settings and the old default agree |
| `task.labels.assumption` | `"(assumed)"` | default | `"(assumed)"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.labels.tbd` | `"TBD"` | default | `"TBD"` | The author's settings and the old default agree |
| `task.properties.status_initial` | `null` | example | `null` | A status or column name in one tracker |
| `task.properties.priority` | `["low", "medium", "high", "critical"]` | default | `["low", "medium", "high", "critical"]` | The author's settings and the old default agree |
| `task.properties.projects` | `[]` | example | `null` | Product names |
| `task.properties.default_assignee` | `null` | example | `null` | A person's account |
| `task.properties.progress` | `null` | example | `null` | The name of a property in one tracker |
| `task.properties.start` | `null` | example | `null` | The name of a property in one tracker |
| `task.properties.end` | `null` | example | `null` | The name of a property in one tracker |
| `task.properties.version` | `null` | example | `null` | The name of a property in one tracker |
| `task.properties.version_unset` | `null` | example | `null` | The word one tracker shows for a task with no version |
| `task.done_statuses` | new | default | `["Done", "Closed"]` | What finished means was decided in prose, differently in two skills |
| `task.progress_source` | `"contract"` | default | `"contract"` | The author's settings and the old default agree |
| `task.required_fields` | `{}` | default | `{"always": ["project", "group", "priority", "assignee"]}` | The four fields every task needs. Entries keyed by one board's column names stay out |
| `task.status_map` | `{}` | example | `null` | A status or column name in one tracker |
| `task.hierarchy.parent_kind` | `null` | default | `"Epic"` | The author groups tasks under an epic |
| `task.hierarchy.parent_title` | `null` | default | `"[EPIC] [{group}] {name}"` | The author's title form for a parent, as it is |
| `task.hierarchy.parent_required` | `true` | default | `true` | The author's settings and the old default agree |
| `task.hierarchy.milestone_on` | `"none"` | default | `"parent"` | The author puts the milestone on the parent; it does nothing until `task.hierarchy.milestone_projects` is filled |
| `task.hierarchy.milestone_format` | `null` | example | `null` | Milestone names, which are one product's |
| `task.hierarchy.milestone_projects` | `[]` | example | `null` | Product names |
| `task.hierarchy.backlog_milestone` | `null` | example | `null` | Milestone names, which are one product's |
| `task.field_owner` | `{"title": "record", "status": "mirror", "assignee": "record", "version": "mirror"}` | default | `{"title": "record", "status": "mirror", "assignee": "record", "version": "mirror"}` | The author leaves the old default in place |
| `task.label_map` | `{"project": {}, "priority": {}}` | example | `null` | Labels in one tracker |
| `task.assignee_map` | `{}` | example | `null` | People's accounts |
| `task.ticket.title` | `"[Task] [{group}] {name}"` | default | `"[Task] [{group}] {name}"` | The author's settings and the old default agree |
| `task.ticket.default_labels` | `[]` | example | `null` | A label that has to exist in one tracker already |
| `task.ticket.sections.project` | `"Project / version"` | default | `"Project / version"` | A heading; the old one stays, because one team's ticket template decides any other |
| `task.ticket.sections.summary` | `"Summary"` | default | `"Summary"` | A heading; the old one stays, because one team's ticket template decides any other |
| `task.ticket.sections.done` | `"Definition of done"` | default | `"Definition of done"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.ticket.sections.links` | `"Spec and design"` | default | `"Spec and design"` | A heading; the old one stays, because one team's ticket template decides any other |
| `task.ticket.sections.schedule` | `"Schedule"` | default | `"Schedule"` | The author's settings and the old default agree |
| `task.ticket.link_rows.spec` | `null` | null | `null` | Off by choice: with the contract on the parent ticket, these links sit there |
| `task.ticket.link_rows.design` | `null` | null | `null` | Off by choice: with the contract on the parent ticket, these links sit there |
| `task.ticket.link_rows.version` | `null` | null | `null` | Off by choice: with the contract on the parent ticket, these links sit there |
| `task.ticket.done_defaults` | `[]` | default | `["The spec entries it touches are updated", "The screens and their states are drawn", "The parent's links section is updated", "The parent's definition of done and QA checklist are filled in"]` | The results of a planning task, in the words of the old file's own example |
| `task.contract.level` | `"task"` | default | `"parent"` | The author reviews a feature on the parent ticket. A skill still asks the person to write this one before it files anything |
| `task.contract.sections.requirements` | `null` | example | `null` | A heading in one tracker's ticket template |
| `task.contract.sections.done` | `"Definition of done"` | default | `"Definition of done"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.contract.sections.qa` | `"QA checklist"` | default | `"QA checklist"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.contract.sections.open` | `null` | example | `null` | A heading in one tracker's ticket template |
| `task.contract.sections.links` | `null` | default | `"Spec and design"` | The old files already used these words for the section; the contract sits on the parent, so its links do too |
| `task.contract.link_rows.spec` | `"Spec"` | default | `"Spec"` | A heading; the old one stays, because one team's ticket template decides any other |
| `task.contract.link_rows.design` | `"Design"` | default | `"Design"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.contract.allow_tbd` | `false` | default | `false` | The author's settings and the old default agree |
| `task.contract.incomplete_note` | `null` | default | `"not settled — written before work starts. missing: {missing} (filed {date})"` | The wording the old file gave as its example, now on: a ticket filed early says so |
| `task.contract.incomplete_label` | `null` | example | `null` | A label that has to exist in one tracker already |
| `task.contract.design_match_line` | `null` | null | `null` | Off by choice: one line saying a build matches the design can hide what differs |
| `task.contract.design_match_step` | `null` | null | `null` | Off by choice: one line saying a build matches the design can hide what differs |
| `task.contract.design_match_max` | `null` | null | `null` | Off by choice: one line saying a build matches the design can hide what differs |
| `task.contract.split_offer_at` | `null` | default | `4` | The author's limit on scenario groups before a split is offered |
| `task.mirror_extras` | `{}` | example | `null` | One board's number, owner and field names |
| `task.notion.body_template` | `null` | example | `null` | A page id |
| `worklog.enabled` | `true` | default | `true` | The author leaves the old default in place |
| `worklog.out.dir` | `"./logs"` | default | `"./logs"` | The author leaves the old default in place |
| `worklog.out.front_matter` | `["date", "tasks_mine", "tasks_others", "meetings", "completed", "sources"]` | default | `["date", "tasks_mine", "meetings", "completed", "sources"]` | The team count goes with the team section, which is off by default |
| `worklog.me.tracker_user_id` | `null` | example | `null` | A person's account |
| `worklog.people` | `{}` | example | `null` | People's accounts. Null rather than an empty map, because the lookup accepts entries only under a null |
| `worklog.sections.did` | new | default | `"What I did"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.meetings` | new | default | `"Meetings"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.tasks` | new | default | `"My tasks"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.team_tasks` | new | null | `null` | One person's log. A team that wants the section names it |
| `worklog.sections.decisions` | new | default | `"Decisions"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.said` | new | default | `"What others said"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.evidence` | new | default | `"Evidence"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.notes` | new | default | `"Notes"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.follow_ups` | new | default | `"Follow-ups"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.sections.tomorrow` | new | default | `"Tomorrow"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.empty_line` | `"- Nothing of note"` | default | `"- Nothing of note"` | The author leaves the old default in place |
| `worklog.sources.calendar` | `null` | example | `null` | A calendar id |
| `worklog.sources.chat_channels` | `[]` | example | `null` | A list of channel ids |
| `worklog.sources.notes_channel` | `null` | example | `null` | A channel id |
| `worklog.sources.notes_exclude_apps` | `[]` | example | `null` | A list of app ids |
| `worklog.backfill.business_days` | `3` | default | `3` | The author leaves the old default in place |
| `worklog.review.out` | `"./highlights/{YYYY}.md"` | default | `"./highlights/{YYYY}.md"` | The author leaves the old default in place |
| `worklog.review.sections.projects` | new | default | `"Projects"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.review.sections.collaboration` | new | default | `"Collaboration"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.review.sections.documentation` | new | default | `"Design and documentation"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.review.sections.learned` | new | default | `"What I learned"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.review.sections.feedback` | new | default | `"Feedback received"` | A heading under a fixed key, so that renaming it does not break the lookup |
| `worklog.review.sections.company` | new | null | `null` | One company's review form. A team that has the section names it |
| `worklog.review.max_items` | `6` | default | `6` | The author leaves the old default in place |
| `worklog.review.sentence` | `"xyz"` | default | `"xyz"` | The author leaves the old default in place |
| `worklog.review.unknown_metric` | `"metric unconfirmed"` | default | `"metric unconfirmed"` | The author leaves the old default in place |
| `qa.baseline.design` | `"figma"` | default | `"given"` | A design may be in Figma, an HTML file or pictures |
| `qa.baseline.tasks.type` | `null` | example | `null` | Where one team keeps its past decisions |
| `qa.baseline.tasks.ref` | `null` | example | `null` | Where one team keeps its past decisions |
| `qa.severity` | `["Critical", "High", "Medium", "Low"]` | default | `["Critical", "High", "Medium", "Low"]` | Severity and frequency words; both old files already had these |
| `qa.frequency` | `["Always", "Sometimes", "Once"]` | default | `["Always", "Sometimes", "Once"]` | Severity and frequency words; both old files already had these |
| `qa.report_fields` | `["Severity", "Frequency", "Steps", "Expected", "Actual", "Evidence"]` | default | `["Severity", "Frequency", "Steps", "Expected", "Actual", "Evidence"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `qa.report_dir` | `null` | example | `null` | A folder on one person's machine or in one project |
| `qa.environments` | `{}` | example | `null` | Addresses of one product's servers |
| `qa.allow_write` | `false` | default | `false` | The author leaves the old default in place |
| `qa.ready_stages` | `null` | example | `null` | Column names of one tracker's board; a wrong guess would leave every ticket out of the round |
| `qa.close.tick` | `false` | default | `false` | The author leaves the old default in place |
| `qa.close.signal` | `null` | example | `null` | A label, column or comment in one tracker |
| `tools.figma_token_env` | `"FIGMA_TOKEN"` | default | `"FIGMA_TOKEN"` | The author's settings and the old default agree |
| `tools.proto_output_dir` | `"."` | default | `"."` | The author's settings and the old default agree |
| `tools.proto_publish.repo` | `null` | example | `null` | One person's repository, account and address |
| `tools.proto_publish.account` | `null` | example | `null` | One person's repository, account and address |
| `tools.proto_publish.local` | `null` | example | `null` | One person's repository, account and address |
| `tools.proto_publish.visibility` | `"private"` | default | `"private"` | The author leaves the old default in place |
| `tools.proto_publish.pages_url` | `null` | example | `null` | One person's repository, account and address |
| `tools.proto_publish.landing` | `"index.html"` | default | `"index.html"` | The author leaves the old default in place |
| `lint.exceptions` | `[]` | default | `[]` | The author leaves the old default in place |
| `criteria.off` | new | default | `[]` | Every criterion is on until a team switches one off |
| `criteria.severity` | new | default | `{}` | Every criterion ships as a warning; a team raises the ones that should stop work |
| `criteria.extra_dirs` | new | default | `[]` | The shipped criteria are enough to start with; a team's own sit in a folder it names |
| `criteria.observations` | new | default | `"./review-observations.md"` | A review that keeps nothing cannot notice the same thing three times; a file in the project needs no setup |
| `criteria.exceptions` | new | default | `[]` | An accepted place belongs to one design file, so none ships; it is accepted only under `files.<fileKey>` and refused at the top level |
| `research.dir` | new | example | `null` | Where a person keeps their studies is theirs to say |
| `research.categories` | new | default | `[safety, defect, gap, structure, strength]` | Holds for any product, and has a place for what is good |
| `research.priority` | new | default | `[now, next, look into separately]` | Three groups that need no tracker |
| `research.methods.off` | new | default | `[]` | The whole pool is open until a team switches a method off |
| `research.methods.extra_dirs` | new | default | `[]` | A team's own methods sit in a folder it names |
| `files` | `{}` | example | `null` | File keys, and under them document ids and node ids |
| `pages.archive` | `null` | retired | — | Read only by the old `sync` skill, which is not carried over |
| `pages.queue` | `null` | retired | — | Read only by the old `sync` skill, which is not carried over |
| `sync.text_diff_max_len` | `40` | retired | — | Read only by the old `sync` skill, which is not carried over |
| `sync.version_page_pattern` | `null` | retired | — | Part of the old `sync` settings; no skill that is carried over reads it |
| `sync.named_version` | `null` | retired | — | Read only by the old `sync` skill, which is not carried over |
| `handoff.version.enabled` | `false` | retired | — | Read only by the old `handoff` skill, which is not carried over |
| `handoff.version.name` | `"{release} handover"` | retired | — | Read only by the old `handoff` skill, which is not carried over |
| `handoff.version.match` | `"^(.+) handover$"` | retired | — | Read only by the old `handoff` skill, which is not carried over |
| `handoff.version.ref` | `"{label} · {date}"` | retired | — | Read only by the old `handoff` skill, which is not carried over |
| `handoff.ready_for_dev` | `false` | retired | — | Read only by the old `handoff` skill, which is not carried over |
| `release.channel` | `null` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.lead_time_hours` | `12` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.quiet_hours` | `null` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.notes.target` | `"markdown"` | retired | — | `whats_new.target` now |
| `whats_new.target` | new | default | `"markdown"` | Author's decision, 2026-12-25: release notes came back in a lighter form |
| `release.notes.dir` | `"./docs/release-notes"` | retired | — | `whats_new.dir` now |
| `whats_new.dir` | new | default | `"./docs/whats-new"` | The folder has the name of the skill |
| `whats_new.page` | new | example | `null` | A document's location |
| `release.notes.section` | `"Release notes"` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.notes.voice` | `null` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.actions` | `["Tell customers", "Know it", "None"]` | retired | — | `whats_new.actions` now |
| `whats_new.actions` | new | default | `["Tell customers", "Know it", "None"]` | Author's decision, 2026-12-25: release notes came back in a lighter form |
| `release.customers_operate` | `false` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.audience` | `[]` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.cc` | `[]` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.forbidden_terms` | `["API", "server", "database", "field", "modal", "epic", "QA", "ticket"]` | retired | — | `whats_new.forbidden_terms` now |
| `whats_new.forbidden_terms` | new | default | `["API", "server", "database", "modal", "epic", "QA", "ticket"]` | As it was, without `field`, a word people use |
| `release.capture.dir` | `"~/Downloads/release-notes"` | retired | — | Not carried over: it served one team's channel, readers or timing |
| `release.capture.seconds` | `[10, 17]` | retired | — | `whats_new.recording_seconds` now |
| `whats_new.recording_seconds` | new | default | `[4, 17]` | A single press needs no ten seconds |
| `tools.frame_count_guard` | `20` | retired | — | Read only by the old `read` skill, which is not carried over |
| `guide_source.type` | `"none"` | retired | — | Read only by the old `setup` skill, which is not carried over |
| `guide_source.ref` | `null` | retired | — | Read only by the old `setup` skill, which is not carried over |
| `task_tracker.type` | `null` | retired | — | Author's decision, 2026-12-25: `task.record` and `task.mirror` already say where tasks live, so the same fact is not written twice |
| `task_tracker.ref` | `null` | retired | — | Author's decision, 2026-12-25: `task.record` and `task.mirror` already say where tasks live, so the same fact is not written twice |
| `task_tracker.ui_section_heading` | `null` | retired | — | Author's decision, 2026-12-25: `task.record` and `task.mirror` already say where tasks live, so the same fact is not written twice |
| `log.sections` | `["What I did", "Meetings", "My tasks", "Team tasks (reference)", "Decisions", "What others said", "Evidence", "Notes", "Follow-ups", "Tomorrow"]` | retired | — | Became one key per section |
| `log.review.sections` | `["Projects", "Collaboration and mentoring", "Design and documentation", "What I learned", "Feedback received", "Company building"]` | retired | — | Became one key per section |
