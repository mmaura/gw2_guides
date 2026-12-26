# Statut de la fiche Temple des moissons

Suivi de la fiche [Temple des moissons](temple-des-moissons.md), au 26 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (24 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 14 |
| **Points où les sources divergent** | 17 |

## Images manquantes

Aucun emplacement vide. Le wiki a une vraie capture du combat (arène avec le Cœur de Jormag) et les portraits, mais aucune capture des attaques. Une vraie capture reste souhaitée pour ces schémas, dessinés d'après les descriptions et Elite Insights :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-influence-du-vide.jpg`, `signal-expulsion-ciblee.jpg`, `signal-bassin-du-vide.jpg` | Zone de Vide, cercles orange et rouges : la priorité | Boss > Skills |
| `signal-decharge-magique.jpg`, `signal-essaim-de-mordremoth.jpg`, `signal-eaux-corrompues.jpg` | Attaques du Cœur | Boss > Skills |
| `signal-souffle-de-jormag.jpg`, `signal-meteore-de-givre.jpg`, `signal-etreinte-de-jormag.jpg` | Attaques de Jormag | Boss > Skills |
| `signal-machoires-de-destruction.jpg`, `signal-coup-de-menton.jpg` | Attaques de Primordius ; la pose avant le Coup de menton | Boss > Skills |
| `signal-rayon-stigmatise.jpg`, `signal-barrage-de-cristaux.jpg` | Attaques de Kralkatorrik | Boss > Skills |
| `signal-rugissement-empoisonne.jpg`, `signal-onde-de-choc.jpg` | Attaques de Mordremoth | Boss > Skills |
| `signal-deluge-putride.jpg`, `signal-cri-de-zhaitan.jpg`, `signal-emprise-de-zhaitan.jpg` | Attaques de Zhaitan et de ses serpents | Boss > Skills |
| `signal-coup-de-griffe.jpg`, `signal-coup-de-tsunami.jpg`, `signal-frappe-caudale.jpg`, `signal-rayon-du-vide.jpg` | Attaques de Soo-Won | Boss > Skills |
| `signal-emprise-du-vide.jpg` | Projectiles de l'Amalgame du Vide | Boss > Skills |
| `signal-partage-du-vide.jpg` | Cercle vert | Mode défi |

Les images des guides Hardstuck sont sur `assets.hardstuck.gg`, refusé par le réseau : elles n'ont pas été vues. Elles montrent la place des verts et des bassins. Les captures de GuildJen ont servi à vérifier l'aspect des attaques, sans être reprises.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Schéma des purifications | Place exacte des cercles blancs. Connus : le premier au sud-est (Hardstuck, wiki) et le dernier de la purification 2 derrière le Mage temporel, au nord-ouest. Les deuxième et troisième de la purification 1 et le second de la purification 3 ne sont pas dessinés | Une vidéo ou un journal de combat |
| Schéma du mode défi | Points cardinaux des verts : noms donnés par Elite Insights. Distance au centre : estimée | Une vidéo, ou les images de Hardstuck |
| Schéma de Soo-Won | Taille et angle du Coup de griffe et de la Frappe caudale : Elite Insights. Leur point de départ est estimé | Une vidéo |
| Schéma de Zhaitan | Centre du Cri supposé sur le dragon ; place de la Frappe d'aile d'après « bord ouest » | Une vidéo |
| Schéma de Kralkatorrik | Largeur de 700 : Elite Insights. Écart entre les deux rayons : supposé | Une vidéo |
| Délais de la zone de Vide | 4 min 30 et 2 min par dragon : Hardstuck seul, guides anciens. Les DPS minimaux en dépendent | Un journal de combat |
| PV | Le total compte Soo-Won pour 8,06M en mode normal (50 % puis 33 %, wiki) et 31,08M en mode défi | Un journal de combat |
| Sauts d'évitement | Quelles ondes comptent ? Celles du Cœur et de l'Oblitérateur ne sont pas citées par les sources | En jeu |
| Identifiants de logs (`boss_ids` de `donnees.json`) | dps.report est refusé par le réseau. Numéros pris dans Elite Insights : 43488 et 1378 (le dragon, un objet du décor), 24375 (orbe du Vide, qui peut déclencher le log) | https://dps.report/docs/bossIds.txt |
| Nom du boss | « Vide draconique » vient du succès officiel « Apocalypse invalidée » (6184) et du wiki français. L'interface du strike peut écrire autre chose | Client du jeu en français |
| Frappe caudale | Nom officiel d'un skill homonyme (54744), pas de celui de Soo-Won | Client en français |
| Repousser les Fondeurs | GuildJen seul parle de les repousser ; à confirmer en mode défi | En jeu |
| Marqueurs, partage des rôles et composition | Propositions de la fiche, tirées des guides | Avis de l'escouade |
| Rôles du mode défi | Hardstuck, guide d'environ deux ans, écrit pour d'autres builds | Un guide récent ou l'avis de l'escouade |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Nom français du boss | « Amalgame du Vide » dans la demande de la fiche ; le wiki français nomme ainsi un autre ennemi et appelle le boss « Vide draconique » | Vide draconique ; Amalgame du Vide pour Void Amalgamate |
| Expulsion ciblée, mode normal | Tous les joueurs (wiki, GuildJen) ; certains joueurs (Hardstuck) | Tous |
| Abri du Coup de menton | Les deux côtés du dragon (GuildJen) ; l'est seulement (Hardstuck, mode défi) | L'est |
| Ordre des rayons de Kralkatorrik | Les deux côtés d'abord (wiki, Hardstuck) ; le milieu d'abord (GuildJen) | Les deux côtés d'abord |
| Place du Mage temporel | Nord-ouest (wiki) ; un peu à l'ouest du centre (Hardstuck, mode normal) | Nord-ouest |
| Arrivée des Perce-crâne | 12 s (Mordremoth) ou 15 s (purification) selon le wiki ; 15 s partout (Hardstuck) | 12 à 15 s |
| Barre de la Dragonne | S'ouvre vers 70 % (wiki) ou 75 % (Hardstuck) | 70 % |
| Serpents de Zhaitan | Trois à la fois (wiki) ; quatre (Hardstuck) | Aucun nombre |
| Coup de griffe, mode normal | Ni blocage ni esquive (wiki) ; Égide possible (Hardstuck) | Wiki |
| Ondes de Mordremoth | Se bloquent (wiki, GuildJen) ; en mode défi, le repoussement ignore le blocage (Hardstuck) | Les sauter |
| Orbes du tsunami | Quatre (wiki) ; cinq (Hardstuck) | Cinq dessinées, aucun nombre dans le texte |
| Place des bassins contre Mordremoth et Zhaitan | Près du centre (Hardstuck, wiki) ; à l'écart (GuildJen) | Près du centre pour Mordremoth |
| Avantages en mode défi | Protection, Résistance, Régénération (wiki) ; Résolution au lieu de Résistance (GuildJen, Hardstuck) | Protection et Régénération seulement |
| Fondeurs en plus, purification 3 | Cinq (détail du wiki) ; six (résumé du wiki, Hardstuck) | Six |
| Cri de Zhaitan en mode défi | Résistance puis dissipation (wiki, GuildJen) ; la Résistance empêche la dissipation d'étourdissement (Hardstuck) | Dissipation d'étourdissement, avec la mise en garde |
| Marcheur du Vide | Pas plus de 3 charges (API, wiki) ; moins de 3 (Hardstuck) | API |
| Karma en mode normal | 10k (wikis anglais et allemand) ; 5k (wiki français) | 10k |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Amalgame du Vide | orbe à détruire, à 50 % de Soo-Won | Void Amalgamate ; nom du wiki français |
| Orbe du Vide | petite orbe au centre d'une zone de Vide | Void Amalgamate (petite) |
| Influence du Vide | zone qui grandit, et ses charges | Influence of the Void |
| Bassin du Vide, Bassins du Vide | cercle rouge à poser | Void Pool, « red » |
| Explosion du Vide | explosion des sbires vaincus | Void Explosion |
| Tourment du Vide | orbes du Coup de griffe | Torment of the Void |
| Rayon du Vide | rayons de Soo-Won | Void Beam |
| Emprise du Vide | projectiles de l'Amalgame | Grasp of the Void |
| Corruption du Vide | dégâts sous le Cœur | Void Corruption |
| Cœur de Jormag, Cœur de Kralkatorrik, Cœur de Zhaitan, Cœur de Soo-Won | orbe à pousser | Heart of Jormag, etc. |
| Décharge magique | onde du Cœur | Magic Discharge |
| Éclairs de Jormag | attaque du Cœur | Lightning of Jormag |
| Flammes de Primordius | attaque du Cœur | Flames of Primordus |
| Essaim de Mordremoth | attaque du Cœur | Swarm of Mordremoth |
| Mare de non-mort | flaques du Cœur de Zhaitan | Pool of Undeath |
| Eaux corrompues | projectiles du Cœur de Soo-Won | Corrupted Waters |
| Souffle de Jormag | rayons de glace | Breath of Jormag |
| Météore de givre | chute au centre | Frost Meteor |
| Étreinte de Jormag | rayons sur un joueur | Grasp of Jormag |
| Mâchoires de destruction | morsure de Primordius | Jaws of Destruction |
| Coup de menton, Coups de menton | coup autour de la tête | Lava Slam, « chin » |
| Rayon stigmatisé | bandes de Kralkatorrik | Branded Beam |
| Barrage de cristaux | cristaux de Kralkatorrik | Crystal Barrage |
| Rugissement empoisonné | projectiles de Mordremoth | Poison Roar |
| Déluge putride | projectiles de Zhaitan | Putrid Deluge |
| Frappe d'aile | coup au bord ouest | Slam |
| Cri de Zhaitan | cri qui donne Peur | Scream of Zhaitan |
| Serpents de Zhaitan | têtes de serpent autour de l'arène | Zhaitan's Reach |
| Coup de tsunami | griffe au sol et onde | Tsunami Slam |
| Grêle magique | petites orbes | Magic Hail |
| Coup de griffe | balayage de Soo-Won | Claw Slap, « swipe » |
| Fondeur, Fondeurs, Fondeur du Vide | sbire qui court vers le Cœur | Veteran Void Melter |
| Voyant des tempêtes | sbire de Jormag | Veteran Void Stormseer |
| Forgés de guerre | sbires de Primordius | Elite Void Warforged |
| Bombardiers | sbires de Kralkatorrik | Elite Void Brandbomber |
| Mage temporel | champion de la purification 2 | Champion Void Time Caster |
| Perce-crâne | sbire de Mordremoth | Void Skullpiercer |
| Géants du Vide | champions de Zhaitan | Champion Void Giant ; nom du wiki français |
| Dragonne des embruns du Vide | champion de la purification 3 | Champion Void Saltspray Dragon ; nom du wiki français |
| Oblitérateur, l'Oblitérateur | champion de la fin | Champion Void Obliterator |
| Goliath | champion de la fin, mode défi | Champion Void Goliath |
| Soins entravés | effet qui réduit les soins reçus | Infirmity |
| Grand coffre de raid | coffre quotidien | Grand Raid Chest |
| Pousseur, porteur, vert, Heal, Power, DPS, Enrage, Tank | rôles et jargon courant | « healer », « strike damage », « green » |
