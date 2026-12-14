# Intégration Obsidian Vault (`init-monde`)

Référence opérationnelle pour configurer un dossier d'univers `DMs_Companion` comme **Obsidian Vault** (Niveau 1 *Obsidian-Ready* et Niveau 2 *Obsidian-Enhanced*) sans rompre la compatibilité avec GitHub ni avec les autres harness IA.

---

## 1. Niveau 1 — Configuration de Démarrage `.obsidian/app.json`

Lorsque le MJ choisit **Niveau 1** (ou **Niveau 1 + 2**), vérifiez d'abord si `.obsidian/app.json` existe déjà :

- **Si `.obsidian/app.json` n'existe PAS** : créez `.obsidian/app.json` avec le contenu suivant :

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

- **Si `.obsidian/app.json` EXISTE déjà** : **ne l'écrasez jamais**. Indiquez au MJ les clés recommandées à fusionner manuellement (ou via *Paramètres → Fichiers et liens* dans Obsidian) :
  - `useMarkdownLinks` : `true` (*Utiliser les [[Wikiliens]]* = OFF, afin de conserver les liens Markdown standard `[Nom](chemin/relatif/fichier.md)`).
  - `newLinkFormat` : `"relative"` (*Format des nouveaux liens* = *Chemin relatif au fichier*).
  - `userIgnoreFilters` : inclure `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` pour éviter que les fichiers techniques IA n'encombrent la recherche, les rétroliens et la vue graphique.

---

## 2. Niveau 2 — Fonctionnalités Obsidian-Enhanced (Optionnel)

Si le MJ active le **Niveau 1 + 2**, consignez ce choix dans le `README.md` racine de l'univers (ex. `Mode Obsidian : Niveau 1 + 2 (Frontmatter YAML, Callouts MJ, Tableau de bord)`).

### A. Frontmatter YAML (Propriétés) synchronisé avec les badges `🛡️`
- Le frontmatter YAML est **optionnel par univers (opt-in)**. Lorsqu'il est activé, les fiches créées ou révisées peuvent inclure en en-tête :

```yaml
---
type: pnj
verifie: NON_VALIDE
modifie: 2026-12-15
statut: actif
faction: ""
lieu: ""
campagne: ""
tags:
  - pnj
---
```

*(Adaptez les champs au tome concerné : `type` parmi `pj`, `pnj`, `lieu`, `faction`, `objet`, `coutume`, `fete`, `evenement`, `loi`, `session`, `index`, etc.)*

- **Règle de synchronisation** : les dates `verifie` et `modifie` du frontmatter YAML doivent rester **synchronisées** avec le badge visible `> 🛡️ *Vérifié : AAAA-MM-JJ | Modifié : AAAA-MM-JJ*` (ainsi qu'avec les étiquettes de `connaissances-campagne` le cas échéant).
- **Exception Noms Propres Liés** : les valeurs situées dans le bloc frontmatter YAML (`--- ... ---`) sont dispensées de la règle des liens Markdown (conformément à `AGENTS.md`) afin de préserver la compatibilité avec les Propriétés et vues d'Obsidian.

### B. Callouts repliables pour les Secrets du MJ
Pour les blocs réservés au MJ (ex. dans `06_accroches_et_secrets_mj.md`, les fiches PNJ ou les comptes rendus), utilisez des callouts repliables compatibles Obsidian tout en conservant les étiquettes `connaissances-campagne` :

```markdown
> [!warning]- Secret MJ
> **Connaissance :** MJ uniquement
> Texte secret connu uniquement du Maître du Jeu.
```

Le `-` après `[!warning]` replie le bloc par défaut en session dans Obsidian, tout en restant lisible en Markdown standard sur GitHub et dans tout autre lecteur.

### C. Tableau de Bord Obsidian de Démarrage (Optionnel)
Sur demande (ou lors de l'initialisation en Niveau 1 + 2), vous pouvez créer `TABLEAU_DE_BORD_OBSIDIAN.md` à la racine de l'univers avec des vues prêtes pour **Obsidian Bases** / **Dataview** et des liens vers `10_chronologie/exportations/` :

```markdown
# Tableau de Bord Obsidian du MJ

> 🛡️ *Vérifié : [DATE_DU_JOUR] | Modifié : [DATE_DU_JOUR]*

Vue d'aide à la maîtrise en partie (nécessite le plugin principal **Bases** ou le plugin communautaire **Dataview** pour les requêtes dynamiques).

## Index Rapides
- [Bible de l'Univers](BIBLE_DE_L_UNIVERS.md)
- [Statut de Révision](STATUT_REVISION.md)
- [Chronologie](10_chronologie/README.md) · [Exportations Markwhen](10_chronologie/exportations/README.md)

## Exemple Requête Dataview — Fiches Non Validées ou Modifiées Post-Audit
```dataview
TABLE type, verifie, modifie
FROM ""
WHERE verifie = "NON_VALIDE" OR (modifie > verifie)
SORT modifie DESC
```

## Exemple Requête Dataview — PNJ par Lieu et Faction
```dataview
TABLE lieu, faction, statut
FROM "05_personnages"
WHERE type = "pnj"
SORT file.name ASC
```
```

### D. Chronologies Markwhen dans Obsidian (`10_chronologie/exportations/`)
- Les sources `.mw` restent dans `10_chronologie/markwhen/`.
- Lorsque des exports `.html` ou `.svg` sont générés dans `10_chronologie/exportations/` (via `timeline-markwhen` → `exporter-mw`), liez-les par de simples liens Markdown depuis les notes du Vault ou depuis `10_chronologie/exportations/README.md`.
