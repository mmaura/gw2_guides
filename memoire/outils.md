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
