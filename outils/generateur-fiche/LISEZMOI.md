# Générateur de fiche : boss de raid, de strike et de fractale CM

Crée le dossier d'un boss, avec une fiche préremplie selon le [modèle des raids](../../memoire/fiches-boss-de-raid.md) ou celui des [fractales](../../memoire/fiches-boss-de-fractale.md), sa page de statut et les premières images. Il s'appuie sur les trois autres outils.

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/generateur-fiche/generer_fiche.py "Gorseval"
python3 outils/generateur-fiche/generer_fiche.py MAMA                        # boss de fractale CM
python3 outils/generateur-fiche/generer_fiche.py "Gorseval" --essai          # bilan, sans créer la fiche
python3 outils/generateur-fiche/generer_fiche.py "Gorseval" --sans-images    # ni images, ni icônes, ni succès
python3 outils/generateur-fiche/generer_fiche.py "Gorseval" --extrait outils/extracteur-wiki/extraits/<fichier>.md
```

Le nom peut être français ou anglais, même partiel. L'outil refuse d'écrire dans un dossier de boss qui existe déjà : une fiche commencée n'est jamais écrasée.

| Rempli automatiquement | Laissé au rédacteur |
| --- | --- |
| noms français, aile, PV, enrage, barre de défiance, tank, mode défi | phases, mécaniques clés, composition du groupe |
| DPS minimal pour le boss seul | ennemis obligatoires à ajouter au calcul |
| liste des skills et effets, icônes, captures officielles du même nom | effet, signal visuel, réaction |
| titres des phases donnés par le wiki | déroulé, stratégie, erreurs fréquentes, schémas |
| succès de la rencontre, points et maîtrise | récompenses, builds |
| sources et crédits des images | sources ajoutées pendant la rédaction |

## Marques

Ce qui reste à faire porte une marque, facile à retrouver avec `grep "\[À " <fiche>` :

- `[À RÉDIGER : …]` : texte à écrire ou à traduire ;
- `[À VÉRIFIER : …]` : donnée absente ou incomplète dans les sources ;
- `[À FOURNIR : …]` : image ou schéma.

La page de statut compte ces marques au moment de la création ; ce nombre ne se met pas à jour seul.

## À savoir

- L'extrait complet, préliminaires compris, est gardé dans `outils/extracteur-wiki/extraits/` (ignoré par git), même avec `--essai`. C'est lui qu'il faut lire pour rédiger.
- Aucun texte de GuildJen n'est copié dans la fiche.
- Sans `--sans-images`, les nouvelles icônes s'ajoutent au dossier partagé `icones/` et à `sources.json`, même si la fiche est créée ailleurs avec `--sortie`.
- Avec `--sortie` hors du dépôt, les liens vers `icones/` sont écrits pour la place normale du dossier, `fiches/raids/aileN/<boss>/` ou `fiches/fractales/<fractale>/<boss>/` : l'y déplacer pour qu'ils marchent.
- Un skill de boss reçoit le nom officiel d'un skill qui porte le même nom anglais, parfois un skill de joueur. S'il a plusieurs traductions, la page de statut le signale.
- Les images que le wiki ne marque pas comme officielles sont écartées et signalées.
- Strikes : même fiche que pour un raid, au nom du strike, dans `fiches/strikes/<extension>/<strike>/`. Contrôler les `capture-*` : elles peuvent venir d'une page homonyme.
- Fractales : ni DPS minimal, ni phases préremplies (celles du wiki décrivent souvent le mode normal). Noms français des boss dans `NOMS_FRACTALE`, résistance à l'agonie dans `AGONIE`.
- La liste des skills est volontairement large : retirer ceux qui n'apportent rien au lecteur.
