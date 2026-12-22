# Tag Registry & Graph View Colour Groups (`manage-tags`)

Operational reference and canonical templates for **`TAG_REGISTRY.md`** (Vault root) and **`colorGroups`** inside **`.obsidian/graph.json`**.

---

## 1. Template for `TAG_REGISTRY.md`

```markdown
# Canonical Tag Registry

> 🛡️ *Verified: UNVERIFIED | Modified: YYYY-MM-DD*

Official YAML tag taxonomy for this world, powering filters, **Obsidian Bases / Dataview**, and **Graph View** colour groups (`.obsidian/graph.json`).

> **Quick rules**: tags live exclusively in YAML frontmatter (`tags:`), without `#`, lowercase hyphenated slugs only. Pillar tags are added only for key entities or themes approved by the GM.

---

## 1. Structural Prefixes

| Prefix | Meaning | Allowed values / examples |
| :--- | :--- | :--- |
| `type/` | Canonical sheet type | `type/pc`, `type/npc`, `type/location`, `type/faction`, `type/item`, `type/custom`, `type/festival`, `type/event`, `type/law`, `type/session`, `type/region`, `type/people`, `type/index` |
| `status/` | Operational or narrative status | `status/active`, `status/inactive`, `status/deceased`, `status/resolved`, `status/ongoing`, `status/secret`, `status/archived` |
| `knowledge/` | Visual access summary (does not replace `campaign-knowledge`) | `knowledge/gm-only`, `knowledge/party`, `knowledge/common` |
| `campaign/` | Campaign membership | `campaign/<campaign-slug>` |

---

## 2. GM Custom Prefixes

| Prefix | Meaning | Example |
| :--- | :--- | :--- |
| *(none yet)* | — | — |

---

## 3. Approved Pillar Tags

Specific tags approved to cluster everything tied to key NPCs, PCs, factions, locations, plots, or arcs in Graph View.

| Tag | Category | Canonical sheet | Meaning / Assignment criterion | Graph Colour (Hex) |
| :--- | :--- | :--- | :--- | :--- |
| `npc/example-antagonist` | Key NPC | `[NPC Name](path/to/file.md)` | Example: replace with a real GM-approved pillar NPC | `#E74C3C` |
| `plot/example-mystery` | Plot | `[Plot or Minutes](path/to/file.md)` | Example: replace with a real GM-approved storyline | `#E84393` |

---

## 4. Priority Order in `.obsidian/graph.json`

In Obsidian Graph View the **first rule** in `colorGroups` that matches a node wins:

1. **Pillar and custom tags** (`npc/...`, `pc/...`, `plot/...`, `arc/...`, `faction/...`, `location/...`).
2. **Status / campaign tags** (when explicitly coloured).
3. **Generic structural tags** (`type/...`).
```

---

## 2. `.obsidian/graph.json` Schema (`colorGroups`)

In Obsidian each Graph View colour group is a JSON object with two required fields:

```json
{
  "query": "tag:#<tag>",
  "color": {
    "a": 1,
    "rgb": 15158332
  }
}
```

### Converting Hex (`#RRGGBB`) to Obsidian Decimal `rgb`
Obsidian stores colours as a 24-bit integer:

`rgb = (R * 65536) + (G * 256) + B`

Example: `#E74C3C` → `R = 231 (0xE7)`, `G = 76 (0x4C)`, `B = 60 (0x3C)` → `(231 * 65536) + (76 * 256) + 60 = 15158332`.

### Complete `colorGroups` Example (Correct Priority Order)

```json
{
  "colorGroups": [
    {
      "query": "tag:#npc/lord-malakor",
      "color": { "a": 1, "rgb": 15158332 }
    },
    {
      "query": "tag:#plot/red-conspiracy",
      "color": { "a": 1, "rgb": 15221651 }
    },
    {
      "query": "tag:#type/pc",
      "color": { "a": 1, "rgb": 3066993 }
    },
    {
      "query": "tag:#type/npc",
      "color": { "a": 1, "rgb": 3447003 }
    },
    {
      "query": "tag:#type/location",
      "color": { "a": 1, "rgb": 15105570 }
    },
    {
      "query": "tag:#type/faction",
      "color": { "a": 1, "rgb": 10181046 }
    },
    {
      "query": "tag:#type/item",
      "color": { "a": 1, "rgb": 15844367 }
    },
    {
      "query": "tag:#type/event OR tag:#type/festival OR tag:#type/custom",
      "color": { "a": 1, "rgb": 1752220 }
    },
    {
      "query": "tag:#type/session",
      "color": { "a": 1, "rgb": 9807270 }
    }
  ]
}
```

> **Important**: if `.obsidian/graph.json` already contains other keys (`collapse-filter`, `search`, `showTags`, `showOrphans`, `nodeSizeMultiplier`, `repelStrength`, etc.), **preserve every one of them** and modify only `colorGroups` after GM confirmation.

### Recommended Native Graph View Presets (Free Physics)
- **`search`**: `-tag:#type/index -tag:#type/dashboard -tag:#type/bible -tag:#type/pc-original -tag:#type/pc-module -tag:#type/campaign`
- **Cleanup**: `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`
- **Weights & forces**: `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`
- **Subgraph bookmarks (`.obsidian/bookmarks.json`)**: ready-made queries (compact global, PC constellation, active plots, factions & areas, factions only, GM secrets only) can be saved via non-destructive merge.
- **Extended Graph hook**: if both Extended Graph and `index_tools/vault_index.py` are present, propose running `python index_tools/vault_index.py sync-islands` after updating `colorGroups`.

---

## 3. Default High-Contrast Palette

| Recommended use | Colour | Hex | Obsidian decimal `rgb` |
| :--- | :--- | :--- | ---: |
| Pillar NPC / antagonist tag | Crimson red | `#E74C3C` | `15158332` |
| Pillar plot / mystery tag | Magenta | `#E84393` | `15221651` |
| `type/pc` | Emerald green | `#2ECC71` | `3066993` |
| `type/npc` | Cobalt blue | `#3498DB` | `3447003` |
| `type/location` / `type/region` | Amber orange | `#E67E22` | `15105570` |
| `type/faction` | Amethyst purple | `#9B59B6` | `10181046` |
| `type/item` | Gold | `#F1C40F` | `15844367` |
| `type/event`, `type/festival`, `type/custom` | Teal | `#1ABC9C` | `1752220` |
| `type/session` / `type/index` | Slate grey | `#95A5A6` | `9807270` |
