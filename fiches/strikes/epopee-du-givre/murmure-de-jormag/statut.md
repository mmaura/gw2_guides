# Statut de la fiche Murmure de Jormag

Suivi de la fiche [Murmure de Jormag](murmure-de-jormag.md), au 25 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (9 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 14 |
| **Points où les sources divergent** | 8 |

## Images manquantes

Aucun emplacement vide. Les wikis anglais, français, allemand et espagnol n'ont aucune capture des attaques. De vraies captures restent souhaitées pour ces schémas, dessinés d'après les descriptions et Elite Insights :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-balayage.jpg` | Boss penché à gauche, puis à droite, avec la zone orange (prioritaire) | Boss > Skills |
| `signal-chaines.jpg` | Minuteur, puis chaînes actives (prioritaire) | Boss > Skills |
| `signal-givre-sifflant.jpg` | Orbes en mouvement | Boss > Skills |
| `signal-heurt.jpg` | Pointes de glace vues du ciel | Boss > Skills |
| `signal-orage-de-glace.jpg` | Quatre tornades | Boss > Skills |
| `signal-eclatement-de-glace.jpg` | Trois cercles devant le boss | Boss > Skills |
| `signal-glace-envahissante.jpg` | Cercles orange | Boss > Skills |
| `signal-coalescence.jpg` | Cercle vert | Boss > Skills |
| `signal-vortex.jpg` | Écran pendant le vortex, barre ouverte | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Schémas | Le contour de l'arène vient de la carte officielle, la taille des zones d'Elite Insights. Supposés : place du groupe et des enchaînés, distance des trois blocs, trajet des tornades, nombre d'orbes | Une vidéo du combat |
| Balayages sous 25 % | Secteur dessiné centré devant le boss. Le côté libre selon que le boss se penche à gauche ou à droite n'est décrit nulle part | Une vidéo du combat |
| Barre de défiance | Valeur absente des sources ; le nombre d'actions spéciales nécessaires n'est donc pas calculé | Journal de combat |
| Suite des attaques sous 25 % | Non donnée par le wiki, qui parle seulement d'attaques plus rapprochées | Une vidéo ou un journal de combat |
| Pylône | Emplacement exact et ordre des semaines inconnus ; absent du schéma | Le combat en jeu |
| Couleur de la formation de glace | Le wiki a une image par essence ; le lien avec le pylône de la semaine est déduit de leurs noms | Le combat en jeu |
| Maîtrises des coffres | Niveaux 1, 2 et 2 repris des autres strikes de la saga, non redits par la page de ce combat | Un compte sans ces maîtrises |
| Coffres bonus (moins de 3 et 5 minutes) | Hardstuck (guide ancien). Le wiki garde « Bonus rewards obtained: x/2 » dans les objectifs, sans durée ni contenu. Non repris dans la fiche | Le minuteur en jeu |
| Golem du Méchamancien contre les orbes | Hardstuck seul, guide ancien | Le combat en jeu |
| Reflets dans la glace | On ignore si la copie tuée par un allié en moins de 10 s compte | Le combat en jeu |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Interface des raids en jeu |
| Build Heal Alacrity Tempest | Page datée du 26 juin 2025, mais marquée « November 2026 Balance » par Snow Crows. Le Condition Scourge est marqué « July 2026 Balance », donc antérieur au dernier équilibrage. Dates lues le 25 décembre 2026 | Snow Crows |
| Rôles, marqueur et composition | Propositions de la fiche, tirées des conseils du wiki, de GuildJen et de Hardstuck | Avis de l'escouade |
| `donnees.json` | dps.report refusé par le réseau de l'environnement : `boss_ids` (22711) pris dans `SpeciesIDs.cs` d'Elite Insights. Identifiant non contrôlé par l'outil 9, lancé avec `--hors-ligne` ; succès vérifiés à la main dans l'API | Relancer l'outil 9 avec le réseau |

Pages homonymes écartées : `The Whisper of Jormag` (boss de l'histoire « Voix des profondeurs », avec son propre portrait) et le succès « Plus habile que les murmures » (5136), qui ne se fait que dans cette histoire et que le générateur avait ajouté. Le wiki allemand cite une carte de l'arène (« Geflüster des Jormag Karte.jpg »), mais le fichier n'existe pas.

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Cible du cercle vert | Un joueur au hasard (wiki) ; le plus proche du boss (Hardstuck) | « Un joueur » |
| Danger des cercles orange | Gros dégâts en cas de superposition (wiki) ; dégâts minimes si l'on est seul dans son cercle (Hardstuck) | Les deux : s'écarter, et esquiver le sien |
| Duel perdu ou trop long | Retour dans l'arène avec sa copie (Hardstuck) ; une copie à chaque endroit dès le début (wiki) | Wiki ; la consigne est la même |
| Gel cérébral | S'applique aux joueurs (page du combat) ; aux alter ego (page de l'effet) | Aux joueurs |
| Place face aux chaînes | Rester près du boss, chaînes courtes (GuildJen) ; ne pas entrer dans son modèle (tous) | Près, jamais dedans |
| Angle des balayages | 200° (wiki) ; 196°, puis une bande de 28° de glace (Elite Insights) | 200° |
| Difficulté | Bien plus dur que les trois premiers (wiki), le plus complexe de la saga (Hardstuck) ; bonne porte d'entrée (GuildJen) | Au-dessus des trois premiers |
| Condition du Lambeau de cape brumeuse | Métier acheté (wiki anglais) ; succès en cours (wiki allemand) | Wiki anglais |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Heurt vicieux | projection et pointes de glace | Vicious Slam |
| Entaille glacée, Tranche glacée | balayages sous 25 % | Icy Slash (vers sa gauche), Icy Slice (vers sa droite) |
| Givre sifflant | orbes de glace | Slithering Rime ; nom officiel, mais lu seulement dans le succès 5132 |
| Alter ego | copie du joueur | Veteran Rimewhisper Doppelganger ; « alter ego » est employé par le succès 5144 de l'histoire, « clone de glace » par le succès 5029 |
| Gel cérébral | effet de la plateforme isolée | Brain Freeze |
| Pylône de vigilance, de résilience, de bravoure | source d'orbes d'essence | Pylon of Vigilance, Resilience, Valor ; noms d'essence officiels (maîtrises) |
| Formation de glace | objet à activer au centre | ice formation |
| Cercle orange, cercle vert | zones de Glace envahissante et de Coalescence mortelle | termes de la fiche |
| Enchaîné | joueur relié au boss | terme de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power, condi | dégâts de frappe, dégâts par altération | « strike damage », « condition damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
