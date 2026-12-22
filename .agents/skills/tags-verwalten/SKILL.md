---
name: tags-verwalten
description: "Use when: hierarchische Tags im YAML-Frontmatter für Obsidian verwalten, das TAG_REGISTER.md der Welt anlegen oder aktualisieren (Struktur-Tags und Säulen-Tags für bestimmte NSC/SC/Handlungsstränge/Fraktionen/Orte), die colorGroups der Graph View in .obsidian/graph.json synchronisieren ohne bestehende Einstellungen zu überschreiben, doppelte Tags umbenennen/zusammenführen oder die Tag-Konsistenz im gesamten Vault prüfen."
argument-hint: "Aktion (tags-initialisieren, tags-zuweisen, tag-registrieren, tag-umbenennen, graph-synchronisieren, tags-pruefen) und Ziel"
user-invocable: true
disable-model-invocation: false
---

# Skill: Obsidian-Tag- & Graph-View-Gruppenverwaltung (`tags-verwalten`)

Dieser Skill steuert die **hierarchische Tag-Taxonomie** im YAML-Frontmatter der Notizen und deren Zuordnung zu den Farbgruppen (**`colorGroups`**) der **Obsidian Graph View** (`.obsidian/graph.json`) — strukturiert, kanontreu und ohne Tag-Wildwuchs.

---

## 1. Regeln und Prinzipien

1. **Nur YAML-Frontmatter (`tags:`)**: Tags stehen **ausschließlich** in der YAML-Eigenschaft `tags:` am Dateianfang (niemals als Inline-`#tag` im Fließtext), damit das Markdown auf GitHub sauber bleibt und nativ von Obsidian Graph View, Tag-Ansicht, Bases und Dataview gelesen wird.
2. **YAML-Tag-Syntax**:
   - Kein führendes `#` in der YAML-Liste (z. B. `- typ/nsc`, **nicht** `- #typ/nsc`).
   - Nur **Kleinbuchstaben**, **Bindestrich-Slugs** statt Leerzeichen, **ohne Umlaute/Akzente**, Sonderzeichen oder numerische Ordnerpräfixe (z. B. `kosmologie` statt `01_kosmologie`, `nsc/lord-malakor`, `handlung/rote-verschwoerung`).
   - `/` für Hierarchien verwenden (`<Praefix>/<Wert>`).
3. **Notarielle Treue (keine Tag-Explosion)**:
   - **Struktur-Tags** (`typ/...`, `status/...` usw.) werden deterministisch aus Band und Metadaten abgeleitet.
   - **Säulen-Tags** (`nsc/...`, `sc/...`, `fraktion/...`, `ort/...`, `handlung/...`, `bogen/...` sowie eigene Präfixe) werden **nur** für zentrale Entitäten, Fraktionen oder Handlungsstränge angelegt, die die SL ausdrücklich wählt — niemals automatisch für jede Nebenfigur.
   - Tags niemals ohne Bestätigung der SL auf Notizen schreiben oder ändern.
4. **`🛡️`-Badge und Frontmatter-Synchronisation**: Bei Notizen mit Level-2-YAML-Frontmatter (`geprueft`/`geaendert`) Daten **immer als quotierte Strings** (`"JJJJ-MM-TT"`, `"NICHT_VALIDIERT"` oder `""`) und am primären Kopf-Badge `> 🛡️ *Geprüft: ... | Geändert: ...*` ausgerichtet halten. Tag-Pflege ist kein Inhalts-Audit: `geprueft` und `geaendert` bei rein strukturellen Änderungen niemals hochsetzen.
5. **Schutz von `.obsidian/graph.json`**: Eine vorhandene `.obsidian/graph.json` niemals blind überschreiben. Alle persönlichen Einstellungen der SL (Graph-Physik, Filter, Anzeigeoptionen) bleiben erhalten; nur `colorGroups` wird nach Bestätigung aktualisiert.

---

## 2. Kanonische Hierarchische Taxonomie

Das kanonische Tag-Register der Welt ist **`TAG_REGISTER.md`** im Vault-Stammverzeichnis (vollständige Vorlage in [references/graph-groups.md](references/graph-groups.md)).

### A. Struktur-Tags (aus Band und Status abgeleitet)
| Präfix | Zweck | Beispiele |
| :--- | :--- | :--- |
| `typ/` | Kanonischer Notiztyp | `typ/sc`, `typ/nsc`, `typ/ort`, `typ/fraktion`, `typ/gegenstand`, `typ/brauch`, `typ/fest`, `typ/ereignis`, `typ/gesetz`, `typ/sitzung`, `typ/region`, `typ/volk`, `typ/index` |
| `status/` | Narrativer oder operativer Lebenszyklus | `status/aktiv`, `status/inaktiv`, `status/verstorben`, `status/geloest`, `status/laufend`, `status/geheim`, `status/archiviert` |
| `wissen/` | Visuelle Zugriffsübersicht (ersetzt nicht `kampagnenwissen`) | `wissen/nur-sl`, `wissen/gruppe`, `wissen/allgemein` |
| `kampagne/` | Kampagnenzugehörigkeit | `kampagne/chroniken-des-nordens` |

### B. Säulen-Tags (nur von der SL freigegebene Schlüssel-Entitäten/-Themen)
Zum Einfärben oder Isolieren aller Notizen rund um ein zentrales Element in der Graph View (Notizen, Orte, Gegenstände, Protokolle, Links):

| Präfix | Zweck | Beispiel |
| :--- | :--- | :--- |
| `nsc/` | Zentraler NSC oder Hauptantagonist | `nsc/lord-malakor` |
| `sc/` | Handlungsfaden eines bestimmten SC | `sc/kaelen` |
| `fraktion/` | Übergreifendes Cluster einer Schlüsselfraktion | `fraktion/eiserne-bruderschaft` |
| `ort/` | Wiederkehrender geografischer oder städtischer Knotenpunkt | `ort/hohenfels` |
| `handlung/` | Handlungsstrang, Mysterium oder Ermittlung | `handlung/rote-verschwoerung` |
| `bogen/` | Erzählbogen oder Kampagnenstaffel | `bogen/fall-der-krone` |

### C. Eigene Präfixe der SL
Die SL kann in `TAG_REGISTER.md` beliebige weitere Präfixe definieren (z. B. `gottheit/`, `aera/`, `gilde/`, `raetsel/`). Der Skill behandelt und prüft sie genauso wie die Standardpräfixe.

---

## 3. Betriebsmodi

Nutze das strukturierte Frage-Werkzeug der Umgebung, falls verfügbar (z. B. `vscode_askQuestions`, `AskUserQuestion`, `ask_question`), andernfalls frage direkt im Chat.

### 1. `tags-initialisieren` — Register und Graph anlegen
1. Prüfen, ob `TAG_REGISTER.md` bereits im Stammverzeichnis existiert; falls ja, nicht überschreiben, sondern Ergänzungen vorschlagen.
2. Die SL fragen:
   - Welche Struktur- und Säulen-Präfixe aktiviert werden sollen.
   - Welche **eigenen Präfixe** hinzukommen sollen.
   - Ob erste **Säulen-Tags** (zentrale NSC, SC, Fraktionen, Handlungsstränge) sofort eingetragen werden sollen.
   - Ob `colorGroups` in `.obsidian/graph.json` direkt erstellt/aktualisiert werden sollen.
3. `TAG_REGISTER.md` aus [references/graph-groups.md](references/graph-groups.md) anlegen und nach Bestätigung `.obsidian/graph.json` konfigurieren.

### 2. `tags-zuweisen` — Halbautomatischer Vorschlag und Zuweisung
1. Umfang festlegen (Einzeldatei, Ordner oder gesamtes Archiv); technische Verzeichnisse (`.git`, `.agents`, `.github`, `.claude`, `.codex`, `.obsidian`, `node_modules`, `graphify-out`) ausschließen.
2. `TAG_REGISTER.md` lesen (falls nicht vorhanden, zuerst `tags-initialisieren` vorschlagen).
3. Für jede `.md`-Datei im Umfang:
   - **Struktur-Tags** passend zu Band, Ordner und vorhandenen Metadaten bestimmen.
   - **Relative Markdown-Links** und Textnennungen auf Treffer gegen **bereits registrierte Säulen-Tags** in `TAG_REGISTER.md` prüfen.
   - Niemals neue Säulen-Tags erfinden: wiederkehrende Entitäten ohne Tag separat als Kandidaten für `tag-registrieren` auflisten.
4. Der SL eine Übersichtstabelle zeigen:
   `Datei | Aktuelle Tags | Vorgeschlagene Tags | Begründung`
5. Erst nach Bestätigung der SL den Schlüssel `tags:` im YAML-Frontmatter erstellen oder aktualisieren (alle anderen YAML-Felder sowie Prüf-/Änderungsdaten bleiben erhalten).

### 3. `tag-registrieren` und `tag-umbenennen` — Lebenszyklus
- **`tag-registrieren`**:
  1. (Falls nicht angegeben) Präfix, normalisierten Slug, optionalen Link zur kanonischen Notiz, Kurzbeschreibung und Hex-Farbe für die Graph View erfragen.
  2. Eintrag in `TAG_REGISTER.md` hinzufügen.
  3. Anbieten, sofort passende Notizen vorzuschlagen (`tags-zuweisen`) und `.obsidian/graph.json` abzugleichen (`graph-synchronisieren`).
- **`tag-umbenennen`** (Umbenennen oder Zusammenführen von Duplikaten):
  1. Vorschau aller `.md`-Dateien mit dem alten Tag sowie `TAG_REGISTER.md` und `.obsidian/graph.json` zeigen.
  2. Erst nach Bestätigung überall ersetzen (Duplikate in `tags:` entfernen), Register aktualisieren und `colorGroups` angleichen.

### 4. `graph-synchronisieren` — `.obsidian/graph.json` abgleichen
1. `TAG_REGISTER.md` lesen und `colorGroups` gemäß [references/graph-groups.md](references/graph-groups.md) aufbauen.
2. **Obsidian-Prioritätsregel (von oben nach unten)**: In der Graph View gewinnt die **erste** passende Regel. Immer so sortieren:
   1. Spezifische Säulen- und eigene Tags (`tag:#nsc/...`, `tag:#sc/...`, `tag:#handlung/...`, `tag:#bogen/...`, `tag:#fraktion/...`, `tag:#ort/...`).
   2. Spezifische Kampagnen-/Status-Tags (falls eingefärbt).
   3. Allgemeine Struktur-Tags (`tag:#typ/nsc`, `tag:#typ/sc`, `tag:#typ/ort`, `tag:#typ/fraktion` usw.).
3. Falls `.obsidian/graph.json` bereits existiert:
   - Das gesamte JSON einlesen und **alle übrigen Schlüssel unverändert erhalten** (`collapse-filter`, `showTags`, `nodeSizeMultiplier`, `repelStrength` usw.).
   - Vorschau der Änderungen an `colorGroups` zeigen (hinzugefügt, aktualisiert, neu sortiert oder beibehalten).
4. `.obsidian/graph.json` **nur** nach Bestätigung der SL schreiben. Falls `.obsidian/` noch nicht existiert, darauf hinweisen und vor dem Erstellen bestätigen lassen.

### 5. `tags-pruefen` — Konsistenzprüfung des Vaults
Gesamtes Archiv (ohne technische Verzeichnisse) prüfen und tabellarisch melden:
- 🏷️ **Nicht registrierte Tags**: im YAML-Frontmatter vorhanden, aber nicht in `TAG_REGISTER.md`.
- ⚠️ **Fehlerhafte oder doppelte Tags**: Großbuchstaben, Leerzeichen, Umlaute, `#` im YAML, ähnliche Schreibweisen (z. B. `nsc/malakor` vs. `nsc/lord-malakor`).
- 🕳️ **Verwaiste Register-Tags**: in `TAG_REGISTER.md` eingetragen, aber in keiner Notiz genutzt.
- 🚫 **Inline-`#tag`-Funde im Text**: `#tag` außerhalb des YAML-Frontmatters (Überschriften, Hex-Farben, Ankerlinks und Codeblöcke ignorieren).
- 🎨 **Abweichung zu `.obsidian/graph.json`**: fehlende Farbgruppen, abweichende Farben oder allgemeine Regeln vor spezifischen Regeln.

Gezielte Korrekturen vorschlagen und nichts ohne Bestätigung ändern.

---

## 4. Integration mit anderen Skills

- **`welt-initialisieren`**: bietet bei aktivem Obsidian Level 2 an, `TAG_REGISTER.md` über `tags-initialisieren` anzulegen.
- **`struktur-validieren`**: führt `TAG_REGISTER.md` als kanonische Stammdatei (keine Verwaist-Warnung) und kann Abweichungen für `tags-pruefen` vormerken.
- **`charakter-dossier` / `magischer-gegenstand` / `brauch-fest-ereignis` / `sitzungsprotokoll`**: schlägt beim Anlegen neuer Notizen passende Struktur-Tags und registrierte Säulen-Tags vor, sofern `TAG_REGISTER.md` existiert.
- **`kampagnenwissen`**: `wissen/...`-Tags sind nur ein visueller Filter; die kanonischen Zeilen `> **Wissen:** ...` unter jedem Fakt bleiben die maßgebliche Quelle.
- **`eigennamen-verlinken`**: YAML-Tags **ersetzen niemals** relative Markdown-Links `[Name](pfad/datei.md)` im Fließtext; im YAML-Frontmatter stehen keine Markdown-Links.
- **`pruefungsstatus`**: `🛡️`-Badges bei Tag-Updates unverändert lassen und abweichende Daten melden.


## Ausschluss Lokaler Index & *Index-First*-Hinweis

- Schließe `index_werkzeuge/` und `.venv/` stets von Kanon-Scans und Waisen-Prüfungen aus.
- Sind **Extended Graph** und `index_werkzeuge/vault_index.py` vorhanden, nach `colorGroups`-Änderungen `python index_werkzeuge/vault_index.py sync-islands` vorschlagen.
