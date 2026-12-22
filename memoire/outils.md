# Constats sur les outils et les sources

Les commandes sont dans [AGENT.md](../AGENT.md) et dans le `LISEZMOI.md` de chaque outil. Ce document garde ce que l'usage a appris.

## Extracteur (outil 1)

- Lire l'extrait au lieu des pages web. Il est en anglais ; `--sections` permet de n'en prendre qu'une partie.
- Le wiki a des captures officielles que l'extracteur ne liste pas : chercher aussi les fichiers au nom du skill ou de l'ennemi (`File:Distributed Magic.jpg`, `File:Seeker.jpg`).

## Icônes (outil 2)

- `index-api.json` contient les noms officiels français et anglais des skills, aptitudes, spécialisations, professions et effets. Le glossaire s'en sert.
- L'API contient aussi des skills de boss, avec nom et description en français (31419 : Tempête magique).
- Pour les noms français, se fier à l'API, pas au wiki : Alacrity = Alacrité et Might = Pouvoir (le wiki dit Euphorie et Puissance).
- La plupart des skills de boss n'ont que l'icône générique des monstres.

## Glossaire (outil 3)

- Les termes choisis pour le projet sont dans `termes.json`. Passer par `--ajouter` pour le modifier.
- À retenir : defiance bar = barre de défiance (pas « barre de défi ») ; challenge mote = particule de défi (« mode défi » dans l'usage) ; Seeker = Fureteur.
- L'aide et les extraits de l'outil 1 écrivent encore « barre de défi » : corriger en rédigeant.

## Générateur (outil 4)

- Noms français des boss de l'aile 8 : l'API ne les donne en entier que dans les succès « Raid : … » (Greer, le porte-fléau ; Decima, l'antienne de la tempête ; Ura, la vapeur fulminante).
- L'API ne rattache pas les succès à un boss. L'outil les attribue d'après leur condition ; ceux qui ne nomment aucun boss vont dans la page de statut.
- Le wiki ne donne en tête que les PV et l'enrage d'une des Statues de Grenth, et aucun PV en tête pour le Trio de bandits et Decima.
- Avec `--sortie` hors du dépôt, les liens vers `icones/` partent du dossier de sortie et contiennent un chemin propre à l'ordinateur. Pour un essai, générer dans `fiches/raids/` puis supprimer le dossier, ou corriger les liens ; le vérificateur les signale.
- Le générateur ajoute ses nouvelles icônes à `icones/` et à `sources.json`, même pour un essai avec `--sortie` : les retirer si la fiche n'est pas gardée.

## Vérificateur (outil 5)

- Essayé sur la fiche de référence (aucune erreur) et sur une fiche de Gorseval tout juste générée (87 marques, aucune erreur).
- Les numéros de révision du wiki, cités dans les sources des fiches générées, ne sont pas des nombres à abréger : le vérificateur les ignore.
