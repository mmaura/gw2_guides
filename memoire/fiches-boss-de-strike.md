# Modèle des fiches de strike

Modèle v1, 25 décembre 2026. Il ne décrit que ce qui diffère du [modèle des raids](fiches-boss-de-raid.md), pris comme base à la demande du responsable du projet : plan, page de statut, reformulation, images et relecture sont identiques.

Première fiche : [Col des Cimefroides](../fiches/strikes/epopee-du-givre/col-des-cimefroides/col-des-cimefroides.md), à relire par le responsable du projet.

## Principes

- **Une fiche par mission**, au nom français du strike (celui de sa carte), pas du boss : `fiches/strikes/<extension>/<strike>/<strike>.md`. Le boss est nommé dès la première ligne.
- **Dossiers d'extension** : `jeu-de-base`, `epopee-du-givre`, `end-of-dragons`, `secrets-of-the-obscure`, `visions-of-eternity`, comme les parties de la [page des raids](../fiches/raids/index.md).
- **Pas de page d'extension** : un strike n'a ni aile ni parcours commun. L'accès et ce qui précède le boss vont dans « Trash / préliminaires » ; la page des raids sert de sommaire.
- **Nom** : écrire « strike », et rappeler une fois que le jeu dit « combat de raid » depuis février 2026.

## Différences de plan

| Section | Changement |
|---|---|
| Fiche rapide | « Combat » remplace « Aile et position » ; ligne « Difficulté » facultative |
| Trash / préliminaires > Description | commence par l'entrée : extension exigée, portails, nom employé dans la recherche de groupe |
| Récompenses et succès | deux tableaux : à chaque victoire, une fois par semaine |

## Méthode constatée

- **Outils** : ajouter le strike à `STRIKES` et à `BOSS` dans l'extracteur, avec la catégorie de succès de l'API (celle de l'épisode), et son nom anglais à `INDICES` dans le générateur.
- **GuildJen** : un article par strike, `<nom-anglais>-raid-guide`, lu en entier.
- **Captures** : la page du strike en contient souvent de vraies. Le générateur, lui, cherche `File:<skill>.jpg` et peut prendre un homonyme (« Frostbite » a donné un scorpion) : contrôler chaque `capture-*`.
- **Fond des schémas** : sans carte sur le wiki, prendre les tuiles officielles (voir [pages d'aile](pages-d-aile.md)). La position de l'arène se calcule avec `CombatReplayMap` d'Elite Insights et les champs `map_rect` et `continent_rect` de `/v2/maps/<id>`.
- **Elite Insights** : `GW2EI.Library/GW2EI.Services/GW2EIEvtcParser/LogLogic/Raids/RaidEncounters/<extension>/…/Bosses/<Boss>.cs`. Dossiers trouvés : `IcebroodSaga/Grothmar` (IcebroodConstruct), `IcebroodSaga/Bjora` (SuperKodanBrothers pour la Voix et la Griffe, FraenirOfJormag), `EndOfDragons`, `SotO`. Les noms de classes sont dans `ParsedData/LogData.cs`.
- **Arène du Sanctuaire** (Voix et Griffe, Fraenir) : visible sur les tuiles de l'étage 62, pas sur l'étage 1. Prendre l'étage donné par `default_floor` de `/v2/maps/<id>` (60 pour Fraenir). Extrait prêt dans les `captures` de Voix et Griffe des déchus.
- **Succès** : ceux d'un strike peuvent être répartis sur plusieurs catégories (Voix et Griffe : 241, 246 et 298). Partir de la liste « Related achievements » du wiki. Le générateur n'en lit qu'une et peut ajouter des succès étrangers au combat.
- **Coffres selon la durée** (moins de 3 ou 5 minutes) : le wiki anglais les range dans les récompenses d'avant le 3 février 2026. À revoir pour le Col des Cimefroides.
- **Hardstuck** : `hardstuck.gg/gw2/guides/strikes/<nom-anglais-complet>/`.
- **Wiki allemand** : il donne parfois des durées absentes ailleurs. Ses « Radius » semblent être des diamètres (le double du wiki anglais).
- **Coffre hebdomadaire** : bloc « once per week » de la page du strike. Chercher les noms français par numéro d'objet dans `/v2/items` : le glossaire ne connaît pas ces objets.
- **Points de maîtrise** : tous les strikes n'en donnent pas. Se fier au champ `rewards` (type `Mastery`) de `/v2/achievements`. Constat du 25 décembre 2026 : aucun pour le Col des Cimefroides (succès 4979, 4928, 4919, 5872) ; un succès concerné pour le Murmure de Jormag (5118, « Murmure de Jormag légendaire ») et la Guerre froide (5247, « Moral à zéro »), pour l'Observatoire cosmique (7163), le Temple de Febe (7116) et les quatre strikes d'End of Dragons (6084, 6243, 6354, 6513). Liste tirée du texte des conditions, peut-être incomplète : vérifier à chaque fiche.
- **Session rapide** : liste des strikes concernés sur la page `Raid` du wiki, partie « Quickplay mode ».
- **Session rapide, constat du 25 décembre 2026** : Fraenir de Jormag n'est pas dans la liste du wiki ; le Désosseur y est, avec des récompenses à part.
- **Succès communs au Sanctuaire du Corbeau** : « (Bonus) Contre-attaque : Sanctuaire du Corbeau » (5942) est dans le tableau et le `donnees.json` de Voix et Griffe des déchus. Les autres fiches de la salle le citent sous leur tableau, car un succès n'est que dans un seul fichier.
- **Essences** : coffres de résilience et Psyché brisée (Voix et Griffe) demandent la maîtrise Essence de vigilance ; coffres de vigilance et Terreur nocturne (Fraenir) demandent Essence de bravoure. Au Murmure de Jormag, le pylône et les coffres changent selon la semaine. Noms français dans `/v2/masteries`.
- **Sentinelle couvegivre** : deux boss distincts, 22154 au Col des Cimefroides et 22436 chez le Fraenir, avec le même modèle et la même image sur le wiki.
- **Désosseur** : aucun point de maîtrise (5040, 5094, 5095, 5099). Ses coffres de bravoure et la Nova spirituelle demandent Essence de résilience. Arène à l'étage 61, torches visibles sur les tuiles. Dans son `.cs`, Elite Insights donne la forme et la durée des attaques : le lire avant de dessiner les signaux.
- **Succès pris par erreur** : pour le Désosseur, le générateur a gardé quatre succès du monde ouvert (« désosseur » de la Forêt aberrante) et manqué les trois de la catégorie 246.
- **Récupérateur d'icônes** : redemander une icône existante peut réécrire son fichier et sa date. Vérifier `git status` et ne garder que les ajouts.
- **Murmure de Jormag** : un point de maîtrise confirmé (5118, région Tundra). Le bonus « Contre-attaque » est à part, en catégorie 303 : chercher ces bonus dans les catégories « Return to… ». Le succès 5136 appartient à l'histoire. Arène à l'étage -41, petite mais visible sur les tuiles.
- **`boss_ids` sans dps.report** : `GW2EIEvtcParser/ParserHelpers/IDs/SpeciesIDs.cs` d'Elite Insights, sur raw.githubusercontent.com. Le mode `--essai` du générateur annonce toujours 0 succès et 0 image : il ne les télécharge pas.
- **Forge de l'acier** : quatre défis à cocher, trouvés dans les succès de l'API et sur la page du strike. Chercher « Challenge Mode » sur cette page avant de croire la page des raids. Aucun point de maîtrise dans les catégories 251 et 301. Carte 1362 absente de l'étage 58 dans l'API ; `File:Forging Steel map.jpg` du wiki la donne en entier, à un pixel par unité de continent.
- **Strike sans guide GuildJen** : déclarer dans `STRIKES` son article sur les succès de l'épisode. Le nom de la carte peut finir par « (publique) » : le générateur retire maintenant cette précision.
- **Guerre froide** : un point de maîtrise confirmé (5247, un seul selon l'API ; GuildJen en annonce deux). Bonus « Contre-attaque » en catégorie 305, à ajouter à la main. Arène à l'étage -43, région 1, bien visible sur les tuiles ; `CombatReplayMap` y est faux, prendre le centre du secteur dans l'API.
- **Images homonymes** : le portrait choisi par le générateur peut montrer le boss sous sa forme d'histoire (Varinia avant sa corruption) : regarder les `gallery` de sa page.
- **End of Dragons** : ses quatre strikes et la Cour du vieux Lion partagent la catégorie de succès 333. Guide GuildJen unique pour les deux modes. Cachette des Étherlames : un point de maîtrise confirmé (6354) ; arène à l'étage 72, région 37, visible sur les tuiles, `CombatReplayMap` à peine décalé.
- **Mode défi** : mettre deux colonnes dans la fiche rapide (normal, défi), puis un tableau comparatif dans « Mode défi ». Elite Insights donne tailles, durées et pourcentages des deux modes. Un succès « … légendaire » désigne ici le mode défi.
- **Malles d'End of Dragons** : celles de Mai Trin ont deux numéros, avant et depuis la fusion avec les raids. Le vérifier pour les suivantes, et mettre les deux dans `killproof_items`.
- **Décharge de Xunlai Jade** : un point de maîtrise confirmé (6084) ; cinq succès, tous pris par le générateur. Trois zones à l'étage 70, visibles sur les tuiles ; `CombatReplayMap` est juste. La page du strike sur le wiki porte presque tout, avec PV et barres des deux modes ; celle du boss presque rien. Le bloc du mode défi est dans la page du strike, même si l'extrait annonce « pas de section dédiée ».
- **Captures du wiki** : elles peuvent montrer des noms de joueurs (Antipathie, Prisme du sanctuaire) : les recadrer.
- **Belvédère de Kaineng** : un point de maîtrise confirmé (6243) ; cinq succès, tous pris par le générateur. Noms français des lieutenants dans les descriptions de leurs skills (`/v2/skills`, `lang=fr`), car les PNJ ne sont pas dans l'API. Portraits : prendre la version de combat, pas « (disguised) » ; celle de la tireuse est `The Sniper (Purist).jpg`.
- **Arène de biais sur la carte** : son script de schémas tourne les tuiles (étage 73) pour travailler en rectangles droits, en unités du jeu ; réutilisable (`Plan`, `cone`, `polygone`).
- **« Infirmity » et « Infirmité »** : l'effet Infirmity (soins réduits) n'est pas Infirmité, nom officiel de Crippled. Écrire « Soins entravés\* ».
- **Temple des moissons** : un point de maîtrise confirmé (6513) ; cinq succès, tous pris par le générateur. Arène à l'étage 71, centre exact dans Elite Insights (`ArenaCenter`), dont les noms des PNJ (`HTGreen…`) donnent aussi les points cardinaux des cercles verts. Hardstuck a un guide à part pour le mode défi (`<nom>-cm/`), très détaillé ; ses images sont refusées par le réseau.
- **Page de strike sans section au nom du boss** : mettre `"Walkthrough"` comme titre de section dans `BOSS`, l'extracteur garde alors tout le déroulé. Il lit aussi, depuis le 26 décembre 2026, le tableau de PV placé sur la page du strike.
- **Noms de boss absents de l'API sous leur nom anglais** : chercher aussi dans les succès de l'histoire et les objets (« Vide draconique » vient du succès 6184).
- **Secrets of the Obscure** : l'Observatoire cosmique et le Temple de Febe partagent la catégorie de succès 362 et l'entrée à la Salle de la galanterie (Tour du sorcier). Le succès 9704 (« Finisseur… », deux combats) y est commun : le citer sous le tableau, hors du `donnees.json`.
- **Observatoire cosmique** : un point de maîtrise confirmé (7163) ; quatre succès, tous pris par le générateur. Elite Insights range l'extension dans `SotO/Bosses/<Mission>.cs`, sans sous-dossier. `File:Cosmic Observatory map.jpg` du wiki est la carte entière (512 px, 24 unités par pixel), et `CombatReplayMap` y est juste. Son script (`Arene`, cônes, moitié d'arène) convient à toute arène ronde.
- **Mode légendaire** (Temple de Febe) : une troisième colonne dans la fiche rapide, puis une partie `### Mode légendaire` sous « Différences avec le mode normal », avec les seuls écarts par rapport au mode défi. Dans `donnees.json`, il compte dans `cm`. Son succès (7873, « Conquérant légendaire de… ») ne se confond pas avec « … légendaire », qui désigne le mode défi.
- **Temple de Febe** : un point de maîtrise confirmé (7116) ; cinq succès, tous pris par le générateur. Le wiki a une animation par attaque (`Crushing regret.gif`…) : en tirer une image donne de vraies captures, absentes de la liste de l'extrait. `CombatReplayMap` est juste.
- **Snow Crows** a aussi des guides de combat : `snowcrows.com/guides/raids/<extension>/<strike>` et parfois une page `…-extra-detail`.
- **Visions of Eternity** : portail des raids de l'Aérodrome de l'Arche du Lion, monnaie Cristal de Gaets (numéro 77 dans `/v2/currencies`), Elite Insights dans `VisionsOfEternity/Bosses/<Mission>.cs`. Chaque combat a sa propre catégorie de succès (480 pour la Clairière du Gardien). Snow Crows a un guide du Cœur de l'éternité : `snowcrows.com/guides/raids/nexus-of-eternity`.
- **Clairière du Gardien** : aucun point de maîtrise (9202, 9214, 9218, 9227) ; quatre succès, tous pris par le générateur. Arène à l'étage 1, région 58, visible sur les tuiles mais petite ; `CombatReplayMap` est juste. Noms français aussi dans les succès de l'histoire (« Bourreau des vagues », 9075). Son script (`Plage`) tourne les tuiles et découpe l'arène en couloirs.
- **Cœur de l'éternité** : aucun point de maîtrise (9387, 9398, 9414, 9472, catégorie 488) ; un cinquième succès, 9478 (mode légendaire), n'est que sur le wiki. Tuiles absentes à l'étage -60 ; `File:The Mists (area) map.jpg` du wiki montre la plateforme, à 24 unités par pixel, centre au pixel (337, 326). Son script (`Arene`, `bande`, `vert`) convient à toute arène ronde.
- **Noms français de skills de boss** : essayer tous les numéros de la page du wiki dans `/v2/skills` ; souvent, seul celui de la convergence ou de l'histoire y est.
- **Cour du vieux Lion** : aucun point de maîtrise (6778, 6788, 6797, 6798, 6804, catégorie 333) ; le générateur a manqué trois succès sur cinq, dont le texte cite « le Triumvirat » et non la mission. Arène à l'étage 75, région 4, visible sur les tuiles ; `CombatReplayMap` est juste. Elite Insights le range dans `EndOfDragons/Bosses/OldLionsCourt.cs`. Son script (`zone`) colore toute zone définie par une règle, avec son inverse.
- **Noms français des boss** : les descriptions de `/v2/skills` les donnent aussi (« Le prototype Vermillon… »), ainsi que ceux de leurs effets.
- **Repaire secret des Bonshommes de neige** : aucun point de maîtrise (4488, 4489, 4491, 4492, catégorie 150, « Le merveilleux atelier du fabricant de jouets Tixx ») ; quatre succès, tous pris par le générateur. Coffre quotidien et non hebdomadaire. Elite Insights le range dans `Festival/Bosses/Freezie.cs`, sans `CombatReplayMap` valable ; tuiles incomplètes à l'étage -39, prendre `File:Secret Lair of the Snowmen map.jpg` du wiki (24 unités par pixel).
- **Ennemis absents de l'API** : le wiki français donne souvent leur nom ; les signaler dans le vocabulaire de `statut.md`.
