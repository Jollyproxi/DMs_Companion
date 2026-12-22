---
name: indice-vault
description: "Use when: inizializzare, ricostruire o interrogare l'indice locale SQLite FTS5 + Grafo (strumenti_indice/indice_vault.py) per ricerche istantanee, filtri YAML/badge/lacune, navigazione del grafo (neighbors, path, hubs) e sincronizzazione degli stati ad isole di Extended Graph."
argument-hint: "Inizializza, ricostruisci o interroga l'indice locale SQLite FTS5 + Grafo del mondo"
user-invocable: true
disable-model-invocation: false
---

# Skill: Indice Locale SQLite FTS5 + Grafo (`indice-vault`)

Questa skill gestisce lo strumento opzionale **`strumenti_indice/indice_vault.py`**: un indice deterministico locale basato su **SQLite FTS5** e grafo dei collegamenti Markdown, **a zero dipendenze esterne** (solo libreria standard Python 3) e ricostruibile in meno di `0,5 s`.

> **📌 Regola Aurea (Zero Allucinazioni)**: l'indice serve per **individuare rapidamente** file, sezioni, righe esatte (`#Lstart-Lend`), dipendenze e lacune. I file `.md` canonici restano **sempre** l'unica fonte di verità da leggere prima di citare o modificare lore.

> **🐍 Ambiente Python (`venv` / `uv`)**: `indice_vault.py` usa **solo la libreria standard di Python 3** e non richiede alcun pacchetto esterno. Se in futuro desideri installare utility Python ausiliarie o estendere gli strumenti locali, è consigliabile usare un package manager leggero come **`uv`** oppure il modulo standard **`python -m venv .venv`** per isolare le dipendenze; la cartella `.venv/` è già ignorata sia da `.gitignore` sia dall'indicizzatore.

---

## 1. Modalità Operative

### 1.1 `inizializza-indice`
Installa `strumenti_indice/` sia su **mondi nuovi** (richiamato da `init-mondo`) sia **retroattivamente su mondi già esistenti** (funziona anche senza Obsidian e senza frontmatter YAML):

1. Copia il template [`scripts/indice_vault.py`](./scripts/indice_vault.py) in `<mondo>/strumenti_indice/indice_vault.py` (**solo se non esiste già**; se il mondo possiede già uno script personalizzato con stati o esclusioni su misura, **non sovrascriverlo alla cieca**: confrontalo prima o migra esclusioni e stati in `strumenti_indice/isole_custom.json`).
2. Copia il template [`references/readme-strumenti-indice.md`](./references/readme-strumenti-indice.md) in `<mondo>/strumenti_indice/README.md`.
3. Proponi e, **solo previa conferma del Master**, aggiorna in modo **non distruttivo** `.gitignore` aggiungendo il blocco per la cache locale:
   ```gitignore
   # Indice locale SQLite FTS5 (cache pura ricostruibile) e venv opzionale
   strumenti_indice/*.db
   strumenti_indice/*.db.tmp
   strumenti_indice/__pycache__/
   .venv/
   ```
4. Se `.obsidian/` è presente nel mondo:
   - Aggiungi `"strumenti_indice/"` a `userIgnoreFilters` in `.obsidian/app.json` (merge non distruttivo, previa conferma).
   - Ricorda al Master che per nascondere `strumenti_indice/` anche dal File Explorer di Obsidian occorre aggiungerla al plugin **Hide Folders**.
5. Esegui la prima costruzione dell'indice:
   - Se `.obsidian/plugins/extended-graph/data.json` e `.obsidian/graph.json` esistono già:
     `python strumenti_indice/indice_vault.py build --sync-islands`
   - Altrimenti:
     `python strumenti_indice/indice_vault.py build`

### 1.2 `ricostruisci`
Ricostruisce la cache atomica `strumenti_indice/vault_index.db` e stampa il riepilogo metrico:

```bash
python strumenti_indice/indice_vault.py build
# oppure, se Extended Graph è attivo:
python strumenti_indice/indice_vault.py build --sync-islands
```

### 1.3 `interroga`
Usa l'indice in modalità **Index-First** prima di eseguire grep ampi o leggere `BIBBIA DELL'AMBIENTAZIONE.md`:

- **`status`**: freschezza del DB, numero file/sezioni/archi/tag/lacune, rilevamento Extended Graph e config custom.
- **`search <query>`**: ricerca full-text BM25 per sezione con output `#Lstart-Lend`, flag `[SEGRETO DM]` e riga `Conoscenza:`.
  - Filtri: `--tipo`, `--tomo`, `--area`, `--stato`, `--tag`, `--solo-master`, `--no-segreti`, `--include-bibbia`, `--limit`.
- **`filter`**: filtri strutturali istantanei su YAML/badge/tag/lacune.
  - Filtri: `--tipo`, `--tomo`, `--area`, `--stato`, `--tag` (ripetibile in AND), `--lacune`, `--non-convalidati`, `--modificati-post-audit`, `--solo-master`, `--limit`.
- **`neighbors <nodo>`**: collegamenti in entrata e in uscita pesati + vicini a 2 salti ordinati per ponti in comune (`--depth 1|2`, `--include-meta`, `--limit`).
- **`path <src> <dst>`**: percorso più breve BFS nel grafo canonico (`--no-sessioni`, `--include-meta`).
- **`hubs`**: classifica dei nodi più centrali (`--tipo`, `--include-meta`, `--limit`).

> Dopo ogni interrogazione, **apri sempre i file `.md` canonici** negli intervalli di riga `#Lstart-Lend` restituiti prima di citare fatti o proporre modifiche.

### 1.4 `sincronizza-isole`
Genera o aggiorna gli stati ad isole pinnati in `.obsidian/plugins/extended-graph/data.json` leggendo `vault_index.db` e i `colorGroups` di `.obsidian/graph.json`:

1. Verifica che esistano sia `.obsidian/graph.json` sia `.obsidian/plugins/extended-graph/data.json`.
2. Se il Master vuole stati personalizzati (es. mappe verticali, hub cittadini o arcipelaghi custom), consulta [`references/isole-extended-graph.md`](./references/isole-extended-graph.md) e crea/aggiorna `strumenti_indice/isole_custom.json`.
3. **Chiedi conferma al Master** prima di aggiornare `.obsidian/plugins/extended-graph/data.json` (il merge preserva sempre le altre impostazioni utente).
4. Esegui:
   ```bash
   python strumenti_indice/indice_vault.py sync-islands
   # oppure con config esplicita:
   python strumenti_indice/indice_vault.py sync-islands --config strumenti_indice/isole_custom.json
   ```

---

## 2. File della Skill

- [`scripts/indice_vault.py`](./scripts/indice_vault.py) — Script template generico Python 3 (zero dipendenze esterne).
- [`references/readme-strumenti-indice.md`](./references/readme-strumenti-indice.md) — Template di `<mondo>/strumenti_indice/README.md`.
- [`references/isole-extended-graph.md`](./references/isole-extended-graph.md) — Schema degli stati universali data-driven e formato di `strumenti_indice/isole_custom.json`.
