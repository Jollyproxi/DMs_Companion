# Outils d'Index Local (`outils_index/`)

Ce dossier contient **`index_coffre.py`**, un indexeur local déterministe **SQLite FTS5** et graphe des liens Markdown relatifs (bibliothèque standard Python 3 uniquement, zéro dépendance externe).

> **Note Python (`venv` / `uv`)** : aucun paquet externe n'est requis. Pour d'éventuels scripts auxiliaires futurs, privilégiez **`uv`** ou **`python -m venv .venv`** (`.venv/` est déjà ignoré).

```bash
python outils_index/index_coffre.py build
python outils_index/index_coffre.py build --sync-islands
python outils_index/index_coffre.py status
python outils_index/index_coffre.py search "mot clé" --limit 10
python outils_index/index_coffre.py search "complot" --mj-seul
python outils_index/index_coffre.py search "rituel" --sans-secrets --type evenement
python outils_index/index_coffre.py filter --type pnj --zone "Nom Zone"
python outils_index/index_coffre.py filter --lacunes
python outils_index/index_coffre.py filter --non-valides
python outils_index/index_coffre.py filter --modifies-post-audit
python outils_index/index_coffre.py neighbors "Entite" --depth 2
python outils_index/index_coffre.py path "Noeud A" "Noeud B" --sans-sessions
python outils_index/index_coffre.py hubs --limit 15
python outils_index/index_coffre.py sync-islands --config outils_index/iles_custom.json
```

## `.gitignore` recommandé

```gitignore
outils_index/*.db
outils_index/*.db.tmp
outils_index/__pycache__/
.venv/
```
