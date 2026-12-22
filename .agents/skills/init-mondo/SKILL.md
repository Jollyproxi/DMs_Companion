---
name: init-mondo
description: "Use when: inizializzare una nuova repository di ambientazione o campagna D&D, guidare il Master nella definizione delle coordinate del mondo e generare l'architettura modulare a dieci tomi."
argument-hint: "Inizia l'intervista per configurare e generare l'alberatura del mondo"
user-invocable: true
disable-model-invocation: false
---

# Skill: Inizializzazione di un Mondo (Init-Mondo)

Questa skill guida il Dungeon Master nella configurazione interattiva e nella generazione dell'impalcatura a cartelle di un'ambientazione fantasy secondo l'architettura standard a dieci tomi descritta in [architettura-mondo](./references/architettura-mondo.md).

> **📌 Regola Nomi Propri Collegati**: ogni nome proprio di entità dell'ambientazione (PG, PNG, fazioni, casate, città, luoghi, oggetti magici, usanze, festival, eventi…) che compare nel testo prodotto deve essere un **collegamento Markdown** al file `.md` canonico dell'entità (es. `[Nome](percorso/relativo/file.md)`), mai semplice testo nudo. Eccezioni: intestazioni, nomi di file, frontmatter, blocchi di codice, nodi Mermaid e sorgenti `.mw`. Entità priva di scheda: non inventarla — usa `[DA_DEFINIRE_MASTER: scheda mancante per <Nome>]` e segnala la lacuna. Verifica e conversione: skill `collega-nomi-propri`.

---

## 1. Procedura Guidata (Intervista Iniziale)

Prima di creare file o cartelle, poni al Master le seguenti domande (usando lo strumento di domande strutturate dell'ambiente, come `vscode_askQuestions` o `AskUserQuestion`, se disponibile; altrimenti direttamente in chat):

1. **`nome_premessa`**: *Qual è il nome dell'ambientazione e la sua tematica fondamentale?*
   - Opzioni suggerite o inserimento libero (es. *High Fantasy Classico*, *Dark Fantasy Gotico*, *Intrigo Politico & Arcano*, *Altro — specificare*).
2. **`peculiarita_piani`**: *Quali peculiarità cosmologiche o piani speciali caratterizzano il mondo?*
   - Opzioni a selezione multipla: *Sottosuolo / Abissi sotterranei*, *Piani liminali / Nebbie*, *Reami fatati o astrali*, *Sfere celesti / Piani elementali*, *Altro (specificare)*.
3. **`fazioni_chiave`**: *Quali sono le 2-3 fazioni, casate o regni dominanti all'avvio?* (Campo libero).
4. **`campagna_iniziale`**: *Vuoi inizializzare subito una prima campagna con relativo gruppo di PG?*
   - Opzioni: *Sì (specifica nome campagna)*, *No (solo ambientazione per ora)*.
5. **`usi_costumi_eventi`**: *Esistono già usanze della vita quotidiana, festival ricorrenti o eventi storici da censire subito?*
   - Opzioni a selezione multipla: *Usanze (es. rituali di saluto/commiato)*, *Festival/eventi ricorrenti*, *Eventi una tantum (storici o in svolgimento)*, *Nessuno per ora (solo struttura)*.
   - Le voci raccolte vengono schedate con la skill `usanza-festa-evento` in `03_societa_e_politica/usi_costumi_ed_eventi/` e registrate nella `10_timeline/`.
6. **`cartella_macroaree`**: *Come vuoi chiamare la sottocartella delle regioni/macro-aree in `02_geografia/`?*
   - Opzioni suggerite o nome custom (es. *`regioni/`* predefinito, *`province/`*, *`continenti/`*, *`domini/`*, *`cornici/`*, *Altro — specifica nome cartella*).
7. **`sottocartella_popoli`**: *Vuoi includere in `03_societa_e_politica/` la sottocartella opzionale dedicata a popoli/specie?*
   - Opzioni: *Sì, usa il default `popoli/`*, *Sì, con nome custom (es. `specie/`, `razze/`, `stirpi/`, `lignaggi/`, `culture/`)*, *No (solo se servirà in seguito)*.
8. **`personalizzazione_avanzata`**: *Per i restanti tomi vuoi usare i nomi standard oppure personalizzare cartelle o aggiungere sottocartelle opzionali?*
   - Opzioni: *Usa i nomi e la struttura standard* (consigliato), *Personalizza su richiesta* — se scelto, chiedi al Master quali personalizzazioni vuole (tra: `<piani>/` e `<pantheon>/` in `01_cosmologia/`; branche extra `11_+` o giurisdizioni in `04_diritto_e_leggi/`; nomi `Giocanti/`/`Non-Giocanti/`, raggruppamento PG per campagna o party in `05_personaggi/`; `<gruppi_luoghi>/` in `06_luoghi/`; `<gruppi_fazioni>/` in `07_fazioni/`; nome tomo VIII `08_...` e `<categorie>/`; `<campagne>/` e `<sessioni>/` in `09_cronache/`).

9. Per i nuovi progetti usa come base `<Area_di_riferimento>/<Luogo_di_riferimento>/<Nome_PNG>.md` sotto la radice PNG, con un indice alla radice e ai livelli utilizzati. L’area può essere una regione o un altro raggruppamento stabile definito dal progetto. La collocazione segue il legame geografico o narrativo documentato. Presenta la struttura come base e raccogli eventuali personalizzazioni di nomi, livelli, categorie e gestione dei dati incerti. Passa a un archivio piatto solo su richiesta esplicita del Master. In quel caso salva le schede direttamente nella radice PNG e mantieni un solo indice per l’archivio. Registra la convenzione nel README del tomo dei personaggi.
10. **`supporto_obsidian`**: *Vuoi configurare questa cartella anche come Vault di Obsidian?*
    - Opzioni:
      - *No (solo Markdown standard)*
      - *Sì — Livello 1 (Obsidian-Ready: `.obsidian/app.json` con link Markdown relativi e filtri per cartelle AI)*
      - *Sì — Livello 1 + 2 (Obsidian-Enhanced: aggiunge frontmatter YAML sincronizzato coi badge `🛡️`, callout collassabili per segreti DM e dashboard Obsidian opzionale)*
      - *Sì — Livello 1 + 2 + Extended Graph (aggiunge forme geometriche per `tipo`, proprietà `titolo:`, preset Graph View, segnalibri sottografici e stati ad isole)*
11. **`indice_locale`**: *Vuoi attivare l'indice locale SQLite FTS5 + Grafo (`strumenti_indice/indice_vault.py`) per ricerche istantanee, filtri e navigazione del grafo da parte degli agenti AI?*
    - Opzioni: *Sì (Consigliato — zero dipendenze, solo Python 3, funziona sia con sia senza Obsidian)* / *No (solo file Markdown e JSON)*.
    - **Combinazioni supportate**:
      - *Solo Indice*: richiama `indice-vault` → `inizializza-indice`, aggiorna `.gitignore` e costruisce `vault_index.db` (anche senza YAML).
      - *Solo Obsidian (+ opzionale Extended Graph)*: applica `obsidian-vault.md` senza creare `strumenti_indice/`.
      - *Entrambi insieme*: configura Obsidian (+ Extended Graph), installa `strumenti_indice/`, aggiunge `"strumenti_indice/"` a `userIgnoreFilters` di `.obsidian/app.json` e a `.gitignore`, ed esegue `build --sync-islands`.

---

## 2. Generazione dell'Alberatura

Una volta ricevute le risposte del Master, genera la struttura modulare utilizzando gli strumenti di scrittura o il terminale:

1. **File Radice**:
   - `README.md`: Indice generale del mondo e sommario di navigazione.
   - `struttura_ambientazione.json`: Schema gerarchico con metadati, tomi e cartelle.
   - `BIBBIA DELL'AMBIENTAZIONE.md`: Documento master sorgente con la premessa concordata.

2. **I Dieci Tomi Fondativi**:
   - `01_cosmologia/README.md` (con eventuali sottocartelle opzionali `<piani>/`, `<pantheon>/`, ciascuna con `README.md`)
   - `02_geografia/README.md` (con sottocartella delle macro-aree: `regioni/` oppure il nome personalizzato scelto dal Master, con relativo `README.md`)
   - `03_societa_e_politica/README.md` (con eventuale sottocartella opzionale `popoli/` o nome custom, e sottocartella `usi_costumi_ed_eventi/` contenente `usanze/`, `festival_ed_occorrenze/`, `eventi/`, ciascuna con `README.md`)
   - `04_diritto_e_leggi/README.md` (con sottocartelle `01_ordinamento_e_fonti/`, `02_diritti_civili_e_status/`, `03_diritto_dinastico_e_successione/`, `04_contratti_e_patti/`, `05_trattati_e_diplomazia/`, `06_diritto_penale_e_reati/`, `07_tribunali_e_procedura/`, `08_diritto_arcano_e_religioso/`, `09_proprieta_commercio_e_fisco/`, `10_diritto_bellico_e_avventurieri/`, più eventuali branche custom `11_+` o sottocartelle giurisdizionali, ciascuna con `README.md`)
   - `05_personaggi/README.md`. Genera la struttura PG e l’archivio PNG con la radice e gli indici concordati.

   - `06_luoghi/README.md` (con eventuali sottocartelle opzionali `<gruppi_luoghi>/`, ciascuna con `README.md`)
   - `07_fazioni/README.md` (con eventuali sottocartelle opzionali `<gruppi_fazioni>/`, ciascuna con `README.md`)
   - `<08_oggetti_magici_peculiari>/README.md` (default `08_oggetti_magici_peculiari/` o nome custom, con eventuali sottocartelle opzionali `<categorie>/`, ciascuna con `README.md`)
   - `09_cronache/README.md` (con sottocartelle `<campagne>/<nome_campagna>/<sessioni>/` — default `campagne/` e `sessioni/` — ciascuna con `README.md`)
   - `10_timeline/README.md` (con sottocartelle `cronologia_storica/`, `registro_occorrenze/`, `markwhen/` — con `README.md`, `timeline_generale.mw`, `epoche/`, `campagne/` —, `calendario/`, `esportazioni/README.md`)

3. **Inizializzazione dei File README**:
   Ogni cartella riceve un `README.md` con l'indice tematico iniziale e il badge di stato:
   `> 🛡️ *Verificato: [DATA_ODIERNA] | Modificato: [DATA_ODIERNA]*`

4. **Configurazione Obsidian (se richiesta al punto 10)**:
   Applica le istruzioni di [obsidian-vault](./references/obsidian-vault.md):
   - Con **Livello 1** o **Livello 1 + 2**: crea `.obsidian/app.json` (solo se non esiste già; altrimenti mostra le chiavi da unire senza sovrascrivere).
   - Con **Livello 1 + 2**: registra la modalità nel `README.md` radice del mondo, abilita il frontmatter YAML sincronizzato con i badge `🛡️`, usa callout collassabili (`> [!warning]- Segreto DM`) per i segreti DM e genera `DASHBOARD_OBSIDIAN.md` su richiesta.

5. **Validazione Finale**:
   Al termine della creazione, invoca la skill `valida-struttura` per certificare che l'alberatura sia completa e priva di collegamenti rotti.

---

## 3. Sotto-flusso: Obsidianizzare un Mondo Esistente

Richiamabile su un archivio **già popolato** senza rigenerare i dieci tomi. Segui integralmente [obsidian-vault](./references/obsidian-vault.md):

1. **Intervista preliminare**: Livello (Livello 1 vs Livello 1 + 2 vs Livello 1 + 2 + **Extended Graph**), **segnalibri sottografici** (`.obsidian/bookmarks.json`), **attivazione congiunta di `indice-vault`** (`strumenti_indice/indice_vault.py`), strategia retroattiva (completa, solo frontmatter, solo progressiva), cartelle di supporto/generate da escludere in `userIgnoreFilters` (visibili o nascoste con *Hide Folders*), motore di `DASHBOARD_OBSIDIAN.md` (**Bases**, **Dataview** o entrambi), aggiornamento `.gitignore` e controllo parser Markdown/WebApp locali.
2. **Configurazione sicura**: gestisci `.obsidian/app.json` (creazione, popolamento se `{}`, oppure merge non distruttivo se già personalizzato) e proponi il pattern `.gitignore` (`.obsidian/*`, `!.obsidian/app.json`, `!.obsidian/graph.json`).
3. **Migrazione non distruttiva** (se retroattiva): applica lo standard YAML (date quotate, campi base e specifici attestati, `tags:` gerarchici senza `#` né prefissi numerici) e i callout `> [!warning]- Segreto DM` (con riga vuota dopo eventuali badge `> 🛡️`), **senza avanzare `Modificato`** quando la lore non cambia.
4. **Verifica finale automatica**: valida YAML, sincronizzazione 1:1 con i badge `🛡️` di testata, `0` `[[wikilink]]`, `0` link rotti introdotti, integrità delle etichette `conoscenze-campagna` e separazione tra badge e callout.

## Pettegolezzi e dicerie

Crea la raccolta con il suo README e collegala dall’indice del tomo 03. Crea le sottocartelle quando servono. `pettegolezzi_e_dicerie/`
