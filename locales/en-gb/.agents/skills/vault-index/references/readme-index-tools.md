# Local Index Tools (`index_tools/`)

This folder holds **`vault_index.py`**, a deterministic local **SQLite FTS5** and relative Markdown-link graph indexer.

- **Zero external dependencies**: Python 3 standard library + `sqlite3` FTS5 (`unicode61 remove_diacritics 2` with automatic fallback to `unicode61`).
- **Pure rebuildable cache**: `vault_index.db` is written atomically and should stay git-ignored.
- **Works with or without Obsidian**: uses YAML frontmatter when present; otherwise infers `tome`, `type`, and audit dates from folder layout and `> 🛡️` badges.
- **Auto-freshness**: checks `max_mtime` and `.md` count on open and rebuilds automatically if anything changed (`--no-auto-rebuild` to disable).

> **Python note (`venv` / `uv`)**: this script needs no external packages. If you add auxiliary Python tools later, isolate them with **`uv`** or **`python -m venv .venv`** (`.venv/` is already excluded from the index and `.gitignore`).

---

## Key Commands

```bash
python index_tools/vault_index.py build
python index_tools/vault_index.py build --sync-islands
python index_tools/vault_index.py status
python index_tools/vault_index.py search "keyword" --limit 10
python index_tools/vault_index.py search "conspiracy" --gm-only
python index_tools/vault_index.py search "ritual" --no-secrets --type event
python index_tools/vault_index.py filter --type npc --area "Region Name"
python index_tools/vault_index.py filter --gaps
python index_tools/vault_index.py filter --unvalidated
python index_tools/vault_index.py filter --modified-post-audit
python index_tools/vault_index.py neighbors "Entity Name" --depth 2
python index_tools/vault_index.py path "Node A" "Node B" --no-sessions
python index_tools/vault_index.py hubs --limit 15
python index_tools/vault_index.py sync-islands --config index_tools/custom_islands.json
```

## Recommended `.gitignore`

```gitignore
index_tools/*.db
index_tools/*.db.tmp
index_tools/__pycache__/
.venv/
```
