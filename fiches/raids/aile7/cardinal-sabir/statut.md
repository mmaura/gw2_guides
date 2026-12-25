# Statut de la fiche Cardinal Sabir

Suivi de la fiche [Cardinal Sabir](cardinal-sabir.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (6 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 6 |
| **Points où les sources divergent** | 3 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-repulsion.jpg` | La grande barre et ses lignes | Boss > Skills |
| `signal-bris.jpg` | Les cercles après une barre brisée | Boss > Skills |
| `signal-tempete.jpg` | Les deux anneaux, puis l'onde | Boss > Skills |
| `signal-bouclier.jpg` | Sabir avec le Bouclier ionique | Boss > Skills |
| `signal-fureur.jpg` | La plate-forme orange et un cercle blanc | Boss > Skills |
| `signal-tornade.jpg` | La grande tornade | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Décharge, Bouclier ionique, Follet paralysant | Noms français officiels non trouvés | Survoler l'action spéciale et l'effet en jeu, client en français |
| Mentor de raid : Sabir | L'API n'a pas ce succès ; il vient du wiki (n° 9165), et son nom français suit le modèle des autres « Mentor de raid ». Dans `donnees.json`, son `id` vaut donc `null` (25 décembre 2026) | Lire l'onglet des succès en jeu |
| Barre en mode défi | Valeur marquée « ??? » sur le wiki | Lire un journal dps.report |
| Coins des abris | Coins opposés ; paire dessinée au hasard | Comparer en jeu |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Trajets des tornades simplifiés, places approximatives ; la montée est un dessin sans échelle | Comparer à un combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Durée sous Cage de stase en mode défi | 6 s (wiki) ; 5 s (GuildJen) | 6 s |
| Barres sous 30 % | La prochaine seulement est une grande barre (wiki, Snow Crows) ; les deux types alternent (GuildJen) | La prochaine seulement |
| Qui projette sous 40 % | Follets paralysants (wiki, GuildJen) ; voltaïques (Snow Crows) | Paralysants |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Décharge | action spéciale qui téléporte et étourdit | « Flash Discharge » |
| Bouclier ionique | barre à briser d'un seul coup | « Ion Shield » |
| Follet paralysant | grand follet à distance | « Paralyzing Wisp » |
| Courant | nuage qui lance vers la plate-forme suivante | « updraft », « cloud launchpad » |
| Liseré jaune | bord de la barre de vie d'un joueur prêt | « yellow border » |
| Grande barre | barre de 15k avec répulsion | « free CC » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
