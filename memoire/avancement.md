# Avancement

Mis à jour le 24 décembre 2026.

## Fait

- Outil 1 : extracteur wiki et GuildJen (24 rencontres, ailes 1 à 8).
- Outil 2 : récupérateur d'icônes. Avantages, altérations, professions et spécialisations d'élite déjà téléchargés.
- Outil 3 : glossaire français-anglais.
- Outil 4 : générateur de fiche, qui crée aussi la page de statut. Essayé sur les 24 rencontres ; il a servi de point de départ à la fiche de Gorseval.
- Outil 5 : vérificateur de fiche (marques, liens et images, plan du modèle, crédit, vocabulaire, nombres, page de statut). Sans erreur ni alerte sur la fiche de référence.
- Première fiche : [Gardien de la Vallée](../fiches/raids/aile1/gardien-de-la-vallee/gardien-de-la-vallee.md), aile 1, relue et corrigée. Elle sert de référence.
- Deuxième fiche : [Gorseval le Disparate](../fiches/raids/aile1/gorseval-le-disparate/gorseval-le-disparate.md), aile 1, rédigée, en relecture.
- Troisième fiche : [Sabetha la saboteuse](../fiches/raids/aile1/sabetha-la-saboteuse/sabetha-la-saboteuse.md), aile 1, rédigée, en relecture. L'aile 1 est complète.
- Page de présentation de l'aile 1 : [index.md](../fiches/raids/aile1/index.md), avec le plan du parcours. Images et script dans `aile1/images/` et `aile1/schemas-source/`.
- Aile 2 (23 décembre 2026) : fiches de [Paressor](../fiches/raids/aile2/paressor/paressor.md), du [Trio de bandits](../fiches/raids/aile2/trio-de-bandits/trio-de-bandits.md) et de [Matthias Gabrel](../fiches/raids/aile2/matthias-gabrel/matthias-gabrel.md), rédigées, en relecture, et [page de l'aile](../fiches/raids/aile2/index.md).
- Aile 3 (23 décembre 2026) : fiches du [Titan du fort](../fiches/raids/aile3/titan-du-fort/titan-du-fort.md) (avec l'escorte de Glenna) et de [Xera](../fiches/raids/aile3/xera/xera.md) (avec le Château corrompu), rédigées, en relecture, et [page de l'aile](../fiches/raids/aile3/index.md).
- Ailes 1 à 3 contrôlées (23 décembre 2026) : aucune rencontre ne manque, six succès « Mentor de raid » ajoutés ou renommés.
- Aile 4 (23 décembre 2026) : fiches de Cairn, du Surveillant mursaat, de Samarog et de Deimos, relues une fois, et [page de l'aile](../fiches/raids/aile4/index.md).
- Aile 5 (23 décembre 2026) : fiches de l'Horreur sans âme, des Statues de Grenth (avec la Rivière des âmes) et de Dhuum, relues une fois, et [page de l'aile](../fiches/raids/aile5/index.md).
- Aile 6 (23 décembre 2026) : fiches de l'Amalgame conjuré, des Jumeaux Largos et de Qadim, relues une fois, et [page de l'aile](../fiches/raids/aile6/index.md).
- Aile 7 (23 décembre 2026) : fiches de la cardinale Adina (avec la porte), du cardinal Sabir et de Qadim l'Inégalé, relues une fois, et [page de l'aile](../fiches/raids/aile7/index.md).
- Aile 8 (23 décembre 2026) : fiches de Greer, de Decima et d'Ura (avec le mode légendaire), relues une fois, et [page de l'aile](../fiches/raids/aile8/index.md). Les huit ailes sont rédigées.
- [Page des raids](../fiches/raids/index.md) (23 décembre 2026) : raids, strikes et convergences séparés.
- Fiches de raid rangées par aile : `fiches/raids/aileN/<boss>/` (22 décembre 2026). Outils 4 et 5 adaptés.
- Onze captures manquantes de l'aile 1 remplacées par des schémas `signal-*.jpg` (23 décembre 2026).
- Fractales CM (24 décembre 2026) : outils 1, 4 et 5 adaptés, [modèle](fiches-boss-de-fractale.md), [page d'accueil](../fiches/fractales/index.md) et [page des instabilités](../fiches/fractales/instabilites.md). Aucune fiche rédigée.
- Projet réuni dans ce dépôt, qui est désormais le lieu de travail.

## À faire, dans l'ordre

1. « Mentor de raid » : l'API laisse un blanc dans le texte, mais son palier (`tiers[].count`) et le wiki donnent 1000 joueurs. Remplacer « Aider des joueurs » par « Aider 1k joueurs » dans les fiches des ailes 1 à 7, d'un seul coup. L'aile 8 est déjà à jour.
2. Outil 6 : générateur de schémas. Y inclure les signaux d'attaque (`signal()` et `joueur()`, copiés dans deux scripts). Base conseillée : `aile2/schemas-source/commun.py`, module commun aux scripts des ailes 2 et 3. Il resterait à le déplacer dans `outils/` et à y raccorder l'aile 1, dont les scripts ont chacun leur copie. Celles de Gorseval et de Sabetha dessinent sur la carte vue de dessus, avec un repère simple (centre en 0, bord au rayon 1) et des panneaux côte à côte.
3. Outil 7 : extracteur de journaux dps.report. Il servirait notamment à trancher la durée de Tempête magique (voir plus bas).

4. Fiches des strikes : aucune n'est commencée. La liste, avec les noms français, est dans la [page des raids](../fiches/raids/index.md).
5. Fractales CM : 11 fiches et 7 pages de fractale. Commencer par MAMA, la faire relire, puis suivre l'ordre Cauchemars, Observatoire détruit, Pic de Sunqua, Ressac silencieux, Tour solitaire, Deuil du foyer, Trône solitaire.
6. Convergences : contenu à ajouter plus tard (voir « Page des raids »).

Ensuite : publication statique avec GitHub Pages. Le générateur de site n'est pas choisi. Il devra garder les liens relatifs vers `icones/` et accepter le format d'image retenu (voir ci-dessous).

## Page des raids (`fiches/raids/index.md`)

- Raids, strikes et convergences restent séparés, à la demande du responsable du projet, même si le jeu a fusionné strikes et raids le 3 février 2026.
- Guardian's Glade et Nexus of Eternity sont rangés avec les strikes, parce qu'ils ne font partie d'aucune aile.
- La section des convergences est un emplacement réservé. À y mettre : Nayos extérieur (Outer Nayos), mont Balrior, Cœur de l'éternité (Nexus of Eternity).
- `fiches/raids/index.json` existe déjà (nom, description, bannière vide) : ne pas l'écraser.

## Déjà tranché, ne pas redemander

- Mention ArenaNet de [COPYRIGHT.md](../COPYRIGHT.md) : validée par le responsable du projet le 23 décembre 2026.

## Question ouverte sur le format des images

Balises `<img>` ou Markdown : le responsable du projet tranchera une fois le moteur de restitution choisi. En attendant, on garde `<img>`, car le Markdown simple ne règle pas la taille (certaines icônes font 128 px et s'affichent à 24 ou 32 px). Options :

- garder `<img>` ;
- `![alt](chemin)`, en réduisant les fichiers d'images à la taille voulue ;
- `![alt|24](chemin)`, syntaxe d'Obsidian, dont la taille est ignorée sur GitHub ;
- une syntaxe de taille propre au moteur choisi, s'il en a une.

Un changement touche le générateur de fiche, le récupérateur d'icônes et les fiches déjà rédigées. Vérifier aussi que le vérificateur de fiche lit le nouveau format.

## Questions ouvertes sur les fractales CM

- PV en CM : connus pour Kanaxai seulement. L'outil 7 (journaux dps.report) aiderait pour les dix autres boss.
- Noms français à lire en jeu : Siax the Corrupted, The Eternal Tyrant (traduits par nous), titres complets d'Ensolyss et d'Ai.

## Questions ouvertes sur le Gardien de la Vallée

- Trois captures en jeu souhaitées, remplacées pour l'instant par des schémas : `images/signal-*.jpg`.
- Durée maximale de Tempête magique : 20 ou 30 s selon la page du wiki. Pour trancher, il faut un combat où la barre de défiance n'est pas brisée. En attendant, la fiche donne les deux valeurs.
- Nombre de DPS condi : la fiche dit « 1 ou 2 », les guides en conseillent 2 ou 3. À confirmer par le responsable du projet.
- Le reste est dans la [page de statut](../fiches/raids/aile1/gardien-de-la-vallee/statut.md).

## Questions ouvertes sur Gorseval

- Quatre captures en jeu souhaitées, remplacées pour l'instant par des schémas : `images/signal-*.jpg`.
- Ordre des motifs de Saccage effroyable : une seule source, de 2023. À confirmer en jeu.
- Le reste est dans la [page de statut](../fiches/raids/aile1/gorseval-le-disparate/statut.md).

## Questions ouvertes sur Sabetha

- Quatre captures en jeu souhaitées, remplacées pour l'instant par des schémas : `images/signal-*.jpg`.
- Noms français des bandits (wiki français seulement) et de Sapper Bomb, Shell-Shocked et Target! (aucun trouvé) : à lire en jeu.
- Le reste est dans la [page de statut](../fiches/raids/aile1/sabetha-la-saboteuse/statut.md).
- Piste pour `signal-tempete-de-flammes.jpg` : l'article officiel [Encounter Design](https://www.guildwars2.com/en/news/encounter-design-killing-players-in-fun-and-interesting-ways/) montre le mur de flammes en jeu.
- Vidéos officielles pas encore fouillées en détail pour les captures de toute l'aile 1 : [Raids in Guild Wars 2: Heart of Thorns](https://www.youtube.com/watch?v=gaJqeFrM2bM) et [Guild Chat, épisode 23](https://www.youtube.com/watch?v=J6ejp1Vvoy0).

## Questions ouvertes sur l'aile 2

- Quatorze captures en jeu souhaitées, remplacées pour l'instant par des schémas `images/signal-*.jpg` : 4 pour Paressor, 4 pour le trio, 6 pour Matthias. Wikis (en, fr, de, es) et vidéos officielles déjà fouillés le 23 décembre 2026 : ne pas recommencer, il faut une vidéo de raid.
- Images tirées des vidéos officielles d'ArenaNet (Matthias, Paressor) : vérifier les conditions d'utilisation avant la publication.
- PV de Berg, Zane et Narella : une seule source, Snow Crows en 2023. Un journal dps.report trancherait.
- Plan du camp du trio (`File:Trio.jpg`) : annoté par un contributeur du wiki, mais classé là-bas parmi les images d'ArenaNet. À confirmer avant la publication, ou à refaire depuis une capture de la carte.
- Le reste est dans les pages de statut : [Paressor](../fiches/raids/aile2/paressor/statut.md), [trio](../fiches/raids/aile2/trio-de-bandits/statut.md), [Matthias](../fiches/raids/aile2/matthias-gabrel/statut.md).

## Questions ouvertes sur l'aile 3

- Sept captures en jeu souhaitées, remplacées pour l'instant par des schémas `images/signal-*.jpg` : 3 pour le Titan, 4 pour Xera. Wikis (en, fr, de, es) et vidéos officielles déjà fouillés le 23 décembre 2026 : ne pas recommencer, il faut une vidéo de raid.
- Images tirées des vidéos officielles d'ArenaNet (Titan, Xera) : vérifier les conditions d'utilisation avant la publication, comme pour l'aile 2.
- Fontaines du Château corrompu : Magie oubliée ou Eaux du Taillis abandonné selon les sources. À essayer en jeu.
- Trajets de l'escorte et du château : placés d'après les plans des guides, à comparer en jeu.
- Le reste est dans les pages de statut : [Titan du fort](../fiches/raids/aile3/titan-du-fort/statut.md), [Xera](../fiches/raids/aile3/xera/statut.md).

## Questions ouvertes sur l'aile 4

- Dix-neuf schémas `signal-*` à remplacer par des captures : 5 pour Cairn, 4 pour le Surveillant, 5 pour Samarog, 5 pour Deimos. Vidéos officielles et wikis allemand et espagnol pas fouillés, à notre connaissance.
- Noms officiels non trouvés : lances d'agression et de révulsion, Signe contre nature, Compte à rebours, royaume démoniaque.
- Lances de Samarog en mode défi : la source ne donne aucune orientation. À noter en jeu.
- Pointes du Surveillant : toutes les 10 s (wiki, retenu) ou 15 s (GuildJen).
- Porteur de mains de Deimos : aucun build récent trouvé, le Héraut est une proposition.
- Le reste est dans les pages de statut.

## Questions ouvertes sur l'aile 5

- Dix-sept schémas `signal-*` à remplacer par des captures : 6 pour l'Horreur, 5 pour les statues, 6 pour Dhuum.
- Noms à lire en jeu : « Mentor de raid » de l'Horreur et de Dhuum, « Dhuum's Enforcer ».
- Nécrose : 40 ou 10 % par charge selon les sources.
- Introuvables : PV des yeux, barre de défiance du Mangeur d'âmes.
- « Vite fait, bien fait » : la limite de 16 min 30 s vient du wiki seul.
- Marqueurs des Faucheurs et sous-groupes : proposés par nous, à essayer en raid.

## Questions ouvertes sur l'aile 6

- Quinze schémas `signal-*` à remplacer par des captures : 4 pour l'Amalgame, 6 pour les jumeaux, 5 pour Qadim.
- Noms officiels non trouvés : Mur de ferraille, Protection conjurée, Sceptres conjurés, miniatures géantes, ennemis de la lampe de Qadim.
- PV des bras de l'Amalgame introuvables : le DPS minimal de 76k ne les compte pas.
- Barres de défiance inconnues : jumeaux, Qadim, Destructeur, Patriarche.
- Phase 5 de Qadim : wiki et Snow Crows en désaccord. Le schéma suit le wiki pour le kiter et Snow Crows pour les Vouivres.
- Sous-groupes conseillés : proposés par nous, à essayer en raid.

## Questions ouvertes sur l'aile 7

- Dix-huit schémas `signal-*` à remplacer par des captures : 5 pour Adina, 6 pour Sabir, 7 pour Qadim l'Inégalé.
- Noms officiels non trouvés : Décharge, Bouclier ionique, Follet paralysant, Mains d'érosion et d'éruption.
- Barres de défiance de Sabir en mode défi et de Qadim l'Inégalé : valeurs inconnues.

## Questions ouvertes sur l'aile 8

- Vingt et un schémas `signal-*` à remplacer par des captures : 8 pour Greer, 7 pour Decima, 6 pour Ura.
- « Vite fait, bien fait : Mont Balrior » : limite de temps introuvable.
- Noms officiels non trouvés : Empowering Beast, Proto-Greerling, Dispel, Deterrence, Godsquall Decima.
- Ura : le geyser de rejeton de Titan apparaît-il quand sa barre est brisée pendant le bond ? Sources en désaccord, à voir en jeu.
- Sous-groupes et marqueurs : proposés par nous, à essayer en raid.
- Le reste est dans les pages de statut.
