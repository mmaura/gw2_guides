# Statut de la fiche Désosseur

Suivi de la fiche [Désosseur](desosseur.md), au 25 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (7 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 13 |
| **Points où les sources divergent** | 12 |

## Images manquantes

Aucun emplacement vide. Les wikis anglais, français, allemand et espagnol n'ont aucune capture des attaques. De vraies captures restent souhaitées pour ces schémas, dessinés d'après les descriptions :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-etreinte.jpg` | Patte levée, puis cercles orange et griffes (prioritaire) | Boss > Skills |
| `signal-vent-de-la-mort.jpg` | Cône vers une torche | Boss > Skills |
| `signal-cascade.jpg` | Rectangles devant le boss | Boss > Skills |
| `signal-aura-du-tourment.jpg` | Aura, torches allumées puis éteintes | Boss > Skills |
| `signal-barre-de-defiance.jpg` | Boss dressé et follets | Boss > Skills |
| `signal-charge.jpg` | Charge vers une torche | Boss > Skills |
| `signal-pluie-de-tenebres.jpg` | Attraction et cercle de chute | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Schémas | Les six torches sont à leur place sur la carte officielle. Orientation et déplacements du boss, place du groupe, torches visées, taille de l'aura et écart entre les rectangles de la Cascade : supposés | Une vidéo du combat |
| Barre de défiance | Valeur absente des sources ; le nombre de Novas spirituelles nécessaires n'est donc pas calculé | Journal de combat |
| Nombre de follets par vague | Non donné | Le combat en jeu |
| Charge | Signal avant le départ non décrit | Une vidéo du combat |
| Seuils de 75, 50 et 25 % | Le wiki donne Charge, Cruauté écrasante et Pluie de ténèbres aux mêmes seuils, sans dire si les trois ont lieu à chaque fois | Une vidéo ou un journal de combat |
| Vent de la mort et Stabilité | « Retire la Stabilité » vient d'un commentaire d'Elite Insights seul | Le combat en jeu |
| Effet « Unrelenting Pain » | Présent dans Elite Insights, absent du wiki et des guides ; non repris dans la fiche | Journal de combat |
| Pylône de résilience | Emplacement et accès avant le combat inconnus ; absent du schéma. Sa capture peut venir d'un autre lieu | Le combat en jeu |
| Coffres bonus (moins de 3 et 5 minutes) | Hardstuck (guide ancien). Le wiki garde « Bonus rewards obtained: x/2 » dans les objectifs, sans durée ni contenu. Non repris dans la fiche | Le minuteur en jeu |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Interface des raids en jeu |
| Build Heal Alacrity Tempest | Page datée du 26 juin 2025, mais marquée « November 2026 Balance » par Snow Crows : contenu peut-être ancien. Les autres dates ont été relues le 25 décembre 2026 | Snow Crows |
| Rôles, marqueur, moment de l'allumeur et tableau des torches | Propositions de la fiche, tirées des conseils du wiki, de GuildJen et de Hardstuck | Avis de l'escouade |
| `donnees.json` | dps.report refusé par le réseau de l'environnement : `boss_ids` (22521) pris dans `SpeciesIDs.cs` d'Elite Insights. Identifiant non contrôlé par l'outil 9, lancé avec `--hors-ligne` ; succès vérifiés à la main dans l'API | Relancer l'outil 9 avec le réseau |

Le portrait vient de la page du boss sur le wiki, mais il a été pris en extérieur : les Désosseurs de la Frontière de Bjora ont le même modèle.

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Barre de défiance non brisée | Aucun effet (wiki) ; une torche détruite pour de bon (GuildJen) ; davantage de follets (Hardstuck) | La briser ; conséquence non affirmée |
| Cône orange | Vent de la mort (wiki, Elite Insights) ; appelé « Cascade » par Hardstuck, « scream » par GuildJen | Vent de la mort ; Cascade désigne les rectangles |
| Effet du Vent de la mort | Projection et Tourment (API) ; renversement et Faiblesse (page du combat) ; étourdissement (Hardstuck) | Renversement et Tourment ; la réaction est la même |
| Dégâts des griffes | Gros à l'impact, puis faibles (page du boss) ; mortels dès qu'on y reste (Hardstuck), ou quand elles se superposent (GuildJen) | Gros dégâts, puis dégâts rapides |
| Membre levé avant l'Étreinte | Bras droit (page du boss, Hardstuck) ; « patte droite » (page du combat) | Patte avant droite |
| Sens du pas | Gauche (GuildJen, Hardstuck) ; un côté ou l'autre (wiki) | Au choix, la gauche étant l'usage |
| Renvoi des projectiles des follets | Très utile (GuildJen), possible (wiki) ; idée fausse, dégâts négligeables (Hardstuck) | Cité parmi les skills utiles, sans rôle réservé |
| Quand laisser éteindre les torches pour Protecteur de la lumière | Avant 85 % (page du combat) ; au-dessus de 90 % (page des succès, GuildJen) | Au-dessus de 90 %, avant les premiers follets |
| Cause des torches détruites | Charge à 75, 50 et 25 % (wiki) ; liée à la barre (GuildJen) | Charge |
| Nombre de heals | 2 à 3 (GuildJen) ; au moins 2 (wiki) | 2, ou 3 pour découvrir |
| Difficulté | Bien plus dur que les trois premiers (wiki) ; bonne entrée en matière (GuildJen) | Plus dur |
| Condition du Lambeau de cape brumeuse | Métier acheté (wiki anglais) ; succès en cours (wiki allemand) | Wiki anglais |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Étreinte | griffes sous chaque joueur | Grasp |
| Cascade | suite de rectangles | Cascade ; aucun nom français trouvé |
| Cruauté écrasante | retour au centre après la Charge | Crushing Cruelty |
| Follets aberrants vétérans | ennemis invoqués avec la barre | Veteran Aberrant Wisp ; « follets » vient du succès Protecteur de la lumière |
| Pylône de résilience | objet qui donne les orbes | Pylon of Resilience |
| Passe du Corbeau | lieu du portail | Raven Pass |
| Exposition | effet d'une barre brisée | Exposed |
| Power of Resilience | effet donné par 30 orbes | laissé en anglais, sans nom français connu |
| Petit, moyen et grand coffre de bravoure | coffres d'après combat | tirés des objets « petit coffre de bravoure perdu », etc. |
| Session rapide | recherche de groupe automatique | Quickplay |
| Action spéciale | skill donné par un effet du combat | « Special action skill » |
| Allumeur | joueur qui rallume les torches | terme de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Support | joueur chargé des avantages et des soins | jargon courant |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
