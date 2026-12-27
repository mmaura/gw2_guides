# Statut de la fiche Cour du vieux Lion

Suivi de la fiche [Cour du vieux Lion](cour-du-vieux-lion.md), au 27 décembre 2026. Premier strike du jeu de base.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (9 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 12 |
| **Points où les sources divergent** | 8 |

## Images manquantes

Aucun emplacement vide. Le wiki n'a aucune capture d'attaque de ce combat. De vraies captures restent souhaitées à la place de ces schémas, tous dans Boss > Skills :

| Schéma actuel | Capture souhaitée |
|---|---|
| `signal-horizon-double.jpg` | L'anneau et les flèches blanches (prioritaire) |
| `signal-vortex-pernicieux.jpg` | Les cercles qui défilent et le disque rouge |
| `signal-vent-crepitant.jpg` | Les cercles qui défilent et l'anneau rouge |
| `signal-lame-vaporeuse.jpg` | Le lien vert et la lame |
| `signal-tri-eclair.jpg` | Les trois cercles orange |
| `signal-tribocharge.jpg` | Le lien bleu, le pylône et le compte à rebours |
| `signal-ether-bouillonnant.jpg` | Une flaque qui grandit, puis pleine |
| `signal-marteau-gravitationnel.jpg` | Le disque orange et le rayon rouge vertical |
| `signal-panache-d-echappement.jpg` | Le cercle d'atterrissage |

Une capture des liens brun et bleu entre deux prototypes serait aussi utile. L'image `Rupture.jpg` prise par le générateur montrait un autre contenu du jeu : retirée.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Moitié mortelle de Dysapoptose | « À sa gauche » est déduit des trois plans du wiki, où elle est toujours de ce côté ; aucun texte ne le dit | Le combat, ou une vidéo |
| Places des énigmes | Relevées sur les plans du wiki ; l'orientation change peut-être d'un essai à l'autre | Plusieurs essais |
| Places relatives en mode normal | Le wiki ne dessine que le mode défi ; la fiche emploie le même schéma, car barres et refuges concordent | Le mode normal |
| Bord de l'arène | Environ 1870 unités, mesurées sur un plan du wiki | Client du jeu |
| Places des joueurs et des boss sur les schémas | Exemples d'après les consignes des guides | Une vidéo |
| Durées de 4 et 5 s (anneau, vortex, lien) | Elite Insights seul | Journal de combat |
| Réaction à Statique volatile | Déduite de la règle des dégâts | Avis de l'escouade |
| Stabilité | Aucune source ne dit si elle arrête l'attraction, le repoussement ou l'anneau ; la fiche n'en parle pas | Le combat |
| Mode légendaire | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Interface des raids en jeu |
| Groupes publics | Nom employé dans la recherche de groupe | Recherche de groupe en jeu |
| `boss_ids` de `donnees.json` | Pris dans Elite Insights (`SpeciesIDs.cs`), trois du mode normal et trois du mode défi : dps.report est refusé par le réseau | https://dps.report/docs/bossIds.txt |
| Grand coffre de raid | Nom français et contenu | Client du jeu en français |

Sources inaccessibles : dps.report et metabattle.com (refusés par le réseau). Snow Crows n'a pas de guide de ce combat, et la page du wiki français n'existe pas malgré le lien du wiki anglais.

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Angle d'Ultimatum foudroyant | 240° dans le tableau du wiki et dans Elite Insights ; 270° plus bas sur la même page du wiki | 240° mortels, 120° sûrs |
| Joueurs dispensés d'Horizon double | Tout joueur fixé (page du boss, wiki) ; seulement ceux fixés par Arsénite ou Indigo (Hardstuck) ; personne n'est cité (GuildJen) | Tout joueur fixé ; à confirmer pour le tank de Vermillon |
| Quand la barre d'Indigo s'ouvre | Pendant Vent crépitant (page du boss) ; pendant Ultimatum foudroyant (page du strike) | Ultimatum foudroyant : le premier semble une erreur |
| Rayon d'Horizon double | 360 (wiki) ; anneau de 340 à 440 (Elite Insights) | Dessin selon Elite Insights, aucun chiffre dans le texte |
| Couleur du lien entre prototypes | Jaune (wiki) ; brun, puis bleu quand le transfert est actif (Hardstuck) | Hardstuck, plus précis |
| Découpage en phases | Quatre (wiki, Hardstuck) ; trois, selon le nombre de prototypes au sol (GuildJen) | Quatre |
| Éclats de magnétite en session rapide | 7 ou 14 (wiki anglais) ; 7 (wiki allemand) | 7 ou 14 |
| Mode défi exigé pour Même pas preux et Synergie statique-dynamique | Oui (wiki) ; non précisé (API) ; oui pour le premier seulement (GuildJen) | Oui, avec une remarque |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat pour 10 joueurs, sans aile | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Triumvirat | les trois prototypes | Mot officiel des succès ; Watchknight Triumvirate |
| Vermillon, Arsénite, Indigo | les trois boss | Noms officiels, tirés des descriptions de leurs skills dans l'API |
| Exposé | dégâts reçus augmentés | Exposed ; l'API écrit « Détection » dans ces skills, sans doute une erreur de traduction |
| Tourment résiduel, Cisaillement d'erg | effets d'Horizon double | Noms officiels, tirés de la description du skill |
| Bouclier tellurique | rend un prototype invulnérable | Ley-Woven Shielding |
| Bouclier déréglé | le même, après une barre brisée | Malfunctioning Ley-Woven Shielding |
| Transfert d'énergie | attaques rendues au prototype protégé | Power Transfer |
| Zone mortelle, refuge, énigme, renfort, flaque | attaques qui tuent et moments à trois barres | termes de la fiche ; « Danger Zone », « puzzle » chez Hardstuck |
| Grand coffre de raid | coffre quotidien | Grand Raid Chest |
| Meneur, cible des lames | rôles | termes de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
