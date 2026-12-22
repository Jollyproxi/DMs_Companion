# Integrazione Obsidian Vault (`init-mondo`)

Riferimento operativo completo per configurare una cartella di mondo `DMs_Companion` come **Obsidian Vault** (Livello 1 *Obsidian-Ready* e Livello 2 *Obsidian-Enhanced*) sia su mondi nuovi sia su archivi **già esistenti**, mantenendo piena retrocompatibilità con i mondi che non attivano Obsidian (opt-in per singolo mondo), con GitHub e con la Regola Aurea (Zero Allucinazioni).

---

## 1. Sotto-flusso: Obsidianizzare un Mondo Già Esistente

Prima di creare o modificare file su un archivio già popolato, esegui una breve **intervista al Master** (usando lo strumento di domande strutturate dell'ambiente se disponibile, altrimenti in chat):

1. **Livello desiderato**: **Solo Livello 1** (*Obsidian-Ready*) oppure **Livello 1 + 2** (*Obsidian-Enhanced*).
2. **Strategia retroattiva (solo Livello 2)**:
   - Applicazione **retroattiva completa** (frontmatter YAML + callout collassabili DM su tutti i file canonici).
   - **Solo frontmatter YAML retroattivo** (callout DM solo progressivi).
   - **Solo progressiva** (nessuna riscrittura dei file esistenti; applicato solo a nuove creazioni e revisioni).
3. **Cartelle di supporto o generate da escludere**: oltre alle directory AI standard, chiedi quali cartelle specifiche del repository (es. audio, file generati, backup, script, Excalidraw) vanno aggiunte a `userIgnoreFilters` di `.obsidian/app.json`, e se lasciarle visibili nella barra laterale (solo escluse da Ricerca/Grafo) oppure nasconderle anche dal File Explorer (tramite plugin *Hide Folders*).
4. **Motore per `DASHBOARD_OBSIDIAN.md`**: **Obsidian Bases** (nativo, zero plugin esterni, modifica inline), **Dataview** (community plugin, consigliato per consultazione/lettura, con `dataviewjs` e `TASK`), oppure **entrambi**.
5. **`.gitignore` e parser locali**: chiedi se aggiornare `.gitignore` e se il repository usa parser Markdown o WebApp locali (in tal caso ricorda di rimuovere il frontmatter YAML prima del rendering Markdown → HTML).

### Gestione Sicura di `.obsidian/app.json`
- **Se `.obsidian/app.json` NON esiste**: crealo con il contenuto seguente:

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

- **Se esiste come oggetto vuoto `{}`** (caso tipico quando il Master apre la cartella in Obsidian prima di lanciare la procedura): segnalalo al Master e popolalo con le chiavi sopra previa conferma.
- **Se contiene già chiavi personalizzate**: **non sovrascriverlo mai**. Mostra o esegui un merge non distruttivo aggiungendo solo le chiavi consigliate mancanti.
- **Sottocartelle ricorrenti a qualsiasi profondità**: oltre ai path espliciti, Obsidian supporta espressioni regolari in `userIgnoreFilters`, ad esempio:
  `"/(^|\\/)<cartella>(\\/|$)/"` (es. per escludere tutte le sottocartelle di file generati o audio).

### Pattern `.gitignore` Consigliato

```gitignore
# Obsidian (versiona solo app.json e graph.json; ignora plugin, cache e stato UI locale)
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json

# Indice locale SQLite FTS5 opzionale (cache pura ricostruibile) e venv Python opzionale
strumenti_indice/*.db
strumenti_indice/*.db.tmp
strumenti_indice/__pycache__/
.venv/
```

### Checklist di Verifica Finale Automatica
Al termine della migrazione, esegui e riporta al Master:
1. Validità sintattica di tutti i frontmatter YAML generati/modificati.
2. Sincronizzazione 1:1 tra `verificato`/`modificato` nel frontmatter e il badge primario `> 🛡️` di testata.
3. `0` `[[wikilink]]` nei file del canone.
4. `0` link Markdown rotti introdotti.
5. Integrità di tutte le etichette `conoscenze-campagna` (nessuna etichetta alterata o inventata).
6. Nessuna fusione tra citazioni `> 🛡️` e callout `> [!warning]- Segreto DM`.

---

## 2. Standard Rigoroso del Frontmatter YAML (Livello 2)

Quando il Master attiva il **Livello 1 + 2**, registra la scelta nel `README.md` radice del mondo (es. `Modalità Obsidian: Livello 1 + 2 (YAML Frontmatter, Callout DM, Dashboard)`).

### Regole Fondamentali
1. **Date sempre come stringhe YAML quotate**:
   - `verificato: "AAAA-MM-GG"` oppure `"NON_CONVALIDATO"`
   - `modificato: "AAAA-MM-GG"` oppure `""`
   - Evita conflitti di tipo (*type mismatch*) in Obsidian Properties e garantisce ordinamenti e confronti affidabili sia in Bases sia in Dataview.
2. **Preservazione dello stato di audit nelle migrazioni strutturali**: aggiungere frontmatter YAML o incapsulare blocchi DM esistenti in callout **senza modificare la lore** **NON** deve avanzare la data `Modificato` (per non invalidare i file già `🟢 Verificati`).
3. **File esistenti senza badge `🛡️`**: impostare `verificato: "NON_CONVALIDATO"` e `modificato: ""` senza inventare date e senza iniettare badge `🛡️` che falserebbero `STATO_REVISIONE.md`.
4. **File con badge `🛡️` multipli (testata + sezioni)**: allineare il frontmatter al badge **primario di testata** del file.
5. **Eccezione Nomi Propri Collegati**: i valori dentro il frontmatter YAML (`--- ... ---`) sono esentati dalla regola dei link Markdown (mai link Markdown dentro il YAML).

### Schema Canonico Uniforme
- **Campi base obbligatori su tutti i file canonici**: `tipo`, `tomo` (`"radice"` oppure il nome della cartella del tomo, es. `"05_personaggi"`), `verificato`, `modificato`, `tags`.
- **Vocabolario controllato per `tipo`** (strettamente basato sui dieci tomi standard):
  `indice`, `bibbia`, `dashboard`, `cosmologia`, `geografia`, `regione`, `societa`, `diceria`, `usanza`, `festival`, `evento`, `legge`, `pg`, `pg_modulo`, `pg_originale`, `png`, `luogo`, `fazione`, `oggetto`, `campagna`, `sessione`, `calendario`, `cronologia`.
- **Campi opzionali consigliati**:
  - `titolo: "<Nome entità>"` sui file `README.md` che rappresentano entità canoniche (città, quartieri-cartella, nodi geografici in `06_luoghi/`, ecc.), in parallelo a `pg:` nei `README.md` dei dossier PG. Abbinata a `usePropertiesForName: ["titolo", "pg"]` in **Extended Graph**, evita nodi etichettati genericamente `"README"`.
- **Campi specifici per entità** (popolati **esclusivamente** da dati canonici attestati nel testo; `""` se ignoto o `[DA_DEFINIRE_MASTER]`):
  - `png`: `stato`, `area`, `luogo`, `fazione`, `campagna`
  - `pg` / `pg_modulo` / `pg_originale`: `pg`, `campagna`
  - `luogo`: `area`, `luogo_padre`
  - `oggetto`: `categoria`, `custode`
  - `diceria`: `stato` (+ tag di famiglia condiviso in `tags`)
  - `sessione`: `campagna`, `sessione` (intero)
- **`tags`**: lista YAML minuscola senza `#` e **senza prefissi numerici delle cartelle** (es. `cosmologia`, non `01_cosmologia`). Si integra direttamente con i tag gerarchici di `gestisci-tag` (`tipo/...`, `stato/...` e tag pilastro approvati dal Master).

```yaml
---
tipo: png
tomo: "05_personaggi"
verificato: "NON_CONVALIDATO"
modificato: "2026-12-22"
stato: attivo
area: ""
luogo: ""
fazione: ""
campagna: ""
tags:
  - tipo/png
  - stato/attivo
---
```

---

## 3. Standard Rigoroso dei Callout DM (`> [!warning]- Segreto DM`)

1. **Riga vuota obbligatoria** tra un badge `> 🛡️ *Verificato: ...*` e un callout `> [!warning]- Segreto DM`: senza riga vuota Markdown/Obsidian fondono le due citazioni rompendo il callout.
2. **Intestazioni e badge fuori dal callout**: titoli (`## Nota del Master`, `## Segreti & Ganci DM`, `## Spunti per il Dungeon Master`) e badge `> 🛡️` restano sempre esterni e visibili sopra il callout.
3. **Rispetto di `conoscenze-campagna` e Zero Allucinazioni**:
   - Non aggiungere mai `> **Conoscenza:** Solo Master` in automatico a sezioni che contengono sospetti dei PG, eventi già osservati o spunti ipotetici non confermati come segreti esclusivi del DM.
   - Mantieni sempre **fuori** dal callout DM e inalterati i fatti con etichetta `> **Conoscenza:** PG — ...` o `Party — ...`.
   - Nelle sezioni miste (es. `## Statuto Giuridico & Spunti per il DM`), incapsula nel callout solo i punti o paragrafi esplicitamente riservati al DM (es. `* **Gancio DM ...**`).
   - Non collassare sezioni che contengono solo collegamenti incrociati pubblici o placeholder `[DA_DEFINIRE_MASTER]`.

Esempio corretto:

```markdown
## Segreti & Ganci DM

> 🛡️ *Verificato: 2026-12-22 | Modificato: 2026-12-22*

> [!warning]- Segreto DM
> **Conoscenza:** Solo Master
> Testo del segreto noto solo al Dungeon Master.
```

---

## 4. Template `DASHBOARD_OBSIDIAN.md` (Dataview & Bases)

Crea `DASHBOARD_OBSIDIAN.md` nella radice del mondo scegliendo il motore preferito dal Master (Dataview, Obsidian Bases, o entrambi).

### A. Template Dataview (lettura/consultazione)
*(Richiede il community plugin **Dataview**; per il blocco `dataviewjs` abilita **Enable JavaScript Queries** nelle impostazioni di Dataview.)*

````markdown
# Dashboard Obsidian del Master

> 🛡️ *Verificato: [DATA_ODIERNA] | Modificato: [DATA_ODIERNA]*

## Indici Rapidi
- [Bibbia dell'Ambientazione](BIBBIA%20DELL'AMBIENTAZIONE.md)
- [Stato di Revisione](STATO_REVISIONE.md)
- [Registro Tag](REGISTRO_TAG.md)
- [Cronologia e Timeline](10_timeline/README.md) · [Esportazioni Markwhen](10_timeline/esportazioni/README.md)

## Modificate Post-Audit
```dataview
TABLE tipo, tomo, verificato, modificato
FROM ""
WHERE string(verificato) != "NON_CONVALIDATO" AND date(verificato) AND date(modificato) AND date(modificato) > date(verificato)
SORT modificato DESC
```

## Non Convalidate
```dataview
TABLE tipo, tomo, modificato
FROM ""
WHERE string(verificato) = "NON_CONVALIDATO"
SORT file.path ASC
```

## PG, PNG e Sessioni
```dataview
TABLE pg, campagna, verificato
FROM "05_personaggi"
WHERE tipo = "pg" OR tipo = "pg_modulo"
SORT campagna ASC, file.name ASC
```

```dataview
TABLE area, luogo, fazione, stato, campagna
FROM "05_personaggi"
WHERE tipo = "png"
SORT area ASC, luogo ASC, file.name ASC
```

```dataview
TABLE campagna, sessione, modificato
FROM "09_cronache"
WHERE tipo = "sessione"
SORT campagna ASC, sessione DESC
```

## Oggetti Magici, Luoghi e Dicerie
```dataview
TABLE categoria, custode, verificato
FROM ""
WHERE tipo = "oggetto"
SORT file.name ASC
```

```dataview
TABLE area, luogo_padre, verificato
FROM "06_luoghi"
WHERE tipo = "luogo"
SORT area ASC, file.name ASC
```

```dataview
TABLE stato, tags
FROM "03_societa_e_politica"
WHERE tipo = "diceria"
SORT file.name ASC
```

## Lacune Aperte `[DA_DEFINIRE_MASTER]` (richiede Enable JavaScript Queries)
```dataviewjs
const hits = [];
for (const page of dv.pages('""')) {
  const file = app.vault.getAbstractFileByPath(page.file.path);
  if (!file) continue;
  const text = await app.vault.cachedRead(file);
  const count = (text.match(/\[DA_DEFINIRE_MASTER/g) || []).length;
  if (count > 0) hits.push([page.file.link, page.tipo ?? "", count]);
}
hits.sort((a, b) => b[2] - a[2]);
dv.table(["Scheda", "Tipo", "Lacune"], hits);
```

## Attività Aperte (`- [ ]`)
```dataview
TASK
FROM "09_cronache" OR "05_personaggi"
WHERE !completed
GROUP BY file.link
```
````

### B. Template Obsidian Bases (nativo, zero plugin esterni)

````markdown
## Stato di Audit (Obsidian Bases)
```base
views:
  - type: table
    name: Modificate Post-Audit
    filters:
      and:
        - verificato != "NON_CONVALIDATO"
        - modificato != ""
        - date(note.modificato) > date(note.verificato)
    order:
      - file.name
      - tipo
      - tomo
      - verificato
      - modificato
    sort:
      - property: modificato
        direction: DESC
  - type: table
    name: Non Convalidate
    filters:
      and:
        - verificato == "NON_CONVALIDATO"
    order:
      - file.name
      - tipo
      - tomo
      - modificato
    sort:
      - property: file.name
        direction: ASC
```

## PNG per Area e Luogo (Obsidian Bases)
```base
filters:
  and:
    - tipo == "png"
views:
  - type: table
    name: Tutti i PNG
    order:
      - file.name
      - area
      - luogo
      - fazione
      - stato
      - campagna
    sort:
      - property: area
        direction: ASC
```
````

---

## 5. Tag Gerarchici, Gruppi del Grafo e Timeline Markwhen

- **Tag e Graph View (`gestisci-tag`)**: gestisce i tag gerarchici esclusivamente nel frontmatter YAML (`tags:`), mantiene `REGISTRO_TAG.md` nella radice del Vault e sincronizza i `colorGroups` in `.obsidian/graph.json` senza sovrascrivere le altre preferenze (tag pilastro sempre sopra i tag strutturali generici).
- **Timeline Markwhen (`10_timeline/`)**: i file `.mw` si possono aprire direttamente in Obsidian col plugin **Markwhen** (oltre a generare export in `esportazioni/` via `timeline-markwhen` → `esporta-mw`). Imposta `timeline.center` e `timeline.ranges` nell'header YAML con la data del mondo corrente così i pulsanti del plugin centrano la vista su quella data anziché su oggi.

---

## 6. Plugin Obsidian Consigliati e Impostazioni Anti-Conflitto

| Plugin | Tipo | Impostazione consigliata / Nota anti-conflitto |
| :--- | :--- | :--- |
| **Obsidian Bases** | Core (nativo) | Alternativa zero-plugin a Dataview; modifica inline delle proprietà. |
| **Dataview** | Community | Ottimo in consultazione; attiva *Enable JavaScript Queries* solo per il conteggio `dataviewjs`. |
| **Extended Graph** | Community | Forme geometriche per `tipo`, nomi leggibili (`titolo`/`pg`), filtri proprietà in legenda e stati ad isole pinnati (`pinNodes`) sincronizzabili con `indice_vault.py sync-islands`. |
| **Hide Folders** | Community | Nasconde cartelle dal File Explorer (distinto da `userIgnoreFilters` di `app.json`, che esclude solo da Ricerca/Grafo). Includi `strumenti_indice` se vuoi nasconderla anche dalla barra laterale. |
| **Folder Notes** | Community | *Inside folder*, template `README` (casing rigoroso `README.md`), *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*. Nota: *Use wikilinks* riguarda solo i blocchi `folder-overview`. |
| **Omnisearch** | Community | Ricerca istantanea su tutto il Vault; consiglia `ignoreDiacritics: true` (utile per nomi con accenti/diacritici) e `excerptSkipFrontmatter: true`. |
| **Hover Editor** | Community | Anteprima ed editing rapido sui link senza perdere la scheda corrente. |
| **Markwhen** | Community | Visualizzazione diretta dei sorgenti `.mw` di `10_timeline/markwhen/`. |
| **Iconize** | Community | Icone Lucide native (`Li...`) uniformi sui 10 tomi e sui file master radice (`README.md`, `DASHBOARD_OBSIDIAN.md`, `BIBBIA DELL'AMBIENTAZIONE.md`, `STATO_REVISIONE.md`). |
| **Style Settings** (+ *ITS Theme*) | Community | Tema TTRPG leggibile al tavolo; personalizzabile senza alterare i file `.md`. |
| **Excalidraw** | Community | Mappe e schemi in una cartella dedicata fuori dalla radice (da escludere dai controlli file orfani). |
| **Obsidian Git** | Community | Imposta **auto-commit e auto-push su OFF** quando usi agenti AI sul medesimo workspace per evitare conflitti. |

### 6.1 Graph View Nativo (`.obsidian/graph.json`) e Segnalibri (`.obsidian/bookmarks.json`)
- **Query compatta di default** (esclude rumore strutturale):
  `-tag:#tipo/indice -tag:#tipo/dashboard -tag:#tipo/bibbia -tag:#tipo/pg-originale -tag:#tipo/pg-modulo -tag:#tipo/campagna`
- **Pulizia**: `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`.
- **Pesi, forze e misure collaudate (fisica libera)**: `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`.
- **Segnalibri sottografici**: le query pronte (vedi `REGISTRO_TAG.md`) possono essere salvate in `.obsidian/bookmarks.json` con merge non distruttivo.

### 6.2 Configurazione Consigliata di **Extended Graph** (`extended-graph`)
- **Attivazione pulita ("zero archi arcobaleno")**:
  - `enableFeatures.graph`: `auto-enabled: true`, `shapes: true`, `focus: true`, `names: true`, `properties: true`, `folders: true`; **`tags: false`**, **`links: false`**, **`linksSameColorAsNode: false`**, **`arrows: false`**, **`imagesFromProperty: false`**, **`imagesFromEmbeds: false`**.
  - `enableFeatures.localgraph`: analogo con `folders: false`.
- **Filtri laterali a proprietà puliti**: `additionalProperties`: `tipo`, `<area/macroarea>`, `tomo`, `stato` (`graph: true`, `localgraph: true`). In `interactiveSettings`: **`showOnGraph: false`**, `enableByDefault: true`, `collapsedLegendRows: ["tipo", "<area>", "tomo", "stato"]`.
- **Forme geometriche (`shapeQueries` su `tipo`)**: `star5` (`pg`), `diamond` (`png`), `square` (`luogo|regione|<macroarea>`), `hexagon` (`fazione`), `triangle` (`oggetto`), `pentagon` (`sessione`), `octagon` (`legge|mandato`), `circle` (fallback).
- **Nomi leggibili & focus**: `usePropertiesForName: ["titolo", "pg"]`, `showOnlyFileName: true`, `noExtension: true`, `addBackgroundToName: true`, `showNamesWhenNeighborHighlighted: true`, `focusScaleFactor: 1.8`, `zoomFactor: 2`, `highlightOpenNodes: true`, `showPinIcon: false`, `maxNodes: max(500, N*2)`.
- **Fisica per Stati ad Isole pinnati (`pinNodes`)**: `centerStrength: 0.0`, `repelStrength: 2`, `linkStrength: 0.05`, `linkDistance: 250`.
  - Viste dense/arcipelaghi: `nodeSizeMultiplier: 1.6`, `lineSizeMultiplier: 0.60–0.65`, `textFadeMultiplier: -0.3`, `showOrphans: false`.
  - Viste medie (PG, trame, campagna): `nodeSizeMultiplier: 1.7–1.8`, `lineSizeMultiplier: 0.75–0.80`, `textFadeMultiplier: -0.6` a `-0.8`.
  - Viste focus ridotte (Fazioni, Geopolitica, Segreti DM): `nodeSizeMultiplier: 1.9–2.0`, `lineSizeMultiplier: 0.80–0.90`, `textFadeMultiplier: -1.5` a `-2.0`, `showOrphans: true`.
- **Layout deterministico e stati data-driven**: con `strumenti_indice/indice_vault.py sync-islands` (skill `indice-vault`), le isole usano spirale aurea, attrazione leggera (20 iter.) e repulsione anti-sovrapposizione con hub clearance proporzionale al grado (60 iter.), più override opzionale via `strumenti_indice/isole_custom.json`.

> **Nota per WebApp / parser Markdown locali**: se il repository alimenta anche un sito statico o un parser locale, ricorda di rimuovere il blocco frontmatter YAML (`--- ... ---`) prima del rendering Markdown → HTML.
