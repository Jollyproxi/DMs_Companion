# Utiliser DMs_Companion avec Obsidian

**Obsidian** est votre écran de Maître du Jeu (lecture en partie, vue graphique, rétroliens, Canvas, accès tablette/mobile). **DMs_Companion** est l'Archiviste de Campagne IA qui transforme notes brutes, transcriptions et idées en un Vault structuré, relié et fidèle au canon (zéro hallucination).

Les deux outils travaillent sur **le même dossier local** de fichiers `.md` — aucun verrouillage, aucun export propriétaire et **aucune obligation d'utiliser Git**.

* Guide général et référence des 16 compétences : [GUIDE-UTILISATION.md](GUIDE-UTILISATION.md)

---

## 1. Fonctionnement (Deux Applications sur un Même Dossier)

Obsidian est une application locale de prise de notes en Markdown : il ne contient **pas** d'agent IA intégré et ne lit pas nativement `AGENTS.md` ni `.agents/skills/`. Le flux le plus simple et compatible à 100 % consiste à utiliser **deux applications pointant vers le même dossier Vault** :

1. **Obsidian** — ouvrez votre dossier de campagne comme Vault pour consulter vos fiches, naviguer dans le graphe, garder les secrets du MJ repliés en partie et consulter vos tableaux de bord.
2. **Une application IA compatible Agent Skills** — ouvrez **ce même dossier** dans **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode** ou **Gemini CLI** pour exécuter les 16 compétences de l'Archiviste (`init-monde`, `compte-rendu-session`, `dossier-personnage`, `audit-etape-par-etape`, `gerer-tags`, etc.).

Chaque modification enregistrée par l'Archiviste sur le disque apparaît immédiatement dans Obsidian.

---

## 2. Installation Rapide Sans Git

1. Téléchargez l'archive `DMs_Companion-fr-<harness>.zip` correspondant à votre outil IA depuis [GitHub Releases](https://github.com/Jollyproxi/DMs_Companion/releases) (ou téléchargez le ZIP de la branche `fr` sur GitHub).
2. Extrayez l'archive **y compris les dossiers cachés** (`.agents/`, `.github/`, `.claude/`, `.codex/`) à la racine du dossier de votre Vault Obsidian (ou dans un dossier vide pour un nouvel univers).
3. Ouvrez ce dossier dans **Obsidian** (*Ouvrir le dossier comme coffre*) et ouvrez **le même dossier** dans votre assistant IA.
4. Lancez `/init-monde` (ou demandez à l'Archiviste dans le chat d'initialiser votre univers) et choisissez **Niveau 1** ou **Niveau 1 + 2** à la question sur Obsidian.

---

## 3. Niveau 1 — Obsidian-Ready (Compatibilité de Base)

En activant le **Niveau 1** dans `init-monde` (ou manuellement dans Obsidian), trois réglages assurent la cohérence entre le Vault et l'Archiviste :

| Réglage | Valeur | Raison |
| :--- | :--- | :--- |
| **Utiliser les `[[Wikiliens]]`** (`useMarkdownLinks: true`) | **OFF** | Conserve les liens Markdown relatifs standard `[Nom](chemin/relatif/fichier.md)`, pris en charge nativement par le graphe, les rétroliens, GitHub et toutes les IA. |
| **Format des nouveaux liens** (`newLinkFormat`) | **Chemin relatif au fichier** | Les liens saisis manuellement dans Obsidian respectent les règles de l'Archiviste. |
| **Fichiers exclus** (`userIgnoreFilters`) | `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` | Évite que les fichiers techniques IA n'encombrent la recherche, les rétroliens et la vue graphique. |

Si `.obsidian/app.json` existe déjà dans votre Vault, `init-monde` **ne l'écrasera jamais** — il affichera uniquement les clés recommandées à fusionner (ou remplira un `{}` vide après confirmation).

Pour les **archives déjà peuplées**, `init-monde` inclut le sous-flux **Obsidianiser un Univers Existant** (entretien, fusion sûre de `app.json`, `.gitignore`, migration non destructive YAML/callouts sans avancer `Modifié` et vérification finale automatique). Modèle `.gitignore` recommandé :

```gitignore
.obsidian/*
!.obsidian/app.json
!.obsidian/graph.json
```

---

## 4. Niveau 2 — Obsidian-Enhanced (Atouts pour la Table)

Si vous activez **Niveau 1 + 2**, l'Archiviste applique des conventions pensées pour Obsidian (consignées dans le `README.md` racine de votre univers) :

* **Frontmatter YAML (Propriétés) synchronisé avec les badges `🛡️`** : Propriétés optionnelles en tête de fiche (`type`, `verifie`, `modifie`, `statut`, `faction`, `lieu`, `campagne`, `tags`) alignées en permanence avec le badge visible `> 🛡️ *Vérifié : ... | Modifié : ...*`, prêtes pour **Obsidian Bases** ou **Dataview**.
* **Callouts repliables pour les Secrets du MJ** : Les blocs réservés au MJ utilisent `> [!warning]- Secret MJ` (repliés par défaut en partie dans Obsidian, lisibles sur GitHub) tout en préservant les étiquettes `connaissances-campagne`.
* **Tags hiérarchiques et groupes Graph View (`gerer-tags`)** : Tags uniquement dans le frontmatter YAML (structurels `type/`, `statut/` plus tags piliers approuvés par le MJ tels que `pnj/<slug>`, `pj/<slug>`, `intrigue/<slug>`), registre canonique `REGISTRE_TAGS.md` à la racine et synchronisation sûre des `colorGroups` dans `.obsidian/graph.json` (tags piliers au-dessus des types génériques).
* **Tableau de bord de départ (`TABLEAU_DE_BORD_OBSIDIAN.md`)** : Modèles prêts à l'emploi pour **Obsidian Bases** (natif, zéro plugin, édition en ligne) et **Dataview** (requêtes DQL sûres, compteur `dataviewjs` `[A_DEFINIR_MJ]` et listes `TASK`).
* **Mermaid et Markwhen** : Les diagrammes Mermaid s'affichent nativement dans Obsidian ; ouvrez les `.mw` directement avec le plugin **Markwhen** (`timeline.center` / `timeline.ranges` sur la date de l'univers) ou liez les exports `.html` / `.svg` dans `10_chronologie/exportations/`.

### Plugins Recommandés (Réglages Anti-Conflit)
- **Obsidian Bases** (natif) ou **Dataview** (activez *Enable JavaScript Queries* pour `dataviewjs`).
- **Hide Folders** (masque des dossiers dans l'explorateur ; distinct de `userIgnoreFilters` dans `app.json`).
- **Folder Notes** (*Inside folder*, modèle `README`, casse stricte `README.md`, *Sync folder name: OFF*, *Auto-create: OFF*, *Hide folder note: ON*).
- **Omnisearch**, **Hover Editor**, **Markwhen**, **Iconize** (Lucide `Li...`), **Style Settings** (+ *ITS Theme*).
- **Excalidraw** (dossier dédié hors racine) et **Obsidian Git** (**auto-commit / auto-push OFF** avec des agents IA).

---

## 5. FAQ pour Utilisateurs d'Obsidian

* **Puis-je exécuter les 16 compétences *dans* Obsidian avec un plugin chat/RAG ?**
  Les plugins chat/RAG classiques d'Obsidian sont pratiques pour interroger des notes, mais ils **ne découvrent ni n'orchestrent** `.agents/skills/*/SKILL.md` ou `AGENTS.md`. Pour exécuter les entretiens guidés et audits notariaux dans la barre latérale d'Obsidian, il faudrait un plugin wrapper/terminal adossé à Claude Code, OpenCode ou un moteur équivalent ; le flux **Deux Applications sur un même dossier** vous donne déjà 100 % des fonctionnalités.
* **Puis-je connecter un abonnement IA grand public (ex. Claude Pro/Max, Google Antigravity) dans un plugin Obsidian tiers ?**
  **Non — évitez d'injecter des jetons OAuth d'abonnements grand public dans des plugins tiers**, ce qui peut violer les CGU des fournisseurs. Utilisez plutôt les outils officiels sur l'espace de travail (flux Deux Applications), des modèles locaux ou des clés API officielles.
* **Puis-je synchroniser mon Vault sur tablette ou téléphone pour jouer ?**
  Oui. Obsidian Sync, iCloud, Syncthing ou OneDrive synchronisent normalement les fichiers `.md` ; l'assistant IA n'a besoin de tourner sur votre ordinateur que lors de la préparation ou de la rédaction des comptes rendus.
* **`valider-structure` signale-t-il `.obsidian/` ou `TABLEAU_DE_BORD_OBSIDIAN.md` ?**
  Non. `.obsidian/`, `GUIDE-OBSIDIAN.md`, `TABLEAU_DE_BORD_OBSIDIAN.md` et `REGISTRE_TAGS.md` sont exclus des alertes sur les fichiers orphelins ; de plus, lorsque `.obsidian/` est présent, `valider-structure` peut signaler d'éventuels `[[wikiliens]]` résiduels, un décalage de dates YAML/`🛡️` ou des écarts tags/registre.
