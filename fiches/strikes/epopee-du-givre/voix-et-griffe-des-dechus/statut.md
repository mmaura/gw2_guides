# Statut de la fiche Voix et Griffe des déchus

Suivi de la fiche [Voix et Griffe des déchus](voix-et-griffe-des-dechus.md), au 25 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (7 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 12 |
| **Points où les sources divergent** | 8 |

## Images manquantes

Aucun emplacement vide. Le wiki n'a aucune capture d'attaque : les schémas suivent les descriptions.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-etreinte.jpg` | Étreinte fantomatique, cercles sous les joueurs | Boss > Skills |
| `signal-embardee.jpg` | Embardée au marteau, troisième coup | Boss > Skills |
| `signal-tourbillonnement.jpg` | Tourbillonnement de marteau, avec les traînées | Boss > Skills |
| `signal-onde-de-sol.jpg` | Groundshaker et Groundpiercer | Boss > Skills |
| `signal-deluge.jpg` | Doubled Deluge, onde de choc | Boss > Skills |
| `signal-synergie.jpg` | Deadly Synergy, cônes et barre de défiance | Boss > Skills |
| `signal-barrage.jpg` | Ghostly Barrage, quarts couverts | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Barre de défiance | Sa valeur | Journal de combat |
| Schémas des attaques | Nombre de traînées, angle des cônes et sens de rotation, départ des flèches, taille des rectangles : supposés | Une vidéo du combat |
| Champ autour de l'arène | Bord intérieur dessiné sur le motif au sol, d'après la capture des boss fusionnés | En jeu |
| Barrage fantomatique | Moment où chaque quart se dégage : le schéma suppose l'ouest libre avant la chute du sud, d'après la consigne du wiki | Une vidéo du combat |
| Dernier boss | Le wiki donne le barrage au survivant quel qu'il soit, mais son nom et sa page ne citent que la Voix. Nom et forme chez la Griffe inconnus | Tuer la Voix en premier |
| Places après la première téléportation | Tirées des consignes du wiki : Voix à l'ouest, Griffe au nord | Une vidéo ou un journal |
| Charges de Rage | Rythme et bonus par charge | Journal de combat |
| Coffres bonus (moins de 3 et 5 minutes) | Hardstuck et wiki espagnol ; le wiki anglais range ces coffres dans les récompenses d'avant le 3 février 2026. Non cités dans la fiche | Le minuteur en jeu |
| Pylône de vigilance | Toujours présent ? Place dans l'arène | En jeu |
| Frappe au marteau, Echappatoire | Les noms français de l'API viennent de skills de joueur (63222, 13074) | Journal de combat, client en français |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Interface des raids en jeu |
| Marqueurs, nombre d'anti-projectiles, skills cités | Propositions de la fiche. Rétroaction, Nuage de poison corrosif et Conversion sublime viennent de Hardstuck ; Mur de renvoi de l'API | Avis de l'escouade |

Source inaccessible : dps.report (refusé par le réseau de l'environnement). Les `boss_ids` de `donnees.json` viennent de `SpeciesIDs.cs` d'Elite Insights : 22343 (Voix), 22481 (Griffe) et 22315 (boss fusionnés).

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Première fusion | Quatrième attaque commune (page du combat, wiki) ; après quatre téléportations (pages des boss, wiki) ; vers 50 % de vie (wiki espagnol) ; sous 20 % (Hardstuck) | Quatrième attaque commune, sans seuil de vie |
| Boss au nord après la deuxième téléportation | La Griffe (départ au sud) ou la Voix (départ au nord), sur la même page du wiki | Non affirmé |
| Troisième coup de l'Embardée au marteau | Renversement (API, wiki) ; étourdissement (Hardstuck, wiki espagnol) | Renversement |
| Cercles de l'Étreinte fantomatique | Orange (wiki) ; rouges (GuildJen) | Orange |
| Départ | Sud ou nord (wiki) ; Voix en premier (GuildJen, Hardstuck, wiki espagnol) | Sud, nord signalé |
| Écart entre les deux morts | Quelques secondes ou 5 % de vie au plus, deux secondes conseillées (wiki espagnol) ; « à peu près en même temps » (wiki, GuildJen) | Quelques secondes |
| Points du succès On se calme | 10 (API, wiki) ; 5 (GuildJen) | 10 |
| Nombre de heals | 2 à 3 (GuildJen) | 2, troisième signalé |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat court, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Flèches des déchus | salve de six flèches | Arrows of the Fallen |
| Marteau volant | bond de la Griffe | Flying Hammer |
| Echappatoire | bond en arrière de la Voix | Escape |
| Frappe au marteau | coup au sol de la Griffe | Hammer Slam |
| Secoue-sol | ligne dangereuse de la Griffe | Groundshaker |
| Perce-sol | flèches qui étendent la ligne | Groundpiercer |
| Double déluge | onde de choc depuis le centre | Doubled Deluge |
| Synergie mortelle | attaque des boss fusionnés | Deadly Synergy |
| Barrage fantomatique | quarts d'arène du dernier boss | Ghostly Barrage |
| Rage | effet du survivant | Enraged |
| Pylône de vigilance | objet qui donne des orbes d'essence | Pylon of Vigilance |
| Power of Vigilance | effet à 30 charges d'essence | gardé en anglais, absent de l'API |
| Anti-projectiles | joueur qui renvoie ou détruit les flèches | terme de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
