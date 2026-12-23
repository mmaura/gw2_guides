# Avancement

Mis à jour le 23 décembre 2026.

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
- Fiches de raid rangées par aile : `fiches/raids/aileN/<boss>/` (22 décembre 2026). Outils 4 et 5 adaptés.
- Onze captures manquantes de l'aile 1 remplacées par des schémas `signal-*.jpg` (23 décembre 2026).
- Projet réuni dans ce dépôt, qui est désormais le lieu de travail.

## À faire, dans l'ordre

6. Générateur de schémas. Y inclure les signaux d'attaque (`signal()` et `joueur()`, copiés dans deux scripts). Base possible : `schemas-source/dessiner_schemas.py` des trois premières fiches. Celles de Gorseval et de Sabetha dessinent sur la carte vue de dessus, avec un repère simple (centre en 0, bord au rayon 1) et des panneaux côte à côte.
7. Extracteur de journaux dps.report. Il servirait notamment à trancher la durée de Tempête magique (voir plus bas).

En parallèle des fiches : une page `index.md` pour chaque aile, selon le [modèle des pages d'aile](pages-d-aile.md). Faite pour l'aile 1 ; restent les ailes 2 à 8.

Ensuite : publication statique avec GitHub Pages. Le générateur de site n'est pas choisi. Il devra garder les liens relatifs vers `icones/` et accepter le format d'image retenu (voir ci-dessous).

## Droits : à faire avant de publier le site

À rappeler au responsable du projet tant que ce n'est pas fait (noté le 22 décembre 2026).

- [ ] Comparer la mention ArenaNet de [COPYRIGHT.md](../COPYRIGHT.md) aux [conditions officielles](https://www.arena.net/en/legal/content-terms-of-use), et lire les conditions d'usage. La page ne s'affiche que dans un navigateur : c'est au responsable de le faire. La mention actuelle reprend celle de Blish HUD, un autre projet de fans.
- [ ] Comparer les fiches de l'aile 1 aux textes du wiki et reformuler les passages traduits presque mot à mot : ils relèvent de la GFDL et ne peuvent pas passer sous CC BY-NC-SA 4.0.

## Question ouverte sur le format des images

Balises `<img>` ou Markdown : le responsable du projet tranchera une fois le moteur de restitution choisi. En attendant, on garde `<img>`, car le Markdown simple ne règle pas la taille (certaines icônes font 128 px et s'affichent à 24 ou 32 px). Options :

- garder `<img>` ;
- `![alt](chemin)`, en réduisant les fichiers d'images à la taille voulue ;
- `![alt|24](chemin)`, syntaxe d'Obsidian, dont la taille est ignorée sur GitHub ;
- une syntaxe de taille propre au moteur choisi, s'il en a une.

Un changement touche le générateur de fiche, le récupérateur d'icônes et les fiches déjà rédigées. Vérifier aussi que le vérificateur de fiche lit le nouveau format.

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
