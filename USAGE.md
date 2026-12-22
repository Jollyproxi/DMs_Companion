# Campaign Archivist — Usage Guide (British English)

Everything you need to put the **Campaign Archivist** to work at your table: installation, first steps, a complete reference of all **15 skills**, typical workflows, troubleshooting, and FAQ.

* Localised copies of this guide: [Italiano](https://github.com/Jollyproxi/DMs_Companion/blob/main/locales/it/GUIDA-UTILIZZO.md) · [Français](https://github.com/Jollyproxi/DMs_Companion/blob/main/locales/fr/GUIDE-UTILISATION.md) · [Deutsch](https://github.com/Jollyproxi/DMs_Companion/blob/main/locales/de/NUTZUNGSANLEITUNG.md) — see also the project-level [USAGE.md](https://github.com/Jollyproxi/DMs_Companion/blob/main/USAGE.md) on the `main` branch.
* Using **Obsidian**? See [OBSIDIAN-GUIDE.md](OBSIDIAN-GUIDE.md) for the zero-Git dual-app setup, Level 1 Vault config, and Level 2 YAML/callout/dashboard features.

---

## 1. Installation

**Prerequisites**: an AI coding assistant (see the harness table below) and, recommended but not required, a Git repository for your campaign/world.

### Option 1 — Copy this branch into your campaign (recommended)

```bash
dms_lang=en-gb  # Language: it | en-gb | fr | de
```

You are reading the `en-gb` package (either cloned with `git clone --depth 1 -b "$dms_lang" https://github.com/Jollyproxi/DMs_Companion.git` or downloaded as ZIP). Copy its contents into the root of **your own campaign repository** (or into your user-level AI config directory to make the toolkit available in every project):

* `AGENTS.md`, `CLAUDE.md`
* `.github/agents/`
* `.agents/skills/`
* `USAGE.md` (this guide)

### Option 2 — Install skills via Agent Skills CLI (`npx skills`)

```bash
# All skills from this language branch
npx skills add "https://github.com/Jollyproxi/DMs_Companion/tree/$dms_lang"

# Or straight from the locale folder on main
npx skills add "https://github.com/Jollyproxi/DMs_Companion/tree/main/locales/$dms_lang/.agents/skills"
```

*(Remember to also copy `AGENTS.md` and/or `.github/agents/*.agent.md` if you want the full Archivist persona and workflow orchestration.)*

### What the Installed Files Do

| File / Folder | Purpose |
| :--- | :--- |
| `AGENTS.md` | Universal rules and workflows, read by every harness. |
| `CLAUDE.md` | Claude Code entry point. |
| `.github/agents/campaign-archivist.agent.md` | The *Campaign Archivist* persona (agent picker entry in VS Code). |
| `.agents/agents/campaign-archivist.md` | The same persona in Antigravity format: primary agent and subagent, with native structured questions. |
| `.agents/skills/<skill>/SKILL.md` | The 15 modular skills (plus `references/` templates). |
| `USAGE.md` | This guide. |
| `OBSIDIAN-GUIDE.md` | Using an Obsidian Vault alongside the Campaign Archivist (Levels 1 & 2). |

### Harness Notes

| Harness | What Happens |
| :--- | :--- |
| **VS Code / GitHub Copilot** | The *Campaign Archivist* appears in the chat agent picker; skills are available as `/slash` commands; follow-up questions come as structured prompts (`vscode_askQuestions`). |
| **Antigravity (App, IDE, CLI)** | The agent is discovered from `.agents/agents/` and the 15 skills from `.agents/skills/`, with no copies needed. Follow-up questions use the native `ask_question` tool, giving the same button-and-checkbox behaviour as VS Code. |
| **Claude Code** | `CLAUDE.md` is auto-loaded. If skills are not detected, copy or symlink `.agents/skills/*` into `.claude/skills/`. |
| **OpenAI Codex CLI / Cursor / OpenCode / Gemini CLI** | `AGENTS.md` and `.agents/skills/` are auto-discovered; just ask in natural language. |
| **Optional extras** | Graphify MCP (cross-link graphing) and the Markwhen CLI/extension (`@markwhen/mw`) for timeline rendering. Everything works without them. |
| **Obsidian Vault** | Point Obsidian and your AI assistant at the **same folder** ([OBSIDIAN-GUIDE.md](OBSIDIAN-GUIDE.md)). `init-world` supports Level 1 (`.obsidian/app.json` with relative Markdown links and ignore filters) and Level 2 (synced YAML Properties, collapsible DM-secret callouts, starter dashboard). |

---

## 2. First Five Minutes

1. **Open your campaign repository** in your AI assistant.
2. **Select the *Campaign Archivist*** in the agent picker (VS Code) or mention it in chat (other harnesses).
3. **Tell it where you are**:
   * *New world* → `/init-world` and answer the guided interview: it generates the ten-tome folder tree, the root index, and the master-file seeds.
   * *Existing world* → `/validate-structure` first. The Archivist adapts to the folders you already have, including legacy names (`06_location/`, `07_factions/`, `08_oggetti magici peculiari/`, `cornici/`, …).
4. **Sanity-check the result**: the master files (`SETTING_BIBLE.md`, `REVIEW_STATUS.md`, `setting_structure.json`) live at the world root; the lore lives inside the ten tomes.
5. **Try one real task**: paste last session's rough notes and let the Archivist draft the minutes.

---

## 3. How the Toolkit Thinks

### The Golden Rule: Notarial Fidelity (Zero Hallucinations)

The Archivist organises **only** what you provide or have already canonised. It never invents characters, places, dates, plot twists, or numbers.

* **Missing information** → it asks you directly (interactive mode) or inserts a clearly visible placeholder `[TO_BE_DEFINED_BY_DM: description of missing detail]` that you can search for later.
* **Creativity on demand only** → it brainstorms (names, options, ideas) **only** when you explicitly ask (e.g. *"Give me 3 options for…"*, *"Invent a coherent name"*).

### The Ten-Tome Architecture

| Tome | Contents |
| :--- | :--- |
| `01_cosmology/` | Planes, celestial mechanics, flow of magic, cosmic ethics (optional `<planes>/`, `<pantheon>/`). |
| `02_geography/` | Cartography, territories, subterranean regions, regional dossiers (`regions/` or custom name, e.g. `provinces/`, `realms/`). |
| `03_society_and_politics/` | Civil order, economy, social classes, public order; optional `peoples/` (or custom name) and `customs_festivals_and_events/` (`customs/`, `festivals_and_occurrences/`, `events/`). |
| `04_law_and_statutes/` | 10 legal branches (`01_legal_order_and_sources/` … `10_law_of_war_and_adventurers/`), plus any extra branches `11_+` or jurisdictions. |
| `05_characters/` | Modular PC dossiers (`<Player_Characters>/<Campaign_or_Party>/<PC_Name>/`, default `Player_Characters/<Campaign>/`) and NPC sheets |
| `06_locations/` | Adventure hubs, cities, strongholds, area hazards (optional `<location_groups>/`). |
| `07_factions/` | Noble houses, covens, guilds, orders, power hierarchies (optional `<faction_groups>/`). |
| `<08_unique_magic_items>/` | Unique artefacts, relics, legal registers, properties (customisable tome name and optional `<categories>/`). |
| `09_chronicles/` | Campaign hub: summary table + progressive session minutes (`<campaigns>/<name>/<sessions>/`, default `campaigns/` and `sessions/`). |
| `10_timeline/` | Cross-cutting chronology: `historical_chronology/`, `occurrence_register/`, `markwhen/` (`general_timeline.mw`, `epochs/`, `campaigns/`), `calendar/`, `exports/`. |

Follow the project’s NPC archive convention. Read the project instructions and the character volume index. For existing projects without an explicit rule, follow the established layout and indexes and flag conflicts or ambiguities to the GM. Look up the existing sheet through indexes, files and any aliases. Keep one canonical file per identity and link to it from campaigns, factions and other locations. For geographical or narrative levels, use the documented stable connection and record its basis. First encounter (location and session record) and current whereabouts are separate fields.

### Verification Badges

Every validated section carries a standard badge:

```markdown
> 🛡️ *Verified: YYYY-MM-DD | Modified: YYYY-MM-DD*
```

* **New text** → `Verified: UNVERIFIED | Modified: [TODAY]` until you review it.
* **Post-session edits** touch only `Modified`: when it is newer than `Verified`, the section needs re-review.
* **During an audit** both dates are aligned to today.

---

## 4. Skill Reference

Invoke skills with their slash command where available (VS Code, Claude Code), or simply mention the skill name in chat — the Archivist routes the request for you.

| # | Skill | What It Is For |
| :-: | :--- | :--- |
| 1 | `init-world` | Guided setup and scaffolding of a new world. |
| 2 | `validate-structure` | Structural health check of the archive. |
| 3 | `session-minutes` | Post-session minutes from rough notes, interview, or NotebookLM/LLM transcript. |
| 4 | `character-dossier` | 6-module PC dossiers and NPC sheets. |
| 5 | `magic-item` | 4-section magic item records. |
| 6 | `step-by-step-audit` | Interactive fact-check, claim by claim. |
| 7 | `full-file-audit` | Audit of an entire file or folder. |
| 8 | `review-status` | Review dashboard built from the `🛡️` badges. |
| 9 | `sync-bible-structure` | Master Setting Bible + machine-readable JSON. |
| 10 | `custom-festival-event` | Customs, festivals/occurrences, one-off events. |
| 11 | `timeline-markwhen` | Graphical Markwhen timelines (`.mw`). |
| 12 | `link-proper-names` | Proper names always linked to canonical sheets. |
| 13 | `transcription-glossary` | Spelling-only proper-name glossary for NotebookLM/LLM session transcription. |
| 14 | `campaign-knowledge` | Consult, validate and update who knows a campaign fact in-world. |
| 15 | `manage-tags` | Hierarchical YAML tags, `TAG_REGISTRY.md`, and Obsidian Graph View `colorGroups`. |

### 4.1 `init-world` — World Scaffolding

* **When**: you start a brand-new world or campaign repository.
* **How**: `/init-world` — *“Start the interview to configure and generate the world directory tree.”*
* **Result**: the ten-tome folder tree with `README.md` indexes, the master-file seeds (`SETTING_BIBLE.md`, `setting_structure.json`, …), and the world premise recorded.

### 4.2 `validate-structure` — Structural Diagnostics

* **When**: before/after big reorganisations, or whenever something looks misplaced.
* **How**: `/validate-structure` — *“Run the archive structural compliance check.”*
* **Result**: a report of missing folders, absent `README.md` indexes, broken Markdown links, and stray `.md` files that belong inside one of the ten tomes.

### 4.3 `session-minutes` — Chronicles & Session Minutes

* **When**: right after a game session.
* **How**: paste your rough notes, write *“start interview”* (`/session-minutes`) to be guided question by question, or extract a notarial report from session audio/transcript first using the [NotebookLM / LLM transcription prompt](.agents/skills/session-minutes/references/session-transcription-prompt.md) and pass it into Channel C.
* **Result**: a formal minute file in `09_chronicles/campaigns/<name>/sessions/NN_title.md` — notarial synopsis, Mermaid diagram of the PC hooks, salient phases, optional mechanics register — plus the updated campaign summary table.

### 4.4 `character-dossier` — PC Dossiers & NPC Sheets

* **When**: a new player character joins, an NPC is fleshed out, or a dossier module needs updating.
* **How**: `/character-dossier` — *“Specify type (PC or NPC), character name, and operation (create, update module, sheet).”*
* **Result**: a 6-module PC dossier (`01_profile_and_traits`, `02_integrated_backstory`, `03_relationships_and_dynamics`, `04_equipment_and_abilities`, `05_rumours_and_beliefs`, `06_dm_hooks_and_secrets`) under `05_characters/Player_Characters/<Campaign>/<PC_Name>/`, or an NPC sheet filed according to the project convention, both registered in the indexes.

### 4.5 `magic-item` — Unique Magic Items

* **When**: a unique artefact, relic, or arcane focus enters the canon.
* **How**: `/magic-item` — *“Name of the magic item and details to record or update.”*
* **Result**: a 4-section record in `08_unique_magic_items/`: technical sheet, manufacture, mechanics, and legal status.

### 4.6 `step-by-step-audit` — Atomic Fact-Checking

* **When**: you want to verify lore claim by claim with the assistant asking you each point.
* **How**: `/step-by-step-audit` — *“Specify the file or topic to review and granularity (atomic or section).”*
* **Result**: an interactive review with no invented corrections; verified sections get their badge updated.

### 4.7 `full-file-audit` — Whole-File Audit

* **When**: an entire document or folder needs organic review.
* **How**: `/full-file-audit` — *“Path of the file or folder to verify (e.g. `05_characters/` or a single `.md`).”*
* **Result**: a structured audit of the whole target, inconsistencies flagged, fixes proposed for your approval.

### 4.8 `review-status` — Review Dashboard

* **When**: you want an overview of what is verified and what is stale.
* **How**: `/review-status` — *“Generate or update the workspace review status dashboard.”*
* **Result**: `REVIEW_STATUS.md` at the world root, with per-file percentages and modified-after-audit paragraphs flagged.

### 4.9 `sync-bible-structure` — Master Canon Synchronisation

* **When**: after canon changes, or when you want a single narrative master document / a machine-readable map.
* **How**: `/sync-bible-structure` with an operation — `generate-Bible`, `generate-structure-json`, `update-Bible`, or `update-structure-json`.
* **Result**: `SETTING_BIBLE.md` (monolithic narrative compilation of the ten tomes) and `setting_structure.json` (hierarchical taxonomy with metadata).

### 4.10 `custom-festival-event` — Customs, Festivals & Events

* **When**: a session introduces a custom, a recurring festival/occurrence, or a one-off event (revolt, cataclysm, historical upheaval).
* **How**: `/custom-festival-event` — *“Specify type and entry (e.g. 'custom: farewell ceremony', 'festival: solstice feast', 'event: siege of the citadel').”*
* **Result**: a typological sheet in `03_society_and_politics/customs_festivals_and_events/`, aligned with `10_timeline/` (chronology and occurrence register).

### 4.11 `timeline-markwhen` — Graphical Timelines

* **When**: you want to create, update, validate, or render the Markwhen timeline sources.
* **How**: `/timeline-markwhen` with an operation — `create-mw`, `update-mw`, `validate-mw`, or `export-mw` (e.g. *“create-mw epoch: First Age”*, *“update-mw campaign: Chronicles of the North”*).
* **Result**: `.mw` sources under `10_timeline/markwhen/` (`general_timeline.mw`, `epochs/`, `campaigns/`) kept in sync with chronology, occurrence register, and minutes; rendered exports in `10_timeline/exports/`.

### 4.12 `link-proper-names` — Linked Proper Names

* **When**: you want to check or restore the rule that every proper name is a link to the entity's canonical `.md` file.
* **How**: `/link-proper-names` — *“Path of the file or folder to scan (or 'entire archive').”*
* **Result**: a table of unlinked names with proposed/applied link conversion, plus reporting of entities lacking a sheet.

### 4.13 `transcription-glossary` — Transcription Proper-Name Glossary

* **When**: before running session audio or raw transcripts through NotebookLM/LLM with the [transcription prompt](.agents/skills/session-minutes/references/session-transcription-prompt.md), to cut down `[?]` spelling uncertainty flags.
* **How**: `/transcription-glossary` — *“Specify campaign/session (e.g. 'campaign: Chronicles of the North'), folder/area or 'full archive', any extra spoken names, and whether to also save a .txt file.”*
* **Result**: a compact, copy-paste-ready plain-text spelling list (zero lore facts or spoilers, optionally saved as `.txt` inside the campaign folder) to upload as a helper source.

### 4.14 `campaign-knowledge` — In-world knowledge

Use `/campaign-knowledge` where slash commands are available, or name the skill in chat. Specify the fact, PC, party or sheet.

- **Consultation** — ask ‘Who knows this fact?’ or ‘What does this PC or party know?’.
- **Validation** — ask ‘Check the labels on this sheet’ to get a report of any issues.
- **Update** — ask ‘Record that this PC also learnt the fact’ to update the knowledge line on its canonical sheet.

Place each knowledge line below the individual fact. Common knowledge is implicit. These examples show labels for three different facts.

```markdown
> **Knowledge:** GM only
> **Knowledge:** Party — [Party name](party.md) | PCs — [PC name](pc.md)
> **Knowledge:** Common knowledge except — [PC name](pc.md)
```

For the complete format, see [`campaign-knowledge`](.agents/skills/campaign-knowledge/SKILL.md).

[Gossip and rumours](.agents/skills/campaign-knowledge/references/gossip_and_rumours.md) — Keep accounts in tome 03 separate from facts during lookup, session reporting and synchronisation of the Bible, JSON and timeline.

### 4.15 `manage-tags` — Obsidian Tags & Graph View Groups

* **When**: you want to cluster Obsidian Graph View nodes by type (`type/`, `status/`) or around key NPCs, PCs, factions, locations, plots, or arcs (`npc/<slug>`, `pc/<slug>`, `plot/<slug>`, etc.), maintain a canonical tag registry, or keep `.obsidian/graph.json` colour groups tidy.
* **How**: `/manage-tags` — specify an operation (`init-tags`, `assign-tags`, `register-tag`, `rename-tag`, `sync-graph`, `audit-tags`) and a target file, folder, or the whole Vault.
* **Output**: YAML-only `tags:` updates (always confirmed by the GM), the root `TAG_REGISTRY.md` taxonomy, and safely merged `colorGroups` in `.obsidian/graph.json` with pillar tags ordered above generic structural tags.

---

## 5. Typical Workflows

### A. Setting Up a New World

`init-world` (guided interview) → `validate-structure` (sanity check) → add your first lore sheets → `sync-bible-structure` (`generate-Bible`, `generate-structure-json`) whenever you want the master documents.

### B. After a Game Session (the Core Loop)

0. *(Optional, if you record sessions)* Generate the spelling-only proper-name list with `transcription-glossary` if useful, then run the audio or transcript through NotebookLM/LLM using the [transcription prompt](.agents/skills/session-minutes/references/session-transcription-prompt.md) to produce a notarial source report.
1. `session-minutes` — paste the notes, the NotebookLM report (Channel C), or write “start interview”; the minute is saved and the campaign index updated.
2. The Archivist lists every impacted file and drafts the cross-updates (dossiers, NPC sheets, indexes): approve them one by one.
3. New custom/festival/event mentioned? → `custom-festival-event` proposes the sheet; recurrences of known events are registered in `10_timeline/`.
4. `timeline-markwhen` (`update-mw`, or `create-mw` for new campaigns/epochs) keeps the `.mw` sources in sync.
5. If the session changed canonical lore → `sync-bible-structure` (`update-Bible`, `update-structure-json`).
6. The badges already show what changed (`Modified` > `Verified`): your next review starts from there.

### C. Adding Content Between Sessions

PC/NPC → `character-dossier` · Artefact → `magic-item` · Custom/festival/event → `custom-festival-event` · Big reshuffle → `validate-structure`.

### D. A Review / Audit Pass

`review-status` (see what is stale) → `step-by-step-audit` or `full-file-audit` on the targets → `review-status` again to refresh the dashboard.

---

## 6. Troubleshooting

* **The agent or skills don't show up in VS Code** — the files must sit at the **workspace root**: `.github/agents/` and `.agents/skills/`. Reload the window and reopen the agent picker.
* **Claude Code doesn't detect the skills** — copy or symlink `.agents/skills/*` into `.claude/skills/`.
* **No structured question dialog appears** — that is expected outside VS Code: the Archivist falls back to plain chat and asks the same questions as text.
* **`export-mw` can't render** — install the Markwhen CLI (`npx @markwhen/mw`) or use the Markwhen VS Code extension / `markwhen.com`; exports are optional and never block the `.mw` sources.
* **The assistant invented lore** — that violates the golden rule: point it back to `AGENTS.md`, delete the invented text, and run a `step-by-step-audit` on the affected section.
* **Placeholders are piling up** — search for `[TO_BE_DEFINED_BY_DM:` and resolve them during an audit, or ask the Archivist to list them all.
* **Legacy folder names** (`06_location/`, `07_factions/`, …) — no problem: the Archivist adapts to what exists. Only the ten-tome *roles* are fixed, not the spellings.

---

## 7. FAQ

* **Do I need all 15 skills?** No. Install them all (they are self-contained) and use only what you need.
* **Can I run several campaigns in one world?** Yes — `09_chronicles/campaigns/<name>/` keeps each campaign's minutes separate; shared lore lives in the other tomes.
* **Can I use it for paid campaigns, streams, or actual plays?** Yes. The non-commercial clause applies to selling the toolkit itself, never to the games you run with it.
* **Can I repackage or sell the skills?** No — CC BY-NC-SA 4.0 (see `LICENSE` on the `main` branch).
* **How do I update to a new release?** Re-clone (or `git pull`) this branch and re-copy the files; merge any local customisation of `AGENTS.md` back in.
* **Where do I report bugs or harness findings?** GitHub Issues — see `CONTRIBUTING.md` on the `main` branch.

---

*DMs_Companion is free to use and share under CC BY-NC-SA 4.0. If it saves you prep time, you can support the project via [GitHub Sponsors](https://github.com/sponsors/Jollyproxi) or [Buy Me a Coffee](https://buymeacoffee.com/jollyproxi) — entirely optional.*
