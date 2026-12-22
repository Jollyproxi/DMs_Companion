# Registro Tag e Gruppi Colore Graph View (`gestisci-tag`)

Riferimento operativo e template canonici per **`REGISTRO_TAG.md`** (radice del Vault) e per la configurazione **`colorGroups`** in **`.obsidian/graph.json`**.

---

## 1. Template di `REGISTRO_TAG.md`

```markdown
# Registro Canonico dei Tag

> 🛡️ *Verificato: NON_CONVALIDATO | Modificato: AAAA-MM-GG*

Tassonomia ufficiale dei tag YAML del mondo per filtri, **Obsidian Bases / Dataview** e gruppi colore del **Graph View** (`.obsidian/graph.json`).

> **Regole rapide**: tag solo nel frontmatter YAML (`tags:`), senza `#`, solo minuscole e slug con trattini. I tag pilastro vengono aggiunti solo per entità/temi chiave approvati dal Master.

---

## 1. Prefissi Strutturali

| Prefisso | Significato | Valori ammessi / esempi |
| :--- | :--- | :--- |
| `tipo/` | Tipologia canonica della scheda | `tipo/pg`, `tipo/png`, `tipo/luogo`, `tipo/fazione`, `tipo/oggetto`, `tipo/usanza`, `tipo/festival`, `tipo/evento`, `tipo/legge`, `tipo/sessione`, `tipo/regione`, `tipo/popolo`, `tipo/indice` |
| `stato/` | Stato operativo o narrativo | `stato/attivo`, `stato/inattivo`, `stato/defunto`, `stato/risolto`, `stato/in-corso`, `stato/segreto`, `stato/archiviato` |
| `conoscenza/` | Sintesi visiva dell'accesso (non sostituisce `conoscenze-campagna`) | `conoscenza/solo-master`, `conoscenza/party`, `conoscenza/comune` |
| `campagna/` | Campagna di appartenenza | `campagna/<slug-campagna>` |

---

## 2. Prefissi Custom del Master

| Prefisso | Significato | Esempio |
| :--- | :--- | :--- |
| *(nessuno al momento)* | — | — |

---

## 3. Tag Pilastro Approvati

Elenco dei soli tag specifici approvati per raggruppare nel Graph View ciò che ruota attorno a PNG, PG, fazioni, luoghi, trame o archi chiave.

| Tag | Categoria | Scheda canonica | Significato / Criterio di assegnazione | Colore Graph (Hex) |
| :--- | :--- | :--- | :--- | :--- |
| `png/esempio-antagonista` | PNG chiave | `[Nome PNG](percorso/file.md)` | Esempio: sostituire con un vero PNG pilastro approvato dal Master | `#E74C3C` |
| `trama/esempio-indagine` | Trama | `[Nome Trama o Verbale](percorso/file.md)` | Esempio: sostituire con una vera linea narrativa approvata dal Master | `#E84393` |

---

## 4. Ordine di Priorità in `.obsidian/graph.json`

Nel Graph View di Obsidian vince la **prima regola** di `colorGroups` che corrisponde al nodo:

1. **Tag pilastro e custom** (`png/...`, `pg/...`, `trama/...`, `arco/...`, `fazione/...`, `luogo/...`).
2. **Tag di stato/campagna** (se colorati esplicitamente).
3. **Tag strutturali generici** (`tipo/...`).

---

## 5. Sottografici Obsidian (Query Pronte per Graph View & Segnalibri)

Copia queste query nella barra di ricerca del Graph View oppure salvale come segnalibri di ricerca in `.obsidian/bookmarks.json` (merge non distruttivo):

| Vista | Query Graph View |
| :--- | :--- |
| **Globale compatto** | `-tag:#tipo/indice -tag:#tipo/dashboard -tag:#tipo/bibbia -tag:#tipo/pg-originale -tag:#tipo/pg-modulo -tag:#tipo/campagna` |
| **Costellazione PG** | `tag:#tipo/pg OR tag:#tipo/sessione OR tag:#tipo/png` |
| **Trame attive** | `tag:#trama/` |
| **Fazioni e Macro-aree** | `tag:#tipo/fazione OR tag:#tipo/regione OR tag:#tipo/geografia` |
| **Solo Fazioni** | `tag:#tipo/fazione` |
| **Solo Segreti DM** | `tag:#conoscenza/solo-master` |
```

---

## 2. Schema di `.obsidian/graph.json` (`colorGroups`)

In Obsidian ogni gruppo colore del Graph View è un oggetto JSON con due campi obbligatori:

```json
{
  "query": "tag:#<tag>",
  "color": {
    "a": 1,
    "rgb": 15158332
  }
}
```

### Conversione da Hex (`#RRGGBB`) a intero decimale `rgb`
Obsidian memorizza i colori come intero a 24 bit:

`rgb = (R * 65536) + (G * 256) + B`

Esempio: `#E74C3C` → `R = 231 (0xE7)`, `G = 76 (0x4C)`, `B = 60 (0x3C)` → `(231 * 65536) + (76 * 256) + 60 = 15158332`.

### Esempio Completo di `colorGroups` (con ordine di priorità corretto)

```json
{
  "colorGroups": [
    {
      "query": "tag:#png/lord-malakor",
      "color": { "a": 1, "rgb": 15158332 }
    },
    {
      "query": "tag:#trama/congiura-rossa",
      "color": { "a": 1, "rgb": 15221651 }
    },
    {
      "query": "tag:#tipo/pg",
      "color": { "a": 1, "rgb": 3066993 }
    },
    {
      "query": "tag:#tipo/png",
      "color": { "a": 1, "rgb": 3447003 }
    },
    {
      "query": "tag:#tipo/luogo",
      "color": { "a": 1, "rgb": 15105570 }
    },
    {
      "query": "tag:#tipo/fazione",
      "color": { "a": 1, "rgb": 10181046 }
    },
    {
      "query": "tag:#tipo/oggetto",
      "color": { "a": 1, "rgb": 15844367 }
    },
    {
      "query": "tag:#tipo/evento OR tag:#tipo/festival OR tag:#tipo/usanza",
      "color": { "a": 1, "rgb": 1752220 }
    },
    {
      "query": "tag:#tipo/sessione",
      "color": { "a": 1, "rgb": 9807270 }
    }
  ]
}
```

> **Importante**: se `.obsidian/graph.json` contiene già altre chiavi (`collapse-filter`, `search`, `showTags`, `showOrphans`, `nodeSizeMultiplier`, `repelStrength`, ecc.), **preservale tutte** e modifica soltanto `colorGroups` dopo conferma del Master.

### Preset Consigliati Graph View Nativo (Fisica Libera)
Se il Master desidera anche un preset pulito per `.obsidian/graph.json` (da proporre senza sovrascrivere preferenze esistenti):
- **`search`**: `-tag:#tipo/indice -tag:#tipo/dashboard -tag:#tipo/bibbia -tag:#tipo/pg-originale -tag:#tipo/pg-modulo -tag:#tipo/campagna`
- **Pulizia**: `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`
- **Pesi e forze**: `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`
- **Raccordo Extended Graph**: se nel workspace sono attivi sia Extended Graph sia `strumenti_indice/indice_vault.py`, dopo aver aggiornato `colorGroups` proponi al Master di rilanciare `python strumenti_indice/indice_vault.py sync-islands` per riallineare `backupGraphOptions` e gli stati basati sui colori globali.

---

## 3. Palette Predefinita ad Alto Contrasto

| Uso consigliato | Colore | Hex | `rgb` decimale Obsidian |
| :--- | :--- | :--- | ---: |
| Tag pilastro PNG / antagonista | Rosso cremisi | `#E74C3C` | `15158332` |
| Tag pilastro trama / mistero | Magenta | `#E84393` | `15221651` |
| `tipo/pg` | Verde smeraldo | `#2ECC71` | `3066993` |
| `tipo/png` | Blu cobalto | `#3498DB` | `3447003` |
| `tipo/luogo` / `tipo/regione` | Arancio ambra | `#E67E22` | `15105570` |
| `tipo/fazione` | Viola ametista | `#9B59B6` | `10181046` |
| `tipo/oggetto` | Oro | `#F1C40F` | `15844367` |
| `tipo/evento`, `tipo/festival`, `tipo/usanza` | Ottanio | `#1ABC9C` | `1752220` |
| `tipo/sessione` / `tipo/indice` | Grigio ardesia | `#95A5A6` | `9807270` |
