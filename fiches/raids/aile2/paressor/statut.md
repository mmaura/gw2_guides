# Statut de la fiche Paressor

Suivi de la fiche [Paressor](paressor.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (4 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 6 |
| **Points où les sources divergent** | 10 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-courroux.jpg` | Les trois cercles sous un joueur | Boss > Skills |
| `signal-halitose.jpg` | Paressor dressé et son cône de feu | Boss > Skills |
| `signal-poison-volatil.jpg` | Le crâne vert, le bord de l'écran, puis la flaque | Boss > Skills |
| `signal-spores.jpg` | Paressor qui se secoue et les spores en l'air | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Champignon enchanté, vermisseau évolué | Noms du wiki français, absents de l'API | Cibler l'objet et l'ennemi en jeu, client en français |
| Champignon toxique, sommeil, Transformation magique, Nausée | Traductions du projet : aucun nom français trouvé | Lire les effets en jeu, client en français |
| Schémas | Forme de l'antre, position des champignons toxiques et tailles approximatives : la carte du jeu ne montre que la végétation | Comparer à une capture en jeu |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Skills utiles et builds | Présence des skills dans chaque build non vérifiée une à une | Lire les skills de chaque build sur Snow Crows |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Regarder l'entrée de l'aile en jeu |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Apparition des champignons enchantés | 50 s (wiki, MetaBattle) ; 60 s (Snow Crows, Hardstuck) | Les deux valeurs |
| Durée de Nausée | 4 min (wiki, Snow Crows, Hardstuck) ; 3 min 20 s (MetaBattle) | Les deux valeurs |
| Premier Courroux | 6:50 (wiki) ; 6:45 (MetaBattle) | « Entre 6:50 et 6:45 » |
| Cercles de Courroux | Orange (GuildJen) ; jaunes (Snow Crows) ; bleu foncé (Hardstuck) | Couleur non précisée, orange sur le schéma |
| Pose automatique de Poison volatil | 8 s (wiki, MetaBattle, Hardstuck) ; 6 s (Snow Crows) | 8 s |
| Rythme de Libération de spores | 30 s et 40 s (wiki, deux endroits) ; 45 s (MetaBattle) | « 40 s environ » |
| Esquive des spores | Vers Paressor (wiki, Snow Crows) ; s'éloigner puis revenir (GuildJen, Hardstuck) | Vers Paressor |
| Groupes de vermisseaux | 4 (wiki) ; 5 (Snow Crows) | Nombre non précisé |
| Vermisseaux évolués | Dès 25 % (wiki, MetaBattle) ; dès 30 % (Snow Crows) ; vermisseaux ignorés trop longtemps (Hardstuck) | 25 %, avec mention de 30 % |
| Dégâts après l'enrage | Augmentés de 200 % (wiki) ; 200 % des dégâts (Hardstuck) | Augmentés de 200 % |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Champignon enchanté, enchanté | champignon bleu qui transforme un joueur | « Imbued Mushroom » ; nom du wiki français |
| Champignon toxique, toxique | champignon rouge qui empoisonne le sol | « Poison Mushroom » |
| Vermisseau évolué | version plus dangereuse du vermisseau | « Evolved Slubling » ; nom du wiki français |
| Vermisseau allié | joueur transformé | « friendly slubling » |
| Mangeur de champignons | joueur chargé d'un champignon enchanté | « mushroom-eater » |
| Sommeil | Paressor dort, invulnérable, avec une barre de défiance | « Narcolepsy » |
| Transformation magique | effet du joueur changé en vermisseau | « Magic Transformation » |
| Nausée | effet qui interdit un nouveau champignon | « Nauseated » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss frappe bien plus fort | jargon courant |
| Trash | ennemis à vaincre avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
