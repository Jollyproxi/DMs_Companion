# États en Îles Extended Graph et Surcharge (`iles_custom.json`)

```bash
python outils_index/index_coffre.py sync-islands
```

## 1. États universels pilotés par les données

Générés uniquement si les nœuds/tags correspondants existent dans `vault_index.db` :
`zones-par-type`, `archipel-geographique`, `geopolitique-factions-zones`, `reseau-factions`, `focus-intrigues`, `focus-pj-constellations`, `focus-campagne-active`, `archipel-lore-institutions`, `focus-secrets-mj`, `global-compact`.

## 2. Surcharge optionnelle : `outils_index/iles_custom.json`

```json
{
  "startingStateID": "archipel-geographique",
  "exclude_dirs": ["brouillons_prives"],
  "area_keys": ["zone", "region", "province", "domaine", "continent", "plan", "area"],
  "states": [
    {
      "id": "custom-hub",
      "name": "Focus — Hub Central",
      "search": "path:06_lieux OR tag:#lieu/capitale",
      "node_spacing": 75,
      "density": "medium",
      "order": 1,
      "islands": [
        { "id": "quartiers", "center": [-350, 0], "color": "#E67E22", "rules": { "type": ["lieu"], "path_contains": ["06_lieux/"] } },
        { "id": "factions-locales", "center": [350, 0], "color": "#9B59B6", "rules": { "type": ["faction"], "tag": ["faction/locale"] } }
      ]
    }
  ]
}
```
