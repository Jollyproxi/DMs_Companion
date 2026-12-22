# Obsidian-Vault-Integration (`welt-initialisieren`)

Vollständige Arbeitsreferenz zur Einrichtung eines `DMs_Companion`-Weltordners als **Obsidian-Vault** (Stufe 1 *Obsidian-Ready* und Stufe 2 *Obsidian-Enhanced*) sowohl für neue Welten als auch für **bereits gefüllte Archive** — mit voller Opt-in-Rückwärtskompatibilität, GitHub-Kompatibilität und notarieller Treue (keine Halluzinationen).

---

## 1. Unterablauf: Bestehende Welt Obsidianisieren

Führe vor Änderungen an einem bestehenden Archiv ein kurzes **Interview mit der SL** durch (strukturiertes Fragewerkzeug falls verfügbar, sonst im Chat):

1. **Gewünschte Stufe**: **Nur Stufe 1** (*Obsidian-Ready*) vs. **Stufe 1 + 2** (*Obsidian-Enhanced*).
2. **Rückwirkende Strategie (nur Stufe 2)**:
   - **Vollständig rückwirkend** (YAML-Frontmatter + einklappbare SL-Callouts in allen kanonischen Dateien).
   - **Nur YAML-Frontmatter rückwirkend** (SL-Callouts nur fortlaufend).
   - **Nur fortlaufend** (bestehende Dateien unangetastet; nur für neue Bögen und Revisionen).
3. **Auszuschließende Hilfs-/Generierungsordner**: Neben den KI-Standardordnern fragen, welche projektspezifischen Ordner (Audio, generierte Dateien, Backups, Skripte, Excalidraw) in `userIgnoreFilters` von `.obsidian/app.json` sollen und ob sie im Datei-Explorer sichtbar bleiben oder per *Hide Folders* ausgeblendet werden sollen.
4. **Engine für `OBSIDIAN_DASHBOARD.md`**: **Obsidian Bases** (nativ, ohne Plugins, Inline-Bearbeitung), **Dataview** (Community-Plugin, Fokus auf Lesen/Nachschlagen mit `dataviewjs` und `TASK`) oder **beide**.
5. **`.gitignore` und lokale Parser**: fragen, ob `.gitignore` aktualisiert werden soll und ob lokale Markdown-/WebApp-Parser genutzt werden (Frontmatter vor dem Rendern Markdown → HTML entfernen).

### Sichere Behandlung von `.obsidian/app.json`
- **Falls `.obsidian/app.json` NICHT existiert**: mit folgendem Inhalt anlegen:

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

- **Falls sie als leeres Objekt `{}` existiert** (typisch, wenn die SL den Ordner vor dem Ablauf in Obsidian öffnet): darauf hinweisen und nach Bestätigung befüllen.
- **Falls sie bereits eigene Schlüssel enthält**: **niemals überschreiben**. Fehlende empfohlene Schlüssel anzeigen oder nicht-destruktiv ergänzen.
- **Wiederkehrende Unterordner auf beliebiger Ebene**: Obsidian unterstützt in `userIgnoreFilters` neben Pfaden auch Regex, z. B. `"/(^|\\/)<ordner>(\\/|$)/"`.

### Empfohlenes `.gitignore`-Muster

```gitignore
# Obsidian (nur app.json und graph.json versionieren; Plugins, Cache und lokalen UI-Status ignorieren)
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json

# Optionaler lokaler SQLite-FTS5-Index (neu aufbaubarer Cache) und optionales Python-venv
index_werkzeuge/*.db
index_werkzeuge/*.db.tmp
index_werkzeuge/__pycache__/
.venv/
```

### Automatische Abschlussprüfung
Nach der Migration prüfen und der SL melden:
1. Gültiges YAML-Frontmatter in allen erzeugten/geänderten Dateien.
2. 1:1-Synchronisation zwischen `geprueft`/`geaendert` im Frontmatter und dem primären Kopf-Badge `> 🛡️`.
3. `0` `[[Wikilinks]]` in Kanondateien.
4. `0` neu verursachte defekte Markdown-Links.
5. Unveränderte `kampagnenwissen`-Markierungen.
6. Keine versehentliche Verschmelzung von `> 🛡️`-Badges und `> [!warning]- SL-Geheimnis`-Callouts.

---

## 2. Strenger Standard für YAML-Frontmatter (Stufe 2)

Wenn die SL **Stufe 1 + 2** aktiviert, die Wahl in der Wurzel-`README.md` festhalten (z. B. `Obsidian-Modus: Stufe 1 + 2 (YAML-Frontmatter, SL-Callouts, Dashboard)`).

### Grundregeln
1. **Daten immer als quotierte YAML-Strings**:
   - `geprueft: "JJJJ-MM-TT"` oder `"NICHT_VALIDIERT"`
   - `geaendert: "JJJJ-MM-TT"` oder `""`
   - Verhindert Typkonflikte in Obsidian Properties und sorgt für zuverlässiges Sortieren/Vergleichen in Bases und Dataview.
2. **Audit-Status bei Strukturmigrationen bewahren**: Das Hinzufügen von Frontmatter oder Callout-Rahmen **ohne Lore-Änderung** darf `Geändert` **NICHT** hochsetzen.
3. **Bestehende Dateien ohne `🛡️`-Badge**: `geprueft: "NICHT_VALIDIERT"` und `geaendert: ""` setzen, ohne Daten zu erfinden oder künstliche `🛡️`-Badges einzufügen.
4. **Dateien mit mehreren Badges (Kopf + Abschnitte)**: Frontmatter am **primären Kopf-Badge** ausrichten.
5. **Ausnahme für verknüpfte Eigennamen**: Werte im YAML-Frontmatter (`--- ... ---`) sind von der Markdown-Link-Regel ausgenommen (niemals Markdown-Links im YAML).

### Einheitliches Kanonisches Schema
- **Pflicht-Basisfelder in allen kanonischen Dateien**: `typ`, `band` (`"wurzel"` oder Band-Ordnername, z. B. `"05_charaktere"`), `geprueft`, `geaendert`, `tags`.
- **Kontrolliertes `typ`-Vokabular** (strikt die zehn Standardbände):
  `index`, `bibel`, `dashboard`, `kosmologie`, `geografie`, `region`, `gesellschaft`, `geruecht`, `brauch`, `fest`, `ereignis`, `gesetz`, `sc`, `sc_modul`, `sc_original`, `nsc`, `ort`, `fraktion`, `gegenstand`, `kampagne`, `sitzung`, `kalender`, `chronologie`.
- **Optionale empfohlene Felder**:
  - `titel: "<Entitätsname>"` in `README.md`-Dateien kanonischer Entitäten (Städte, Viertel-Ordner, geografische Knoten in `06_orte/` usw.), parallel zu `sc:` in SC-Dossiers. Zusammen mit `usePropertiesForName: ["titel", "sc"]` in **Extended Graph** verhindert dies generische `"README"`-Knoten.
- **Entitätsspezifische Felder** (nur aus belegtem Kanon befüllen; `""` falls unbekannt oder `[VOM_SL_ZU_DEFINIEREN]`):
  - `nsc`: `status`, `gebiet`, `ort`, `fraktion`, `kampagne`
  - `sc` / `sc_modul` / `sc_original`: `sc`, `kampagne`
  - `ort`: `gebiet`, `oberort`
  - `gegenstand`: `kategorie`, `hueter`
  - `geruecht`: `status` (+ gemeinsames Familien-Tag in `tags`)
  - `sitzung`: `kampagne`, `sitzung` (Ganzzahl)
- **`tags`**: kleingeschriebene YAML-Liste ohne `#` und **ohne numerische Ordnerpräfixe** (z. B. `kosmologie`, niemals `01_kosmologie`). Harmonisch mit `tags-verwalten` (`typ/...`, `status/...` und von der SL freigegebene Säulen-Tags).

```yaml
---
typ: nsc
band: "05_charaktere"
geprueft: "NICHT_VALIDIERT"
geaendert: "2026-12-22"
status: aktiv
gebiet: ""
ort: ""
fraktion: ""
kampagne: ""
tags:
  - typ/nsc
  - status/aktiv
---
```

---

## 3. Strenger Standard für SL-Callouts (`> [!warning]- SL-Geheimnis`)

1. **Pflicht-Leerzeile** zwischen einem Badge `> 🛡️ *Geprüft: ...*` und `> [!warning]- SL-Geheimnis` (ohne Leerzeile verschmelzen Markdown/Obsidian beide Zitate und zerstören den Callout).
2. **Überschriften und Badges außerhalb**: Überschriften (`## SL-Notiz`, `## Geheimnisse & SL-Aufhänger`) und `> 🛡️`-Badges bleiben sichtbar über dem Callout.
3. **Einhaltung von `kampagnenwissen` & keine Halluzinationen**:
   - Niemals automatisch `> **Wissen:** Nur SL` zu Abschnitten hinzufügen, die SC-Vermutungen, beobachtete Ereignisse oder unbestätigte Aufhänger enthalten.
   - Fakten mit `> **Wissen:** SC — ...` oder `Gruppe — ...` **außerhalb** des SL-Callouts und unverändert belassen.
   - In gemischten Abschnitten nur ausdrücklich für die SL bestimmte Punkte/Absätze einkapseln.
   - Abschnitte mit rein öffentlichen Querverweisen oder `[VOM_SL_ZU_DEFINIEREN]`-Platzhaltern nicht einklappen.

Korrektes Beispiel:

```markdown
## Geheimnisse & SL-Aufhänger

> 🛡️ *Geprüft: 2026-12-22 | Geändert: 2026-12-22*

> [!warning]- SL-Geheimnis
> **Wissen:** Nur SL
> Geheimer Text, der nur der Spielleitung bekannt ist.
```

---

## 4. `OBSIDIAN_DASHBOARD.md`-Vorlagen (Dataview & Bases)

Lege `OBSIDIAN_DASHBOARD.md` im Stammverzeichnis mit der von der SL gewählten Engine an.

### A. Dataview-Vorlage (Lesen/Nachschlagen)
*(Erfordert **Dataview**; für `dataviewjs` **Enable JavaScript Queries** aktivieren.)*

````markdown
# Obsidian-Dashboard der Spielleitung

> 🛡️ *Geprüft: [HEUTIGES_DATUM] | Geändert: [HEUTIGES_DATUM]*

## Schnellindizes
- [Weltenbibel](WELTENBIBEL.md)
- [Prüfungsstatus](PRUEFUNGSSTATUS.md)
- [Tag-Register](TAG_REGISTER.md)
- [Chronologie & Zeitlinie](10_zeitlinie/README.md) · [Markwhen-Exporte](10_zeitlinie/exporte/README.md)

## Nach Audit geändert
```dataview
TABLE typ, band, geprueft, geaendert
FROM ""
WHERE string(geprueft) != "NICHT_VALIDIERT" AND date(geprueft) AND date(geaendert) AND date(geaendert) > date(geprueft)
SORT geaendert DESC
```

## Nicht validiert
```dataview
TABLE typ, band, geaendert
FROM ""
WHERE string(geprueft) = "NICHT_VALIDIERT"
SORT file.path ASC
```

## SC, NSC und Sitzungen
```dataview
TABLE sc, kampagne, geprueft
FROM "05_charaktere"
WHERE typ = "sc" OR typ = "sc_modul"
SORT kampagne ASC, file.name ASC
```

```dataview
TABLE gebiet, ort, fraktion, status, kampagne
FROM "05_charaktere"
WHERE typ = "nsc"
SORT gebiet ASC, ort ASC, file.name ASC
```

```dataview
TABLE kampagne, sitzung, geaendert
FROM "09_chroniken"
WHERE typ = "sitzung"
SORT kampagne ASC, sitzung DESC
```

## Magische Gegenstände, Orte und Gerüchte
```dataview
TABLE kategorie, hueter, geprueft
FROM ""
WHERE typ = "gegenstand"
SORT file.name ASC
```

```dataview
TABLE gebiet, oberort, geprueft
FROM "06_orte"
WHERE typ = "ort"
SORT gebiet ASC, file.name ASC
```

```dataview
TABLE status, tags
FROM "03_gesellschaft_und_politik"
WHERE typ = "geruecht"
SORT file.name ASC
```

## Offene Lücken `[VOM_SL_ZU_DEFINIEREN]` (Enable JavaScript Queries erforderlich)
```dataviewjs
const hits = [];
for (const page of dv.pages('""')) {
  const file = app.vault.getAbstractFileByPath(page.file.path);
  if (!file) continue;
  const text = await app.vault.cachedRead(file);
  const count = (text.match(/\[VOM_SL_ZU_DEFINIEREN/g) || []).length;
  if (count > 0) hits.push([page.file.link, page.typ ?? "", count]);
}
hits.sort((a, b) => b[2] - a[2]);
dv.table(["Bogen", "Typ", "Lücken"], hits);
```

## Offene Aufgaben (`- [ ]`)
```dataview
TASK
FROM "09_chroniken" OR "05_charaktere"
WHERE !completed
GROUP BY file.link
```
````

### B. Obsidian-Bases-Vorlage (nativ, ohne Plugins)

````markdown
## Prüfungsstatus (Obsidian Bases)
```base
views:
  - type: table
    name: Nach Audit geändert
    filters:
      and:
        - geprueft != "NICHT_VALIDIERT"
        - geaendert != ""
        - date(note.geaendert) > date(note.geprueft)
    order:
      - file.name
      - typ
      - band
      - geprueft
      - geaendert
    sort:
      - property: geaendert
        direction: DESC
  - type: table
    name: Nicht validiert
    filters:
      and:
        - geprueft == "NICHT_VALIDIERT"
    order:
      - file.name
      - typ
      - band
      - geaendert
    sort:
      - property: file.name
        direction: ASC
```

## NSC nach Gebiet und Ort (Obsidian Bases)
```base
filters:
  and:
    - typ == "nsc"
views:
  - type: table
    name: Alle NSC
    order:
      - file.name
      - gebiet
      - ort
      - fraktion
      - status
      - kampagne
    sort:
      - property: gebiet
        direction: ASC
```
````

---

## 5. Hierarchische Tags, Graph-View-Gruppen & Markwhen-Zeitlinien

- **Tags & Graph View (`tags-verwalten`)**: pflegt hierarchische Tags ausschließlich im YAML-Frontmatter (`tags:`), führt `TAG_REGISTER.md` im Stammverzeichnis und synchronisiert `colorGroups` in `.obsidian/graph.json`, ohne übrige Einstellungen zu überschreiben (Säulen-Tags stets über allgemeinen Struktur-Tags).
- **Markwhen-Zeitlinien (`10_zeitlinie/`)**: `.mw`-Dateien lassen sich direkt in Obsidian über das Plugin **Markwhen** öffnen (zusätzlich zu `timeline-markwhen` → `mw-exportieren`). Trage `timeline.center` und `timeline.ranges` im YAML-Header mit dem aktuellen Weltdatum ein, damit die Bereichsschaltflächen auf das Weltdatum statt auf das heutige Realdatum zentrieren.

---

## 6. Empfohlene Obsidian-Plugins & Anti-Konflikt-Einstellungen

| Plugin | Typ | Empfohlene Einstellung / Anti-Konflikt-Hinweis |
| :--- | :--- | :--- |
| **Obsidian Bases** | Core (nativ) | Plugin-freie Alternative zu Dataview mit Inline-Bearbeitung. |
| **Dataview** | Community | Ideal zum Lesen/Nachschlagen; *Enable JavaScript Queries* nur für den `dataviewjs`-Block aktivieren. |
| **Extended Graph** | Community | Geometrische Formen nach `typ`, lesbare Namen (`titel`/`sc`), Eigenschaftsfilter in der Legende und angepinnte Inselzustände (`pinNodes`) über `vault_index.py sync-islands`. |
| **Hide Folders** | Community | Blendet Ordner im Datei-Explorer aus (getrennt von `userIgnoreFilters`). `index_werkzeuge` bei Bedarf ergänzen. |
| **Folder Notes** | Community | *Inside folder*, Vorlage `README` (strikte Großschreibung `README.md`), *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*. *Use wikilinks* betrifft nur `folder-overview`-Blöcke. |
| **Omnisearch** | Community | Sofortsuche; empfohlen `ignoreDiacritics: true` und `excerptSkipFrontmatter: true`. |
| **Hover Editor** | Community | Schnelle Vorschau/Bearbeitung beim Hovern. |
| **Markwhen** | Community | Direkte Ansicht der `.mw`-Quellen unter `10_zeitlinie/markwhen/`. |
| **Iconize** | Community | Native Lucide-Icons (`Li...`) einheitlich für die zehn Bände und Wurzel-Masterdateien. |
| **Style Settings** (+ *ITS Theme*) | Community | Tischtaugliches Rollenspiel-Theme ohne Eingriff in `.md`-Dateien. |
| **Excalidraw** | Community | Karten/Skizzen in eigenem Ordner außerhalb der Wurzel (von Verwaist-Warnungen ausgenommen). |
| **Obsidian Git** | Community | **Auto-Commit und Auto-Push auf OFF**, wenn KI-Agenten am selben Workspace arbeiten. |

### 6.1 Nativer Graph View (`.obsidian/graph.json`) & Lesezeichen (`.obsidian/bookmarks.json`)
- **Kompakte Standardabfrage**: `-tag:#typ/index -tag:#typ/dashboard -tag:#typ/bibel -tag:#typ/sc-original -tag:#typ/sc-modul -tag:#typ/kampagne`
- **Aufräum-Optionen**: `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`.
- **Bewährte freie Physik**: `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`.
- **Untergraph-Lesezeichen**: vorgefertigte Abfragen (siehe `TAG_REGISTER.md`) nicht-destruktiv in `.obsidian/bookmarks.json` einfügen.

### 6.2 Empfohlene Konfiguration für **Extended Graph** (`extended-graph`)
- **Saubere Feature-Flags („keine Regenbogen-Kanten“)**: `enableFeatures.graph`: `auto-enabled`, `shapes`, `focus`, `names`, `properties`, `folders: true`; **`tags`, `links`, `linksSameColorAsNode`, `arrows`, `imagesFromProperty`, `imagesFromEmbeds: false`**. `localgraph` analog mit `folders: false`.
- **Legend-Filter**: `additionalProperties`: `typ`, `<gebiet>`, `band`, `status` (`showOnGraph: false`, `enableByDefault: true`, `collapsedLegendRows`).
- **Formen (`shapeQueries` auf `typ`)**: `star5` (`sc`), `diamond` (`nsc`), `square` (`ort|region|<gebiet>`), `hexagon` (`fraktion`), `triangle` (`gegenstand`), `pentagon` (`sitzung`), `octagon` (`gesetz|mandat`), `circle` (Standard).
- **Lesbare Namen & Fokus**: `usePropertiesForName: ["titel", "sc"]`, `showOnlyFileName: true`, `noExtension: true`, `addBackgroundToName: true`, `showNamesWhenNeighborHighlighted: true`, `focusScaleFactor: 1.8`, `zoomFactor: 2`, `highlightOpenNodes: true`, `showPinIcon: false`, `maxNodes: max(500, N*2)`.
- **Physik für Inselzustände (`pinNodes`)**: `centerStrength: 0.0`, `repelStrength: 2`, `linkStrength: 0.05`, `linkDistance: 250`; Dichten (`dense`: `1.6 / 0.62 / -0.3`, `medium`: `1.75 / 0.78 / -0.7`, `focus`: `1.95 / 0.85 / -1.7` + `showOrphans: true`).
- **Deterministisches Layout**: `index_werkzeuge/vault_index.py sync-islands` (Skill `vault-index`) + optionaler Override `index_werkzeuge/benutzerdefinierte_inseln.json`.

> **Hinweis für lokale WebApps / Markdown-Parser**: Wenn das Repository eine statische Seite oder einen lokalen Parser speist, das YAML-Frontmatter (`--- ... ---`) vor dem Markdown-→-HTML-Rendering entfernen.
