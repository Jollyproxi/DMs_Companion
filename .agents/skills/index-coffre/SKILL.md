---
name: index-coffre
description: "Use when: initialiser, reconstruire ou interroger l'index local SQLite FTS5 + Graphe (outils_index/index_coffre.py) pour des recherches instantanées, filtres YAML/badges/lacunes, navigation du graphe (neighbors, path, hubs) et synchronisation des îles Extended Graph."
argument-hint: "Initialisez, reconstruisez ou interrogez l'index local SQLite FTS5 + Graphe du monde"
user-invocable: true
disable-model-invocation: false
---

# Compétence : Index Local SQLite FTS5 + Graphe (`index-coffre`)

Cette compétence gère l'outil optionnel **`outils_index/index_coffre.py`** : un index local déterministe **SQLite FTS5** + graphe des liens Markdown, **sans aucune dépendance externe** (bibliothèque standard Python 3 uniquement), reconstructible en moins de `0,5 s`.

> **📌 Règle d'Or (Zéro Hallucination)** : l'index sert à *localiser* fichiers, sections, lignes exactes (`#Lstart-Lend`), dépendances et lacunes. Les fichiers `.md` canoniques restent **toujours** l'unique source de vérité à lire avant de citer ou modifier le lore.

> **🐍 Environnement Python (`venv` / `uv`)** : `index_coffre.py` n'utilise que la bibliothèque standard Python 3. Si vous ajoutez à l'avenir d'autres outils Python locaux, utilisez **`uv`** ou **`python -m venv .venv`** (`.venv/` est déjà exclu de `.gitignore` et de l'indexeur).

---

## 1. Modes Opératoires

1. **`initialiser-index`** : copie [`scripts/index_coffre.py`](./scripts/index_coffre.py) dans `<monde>/outils_index/index_coffre.py` (**sans écraser un script déjà personnalisé** : comparez ou migrez les exclusions/états dans `iles_custom.json`) et [`references/readme-outils-index.md`](./references/readme-outils-index.md) dans `<monde>/outils_index/README.md` ; propose une mise à jour non destructive de `.gitignore` (`outils_index/*.db`, `outils_index/*.db.tmp`, `outils_index/__pycache__/`, `.venv/`) ; si `.obsidian/` existe, ajoute `"outils_index/"` à `userIgnoreFilters` dans `.obsidian/app.json` (et rappelle *Hide Folders*) ; lance `build` (ou `build --sync-islands` si Extended Graph est présent).
2. **`reconstruire`** : exécute `python outils_index/index_coffre.py build` (ou `--sync-islands`).
3. **`interroger`** : privilégie *Index-First* (`status`, `search`, `filter`, `neighbors`, `path`, `hubs`) avant des grep larges ou la lecture de `BIBLE_DE_L_UNIVERS.md`, puis ouvre toujours les `.md` canoniques aux lignes indiquées.
4. **`synchroniser-iles`** : met à jour `.obsidian/plugins/extended-graph/data.json` via `sync-islands` (supporte `outils_index/iles_custom.json`, cf. [`references/iles-extended-graph.md`](./references/iles-extended-graph.md)), après vérification de `.obsidian/graph.json` et confirmation du MJ.

---

## 2. Fichiers de la Compétence

- [`scripts/index_coffre.py`](./scripts/index_coffre.py)
- [`references/readme-outils-index.md`](./references/readme-outils-index.md)
- [`references/iles-extended-graph.md`](./references/iles-extended-graph.md)
