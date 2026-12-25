# Statut de la fiche Forge de l'acier

Suivi de la fiche [Forge de l'acier](forge-de-l-acier.md), au 25 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (3 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 14 |
| **Points où les sources divergent** | 7 |

Aucun guide de ce combat n'a été trouvé : GuildJen n'a qu'un article sur les succès de l'épisode, et l'adresse habituelle de Hardstuck (`strikes/forging-steel/`) n'existe pas. La fiche repose surtout sur le wiki anglais ; le wiki français et l'allemand n'ont que des listes et des dialogues.

## Images manquantes

Aucun emplacement vide. De vraies captures restent souhaitées pour ces schémas, dessinés d'après la description des attaques :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-salve-en-fusion.jpg` | Salve en fusion, avec les murs levés | Boss > Skills |
| `signal-bombe-incendiaire.jpg` | Cercles orange, puis flaques | Boss > Skills |
| `signal-barre-de-defiance.jpg` | Harpon accroché au boss | Boss > Skills |

`capture-jet-de-feu.jpg` montre peut-être la Salve en fusion. Le wiki la présente seulement comme une image d'une diffusion officielle : elle n'est donc attribuée à aucune attaque.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Points de vie | Nombre de joueurs auquel correspondent les 3 346 560 PV du wiki ; valeur avec le défi Boss final | Journal de combat à dix |
| Identifiant du boss | `boss_ids` vaut `null` dans `donnees.json` : le Forgeron n'est pas dans `SpeciesIDs.cs` d'Elite Insights (qui ne connaît que les cartes 1362 et 1368), et dps.report était bloqué par le réseau | Revoir https://dps.report/docs/bossIds.txt, ou lire un journal |
| Barre de défiance | Valeur, durée d'ouverture, suite si elle n'est pas brisée | Vidéo ou journal |
| Carapace durcie, Faiblesse dévoilée | Pourcentage de réduction et durée | Journal de combat |
| Quatre runes de l'arène | Deux se devinent nettement au sud sur la carte, une à peine au nord ; la quatrième est placée par symétrie | En jeu |
| Murs | Nombre, place et durée : supposés sur le schéma | En jeu |
| Place du boss, du tank et de l'escouade ; tracé du trajet ; place du pont | Déduits de la carte et des captures du wiki | En jeu |
| Nombre de joueurs par rune | Un seul, déduit du wiki | En jeu |
| Rang de mission | Barème exact, place du légionnaire (le wiki doute aussi) | En jeu |
| Boîtes de gants et de heaume | Hebdomadaires ou à chaque victoire | En jeu |
| Contenu des coffres de fin | Pages du wiki incomplètes | En jeu |
| Rôles, marqueurs, répartition | Propositions de la fiche | Avis de l'escouade |
| Chambre forte du sorcier | Selon le wiki, la mission ne validerait pas l'objectif « terminer un combat de raid », avec un doute ; non repris dans la fiche | En jeu |
| Identité des noms de la troupe et des lieux | Wiki français seul (Trempedacier, Tissacier, Tirdacier et Brisacier sont aussi dans l'API) | Client en français |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Mode défi | « Non » dans la page des raids du dépôt ; quatre défis selon le wiki, GuildJen et les succès 5202, 5217, 5223, 5228 et 5230 | Quatre défis ; page des raids corrigée |
| Condition d'entrée | Étape d'histoire commencée ou finie (page de la mission) ; plus d'exigence pour ouvrir le combat soi-même depuis la mise à jour de février 2026 (page Raid) | Extension et niveau 80 seulement |
| Éclats de magnétite | 14 et 1 par événement (page de la mission) ; 5 à 10 dans le coffre du Sommet de Pierre (page du coffre) | 14 et 1 par événement |
| Activités de Vishen | Trois pendant l'escorte (texte) ; quatre postes hors du camp (carte du wiki) | Trois ; le schéma montre tous les postes |
| Calcul du rang | Activités, vie du tank, durée (wiki) ; durée, activités et morts (GuildJen) | Les deux, avec leur source |
| Difficulté du défi Boss final | À peine plus dur (GuildJen) ; murs ou renvoi indispensables (wiki) | Les deux |
| Défi Horde d'ennemis | Groupes plus nombreux (wiki) ; environ le triple (GuildJen) | Les deux |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à part, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Salve en fusion | boules de feu | Molten Volley |
| Bombe incendiaire | cercle orange sur chaque joueur | Flame Bomb |
| Invocation de portail de flammes, portail de flammes | renforts nains | Summon Flame Portal, Flame Portal |
| Runes des murs | dalles qui lèvent les murs | Blast Wall Rune |
| Carapace durcie | réduction de dégâts du boss | Hardened Shell |
| Purge de pression | compte à rebours de 15 s | Vents Pressure |
| Faiblesse dévoilée | barre brisée | Exposed Weakness ; nom officiel d'une aptitude du Voleur |
| Harpon | skill 3 du tank | Harpoon ; nom officiel d'un autre skill |
| Tir de fusil | skill 1 du tank | Rifle Shot |
| Tir de grenade | skill 2 du tank | Grenade Shot |
| Traction | suite du harpon | Grapple Target |
| Grenade fumigène | skill 4 du tank | Smoke Grenade |
| Bouclier nain | invulnérabilité de certains nains | Dwarven Shield |
| Tir d'équipe | skill 2 du fusil de Vishen | Team Fire |
| Chaleur extrême | effet de la lave et de l'eau brûlante | Extreme Heat |
| Revigoré | effet des toniques | Revitalized |
| Coffre de recommandation de la légion | coffre lié au rang | Legion Commendation Chest |
| Coffre du Sommet de Pierre | coffre de fin | Stone Summit Chest |
| Pilote, Runes, Renvoi, Réparation | rôles | termes de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power, condi | dégâts de frappe, dégâts par altération | « strike damage », « condition damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps | jargon courant |
