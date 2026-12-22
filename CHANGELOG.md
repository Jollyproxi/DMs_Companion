# Changelog

All notable changes to `DMs_Companion` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to the versioning rules defined in [`VERSIONING.md`](VERSIONING.md).

## [Unreleased]

## [v0.2.3] - 2026-12-22

### Fixed

* Enforced the exact 18-key `engineOptions` whitelist expected by `extended-graph/main.js` across all four localised indexer scripts (`it`, `en-gb`, `fr`, `de`), preventing `.obsidian/graph.json` UI keys (`scale`, `close`, `collapse-*`) from leaking into states and adding `localBacklinks`, `localForelinks`, `localInterlinks`, and `localJumps`.
* Preserved the protected plugin system state `id: "default-vault"` (even when `replace_default_states: true` is active, unless overridden explicitly).
* Always emitted required state fields (`toggleTypes: {}`, `logicTypes: {}`, `collapsedLegendRows`, `enableLayers: false`, `currentLayerLevel: 0`) and fixed `collapsedLegendRows` detection to read from custom config, existing states, or active `additionalProperties`.
* Calibrated default island scale (`node_spacing: 250–320`), dynamic ring radii (`compute_ring_radius`), and hub-anchored repulsion (80 iterations) to prevent overlapping clusters at `nodeSizeMultiplier: 1.6–1.95`.
* Aligned `search` queries with `pinNodes` across universal pinned states (`focus-pg-costellazioni`, `focus-campagna-attiva`, `arcipelago-lore-istituzioni`, `focus-segreti-dm`, and equivalents).
* Removed duplicated `rules.get("area") or rules.get("area")` check in `sync_islands`.

### Added

* Added `include_types`, `exclude_types`, `islands[].fallback: true`, and automatic `path:"..."` `colorGroups` generation for custom island configs (`isole_custom.json` and equivalents), updated across all four reference docs.
* Added prefix matching on `--tag` in `search` and `filter`, non-meta-first `resolve_node` ordering (exact stem → exact title → partial), and UTF-8 `stdout`/`stderr` reconfiguration for Windows consoles.

## [v0.2.2] - 2026-12-22

### Fixed

* Aligned `build_state_obj` in all four localised indexer scripts (`it`, `en-gb`, `fr`, `de`) with the real `extended-graph/main.js` schema: removed top-level `graphOptions` and flattened `engineOptions` (no nested `engineOptions.graphOptions`).
* Added a non-destructive migration guard in `SKILL.md` across all four locales warning never to overwrite an already-customised world indexer script blindly.

### Added

* Enriched custom-islands JSON override support across all four locales: `replace_default_states`, per-state `engineOptions` and `collapsedLegendRows`, per-island `node_spacing` (e.g. `260–420`), and explicit `color_query` with automatic fallback rules.

## [v0.2.1] - 2026-12-22

### Added

* Added the 16th modular skill across all four locales (`indice-vault` / `vault-index` / `index-coffre` / `vault-index`) with a zero-dependency Python 3 + SQLite FTS5 + Graph indexer (`scripts/indice_vault.py`, `scripts/vault_index.py`, `scripts/index_coffre.py`), automatic freshness checks (`open_db`), accent-insensitive BM25 section search (`#Lstart-Lend`), structural filters (`gaps`, `unvalidated`, `modified-post-audit`, `solo-master`/`gm-only`), graph navigation (`neighbors`, `path`, `hubs`), and optional `uv`/`venv` tooling guidance.
* Added **Extended Graph** (`extended-graph`) integration across all four locales: clean "zero rainbow edges" feature flags, legend property filters, geometric shapes by `type`, optional YAML `title:`/`titolo:`/`titre:`/`titel:` property for readable entity `README.md` nodes, pinned island-state physics (`pinNodes`) with deterministic golden-angle spiral + hub-clearance layout, 10 universal data-driven states, and optional custom-islands JSON override (`isole_custom.json` / `custom_islands.json` / `iles_custom.json` / `benutzerdefinierte_inseln.json`).
* Added tested native Graph View (`.obsidian/graph.json`) free-physics presets, ready-made subgraph queries and `.obsidian/bookmarks.json` guidance, plus **Omnisearch**, **Iconize**, and **Hide Folders** refinements.
* Added independent **Question 11** (`local_index` / `indice_locale` / `index_local` / `lokaler_index`) and **Level 1 + 2 + Extended Graph** option in Question 10 of `init-world` / `init-mondo` / `init-monde` / `welt-initialisieren`, plus updates to the "Obsidianising an Existing World" sub-flow.

### Changed

* Added mandatory **Index-First** rules to `AGENTS.md` across all four locales (synchronised across all 20 standalone agent files), excluded local index folders and `.venv/` from canon scans, and added concise *Index-First* and Extended Graph hooks to validation, review-status, knowledge, authoring, linking, tagging, bible/JSON-sync, glossary, and audit skills.
* Updated [`README.md`](README.md), [`USAGE.md`](USAGE.md), [`OBSIDIAN-GUIDE.md`](OBSIDIAN-GUIDE.md), and all localised usage and Obsidian guides to reflect **16 modular skills**, the local SQLite FTS5 + Graph index, and Extended Graph.

## [v0.2.0] - 2026-12-22

### Added

* Added Level 1 (*Obsidian-Ready*) and Level 2 (*Obsidian-Enhanced*) integration across all four locales (`it`, `en-gb`, `fr`, `de`): `references/obsidian-vault.md` templates and interactive Obsidian setup option (question 10) in `init-mondo` / `init-world` / `init-monde` / `welt-initialisieren`.
* Added consumer-friendly, zero-Git Obsidian user guides ([`OBSIDIAN-GUIDE.md`](OBSIDIAN-GUIDE.md), [`GUIDA-OBSIDIAN.md`](locales/it/GUIDA-OBSIDIAN.md), [`OBSIDIAN-GUIDE.md`](locales/en-gb/OBSIDIAN-GUIDE.md), [`GUIDE-OBSIDIAN.md`](locales/fr/GUIDE-OBSIDIAN.md), [`OBSIDIAN-ANLEITUNG.md`](locales/de/OBSIDIAN-ANLEITUNG.md)) cross-linked from [`README.md`](README.md) and all usage guides.
* Added universal Obsidian compatibility rules in `AGENTS.md` (synchronised across all 20 standalone agent files), plus `.obsidian/` exclusions and optional `[[wikilink]]`/YAML-badge consistency checks in structure-validation and review-status skills.
* Added the 15th modular skill across all four locales (`gestisci-tag` / `manage-tags` / `gerer-tags` / `tags-verwalten` with `references/graph-groups.md`) for YAML-only hierarchical tags, canonical `TAG_REGISTRY.md` / `REGISTRO_TAG.md`, and safe `.obsidian/graph.json` `colorGroups` syncing.
* Added the "Obsidianising an Existing World" sub-flow in `init-mondo` / `init-world` / `init-monde` / `welt-initialisieren` and expanded `references/obsidian-vault.md` with safe `app.json` merge, `.gitignore` pattern, non-destructive YAML/callout migration without advancing `Modified`, Obsidian Bases & Dataview dashboard templates, anti-conflict plugin notes, and AI-in-Obsidian TOS guidance.
* Added direct Obsidian **Markwhen** plugin support (`timeline.center` / `timeline.ranges` YAML header guidance) in `timeline-markwhen` across all four locales.

### Changed

* Extended Obsidian Level 2 compatibility (quoted YAML frontmatter dates synced with primary `🛡️` header badges, collapsible `> [!warning]- DM Secret` callouts with mandatory blank line after badges, `campaign-knowledge` label preservation, `README.md` casing, and `.obsidian/` / `*.canvas` / Excalidraw exclusions) across content-authoring, audit, validation, linking, review-status, and bible/JSON-sync skills, `AGENTS.md`, all 20 standalone agent files, and all usage/Obsidian guides.
* Updated [`scripts/build_packages.py`](scripts/build_packages.py) to package multiple root guide files (Usage Guide + Obsidian Guide) into `docs/DMs_Companion/` for all 28 release ZIPs.

## [v0.1.1] - 2026-12-01

### Added

* Added [`VERSIONING.md`](VERSIONING.md) and [`CHANGELOG.md`](CHANGELOG.md) documenting the `vM.m.f` versioning policy, release promotion workflow, and change history.

### Changed

* Assigned repository-wide code ownership via `.github/CODEOWNERS` (#12).

## [v0.1.0] - 2026-11-24

### Added

* Initial multi-language `DMs_Companion` toolkit (`it`, `en-gb`, `fr`, `de`) built on the Ten-Tome World Architecture and notarial-fidelity principles, with automated orphan language-branch synchronisation ([`.github/workflows/sync-language-branches.yml`](.github/workflows/sync-language-branches.yml)).
* 14 modular Agent Skills across all four locales: world initialisation, structure validation, mandatory proper-name linking, session minutes with NotebookLM/LLM structured transcription prompt, pre-transcription spelling-only glossary, PC/NPC character dossiers, unique magic items, step-by-step and full-file lore audits, review status dashboard, setting bible & JSON structure synchronisation, customs/festivals/events, Markwhen graphical timelines, and campaign knowledge & rumour register (#3, #5).
* Standalone Campaign Archivist agent definitions generated and verified via [`scripts/sync_agents.py`](scripts/sync_agents.py) across VS Code Copilot, Google Antigravity, OpenAI Codex, Claude Code, Cursor, OpenCode, and Gemini CLI.
* Localised usage guides ([`USAGE.md`](locales/en-gb/USAGE.md), [`GUIDA-UTILIZZO.md`](locales/it/GUIDA-UTILIZZO.md), [`GUIDE-UTILISATION.md`](locales/fr/GUIDE-UTILISATION.md), [`NUTZUNGSANLEITUNG.md`](locales/de/NUTZUNGSANLEITUNG.md)), [`CONTRIBUTING.md`](CONTRIBUTING.md), and CC BY-NC-SA 4.0 [`LICENSE`](LICENSE).
* Automated release packaging workflow ([`.github/workflows/release-packages.yml`](.github/workflows/release-packages.yml) and [`scripts/build_packages.py`](scripts/build_packages.py)) building 28 per-language, per-harness ZIP archives and publishing versioned GitHub Releases from the `release` branch using [`VERSION`](VERSION) (#8, #10).

### Changed

* Generalised NPC archive conventions and character organisation across locales.
* Standardised structured multi-choice question tools across VS Code Copilot, Claude Code, Google Antigravity, and OpenAI Codex with plain-chat fallbacks.
* Parameterised installation instructions by language and documented `main` → `release` pull request promotion (#8).

### Fixed

* Removed unsupported `call_mcp_tool` references from standalone agent definitions across locales.
* Fixed installation examples, multi-choice Codex prompts, version synchronisation, and minor typos across locales.

[Unreleased]: https://github.com/Jollyproxi/DMs_Companion/compare/v0.2.3...HEAD
[v0.2.3]: https://github.com/Jollyproxi/DMs_Companion/compare/v0.2.2...v0.2.3
[v0.2.2]: https://github.com/Jollyproxi/DMs_Companion/compare/v0.2.1...v0.2.2
[v0.2.1]: https://github.com/Jollyproxi/DMs_Companion/compare/v0.2.0...v0.2.1
[v0.2.0]: https://github.com/Jollyproxi/DMs_Companion/compare/v0.1.1...v0.2.0
[v0.1.1]: https://github.com/Jollyproxi/DMs_Companion/compare/v0.1.0...v0.1.1
[v0.1.0]: https://github.com/Jollyproxi/DMs_Companion/releases/tag/v0.1.0
