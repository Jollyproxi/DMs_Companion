# DMs_Companion mit Obsidian verwenden

**Obsidian** ist dein Spielleiter-Schirm (Lesen am Tisch, Graph View, Backlinks, Canvas, Tablet-/Mobilzugriff). **DMs_Companion** ist der KI-Kampagnen-Archivar, der rohe Notizen, Transkripte und Ideen in einen geordneten, verlinkten Vault ohne Halluzinationen verwandelt.

Beide Werkzeuge arbeiten auf **demselben lokalen Ordner** aus `.md`-Dateien — kein Lock-in, kein proprietärer Export und **kein Git erforderlich**.

* Allgemeine Installationsanleitung und Übersicht aller 14 Skills: [NUTZUNGSANLEITUNG.md](NUTZUNGSANLEITUNG.md)

---

## 1. Wie es funktioniert (Zwei Apps auf demselben Ordner)

Obsidian ist eine lokale Markdown-Wissens-App: Sie enthält **keinen** integrierten KI-Agenten und liest weder `AGENTS.md` noch `.agents/skills/` nativ. Der sauberste und zu 100 % kompatible Ablauf nutzt **zwei Apps auf demselben Vault-Ordner**:

1. **Obsidian** — öffne deinen Kampagnenordner als Vault, um Bögen zu lesen, die Graph View zu erkunden, SL-Geheimnisse am Tisch einzuklappen und Dashboards zu nutzen.
2. **Eine Agent-Skills-fähige KI-App** — öffne **genau denselben Ordner** in **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode** oder **Gemini CLI**, um alle 14 Archivar-Skills (`welt-initialisieren`, `sitzungsprotokoll`, `charakter-dossier`, `schritt-fuer-schritt-audit` usw.) auszuführen.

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

Wenn `.obsidian/app.json` in deinem Vault bereits existiert, **überschreibt `welt-initialisieren` sie niemals** — es zeigt dir nur die empfohlenen Schlüssel zum Zusammenführen.

---

## 4. Stufe 2 — Obsidian-Enhanced (Upgrades für den Spieltisch)

Wenn du **Stufe 1 + 2** aktivierst, nutzt der Archivar zusätzliche Obsidian-Funktionen (vermerkt in der Wurzel-`README.md` deiner Welt):

* **YAML-Frontmatter (Eigenschaften) synchronisiert mit `🛡️`-Badges**: Optionale Eigenschaften am Dateianfang (`typ`, `geprueft`, `geaendert`, `status`, `fraktion`, `ort`, `kampagne`, `tags`), stets synchron zum sichtbaren Badge `> 🛡️ *Geprüft: ... | Geändert: ...*` — ideal für **Obsidian Bases** oder **Dataview**.
* **Einklappbare SL-Geheimnis-Callouts**: Reine SL-Abschnitte nutzen `> [!warning]- SL-Geheimnis` (am Tisch in Obsidian standardmäßig eingeklappt, auf GitHub weiterhin lesbar) unter Beibehaltung der `kampagnenwissen`-Markierungen.
* **Starter-Dashboard (`OBSIDIAN_DASHBOARD.md`)**: Sofort nutzbare Abfragen für ungeprüfte/nach Audit geänderte Bögen sowie NSCs nach Ort und Fraktion.
* **Mermaid & Markwhen**: Mermaid-Diagramme der SC-Aufhänger in Sitzungsprotokollen werden nativ in Obsidian gerendert; erzeugte `.html`- / `.svg`-Exporte in `10_zeitlinie/exporte/` lassen sich direkt aus Vault-Notizen verlinken.

---

## 5. FAQ für Obsidian-Nutzende

* **Kann ich die 14 Skills *innerhalb* von Obsidian über ein Chat-/RAG-Plugin ausführen?**
  Normale Obsidian-Chat-/RAG-Plugins eignen sich gut für Fragen an Notizen, erkennen und orchestrieren aber **weder** `.agents/skills/*/SKILL.md` **noch** `AGENTS.md`. Für geführte Interviews und notarielle Audits in der Obsidian-Seitenleiste bräuchte man ein Agent-Wrapper-/Terminal-Plugin auf Basis von Claude Code, OpenCode o. Ä. — der **Zwei-Apps-Workflow** oben bietet sofort 100 % des Toolkits.
* **Kann ich meinen Vault für Sitzungen auf Tablet oder Smartphone synchronisieren?**
  Ja. Obsidian Sync, iCloud, Syncthing oder OneDrive synchronisieren die `.md`-Dateien wie gewohnt; dein KI-Assistent läuft nur auf dem PC beim Vorbereiten oder Protokollieren.
* **Meldet `struktur-validieren` Warnungen für `.obsidian/` oder `OBSIDIAN_DASHBOARD.md`?**
  Nein. `.obsidian/`, `OBSIDIAN-ANLEITUNG.md` und `OBSIDIAN_DASHBOARD.md` sind von Warnungen zu verwaisten Dateien ausgenommen; bei vorhandenem `.obsidian/` kann `struktur-validieren` optional verbliebene `[[Wikilinks]]` oder Abweichungen zwischen YAML- und `🛡️`-Daten melden.
