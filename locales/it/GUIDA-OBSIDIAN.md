# Usare DMs_Companion con Obsidian

**Obsidian** è il tuo schermo del Master (lettura al tavolo, Graph View, backlink, Canvas, consultazione da tablet o telefono). **DMs_Companion** è l'Archivista di Campagna AI che trasforma appunti grezzi, trascrizioni e idee in un Vault ordinato, collegato e fedele al canone (zero allucinazioni).

Entrambi lavorano sulla **stessa identica cartella locale** di file `.md`: nessun lock-in, nessuna esportazione proprietaria e **nessun obbligo di usare Git**.

* Guida generale e catalogo delle 14 skill: [GUIDA-UTILIZZO.md](GUIDA-UTILIZZO.md)

---

## 1. Come Funziona (Due App sulla Stessa Cartella)

Obsidian è un'app locale per note in Markdown: di per sé **non** include un agente AI integrato e non legge nativamente `AGENTS.md` o `.agents/skills/`. Il flusso più semplice e completo al 100% consiste nell'usare **due app puntate sulla stessa cartella del Vault**:

1. **Obsidian** — tieni aperto il tuo mondo come Vault per leggere schede, esplorare il Graph View, tenere chiusi i segreti DM al tavolo e consultare le dashboard.
2. **Un'app AI compatibile con Agent Skills** — apri **la stessa identica cartella** in **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode** o **Gemini CLI** per eseguire tutte le 14 skill dell'Archivista (`init-mondo`, `verbale-sessione`, `dossier-personaggio`, `audit-passo-passo`, ecc.).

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

Se nel tuo Vault esiste già `.obsidian/app.json`, `init-mondo` **non sovrascrive mai** le tue impostazioni: ti mostra solo le chiavi consigliate da aggiungere.

---

## 4. Livello 2 — Obsidian-Enhanced (Funzioni per il Tavolo)

Se attivi anche il **Livello 1 + 2**, l'Archivista applica convenzioni pensate apposta per Obsidian (registrando la scelta nel `README.md` radice del mondo):

* **YAML Frontmatter (Properties) sincronizzato con i badge `🛡️`**: Proprietà opzionali in testa alle schede (`tipo`, `verificato`, `modificato`, `stato`, `fazione`, `luogo`, `campagna`, `tags`) sempre allineate con il badge visibile `> 🛡️ *Verificato: ... | Modificato: ...*`, per creare tabelle e filtri con **Obsidian Bases** o **Dataview**.
* **Callout collassabili per i Segreti DM**: I blocchi solo Master usano `> [!warning]- Segreto DM` (chiusi di default al tavolo in Obsidian, leggibili su GitHub) conservando le etichette di `conoscenze-campagna`.
* **Dashboard iniziale (`DASHBOARD_OBSIDIAN.md`)**: Viste pronte per trovare subito schede non convalidate o modificate post-audit e PNG divisi per luogo e fazione.
* **Mermaid e Markwhen**: I diagrammi Mermaid dei ganci PG nei verbali si renderizzano nativamente in Obsidian; gli export `.html` / `.svg` in `10_timeline/esportazioni/` possono essere collegati dalle note del Vault.

---

## 5. FAQ per Utenti Obsidian

* **Posso usare le 14 skill *dentro* Obsidian con un plugin di chat/RAG?**
  I normali plugin chat/RAG di Obsidian (ricerca semantica o chat con le note) sono utili per fare domande sul testo, ma **non** leggono né eseguono automaticamente `.agents/skills/*/SKILL.md` o `AGENTS.md`. Per avere le interviste guidate e gli audit notarili dentro la sidebar di Obsidian servirebbe un plugin wrapper/terminale collegato a Claude Code, OpenCode o un motore agente analogo; con il flusso **Due App sulla stessa cartella** invece hai subito il 100% delle funzionalità.
* **Posso sincronizzare il Vault su tablet o smartphone per giocare al tavolo?**
  Sì. Obsidian Sync, iCloud, Syncthing o OneDrive sincronizzano normalmente i file `.md`; l'app AI ti serve solo sul PC quando prepari o verbalizzi le sessioni.
* **`valida-struttura` segnala errori per `.obsidian/` o `DASHBOARD_OBSIDIAN.md`?**
  No. `.obsidian/`, `GUIDA-OBSIDIAN.md` e `DASHBOARD_OBSIDIAN.md` sono esclusi dai falsi positivi sui file orfani; in più, quando `.obsidian/` è presente, `valida-struttura` può segnalare eventuali `[[wikilink]]` sfuggiti o date YAML/`🛡️` disallineate.
