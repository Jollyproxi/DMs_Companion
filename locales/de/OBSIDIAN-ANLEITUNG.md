# DMs_Companion mit Obsidian verwenden

**Obsidian** ist dein Spielleiter-Schirm (Lesen am Tisch, Graph View, Backlinks, Canvas, Tablet-/Mobilzugriff). **DMs_Companion** ist der KI-Kampagnen-Archivar, der rohe Notizen, Transkripte und Ideen in einen geordneten, verlinkten Vault ohne Halluzinationen verwandelt.

Beide Werkzeuge arbeiten auf **demselben lokalen Ordner** aus `.md`-Dateien — kein Lock-in, kein proprietärer Export und **kein Git erforderlich**.

* Allgemeine Installationsanleitung und Übersicht aller 16 Skills: [NUTZUNGSANLEITUNG.md](NUTZUNGSANLEITUNG.md)

---

## 1. Wie es funktioniert (Zwei Apps auf demselben Ordner)

Obsidian ist eine lokale Markdown-Wissens-App: Sie enthält **keinen** integrierten KI-Agenten und liest weder `AGENTS.md` noch `.agents/skills/` nativ. Der sauberste und zu 100 % kompatible Ablauf nutzt **zwei Apps auf demselben Vault-Ordner**:

1. **Obsidian** — öffne deinen Kampagnenordner als Vault, um Bögen zu lesen, die Graph View zu erkunden, SL-Geheimnisse am Tisch einzuklappen und Dashboards zu nutzen.
2. **Eine Agent-Skills-fähige KI-App** — öffne **genau denselben Ordner** in **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode** oder **Gemini CLI**, um alle 15 Archivar-Skills (`welt-initialisieren`, `sitzungsprotokoll`, `charakter-dossier`, `schritt-fuer-schritt-audit`, `tags-verwalten` usw.) auszuführen.

Jede Änderung des Archivars auf der Festplatte erscheint sofort live in Obsidian.

---

## 2. Schnelleinrichtung ohne Git

1. Lade das Archiv `DMs_Companion-de-<harness>.zip` für deine KI-App von [GitHub Releases](https://github.com/Jollyproxi/DMs_Companion/releases) herunter (oder lade das ZIP des Branches `de` auf GitHub).
2. Entpacke das Archiv **einschließlich versteckter Ordner** (`.agents/`, `.github/`, `.claude/`, `.codex/`) in das Wurzelverzeichnis deines Obsidian-Vault-Ordners (oder in einen leeren Ordner für eine neue Welt).
3. Öffne diesen Ordner in **Obsidian** (*Ordner als Vault öffnen*) und öffne **denselben Ordner** in deinem KI-Assistenten.
4. Starte `/welt-initialisieren` (oder bitte den Archivar im Chat darum) und wähle bei der Obsidian-Frage **Stufe 1** oder **Stufe 1 + 2**.

---

## 3. Stufe 1 — Obsidian-Ready (Basiskompatibilität)

Wenn du in `welt-initialisieren` **Stufe 1** aktivierst (oder Obsidian manuell einrichtest), halten drei Einstellungen Vault und Archivar im Einklang:

| Einstellung | Wert | Warum |
| :--- | :--- | :--- |
| **`[[Wikilinks]]` verwenden** (`useMarkdownLinks: true`) | **AUS** | Behält Standard-Markdown-Links mit relativem Pfad `[Name](relativer/pfad/datei.md)` bei — nativ unterstützt von Graph View, Backlinks, GitHub und jeder KI. |
| **Neues Link-Format** (`newLinkFormat`) | **Relativer Pfad zur Datei** | Manuell in Obsidian getippte Links entsprechen der Konvention des Archivars. |
| **Ausgeschlossene Dateien** (`userIgnoreFilters`) | `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` | Verhindert, dass technische KI-Dateien Suche, Backlinks und Graph View überladen. |

Wenn `.obsidian/app.json` in deinem Vault bereits existiert, **überschreibt `welt-initialisieren` sie niemals** — es zeigt dir nur die empfohlenen Schlüssel zum Zusammenführen (oder befüllt ein leeres `{}` nach Bestätigung).

Für **bereits gefüllte Archive** enthält `welt-initialisieren` den Unterablauf **Bestehende Welt Obsidianisieren** (Interview, sicheres Zusammenführen von `app.json`, `.gitignore`, nicht-destruktive YAML-/Callout-Migration ohne Hochsetzen von `Geändert` und automatische Abschlussprüfung). Empfohlenes `.gitignore`-Muster:

```gitignore
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json
```

---

## 4. Stufe 2 — Obsidian-Enhanced (Upgrades für den Spieltisch)

Wenn du **Stufe 1 + 2** aktivierst, nutzt der Archivar zusätzliche Obsidian-Funktionen (vermerkt in der Wurzel-`README.md` deiner Welt):

* **YAML-Frontmatter (Eigenschaften) synchronisiert mit `🛡️`-Badges**: Optionale Eigenschaften am Dateianfang (`typ`, `geprueft`, `geaendert`, `status`, `fraktion`, `ort`, `kampagne`, `tags`), stets synchron zum sichtbaren Badge `> 🛡️ *Geprüft: ... | Geändert: ...*` — ideal für **Obsidian Bases** oder **Dataview**.
* **Einklappbare SL-Geheimnis-Callouts**: Reine SL-Abschnitte nutzen `> [!warning]- SL-Geheimnis` (am Tisch in Obsidian standardmäßig eingeklappt, auf GitHub weiterhin lesbar) unter Beibehaltung der `kampagnenwissen`-Markierungen.
* **Hierarchische Tags & Graph-View-Gruppen (`tags-verwalten`)**: Tags ausschließlich im YAML-Frontmatter (strukturelle `typ/`, `status/` plus von der SL freigegebene Säulen-Tags wie `nsc/<slug>`, `sc/<slug>`, `handlung/<slug>`), kanonisches `TAG_REGISTER.md` im Stammverzeichnis und sichere Synchronisation der `colorGroups` in `.obsidian/graph.json` (Säulen-Tags über allgemeinen Typen).
* **Starter-Dashboard (`OBSIDIAN_DASHBOARD.md`)**: Fertige Vorlagen für **Obsidian Bases** (nativ, ohne Plugins, Inline-Bearbeitung) und **Dataview** (sichere DQL-Abfragen, Live-Zähler `dataviewjs` für `[VOM_SL_ZU_DEFINIEREN]` und offene `TASK`-Listen).
* **Mermaid & Markwhen**: Mermaid-Diagramme in Sitzungsprotokollen werden nativ gerendert; öffne `.mw`-Dateien direkt im Plugin **Markwhen** (`timeline.center` / `timeline.ranges` auf das Weltdatum setzen) oder verlinke Exporte unter `10_zeitlinie/exporte/`.

### Empfohlene Plugins (Anti-Konflikt-Hinweise)
- **Obsidian Bases** (nativ) oder **Dataview** (*Enable JavaScript Queries* für `dataviewjs` aktivieren).
- **Hide Folders** (blendet Ordner im Explorer aus; getrennt von `userIgnoreFilters` in `app.json`).
- **Folder Notes** (*Inside folder*, Vorlage `README`, strikte Großschreibung `README.md`, *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*).
- **Omnisearch**, **Hover Editor**, **Markwhen**, **Iconize** (Lucide `Li...`), **Style Settings** (+ *ITS Theme*).
- **Excalidraw** (eigener Ordner außerhalb der Wurzel) und **Obsidian Git** (**Auto-Commit / Auto-Push OFF** bei KI-Agenten).

---

## 5. FAQ für Obsidian-Nutzende

* **Kann ich die 16 Skills *innerhalb* von Obsidian über ein Chat-/RAG-Plugin ausführen?**
  Normale Obsidian-Chat-/RAG-Plugins eignen sich gut für Fragen an Notizen, erkennen und orchestrieren aber **weder** `.agents/skills/*/SKILL.md` **noch** `AGENTS.md`. Für geführte Interviews und notarielle Audits in der Obsidian-Seitenleiste bräuchte man ein Agent-Wrapper-/Terminal-Plugin auf Basis von Claude Code, OpenCode o. Ä. — der **Zwei-Apps-Workflow** oben bietet sofort 100 % des Toolkits.
* **Kann ich ein Consumer-KI-Abo (z. B. Claude Pro/Max, Google Antigravity) in ein Drittanbieter-Plugin in Obsidian einbinden?**
  **Nein — vermeide es, OAuth-Tokens aus Consumer-Abos in Drittanbieter-Plugins zu nutzen**, da dies gegen Nutzungsbedingungen verstoßen kann. Nutze stattdessen offizielle Werkzeuge im Workspace (Zwei-Apps-Workflow), lokale Modelle oder offizielle API-Schlüssel.
* **Kann ich meinen Vault für Sitzungen auf Tablet oder Smartphone synchronisieren?**
  Ja. Obsidian Sync, iCloud, Syncthing oder OneDrive synchronisieren die `.md`-Dateien wie gewohnt; dein KI-Assistent läuft nur auf dem PC beim Vorbereiten oder Protokollieren.
* **Meldet `struktur-validieren` Warnungen für `.obsidian/` oder `OBSIDIAN_DASHBOARD.md`?**
  Nein. `.obsidian/`, `OBSIDIAN-ANLEITUNG.md`, `OBSIDIAN_DASHBOARD.md` und `TAG_REGISTER.md` sind von Warnungen zu verwaisten Dateien ausgenommen; bei vorhandenem `.obsidian/` kann `struktur-validieren` optional verbliebene `[[Wikilinks]]`, Abweichungen zwischen YAML- und `🛡️`-Daten oder Tag-/Register-Abweichungen melden.
