---
name: vault-index
description: "Use when: den lokalen SQLite-FTS5- und Graph-Index (index_werkzeuge/vault_index.py) initialisieren, neu aufbauen oder abfragen — für Sofortsuche, YAML-/Badge-/Lücken-Filter, Graph-Navigation (neighbors, path, hubs) und die Synchronisation der Extended-Graph-Inselzustände."
argument-hint: "Lokalen SQLite-FTS5- + Graph-Index initialisieren, neu aufbauen oder abfragen"
user-invocable: true
disable-model-invocation: false
---

# Skill: Lokaler SQLite-FTS5- + Graph-Index (`vault-index`)

Dieser Skill verwaltet das optionale Werkzeug **`index_werkzeuge/vault_index.py`**: einen deterministischen lokalen **SQLite-FTS5**- und Markdown-Link-Graph-Index **ohne externe Abhängigkeiten** (nur Python-3-Standardbibliothek), in `< 0,5 s` neu aufbaubar.

> **📌 Goldene Regel (Keine Halluzinationen)**: Der Index dient zum schnellen *Auffinden* von Dateien, Abschnitten, exakten Zeilenbereichen (`#Lstart-Lend`), Abhängigkeiten und Lücken. Die kanonischen `.md`-Dateien bleiben **immer** die einzige Quelle der Wahrheit.

> **🐍 Python-Umgebung (`venv` / `uv`)**: `vault_index.py` nutzt ausschließlich die Python-3-Standardbibliothek. Für etwaige zusätzliche Python-Hilfsskripte empfiehlt sich ein schlanker Paketmanager wie **`uv`** oder **`python -m venv .venv`** (`.venv/` ist bereits aus `.gitignore` und Index ausgeschlossen).

---

## 1. Betriebsmodi

1. **`index-initialisieren`**: kopiert [`scripts/vault_index.py`](./scripts/vault_index.py) nach `<welt>/index_werkzeuge/vault_index.py` (**ein bereits angepasstes Skript niemals blind überschreiben**, sondern zuerst vergleichen oder Ausschlüsse/Zustände in `benutzerdefinierte_inseln.json` migrieren) und [`references/readme-index-werkzeuge.md`](./references/readme-index-werkzeuge.md) nach `<welt>/index_werkzeuge/README.md`; schlägt eine nicht-destruktive `.gitignore`-Ergänzung vor (`index_werkzeuge/*.db`, `index_werkzeuge/*.db.tmp`, `index_werkzeuge/__pycache__/`, `.venv/`); fügt bei vorhandenem `.obsidian/` `"index_werkzeuge/"` in `userIgnoreFilters` von `.obsidian/app.json` ein (Hinweis auf *Hide Folders*); führt `build` bzw. `build --sync-islands` aus.
2. **`neu-aufbauen`**: `python index_werkzeuge/vault_index.py build` (oder `--sync-islands`).
3. **`abfragen`**: *Index-First* (`status`, `search`, `filter`, `neighbors`, `path`, `hubs`) vor breiten Greps oder dem Öffnen von `WELTENBIBEL.md`; anschließend immer die kanonischen `.md`-Dateien an den gemeldeten Zeilenbereichen lesen.
4. **`inseln-synchronisieren`**: aktualisiert `.obsidian/plugins/extended-graph/data.json` via `sync-islands` (unterstützt `index_werkzeuge/benutzerdefinierte_inseln.json`, siehe [`references/extended-graph-inseln.md`](./references/extended-graph-inseln.md)) nach Prüfung von `.obsidian/graph.json` und SL-Bestätigung.

---

## 2. Dateien des Skills

- [`scripts/vault_index.py`](./scripts/vault_index.py)
- [`references/readme-index-werkzeuge.md`](./references/readme-index-werkzeuge.md)
- [`references/extended-graph-inseln.md`](./references/extended-graph-inseln.md)
