# Statut de la fiche Cœur de l'éternité

Suivi de la fiche [Cœur de l'éternité](coeur-de-l-eternite.md), au 27 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (10 schémas d'attaque à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 18 |
| **Points où les sources divergent** | 7 |

## Images manquantes

Aucun emplacement vide. Le wiki montre le boss, les Aspects et les créatures, mais aucune attaque. De vraies captures restent souhaitées pour ces schémas :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-perce-monde.jpg` | Les trois flèches, puis les murs | Boss > Skills |
| `signal-lame-remanente.jpg` | Les huit demi-cercles et les épées tournoyantes | Boss > Skills |
| `signal-excision-extremis.jpg` | Le motif des demi-cercles autour de la cible | Boss > Skills |
| `signal-division-eternelle.jpg` | La grande zone devant Vloxx | Boss > Skills |
| `signal-reflexion-eternelle.jpg` | Un cône et une spirale de projectiles | Boss > Skills |
| `signal-visions-d-eternite.jpg` | La pause, avec les créatures et la zone orange | Boss > Skills |
| `signal-mille-coups.jpg`, `signal-malediction-encerclante.jpg`, `signal-tempete-dechainee.jpg`, `signal-distribution-des-probabilites.jpg` | Chaque attaque | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Guides des modes défi et légendaire | Pages trouvées par une recherche, mais refusées par le réseau : leykeep.com (stratégie du mode légendaire), gw2tldr.com, theclick.gg, tutorial.games, boostroom.com, metabattle.com. GuildJen et Hardstuck n'ont pas de guide de ce raid | Les lire depuis un autre poste, puis compléter « Adaptations de la stratégie » |
| Adaptations de la stratégie | Déduites des règles par nous | Les guides ci-dessus |
| Mode légendaire | Le wiki n'en donne que trois lignes ; on suppose que les autres règles du mode défi s'y appliquent | Une vidéo ou un journal de combat |
| Barre de défiance | 6k en mode normal ; valeur absente pour les deux autres modes et pour les Aspects | Journal de combat |
| Durée de la pause | Elite Insights donne 8 s à la zone orange ; on ne sait pas si c'est le temps laissé pour briser la barre | Une vidéo |
| Échec de la pause | Escouade à terre, selon Snow Crows au premier jour | En jeu |
| Place des créatures, des Aspects et des orbes | Inconnue : schémas « exemple » | Une vidéo |
| Barre des Aspects vers 25 % de vie | Déduite d'une note de correction de bug | En jeu |
| Nombre d'orbes laissés par Vloxx | Snow Crows et Elite Insights en signalent, sans nombre | En jeu |
| Direction des trois lances de Perce-monde | Éventail supposé ; Elite Insights ne donne que la longueur et la durée | Une vidéo |
| Division éternelle | 2,4k sur 1,2k unités selon Elite Insights ; sens de la longueur et point de départ supposés | Une vidéo |
| Excision extremis | Motif exact des copies | Une vidéo |
| Échelle de la carte | Le fond des schémas est la carte des Brumes du wiki. 24 unités par pixel : déduit, cohérent avec Elite Insights | Tuiles officielles, absentes à l'étage -60 |
| Récompenses du mode défi | Le wiki ne dit pas si elles s'ajoutent à celles du mode normal, ni à quel rythme | En jeu |
| Récompenses du mode légendaire | Absentes du wiki | En jeu |
| Succès « Legendary Conqueror of Vloxx » (9478) | Absent de l'API le 27 décembre 2026, et fr.gw2treasures.com refusé par le réseau. Nom français déduit de Cérus et d'Ura. Hors du tableau et de `donnees.json` | API, plus tard |
| `boss_ids` de `donnees.json` | 28106, pris dans `SpeciesIDs.cs` d'Elite Insights ; dps.report refusé par le réseau | https://dps.report/docs/bossIds.txt |
| Composition, marqueurs et ramasseurs d'orbes | Propositions de la fiche | Avis de l'escouade |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Enrage du mode normal | « Aucun » (tableau du wiki) ; 2 minutes sous 10 % (note du 29 septembre et déroulé) ; 2:05 (objectif affiché) | Aucun jusqu'à 10 %, puis 2 minutes |
| Aspect de l'épée en mode normal | Arrive à 10 % (déroulé du wiki) ; pas de vie donnée pour ce mode (tableau du wiki) | Présent |
| Réflexion éternelle | Arrêtée par un blocage de projectiles (Snow Crows, premier jour) ; rebondit quand même (wiki et texte du jeu) | Wiki |
| Sacrifice de l'ascension | Phase 1 seulement (page du raid) ; à tout moment (page de Vloxx) | Phase 1 |
| Attaques sous 10 % | Quatre (page du raid) ; deux (page de Vloxx) | Quatre |
| Distribution des probabilités | Les cibles peuvent se superposer (wiki) ; s'écarter du groupe (Snow Crows) ; l'explosion touche tout le rayon (texte du jeu) | Déposer hors du passage |
| Perte du Sacrifice raté | Rien, à cause d'un bug (septembre) ; 1 charge depuis le 29 septembre | 1 charge |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu |
| Aspect du bâton | arme invoquée | Aspect of the Staff |
| Aspect de la lance | arme invoquée | Aspect of the Spear |
| Aspect de l'épée | arme invoquée | Aspect of the Sword |
| Perceur cosmique | créature des pauses | Cosmic Piercer |
| Rempart cosmique | créature des pauses | Cosmic Bulwark |
| Fendeur cosmique | créature des pauses | Cosmic Sunderer |
| Conquérant légendaire de Vloxx | succès et titre du mode légendaire | Legendary Conqueror of Vloxx, sur le modèle de « Conquérant légendaire de Cérus » |
| Grand coffre de raid | récompense quotidienne | Grand Raid Chest |
| Mode défi, mode légendaire | difficultés choisies sur la particule de défi | Challenge Mode, Legendary Mode |
| Cercle vert | zone à occuper à plusieurs | « Greens » |
| Orbe violet | objet laissé par les barres de défiance brisées | purple orb |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |

« Cœur de l'éternité » est le nom officiel de la carte 1638 dans l'API, et « Le Cœur de l'éternité » celui de la catégorie de succès 488.
