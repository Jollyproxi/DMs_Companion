# Integrazione Obsidian Vault (`init-mondo`)

Riferimento operativo per configurare una cartella di mondo `DMs_Companion` anche come **Obsidian Vault** (Livello 1 *Obsidian-Ready* e Livello 2 *Obsidian-Enhanced*) senza compromettere la compatibilità con GitHub e gli altri harness AI.

---

## 1. Livello 1 — Configurazione Starter `.obsidian/app.json`

Quando il Master sceglie **Livello 1** (o **Livello 1 + 2**), verifica prima se `.obsidian/app.json` esiste già:

- **Se `.obsidian/app.json` NON esiste**: crea `.obsidian/app.json` con il contenuto seguente:

```json
{
  "useMarkdownLinks": true,
  "newLinkFormat": "relative",
  "userIgnoreFilters": [
    ".agents/",
    ".github/",
    ".claude/",
    ".codex/",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "docs/DMs_Companion/"
  ]
}
```

- **Se `.obsidian/app.json` ESISTE già**: **non sovrascriverlo mai**. Mostra al Master le chiavi consigliate da unire manualmente (o tramite Impostazioni → *Files and links* in Obsidian):
  - `useMarkdownLinks`: `true` (*Use [[Wikilinks]]* = OFF, per mantenere i link Markdown standard `[Nome](percorso/relativo/file.md)`).
  - `newLinkFormat`: `"relative"` (*New link format* = *Relative path to file*).
  - `userIgnoreFilters`: includere `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` così i file di servizio AI non sporcano ricerca, backlink e Graph View.

---

## 2. Livello 2 — Funzionalità Obsidian-Enhanced (Opzionale)

Se il Master attiva il **Livello 1 + 2**, registra la scelta nel `README.md` radice del mondo (es. `Modalità Obsidian: Livello 1 + 2 (YAML Frontmatter, Callout DM, Dashboard)`).

### A. YAML Frontmatter (Properties) sincronizzato con i badge `🛡️`
- Il frontmatter YAML è **opt-in per singolo mondo**. Quando attivo, le nuove schede e le schede revisionate possono includere in testa:

```yaml
---
tipo: png
verificato: NON_CONVALIDATO
modificato: 2026-12-15
stato: attivo
fazione: ""
luogo: ""
campagna: ""
tags:
  - png
---
```

*(Adatta i campi pertinenti al tomo: `tipo` tra `pg`, `png`, `luogo`, `fazione`, `oggetto`, `usanza`, `festival`, `evento`, `legge`, `sessione`, `indice`, ecc.)*

- **Regola di sincronizzazione**: le date `verificato` e `modificato` nel frontmatter YAML devono restare **sempre allineate** al badge visibile `> 🛡️ *Verificato: AAAA-MM-GG | Modificato: AAAA-MM-GG*` (e con le etichette di `conoscenze-campagna` quando applicabili).
- **Eccezione Nomi Propri Collegati**: i valori dentro il blocco frontmatter YAML (`--- ... ---`) sono esentati dalla regola dei link Markdown (come stabilito in `AGENTS.md`), perché Obsidian non renderizza link Markdown nelle Properties standard o usa valori testuali/tag per filtri e viste.

### B. Callout collassabili per i Segreti del Master
Per i blocchi riservati al Master (es. in `06_ganci_e_segreti_dm.md`, schede PNG o verbali), usa i callout collassabili compatibili con Obsidian mantenendo eventuali etichette di `conoscenze-campagna`:

```markdown
> [!warning]- Segreto DM
> **Conoscenza:** Solo Master
> Testo del segreto noto solo al Dungeon Master.
```

Il suffisso `-` dopo `[!warning]` rende il blocco chiuso di default al tavolo in Obsidian, restando leggibile in chiaro su GitHub e in qualsiasi altro editor Markdown.

### C. Dashboard Obsidian Starter (Opzionale)
Su richiesta (o all'avvio con Livello 1 + 2), puoi creare nella radice del mondo `DASHBOARD_OBSIDIAN.md` con viste pronte per **Obsidian Bases** / **Dataview** e collegamenti rapidi agli export HTML di `10_timeline/esportazioni/`:

```markdown
# Dashboard Obsidian del Master

> 🛡️ *Verificato: [DATA_ODIERNA] | Modificato: [DATA_ODIERNA]*

Vista di supporto per consultazione al tavolo (richiede il core plugin **Bases** oppure il community plugin **Dataview** per le query dinamiche).

## Indici Rapidi
- [Bibbia dell'Ambientazione](BIBBIA%20DELL'AMBIENTAZIONE.md)
- [Stato di Revisione](STATO_REVISIONE.md)
- [Cronologia e Timeline](10_timeline/README.md) · [Esportazioni Markwhen](10_timeline/esportazioni/README.md)

## Esempio Query Dataview — Schede Non Convalidate o Modificate Post-Audit
```dataview
TABLE tipo, verificato, modificato
FROM ""
WHERE verificato = "NON_CONVALIDATO" OR (modificato > verificato)
SORT modificato DESC
```

## Esempio Query Dataview — PNG per Luogo e Fazione
```dataview
TABLE luogo, fazione, stato
FROM "05_personaggi"
WHERE tipo = "png"
SORT file.name ASC
```
```

### D. Timeline Markwhen in Obsidian (`10_timeline/esportazioni/`)
- I sorgenti `.mw` restano in `10_timeline/markwhen/`.
- Quando vengono generati export `.html` o `.svg` in `10_timeline/esportazioni/` (via `timeline-markwhen` → `esporta-mw`), collegali con normali link Markdown dalle note del Vault o dall'indice `10_timeline/esportazioni/README.md`.
