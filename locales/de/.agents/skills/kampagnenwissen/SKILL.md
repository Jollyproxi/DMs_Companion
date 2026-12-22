---
name: kampagnenwissen
description: "Klatsch und Gerüchte sammeln und nachschlagen oder prüfen und aktualisieren, wer in der Spielwelt einen Sachverhalt kennt."
argument-hint: "Geben Sie einen Sachverhalt, einen SC, eine Gruppe oder ein Dossier an"
user-invocable: true
disable-model-invocation: false
---

# Wissen in der Spielwelt

Zum Sammeln und Nachschlagen von Gerüchten siehe [Klatsch und Gerüchte](references/klatsch_und_geruechte.md). Trenne Gerüchte in Band 03 bei Abfragen, Sitzungsprotokollen und der Synchronisation von Bibel, JSON und Zeitleiste von gesicherten Fakten.

## Für gesicherte Fakten

Arbeite im Archiv der SL mit den kanonischen Dossiers. Allgemeinwissen gilt implizit. Wissenszeilen halten nur Ausnahmen fest.

Setze direkt unter den Sachverhalt ein Markdown-Blockzitat mit einer Leerzeile davor. Rücke es in Listen in denselben Listeneintrag ein.

- `> **Wissen:** Nur SL` — Wenn kein SC den Sachverhalt kennt. NSC können ihn kennen.
- `> **Wissen:** Gruppe — [Gruppenname](party.md) | SC — [Name des SC](pc.md)` — Wenn alle SC der benannten Gruppe den Sachverhalt kennen. Mehrere Gruppen und einzelne SC lassen sich kombinieren.
- `> **Wissen:** Allgemeinwissen außer — [Name des SC](pc.md)` — Für einzelne SC, die etwas Allgemeinbekanntes nicht wissen. Für alle anderen gilt es weiterhin als Allgemeinwissen.

Nutze relative Links zu verfügbaren kanonischen Dossiers oder Verzeichnissen. Die drei Formen schließen sich gegenseitig aus. Lies eine alte ausdrückliche Allgemeinwissen-Kennzeichnung ohne Ausnahmen als Allgemeinwissen und entferne sie bei einer Aktualisierung des Eintrags.

## Abfrage

Suche für „Wer kennt diesen Sachverhalt?“ den kanonischen Eintrag und nenne die Zuordnungen oder das implizite Allgemeinwissen samt erfassten Ausnahmen. Zeige für „Was weiß dieser SC oder diese Gruppe?“ die relevanten Zuordnungen und Ausnahmen vom Allgemeinwissen. Unterscheide bei Gruppen zwischen der Gruppe und einzelnen Mitgliedern. Ermittle die Zugehörigkeit aus Dossiers oder Verzeichnissen. Frage bei Mehrdeutigkeit die SL.

## Prüfung

Melde Datei und Sachverhalt bei fehlerhaften oder doppelten Kennzeichnungen, fehlenden erforderlichen Namen, ungültigen Links oder unvereinbaren Kategorien. Sachverhalte ohne Wissenszeile sind gültig. Die Prüfung ändert keine Dateien.

## Aktualisierung

Übernimm bestätigte Angaben der SL oder ausdrückliche Angaben aus dem bestätigten Protokoll. Behalte bei Entdeckungen vorhandene Zuordnungen bei und ersetze Nur SL, sobald ein SC davon erfährt. Aktualisiere die Wissenszeile und den Änderungsmarker gemäß den Projektregeln. Entferne die Zeile, wenn der Sachverhalt zum Allgemeinwissen ohne Ausnahmen gehört.

Die Abschnitte **Gruppe** und **SC** können jeweils allein stehen. Erfährt ein ausgeschlossener SC den Sachverhalt, entferne ihn aus den Ausnahmen.

## Obsidian-Kompatibilität (Stufe 2, Optional)

Wenn **Obsidian Stufe 2** in der Wurzel-`README.md` vermerkt ist:
- Nutze für Gerüchtebögen `typ: geruecht`, `band: "03_gesellschaft_und_politik"`, `status` und das gemeinsame Familien-Tag in `tags:` (`geprueft`/`geaendert` als quotierte Strings).
- Kapsle `## SL-Notiz` in `> [!warning]- SL-Geheimnis` ein; Überschrift und `> 🛡️`-Badge bleiben außerhalb (Pflicht-Leerzeile).
- Füge niemals automatisch `> **Wissen:** Nur SL` zu Abschnitten mit SC-Vermutungen, beobachteten Ereignissen oder unsicheren Hinweisen hinzu; belasse `SC — ...` und `Gruppe — ...` stets **außerhalb** von SL-Callouts.


## *Index-First*-Hinweis (`vault-index`)

- Bei Abfragen mit vorhandenem `index_werkzeuge/vault_index.py` zuerst `search ... --nur-sl` / `--keine-geheimnisse` und die Spalte `Wissen:` nutzen.
