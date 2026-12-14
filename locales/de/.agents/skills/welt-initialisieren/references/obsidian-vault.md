# Obsidian-Vault-Integration (`welt-initialisieren`)

Operative Referenz zur Einrichtung eines `DMs_Companion`-Weltordners als **Obsidian-Vault** (Stufe 1 *Obsidian-Ready* und Stufe 2 *Obsidian-Enhanced*), ohne die Kompatibilität mit GitHub oder anderen KI-Harnesses zu beeinträchtigen.

---

## 1. Stufe 1 — Starter-Konfiguration `.obsidian/app.json`

Wenn die SL **Stufe 1** (oder **Stufe 1 + 2**) wählt, prüfe zuerst, ob `.obsidian/app.json` bereits existiert:

- **Falls `.obsidian/app.json` NICHT existiert**: lege `.obsidian/app.json` mit folgendem Inhalt an:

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

- **Falls `.obsidian/app.json` BEREITS existiert**: **niemals überschreiben**. Zeige der SL die empfohlenen Schlüssel zum manuellen Zusammenführen (oder über *Einstellungen → Dateien und Links* in Obsidian):
  - `useMarkdownLinks`: `true` (*[[Wikilinks]] verwenden* = AUS, um Standard-Markdown-Links `[Name](relativer/pfad/datei.md)` beizubehalten).
  - `newLinkFormat`: `"relative"` (*Neues Link-Format* = *Relativer Pfad zur Datei*).
  - `userIgnoreFilters`: `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` aufnehmen, damit KI-Hilfsdateien Suche, Backlinks und Graph View nicht überladen.

---

## 2. Stufe 2 — Obsidian-Enhanced-Funktionen (Optional)

Wenn die SL **Stufe 1 + 2** aktiviert, vermerke diese Wahl in der Wurzel-`README.md` der Welt (z. B. `Obsidian-Modus: Stufe 1 + 2 (YAML-Frontmatter, SL-Callouts, Dashboard)`).

### A. YAML-Frontmatter (Eigenschaften) synchronisiert mit `🛡️`-Badges
- YAML-Frontmatter ist **pro Welt optional (Opt-in)**. Wenn aktiviert, können neue und geprüfte Bögen am Dateianfang enthalten:

```yaml
---
typ: nsc
geprueft: NICHT_VALIDIERT
geaendert: 2026-12-15
status: aktiv
fraktion: ""
ort: ""
kampagne: ""
tags:
  - nsc
---
```

*(Passe die Felder an den jeweiligen Band an: `typ` aus `sc`, `nsc`, `ort`, `fraktion`, `gegenstand`, `brauch`, `fest`, `ereignis`, `gesetz`, `sitzung`, `index` usw.)*

- **Synchronisationsregel**: `geprueft` und `geaendert` im YAML-Frontmatter müssen **immer synchron** zum sichtbaren Badge `> 🛡️ *Geprüft: JJJJ-MM-TT | Geändert: JJJJ-MM-TT*` bleiben (sowie ggf. zu den Markierungen von `kampagnenwissen`).
- **Ausnahme Eigennamen als Verknüpfungen**: Werte innerhalb des YAML-Frontmatter-Blocks (`--- ... ---`) sind gemäß `AGENTS.md` von der Markdown-Link-Regel ausgenommen, damit Obsidian-Eigenschaften und Tabellenansichten sauber funktionieren.

### B. Einklappbare Callouts für SL-Geheimnisse
Verwende für reine SL-Abschnitte (z. B. in `06_aufhaenger_und_sl_geheimnisse.md`, NSC-Bögen oder Protokollen) Obsidian-kompatible einklappbare Callouts unter Beibehaltung der `kampagnenwissen`-Markierungen:

```markdown
> [!warning]- SL-Geheimnis
> **Wissen:** Nur SL
> Geheimer Text, der nur der Spielleitung bekannt ist.
```

Das `-` nach `[!warning]` klappt den Block in Obsidian am Spieltisch standardmäßig ein, während er auf GitHub und in jedem anderen Markdown-Viewer lesbar bleibt.

### C. Starter-Obsidian-Dashboard (Optional)
Auf Wunsch (oder bei Einrichtung mit Stufe 1 + 2) kannst du `OBSIDIAN_DASHBOARD.md` im Wurzelverzeichnis der Welt mit Beispielansichten für **Obsidian Bases** / **Dataview** und Direktlinks zu `10_zeitlinie/exporte/` anlegen:

```markdown
# Obsidian-Dashboard der Spielleitung

> 🛡️ *Geprüft: [HEUTIGES_DATUM] | Geändert: [HEUTIGES_DATUM]*

Nachschlageansicht für den Spieltisch (erfordert das Kern-Plugin **Bases** oder das Community-Plugin **Dataview** für dynamische Abfragen).

## Schnellindizes
- [Weltenbibel](WELTENBIBEL.md)
- [Prüfungsstatus](PRUEFUNGSSTATUS.md)
- [Chronologie & Zeitlinie](10_zeitlinie/README.md) · [Markwhen-Exporte](10_zeitlinie/exporte/README.md)

## Beispiel-Dataview-Abfrage — Ungeprüfte oder nach Audit geänderte Bögen
```dataview
TABLE typ, geprueft, geaendert
FROM ""
WHERE geprueft = "NICHT_VALIDIERT" OR (geaendert > geprueft)
SORT geaendert DESC
```

## Beispiel-Dataview-Abfrage — NSCs nach Ort und Fraktion
```dataview
TABLE ort, fraktion, status
FROM "05_charaktere"
WHERE typ = "nsc"
SORT file.name ASC
```
```

### D. Markwhen-Zeitlinien in Obsidian (`10_zeitlinie/exporte/`)
- `.mw`-Quelldateien verbleiben in `10_zeitlinie/markwhen/`.
- Wenn `.html`- oder `.svg`-Exporte unter `10_zeitlinie/exporte/` erzeugt werden (über `timeline-markwhen` → `mw-exportieren`), verlinke sie per normalem Markdown-Link aus Vault-Notizen oder `10_zeitlinie/exporte/README.md`.
