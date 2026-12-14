# Utiliser DMs_Companion avec Obsidian

**Obsidian** est votre écran de Maître du Jeu (lecture en partie, vue graphique, rétroliens, Canvas, accès tablette/mobile). **DMs_Companion** est l'Archiviste de Campagne IA qui transforme notes brutes, transcriptions et idées en un Vault structuré, relié et fidèle au canon (zéro hallucination).

Les deux outils travaillent sur **le même dossier local** de fichiers `.md` — aucun verrouillage, aucun export propriétaire et **aucune obligation d'utiliser Git**.

* Guide général et référence des 14 compétences : [GUIDE-UTILISATION.md](GUIDE-UTILISATION.md)

---

## 1. Fonctionnement (Deux Applications sur un Même Dossier)

Obsidian est une application locale de prise de notes en Markdown : il ne contient **pas** d'agent IA intégré et ne lit pas nativement `AGENTS.md` ni `.agents/skills/`. Le flux le plus simple et compatible à 100 % consiste à utiliser **deux applications pointant vers le même dossier Vault** :

1. **Obsidian** — ouvrez votre dossier de campagne comme Vault pour consulter vos fiches, naviguer dans le graphe, garder les secrets du MJ repliés en partie et consulter vos tableaux de bord.
2. **Une application IA compatible Agent Skills** — ouvrez **ce même dossier** dans **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode** ou **Gemini CLI** pour exécuter les 14 compétences de l'Archiviste (`init-monde`, `compte-rendu-session`, `dossier-personnage`, `audit-etape-par-etape`, etc.).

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

Si `.obsidian/app.json` existe déjà dans votre Vault, `init-monde` **ne l'écrasera jamais** — il affichera uniquement les clés recommandées à fusionner.

---

## 4. Niveau 2 — Obsidian-Enhanced (Atouts pour la Table)

Si vous activez **Niveau 1 + 2**, l'Archiviste applique des conventions pensées pour Obsidian (consignées dans le `README.md` racine de votre univers) :

* **Frontmatter YAML (Propriétés) synchronisé avec les badges `🛡️`** : Propriétés optionnelles en tête de fiche (`type`, `verifie`, `modifie`, `statut`, `faction`, `lieu`, `campagne`, `tags`) alignées en permanence avec le badge visible `> 🛡️ *Vérifié : ... | Modifié : ...*`, prêtes pour **Obsidian Bases** ou **Dataview**.
* **Callouts repliables pour les Secrets du MJ** : Les blocs réservés au MJ utilisent `> [!warning]- Secret MJ` (repliés par défaut en partie dans Obsidian, lisibles sur GitHub) tout en préservant les étiquettes `connaissances-campagne`.
* **Tableau de bord de départ (`TABLEAU_DE_BORD_OBSIDIAN.md`)** : Requêtes prêtes à l'emploi pour repérer les fiches non validées ou modifiées post-audit et les PNJ par lieu ou faction.
* **Mermaid et Markwhen** : Les diagrammes Mermaid des accroches PJ dans les comptes rendus s'affichent nativement dans Obsidian ; les exports `.html` / `.svg` dans `10_chronologie/exportations/` peuvent être liés depuis les notes du Vault.

---

## 5. FAQ pour Utilisateurs d'Obsidian

* **Puis-je exécuter les 14 compétences *dans* Obsidian avec un plugin chat/RAG ?**
  Les plugins chat/RAG classiques d'Obsidian sont pratiques pour interroger des notes, mais ils **ne découvrent ni n'orchestrent** `.agents/skills/*/SKILL.md` ou `AGENTS.md`. Pour exécuter les entretiens guidés et audits notariaux dans la barre latérale d'Obsidian, il faudrait un plugin wrapper/terminal adossé à Claude Code, OpenCode ou un moteur équivalent ; le flux **Deux Applications sur un même dossier** vous donne déjà 100 % des fonctionnalités.
* **Puis-je synchroniser mon Vault sur tablette ou téléphone pour jouer ?**
  Oui. Obsidian Sync, iCloud, Syncthing ou OneDrive synchronisent normalement les fichiers `.md` ; l'assistant IA n'a besoin de tourner sur votre ordinateur que lors de la préparation ou de la rédaction des comptes rendus.
* **`valider-structure` signale-t-il `.obsidian/` ou `TABLEAU_DE_BORD_OBSIDIAN.md` ?**
  Non. `.obsidian/`, `GUIDE-OBSIDIAN.md` et `TABLEAU_DE_BORD_OBSIDIAN.md` sont exclus des alertes sur les fichiers orphelins ; de plus, lorsque `.obsidian/` est présent, `valider-structure` peut signaler d'éventuels `[[wikiliens]]` résiduels ou un décalage de dates YAML/`🛡️`.
