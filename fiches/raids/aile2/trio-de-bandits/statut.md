# Statut de la fiche Trio de bandits

Suivi de la fiche [Trio de bandits](trio-de-bandits.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (4 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 9 |
| **Points où les sources divergent** | 8 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-coup-de-marteau.jpg` | Berg qui charge, avec sa barre de défiance | Boss > Skills |
| `signal-pluie-de-balles.jpg` | Les trois cônes de Zane | Boss > Skills |
| `signal-assaut-implacable.jpg` | La zone laissée par Zane | Boss > Skills |
| `signal-tirs-de-narella.jpg` | Le cône et les flaques de Narella | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Points de vie des champions | Donnés par Snow Crows seulement (page de 2023) ; absents du wiki | Lire un journal de combat (dps.report) |
| Cible de Narella | Robustesse selon le wiki, qui demande lui-même une vérification | Journal de combat |
| Noms des bandits, bombardier, warg torturé, ruche, baril d'huile | Noms du wiki français ou traductions du projet, absents de l'API. « Saboteur bandit » est officiel, mais vient d'une miniature | Cibler les ennemis et objets en jeu, client en français |
| Coup de Mordremoth | Aucun nom français trouvé | Lire un journal de combat, client en français |
| Marqueurs | Aucun placement commun trouvé | Demander à une escouade habituée |
| Plan du camp | Le fond vient d'un plan annoté par un contributeur du wiki, que le wiki classe parmi les images d'ArenaNet | Confirmer ce statut avant la publication, ou refaire une capture de la carte en jeu |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Skills utiles et builds | Présence des skills dans chaque build non vérifiée une à une | Lire les skills de chaque build sur Snow Crows |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Regarder l'entrée de l'aile en jeu |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Arrivée des champions | 6:50, 4:50, 2:47 (tableau du wiki et guides) ; 6:55, 4:55, 2:55 (texte du wiki) | Premières valeurs ; les autres sont proches des messages d'annonce |
| Portes des derniers saboteurs | 1:58 est, 1:28 sud, 0:58 ouest (wiki) ; est pour les trois (MetaBattle) | « Variable selon les sources » |
| Portée d'Assaut implacable | 1k (wiki, page de l'aile ; GuildJen) ; 2k (wiki, page de Zane) | Valeur non donnée |
| Derniers mortiers | Tour au-dessus de la porte est et pont ouest (tableau et plan du wiki) ; tour ouest et pont est (texte du wiki) | Positions du plan |
| Fréquence du grand coup de Berg | 5 s (wiki) ; environ 9 s (MetaBattle) | Valeur non donnée |
| Pause de Berg avec une ruche | 20 s (wiki) ; 15 s (MetaBattle) | 15 à 20 s |
| Cumul de l'huile sur Narella | Aucun (wiki, MetaBattle) ; 25 charges par baril, 50 au plus (Hardstuck) | Pas de cumul |
| Dégâts de Narella sur la cage | Aucun (wiki, liste des dangers ; GuildJen) ; Tir antiaérien à éviter dessus (wiki, stratégie) | L'éloigner par prudence |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Trio de bandits | nom courant du combat | « Bandit Trio » ; « Protéger les prisonniers en cage » dans le jeu, selon le wiki français |
| Champion | Berg, Zane et Narella | « bandit champions » |
| Plate-forme de saut | dalle qui projette les joueurs quand une bombe la touche | « Launch Pad » |
| Bombe de sapeur | bombe à lancer avec la touche d'action spéciale | « Sapper Bomb » |
| Coup de Mordremoth | grand coup de marteau de Berg | « Mordremoth's Smash » |
| Ruche | objet efficace contre Berg | « Beehive » |
| Warg torturé | créature en cage efficace contre Zane | « Veteran Tortured Warg » |
| Baril d'huile | objet efficace contre Narella | « Oil Keg » |
| Bombardier | bandit qui construit un mortier | « Bandit Bombardier » |
| Sapeur des bandits | ennemi qui donne une bombe | « Bandit Sapper » ; nom du wiki français |
| Tireur embusqué, tireurs embusqués | bandit qui tire de loin | « Bandit Sniper » ; « Tireur embusqué des bandits » (wiki français) |
| Clerc bandit | bandit soigneur | « Bandit Cleric » ; nom du wiki français |
| Prédicatrice de mort | bandit nécromancien | « Bandit Deathsayer » ; nom du wiki français |
| Mage de bataille | bandit lanceur de sorts | « Bandit Battlemage » ; nom du wiki français |
| Assassin | bandit de mêlée | « Bandit Assassin » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss frappe bien plus fort | jargon courant |
| Trash | ennemis à vaincre avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
