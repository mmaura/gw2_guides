# Statut de la fiche Belvédère de Kaineng

Suivi de la fiche [Belvédère de Kaineng](belvedere-de-kaineng.md), au 26 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (16 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 14 |
| **Points où les sources divergent** | 17 |

## Images manquantes

Aucun emplacement vide. Le wiki anglais et le wiki allemand n'ont aucune capture des attaques : seulement les portraits, l'arène, une carte et l'écran de chargement. Une vraie capture reste souhaitée pour ces schémas, dessinés d'après la description des attaques :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-vague.jpg`, `signal-ruee.jpg`, `signal-dechainement.jpg` | Les trois Taillades de Li ; la pose de charge est la priorité | Boss > Skills |
| `signal-expulsion.jpg`, `signal-destruction-partagee.jpg` | Cercles orange et vert | Boss > Skills |
| `signal-justice-precipitee.jpg`, `signal-ordre-tonitruant.jpg` | Sablier de flammes et tournoiement de l'Exécuteur | Boss > Skills |
| `signal-tempete-d-epees.jpg` | Tourbillons du Lamesprit | Boss > Skills |
| `signal-esprits.jpg` | Les deux dessins d'esprits, vus en entier | Boss > Skills |
| `signal-chute-de-hache.jpg`, `signal-canon-briseur-de-jade.jpg`, `signal-mine-de-jade.jpg`, `signal-pluie-electrique.jpg` | Attaques du Mech | Boss > Skills |
| `signal-ricochet-de-jade.jpg`, `signal-tir-de-laser-de-jade.jpg` | Rayons orange et vert de la tireuse | Boss > Skills |
| `signal-pluie-de-lames.jpg` | Champs du Lamesprit | Mode défi |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Place des esprits | Aucune source ne la donne. Les schémas en supposent quatre en croix, et deux de part et d'autre du centre : cela laisse libres les abris décrits par le wiki | Une vidéo du combat |
| Perchoirs de la tireuse | Sept selon Hardstuck, sans leur place ; un seul dessiné, à titre d'exemple | Une vidéo |
| Plateformes | Reconnues sur les tuiles : la grande pour les lieutenants, la petite, au sud-ouest, pour Li. Déduit de la taille, de la tyrolienne et des coins nommés par le wiki | En jeu |
| Coins de Li | Le wiki dit « SO, SE, NE, NO » : lus ici comme sud, est, nord et ouest de la carte, ce qui colle avec « fond à gauche » et avec le sens des deux tours | En jeu |
| Sens du tour de Li en mode normal | Premier coin donné (fond à gauche), pas la suite | Une vidéo |
| Barres de défiance | Seule celle de la tireuse a une valeur (wiki). Selon le wiki, celle de l'Exécuteur est verrouillée au premier essai, puis ouverte à cause d'un bug : la briser l'étourdit et l'expose. Non mis dans la fiche | En jeu |
| Cible du Canon | Le joueur qui a ouvert l'instance : wiki seul | En jeu |
| Réduction du cercle vert | Aucune source ne chiffre l'effet de chaque joueur | Journal de combat |
| Incitation d'Ordre tonitruant en mode normal | Décrite par le skill, mise en doute par le wiki : non signalée dans le tableau du mode normal | En jeu |
| Bugs signalés par le wiki | Numéros gardés après la mort du Mech ; Mech encore actif après un essai raté ; joueurs figés si Li change de phase pendant l'Expulsion. Non repris, peut-être corrigés | En jeu |
| Marqueurs, meneurs et tableau « Laisser tirer / Briser la barre » | Propositions de la fiche, tirées des guides | Avis de l'escouade |
| `boss_ids` de `donnees.json` | 24485 (normal) et 24266 (mode défi) viennent de `SpeciesIDs.cs` d'Elite Insights ; dps.report est resté inaccessible (refus du réseau) | https://dps.report/docs/bossIds.txt |
| Ordre des attaques de Li | Les deux guides et le wiki datent surtout de 2022 | Journal de combat |
| Mode légendaire | Aucun trouvé sur le wiki | Interface des raids en jeu |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Numéros du Mech, mode normal | Deux (wiki, changement du 24 mai 2022) ; quatre (GuildJen, Hardstuck) | Deux, l'autre valeur citée |
| Vulnérabilité extrême de l'Uppercut, mode normal | Donnée (description du skill) ; absente à cause d'un bug (wiki) | Non affirmée |
| Aura destructrice, durée | 30 s (wiki) ; 20 s, 2 000 dégâts par seconde (Hardstuck) | « 20 à 30 s » |
| Seuil de l'égalisation | Au-delà de 20 charges (page du strike) ; à 21 (pages des effets) | « Au-delà de 20 » : c'est la même chose |
| Cible du tir vert | Au hasard (page du strike) ; le plus proche du perchoir (page du skill) | Cible non précisée |
| Cercle vert, mode normal | Chaque joueur réduit les dégâts (wiki) ; moins de trois, gros dégâts (Hardstuck) | Les deux : dégâts partagés, viser trois |
| Paume du paradis, mode normal | Trois joueurs et l'Exécuteur (wiki, Hardstuck) ; tous les joueurs (page du skill) | Trois et lui-même |
| Paume du paradis, mode défi | Vulnérabilité extrême (wiki) ; 25 % de dégâts infligés en moins (GuildJen) | Vulnérabilité extrême |
| Changement de cible de l'Exécuteur | Toutes les 30 s (wiki) ; après chaque tournoiement (Hardstuck, note du wiki) | Les deux, sans trancher |
| Lamesprit et Exécuteur trop proches | 90 % de dégâts en moins (page de l'effet) ; seulement vol de vie et conversion (page du strike) ; dégâts réduits (GuildJen) | Tout, avec « selon le wiki » |
| Premier lieutenant à tuer | Lamesprit (GuildJen, Hardstuck) ; Lamesprit ou ritualiste d'abord, selon le groupe (GuildJen) | Lamesprit, posé sur le ritualiste |
| Ritualiste | Immobile au centre (GuildJen) ; trois places (Hardstuck, wiki) | Trois places |
| Expulsion en phase 1 du mode défi | Oui (tableau du wiki) ; absente de la suite détaillée du wiki et de GuildJen | Tableau de la fiche muet sur ce point ; suite sans Expulsion |
| Ricochet du mode défi, tirs 2 et 3 | 4 s (wiki) ; 2,25 s d'activation (note du wiki) ; 5 s (Elite Insights) | « environ 4 s » |
| Pluie de lames | 7 s puis une zone toutes les 2 s (page du strike) ; une par seconde (page du skill) ; 8 s puis 2 s (Elite Insights) | « 7 à 8 s », sans rythme |
| Taille des attaques | Vague : 1 200 (Elite Insights), 300 (page du skill). Esprits de douleur : 380 (Elite Insights), 500 (page du skill) | Elite Insights |
| Éclats de magnétite en session rapide | 7 ou 14 (wiki, qui soupçonne un bug) ; 7 (wiki allemand) | 7 ou 14 |

## Vocabulaire non officiel

Noms officiels, lus dans les descriptions de skills et les succès de l'API : ministre Li, Exécuteur, Lamesprit, ritualiste, monteur de Mech, tireuse d'élite, Vulnérabilité extrême, Matrice d'égalisation.

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss ou groupe de boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| tyrolienne | câble qui mène à l'autre plateforme | Zip Line |
| éventail de lames | troisième coup du Lamesprit | Fan of Blades ; Flying Edge et Cutter Burst, non traduits, font partie de la même suite |
| Appel d'esprits | attaque du ritualiste | Summon Spirit |
| esprits de douleur | esprits qui projettent | Elite Spirit of Pain ; leur attaque s'appelle Expulsion volatile (officiel) |
| esprits de destruction | esprits qui attirent | Elite Spirit of Destruction ; attaque Volatile Burst, sans nom français trouvé |
| rafale de trois tirs | attaque de base de la tireuse | Three Round Burst |
| Inspiration létale | effet des deux lieutenants trop proches | Lethal Inspiration ; l'effet qui les lie s'appelle Stronger Together |
| Soins entravés | soins reçus réduits | Infirmity ; « Infirmité » est déjà le nom officiel de Crippled |
| Exposé | dégâts reçus augmentés | Exposed ; le succès 6550 traduit « Détection » |
| Grand coffre de raid | coffre du jour | Grand Raid Chest |
| Meneur, briseur de barre | joueur suivi par un lieutenant, joueur envoyé sur le toit | termes de la fiche |
| Perchoir | toit d'où tire la tireuse | « perch » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
