# Shipped defaults, sorted from the author's settings

Every setting of the two old plugins, `fig` and `pm`, and what became of it in `plugins/product/_common/defaults.yaml`. A setting ships as a `default` when the author's convention can be written without naming a product, a person, a document, a brand colour or a distance measured off one file; as an `example` when it cannot, which means `null` in `defaults.yaml` and an invented value in `product.example.yaml`; and as `null` when neither the old default nor the author had a value. Where the author's value belongs to one product but the old default was already a neutral value that works, the neutral value stays a `default`. The rows marked `author decides` come first and need an answer.

`was` is the old plugins' shipped value and `value` is what ships now. The author's own values are not shown. A map whose keys the user names is one row.

| key | was | ships as | value | reason |
|---|---|---|---|---|
| `task_tracker.type` | `null` | author decides | `null` | Kept for now. `task.record` and `task.mirror` already name where tasks live; the author fills both with the same tracker. Retire it? |
| `task_tracker.ref` | `null` | author decides | `null` | Kept for now. `task.record` and `task.mirror` already name where tasks live; the author fills both with the same tracker. Retire it? |
| `task_tracker.ui_section_heading` | `null` | author decides | `null` | Kept for now. It has to equal `task.design_heading`, and in the author's settings it does. Retire it with the two above? |
| `qa.baseline.prd.type` | `"markdown"` | author decides | `"markdown"` | Kept for now. In one plugin the spec's own location (`prd`) already answers this, but the author also uses it per design file to say which spec that file is judged against, and no other key does. Keep it for that, or retire it and give `prd` a per-file form? |
| `qa.baseline.prd.ref` | `null` | author decides | `null` | Kept for now. In one plugin the spec's own location (`prd`) already answers this, but the author also uses it per design file to say which spec that file is judged against, and no other key does. Keep it for that, or retire it and give `prd` a per-file form? |
| `meta.profile` | `"default"` | default | `"default"` | The author's value is a person's name; the neutral word stays |
| `meta.language` | `"auto"` | default | `"auto"` | The author fixes one language; `auto` gives the same result while the conversation is in it |
| `naming.frame` | `"{screen}-{state}"` | default | `"{screen}-{state}"` | The author's settings and the old default agree |
| `naming.frame_pattern` | `"^.+-[^-\\s]+$"` | default | `"^.+-[^-\\s]+$"` | The author's settings and the old default agree |
| `naming.section` | `"NN. {domain} - {feature}"` | default | `"NN. {domain} - {feature}"` | The author's settings and the old default agree |
| `naming.section_pattern` | `"^\\d{2}\\. .+$"` | default | `"^\\d{2}\\. .+$\|^(Common\|공통)"` | The author's pattern: a number, or a section of shared states. The word for shared is accepted in English and Korean |
| `naming.states` | `["Default", "Empty", "Loading", "Error", "Validation", "Selected"]` | default | `["Default", "Empty", "Loading", "Error", "Validation", "Selected"]` | The author's settings and the old default agree |
| `naming.required_states.list` | `["Default", "Empty", "Loading", "Error"]` | default | `["Default", "Empty", "Loading", "Error"]` | The author's settings and the old default agree |
| `naming.required_states.form` | `["Default", "Validation"]` | default | `["Default", "Validation"]` | The author's settings and the old default agree |
| `naming.required_states.search` | `["Default", "Empty"]` | default | `["Default", "Empty"]` | The author's settings and the old default agree |
| `naming.arrow_delimiter` | `" --> "` | default | `" --> "` | The author's settings and the old default agree |
| `naming.state_chain_delimiter` | `" ~ "` | default | `" ~ "` | The author's settings and the old default agree |
| `naming.label_prefix` | `"[label] "` | default | `"[label] "` | The author's settings and the old default agree |
| `naming.state_chain_prefix` | `"[state] "` | default | `"[state] "` | The author's settings and the old default agree |
| `naming.common_page_pattern` | `null` | default | `"^(\\[[^\\]]+\\] ?)?(Common\|공통)"` | The author keeps shared states on one page with this name; a library name in the author's pattern became any bracketed prefix |
| `naming.common_frame_prefix` | `null` | default | `"Common-"` | The author's prefix for frames on the shared page, in English |
| `naming.pattern_page_pattern` | `null` | default | `"^\\[(Pattern\|패턴)\\]\|^Patterns$"` | The author's page of arrangement rules, accepted in English and Korean |
| `naming.pattern_frame_prefix` | `null` | default | `"pattern/"` | The author's prefix for frames on the pattern page, as it is |
| `pages.strict` | `[]` | default | `["^\\[UI\\] "]` | The author's page prefix for finished screens; it names a role, not a product |
| `pages.free` | `[]` | default | `["^\\[Update\\] ", "^\\d+\\. .+ @", "^\\[(Pattern\|패턴)\\]"]` | The author's prefixes for release pages, numbered task pages with an owner, and pattern pages |
| `pages.readonly` | `[]` | default | `["^\\[Archive\\]"]` | The author's prefix for pages nobody edits |
| `pages.exclude_sections` | `[]` | default | `["^(Template\|템플릿)$", "^\\[?[Aa]rchive", "^9\\d\\.", "^\\d{2}\\. AS-IS"]` | The author's list — templates, archives, the 90s band, reference copies of today's screen — with the template word in English and Korean |
| `pages.protected_numbers` | `[]` | default | `["99", "00"]` | The author's two reserved number bands: kept aside, and outside the flow |
| `pages.canonical` | `null` | example | `null` | A page's name, and it differs file by file; the author fills it only under `files` |
| `pages.archive` | `null` | example | `null` | A page's name, and it differs file by file; the author fills it only under `files` |
| `pages.queue` | `null` | example | `null` | A page's name, and it differs file by file; the author fills it only under `files` |
| `layout.column_grid` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.section_padding` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.frame_gap` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.section_gap_same_row` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.domain_row_gap` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.section_resize_margin` | `null` | example | `null` | A distance measured off one file; as a default it would report every frame in another file |
| `layout.row_bucket` | `1000` | default | `1000` | The author's settings and the old default agree |
| `layout.reference_frame_width` | `1440` | default | `1440` | The author's settings and the old default agree |
| `section_style.fill` | `"#6B7280"` | default | `"#6B7280"` | The author's value is a brand colour; the neutral grey stays, because a section cannot be drawn without one |
| `section_style.fill_opacity` | `0.04` | default | `0.04` | The author's settings and the old default agree |
| `section_style.stroke` | `"#6B7280"` | default | `"#6B7280"` | The author's value is a brand colour; the neutral grey stays, because a section cannot be drawn without one |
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
| `arrows.parallel_offset` | `24` | default | `24` | The author's settings and the old default agree |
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
| `layout_audit.overlay_pattern` | `null` | default | `"Dropdown\|Tooltip\|Popover\|Toast\|[Mm]essage\|[Nn]otification\|^icon-\|Indicator"` | The author's list of parts that float on purpose, plus toasts |
| `annotations.max_per_screen` | `2` | default | `2` | The author leaves the old default in place |
| `annotations.same_text_screens` | `3` | default | `3` | The author leaves the old default in place |
| `design_system.library` | `"auto"` | default | `"auto"` | The author's settings and the old default agree |
| `design_system.token_prefixes` | `[]` | default | `[]` | The author's settings and the old default agree |
| `design_system.match_threshold_channel` | `8` | default | `8` | The author's settings and the old default agree |
| `references.sources` | `[]` | example | `null` | The name of a service connected to the author's own Claude |
| `sync.text_diff_max_len` | `40` | default | `40` | The author's settings and the old default agree |
| `sync.version_page_pattern` | `null` | default | `"^\\[Update\\] \\d{4}\\.\\d{2}"` | The author's pattern for a release page, by year and month |
| `sync.named_version` | `null` | null | `null` | Null in both; saving that version needs a title only the person can choose |
| `handoff.version.enabled` | `false` | default | `true` | The author has it on: a handover points at a named version. Saving one still waits for a go |
| `handoff.version.name` | `"{release} handover"` | default | `"{release} handover"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `handoff.version.match` | `"^(.+) handover$"` | default | `"^(.+) (handover\|전달)$"` | Finds the shipped title and the author's own-language form of it |
| `handoff.version.ref` | `"{label} · {date}"` | default | `"{label} · {date}"` | The author's settings and the old default agree |
| `handoff.ready_for_dev` | `false` | default | `false` | The author leaves the old default in place |
| `deck.assets_dir` | `"./deck-assets"` | default | `"~/.claude/deck-assets"` | The author shares one set of template measurements across projects |
| `prd.target` | `"markdown"` | default | `"markdown"` | The author publishes to a hosted tool, which needs page ids first; local files run with no setup |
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
| `prd.precedent.archive_dir` | `null` | example | `null` | A folder on the author's machine |
| `prd.precedent.reference_sources` | `[]` | example | `null` | The name of a service connected to the author's own Claude |
| `prd.markdown.dir` | `"./docs/prd"` | default | `"./docs/prd"` | The author leaves the old default in place |
| `prd.markdown.front_matter` | `true` | default | `true` | The author leaves the old default in place |
| `prd.markdown.split` | `"product"` | default | `"product"` | The author leaves the old default in place |
| `prd.git.branch_prefix` | `"prd/"` | default | `"prd/"` | The author leaves the old default in place |
| `prd.git.open_pr` | `true` | default | `true` | The author leaves the old default in place |
| `prd.notion.template` | `null` | example | `null` | A page id |
| `prd.notion.parent` | `null` | null | `null` | Null in both; it is a page id in the person's own workspace |
| `prd.notion.inline_db.users` | `null` | example | `null` | A database id |
| `prd.notion.inline_db.features` | `null` | example | `null` | A database id |
| `prd.notion.task_db` | `null` | null | `null` | Null in both; it is a page id in the person's own workspace |
| `prd.notion.heading_style` | `"{color=\"gray_bg\"}"` | default | `"{color=\"gray_bg\"}"` | The author's settings and the old default agree |
| `prd.notion.reference_docs` | `[]` | example | `null` | A list of document ids |
| `sources.design` | `true` | default | `true` | The author leaves the old default in place |
| `sources.repo` | `true` | default | `true` | The author leaves the old default in place |
| `sources.docs` | `true` | default | `true` | The author leaves the old default in place |
| `sources.chat` | `true` | default | `true` | The author leaves the old default in place |
| `sources.chat_type` | `"slack"` | default | `"slack"` | The author leaves the old default in place |
| `sources.calendar_type` | `"google"` | default | `"google"` | The author leaves the old default in place |
| `adapters.dirs` | `["~/.claude/pm-adapters", "./pm-adapters"]` | default | `["~/.claude/pm-adapters", "./pm-adapters"]` | The author leaves the old default in place. The folder name still says `pm`; renaming it belongs to the step that moves the adapters |
| `task.record.type` | `"markdown"` | default | `"markdown"` | The author keeps no separate record because a tracker holds the tasks; with no tracker named, that would leave tasks nowhere to live |
| `task.record.ref` | `"./tasks"` | default | `"./tasks"` | The author leaves the old default in place |
| `task.record.scope` | `"members"` | default | `"members"` | The author's settings and the old default agree |
| `task.mirror.type` | `"none"` | default | `"none"` | The author names a tracker, which means nothing without its repository; `none` stays until the person names both |
| `task.mirror.ref` | `null` | example | `null` | A repository name |
| `task.link_property` | `"ticket"` | default | `"ticket"` | The author leaves the old default in place |
| `task.design_heading` | `"Design changes"` | default | `"UI design"` | The author's heading for the section the handover writes under, in English |
| `task.policy.doc` | `null` | example | `null` | The address of one team's rule document |
| `task.template.task` | `null` | example | `null` | A path inside one tracker's repository |
| `task.template.parent` | `null` | example | `null` | A path inside one tracker's repository |
| `task.context_rows` | `["Request source", "Initial request", "Background (AS-IS)", "Goal (TO-BE)", "Scope In", "Scope Out", "Undecided"]` | default | `["Request source and link", "Initial request", "Background and problem (AS-IS)", "Goal and measure (TO-BE)", "Scope In", "Scope Out", "Undecided"]` | The author's rows in English; they ask for the link with the source and the measure with the goal |
| `task.cell.max_chars` | `30` | default | `30` | The author's settings and the old default agree |
| `task.cell.owner_marker` | `"—"` | default | `"—"` | The author's settings and the old default agree |
| `task.cell.bullet` | `"·"` | default | `"·"` | The author's settings and the old default agree |
| `task.labels.assumption` | `"(assumed)"` | default | `"(assumed)"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.labels.tbd` | `"TBD"` | default | `"TBD"` | The author's settings and the old default agree |
| `task.properties.status_initial` | `null` | default | `"Backlog"` | The author starts a task in the backlog; a board that uses another word overrides it |
| `task.properties.priority` | `["low", "medium", "high", "critical"]` | default | `["low", "medium", "high", "critical"]` | The author's settings and the old default agree |
| `task.properties.projects` | `[]` | example | `null` | Product names |
| `task.properties.default_assignee` | `null` | null | `null` | Null in both; it is a person's account |
| `task.properties.progress` | `null` | null | `null` | Null in the old default and unset by the author; it is the name of a property in the person's own tracker |
| `task.properties.start` | `null` | null | `null` | Null in the old default and unset by the author; it is the name of a property in the person's own tracker |
| `task.properties.end` | `null` | null | `null` | Null in the old default and unset by the author; it is the name of a property in the person's own tracker |
| `task.properties.version` | `null` | null | `null` | Null in the old default and unset by the author; it is the name of a property in the person's own tracker |
| `task.properties.version_unset` | `null` | null | `null` | Null in the old default and unset by the author; it only means something once `task.properties.version` is named |
| `task.progress_source` | `"contract"` | default | `"contract"` | The author's settings and the old default agree |
| `task.required_fields` | `{}` | default | `{"always": ["project", "group", "priority", "assignee"]}` | The four fields the author asks of every task. The author's further entries are keyed by one board's column names and stay out |
| `task.status_map` | `{}` | default | `{}` | The author leaves the old default in place |
| `task.hierarchy.parent_kind` | `null` | default | `"Epic"` | The author groups tasks under an epic |
| `task.hierarchy.parent_title` | `null` | default | `"[EPIC] [{group}] {name}"` | The author's title form for a parent, as it is |
| `task.hierarchy.parent_required` | `true` | default | `true` | The author's settings and the old default agree |
| `task.hierarchy.milestone_on` | `"none"` | default | `"parent"` | The author puts the milestone on the parent; it does nothing until `task.hierarchy.milestone_projects` is filled |
| `task.hierarchy.milestone_format` | `null` | example | `null` | Milestone names keyed by product |
| `task.hierarchy.milestone_projects` | `[]` | example | `null` | Product names |
| `task.hierarchy.backlog_milestone` | `null` | example | `null` | Milestone names keyed by product |
| `task.field_owner` | `{"title": "record", "status": "mirror", "assignee": "record", "version": "mirror"}` | default | `{"title": "record", "status": "mirror", "assignee": "record", "version": "mirror"}` | The author leaves the old default in place |
| `task.label_map` | `{"project": {}, "priority": {}}` | example | `null` | A label map: product names against one tracker's labels |
| `task.assignee_map` | `{}` | example | `null` | People's accounts |
| `task.ticket.title` | `"[Task] [{group}] {name}"` | default | `"[Task] [{group}] {name}"` | The author's settings and the old default agree |
| `task.ticket.default_labels` | `[]` | example | `null` | A label that has to exist in one tracker already |
| `task.ticket.sections.project` | `"Project / version"` | default | `"Project / version"` | The author drops this section only because one tracker's template has none; the old heading stays |
| `task.ticket.sections.summary` | `"Summary"` | default | `"Description"` | The author's heading in English |
| `task.ticket.sections.done` | `"Definition of done"` | default | `"Definition of done"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.ticket.sections.links` | `"Spec and design"` | default | `"Notes"` | The author's heading in English |
| `task.ticket.sections.schedule` | `"Schedule"` | default | `"Schedule"` | The author's settings and the old default agree |
| `task.ticket.link_rows.spec` | `null` | null | `null` | Null in both; with the contract on the parent, the link is on the parent, and only a person who keeps it on the task needs a heading here |
| `task.ticket.link_rows.design` | `null` | null | `null` | Null in both; with the contract on the parent, the link is on the parent, and only a person who keeps it on the task needs a heading here |
| `task.ticket.link_rows.version` | `null` | null | `null` | Null in both; with the contract on the parent, the link is on the parent, and only a person who keeps it on the task needs a heading here |
| `task.ticket.link_rows.record` | `"Change summary"` | default | `"Change summary"` | The author drops the row because the ticket is the record; the shipped default keeps a record, so the ticket links to it |
| `task.ticket.done_defaults` | `[]` | default | `["The feature and policy entries it touches are updated", "The screens and their states are drawn in Figma", "The sections are handed over and the version is named", "The parent's spec and design section carries the links", "The parent's requirements, QA checklist and definition of done are filled in"]` | The author's five results of a planning task, in English |
| `task.contract.level` | `"task"` | default | `"parent"` | The author reviews a feature on the parent ticket. A skill still asks the person to write this one before it files anything |
| `task.contract.sections.requirements` | `null` | default | `"Requirements"` | The author's heading in English |
| `task.contract.sections.qa` | `"QA checklist"` | default | `"QA checklist"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.contract.sections.done` | `"Definition of done"` | default | `"Definition of done"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.contract.sections.open` | `null` | null | `null` | Null in the old default and unset by the author; it has to be a heading in the person's own ticket template |
| `task.contract.sections.links` | `null` | default | `"Spec and design"` | The author's heading in English |
| `task.contract.link_rows.spec` | `"Spec"` | default | `"Features and policies"` | The author's heading in English |
| `task.contract.link_rows.design` | `"Design"` | default | `"Design"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `task.contract.allow_tbd` | `false` | default | `false` | The author's settings and the old default agree |
| `task.contract.incomplete_note` | `null` | default | `"Not settled — the requirements, QA checklist and definition of done are filled in before work starts. Missing: {missing} (filed {date})"` | The author's note in English |
| `task.contract.incomplete_label` | `null` | null | `null` | Null in both; it has to be a label the person's tracker already has |
| `task.contract.design_match_line` | `null` | null | `null` | Null in both; the author writes what appears and in what order instead of one line saying it matches. A person who wants the line writes it |
| `task.contract.design_match_step` | `null` | null | `null` | Null in both; the author writes what appears and in what order instead of one line saying it matches. A person who wants the line writes it |
| `task.contract.design_match_max` | `null` | null | `null` | Null in both; the author writes what appears and in what order instead of one line saying it matches. A person who wants the line writes it |
| `task.contract.split_offer_at` | `null` | default | `4` | The author's limit on scenario groups before a split is offered |
| `task.mirror_extras` | `{}` | example | `null` | One board's number, owner and field names |
| `task.notion.body_template` | `null` | null | `null` | Null in the old default and unset by the author; it is a page id |
| `log.enabled` | `true` | default | `true` | The author leaves the old default in place |
| `log.out.dir` | `"./logs"` | default | `"./logs"` | The author leaves the old default in place |
| `log.out.front_matter` | `["date", "tasks_mine", "tasks_others", "meetings", "completed", "sources"]` | default | `["date", "tasks_mine", "tasks_others", "meetings", "completed", "sources"]` | The author leaves the old default in place |
| `log.me.tracker_user_id` | `null` | null | `null` | Null in the old default and unset by the author; it is a person's account |
| `log.people` | `{}` | null | `null` | Empty in the old default and unset by the author; it maps people's accounts to names. Null rather than an empty map, because the lookup accepts entries only under a null |
| `log.sections` | `["What I did", "Meetings", "My tasks", "Team tasks (reference)", "Decisions", "What others said", "Evidence", "Notes", "Follow-ups", "Tomorrow"]` | default | `["What I did", "Meetings", "My tasks", "Team tasks (reference)", "Decisions", "What others said", "Evidence", "Notes", "Follow-ups", "Tomorrow"]` | The author leaves the old default in place |
| `log.empty_line` | `"- Nothing of note"` | default | `"- Nothing of note"` | The author leaves the old default in place |
| `log.sources.calendar` | `null` | null | `null` | Null in the old default and unset by the author; it is a calendar or channel id |
| `log.sources.chat_channels` | `[]` | default | `[]` | The author leaves the old default in place |
| `log.sources.notes_channel` | `null` | null | `null` | Null in the old default and unset by the author; it is a calendar or channel id |
| `log.sources.notes_exclude_apps` | `[]` | default | `[]` | The author leaves the old default in place |
| `log.backfill.business_days` | `3` | default | `3` | The author leaves the old default in place |
| `log.review.out` | `"./highlights/{YYYY}.md"` | default | `"./highlights/{YYYY}.md"` | The author leaves the old default in place |
| `log.review.sections` | `["Projects", "Collaboration and mentoring", "Design and documentation", "What I learned", "Feedback received", "Company building"]` | default | `["Projects", "Collaboration and mentoring", "Design and documentation", "What I learned", "Feedback received", "Company building"]` | The author leaves the old default in place |
| `log.review.max_items` | `6` | default | `6` | The author leaves the old default in place |
| `log.review.sentence` | `"xyz"` | default | `"xyz"` | The author leaves the old default in place |
| `log.review.unknown_metric` | `"metric unconfirmed"` | default | `"metric unconfirmed"` | The author leaves the old default in place |
| `release.channel` | `null` | example | `null` | A channel id |
| `release.lead_time_hours` | `12` | default | `12` | The author leaves the old default in place |
| `release.quiet_hours` | `null` | default | `["21:00", "09:00"]` | The author's quiet hours; they describe a working day, not a product |
| `release.notes.target` | `"markdown"` | default | `"markdown"` | The author writes to a hosted tool, which needs a page first; local files run with no setup |
| `release.notes.dir` | `"./docs/release-notes"` | default | `"./docs/release-notes"` | The author leaves the old default in place |
| `release.notes.section` | `"Release notes"` | default | `"Release notes"` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `release.notes.voice` | `null` | default | `"friendly polite form, spoken to the people who run the product; present tense before the release, past tense after"` | The author's tone, described in English without the endings of one language |
| `release.actions` | `["Tell customers", "Know it", "None"]` | default | `["Tell customers", "Know it", "None"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `release.customers_operate` | `false` | default | `false` | The author has it on as a fact about one product's customers; off stays |
| `release.audience` | `[]` | example | `null` | The ids of one team's chat groups |
| `release.cc` | `[]` | example | `null` | The ids of one team's chat groups |
| `release.forbidden_terms` | `["API", "server", "database", "field", "modal", "epic", "QA", "ticket"]` | default | `["API", "DB", "QA", "server", "database", "field", "modal", "epic", "task", "ticket", "front-end", "프론트", "서버", "데이터베이스", "필드", "모달", "티켓"]` | The author's list and the old one together, in English and Korean |
| `release.capture.dir` | `"~/Downloads/release-notes"` | default | `"~/Downloads/release-notes"` | The author leaves the old default in place |
| `release.capture.seconds` | `[10, 17]` | default | `[10, 17]` | The author leaves the old default in place |
| `qa.baseline.design` | `"figma"` | default | `"figma"` | The author's settings and the old default agree |
| `qa.baseline.tasks.type` | `null` | null | `null` | Null in both; past decisions cannot be read until the person says where they are kept |
| `qa.baseline.tasks.ref` | `null` | null | `null` | Null in both; past decisions cannot be read until the person says where they are kept |
| `qa.severity` | `["Critical", "High", "Medium", "Low"]` | default | `["Critical", "High", "Medium", "Low"]` | Both old files say the same, and so do the author's settings in their own language |
| `qa.frequency` | `["Always", "Sometimes", "Once"]` | default | `["Always", "Sometimes", "Once"]` | Both old files say the same, and so do the author's settings in their own language |
| `qa.report_fields` | `["Severity", "Frequency", "Steps", "Expected", "Actual", "Evidence"]` | default | `["Severity", "Frequency", "Steps", "Expected", "Actual", "Evidence"]` | Same words in the author's own document language; the English ships, and a team writing in another language overrides it |
| `qa.report_dir` | `null` | null | `null` | Null in both old files and unset by the author; without a folder the run asks |
| `qa.environments` | `{}` | example | `null` | Addresses of one product's servers |
| `qa.allow_write` | `false` | default | `false` | The author leaves the old default in place |
| `qa.ready_stages` | `null` | example | `null` | Column names of one tracker's board; a wrong guess would leave every ticket out of the round |
| `qa.close.tick` | `false` | default | `false` | The author leaves the old default in place |
| `qa.close.signal` | `null` | null | `null` | Null in both; the mark is whatever the person's own tracker uses |
| `tools.figma_token_env` | `"FIGMA_TOKEN"` | default | `"FIGMA_TOKEN"` | The author's settings and the old default agree |
| `tools.frame_count_guard` | `20` | default | `20` | The author's settings and the old default agree |
| `tools.proto_output_dir` | `"."` | default | `"."` | The author's settings and the old default agree |
| `tools.proto_publish.repo` | `null` | null | `null` | Null in both; publishing needs the person's own repository and account |
| `tools.proto_publish.account` | `null` | null | `null` | Null in both; publishing needs the person's own repository and account |
| `tools.proto_publish.local` | `null` | null | `null` | Null in both; publishing needs the person's own repository and account |
| `tools.proto_publish.visibility` | `"private"` | default | `"private"` | The author leaves the old default in place |
| `tools.proto_publish.pages_url` | `null` | null | `null` | Null in both; publishing needs the person's own repository and account |
| `tools.proto_publish.landing` | `"index.html"` | default | `"index.html"` | The author leaves the old default in place |
| `guide_source.type` | `"none"` | default | `"none"` | The author's value names the tool one guide is kept in, and means nothing without that page; `none` stays |
| `guide_source.ref` | `null` | example | `null` | A document id |
| `lint.exceptions` | `[]` | default | `[]` | The author leaves the old default in place |
| `files` | `{}` | example | `null` | File keys, and under them document ids and node ids |
