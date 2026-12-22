# Strumenti di Indice Locale (`strumenti_indice/`)

Questa cartella ospita **`indice_vault.py`**, un indicizzatore locale deterministico basato su **SQLite FTS5** e grafo dei collegamenti Markdown relativi.

- **Zero dipendenze esterne**: solo libreria standard Python 3 + `sqlite3` con FTS5 (`unicode61 remove_diacritics 2` con fallback automatico su `unicode61`).
- **Cache pura e ricreabile**: `vault_index.db` viene generato in modo atomico e non va versionato in Git.
- **Funziona con o senza Obsidian**: se presente frontmatter YAML lo sfrutta appieno; altrimenti deduce `tomo`, `tipo` e stato di verifica dai badge `> 🛡️` e dalla struttura a cartelle.
- **Aggiornamento automatico**: ad ogni interrogazione verifica `max_mtime` e numero dei file `.md`; se qualcosa è cambiato, rigenera la cache automaticamente (disattivabile con `--no-auto-rebuild`).

> **Nota Python (`venv` / `uv`)**: questo script non richiede librerie esterne. Se in futuro aggiungi altri script Python nella repository del mondo, è consigliabile isolare le dipendenze con **`uv`** oppure con **`python -m venv .venv`** (`.venv/` è già esclusa dall'indice e da `.gitignore`).

---

## Comandi Principali

Esegui i comandi dalla radice del mondo (o da qualsiasi sottocartella):

```bash
# Ricostruisci l'indice (e opzionalmente riallinea gli stati ad isole di Extended Graph)
python strumenti_indice/indice_vault.py build
python strumenti_indice/indice_vault.py build --sync-islands

# Stato freschezza e metriche
python strumenti_indice/indice_vault.py status

# Ricerca full-text BM25 per sezione (accent-insensitive)
python strumenti_indice/indice_vault.py search "parola chiave" --limit 10
python strumenti_indice/indice_vault.py search "congiura" --solo-master
python strumenti_indice/indice_vault.py search "rituale" --no-segreti --tipo evento

# Filtri strutturali su YAML / badge / tag / lacune
python strumenti_indice/indice_vault.py filter --tipo png --area "Nome Area"
python strumenti_indice/indice_vault.py filter --lacune
python strumenti_indice/indice_vault.py filter --non-convalidati
python strumenti_indice/indice_vault.py filter --modificati-post-audit
python strumenti_indice/indice_vault.py filter --tag trama/esempio --tag stato/attivo

# Navigazione del grafo canonico
python strumenti_indice/indice_vault.py neighbors "Nome Entita" --depth 2
python strumenti_indice/indice_vault.py path "Nodo A" "Nodo B" --no-sessioni
python strumenti_indice/indice_vault.py hubs --limit 15

# Sincronizzazione stati ad isole in Extended Graph (se installato)
python strumenti_indice/indice_vault.py sync-islands
python strumenti_indice/indice_vault.py sync-islands --config strumenti_indice/isole_custom.json
```

---

## Configurazione `.gitignore` Consigliata

```gitignore
strumenti_indice/*.db
strumenti_indice/*.db.tmp
strumenti_indice/__pycache__/
.venv/
```
