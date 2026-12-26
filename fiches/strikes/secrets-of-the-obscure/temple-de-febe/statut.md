# Statut de la fiche Temple de Febe

Suivi de la fiche [Temple de Febe](temple-de-febe.md), au 27 décembre 2026. Premier strike du dépôt avec un mode légendaire.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (2 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 14 |
| **Points où les sources divergent** | 10 |

## Images manquantes

Aucun emplacement vide. Les six captures d'attaque viennent des animations du wiki (160 px) : elles montrent la version simple. De vraies captures restent souhaitées pour ces schémas, et utiles pour les versions renforcées :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-petrification.jpg` | Pétrification, avec les liens et la barre de défiance | Boss > Skills |
| `signal-ecrasement-enrage.jpg` | Écrasement enragé, avec son éclat plein écran | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Guide du mode défi | Aucun guide lu : GuildJen n'a qu'une vidéo, Hardstuck et Snow Crows ne traitent que le mode normal. Les guides de silverhalf.github.io (mode défi et mode légendaire) et de metabattle.com existent, mais le réseau les refuse | Les lire depuis un autre réseau, puis compléter « Adaptations de la stratégie » |
| Adaptations du mode défi | Déduites des règles du wiki, pas tirées d'un guide | Avis de l'escouade |
| Apathie | Viser une petite incarnation : déduit du wiki, qui dit que la tuer renforce son attaque | En jeu |
| Mode légendaire, récompenses | Le wiki n'en liste aucune en plus du mode défi | En jeu |
| Mode légendaire dans `donnees.json` | Le format n'a que `normal` et `cm` ; ce mode compte dans `cm`. Une valeur propre demande un accord avec le site | Décision du responsable du projet |
| Identifiant 25989 | dps.report refusé par le réseau ; numéro pris dans `SpeciesIDs.cs` d'Elite Insights | Outil 9 sur un autre réseau |
| Vie des ombres | 1,58M pour les deux modes sur le wiki, qui dit pourtant que le mode légendaire l'augmente | Journal de combat |
| Regret écrasant simple en mode défi | Nombre de joueurs exigé non précisé (cinq en mode normal) | En jeu |
| Barre brisée : deux charges retirées | Le reste de la Pétrification finit en 7 s ; non écrit dans la fiche | En jeu |
| Incarnations | Distance au centre non trouvée : schémas approximatifs. Les points cardinaux viennent du wiki et concordent avec Hardstuck | Journal ou capture en jeu |
| Particule de défi | Place exacte | En jeu |
| Paroles de Cérus | Données en anglais ; version française inconnue | Client en français |
| Noms français des skills | Sept skills ou effets sans nom dans l'API (voir vocabulaire) | Journal de combat, client en français |
| Marqueurs, rôles spécifiques, seuil de deux contrôles par joueur | Propositions de la fiche | Avis de l'escouade |

Vidéos et sons de Hardstuck (`assets.hardstuck.gg`) : refusés par le réseau, donc non consultés.

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Insatiable renforcé, mode normal | 3 minutes (wiki) ; permanent (GuildJen, Hardstuck, Snow Crows) | Les deux valeurs |
| Durée des flaques en mode défi | 90 s (wiki) ; 120 s (Elite Insights) | 90 s |
| Flaques renforcées | « bien plus longtemps » (wiki) ; jusqu'à la mort de l'incarnation ou la fin du combat (Snow Crows). La Pétrification efface les attaques (wiki) | Jusqu'à la fin de la phase, déduction |
| Rythme de l'Écrasement enragé | 4 s depuis mars 2024 (wiki) ; 3 s (Hardstuck) ; 5 s (Snow Crows) | 4 s |
| Cri de rage renforcé, mode normal | 1 Surpuissance par joueur touché (Snow Crows, et GuildJen sans nombre) ; rien (wiki, qui le réserve au mode défi) | Non écrit en mode normal |
| Joueurs dans un cercle vert simple | cinq (tableau du wiki et guides) ; trois (description du skill sur le wiki) | Cinq |
| Superposer les trois cercles verts, mode normal | Possible (GuildJen, Hardstuck, Snow Crows) | Possible en mode normal, mortel en mode défi (wiki) |
| Incarnation de l'ouest à tuer d'abord | Désespoir puis Malice (Hardstuck, Snow Crows, et ordre général du wiki) ; Malice avant Désespoir (GuildJen) | Désespoir puis Malice |
| Taille des cercles verts | 240 visible, 360 réel (wiki) ; 175 visible (Elite Insights) | Aucune valeur dans le texte |
| Petits orbes | Renvoyables (wiki, Hardstuck) ; destructibles mais non renvoyables (Snow Crows) | « se détruisent » |

## Vocabulaire non officiel

« Désespoir, Rage, Envie, Malice » et « Écrasement enragé », « Cri de rage » sont repris de la fiche d'Eparch. « Complainte de désespoir » et « Bassin de désespoir » viennent du succès 7819 et « Intention malveillante » d'une aptitude : ces noms sont officiels.

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Mode légendaire | version la plus dure du mode défi | Legendary Mode ; « défi légendaire » dans le succès 7873 |
| Regret écrasant | cercle vert | Crushing Regret |
| Regard envieux | mur tournant | Envious Gaze |
| Faim insatiable | orbes à arrêter | Insatiable Hunger |
| Insatiable | malus reçu en touchant un gros orbe | Insatiable |
| Cri de rage | grande explosion autour du boss | Cry of Rage |
| Pétrification | attaque de la barre de défiance | Petrify |
| Écrasement enragé | attaque répétée de la fin | Enraged Smash |
| Ombre malveillante | ennemi qui marche vers Cérus | Malicious Shadow |
| Incarnation, incarnations, grandes incarnations, six incarnations | les six formes de Cérus | Embodiments ; « aspects émotionnels » dans le succès 7820 |
| Désespoir, Rage, Envie, Malice | émotions de Cérus | Despair, Rage, Envy, Malice |
| Renforcé, renforcée | version plus dangereuse d'une attaque | Empowered ; « renforcés » dans le succès 7820 |
| Exposé | dégâts reçus augmentés | Exposed ; le succès 6550 traduit « Détection » |
| Séparation | phase des six incarnations | « split phase » |
| Infusion de possession au choix | contenu du Pot d'esprits dangereux | nom officiel : Infusion de possession |
| Ramasseur d'orbes, ralentisseur | rôles | termes de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power, condi | dégâts de frappe, dégâts par altération | « strike damage », « condition damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
| Trash | ennemis à vaincre avant le boss | jargon courant |
