# Constats sur les outils et les sources

Les commandes sont dans [AGENTS.md](../AGENTS.md) et dans le `LISEZMOI.md` de chaque outil. Ce document garde ce que l'usage a appris.

## Extracteur (outil 1)

- Lire l'extrait au lieu des pages web. Il est en anglais ; `--sections` permet de n'en prendre qu'une partie.
- Le wiki a des captures officielles que l'extracteur ne liste pas : chercher aussi les fichiers au nom du skill ou de l'ennemi (`File:Distributed Magic.jpg`, `File:Seeker.jpg`).
- Les notes de version du wiki français (`Notes de version/AAAA-MM-JJ`) donnent des noms absents de l'API : Dévoreur de monde (World Eater), Rebelle (Rebel). Le wiki français a aussi « Puissance du pylône bleu » (Blue Pylon Power).
- Carte plus nette que celle du wiki pour les schémas : tuiles officielles `https://tiles.guildwars2.com/1/1/7/<x>/<y>.jpg`, où x et y sont les coordonnées du boss (champ `coordinates` de sa page du wiki) divisées par 256. Utilisée pour Sabetha.
- Snow Crows a aussi un guide par boss (`snowcrows.com/guides/raids/<aile>/<boss>`), parfois ancien : regarder sa date.
- Sur le wiki, les images `User …` portent la mention `User image` : ne pas les utiliser.
- Tuiles de carte : pour l'aile 2, elles ne montrent que la végétation au-dessus des arènes. S'en servir comme fond assombri et dessiner le sol par-dessus.
- MetaBattle décrit l'ordre des motifs de certains boss, que le wiki et GuildJen ne donnent pas ; ses pages peuvent être anciennes.
- Vidéos officielles : `yt-dlp` en 360p pour les parcourir, puis `--download-sections '*<début>-<fin>'` en 1080p pour le passage utile. Les sous-titres automatiques (`--write-auto-subs`) disent souvent ce que l'image montre. Vidéos vues pour l'aile 2 : `6PseAcOhag8` (Matthias) et `1ApYM2f12ys` (Paressor) ont servi ; `qqbQgVOMEVw`, `3mllePt-2Tc` et `bja--ZizelI` ne montrent aucune attaque de l'aile. Pour l'aile 3 : `rntQy8Mxqqc` (Titan du fort) et `hDXV6DjBHGo` (Xera, 1:15:50, cinématique de fin) ont servi ; `lpXI44O0gdQ` et `HS75M_f6RWU` ne montrent aucune attaque utile.
- Wiki français : il donne des noms absents de l'API. Exemples : Ruement céleste (Celestial Dash), Avarice (Greed, mais aussi « Avidité » ailleurs), et les ennemis de l'aile 6 sur la page « Gambit de forgeconte », où « Private Reserve » est mal traduit. Les dialogues officiels traduits en donnent aussi (aile 7).
- Snow Crows : donne des délais absents du wiki, mais intervertit parfois Nikare et Kenut (aile 6). Hardstuck est ancien (environ quatre ans pour l'aile 5).
- Captures d'attaques sur le wiki anglais : regarder aussi les fichiers numérotés, comme « The Key of Ahdashim screenshot N.jpg ».
- Vidéos officielles vues pour l'aile 7 : la bande-annonce et Guild Chat 87 ne montrent aucune attaque utile.

- PV sur le wiki : la page du raid est plus à jour que celle du boss (Decima : 54,15M contre 60,17M, ancienne valeur).
- Aile 8 : Snow Crows n'a que des builds et Hardstuck ne se lit pas sans JavaScript. Silverhalf et MetaBattle ont servi à la place.

- Fractales : le wiki donne peu de PV et de skills pour ces boss, et ses pages sont parfois des ébauches.
- Contrôle après une modification de l'extracteur : comparer les extraits des 24 raids avant et après. Seuls changent des jetons `START_WIDGET…` dans celui de Gorseval, que le wiki tire au hasard.

- Instabilités : elles changent chaque jour depuis le 26 juin 2018 ; GuildJen dit encore « chaque semaine ». Noms français sur le wiki français seulement.

## Lecteur de source (outil 8)

- Pour les sites autres que ceux de l'extrait. Une icône remplacée par du JavaScript disparaît d'une simple conversion en texte, avec le nom de l'effet : l'outil la rend par son identifiant, ou le signale.
- Les tuiles officielles de carte n'existent pas pour les fractales (étage 16 vide) : utiliser l'image de carte du wiki.
- Snow Crows n'a pas de guide de fractale, seulement des builds.

## Icônes (outil 2)

- Demander une icône déjà présente la retélécharge, parfois avec un contenu différent, et `skill:<id>` crée un doublon si elle existe sous un autre nom. Regarder d'abord dans `icones/`, puis contrôler `git status`.
- `index-api.json` contient les noms officiels français et anglais des skills, aptitudes, spécialisations, professions et effets. Le glossaire s'en sert.
- L'API contient aussi des skills de boss, avec nom et description en français (31419 : Tempête magique).
- Pour les noms français, se fier à l'API, pas au wiki : Alacrity = Alacrité et Might = Pouvoir (le wiki dit Euphorie et Puissance).
- La plupart des skills de boss n'ont que l'icône générique des monstres.

## Glossaire (outil 3)

- Les termes choisis pour le projet sont dans `termes.json`. Passer par `--ajouter` pour le modifier.
- À retenir : defiance bar = barre de défiance (pas « barre de défi ») ; challenge mote = particule de défi (« mode défi » dans l'usage) ; Seeker = Fureteur.
- L'aide et les extraits de l'outil 1 écrivent encore « barre de défi » : corriger en rédigeant.
- Noms de l'API à retenir : Taillade (Slash, Dhuum), Perturbateur de flux (Flux Disruptor), Qadim l'Inégalé, cardinale Adina (féminin), cardinal Sabir (masculin).

## Générateur (outil 4)

- Noms français des boss de l'aile 8 : l'API ne les donne en entier que dans les succès « Raid : … » (Greer, le porte-fléau ; Decima, l'antienne de la tempête ; Ura, la vapeur fulminante).
- L'API ne rattache pas les succès à un boss. L'outil les attribue d'après leur condition ; ceux qui ne nomment aucun boss vont dans la page de statut.
- Le wiki ne donne en tête que les PV et l'enrage d'une des Statues de Grenth, et aucun PV en tête pour le Trio de bandits et Decima.
- Avec `--sortie` hors du dépôt, les liens vers `icones/` sont écrits pour la place normale du dossier, `fiches/raids/aileN/<boss>/` (corrigé le 22 décembre 2026 : ils contenaient avant un chemin propre à l'ordinateur).
- Le générateur ajoute ses nouvelles icônes à `icones/` et à `sources.json`, même pour un essai avec `--sortie` : les retirer si la fiche n'est pas gardée.

## Vérificateur (outil 5)

- Essayé sur la fiche de référence (aucune erreur) et sur une fiche de Gorseval tout juste générée (87 marques, aucune erreur).
- Les numéros de révision du wiki, cités dans les sources des fiches générées, ne sont pas des nombres à abréger : le vérificateur les ignore.
- « Prête » veut dire que la forme est complète, pas que le contenu est juste : la relecture des ailes 4 à 7 a trouvé des erreurs dans des fiches sans alerte.
