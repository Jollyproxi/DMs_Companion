# Stati ad Isole Extended Graph e Override Custom (`isole_custom.json`)

Riferimento per la sincronizzazione automatica degli stati ad isole in `.obsidian/plugins/extended-graph/data.json` tramite:

```bash
python strumenti_indice/indice_vault.py sync-islands
```

---

## 1. Stati Universali Data-Driven (Automatici)

Lo script genera automaticamente solo gli stati per cui esistono nodi o tag pertinenti nel database `vault_index.db`, senza alcun riferimento hardcoded a singole ambientazioni:

| ID stato | Nome | Contenuto / Regola | Fisica & densità |
| :--- | :--- | :--- | :--- |
| `zone-tipologia` | Zone Bipartite — Per Tipologia | Isole per `pg`, `png`, `luogo`, `regione`/macro-area, `fazione`, `oggetto`, `sessione`, `eventi/dicerie/leggi` | Pinnata (densa) |
| `arcipelago-geografico` | Arcipelago — Geografico (Macro-aree & Piani) | Un'isola ad anello per ciascun valore distinto di `area` (o tag macro-area) + `party` e `trasversali` | Pinnata (densa) |
| `geopolitica-fazioni-aree` | Geopolitica — Fazioni & Macro-aree | Fazioni e nodi macro-area/regione | Pinnata (focus) |
| `rete-solo-fazioni` | Rete — Solo Fazioni | Solo nodi `tipo == "fazione"` | Pinnata (focus) |
| `focus-trame-attive` | Focus — Trame Attive | Un'isola per tag `trama/*` + isola centrale `ponte` per nodi multi-trama (usa i `colorGroups` di `graph.json`) | Pinnata (media) |
| `focus-pg-costellazioni` | Focus — PG & Costellazioni | Un'isola per PG attivo + `sessioni` al centro | Pinnata (media) |
| `focus-campagna-attiva` | Focus — Campagna Attiva | Nodi della campagna principale (PG, PNG, luoghi, sessioni) | Pinnata (media) |
| `arcipelago-lore-istituzioni` | Arcipelago — Lore, Diritto & Istituzioni | Cosmologia, geografia, società, diritto, fazioni, calendario/cronologia | Pinnata (densa) |
| `focus-segreti-dm` | Focus — Solo Segreti DM | Nodi con tag `conoscenza/solo-master` o sezioni segrete | Pinnata (focus) |
| `globale-compatto` | Globale Compatto — Fisica Libera | `pinNodes: {}`, query compatta e fisica libera di `.obsidian/graph.json` | Libera |

---

## 2. Override Opzionale: `strumenti_indice/isole_custom.json`

Se un mondo desidera stati speciali (mappe verticali, hub cittadini, arcipelaghi personalizzati) senza modificare lo script generico, può creare `strumenti_indice/isole_custom.json`:

```json
{
  "startingStateID": "arcipelago-geografico",
  "exclude_dirs": ["bozze_private"],
  "area_keys": ["area", "regione", "provincia", "dominio", "continente", "piano"],
  "states": [
    {
      "id": "custom-hub-capitale",
      "name": "Focus — Hub Centrale",
      "search": "path:06_luoghi OR tag:#luogo/capitale",
      "node_spacing": 75,
      "density": "medium",
      "order": 1,
      "islands": [
        {
          "id": "quartieri",
          "center": [-350, 0],
          "color": "#E67E22",
          "rules": { "tipo": ["luogo"], "path_contains": ["06_luoghi/"] }
        },
        {
          "id": "fazioni-locali",
          "center": [350, 0],
          "color": "#9B59B6",
          "rules": { "tipo": ["fazione"], "tag": ["fazione/locale"] }
        }
      ]
    }
  ]
}
```

### Campi supportati
- `startingStateID`: ID dello stato iniziale da aprire in Extended Graph.
- `replace_default_states`: se `true` (e `states[]` non è vuoto), sostituisce interamente i 10 stati standard con gli stati custom.
- `exclude_dirs`: cartelle extra da escludere in aggiunta a quelle tecniche di default (es. app locali, cartelle audio/media o build).
- `area_keys`: ordine personalizzato delle chiavi YAML da mappare nella colonna `area`.
- `states[]`: elenco di stati custom che sovrascrivono per `id` uno stato standard o ne aggiungono uno nuovo (tutti gli stati scrivono `engineOptions` piatto, compatibile con `extended-graph/main.js`, senza chiave `graphOptions` nidificata).
  - `density`: `"dense"`, `"medium"`, `"focus"` oppure `"free"`.
  - `engineOptions`: dizionario opzionale di chiavi piatte unite sopra quelle calcolate da `density` (es. `nodeSizeMultiplier`, `linkDistance`, `colorGroups`).
  - `collapsedLegendRows`: elenco opzionale di righe legenda collassate per quello stato.
  - `islands[].node_spacing`: spaziatura specifica della singola isola (es. `260`–`420`), con fallback a `state.node_spacing`.
  - `islands[].color_query`: query colore esplicita per `colorGroups` (se omessa, viene derivata da `tag`, `path_contains`, `tipo` o `area`).
  - `islands[].rules`: criteri opzionali in OR tra loro (`tag`, `tipo`, `area`, `path_contains`, `tomo`).
  - `center`: coordinate `[x, y]` del baricentro dell'isola.
  - `order`: priorità numerica di ordinamento (valori più bassi compaiono prima).
