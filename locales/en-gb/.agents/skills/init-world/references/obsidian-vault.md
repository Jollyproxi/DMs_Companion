# Obsidian Vault Integration (`init-world`)

Complete operational reference for configuring a `DMs_Companion` world folder as an **Obsidian Vault** (Level 1 *Obsidian-Ready* and Level 2 *Obsidian-Enhanced*) for both new worlds and **already-populated archives**, keeping full opt-in backwards compatibility for non-Obsidian worlds, GitHub compatibility, and Notarial Fidelity (Zero Hallucinations).

---

## 1. Sub-flow: Obsidianising an Existing Archive

Before creating or editing files in an already-populated repository, run a short **interview with the GM** (using the environment's structured question tool when available, otherwise in chat):

1. **Desired level**: **Level 1 only** (*Obsidian-Ready*) vs **Level 1 + 2** (*Obsidian-Enhanced*).
2. **Retroactive strategy (Level 2 only)**:
   - **Full retroactive migration** (YAML frontmatter + collapsible DM callouts across canonical files).
   - **Retroactive YAML frontmatter only** (DM callouts progressive only).
   - **Progressive only** (leave existing files untouched; apply to new sheets and revisions).
3. **Support/generated folders to exclude**: beyond the standard AI folders, ask which repository-specific folders (e.g. audio, generated files, backups, scripts, Excalidraw) belong in `userIgnoreFilters` in `.obsidian/app.json`, and whether to keep them visible in the File Explorer (excluded only from Search/Graph) or hide them there too (via the *Hide Folders* plugin).
4. **Engine for `OBSIDIAN_DASHBOARD.md`**: **Obsidian Bases** (native, zero plugins, inline editing), **Dataview** (community plugin, read/consult focus with `dataviewjs` and `TASK`), or **both**.
5. **`.gitignore` & local parsers**: ask whether to update `.gitignore` and whether the repository uses local Markdown/WebApp parsers (remind to strip YAML frontmatter before Markdown → HTML rendering).

### Safe `.obsidian/app.json` Handling
- **If `.obsidian/app.json` does NOT exist**: create it with:

```json
{
  "useMarkdownLinks": true,
  "newLinkFormat": "relative",
  "userIgnoreFilters": [
    ".agents/",
    ".github/",
    ".claude/",
    ".codex/",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "docs/DMs_Companion/"
  ]
}
```

- **If it exists as an empty object `{}`** (common when the GM opens the folder in Obsidian before running this workflow): flag it and populate the keys above after confirmation.
- **If it already contains custom keys**: **never overwrite it**. Show or non-destructively merge only the missing recommended keys.
- **Recurring subfolders at any depth**: besides explicit paths, Obsidian supports regex entries in `userIgnoreFilters`, e.g. `"/(^|\\/)<folder>(\\/|$)/"` (for generated or audio subfolders).

### Recommended `.gitignore` Pattern

```gitignore
# Obsidian (version only app.json and graph.json; ignore plugins, cache and local UI state)
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json

# Optional local SQLite FTS5 index (rebuildable cache) and optional Python venv
index_tools/*.db
index_tools/*.db.tmp
index_tools/__pycache__/
.venv/
```

### Automatic Final Verification Checklist
After migration, verify and report to the GM:
1. Valid YAML frontmatter parsing on all generated/updated files.
2. 1:1 sync between YAML `verified`/`modified` and the primary header `> 🛡️` badge.
3. `0` `[[wikilinks]]` in canon files.
4. `0` newly broken Markdown links.
5. Intact `campaign-knowledge` labels (none altered or invented).
6. Zero accidental merge between `> 🛡️` badges and `> [!warning]- DM Secret` callouts.

---

## 2. Rigorous Level 2 YAML Frontmatter Standard

When the GM enables **Level 1 + 2**, record that choice in the world's root `README.md` (e.g. `Obsidian Mode: Level 1 + 2 (YAML Frontmatter, DM Callouts, Dashboard)`).

### Core Rules
1. **Dates always as quoted YAML strings**:
   - `verified: "YYYY-MM-DD"` or `"UNVALIDATED"`
   - `modified: "YYYY-MM-DD"` or `""`
   - Prevents type mismatches in Obsidian Properties and guarantees reliable sorting and comparisons in both Bases and Dataview.
2. **Preserve audit state during structural migrations**: adding YAML frontmatter or wrapping existing DM blocks in callouts **without editing lore** MUST **NOT** advance `Modified` (avoiding invalidating `🟢 Verified` sheets).
3. **Existing files without a `🛡️` badge**: set `verified: "UNVALIDATED"` and `modified: ""` without inventing dates or injecting fake `🛡️` badges that would skew `REVIEW_STATUS.md`.
4. **Multi-badge files (header + sections)**: align frontmatter to the file's **primary header badge**.
5. **Linked Proper Names exception**: values inside YAML frontmatter (`--- ... ---`) are exempt from the Markdown link rule (never put Markdown links inside YAML).

### Canonical Uniform Schema
- **Mandatory base fields on all canonical files**: `type`, `tome` (`"root"` or the tome folder name, e.g. `"05_characters"`), `verified`, `modified`, `tags`.
- **Controlled `type` vocabulary** (strictly the ten standard tomes):
  `index`, `bible`, `dashboard`, `cosmology`, `geography`, `region`, `society`, `rumour`, `custom`, `festival`, `event`, `law`, `pc`, `pc_module`, `pc_original`, `npc`, `location`, `faction`, `item`, `campaign`, `session`, `calendar`, `chronology`.
- **Optional recommended fields**:
  - `title: "<Entity Name>"` on `README.md` files representing canonical entities (cities, district folders, geographic nodes in `06_locations/`, etc.), alongside `pc:` in PC dossier `README.md` files. Paired with `usePropertiesForName: ["title", "pc"]` in **Extended Graph**, this prevents nodes from displaying generically as `"README"`.
- **Entity-specific fields** (populated **only** from attested canon text; `""` if unknown or `[TO_BE_DEFINED_BY_DM]`):
  - `npc`: `status`, `area`, `location`, `faction`, `campaign`
  - `pc` / `pc_module` / `pc_original`: `pc`, `campaign`
  - `location`: `area`, `parent_location`
  - `item`: `category`, `keeper`
  - `rumour`: `status` (+ shared family tag in `tags`)
  - `session`: `campaign`, `session` (integer)
- **`tags`**: lowercase YAML list without `#` and **without numeric folder prefixes** (e.g. `cosmology`, never `01_cosmology`). Integrates directly with `manage-tags` hierarchical tags (`type/...`, `status/...`, and GM-approved pillar tags).

```yaml
---
type: npc
tome: "05_characters"
verified: "UNVALIDATED"
modified: "2026-12-22"
status: active
area: ""
location: ""
faction: ""
campaign: ""
tags:
  - type/npc
  - status/active
---
```

---

## 3. Rigorous DM Callout Standard (`> [!warning]- DM Secret`)

1. **Mandatory blank line** between a `> 🛡️ *Verified: ...*` badge and a `> [!warning]- DM Secret` callout: without it Markdown/Obsidian merge both blockquotes and break the callout.
2. **Headings and badges stay outside**: headings (`## GM Note`, `## Secrets & DM Hooks`, `## Hooks for the Game Master`) and `> 🛡️` badges remain visible above the callout.
3. **Respect `campaign-knowledge` & Zero Hallucinations**:
   - Never auto-add `> **Knowledge:** GM only` to sections containing PC suspicions, already-observed events, or unconfirmed hooks.
   - Keep facts labelled `> **Knowledge:** PC — ...` or `Party — ...` **outside** DM callouts and untouched.
   - In mixed sections (e.g. legal status + DM hooks), wrap only explicitly DM-reserved bullets or paragraphs.
   - Never collapse sections that contain only public cross-links or `[TO_BE_DEFINED_BY_DM]` placeholders.

Correct example:

```markdown
## Secrets & DM Hooks

> 🛡️ *Verified: 2026-12-22 | Modified: 2026-12-22*

> [!warning]- DM Secret
> **Knowledge:** GM only
> Secret text known only to the Game Master.
```

---

## 4. `OBSIDIAN_DASHBOARD.md` Templates (Dataview & Bases)

Create `OBSIDIAN_DASHBOARD.md` at the world root using the engine chosen by the GM (Dataview, Obsidian Bases, or both).

### A. Dataview Template (read/consult focus)
*(Requires the **Dataview** community plugin; enable **Enable JavaScript Queries** in Dataview settings for the `dataviewjs` block.)*

````markdown
# GM Obsidian Dashboard

> 🛡️ *Verified: [TODAY] | Modified: [TODAY]*

## Quick Indices
- [Setting Bible](SETTING_BIBLE.md)
- [Review Status](REVIEW_STATUS.md)
- [Tag Registry](TAG_REGISTRY.md)
- [Chronology & Timeline](10_timeline/README.md) · [Markwhen Exports](10_timeline/exports/README.md)

## Modified Post-Audit
```dataview
TABLE type, tome, verified, modified
FROM ""
WHERE string(verified) != "UNVALIDATED" AND date(verified) AND date(modified) AND date(modified) > date(verified)
SORT modified DESC
```

## Unvalidated
```dataview
TABLE type, tome, modified
FROM ""
WHERE string(verified) = "UNVALIDATED"
SORT file.path ASC
```

## PCs, NPCs and Sessions
```dataview
TABLE pc, campaign, verified
FROM "05_characters"
WHERE type = "pc" OR type = "pc_module"
SORT campaign ASC, file.name ASC
```

```dataview
TABLE area, location, faction, status, campaign
FROM "05_characters"
WHERE type = "npc"
SORT area ASC, location ASC, file.name ASC
```

```dataview
TABLE campaign, session, modified
FROM "09_chronicles"
WHERE type = "session"
SORT campaign ASC, session DESC
```

## Magic Items, Locations and Rumours
```dataview
TABLE category, keeper, verified
FROM ""
WHERE type = "item"
SORT file.name ASC
```

```dataview
TABLE area, parent_location, verified
FROM "06_locations"
WHERE type = "location"
SORT area ASC, file.name ASC
```

```dataview
TABLE status, tags
FROM "03_society_and_politics"
WHERE type = "rumour"
SORT file.name ASC
```

## Open `[TO_BE_DEFINED_BY_DM]` Gaps (requires Enable JavaScript Queries)
```dataviewjs
const hits = [];
for (const page of dv.pages('""')) {
  const file = app.vault.getAbstractFileByPath(page.file.path);
  if (!file) continue;
  const text = await app.vault.cachedRead(file);
  const count = (text.match(/\[TO_BE_DEFINED_BY_DM/g) || []).length;
  if (count > 0) hits.push([page.file.link, page.type ?? "", count]);
}
hits.sort((a, b) => b[2] - a[2]);
dv.table(["Sheet", "Type", "Gaps"], hits);
```

## Open Tasks (`- [ ]`)
```dataview
TASK
FROM "09_chronicles" OR "05_characters"
WHERE !completed
GROUP BY file.link
```
````

### B. Obsidian Bases Template (native, zero plugins)

````markdown
## Audit Status (Obsidian Bases)
```base
views:
  - type: table
    name: Modified Post-Audit
    filters:
      and:
        - verified != "UNVALIDATED"
        - modified != ""
        - date(note.modified) > date(note.verified)
    order:
      - file.name
      - type
      - tome
      - verified
      - modified
    sort:
      - property: modified
        direction: DESC
  - type: table
    name: Unvalidated
    filters:
      and:
        - verified == "UNVALIDATED"
    order:
      - file.name
      - type
      - tome
      - modified
    sort:
      - property: file.name
        direction: ASC
```

## NPCs by Area and Location (Obsidian Bases)
```base
filters:
  and:
    - type == "npc"
views:
  - type: table
    name: All NPCs
    order:
      - file.name
      - area
      - location
      - faction
      - status
      - campaign
    sort:
      - property: area
        direction: ASC
```
````

---

## 5. Hierarchical Tags, Graph View Groups & Markwhen Timelines

- **Tags & Graph View (`manage-tags`)**: keeps hierarchical tags strictly in YAML frontmatter (`tags:`), maintains `TAG_REGISTRY.md` at the Vault root, and safely syncs `colorGroups` in `.obsidian/graph.json` without overwriting other preferences (pillar tags ordered above generic structural tags).
- **Markwhen Timelines (`10_timeline/`)**: `.mw` files open directly inside Obsidian with the **Markwhen** plugin (in addition to `timeline-markwhen` → `export-mw`). Populate `timeline.center` and `timeline.ranges` in the YAML header with the current world date so the plugin's range buttons centre on that date rather than today's real-world date.

---

## 6. Recommended Obsidian Plugins & Anti-Conflict Settings

| Plugin | Type | Recommended setting / anti-conflict note |
| :--- | :--- | :--- |
| **Obsidian Bases** | Core (native) | Zero-plugin alternative to Dataview; supports inline property editing. |
| **Dataview** | Community | Great for read/consult dashboards; enable *Enable JavaScript Queries* only for the `dataviewjs` count block. |
| **Extended Graph** | Community | Geometric shapes by `type`, readable names (`title`/`pc`), legend property filters, and pinned island states (`pinNodes`) synced via `vault_index.py sync-islands`. |
| **Hide Folders** | Community | Hides folders in the File Explorer (distinct from `userIgnoreFilters` in `app.json`). Include `index_tools` if you also want it hidden from the sidebar. |
| **Folder Notes** | Community | *Inside folder*, template `README` (strict uppercase `README.md`), *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*. Note: *Use wikilinks* only affects `folder-overview` blocks. |
| **Omnisearch** | Community | Instant full-Vault search; recommended `ignoreDiacritics: true` and `excerptSkipFrontmatter: true`. |
| **Hover Editor** | Community | Quick preview/edit on hover without leaving the current sheet. |
| **Markwhen** | Community | Direct view of `.mw` sources in `10_timeline/markwhen/`. |
| **Iconize** | Community | Native Lucide icons (`Li...`) uniformly across the ten tomes and root master files. |
| **Style Settings** (+ *ITS Theme*) | Community | Tabletop-friendly TTRPG theme without touching `.md` content. |
| **Excalidraw** | Community | Maps and sketches inside a dedicated folder outside the root (excluded from orphan-file checks). |
| **Obsidian Git** | Community | Set **auto-commit and auto-push OFF** when running AI agents on the same workspace to avoid conflicts. |

### 6.1 Native Graph View (`.obsidian/graph.json`) & Bookmarks (`.obsidian/bookmarks.json`)
- **Compact default query**: `-tag:#type/index -tag:#type/dashboard -tag:#type/bible -tag:#type/pc-original -tag:#type/pc-module -tag:#type/campaign`
- **Cleanup flags**: `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`.
- **Tested free-physics weights & forces**: `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`.
- **Subgraph bookmarks**: save ready-made queries (see `TAG_REGISTRY.md`) into `.obsidian/bookmarks.json` via non-destructive merge.

### 6.2 Recommended **Extended Graph** (`extended-graph`) Configuration
- **Clean feature flags ("zero rainbow edges")**: `enableFeatures.graph`: `auto-enabled`, `shapes`, `focus`, `names`, `properties`, `folders: true`; **`tags`, `links`, `linksSameColorAsNode`, `arrows`, `imagesFromProperty`, `imagesFromEmbeds: false`**. `localgraph`: same with `folders: false`.
- **Clean legend property filters**: `additionalProperties`: `type`, `<area>`, `tome`, `status` (`showOnGraph: false`, `enableByDefault: true`, `collapsedLegendRows`).
- **Geometric shapes (`shapeQueries` on `type`)**: `star5` (`pc`), `diamond` (`npc`), `square` (`location|region|<area>`), `hexagon` (`faction`), `triangle` (`item`), `pentagon` (`session`), `octagon` (`law|mandate`), `circle` (default fallback).
- **Readable names & focus**: `usePropertiesForName: ["title", "pc"]`, `showOnlyFileName: true`, `noExtension: true`, `addBackgroundToName: true`, `showNamesWhenNeighborHighlighted: true`, `focusScaleFactor: 1.8`, `zoomFactor: 2`, `highlightOpenNodes: true`, `showPinIcon: false`, `maxNodes: max(500, N*2)`.
- **Pinned island-state physics (`pinNodes`)**: `centerStrength: 0.0`, `repelStrength: 2`, `linkStrength: 0.05`, `linkDistance: 250`; density scales (`dense`: `1.6 / 0.62 / -0.3`, `medium`: `1.75 / 0.78 / -0.7`, `focus`: `1.95 / 0.85 / -1.7` + `showOrphans: true`).
- **Deterministic layout**: `index_tools/vault_index.py sync-islands` (skill `vault-index`) + optional override `index_tools/custom_islands.json`.

> **Local WebApp / Markdown parser note**: if the repository feeds a static site or local parser, strip the YAML frontmatter block (`--- ... ---`) before Markdown → HTML rendering.
