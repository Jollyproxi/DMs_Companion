---
name: gestisci-tag
description: "Use when: gestire i tag gerarchici nel frontmatter YAML per Obsidian, creare o aggiornare il REGISTRO_TAG.md del mondo (tag strutturali e tag pilastro per PNG/PG/trame/fazioni/luoghi specifici), sincronizzare i colorGroups del Graph View in .obsidian/graph.json senza sovrascrivere preferenze esistenti, rinominare/unificare tag duplicati o verificare la coerenza dei tag nell'intero Vault."
argument-hint: "Operazione (inizializza-tag, assegna-tag, registra-tag, rinomina-tag, sincronizza-grafo, verifica-tag) e bersaglio"
user-invocable: true
disable-model-invocation: false
---

# Skill: Gestione Tag e Gruppi del Grafo Obsidian (`gestisci-tag`)

Questa skill governa la tassonomia dei **tag gerarchici** nel frontmatter YAML delle schede e la loro mappatura sui gruppi colore (**`colorGroups`**) del **Graph View** di Obsidian (`.obsidian/graph.json`), garantendo ordine, fedeltà notarile e zero proliferazione di tag inutili.

---

## 1. Regole e Principi

1. **Solo Frontmatter YAML (`tags:`)**: i tag vanno scritti **esclusivamente** nella proprietà YAML `tags:` in testa al file `.md` (mai come `#tag` inline nel corpo del testo), così il Markdown resta pulito su GitHub e nativo per Obsidian Graph View, pannello Tag, Bases e Dataview.
2. **Sintassi dei Tag YAML**:
   - Nessun simbolo `#` iniziale dentro la lista YAML (es. `- tipo/png`, **non** `- #tipo/png`).
   - Solo **minuscole**, **slug con trattini** al posto degli spazi, **senza accenti**, caratteri speciali né prefissi numerici delle cartelle (es. `cosmologia` e non `01_cosmologia`, `png/lord-malakor`, `trama/congiura-delle-ombre`).
   - Usa `/` per la gerarchia (`<prefisso>/<valore>`).
3. **Fedeltà Notarile (Zero Esplosione di Tag)**:
   - I **tag strutturali** (`tipo/...`, `stato/...`, ecc.) sono determinati dal tomo e dai metadati già presenti nella scheda.
   - I **tag pilastro** (`png/...`, `pg/...`, `fazione/...`, `luogo/...`, `trama/...`, `arco/...` e prefissi custom) vengono creati **solo** per entità, fazioni o trame chiave scelte espressamente dal Master — mai automaticamente per ogni comparsa minore.
   - Non assegnare né modificare tag su schede senza conferma del Master.
4. **Sincronizzazione `🛡️` e Frontmatter**: se la modifica interessa schede che usano il frontmatter YAML di Livello 2 (`verificato`, `modificato`), mantieni le date **sempre come stringhe quotate** (`"AAAA-MM-GG"`, `"NON_CONVALIDATO"` o `""`) e allineate al badge primario di testata `> 🛡️ *Verificato: ... | Modificato: ...*`. L'aggiunta o pulizia di tag non equivale a un audit del Master: non cambiare mai `verificato` e non avanzare `modificato` nelle sole migrazioni strutturali.
5. **Protezione di `.obsidian/graph.json`**: non sovrascrivere mai alla cieca un `.obsidian/graph.json` esistente. Preserva tutte le impostazioni personali del Master (fisica del grafo, filtri, opzioni di visualizzazione) e aggiorna soltanto l'array `colorGroups` previa conferma.

---

## 2. Tassonomia Gerarchica Canonica

Il registro canonico del mondo è **`REGISTRO_TAG.md`** nella radice del Vault (template completo in [references/graph-groups.md](references/graph-groups.md)).

### A. Tag Strutturali (derivati dal tomo e dallo stato)
| Prefisso | Uso | Esempi |
| :--- | :--- | :--- |
| `tipo/` | Tipologia canonica della scheda | `tipo/pg`, `tipo/png`, `tipo/luogo`, `tipo/fazione`, `tipo/oggetto`, `tipo/usanza`, `tipo/festival`, `tipo/evento`, `tipo/legge`, `tipo/sessione`, `tipo/regione`, `tipo/popolo`, `tipo/indice` |
| `stato/` | Ciclo di vita narrativo o operativo | `stato/attivo`, `stato/inattivo`, `stato/defunto`, `stato/risolto`, `stato/in-corso`, `stato/segreto`, `stato/archiviato` |
| `conoscenza/` | Livello di accesso (sintesi per filtri; non sostituisce le etichette di `conoscenze-campagna`) | `conoscenza/solo-master`, `conoscenza/party`, `conoscenza/comune` |
| `campagna/` | Appartenenza a una campagna specifica | `campagna/cronache-del-nord` |

### B. Tag Pilastro (solo entità/temi chiave approvati dal Master)
Servono a colorare o isolare nel Graph View tutto ciò che ruota attorno a un elemento centrale (schede, luoghi, oggetti, verbali, collegamenti):

| Prefisso | Uso | Esempio |
| :--- | :--- | :--- |
| `png/` | PNG centrale o antagonista principale | `png/lord-malakor` |
| `pg/` | Filo narrativo legato a un PG specifico | `pg/kaelen` |
| `fazione/` | Raggruppamento trasversale di una fazione chiave | `fazione/confraternita-del-ferro` |
| `luogo/` | Polo geografico o cittadino ricorrente | `luogo/rocca-alta` |
| `trama/` | Linea narrativa, mistero o indagine | `trama/congiura-rossa` |
| `arco/` | Arco narrativo o stagione di campagna | `arco/caduta-della-corona` |

### C. Prefissi Custom del Master
Il Master può definire in `REGISTRO_TAG.md` qualsiasi prefisso aggiuntivo (es. `divinita/`, `epoca/`, `organismo/`, `mistero/`). La skill li rispetta e li valida esattamente come i prefissi standard.

---

## 3. Modalità Operative

Usa lo strumento di domande strutturate dell'ambiente se disponibile (es. `vscode_askQuestions`, `AskUserQuestion`, `ask_question`), altrimenti chiedi direttamente in chat.

### 1. `inizializza-tag` — Avvia il Registro e il Grafo
1. Verifica se `REGISTRO_TAG.md` esiste già nella radice del mondo; in tal caso non sovrascriverlo, ma proponi eventuali integrazioni.
2. Chiedi al Master:
   - Quali prefissi strutturali e pilastro attivare.
   - Eventuali **prefissi custom** da aggiungere.
   - Eventuali primi **tag pilastro** (PNG chiave, PG, fazioni, trame) da registrare subito.
   - Se generare o aggiornare subito i `colorGroups` in `.obsidian/graph.json`.
3. Crea `REGISTRO_TAG.md` usando il template in [references/graph-groups.md](references/graph-groups.md) e, su conferma, configura `.obsidian/graph.json`.

### 2. `assegna-tag` — Proposta e Assegnazione Semi-Automatica
1. Determina lo scope (singolo file, cartella o intero archivio), escludendo directory tecniche (`.git`, `.agents`, `.github`, `.claude`, `.codex`, `.obsidian`, `node_modules`, `graphify-out`).
2. Leggi `REGISTRO_TAG.md` (se assente, proponi prima `inizializza-tag`).
3. Per ogni file `.md` nello scope:
   - Determina i **tag strutturali** coerenti con tomo, cartella e metadati esistenti.
   - Scansiona **link Markdown relativi** e menzioni del testo alla ricerca di corrispondenze con i soli **tag pilastro già registrati** in `REGISTRO_TAG.md`.
   - Non inventare mai nuovi tag pilastro: se emerge un'entità ricorrente priva di tag, segnalala a parte come possibile candidatura per `registra-tag`.
4. Presenta al Master una tabella riassuntiva:
   `file | tag attuali | tag proposti | motivazione`
5. Solo dopo la conferma del Master, crea o aggiorna la chiave `tags:` nel frontmatter YAML (preservando tutte le altre proprietà YAML e le date `verificato`/`modificato`).

### 3. `registra-tag` e `rinomina-tag` — Gestione del Ciclo di Vita
- **`registra-tag`**:
  1. Chiedi (se non specificato) prefisso, slug normalizzato, eventuale link alla scheda canonica, descrizione breve e colore esadecimale per il Graph View.
  2. Aggiungi la voce in `REGISTRO_TAG.md`.
  3. Chiedi se scansionare subito il Vault per proporre in quali schede applicare il nuovo tag (riusando `assegna-tag`) e se aggiornare `.obsidian/graph.json` (riusando `sincronizza-grafo`).
- **`rinomina-tag`** (rinomina o unione di tag duplicati):
  1. Mostra l'anteprima di tutti i file `.md` che contengono il vecchio tag, più `REGISTRO_TAG.md` e `.obsidian/graph.json`.
  2. Solo su conferma, sostituisci il vecchio tag con il nuovo in tutti i frontmatter YAML (evitando duplicati nella lista `tags:`), aggiorna il registro e riallinea `colorGroups`.

### 4. `sincronizza-grafo` — Allinea `.obsidian/graph.json`
1. Leggi `REGISTRO_TAG.md` e costruisci l'array `colorGroups` seguendo [references/graph-groups.md](references/graph-groups.md).
2. **Regola di priorità Obsidian (dall'alto verso il basso)**: in Obsidian Graph View vince la **prima** regola che corrisponde al nodo. Ordina quindi **sempre**:
   1. Tag pilastro specifici e custom (`tag:#png/...`, `tag:#pg/...`, `tag:#trama/...`, `tag:#arco/...`, `tag:#fazione/...`, `tag:#luogo/...`).
   2. Tag di campagna/stato specifici (se presenti nella mappa colori).
   3. Tag strutturali generici (`tag:#tipo/png`, `tag:#tipo/pg`, `tag:#tipo/luogo`, `tag:#tipo/fazione`, ecc.).
3. Se `.obsidian/graph.json` esiste già:
   - Leggi l'intero JSON e **preserva invariate** tutte le altre chiavi utente (`collapse-filter`, `showTags`, `nodeSizeMultiplier`, `repelStrength`, ecc.).
   - Mostra l'anteprima delle modifiche a `colorGroups` (gruppi aggiunti, aggiornati, riordinati o mantenuti).
4. Applica la scrittura in `.obsidian/graph.json` **solo** dopo conferma del Master. Se `.obsidian/` non esiste ancora, segnala la cosa e chiedi conferma prima di creare la cartella e il file.

### 5. `verifica-tag` — Audit di Coerenza del Vault
Scansiona l'intero archivio (escludendo le directory tecniche) e riporta in tabella:
- 🏷️ **Tag non registrati**: tag presenti nei frontmatter YAML ma assenti da `REGISTRO_TAG.md`.
- ⚠️ **Tag malformati o duplicati**: maiuscole, spazi, accenti, prefisso `#` nel YAML, varianti quasi identiche (es. `png/malakor` vs `png/lord-malakor`).
- 🕳️ **Tag orfani nel registro**: tag registrati in `REGISTRO_TAG.md` ma non usati in nessuna scheda.
- 🚫 **Tag inline `#tag` nel corpo Markdown**: eventuali `#tag` sfuggiti fuori dal frontmatter YAML (ignorando intestazioni Markdown, colori esadecimali, link ad ancora e blocchi di codice).
- 🎨 **Disallineamento con `.obsidian/graph.json`**: tag con colore nel registro mancanti in `colorGroups`, colori diversi o regole generiche posizionate sopra regole specifiche.

Proponi azioni correttive puntuali (registra, rinomina/unifica, rimuovi inline, sincronizza grafo) senza applicare nulla senza conferma.

---

## 4. Integrazione con le Altre Skill

- **`init-mondo`**: quando il Master attiva Obsidian Livello 2, propone l'avvio di `REGISTRO_TAG.md` tramite `inizializza-tag`.
- **`valida-struttura`**: include `REGISTRO_TAG.md` tra i file master radice canonici (esclusi dai falsi positivi sui file orfani) e può segnalare disallineamenti demandando il controllo analitico a `verifica-tag`.
- **`dossier-personaggio` / `oggetto-magico` / `usanza-festa-evento` / `verbale-sessione`**: alla creazione di una nuova scheda, se `REGISTRO_TAG.md` è presente, propone i tag strutturali e gli eventuali tag pilastro già registrati pertinenti.
- **`conoscenze-campagna`**: il tag `conoscenza/...` è solo un filtro visivo di sintesi; le etichette canoniche `> **Conoscenza:** ...` sotto ogni singolo fatto restano la fonte di verità.
- **`collega-nomi-propri`**: ricorda che i tag YAML **non sostituiscono** i collegamenti Markdown relativi `[Nome](percorso/file.md)` nel corpo del testo; nel frontmatter YAML non vanno inseriti link Markdown.
- **`stato-revisione`**: durante gli aggiornamenti di tag, conserva intatti i badge `🛡️` e segnala eventuali schede prive di `verificato`/`modificato` allineati.


## Esclusione Indice Locale & Richiamo *Index-First*

- Escludi sempre `strumenti_indice/` e `.venv/` dalle scansioni del canone e dai controlli sui file orfani.
- In `sincronizza-grafo`, se nel workspace sono attivi sia **Extended Graph** sia `strumenti_indice/indice_vault.py`, dopo aver aggiornato `colorGroups` in `.obsidian/graph.json` proponi di rilanciare `python strumenti_indice/indice_vault.py sync-islands`.
