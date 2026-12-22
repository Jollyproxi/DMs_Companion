# Extended Graph Island States & Custom Override (`custom_islands.json`)

Reference for syncing pinned island states into `.obsidian/plugins/extended-graph/data.json`:

```bash
python index_tools/vault_index.py sync-islands
```

## 1. Universal Data-Driven States

Generated automatically only when matching nodes/tags exist in `vault_index.db`, with zero hardcoded setting names:

| State ID | Name | Rule | Physics & Density |
| :--- | :--- | :--- | :--- |
| `type-zones` | Bipartite Zones — By Type | `pc`, `npc`, `location`, `region`/macro-area, `faction`, `item`, `session`, `events/rumours/laws` | Pinned (dense) |
| `geographic-archipelago` | Archipelago — Geographic (Areas & Planes) | Ring island per distinct `area` value + `party` & `cross-cutting` | Pinned (dense) |
| `geopolitics-factions-areas` | Geopolitics — Factions & Areas | Factions and region/geography nodes | Pinned (focus) |
| `factions-network` | Network — Factions Only | Only `type == "faction"` | Pinned (focus) |
| `focus-active-plots` | Focus — Active Plots | One island per `plot/*` tag + central `bridge` island (uses `graph.json` `colorGroups`) | Pinned (medium) |
| `focus-pc-constellations` | Focus — PCs & Constellations | One island per active PC + `sessions` at centre | Pinned (medium) |
| `focus-active-campaign` | Focus — Active Campaign | Nodes belonging to the main campaign | Pinned (medium) |
| `lore-institutions-archipelago` | Archipelago — Lore, Law & Institutions | Cosmology, geography, society, law, factions, calendar/chronology | Pinned (dense) |
| `focus-gm-secrets` | Focus — GM Secrets Only | Nodes tagged `knowledge/gm-only` or with secret sections | Pinned (focus) |
| `default-vault` | Default Vault — Free Physics | Protected plugin system state (`pinNodes: {}`, compact query & free physics from `.obsidian/graph.json`) | Free |

> **Schema note**: every state emits `toggleTypes: {}`, `logicTypes: {}`, `collapsedLegendRows`, `enableLayers: false`, `currentLayerLevel: 0`, and a flat 18-key whitelisted `engineOptions`. Custom states also support `include_types`, `exclude_types`, `replace_default_states`, `islands[].node_spacing`, `islands[].fallback: true`, and `islands[].color_query` (auto-falling back to `path:"..."`).

## 2. Optional Override: `index_tools/custom_islands.json`

```json
{
  "startingStateID": "geographic-archipelago",
  "exclude_dirs": ["private_drafts"],
  "area_keys": ["area", "region", "province", "domain", "continent", "plane"],
  "states": [
    {
      "id": "custom-capital-hub",
      "name": "Focus — Central Hub",
      "search": "path:06_locations OR tag:#location/capital",
      "node_spacing": 75,
      "density": "medium",
      "order": 1,
      "islands": [
        { "id": "districts", "center": [-350, 0], "color": "#E67E22", "rules": { "type": ["location"], "path_contains": ["06_locations/"] } },
        { "id": "local-factions", "center": [350, 0], "color": "#9B59B6", "rules": { "type": ["faction"], "tag": ["faction/local"] } }
      ]
    }
  ]
}
```
