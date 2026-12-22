---
name: connaissances-campagne
description: "Recueillir et consulter les ragots et rumeurs, ou vérifier et actualiser qui connaît un fait dans la fiction."
argument-hint: "Indiquez un fait, un PJ, un groupe ou une fiche à vérifier"
user-invocable: true
disable-model-invocation: false
---

# Connaissances dans la fiction

Pour recueillir ou consulter les rumeurs, suivez [Ragots et rumeurs](references/ragots_et_rumeurs.md). Distinguez les rumeurs du tome 03 des faits lors des consultations, des comptes rendus et des mises à jour de la Bible, du JSON et de la chronologie.

## Pour les faits canoniques

Travaillez dans les archives du MJ à partir des fiches canoniques. Le savoir commun est implicite. Les lignes de connaissance consignent uniquement les exceptions.

Ajoutez une citation Markdown sous le fait concerné, précédée d’une ligne vide. Dans une liste, indentez-la dans le même élément.

- `> **Connaissance :** MJ seul` — Si aucun PJ ne connaît le fait. Des PNJ peuvent le connaître.
- `> **Connaissance :** Groupe — [Nom du groupe](party.md) | PJ — [Nom du PJ](pc.md)` — Si tous les PJ du groupe nommé connaissent le fait. Plusieurs groupes et PJ individuels peuvent être combinés.
- `> **Connaissance :** Savoir commun sauf — [Nom du PJ](pc.md)` — Pour signaler les PJ qui ignorent un fait de savoir commun. Le fait reste de savoir commun pour les autres.

Utilisez les liens relatifs vers les fiches ou index canoniques disponibles. Les trois formes sont mutuellement exclusives. Lisez une ancienne étiquette de savoir commun sans exception comme du savoir commun et retirez-la lors d’une mise à jour de l’entrée.

## Consultation

Pour « Qui connaît ce fait ? », trouvez l’entrée canonique et donnez les attributions ou le savoir commun implicite, avec les exceptions consignées. Pour « Que sait ce PJ ou ce groupe ? », donnez les attributions pertinentes et les exceptions au savoir commun. Pour un groupe, distinguez ce que sait le groupe de ce que savent certains de ses membres. Consultez les dossiers ou index pour établir l’appartenance. En cas d’ambiguïté, demandez au MJ.

## Vérification

Signalez le fichier et le fait pour toute étiquette mal formée, en double, sans destinataire requis, avec un lien rompu ou des catégories incompatibles. Les faits sans ligne restent valides. La vérification ne modifie aucun fichier.

## Mise à jour

Appliquez les confirmations du MJ et les informations explicites du compte rendu confirmé. Pour une découverte, conservez les attributions existantes et remplacez MJ seul dès qu’un PJ apprend le fait. Modifiez la ligne de connaissance et le badge de modification selon les conventions du projet. Retirez la ligne lorsque le fait relève du savoir commun sans exception.

Les sections **Groupe** et **PJ** peuvent apparaître seules. Lorsqu’un PJ apprend un fait dont il était exclu, retirez ce PJ des exceptions.

## Compatibilité Obsidian (Niveau 2, Optionnel)

Si **Obsidian Niveau 2** est activé dans le `README.md` racine :
- Pour les fiches de rumeur utilisez `type: rumeur`, `tome: "03_societe_et_politique"`, `statut` et le tag de famille partagé dans `tags:` (dates `verifie`/`modifie` entre guillemets).
- Encapsulez `## Note du MJ` dans `> [!warning]- Secret MJ` en laissant titre et badge `> 🛡️` à l'extérieur (ligne vide obligatoire).
- N'ajoutez jamais automatiquement `> **Connaissance :** MJ seul` à des sections contenant des soupçons de PJ, des faits observés ou des pistes incertaines ; gardez toujours les faits `PJ — ...` ou `Groupe — ...` **hors** des callouts MJ.


## Relais *Index-First* (`index-coffre`)

- En consultation, si `outils_index/index_coffre.py` existe, utilisez `search ... --mj-seul` / `--sans-secrets` et la colonne `Connaissance :` avant de lire les fichiers `.md`.
