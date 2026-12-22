# Intégration Obsidian Vault (`init-monde`)

Référence opérationnelle complète pour configurer un dossier d'univers `DMs_Companion` comme **Obsidian Vault** (Niveau 1 *Obsidian-Ready* et Niveau 2 *Obsidian-Enhanced*) aussi bien sur de nouveaux mondes que sur des archives **déjà existantes**, en préservant la rétrocompatibilité (opt-in par univers), GitHub et la Règle d'Or (Zéro Hallucination).

---

## 1. Sous-flux : Obsidianiser un Univers Existant

Avant de créer ou modifier des fichiers sur un dépôt déjà peuplé, menez un bref **entretien avec le MJ** (outil de questions structurées si disponible, sinon dans le chat) :

1. **Niveau souhaité** : **Niveau 1 seul** (*Obsidian-Ready*) ou **Niveau 1 + 2** (*Obsidian-Enhanced*).
2. **Stratégie rétroactive (Niveau 2 uniquement)** :
   - **Migration rétroactive complète** (frontmatter YAML + callouts MJ repliables sur les fichiers canoniques).
   - **Frontmatter YAML rétroactif seul** (callouts MJ progressifs seulement).
   - **Progressive uniquement** (ne pas toucher aux fichiers existants ; appliqué aux nouvelles fiches et révisions).
3. **Dossiers de support ou générés à exclure** : en plus des dossiers IA standards, demandez quels dossiers propres au dépôt (audio, fichiers générés, sauvegardes, scripts, Excalidraw) ajouter à `userIgnoreFilters` dans `.obsidian/app.json`, et s'il faut les garder visibles dans l'explorateur (exclus seulement de la Recherche/Graphe) ou les masquer aussi (via *Hide Folders*).
4. **Moteur pour `TABLEAU_DE_BORD_OBSIDIAN.md`** : **Obsidian Bases** (natif, zéro plugin, édition en ligne), **Dataview** (plugin communautaire, axé lecture/consultation avec `dataviewjs` et `TASK`), ou **les deux**.
5. **`.gitignore` et parseurs locaux** : demandez s'il faut mettre à jour `.gitignore` et si le dépôt utilise des parseurs Markdown / WebApp locaux (pensez à retirer le frontmatter YAML avant le rendu Markdown → HTML).

### Gestion Sûre de `.obsidian/app.json`
- **Si `.obsidian/app.json` n'existe PAS** : créez-le avec :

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

- **S'il existe comme objet vide `{}`** (fréquent lorsque le MJ ouvre le dossier dans Obsidian avant de lancer la procédure) : signalez-le et remplissez les clés ci-dessus après confirmation.
- **S'il contient déjà des clés personnalisées** : **ne l'écrasez jamais**. Affichez ou fusionnez de façon non destructive les clés recommandées manquantes.
- **Sous-dossiers récurrents à toute profondeur** : outre les chemins explicites, Obsidian accepte les regex dans `userIgnoreFilters`, ex. `"/(^|\\/)<dossier>(\\/|$)/"` (pour fichiers générés/audio).

### Modèle `.gitignore` Recommandé

```gitignore
# Obsidian (versionner uniquement app.json et graph.json ; ignorer plugins, cache et état UI local)
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json
```

### Checklist de Vérification Finale Automatique
En fin de migration, vérifiez et rapportez au MJ :
1. Syntaxe valide de tous les frontmatters YAML générés/modifiés.
2. Synchronisation 1:1 entre `verifie`/`modifie` du frontmatter et le badge principal `> 🛡️` d'en-tête.
3. `0` `[[wikiliens]]` dans les fichiers du canon.
4. `0` nouveau lien Markdown rompu.
5. Intégrité de toutes les étiquettes `connaissances-campagne`.
6. Aucune fusion accidentelle entre `> 🛡️` et `> [!warning]- Secret MJ`.

---

## 2. Standard Rigoureux du Frontmatter YAML (Niveau 2)

Lorsque le MJ active le **Niveau 1 + 2**, consignez le choix dans le `README.md` racine (ex. `Mode Obsidian : Niveau 1 + 2 (Frontmatter YAML, Callouts MJ, Tableau de bord)`).

### Règles Essentielles
1. **Dates toujours entre guillemets (chaînes YAML)** :
   - `verifie: "AAAA-MM-JJ"` ou `"NON_VALIDE"`
   - `modifie: "AAAA-MM-JJ"` ou `""`
   - Évite les conflits de type dans Obsidian Properties et assure un tri/comparaison fiable dans Bases et Dataview.
2. **Préserver l'état d'audit lors des migrations structurelles** : ajouter du frontmatter YAML ou envelopper des blocs MJ existants dans des callouts **sans modifier le lore** ne doit **PAS** avancer `Modifié`.
3. **Fichiers existants sans badge `🛡️`** : définir `verifie: "NON_VALIDE"` et `modifie: ""` sans inventer de dates ni injecter de faux badges `🛡️` qui fausseraient `STATUT_REVISION.md`.
4. **Fichiers à badges multiples (en-tête + sections)** : aligner le frontmatter sur le badge **principal d'en-tête**.
5. **Exception Noms Propres Liés** : les valeurs du frontmatter YAML (`--- ... ---`) sont exemptées de la règle des liens Markdown (jamais de liens Markdown dans le YAML).

### Schéma Canonique Uniforme
- **Champs de base obligatoires sur tout fichier canonique** : `type`, `tome` (`"racine"` ou le nom du dossier de tome, ex. `"05_personnages"`), `verifie`, `modifie`, `tags`.
- **Vocabulaire contrôlé pour `type`** (strictement les dix tomes standards) :
  `index`, `bible`, `dashboard`, `cosmologie`, `geographie`, `region`, `societe`, `rumeur`, `coutume`, `festival`, `evenement`, `loi`, `pj`, `pj_module`, `pj_original`, `pnj`, `lieu`, `faction`, `objet`, `campagne`, `session`, `calendrier`, `chronologie`.
- **Champs spécifiques** (renseignés **uniquement** à partir des données canoniques attestées ; `""` si inconnu ou `[A_DEFINIR_MJ]`) :
  - `pnj` : `statut`, `zone`, `lieu`, `faction`, `campagne`
  - `pj` / `pj_module` / `pj_original` : `pj`, `campagne`
  - `lieu` : `zone`, `lieu_parent`
  - `objet` : `categorie`, `gardien`
  - `rumeur` : `statut` (+ tag de famille partagé dans `tags`)
  - `session` : `campagne`, `session` (entier)
- **`tags`** : liste YAML en minuscules sans `#` et **sans préfixes numériques de dossiers** (ex. `cosmologie`, jamais `01_cosmologie`). Aligné avec `gerer-tags` (`type/...`, `statut/...`, et tags piliers approuvés par le MJ).

```yaml
---
type: pnj
tome: "05_personnages"
verifie: "NON_VALIDE"
modifie: "2026-12-22"
statut: actif
zone: ""
lieu: ""
faction: ""
campagne: ""
tags:
  - type/pnj
  - statut/actif
---
```

---

## 3. Standard Rigoureux des Callouts MJ (`> [!warning]- Secret MJ`)

1. **Ligne vide obligatoire** entre un badge `> 🛡️ *Vérifié : ...*` et un callout `> [!warning]- Secret MJ` (sans ligne vide, Markdown/Obsidian fusionnent les deux citations et cassent le callout).
2. **Titres et badges à l'extérieur** : les titres (`## Note du MJ`, `## Secrets & Accroches MJ`, `## Pistes pour le MJ`) et badges `> 🛡️` restent toujours visibles au-dessus du callout.
3. **Respect de `connaissances-campagne` et Zéro Hallucination** :
   - Ne jamais ajouter automatiquement `> **Connaissance :** MJ seul` à des sections contenant des soupçons de PJ, des événements observés ou des pistes non confirmées.
   - Garder **hors** du callout MJ et intacts les faits étiquetés `> **Connaissance :** PJ — ...` ou `Groupe — ...`.
   - Dans les sections mixtes, n'encapsuler que les puces/paragraphes explicitement réservés au MJ.
   - Ne pas replier des sections contenant uniquement des liens publics ou des marqueurs `[A_DEFINIR_MJ]`.

Exemple correct :

```markdown
## Secrets & Accroches MJ

> 🛡️ *Vérifié : 2026-12-22 | Modifié : 2026-12-22*

> [!warning]- Secret MJ
> **Connaissance :** MJ seul
> Texte secret connu uniquement du Maître du Jeu.
```

---

## 4. Modèles `TABLEAU_DE_BORD_OBSIDIAN.md` (Dataview & Bases)

Créez `TABLEAU_DE_BORD_OBSIDIAN.md` à la racine avec le moteur choisi par le MJ (Dataview, Obsidian Bases, ou les deux).

### A. Modèle Dataview (lecture/consultation)
*(Nécessite le plugin **Dataview** ; activez **Enable JavaScript Queries** pour le bloc `dataviewjs`.)*

````markdown
# Tableau de Bord Obsidian du MJ

> 🛡️ *Vérifié : [DATE_DU_JOUR] | Modifié : [DATE_DU_JOUR]*

## Index Rapides
- [Bible de l'Univers](BIBLE_DE_L_UNIVERS.md)
- [Statut de Révision](STATUT_REVISION.md)
- [Registre des Tags](REGISTRE_TAGS.md)
- [Chronologie](10_chronologie/README.md) · [Exportations Markwhen](10_chronologie/exportations/README.md)

## Modifiées Post-Audit
```dataview
TABLE type, tome, verifie, modifie
FROM ""
WHERE string(verifie) != "NON_VALIDE" AND date(verifie) AND date(modifie) AND date(modifie) > date(verifie)
SORT modifie DESC
```

## Non Validées
```dataview
TABLE type, tome, modifie
FROM ""
WHERE string(verifie) = "NON_VALIDE"
SORT file.path ASC
```

## PJ, PNJ et Sessions
```dataview
TABLE pj, campagne, verifie
FROM "05_personnages"
WHERE type = "pj" OR type = "pj_module"
SORT campagne ASC, file.name ASC
```

```dataview
TABLE zone, lieu, faction, statut, campagne
FROM "05_personnages"
WHERE type = "pnj"
SORT zone ASC, lieu ASC, file.name ASC
```

```dataview
TABLE campagne, session, modifie
FROM "09_chroniques"
WHERE type = "session"
SORT campagne ASC, session DESC
```

## Objets Magiques, Lieux et Rumeurs
```dataview
TABLE categorie, gardien, verifie
FROM ""
WHERE type = "objet"
SORT file.name ASC
```

```dataview
TABLE zone, lieu_parent, verifie
FROM "06_lieux"
WHERE type = "lieu"
SORT zone ASC, file.name ASC
```

```dataview
TABLE statut, tags
FROM "03_societe_et_politique"
WHERE type = "rumeur"
SORT file.name ASC
```

## Lacunes Ouvertes `[A_DEFINIR_MJ]` (Enable JavaScript Queries requis)
```dataviewjs
const hits = [];
for (const page of dv.pages('""')) {
  const file = app.vault.getAbstractFileByPath(page.file.path);
  if (!file) continue;
  const text = await app.vault.cachedRead(file);
  const count = (text.match(/\[A_DEFINIR_MJ/g) || []).length;
  if (count > 0) hits.push([page.file.link, page.type ?? "", count]);
}
hits.sort((a, b) => b[2] - a[2]);
dv.table(["Fiche", "Type", "Lacunes"], hits);
```

## Tâches Ouvertes (`- [ ]`)
```dataview
TASK
FROM "09_chroniques" OR "05_personnages"
WHERE !completed
GROUP BY file.link
```
````

### B. Modèle Obsidian Bases (natif, zéro plugin externe)

````markdown
## Statut d'Audit (Obsidian Bases)
```base
views:
  - type: table
    name: Modifiées Post-Audit
    filters:
      and:
        - verifie != "NON_VALIDE"
        - modifie != ""
        - date(note.modifie) > date(note.verifie)
    order:
      - file.name
      - type
      - tome
      - verifie
      - modifie
    sort:
      - property: modifie
        direction: DESC
  - type: table
    name: Non Validées
    filters:
      and:
        - verifie == "NON_VALIDE"
    order:
      - file.name
      - type
      - tome
      - modifie
    sort:
      - property: file.name
        direction: ASC
```

## PNJ par Zone et Lieu (Obsidian Bases)
```base
filters:
  and:
    - type == "pnj"
views:
  - type: table
    name: Tous les PNJ
    order:
      - file.name
      - zone
      - lieu
      - faction
      - statut
      - campagne
    sort:
      - property: zone
        direction: ASC
```
````

---

## 5. Tags Hiérarchiques, Groupes du Graphe & Chronologies Markwhen

- **Tags et Graph View (`gerer-tags`)** : gère les tags hiérarchiques uniquement dans le frontmatter YAML (`tags:`), maintient `REGISTRE_TAGS.md` à la racine et synchronise `colorGroups` dans `.obsidian/graph.json` sans écraser les autres préférences (tags piliers toujours au-dessus des types génériques).
- **Chronologies Markwhen (`10_chronologie/`)** : les fichiers `.mw` s'ouvrent directement dans Obsidian avec le plugin **Markwhen** (en plus de `timeline-markwhen` → `exporter-mw`). Renseignez `timeline.center` et `timeline.ranges` dans l'en-tête YAML avec la date courante de l'univers afin que les boutons du plugin centrent la vue sur cette date plutôt qu'aujourd'hui.

---

## 6. Plugins Obsidian Recommandés & Réglages Anti-Conflit

| Plugin | Type | Réglage conseillé / note anti-conflit |
| :--- | :--- | :--- |
| **Obsidian Bases** | Core (natif) | Alternative sans plugin à Dataview ; édition en ligne des propriétés. |
| **Dataview** | Communautaire | Idéal en lecture/consultation ; activez *Enable JavaScript Queries* seulement pour le bloc `dataviewjs`. |
| **Hide Folders** | Communautaire | Masque les dossiers dans l'explorateur (distinct de `userIgnoreFilters` dans `app.json`). |
| **Folder Notes** | Communautaire | *Inside folder*, modèle `README` (casse stricte `README.md`), *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*. *Use wikilinks* ne concerne que les blocs `folder-overview`. |
| **Omnisearch** | Communautaire | Recherche instantanée sur tout le Vault. |
| **Hover Editor** | Communautaire | Aperçu et édition rapide au survol. |
| **Markwhen** | Communautaire | Ouverture directe des sources `.mw` dans `10_chronologie/markwhen/`. |
| **Iconize** | Communautaire | Icônes Lucide natives (`Li...`) pour distinguer les dix tomes. |
| **Style Settings** (+ *ITS Theme*) | Communautaire | Thème JdR lisible à la table sans modifier les `.md`. |
| **Excalidraw** | Communautaire | Cartes et schémas dans un dossier dédié hors racine (exclu des orphelins). |
| **Obsidian Git** | Communautaire | **Auto-commit et auto-push sur OFF** lorsqu'un agent IA travaille sur le même dépôt. |

> **Note parseurs Markdown / WebApp locaux** : si le dépôt alimente un site statique ou parseur local, supprimez le bloc frontmatter YAML (`--- ... ---`) avant le rendu Markdown → HTML.
