# Extended-Graph-Inselzustände & Override (`benutzerdefinierte_inseln.json`)

```bash
python index_werkzeuge/vault_index.py sync-islands
```

## 1. Universelle datengesteuerte Zustände

Werden nur erzeugt, sofern passende Knoten/Tags in `vault_index.db` vorliegen:
`typ-zonen`, `geografischer-archipel`, `geopolitik-fraktionen-gebiete`, `fraktionen-netz`, `fokus-handlungsstraenge`, `fokus-sc-konstellationen`, `fokus-aktive-kampagne`, `archipel-lore-institutionen`, `fokus-sl-geheimnisse`, `default-vault`.

> **Schema**: Jeder Zustand enthält `toggleTypes: {}`, `logicTypes: {}`, `collapsedLegendRows`, `enableLayers: false`, `currentLayerLevel: 0` sowie ein flaches `engineOptions` mit exakt den 18 erlaubten Schlüsseln. Benutzerdefinierte Zustände unterstützen zudem `include_types`, `exclude_types`, `replace_default_states`, `islands[].node_spacing`, `islands[].fallback: true` und `islands[].color_query`.

## 2. Optionaler Override: `index_werkzeuge/benutzerdefinierte_inseln.json`

```json
{
  "startingStateID": "geografischer-archipel",
  "exclude_dirs": ["private_entwuerfe"],
  "area_keys": ["gebiet", "region", "provinz", "domaene", "kontinent", "ebene", "area"],
  "states": [
    {
      "id": "custom-zentrum",
      "name": "Fokus — Zentrum",
      "search": "path:06_orte OR tag:#ort/hauptstadt",
      "node_spacing": 75,
      "density": "medium",
      "order": 1,
      "islands": [
        { "id": "viertel", "center": [-350, 0], "color": "#E67E22", "rules": { "typ": ["ort"], "path_contains": ["06_orte/"] } },
        { "id": "lokale-fraktionen", "center": [350, 0], "color": "#9B59B6", "rules": { "typ": ["fraktion"], "tag": ["fraktion/lokal"] } }
      ]
    }
  ]
}
```
