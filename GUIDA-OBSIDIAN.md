# Usare DMs_Companion con Obsidian

**Obsidian** è il tuo schermo del Master (lettura al tavolo, Graph View, backlink, Canvas, consultazione da tablet o telefono). **DMs_Companion** è l'Archivista di Campagna AI che trasforma appunti grezzi, trascrizioni e idee in un Vault ordinato, collegato e fedele al canone (zero allucinazioni).

Entrambi lavorano sulla **stessa identica cartella locale** di file `.md`: nessun lock-in, nessuna esportazione proprietaria e **nessun obbligo di usare Git**.

* Guida generale e catalogo delle 16 skill: [GUIDA-UTILIZZO.md](GUIDA-UTILIZZO.md)

---

## 1. Come Funziona (Due App sulla Stessa Cartella)

Obsidian è un'app locale per note in Markdown: di per sé **non** include un agente AI integrato e non legge nativamente `AGENTS.md` o `.agents/skills/`. Il flusso più semplice e completo al 100% consiste nell'usare **due app puntate sulla stessa cartella del Vault**:

1. **Obsidian** — tieni aperto il tuo mondo come Vault per leggere schede, esplorare il Graph View, tenere chiusi i segreti DM al tavolo e consultare le dashboard.
2. **Un'app AI compatibile con Agent Skills** — apri **la stessa identica cartella** in **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode** o **Gemini CLI** per eseguire tutte le 16 skill dell'Archivista (`init-mondo`, `verbale-sessione`, `dossier-personaggio`, `audit-passo-passo`, `gestisci-tag`, ecc.).

Ogni modifica salvata dall'Archivista su disco si aggiorna in tempo reale dentro Obsidian.

---

## 2. Configurazione Rapida Senza Git

1. Scarica da [GitHub Releases](https://github.com/Jollyproxi/DMs_Companion/releases) il file ZIP per la tua lingua e la tua app AI (es. `DMs_Companion-it-antigravity.zip`, `DMs_Companion-it-cursor.zip`, `DMs_Companion-it-copilot.zip`) — oppure scarica lo ZIP del branch `it` da GitHub.
2. Estrai il contenuto **incluse le cartelle nascoste** (`.agents/`, `.github/`, `.claude/`, `.codex/`) nella radice della cartella del tuo Vault Obsidian (o in una cartella vuota per un nuovo mondo).
3. Apri quella cartella in **Obsidian** (*Apri cartella come vault*) e apri **la stessa cartella** nella tua app AI.
4. Avvia `/init-mondo` (o chiedi in chat all'Archivista di inizializzare il mondo) e scegli **Livello 1** oppure **Livello 1 + 2** alla domanda su Obsidian.

---

## 3. Livello 1 — Obsidian-Ready (Compatibilità Base)

Attivando il **Livello 1** in `init-mondo` (oppure impostandolo a mano in Obsidian), bastano tre impostazioni per tenere allineati Vault e Archivista:

| Impostazione | Valore | Perché |
| :--- | :--- | :--- |
| **Usa `[[Wikilink]]`** (`useMarkdownLinks: true`) | **OFF** | Mantiene i link Markdown relativi standard `[Nome](percorso/relativo/file.md)`, letti nativamente da Graph View, backlink, GitHub e da ogni AI. |
| **Formato nuovi link** (`newLinkFormat`) | **Percorso relativo al file** | Anche i link scritti a mano in Obsidian rispettano le regole dell'Archivista. |
| **File esclusi** (`userIgnoreFilters`) | `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` | Evita che i file tecnici dell'AI sporchino ricerca, backlink e Graph View. |

Se nel tuo Vault esiste già `.obsidian/app.json`, `init-mondo` **non sovrascrive mai** le tue impostazioni: ti mostra solo le chiavi consigliate da aggiungere (oppure popola un file `{}` vuoto previa conferma).

Per gli **archivi già popolati**, `init-mondo` include il sotto-flusso dedicato **Obsidianizzare un Mondo Esistente** (intervista preliminare, merge sicuro di `app.json`, `.gitignore`, migrazione non distruttiva YAML/callout senza avanzare `Modificato` e verifica finale automatica). Pattern `.gitignore` consigliato:

```gitignore
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json
```

---

## 4. Livello 2 — Obsidian-Enhanced (Funzioni per il Tavolo)

Se attivi anche il **Livello 1 + 2**, l'Archivista applica convenzioni pensate apposta per Obsidian (registrando la scelta nel `README.md` radice del mondo):

* **YAML Frontmatter (Properties) sincronizzato con i badge `🛡️`**: Proprietà opzionali in testa alle schede (`tipo`, `verificato`, `modificato`, `stato`, `fazione`, `luogo`, `campagna`, `tags`) sempre allineate con il badge visibile `> 🛡️ *Verificato: ... | Modificato: ...*`, per creare tabelle e filtri con **Obsidian Bases** o **Dataview**.
* **Callout collassabili per i Segreti DM**: I blocchi solo Master usano `> [!warning]- Segreto DM` (chiusi di default al tavolo in Obsidian, leggibili su GitHub) conservando le etichette di `conoscenze-campagna`.
* **Tag gerarchici e gruppi del Graph View (`gestisci-tag`)**: Tag esclusivamente nel frontmatter YAML (strutturali `tipo/`, `stato/` più tag pilastro approvati dal Master come `png/<slug>`, `pg/<slug>`, `trama/<slug>`), registro canonico `REGISTRO_TAG.md` alla radice e sincronizzazione sicura di `colorGroups` in `.obsidian/graph.json` (con i tag pilastro ordinati sopra quelli strutturali).
* **Dashboard iniziale (`DASHBOARD_OBSIDIAN.md`)**: Template pronti per **Obsidian Bases** (nativo, zero plugin, modifica inline) e **Dataview** (query DQL sicure, conteggio live `dataviewjs` delle lacune `[DA_DEFINIRE_MASTER]` e liste `TASK`).
* **Mermaid e Markwhen**: I diagrammi Mermaid dei ganci PG nei verbali si renderizzano nativamente in Obsidian; apri i file `.mw` col plugin **Markwhen** (impostando `timeline.center` / `timeline.ranges` alla data del mondo) oppure collega gli export `.html` / `.svg` in `10_timeline/esportazioni/`.

### Plugin Consigliati (Impostazioni Anti-Conflitto)
- **Obsidian Bases** (nativo) oppure **Dataview** (attiva *Enable JavaScript Queries* per `dataviewjs`).
- **Hide Folders** (nasconde cartelle nella barra laterale; distinto da `userIgnoreFilters` di `app.json`).
- **Folder Notes** (*Inside folder*, template `README`, casing rigoroso `README.md`, *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*).
* **16 skill modulari**: oltre a `gestisci-tag`, la nuova skill **`indice-vault`** gestisce l'indice locale SQLite FTS5 + Grafo (`strumenti_indice/indice_vault.py`, zero dipendenze Python 3, utile anche senza Obsidian; per eventuali strumenti Python ausiliari usa `uv` o `python -m venv .venv`).
* **Extended Graph e segnalibri sottografici**: forme geometriche per `tipo`, proprietà opzionale `titolo:` nei `README.md` di entità, pesi/forze collaudati per `.obsidian/graph.json`, segnalibri in `.obsidian/bookmarks.json` e stati ad isole pinnati sincronizzabili con `indice_vault.py sync-islands`.
* **Omnisearch**, **Hover Editor**, **Markwhen**, **Iconize** (Lucide `Li...` uniformi), **Style Settings** (+ *ITS Theme*).
* Per **Omnisearch** consiglia `ignoreDiacritics: true` e `excerptSkipFrontmatter: true`; per **Hide Folders** ricorda di aggiungere `strumenti_indice` se vuoi nasconderla dal File Explorer.
- **Excalidraw** (cartella dedicata fuori dalla radice) e **Obsidian Git** (**auto-commit / auto-push OFF** insieme agli agenti AI).

---

## 5. FAQ per Utenti Obsidian

* **Posso usare le 16 skill *dentro* Obsidian con un plugin di chat/RAG?**
  I normali plugin chat/RAG di Obsidian (ricerca semantica o chat con le note) sono utili per fare domande sul testo, ma **non** leggono né eseguono automaticamente `.agents/skills/*/SKILL.md` o `AGENTS.md`. Per avere le interviste guidate e gli audit notarili dentro la sidebar di Obsidian servirebbe un plugin wrapper/terminale collegato a Claude Code, OpenCode o un motore agente analogo; con il flusso **Due App sulla stessa cartella** invece hai subito il 100% delle funzionalità.
* **Posso collegare un abbonamento AI consumer (es. Claude Pro/Max, Google Antigravity) dentro un plugin di terze parti in Obsidian?**
  **No — evita di collegare token OAuth di abbonamenti consumer in plugin di terze parti**, perché potrebbe violare i TOS dei provider. Usa invece gli strumenti ufficiali sul workspace (flusso Due App), modelli locali oppure API key ufficiali.
* **Posso sincronizzare il Vault su tablet o smartphone per giocare al tavolo?**
  Sì. Obsidian Sync, iCloud, Syncthing o OneDrive sincronizzano normalmente i file `.md`; l'app AI ti serve solo sul PC quando prepari o verbalizzi le sessioni.
* **`valida-struttura` segnala errori per `.obsidian/` o `DASHBOARD_OBSIDIAN.md`?**
  No. `.obsidian/`, `GUIDA-OBSIDIAN.md`, `DASHBOARD_OBSIDIAN.md` e `REGISTRO_TAG.md` sono esclusi dai falsi positivi sui file orfani; in più, quando `.obsidian/` è presente, `valida-struttura` può segnalare eventuali `[[wikilink]]` sfuggiti, date YAML/`🛡️` disallineate o scostamenti tra tag e registro.
