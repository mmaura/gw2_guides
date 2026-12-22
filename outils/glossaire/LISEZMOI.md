# Glossaire français-anglais

Donne le nom officiel d'un terme de Guild Wars 2 dans les deux langues, sans charger toute la table. Les noms viennent de l'API officielle, qui fait foi. Ce que l'API ne nomme pas est signalé comme non officiel.

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/glossaire/glossaire.py "Magic Storm" Célérité toughness        # FR ou EN, plusieurs termes à la fois
python3 outils/glossaire/glossaire.py --extrait outils/extracteur-wiki/extraits/aile1-vale-guardian.md
python3 outils/glossaire/glossaire.py --chercher pylône                       # noms qui contiennent ce texte
python3 outils/glossaire/glossaire.py Fureteur --phrases                      # le terme dans des phrases officielles
```

Chaque réponse tient sur une ligne : anglais, français, statut et source, puis une note éventuelle. Les accents et les majuscules ne comptent pas. La commande renvoie le code 1 si un terme est introuvable.

| Statut | Sens | Dans une fiche |
| --- | --- | --- |
| `OFFICIEL` | nom ou phrase de l'API, dont la source est citée | à employer tel quel |
| `NON OFFICIEL, wiki français` | nom donné par le wiki français seulement | à signaler, à vérifier en jeu |
| `NON OFFICIEL, usage des joueurs` | jargon de raid (tank, kite…) | permis, expliqué à la première mention |
| `NON OFFICIEL, traduction du projet` | traduction choisie ici | à signaler, avec le nom anglais |
| `NON OFFICIEL, sans nom français connu` | aucune traduction trouvée | garder l'anglais et l'expliquer |
| `PAS DE NOM OFFICIEL` | l'API n'en a pas de fiche, mais l'emploie dans des phrases, affichées dans les deux langues | lire les phrases, puis enregistrer le terme |
| `INTROUVABLE` | absent de l'API | ne pas traduire sans le signaler |

`--extrait` passe en revue tous les termes d'un extrait de l'outil 1. À lancer une fois avant de rédiger une fiche.

## Ajouter un terme

```bash
python3 outils/glossaire/glossaire.py --ajouter "Seeker" "Fureteur" --statut officiel --preuve skill:31886
python3 outils/glossaire/glossaire.py --ajouter "Greens" "Cercles verts" --note "skill officiel : Distribution de magie" --alias "Green Circle"
```

Statuts : `officiel`, `wiki`, `usage`, `proposition` (par défaut). Un terme `officiel` est refusé si la source citée ne contient pas le terme dans les deux langues. `--remplacer` change un terme existant ; un nom français vide (`""`) indique qu'il n'y en a pas.

## À savoir

- Il faut Python 3.9 ou plus et le dossier de l'outil 2 (`recuperateur-icones`), dont le glossaire réutilise l'index des noms. Le réseau ne sert qu'à `--actualiser`.
- `complements.json` contient le reste de l'API : cartes, miniatures, monnaies, maîtrises, succès, titres, libellés des fiches de skill et phrases bilingues. `termes.json` contient les termes choisis pour le projet.
- L'API n'a pas de liste des ennemis. Leur nom vient des primes de raid, des miniatures et des descriptions de skills.
- Plusieurs altérations ont deux formes officielles : « Brûlure » dans les phrases, « En feu » pour l'effet. Le glossaire donne les deux.
- Un nom anglais peut avoir plusieurs traductions (Slash : Entaille, Taillade) : choisir d'après le numéro de skill.
- Après une mise à jour du jeu, `--actualiser` relit toute l'API (moins de deux minutes) et met aussi à jour l'index de l'outil 2. `--controler` vérifie les termes et leurs preuves.
