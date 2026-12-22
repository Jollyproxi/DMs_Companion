---
name: manage-tags
description: "Use when: managing hierarchical tags in YAML frontmatter for Obsidian, creating or updating the world's TAG_REGISTRY.md (structural tags and pillar tags for specific NPCs/PCs/plots/factions/locations), syncing Graph View colorGroups in .obsidian/graph.json without overwriting existing preferences, renaming/merging duplicate tags, or auditing tag consistency across the Vault."
argument-hint: "Operation (init-tags, assign-tags, register-tag, rename-tag, sync-graph, audit-tags) and target"
user-invocable: true
disable-model-invocation: false
---

# Skill: Obsidian Tag & Graph View Group Management (`manage-tags`)

This skill governs the **hierarchical tag** taxonomy in YAML frontmatter across campaign sheets and its mapping to Obsidian **Graph View `colorGroups`** (`.obsidian/graph.json`), keeping the Vault structured, faithful to canon, and free of tag sprawl.

---

## 1. Rules and Principles

1. **YAML Frontmatter Only (`tags:`)**: tags are written **exclusively** inside the YAML `tags:` property at the top of each `.md` file (never as inline `#tag` text in the Markdown body), keeping files clean on GitHub and native to Obsidian Graph View, the Tag pane, Bases, and Dataview.
2. **YAML Tag Syntax**:
   - No leading `#` inside the YAML list (e.g. `- type/npc`, **not** `- #type/npc`).
   - **Lowercase**, **hyphenated slugs** instead of spaces, **no accents**, special characters, or numeric folder prefixes (e.g. `cosmology` not `01_cosmology`, `npc/lord-malakor`, `plot/red-conspiracy`).
   - Use `/` for hierarchy (`<prefix>/<value>`).
3. **Notarial Fidelity (Zero Tag Explosion)**:
   - **Structural tags** (`type/...`, `status/...`, etc.) are derived deterministically from the tome and existing sheet metadata.
   - **Pillar tags** (`npc/...`, `pc/...`, `faction/...`, `location/...`, `plot/...`, `arc/...`, and custom prefixes) are created **only** for key entities, factions, or storylines explicitly chosen by the GM — never automatically for every minor appearance.
   - Never assign or edit tags on sheets without GM confirmation.
4. **Badge `🛡️` and Frontmatter Sync**: when editing sheets that use Level 2 YAML frontmatter (`verified`/`modified`), keep dates **always as quoted strings** (`"YYYY-MM-DD"`, `"UNVALIDATED"`, or `""`) aligned to the primary header `> 🛡️ *Verified: ... | Modified: ...*` badge. Adding or cleaning tags is not a GM lore audit: never advance `verified` or `modified` during structural-only edits.
5. **Protecting `.obsidian/graph.json`**: never blindly overwrite an existing `.obsidian/graph.json`. Preserve every user setting (graph physics, filters, display toggles) and update only the `colorGroups` array after GM confirmation.

---

## 2. Canonical Hierarchical Taxonomy

The world's canonical tag registry is **`TAG_REGISTRY.md`** at the Vault root (full template in [references/graph-groups.md](references/graph-groups.md)).

### A. Structural Tags (derived from tome and status)
| Prefix | Purpose | Examples |
| :--- | :--- | :--- |
| `type/` | Canonical sheet type | `type/pc`, `type/npc`, `type/location`, `type/faction`, `type/item`, `type/custom`, `type/festival`, `type/event`, `type/law`, `type/session`, `type/region`, `type/people`, `type/index` |
| `status/` | Narrative or operational lifecycle | `status/active`, `status/inactive`, `status/deceased`, `status/resolved`, `status/ongoing`, `status/secret`, `status/archived` |
| `knowledge/` | Visual access summary (for filters; does not replace `campaign-knowledge` labels) | `knowledge/gm-only`, `knowledge/party`, `knowledge/common` |
| `campaign/` | Campaign membership | `campaign/northern-chronicles` |

### B. Pillar Tags (only key entities/themes approved by the GM)
Used to colour or isolate everything connected to a central element in Graph View (sheets, locations, items, session minutes, links):

| Prefix | Purpose | Example |
| :--- | :--- | :--- |
| `npc/` | Central NPC or major antagonist | `npc/lord-malakor` |
| `pc/` | Plot thread tied to a specific PC | `pc/kaelen` |
| `faction/` | Cross-cutting cluster for a key faction | `faction/iron-brotherhood` |
| `location/` | Recurring geographical or urban hub | `location/high-keep` |
| `plot/` | Storyline, mystery, or investigation | `plot/red-conspiracy` |
| `arc/` | Narrative arc or campaign season | `arc/fall-of-the-crown` |

### C. GM Custom Prefixes
The GM may define any additional prefix in `TAG_REGISTRY.md` (e.g. `deity/`, `era/`, `guild/`, `mystery/`). The skill respects and validates them identically to the standard prefixes.

---

## 3. Operational Modes

Use the environment's structured question tool when available (e.g. `vscode_askQuestions`, `AskUserQuestion`, `ask_question`); otherwise ask directly in chat.

### 1. `init-tags` — Set Up the Registry and Graph
1. Check whether `TAG_REGISTRY.md` already exists at the world root; if it does, never overwrite it — propose additions instead.
2. Ask the GM:
   - Which structural and pillar prefixes to enable.
   - Any **custom prefixes** to add.
   - Any initial **pillar tags** (key NPCs, PCs, factions, plots) to register right away.
   - Whether to create or update `colorGroups` in `.obsidian/graph.json`.
3. Create `TAG_REGISTRY.md` using the template in [references/graph-groups.md](references/graph-groups.md) and, on confirmation, configure `.obsidian/graph.json`.

### 2. `assign-tags` — Semi-Automatic Proposal and Assignment
1. Determine scope (single file, folder, or full archive), excluding technical directories (`.git`, `.agents`, `.github`, `.claude`, `.codex`, `.obsidian`, `node_modules`, `graphify-out`).
2. Read `TAG_REGISTRY.md` (if absent, suggest running `init-tags` first).
3. For each `.md` file in scope:
   - Determine **structural tags** matching the tome, folder, and existing metadata.
   - Scan **relative Markdown links** and body mentions for matches against **already registered pillar tags** in `TAG_REGISTRY.md`.
   - Never invent new pillar tags: if a recurring entity lacks a tag, list it separately as a candidate for `register-tag`.
4. Present a summary table to the GM:
   `file | current tags | proposed tags | reason`
5. Only after GM confirmation, create or update the `tags:` key in YAML frontmatter (preserving all other YAML properties and `verified`/`modified` dates).

### 3. `register-tag` and `rename-tag` — Lifecycle Management
- **`register-tag`**:
  1. Ask (if unspecified) for prefix, normalised slug, optional link to canonical sheet, brief description, and hex colour for Graph View.
  2. Add the entry to `TAG_REGISTRY.md`.
  3. Ask whether to scan the Vault right away to propose matching sheets (`assign-tags`) and whether to update `.obsidian/graph.json` (`sync-graph`).
- **`rename-tag`** (rename or merge duplicate tags):
  1. Preview every `.md` file containing the old tag, plus `TAG_REGISTRY.md` and `.obsidian/graph.json`.
  2. Only on confirmation, replace the old tag with the new one in all YAML frontmatters (deduplicating the `tags:` list), update the registry, and realign `colorGroups`.

### 4. `sync-graph` — Align `.obsidian/graph.json`
1. Read `TAG_REGISTRY.md` and build the `colorGroups` array following [references/graph-groups.md](references/graph-groups.md).
2. **Obsidian top-down priority rule**: in Obsidian Graph View the **first** matching rule wins. Always order groups as:
   1. Specific pillar and custom tags (`tag:#npc/...`, `tag:#pc/...`, `tag:#plot/...`, `tag:#arc/...`, `tag:#faction/...`, `tag:#location/...`).
   2. Specific campaign/status tags (if assigned colours).
   3. Generic structural tags (`tag:#type/npc`, `tag:#type/pc`, `tag:#type/location`, `tag:#type/faction`, etc.).
3. If `.obsidian/graph.json` already exists:
   - Read the entire JSON file and **preserve all other user keys** (`collapse-filter`, `showTags`, `nodeSizeMultiplier`, `repelStrength`, etc.).
   - Show a preview of the changes to `colorGroups` (added, updated, reordered, or kept).
4. Write `.obsidian/graph.json` **only** after GM confirmation. If `.obsidian/` does not exist yet, flag it and confirm before creating the directory and file.

### 5. `audit-tags` — Vault Consistency Audit
Scan the full archive (excluding technical directories) and report in a table:
- 🏷️ **Unregistered tags**: tags present in YAML frontmatter but missing from `TAG_REGISTRY.md`.
- ⚠️ **Malformed or duplicate tags**: uppercase letters, spaces, accents, `#` inside YAML, near-duplicate spellings (e.g. `npc/malakor` vs `npc/lord-malakor`).
- 🕳️ **Orphan registry tags**: tags listed in `TAG_REGISTRY.md` but unused in any sheet.
- 🚫 **Inline `#tag` leaks in Markdown body**: stray `#tag` tokens outside YAML frontmatter (ignoring Markdown headings, hex colours, anchor links, and code blocks).
- 🎨 **`.obsidian/graph.json` drift**: coloured registry tags missing from `colorGroups`, mismatched colours, or generic rules placed above specific rules.

Propose targeted fixes (register, rename/merge, strip inline, sync graph) without applying any edit before confirmation.

---

## 4. Integration with Other Skills

- **`init-world`**: when the GM enables Obsidian Level 2, offers to initialise `TAG_REGISTRY.md` via `init-tags`.
- **`validate-structure`**: includes `TAG_REGISTRY.md` among canonical root master files (excluded from orphan-file false positives) and may flag drift while delegating full analysis to `audit-tags`.
- **`character-dossier` / `magic-item` / `custom-festival-event` / `session-minutes`**: when creating a new sheet, if `TAG_REGISTRY.md` exists, suggests matching structural tags and relevant registered pillar tags.
- **`campaign-knowledge`**: `knowledge/...` tags are only a visual filter summary; per-fact `> **Knowledge:** ...` labels remain the source of truth.
- **`link-proper-names`**: YAML tags **never replace** relative Markdown links `[Name](path/to/file.md)` in body prose; Markdown links must not be placed inside YAML frontmatter.
- **`review-status`**: preserve `🛡️` badges untouched during tag updates and flag any sheets with drifted `verified`/`modified` dates.


## Local Index Exclusion & *Index-First* Hook

- Always exclude `index_tools/` and `.venv/` from canon scans and orphan-file checks.
- In `sync-graph`, if both **Extended Graph** and `index_tools/vault_index.py` are present, propose running `python index_tools/vault_index.py sync-islands` after updating `colorGroups`.
