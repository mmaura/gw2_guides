# Vérificateur de fiche : boss de raid, de strike et de fractale CM

Contrôle une fiche de boss et sa page de statut d'après le [modèle](../../memoire/fiches-boss-de-raid.md) et les règles d'[AGENTS.md](../../AGENTS.md). Il ne modifie rien, sauf avec `--maj`. Sans réseau, sans dépendance.

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/verificateur-fiche/verifier_fiche.py                                            # toutes les fiches, raids et fractales
python3 outils/verificateur-fiche/verifier_fiche.py fiches/raids/aile1/gardien-de-la-vallee    # un dossier de boss
python3 outils/verificateur-fiche/verifier_fiche.py fiches/raids/aile1                         # toutes les fiches d'une aile
python3 outils/verificateur-fiche/verifier_fiche.py fiches/raids/aile1/gardien-de-la-vallee --detail
python3 outils/verificateur-fiche/verifier_fiche.py fiches/raids/aile1/gorseval-le-disparate --maj
```

| Option | Effet |
| --- | --- |
| `--detail` | liste aussi chaque marque et chaque image `a-fournir-*`, avec son numéro de ligne |
| `--maj` | corrige dans `statut.md` le compteur « Marques à traiter dans la fiche » écrit par l'outil 4 |

Pour chaque fiche : un état (`prête`, `à revoir`, `à corriger`), le nombre de marques par genre, puis les problèmes, `fichier:ligne` en tête. `!` marque une erreur, `-` une alerte. La commande renvoie le code 1 s'il y a au moins une erreur.

## Contrôles

| Contrôle | Niveau |
| --- | --- |
| Marques `[À RÉDIGER]`, `[À VÉRIFIER]`, `[À FOURNIR]` et images `a-fournir-*` : comptées | bilan |
| Section obligatoire du modèle absente ; « Skills utiles » absent des rôles spécifiques | erreur |
| Section hors du modèle, en double ou hors de l'ordre (titres de niveau 1 et 2) | alerte |
| Image obligatoire absente d'une section (portrait, arène, skills, schémas, spécialisations, récompenses) | alerte |
| Lien ou image local cassé, absolu ou hors du dépôt ; image chargée depuis le web | erreur |
| Capture hébergée par GuildJen | erreur |
| Image sans texte alt ; schéma (`schema-*`) dont le texte alt ne dit pas « schéma » | alerte |
| Ligne de crédit « Guild Wars 2, © ArenaNet, LLC » absente | erreur |
| Vocabulaire interdit : « barre de défi », « Euphorie » | erreur |
| Chemin propre à un ordinateur, lien `file://`, adresse électronique | erreur |
| Nombre de 4 chiffres ou plus non abrégé (hors années, dates, liens, identifiants, révisions et points d'assistance) | alerte |
| Date absente de l'en-tête ou des annexes ; lien vers `statut.md` présent dans l'en-tête, ou absent des annexes | alerte |
| `statut.md` absent, ou sans l'une de ses quatre sections | erreur |
| Terme marqué d'un astérisque (\*) absent du vocabulaire non officiel de `statut.md` | alerte |
| Compteur de marques de `statut.md` périmé | alerte |

## À savoir

- Les sections facultatives du modèle (trash, mode défi) peuvent manquer sans alerte. Les titres de niveau 3 sont libres, sauf ceux du modèle : phases et sous-parties s'ajoutent sans alerte.
- Une fiche placée dans `strikes/<extension>/<strike>/` suit le plan des raids.
- Une fiche placée dans `fractales/<fractale>/<boss>/` est comparée au [plan des fractales](../../memoire/fiches-boss-de-fractale.md).
- Le contenu des blocs de code (` ``` `) n'est pas contrôlé.
- Une marque dans une section compte comme image : une section générée par l'outil 4 n'est pas signalée deux fois.
- Les noms officiels ne sont pas vérifiés ici : passer le glossaire (outil 3), qui fait foi.
- Le vérificateur ne voit pas le contenu des images : la mention « schéma » sur le dessin lui-même reste à contrôler à l'œil.
- Pour ajouter un terme interdit ou une section, compléter `INTERDITS` ou `PLAN` en tête du script.
