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
- **Elite Insights** : `LogLogic/Raids/RaidEncounters/<extension>/…/Bosses/<Boss>.cs`.
- **Wiki allemand** : il donne parfois des durées absentes ailleurs. Ses « Radius » semblent être des diamètres (le double du wiki anglais).
- **Coffre hebdomadaire** : bloc « once per week » de la page du strike. Chercher les noms français par numéro d'objet dans `/v2/items` : le glossaire ne connaît pas ces objets.
- **Points de maîtrise** : tous les strikes n'en donnent pas. Se fier au champ `rewards` (type `Mastery`) de `/v2/achievements`. Constat du 25 décembre 2026 : aucun pour le Col des Cimefroides (succès 4979, 4928, 4919, 5872) ; un succès concerné pour le Murmure de Jormag (5118, « Murmure de Jormag légendaire ») et la Guerre froide (5247, « Moral à zéro »), pour l'Observatoire cosmique (7163), le Temple de Febe (7116) et les quatre strikes d'End of Dragons (6084, 6243, 6354, 6513). Liste tirée du texte des conditions, peut-être incomplète : vérifier à chaque fiche.
- **Session rapide** : liste des strikes concernés sur la page `Raid` du wiki, partie « Quickplay mode ».
