# Registre des Tags et Groupes de Couleurs Graph View (`gerer-tags`)

Référence opérationnelle et modèles canoniques pour **`REGISTRE_TAGS.md`** (racine du coffre) et pour la configuration **`colorGroups`** dans **`.obsidian/graph.json`**.

---

## 1. Modèle de `REGISTRE_TAGS.md`

```markdown
# Registre Canonique des Tags

> 🛡️ *Vérifié : NON_VERIFIE | Modifié : AAAA-MM-JJ*

Taxonomie officielle des tags YAML du monde pour les filtres, **Obsidian Bases / Dataview** et les groupes de couleurs du **Graph View** (`.obsidian/graph.json`).

> **Règles rapides** : tags uniquement dans le frontmatter YAML (`tags:`), sans `#`, en minuscules et slugs avec tirets. Les tags piliers ne sont ajoutés que pour les entités ou thèmes clés approuvés par le MJ.

---

## 1. Préfixes Structurels

| Préfixe | Signification | Valeurs admises / exemples |
| :--- | :--- | :--- |
| `type/` | Type canonique de la fiche | `type/pj`, `type/pnj`, `type/lieu`, `type/faction`, `type/objet`, `type/coutume`, `type/festival`, `type/evenement`, `type/loi`, `type/session`, `type/region`, `type/peuple`, `type/index` |
| `statut/` | Statut opérationnel ou narratif | `statut/actif`, `statut/inactif`, `statut/decede`, `statut/resolu`, `statut/en-cours`, `statut/secret`, `statut/archive` |
| `connaissance/` | Synthèse visuelle d'accès (ne remplace pas `connaissances-campagne`) | `connaissance/mj-uniquement`, `connaissance/groupe`, `connaissance/commun` |
| `campagne/` | Campagne d'appartenance | `campagne/<slug-campagne>` |

---

## 2. Préfixes Personnalisés du MJ

| Préfixe | Signification | Exemple |
| :--- | :--- | :--- |
| *(aucun pour l'instant)* | — | — |

---

## 3. Tags Piliers Approuvés

Liste des seuls tags spécifiques approuvés pour regrouper dans le Graph View tout ce qui gravite autour des PNJ, PJ, factions, lieux, intrigues ou arcs clés.

| Tag | Catégorie | Fiche canonique | Signification / Critère d'attribution | Couleur Graph (Hex) |
| :--- | :--- | :--- | :--- | :--- |
| `pnj/exemple-antagoniste` | PNJ clé | `[Nom PNJ](chemin/fichier.md)` | Exemple : remplacer par un vrai PNJ pilier approuvé par le MJ | `#E74C3C` |
| `intrigue/exemple-enquete` | Intrigue | `[Nom Intrigue ou Compte Rendu](chemin/fichier.md)` | Exemple : remplacer par une vraie intrigue approuvée par le MJ | `#E84393` |

---

## 4. Ordre de Priorité dans `.obsidian/graph.json`

Dans le Graph View d'Obsidian, la **première règle** de `colorGroups` correspondant au nœud l'emporte :

1. **Tags piliers et personnalisés** (`pnj/...`, `pj/...`, `intrigue/...`, `arc/...`, `faction/...`, `lieu/...`).
2. **Tags de statut / campagne** (si explicitement colorés).
3. **Tags structurels génériques** (`type/...`).
```

---

## 2. Schéma de `.obsidian/graph.json` (`colorGroups`)

Dans Obsidian, chaque groupe de couleurs du Graph View est un objet JSON avec deux champs obligatoires :

```json
{
  "query": "tag:#<tag>",
  "color": {
    "a": 1,
    "rgb": 15158332
  }
}
```

### Conversion de Hex (`#RRGGBB`) vers l'entier décimal `rgb`
Obsidian stocke les couleurs comme un entier sur 24 bits :

`rgb = (R * 65536) + (G * 256) + B`

Exemple : `#E74C3C` → `R = 231 (0xE7)`, `G = 76 (0x4C)`, `B = 60 (0x3C)` → `(231 * 65536) + (76 * 256) + 60 = 15158332`.

### Exemple Complet de `colorGroups` (Ordre de Priorité Correct)

```json
{
  "colorGroups": [
    {
      "query": "tag:#pnj/seigneur-malakor",
      "color": { "a": 1, "rgb": 15158332 }
    },
    {
      "query": "tag:#intrigue/complot-rouge",
      "color": { "a": 1, "rgb": 15221651 }
    },
    {
      "query": "tag:#type/pj",
      "color": { "a": 1, "rgb": 3066993 }
    },
    {
      "query": "tag:#type/pnj",
      "color": { "a": 1, "rgb": 3447003 }
    },
    {
      "query": "tag:#type/lieu",
      "color": { "a": 1, "rgb": 15105570 }
    },
    {
      "query": "tag:#type/faction",
      "color": { "a": 1, "rgb": 10181046 }
    },
    {
      "query": "tag:#type/objet",
      "color": { "a": 1, "rgb": 15844367 }
    },
    {
      "query": "tag:#type/evenement OR tag:#type/festival OR tag:#type/coutume",
      "color": { "a": 1, "rgb": 1752220 }
    },
    {
      "query": "tag:#type/session",
      "color": { "a": 1, "rgb": 9807270 }
    }
  ]
}
```

> **Important** : si `.obsidian/graph.json` contient déjà d'autres clés (`collapse-filter`, `search`, `showTags`, `showOrphans`, `nodeSizeMultiplier`, `repelStrength`, etc.), **conservez-les toutes** et ne modifiez que `colorGroups` après confirmation du MJ.

### Préréglages conseillés pour le Graph View natif (physique libre)
- **`search`** : `-tag:#type/index -tag:#type/dashboard -tag:#type/bible -tag:#type/pj-original -tag:#type/pj-module -tag:#type/campagne`
- **Nettoyage** : `showTags: false`, `showAttachments: false`, `showOrphans: false`, `hideUnresolved: false`, `showArrow: false`
- **Poids et forces** : `nodeSizeMultiplier: 1.6–2.0`, `lineSizeMultiplier: 0.7`, `textFadeMultiplier: 0`, `centerStrength: 0.08`, `repelStrength: 18`, `linkStrength: 0.35`, `linkDistance: 130–150`
- **Favoris de sous-graphes (`.obsidian/bookmarks.json`)** : fusion non destructive des requêtes prêtes (global compact, constellation PJ, intrigues actives, factions & zones, factions seules, secrets MJ).
- **Relais Extended Graph** : si Extended Graph et `outils_index/index_coffre.py` sont présents, proposez de relancer `python outils_index/index_coffre.py sync-islands` après la mise à jour de `colorGroups`.

---

## 3. Palette par Défaut à Fort Contraste

| Usage recommandé | Couleur | Hex | `rgb` décimal Obsidian |
| :--- | :--- | :--- | ---: |
| Tag pilier PNJ / antagoniste | Rouge cramoisi | `#E74C3C` | `15158332` |
| Tag pilier intrigue / mystère | Magenta | `#E84393` | `15221651` |
| `type/pj` | Vert émeraude | `#2ECC71` | `3066993` |
| `type/pnj` | Bleu cobalt | `#3498DB` | `3447003` |
| `type/lieu` / `type/region` | Orange ambre | `#E67E22` | `15105570` |
| `type/faction` | Violet améthyste | `#9B59B6` | `10181046` |
| `type/objet` | Or | `#F1C40F` | `15844367` |
| `type/evenement`, `type/festival`, `type/coutume` | Sarcelle | `#1ABC9C` | `1752220` |
| `type/session` / `type/index` | Gris ardoise | `#95A5A6` | `9807270` |
