# Avancement

Mis à jour le 25 décembre 2026.

## Fait

- Raids : les huit ailes et la [page des raids](../fiches/raids/index.md) sont rédigées, en relecture. Détail et questions ouvertes : [questions-raids.md](questions-raids.md).
- Outils 1 à 5 : extracteur, icônes, glossaire, générateur, vérificateur. Outil 8 : [lecteur de source](../outils/lecteur-source/LISEZMOI.md). Outil 9 : [vérificateur des données](../outils/verificateur-donnees/LISEZMOI.md).
- Données pour le site (25 décembre 2026) : un `donnees.json` à côté de chaque fiche de boss et de chaque page d'aile ou de fractale ([format](donnees-du-site.md)). Quatre `id` ne sont pas dans l'API : les « Mentor de raid » de Paressor, de Dhuum, de l'Horreur sans âme et de Sabir (source : wiki et gw2treasures).
- Fractales CM (24 décembre 2026) : outils 1, 4 et 5 adaptés, [modèle](fiches-boss-de-fractale.md), [page d'accueil](../fiches/fractales/index.md) et [page des instabilités](../fiches/fractales/instabilites.md). Fiche de [MAMA](../fiches/fractales/cauchemars/mama/mama.md) rédigée et relue : elle sert de référence. Fiches de [Siax](../fiches/fractales/cauchemars/siax-le-corrompu/siax-le-corrompu.md) et d'[Ensolyss](../fiches/fractales/cauchemars/ensolyss/ensolyss.md) et [page de la fractale des Cauchemars](../fiches/fractales/cauchemars/index.md) rédigées, à relire par le responsable du projet. Fiches de [Skorvald](../fiches/fractales/observatoire-detruit/skorvald-le-brise/skorvald-le-brise.md), d'[Artsariiv](../fiches/fractales/observatoire-detruit/artsariiv/artsariiv.md) et d'[Arkk](../fiches/fractales/observatoire-detruit/arkk/arkk.md) et [page de la fractale de l'Observatoire détruit](../fiches/fractales/observatoire-detruit/index.md) rédigées, à relire aussi. Fiche d'[Ai](../fiches/fractales/pic-de-sunqua/ai/ai.md) et [page de la fractale du Pic de Sunqua](../fiches/fractales/pic-de-sunqua/index.md) rédigées, à relire aussi. Fiche de [Kanaxai](../fiches/fractales/ressac-silencieux/kanaxai/kanaxai.md) et [page de la fractale du Ressac silencieux](../fiches/fractales/ressac-silencieux/index.md) rédigées, à relire aussi. Fiche d'[Eparch](../fiches/fractales/tour-solitaire/eparch/eparch.md) et [page de la fractale de la Tour solitaire](../fiches/fractales/tour-solitaire/index.md) rédigées, à relire aussi. Fiche de l'[Ombre murmurante](../fiches/fractales/deuil-du-foyer/ombre-murmurante/ombre-murmurante.md) et [page de la fractale du Deuil du foyer](../fiches/fractales/deuil-du-foyer/index.md) rédigées, à relire aussi. Fiche du [Tyran éternel](../fiches/fractales/trone-solitaire/tyran-eternel/tyran-eternel.md) et [page de la fractale du Trône solitaire](../fiches/fractales/trone-solitaire/index.md) rédigées, à relire aussi : le mode défi y reste mal connu, faute de sources.
- Strikes (25 décembre 2026) : outils 1, 4 et 5 adaptés, [modèle](fiches-boss-de-strike.md) tiré de celui des raids. Fiche du [Col des Cimefroides](../fiches/strikes/epopee-du-givre/col-des-cimefroides/col-des-cimefroides.md) rédigée, à relire par le responsable du projet avant de servir de référence. Fiche [Voix et Griffe des déchus](../fiches/strikes/epopee-du-givre/voix-et-griffe-des-dechus/voix-et-griffe-des-dechus.md) rédigée, à relire aussi. Fiche [Fraenir de Jormag](../fiches/strikes/epopee-du-givre/fraenir-de-jormag/fraenir-de-jormag.md) rédigée, à relire aussi. Fiche [Désosseur](../fiches/strikes/epopee-du-givre/desosseur/desosseur.md) rédigée, à relire aussi. Fiche [Murmure de Jormag](../fiches/strikes/epopee-du-givre/murmure-de-jormag/murmure-de-jormag.md) rédigée, à relire aussi. Fiche [Forge de l'acier](../fiches/strikes/epopee-du-givre/forge-de-l-acier/forge-de-l-acier.md) rédigée, à relire aussi : elle repose surtout sur le wiki, faute de guide. Fiche [Guerre froide](../fiches/strikes/epopee-du-givre/guerre-froide/guerre-froide.md) rédigée, à relire aussi : les sept strikes de L'Épopée du givre sont faits. Fiche [Cachette des Étherlames](../fiches/strikes/end-of-dragons/cachette-des-etherlames/cachette-des-etherlames.md) rédigée, à relire aussi : premier strike d'End of Dragons, et premier avec un mode défi complet.

## À faire, dans l'ordre

**Prochaine tâche : à choisir dans la liste ci-dessous.** Les sept fractales CM ont leur page et leurs fiches, à relire par le responsable du projet. La fiche du Tyran éternel utilise le guide Hardstuck du mode normal depuis le 25 décembre 2026.

Consommation, au même barème (entrée 1, cache écrit 2, cache relu 0,1, sortie 5) : Siax 701k, Ensolyss 706k. Les règles écrites le 24 décembre 2026 n'ont donc rien fait gagner : 19 commandes ont dépassé 6 000 caractères et deux fiches d'exemple ont été lues. À remesurer : la fiche de Skorvald a été faite avec une seule fiche d'exemple, mais sa consommation n'a pas été relevée.

Le reste :

1. Outil 6 : générateur de schémas. Y inclure les signaux d'attaque (`signal()` et `joueur()`, copiés dans deux scripts). Base conseillée : `aile2/schemas-source/commun.py`, module commun aux scripts des ailes 2 et 3. Il resterait à le déplacer dans `outils/` et à y raccorder l'aile 1, dont les scripts ont chacun leur copie. Celles de Gorseval et de Sabetha dessinent sur la carte vue de dessus, avec un repère simple (centre en 0, bord au rayon 1) et des panneaux côte à côte.
2. Outil 7 : extracteur de journaux dps.report. Il servirait notamment à trancher la durée de Tempête magique (voir [questions-raids.md](questions-raids.md)).
3. Fiches des strikes : huit sur dix-sept sont rédigées. Prochain strike : Décharge de Xunlai Jade (End of Dragons). La liste, avec les noms français, est dans la [page des raids](../fiches/raids/index.md).
4. Fractales CM : compléter la fiche du Tyran éternel dès qu'un guide du mode défi existe (Hardstuck, GuildJen, wiki).
5. Convergences : contenu à ajouter plus tard (voir « Page des raids » dans [questions-raids.md](questions-raids.md)).

## Déjà tranché, ne pas redemander

- Publication (25 décembre 2026) : pas de GitHub Pages pour ce dépôt. Il sert de source de données au site [gw2_guide_www](https://github.com/mmaura/gw2_guide_www), généré avec Astro, qui lit les fiches sur la branche `main`. Tout changement d'arborescence ou de format l'affecte : garder les liens relatifs vers `icones/`.
- Mention ArenaNet de [COPYRIGHT.md](../COPYRIGHT.md) : validée par le responsable du projet le 23 décembre 2026.
- « Mentor de raid » : texte choisi par le responsable du projet le 25 décembre 2026, le même pour tous les boss : « Atteindre 1000 points d'assistance en battant le boss avec des joueurs qui ne l'ont jamais vaincu, ou pas encore cette semaine (moins de points). » « Points d'assistance » est de nous : le jeu écrit « Aider 1000 nouveaux joueurs » (nombre absent du texte de l'API, donné par `tiers[].count` et le wiki), mais sa description compte aussi, pour moins, ceux qui n'ont pas vaincu le boss cette semaine. Gain par joueur inconnu.

## Question ouverte sur le format des images

Balises `<img>` ou Markdown : au responsable du projet de trancher. Le moteur du site est maintenant choisi (Astro), et le site prévoit de lire les `<img>` et de garder leur largeur. En attendant, on garde `<img>`, car le Markdown simple ne règle pas la taille (certaines icônes font 128 px et s'affichent à 24 ou 32 px). Options :

- garder `<img>` ;
- `![alt](chemin)`, en réduisant les fichiers d'images à la taille voulue ;
- `![alt|24](chemin)`, syntaxe d'Obsidian, dont la taille est ignorée sur GitHub ;
- une syntaxe de taille propre au moteur choisi, s'il en a une.

Un changement touche le générateur de fiche, le récupérateur d'icônes et les fiches déjà rédigées. Vérifier aussi que le vérificateur de fiche lit le nouveau format.

## Questions ouvertes sur les strikes

- Col des Cimefroides, à voir en jeu : ordre des attaques sous 50 %, nombre et place des plateformes, sens du balayage, coffres bonus (moins de 4 et 7 minutes). Détail dans sa page de statut.
- Voix et Griffe des déchus, à voir en jeu : moment de la première fusion (quatrième attaque commune, 50 % ou 20 % de vie selon les sources), valeur de la barre de défiance, moment où chaque quart du dernier boss se dégage, comportement de la Griffe quand elle reste seule, coffres bonus (moins de 3 et 5 minutes). Détail dans sa page de statut.
- Fraenir de Jormag, à voir en jeu : barre de défiance du Fraenir lui-même (wiki, sans détail), moitié balayée et côté visé par la Sentinelle, intérêt de briser sa barre, danger réel des élémentaires, cumul du succès Élégie élémentaire. Détail dans sa page de statut.
- Désosseur, à voir en jeu : valeur de la barre de défiance et effet si elle n'est pas brisée (les sources se contredisent), attaques lancées à chaque seuil de 75, 50 et 25 %, nombre de follets, place du pylône, coffres bonus (moins de 3 et 5 minutes). Détail dans sa page de statut.
- Murmure de Jormag, à voir en jeu : valeur de la barre de défiance, côté libre des deux balayages sous 25 %, suite des attaques sous 25 %, cible du cercle vert (au hasard ou le plus proche), place et rotation du pylône, coffres bonus (moins de 3 et 5 minutes). Détail dans sa page de statut.
- Forge de l'acier, à voir en jeu : points de vie à dix joueurs, valeur de la barre de défiance, place des quatre runes et des murs, barème du rang de mission, boîtes de gants et de heaume (hebdomadaires ou non). Identifiant du boss à chercher dans dps.report (`boss_ids` vaut `null`). Détail dans sa page de statut.
- Guerre froide, à voir en jeu : valeur et moment d'ouverture de la barre de défiance de Varinia, effet des dégâts sur les ballons, nombre d'Éclats de magnétite (1, 10 ou 12 selon les wikis), forme de Rafale de glace et des murs de flammes, place du pylône, côté d'arrivée des vagues. Détail dans sa page de statut.
- Cachette des Étherlames, à voir en jeu : seuils des spectres de Mai Trin (60 et 30 %, ou 50 et 33 %), place des trois bombes et sens des croix en mode défi, effet d'un quatrième joueur dans le cercle vert en mode défi, place exacte des spectres, attaques imblocables, nom français de l'Écho (« Scarlet Briar » ou « Scarlet Bruyère »). `boss_ids` à confirmer sur dps.report. Détail dans sa page de statut.

## Questions ouvertes sur les fractales CM

- PV en CM : le wiki ne les donne que pour Kanaxai et Eparch ; ceux de MAMA, de Siax, d'Ensolyss, de Skorvald, d'Artsariiv et d'Arkk viennent d'un relevé de 2023 ; ceux d'Ai (15M par forme) sont arrondis. L'outil 7 (journaux dps.report) aiderait à les confirmer.
- Noms français à lire en jeu : MAMA (peut-être « AMAM » : le wiki français nomme la version normale « Artillerie mobile ambulatoire multiforme »), Siax the Corrupted (peut-être « Oratuss des Cauchemars »), The Eternal Tyrant (traduits par nous), titres complets d'Ensolyss et d'Ai, et « Kanaxai, Faux de la maison Aurkus » (wiki français).
- Eparch, à voir en jeu : place de la troisième faille à 35 %, champion de chaque faille, valeurs des barres de défiance, cible de la Consommation. Détail dans sa page de statut.
- Tour solitaire, à voir en jeu : nombre de purificateurs de la première salle (quatre selon le wiki et Discretize, six selon GuildJen), plan intérieur (dessin de principe, la carte officielle ne le montre pas), bug du Justicier contre Cérus et Deimos (wiki seul).
- Kanaxai, à essayer en jeu : direction sûre à l'est, hauteur des îles, blocage possible ou non de la Vitesse effrayante. Détail dans sa page de statut.
- Ombre murmurante, à voir en jeu : PV (11,4M ou 19,1M), valeur de la barre de défiance, alternance des flashs, place des cercles, effet de la Stabilité sur la projection. Détail dans sa page de statut.
- Deuil du foyer, à voir en jeu : trajet du schéma et lettre de chaque fragment (le plan du wiki ne les nomme pas ; ordre déduit du wiki allemand et de Hardstuck), place des portes, nombre de portes de glace (quatre selon le wiki allemand, trois sacrifices dans les objectifs du wiki anglais), nom français de Silken Weir. Le wiki allemand dit aussi que l'Ombre murmurante ne bouge pas de tout le combat : à reporter dans sa fiche et son statut, qui notent ce point comme inconnu.
- Tyran éternel, à voir en jeu : règle de ciblage (Robustesse selon Hardstuck, peut-être dépassée), skills de secours contre l'Impact céleste, attaques de la construction de Galdra (quatre noms sans description sur le wiki, effet d'une barre brisée inconnu), PV en CM, nombre de murs de flammes, moment où garder un champ de faible gravité, récompenses quotidiennes. Détail dans sa page de statut.
- Trône solitaire, à voir en jeu : place réelle des estrades (plan de principe, la carte ne montre que celle du centre), nombre de joueurs qui ouvre le portail, condition d'accès au mode défi (tous les succès selon le wiki, palier 4 vaincu selon la note du 29 septembre 2026), Maître des airs professionnel à bas niveau (déduit).
