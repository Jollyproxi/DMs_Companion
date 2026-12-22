---
name: vault-index
description: "Use when: initialising, rebuilding, or querying the local SQLite FTS5 + Graph index (index_tools/vault_index.py) for instant search, YAML/badge/gap filters, graph navigation (neighbors, path, hubs), and Extended Graph island-state syncing."
argument-hint: "Initialise, rebuild, or query the world's local SQLite FTS5 + Graph index"
user-invocable: true
disable-model-invocation: false
---

# Skill: Local SQLite FTS5 + Graph Index (`vault-index`)

This skill manages the optional **`index_tools/vault_index.py`** helper: a deterministic local **SQLite FTS5** and Markdown-link graph index with **zero external dependencies** (Python 3 stdlib only), rebuildable in under `0.5 s`.

> **📌 Golden Rule (Zero Hallucinations)**: the index locates files, sections, exact line ranges (`#Lstart-Lend`), dependencies, and gaps. Canonical `.md` files **always** remain the sole source of truth to read before citing or editing lore.

> **🐍 Python Environment (`venv` / `uv`)**: `vault_index.py` uses **only the Python 3 standard library** and needs no external packages. If you later install auxiliary Python tools or extend local scripts, use a lightweight package manager such as **`uv`** or standard **`python -m venv .venv`** to isolate dependencies; `.venv/` is already excluded from both `.gitignore` and the indexer.

---

## 1. Operational Modes

### 1.1 `init-index`
Installs `index_tools/` on **new worlds** (called by `init-world`) or **retroactively on existing worlds** (works with or without Obsidian and YAML frontmatter):

1. Copy [`scripts/vault_index.py`](./scripts/vault_index.py) to `<world>/index_tools/vault_index.py` (**only if it does not already exist**; if a world already has a customised script with bespoke states or `exclude_dirs`, **never overwrite it blindly** — diff it first or migrate custom exclusions/states into `index_tools/custom_islands.json`).
2. Copy [`references/readme-index-tools.md`](./references/readme-index-tools.md) to `<world>/index_tools/README.md`.
3. Propose and, **only after GM confirmation**, non-destructively update `.gitignore`:
   ```gitignore
   # Local SQLite FTS5 index (rebuildable cache) and optional venv
   index_tools/*.db
   index_tools/*.db.tmp
   index_tools/__pycache__/
   .venv/
   ```
4. If `.obsidian/` exists:
   - Add `"index_tools/"` to `userIgnoreFilters` in `.obsidian/app.json` (non-destructive merge after confirmation).
   - Remind the GM to also add `index_tools` to **Hide Folders** if they want it hidden from Obsidian's File Explorer.
5. Run the initial build:
   - If `.obsidian/plugins/extended-graph/data.json` and `.obsidian/graph.json` exist:
     `python index_tools/vault_index.py build --sync-islands`
   - Otherwise:
     `python index_tools/vault_index.py build`

### 1.2 `rebuild`
Rebuilds the atomic cache `index_tools/vault_index.db` and prints summary metrics:

```bash
python index_tools/vault_index.py build
# or, if Extended Graph is present:
python index_tools/vault_index.py build --sync-islands
```

### 1.3 `query`
Use **Index-First** before broad greps or opening `SETTING_BIBLE.md`:

- **`status`**: DB freshness, counts (files/sections/edges/tags/gaps), Extended Graph detection, and custom config detection.
- **`search <query>`**: BM25 section-level full-text search with `#Lstart-Lend`, `[GM SECRET]` flag, and `Knowledge:` line.
  - Filters: `--type`, `--tome`, `--area`, `--status`, `--tag`, `--gm-only`, `--no-secrets`, `--include-bible`, `--limit`.
- **`filter`**: instant structural filters on YAML/badges/tags/gaps.
  - Filters: `--type`, `--tome`, `--area`, `--status`, `--tag` (repeatable AND), `--gaps`, `--unvalidated`, `--modified-post-audit`, `--gm-only`, `--limit`.
- **`neighbors <node>`**: weighted incoming/outgoing links plus 2-hop neighbours ranked by shared bridges (`--depth 1|2`, `--include-meta`, `--limit`).
- **`path <src> <dst>`**: BFS shortest path in the canon graph (`--no-sessions`, `--include-meta`).
- **`hubs`**: most central nodes (`--type`, `--include-meta`, `--limit`).

> Always **open the canonical `.md` files** at the returned `#Lstart-Lend` line ranges before citing facts or editing lore.

### 1.4 `sync-islands`
Generates or updates pinned island states in `.obsidian/plugins/extended-graph/data.json` using `vault_index.db` and `colorGroups` from `.obsidian/graph.json`:

1. Verify both `.obsidian/graph.json` and `.obsidian/plugins/extended-graph/data.json` exist.
2. For custom world states (vertical maps, city hubs, custom archipelagos), see [`references/extended-graph-islands.md`](./references/extended-graph-islands.md) and create `index_tools/custom_islands.json`.
3. **Ask GM confirmation** before writing `.obsidian/plugins/extended-graph/data.json` (merge preserves existing user settings).
4. Run:
   ```bash
   python index_tools/vault_index.py sync-islands
   # or with explicit config:
   python index_tools/vault_index.py sync-islands --config index_tools/custom_islands.json
   ```

---

## 2. Skill Files

- [`scripts/vault_index.py`](./scripts/vault_index.py) — Generic zero-dependency Python 3 script template.
- [`references/readme-index-tools.md`](./references/readme-index-tools.md) — Template for `<world>/index_tools/README.md`.
- [`references/extended-graph-islands.md`](./references/extended-graph-islands.md) — Universal data-driven states schema and `index_tools/custom_islands.json` format.
