# Tag-Register & Graph-View-Farbgruppen (`tags-verwalten`)

Arbeitsreferenz und kanonische Vorlagen für **`TAG_REGISTER.md`** (Vault-Stammverzeichnis) sowie **`colorGroups`** in **`.obsidian/graph.json`**.

---

## 1. Vorlage für `TAG_REGISTER.md`

```markdown
# Kanonisches Tag-Register

> 🛡️ *Geprüft: UNGEPRUEFT | Geändert: JJJJ-MM-TT*

Offizielle YAML-Tag-Taxonomie der Welt für Filter, **Obsidian Bases / Dataview** und Farbgruppen der **Graph View** (`.obsidian/graph.json`).

> **Kurzregeln**: Tags ausschließlich im YAML-Frontmatter (`tags:`), ohne `#`, nur Kleinbuchstaben und Bindestrich-Slugs. Säulen-Tags werden nur für von der SL freigegebene Schlüssel-Entitäten oder -Themen angelegt.

---

## 1. Struktur-Präfixe

| Präfix | Bedeutung | Zulässige Werte / Beispiele |
| :--- | :--- | :--- |
| `typ/` | Kanonischer Notiztyp | `typ/sc`, `typ/nsc`, `typ/ort`, `typ/fraktion`, `typ/gegenstand`, `typ/brauch`, `typ/fest`, `typ/ereignis`, `typ/gesetz`, `typ/sitzung`, `typ/region`, `typ/volk`, `typ/index` |
| `status/` | Operativer oder narrativer Status | `status/aktiv`, `status/inaktiv`, `status/verstorben`, `status/geloest`, `status/laufend`, `status/geheim`, `status/archiviert` |
| `wissen/` | Visuelle Zugriffsübersicht (ersetzt nicht `kampagnenwissen`) | `wissen/nur-sl`, `wissen/gruppe`, `wissen/allgemein` |
| `kampagne/` | Kampagnenzugehörigkeit | `kampagne/<kampagnen-slug>` |

---

## 2. Eigene Präfixe der SL

| Präfix | Bedeutung | Beispiel |
| :--- | :--- | :--- |
| *(noch keine)* | — | — |

---

## 3. Freigegebene Säulen-Tags

Spezifische Tags, die in der Graph View alles rund um zentrale NSC, SC, Fraktionen, Orte, Handlungsstränge oder Erzählbögen bündeln.

| Tag | Kategorie | Kanonische Notiz | Bedeutung / Vergabekriterium | Graph-Farbe (Hex) |
| :--- | :--- | :--- | :--- | :--- |
| `nsc/beispiel-antagonist` | Schlüssel-NSC | `[NSC-Name](pfad/datei.md)` | Beispiel: durch echten von der SL freigegebenen NSC ersetzen | `#E74C3C` |
| `handlung/beispiel-raetsel` | Handlung | `[Handlung oder Protokoll](pfad/datei.md)` | Beispiel: durch echten von der SL freigegebenen Strang ersetzen | `#E84393` |

---

## 4. Prioritätsreihenfolge in `.obsidian/graph.json`

In der Obsidian Graph View gewinnt die **erste Regel** in `colorGroups`, die auf einen Knoten zutrifft:

1. **Säulen- und eigene Tags** (`nsc/...`, `sc/...`, `handlung/...`, `bogen/...`, `fraktion/...`, `ort/...`).
2. **Status-/Kampagnen-Tags** (falls explizit eingefärbt).
3. **Allgemeine Struktur-Tags** (`typ/...`).
```

---

## 2. Schema von `.obsidian/graph.json` (`colorGroups`)

In Obsidian ist jede Farbgruppe der Graph View ein JSON-Objekt mit zwei Pflichtfeldern:

```json
{
  "query": "tag:#<tag>",
  "color": {
    "a": 1,
    "rgb": 15158332
  }
}
```

### Umrechnung von Hex (`#RRGGBB`) in Obsidian-Dezimalwert `rgb`
Obsidian speichert Farben als 24-Bit-Ganzzahl:

`rgb = (R * 65536) + (G * 256) + B`

Beispiel: `#E74C3C` → `R = 231 (0xE7)`, `G = 76 (0x4C)`, `B = 60 (0x3C)` → `(231 * 65536) + (76 * 256) + 60 = 15158332`.

### Vollständiges `colorGroups`-Beispiel (korrekte Prioritätsreihenfolge)

```json
{
  "colorGroups": [
    {
      "query": "tag:#nsc/lord-malakor",
      "color": { "a": 1, "rgb": 15158332 }
    },
    {
      "query": "tag:#handlung/rote-verschwoerung",
      "color": { "a": 1, "rgb": 15221651 }
    },
    {
      "query": "tag:#typ/sc",
      "color": { "a": 1, "rgb": 3066993 }
    },
    {
      "query": "tag:#typ/nsc",
      "color": { "a": 1, "rgb": 3447003 }
    },
    {
      "query": "tag:#typ/ort",
      "color": { "a": 1, "rgb": 15105570 }
    },
    {
      "query": "tag:#typ/fraktion",
      "color": { "a": 1, "rgb": 10181046 }
    },
    {
      "query": "tag:#typ/gegenstand",
      "color": { "a": 1, "rgb": 15844367 }
    },
    {
      "query": "tag:#typ/ereignis OR tag:#typ/fest OR tag:#typ/brauch",
      "color": { "a": 1, "rgb": 1752220 }
    },
    {
      "query": "tag:#typ/sitzung",
      "color": { "a": 1, "rgb": 9807270 }
    }
  ]
}
```

> **Wichtig**: Falls `.obsidian/graph.json` bereits andere Schlüssel enthält (`collapse-filter`, `search`, `showTags`, `showOrphans`, `nodeSizeMultiplier`, `repelStrength` usw.), **alle erhalten** und nach Bestätigung der SL ausschließlich `colorGroups` ändern.

### Empfohlene Presets für den nativen Graph View (freie Physik)
- **`search`**: `-tag:#typ/index -tag:#typ/dashboard -tag:#typ/bibel -tag:#typ/sc-original -tag:#typ/sc-modul -tag:#typ/kampagne`
- **Aufräumen**: `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`
- **Gewichte & Kräfte**: `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`
- **Untergraph-Lesezeichen (`.obsidian/bookmarks.json`)**: vorgefertigte Abfragen nicht-destruktiv als Suchlesezeichen sichern.
- **Extended-Graph-Hinweis**: Sind Extended Graph und `index_werkzeuge/vault_index.py` vorhanden, nach dem Aktualisieren von `colorGroups` vorschlagen, `python index_werkzeuge/vault_index.py sync-islands` auszuführen.

---

## 3. Kontrastreiche Standardpalette

| Empfohlene Verwendung | Farbe | Hex | Obsidian-Dezimalwert `rgb` |
| :--- | :--- | :--- | ---: |
| Säulen-NSC / Antagonist | Karminrot | `#E74C3C` | `15158332` |
| Säulen-Handlung / Mysterium | Magenta | `#E84393` | `15221651` |
| `typ/sc` | Smaragdgrün | `#2ECC71` | `3066993` |
| `typ/nsc` | Kobaltblau | `#3498DB` | `3447003` |
| `typ/ort` / `typ/region` | Bernsteinorange | `#E67E22` | `15105570` |
| `typ/fraktion` | Amethystviolett | `#9B59B6` | `10181046` |
| `typ/gegenstand` | Gold | `#F1C40F` | `15844367` |
| `typ/ereignis`, `typ/fest`, `typ/brauch` | Petrol | `#1ABC9C` | `1752220` |
| `typ/sitzung` / `typ/index` | Schiefergrau | `#95A5A6` | `9807270` |
