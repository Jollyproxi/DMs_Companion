# Lokale Index-Werkzeuge (`index_werkzeuge/`)

Dieser Ordner enthält **`vault_index.py`**, einen deterministischen lokalen **SQLite-FTS5**- und Markdown-Link-Graph-Index (nur Python-3-Standardbibliothek, keine externen Abhängigkeiten).

> **Python-Hinweis (`venv` / `uv`)**: Keine externen Pakete erforderlich. Für spätere Hilfsskripte empfiehlt sich **`uv`** oder **`python -m venv .venv`** (`.venv/` ist bereits ausgeschlossen).

```bash
python index_werkzeuge/vault_index.py build
python index_werkzeuge/vault_index.py build --sync-islands
python index_werkzeuge/vault_index.py status
python index_werkzeuge/vault_index.py search "Suchbegriff" --limit 10
python index_werkzeuge/vault_index.py search "Verschwörung" --nur-sl
python index_werkzeuge/vault_index.py search "Ritual" --keine-geheimnisse --typ ereignis
python index_werkzeuge/vault_index.py filter --typ nsc --gebiet "Gebietsname"
python index_werkzeuge/vault_index.py filter --luecken
python index_werkzeuge/vault_index.py filter --nicht-validiert
python index_werkzeuge/vault_index.py filter --geaendert-nach-audit
python index_werkzeuge/vault_index.py neighbors "Entität" --depth 2
python index_werkzeuge/vault_index.py path "Knoten A" "Knoten B" --ohne-sitzungen
python index_werkzeuge/vault_index.py hubs --limit 15
python index_werkzeuge/vault_index.py sync-islands --config index_werkzeuge/benutzerdefinierte_inseln.json
```

## Empfohlenes `.gitignore`

```gitignore
index_werkzeuge/*.db
index_werkzeuge/*.db.tmp
index_werkzeuge/__pycache__/
.venv/
```
