# Obsidian Vault Integration (`init-world`)

Operational reference for configuring a `DMs_Companion` world folder as an **Obsidian Vault** (Level 1 *Obsidian-Ready* and Level 2 *Obsidian-Enhanced*) without breaking compatibility with GitHub or other AI harnesses.

---

## 1. Level 1 — Starter `.obsidian/app.json` Configuration

When the DM selects **Level 1** (or **Level 1 + 2**), check first whether `.obsidian/app.json` already exists:

- **If `.obsidian/app.json` does NOT exist**: create `.obsidian/app.json` with the following content:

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

- **If `.obsidian/app.json` ALREADY exists**: **never overwrite it**. Show the DM the recommended keys to merge manually (or via Obsidian *Settings → Files and links*):
  - `useMarkdownLinks`: `true` (*Use [[Wikilinks]]* = OFF, preserving standard Markdown links `[Name](relative/path/file.md)`).
  - `newLinkFormat`: `"relative"` (*New link format* = *Relative path to file*).
  - `userIgnoreFilters`: include `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` so AI service files do not clutter search, backlinks, and Graph View.

---

## 2. Level 2 — Obsidian-Enhanced Features (Optional)

If the DM enables **Level 1 + 2**, record that choice in the world's root `README.md` (e.g. `Obsidian Mode: Level 1 + 2 (YAML Frontmatter, DM Callouts, Dashboard)`).

### A. YAML Frontmatter (Properties) synchronised with `🛡️` badges
- YAML frontmatter is **opt-in per world**. When active, new and reviewed sheets may include a YAML block at the top:

```yaml
---
type: npc
verified: UNVALIDATED
modified: 2026-12-15
status: active
faction: ""
location: ""
campaign: ""
tags:
  - npc
---
```

*(Adapt fields to the tome: `type` among `pc`, `npc`, `location`, `faction`, `item`, `custom`, `festival`, `event`, `law`, `session`, `index`, etc.)*

- **Synchronisation rule**: `verified` and `modified` dates in YAML frontmatter must stay **synchronised** with the visible `> 🛡️ *Verified: YYYY-MM-DD | Modified: YYYY-MM-DD*` badge (and with `campaign-knowledge` labels where applicable).
- **Linked Proper Names Exception**: values inside the YAML frontmatter block (`--- ... ---`) are exempt from the Markdown link rule (as stated in `AGENTS.md`), keeping Obsidian Properties clean for filtering and table views.

### B. Collapsible Callouts for DM Secrets
For DM-only blocks (e.g. in `06_hooks_and_dm_secrets.md`, NPC sheets, or session minutes), use Obsidian-compatible collapsible callouts while preserving `campaign-knowledge` labels:

```markdown
> [!warning]- DM Secret
> **Knowledge:** DM only
> Secret text known only to the Dungeon Master.
```

The trailing `-` after `[!warning]` keeps the block collapsed by default at the table in Obsidian while remaining readable in plain Markdown on GitHub and any other viewer.

### C. Starter Obsidian Dashboard (Optional)
On request (or during setup with Level 1 + 2), create `OBSIDIAN_DASHBOARD.md` at the world root with starter views for **Obsidian Bases** / **Dataview** and quick links to `10_timeline/exports/`:

```markdown
# DM Obsidian Dashboard

> 🛡️ *Verified: [TODAY] | Modified: [TODAY]*

Tabletop reference view (requires the **Bases** core plugin or **Dataview** community plugin for dynamic queries).

## Quick Indices
- [Setting Bible](SETTING_BIBLE.md)
- [Review Status](REVIEW_STATUS.md)
- [Chronology & Timeline](10_timeline/README.md) · [Markwhen Exports](10_timeline/exports/README.md)

## Example Dataview Query — Unvalidated or Post-Audit Modified Sheets
```dataview
TABLE type, verified, modified
FROM ""
WHERE verified = "UNVALIDATED" OR (modified > verified)
SORT modified DESC
```

## Example Dataview Query — NPCs by Location and Faction
```dataview
TABLE location, faction, status
FROM "05_characters"
WHERE type = "npc"
SORT file.name ASC
```
```

### D. Markwhen Timelines in Obsidian (`10_timeline/exports/`)
- `.mw` sources stay in `10_timeline/markwhen/`.
- When `.html` or `.svg` exports are generated in `10_timeline/exports/` (via `timeline-markwhen` → `export-mw`), link to them using standard Markdown links from Vault notes or `10_timeline/exports/README.md`.
