---
name: gerer-tags
description: "Use when: gérer les tags hiérarchiques dans le frontmatter YAML pour Obsidian, créer ou mettre à jour le REGISTRE_TAGS.md du monde (tags structurels et tags piliers pour PNJ/PJ/intrigues/factions/lieux clés), synchroniser les colorGroups du Graph View dans .obsidian/graph.json sans écraser les préférences existantes, renommer/fusionner des tags en double ou vérifier la cohérence des tags dans tout le coffre."
argument-hint: "Opération (init-tags, attribuer-tags, enregistrer-tag, renommer-tag, synchroniser-graphe, verifier-tags) et cible"
user-invocable: true
disable-model-invocation: false
---

# Skill : Gestion des Tags et Groupes du Graphe Obsidian (`gerer-tags`)

Cette skill régit la taxonomie des **tags hiérarchiques** dans le frontmatter YAML des fiches et leur correspondance avec les groupes de couleurs (**`colorGroups`**) du **Graph View** d'Obsidian (`.obsidian/graph.json`), pour un coffre ordonné, fidèle au canon et sans inflation de tags.

---

## 1. Règles et Principes

1. **Frontmatter YAML uniquement (`tags:`)** : les tags s'écrivent **exclusivement** dans la propriété YAML `tags:` en tête du fichier `.md` (jamais en `#tag` en ligne dans le corps du texte), afin que le Markdown reste propre sur GitHub et natif pour Obsidian Graph View, le panneau Tags, Bases et Dataview.
2. **Syntaxe des tags YAML** :
   - Aucun `#` au début dans la liste YAML (ex. `- type/pnj`, **pas** `- #type/pnj`).
   - **Minuscules uniquement**, **slugs avec tirets** sans espaces, accents, caractères spéciaux ni préfixes numériques de dossiers (ex. `cosmologie` et non `01_cosmologie`, `pnj/seigneur-malakor`, `intrigue/complot-rouge`).
   - Utiliser `/` pour la hiérarchie (`<préfixe>/<valeur>`).
3. **Fidélité notariale (zéro explosion de tags)** :
   - Les **tags structurels** (`type/...`, `statut/...`, etc.) découlent du tome et des métadonnées déjà présentes dans la fiche.
   - Les **tags piliers** (`pnj/...`, `pj/...`, `faction/...`, `lieu/...`, `intrigue/...`, `arc/...` et préfixes personnalisés) ne sont créés que pour des entités, factions ou intrigues clés choisies expressément par le MJ — jamais automatiquement pour chaque figurant.
   - Ne jamais attribuer ni modifier des tags sur des fiches sans confirmation du MJ.
4. **Synchronisation `🛡️` et frontmatter** : lors de la modification de fiches utilisant le frontmatter YAML de Niveau 2 (`verifie`, `modifie`), gardez les dates **toujours entre guillemets** (`"AAAA-MM-JJ"`, `"NON_VALIDE"` ou `""`) et alignées avec le badge principal d'en-tête `> 🛡️ *Vérifié : ... | Modifié : ...*`. Ajouter ou nettoyer des tags ne constitue pas un audit du MJ : ne jamais modifier `verifie` ni avancer `modifie` lors d'une modification purement structurelle.
5. **Protection de `.obsidian/graph.json`** : ne jamais écraser aveuglément un `.obsidian/graph.json` existant. Conserver tous les réglages personnels du MJ (physique du graphe, filtres, affichage) et ne mettre à jour que le tableau `colorGroups` après confirmation.

---

## 2. Taxonomie Hiérarchique Canonique

Le registre canonique du monde est **`REGISTRE_TAGS.md`** à la racine du coffre (modèle complet dans [references/graph-groups.md](references/graph-groups.md)).

### A. Tags structurels (dérivés du tome et du statut)
| Préfixe | Usage | Exemples |
| :--- | :--- | :--- |
| `type/` | Type canonique de la fiche | `type/pj`, `type/pnj`, `type/lieu`, `type/faction`, `type/objet`, `type/coutume`, `type/festival`, `type/evenement`, `type/loi`, `type/session`, `type/region`, `type/peuple`, `type/index` |
| `statut/` | Cycle de vie narratif ou opérationnel | `statut/actif`, `statut/inactif`, `statut/decede`, `statut/resolu`, `statut/en-cours`, `statut/secret`, `statut/archive` |
| `connaissance/` | Synthèse visuelle d'accès (ne remplace pas les étiquettes de `connaissances-campagne`) | `connaissance/mj-uniquement`, `connaissance/groupe`, `connaissance/commun` |
| `campagne/` | Appartenance à une campagne | `campagne/chroniques-du-nord` |

### B. Tags piliers (uniquement entités/thèmes clés approuvés par le MJ)
Servent à colorer ou isoler dans le Graph View tout ce qui gravite autour d'un élément central (fiches, lieux, objets, comptes rendus, liens) :

| Préfixe | Usage | Exemple |
| :--- | :--- | :--- |
| `pnj/` | PNJ central ou antagoniste majeur | `pnj/seigneur-malakor` |
| `pj/` | Fil narratif lié à un PJ précis | `pj/kaelen` |
| `faction/` | Regroupement transversal d'une faction clé | `faction/confrerie-du-fer` |
| `lieu/` | Pôle géographique ou urbain récurrent | `lieu/haute-roche` |
| `intrigue/` | Arc d'enquête, mystère ou complot | `intrigue/complot-rouge` |
| `arc/` | Arc narratif ou saison de campagne | `arc/chute-de-la-couronne` |

### C. Préfixes personnalisés du MJ
Le MJ peut définir tout préfixe supplémentaire dans `REGISTRE_TAGS.md` (ex. `divinite/`, `ere/`, `guilde/`, `mystere/`). La skill les respecte et les valide comme les préfixes standards.

---

## 3. Modes Opératoires

Utilisez l'outil de questions structurées de l'environnement s'il est disponible (ex. `vscode_askQuestions`, `AskUserQuestion`, `ask_question`), sinon posez la question directement dans le chat.

### 1. `init-tags` — Initialiser le registre et le graphe
1. Vérifier si `REGISTRE_TAGS.md` existe déjà à la racine ; si oui, ne pas l'écraser et proposer des ajouts.
2. Demander au MJ :
   - Quels préfixes structurels et piliers activer.
   - D'éventuels **préfixes personnalisés** à ajouter.
   - D'éventuels premiers **tags piliers** (PNJ clés, PJ, factions, intrigues) à enregistrer immédiatement.
   - S'il faut générer ou mettre à jour `colorGroups` dans `.obsidian/graph.json`.
3. Créer `REGISTRE_TAGS.md` à partir de [references/graph-groups.md](references/graph-groups.md) et, après confirmation, configurer `.obsidian/graph.json`.

### 2. `attribuer-tags` — Proposition et attribution semi-automatique
1. Déterminer le périmètre (fichier unique, dossier ou archive complète), en excluant les répertoires techniques (`.git`, `.agents`, `.github`, `.claude`, `.codex`, `.obsidian`, `node_modules`, `graphify-out`).
2. Lire `REGISTRE_TAGS.md` (s'il manque, proposer d'abord `init-tags`).
3. Pour chaque fichier `.md` du périmètre :
   - Déterminer les **tags structurels** correspondant au tome, au dossier et aux métadonnées existantes.
   - Analyser les **liens Markdown relatifs** et mentions du texte pour détecter uniquement les **tags piliers déjà enregistrés** dans `REGISTRE_TAGS.md`.
   - Ne jamais inventer de nouveaux tags piliers : si une entité récurrente n'a pas de tag, la signaler à part comme candidate pour `enregistrer-tag`.
4. Présenter au MJ un tableau récapitulatif :
   `fichier | tags actuels | tags proposés | motif`
5. Seulement après confirmation du MJ, créer ou mettre à jour la clé `tags:` dans le frontmatter YAML (en préservant toutes les autres propriétés YAML et les dates de vérification/modification).

### 3. `enregistrer-tag` et `renommer-tag` — Cycle de vie
- **`enregistrer-tag`** :
  1. Demander (si non précisé) le préfixe, le slug normalisé, le lien éventuel vers la fiche canonique, une brève description et la couleur hexadécimale pour le Graph View.
  2. Ajouter l'entrée dans `REGISTRE_TAGS.md`.
  3. Proposer de scanner aussitôt le coffre pour suggérer les fiches concernées (`attribuer-tags`) et de mettre à jour `.obsidian/graph.json` (`synchroniser-graphe`).
- **`renommer-tag`** (renommage ou fusion de doublons) :
  1. Afficher l'aperçu de tous les fichiers `.md` contenant l'ancien tag, ainsi que `REGISTRE_TAGS.md` et `.obsidian/graph.json`.
  2. Uniquement après confirmation, remplacer l'ancien tag par le nouveau dans tous les frontmatters YAML (sans doublons dans `tags:`), mettre à jour le registre et réaligner `colorGroups`.

### 4. `synchroniser-graphe` — Aligner `.obsidian/graph.json`
1. Lire `REGISTRE_TAGS.md` et construire le tableau `colorGroups` selon [references/graph-groups.md](references/graph-groups.md).
2. **Règle de priorité Obsidian (de haut en bas)** : dans Graph View, la **première** règle qui correspond au nœud l'emporte. Toujours ordonner :
   1. Tags piliers spécifiques et personnalisés (`tag:#pnj/...`, `tag:#pj/...`, `tag:#intrigue/...`, `tag:#arc/...`, `tag:#faction/...`, `tag:#lieu/...`).
   2. Tags de campagne/statut spécifiques (s'ils ont une couleur dédiée).
   3. Tags structurels génériques (`tag:#type/pnj`, `tag:#type/pj`, `tag:#type/lieu`, `tag:#type/faction`, etc.).
3. Si `.obsidian/graph.json` existe déjà :
   - Lire tout le JSON et **préserver intactes** toutes les autres clés (`collapse-filter`, `showTags`, `nodeSizeMultiplier`, `repelStrength`, etc.).
   - Afficher l'aperçu des changements apportés à `colorGroups` (ajoutés, modifiés, réordonnés ou conservés).
4. Écrire `.obsidian/graph.json` **uniquement** après confirmation du MJ. Si `.obsidian/` n'existe pas encore, le signaler et demander confirmation avant création.

### 5. `verifier-tags` — Audit de cohérence du coffre
Scanner toute l'archive (hors répertoires techniques) et présenter un tableau :
- 🏷️ **Tags non enregistrés** : présents dans le frontmatter YAML mais absents de `REGISTRE_TAGS.md`.
- ⚠️ **Tags malformés ou en double** : majuscules, espaces, accents, `#` dans le YAML, graphies quasi identiques (ex. `pnj/malakor` vs `pnj/seigneur-malakor`).
- 🕳️ **Tags orphelins du registre** : présents dans `REGISTRE_TAGS.md` mais inutilisés dans le coffre.
- 🚫 **Fuites `#tag` en ligne** : `#tag` présents hors du frontmatter YAML (en ignorant titres Markdown, couleurs hexadécimales, ancres et blocs de code).
- 🎨 **Écart avec `.obsidian/graph.json`** : tags colorés absents de `colorGroups`, couleurs divergentes ou règles génériques placées au-dessus des règles spécifiques.

Proposer des corrections ciblées sans rien appliquer avant confirmation.

---

## 4. Intégration avec les Autres Skills

- **`init-monde`** : lorsque le MJ active Obsidian Niveau 2, propose d'initialiser `REGISTRE_TAGS.md` via `init-tags`.
- **`valider-structure`** : inclut `REGISTRE_TAGS.md` dans les fichiers maîtres canoniques à la racine (exclus des faux positifs orphelins) et peut signaler les écarts en renvoyant l'analyse complète à `verifier-tags`.
- **`dossier-personnage` / `objet-magique` / `coutume-fete-evenement` / `compte-rendu-session`** : lors de la création d'une fiche, si `REGISTRE_TAGS.md` existe, propose les tags structurels et les tags piliers déjà enregistrés pertinents.
- **`connaissances-campagne`** : le tag `connaissance/...` est uniquement un filtre visuel de synthèse ; les étiquettes canoniques `> **Connaissance :** ...` sous chaque fait restent la source de vérité.
- **`lier-noms-propres`** : les tags YAML **ne remplacent jamais** les liens Markdown relatifs `[Nom](chemin/fichier.md)` dans le texte ; les liens Markdown ne vont pas dans le frontmatter YAML.
- **`statut-revision`** : préserver les badges `🛡️` lors des mises à jour de tags et signaler toute divergence entre les dates.


## Exclusion Index Local & Relais *Index-First*

- Excluez toujours `outils_index/` et `.venv/` des analyses du canon et des contrôles d'orphelins.
- Si **Extended Graph** et `outils_index/index_coffre.py` sont présents, proposez `python outils_index/index_coffre.py sync-islands` après mise à jour de `colorGroups`.
