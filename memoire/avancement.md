# Avancement

Mis à jour le 24 décembre 2026.

## Fait

- Raids : les huit ailes et la [page des raids](../fiches/raids/index.md) sont rédigées, en relecture. Détail et questions ouvertes : [questions-raids.md](questions-raids.md).
- Outils 1 à 5 : extracteur, icônes, glossaire, générateur, vérificateur.
- Fractales CM (24 décembre 2026) : outils 1, 4 et 5 adaptés, [modèle](fiches-boss-de-fractale.md), [page d'accueil](../fiches/fractales/index.md) et [page des instabilités](../fiches/fractales/instabilites.md). Aucune fiche rédigée.

## À faire, dans l'ordre

**Prochaine tâche : la fiche de MAMA**, première fiche de fractale CM et future référence. La rédiger dans la session principale, puis :

- **outil 8, `lire_source.py`, à faire dès que MAMA est rédigée, sans attendre qu'on le redemande.** Il lit une page des wikis (en, fr, de, es) ou d'un guide, écrit le texte complet hors du dépôt et n'affiche que l'utile. Options prévues : `--section`, `--chercher`, `--max` ; les ajuster d'après les recherches faites pour MAMA. But : 10 à 20k tokens de moins par fiche (supposé). L'outil doit dire ce qu'il a coupé, pour ne pas cacher une mécanique ;
- faire relire MAMA par le responsable du projet avant les dix autres fiches, puis un thread par fiche, un seul à la fois.

Le reste :

1. « Mentor de raid » : l'API laisse un blanc dans le texte, mais son palier (`tiers[].count`) et le wiki donnent 1000 joueurs. Remplacer « Aider des joueurs » par « Aider 1k joueurs » dans les fiches des ailes 1 à 7, d'un seul coup. L'aile 8 est déjà à jour.
2. Outil 6 : générateur de schémas. Y inclure les signaux d'attaque (`signal()` et `joueur()`, copiés dans deux scripts). Base conseillée : `aile2/schemas-source/commun.py`, module commun aux scripts des ailes 2 et 3. Il resterait à le déplacer dans `outils/` et à y raccorder l'aile 1, dont les scripts ont chacun leur copie. Celles de Gorseval et de Sabetha dessinent sur la carte vue de dessus, avec un repère simple (centre en 0, bord au rayon 1) et des panneaux côte à côte.
3. Outil 7 : extracteur de journaux dps.report. Il servirait notamment à trancher la durée de Tempête magique (voir [questions-raids.md](questions-raids.md)).

4. Fiches des strikes : aucune n'est commencée. La liste, avec les noms français, est dans la [page des raids](../fiches/raids/index.md).
5. Fractales CM : 11 fiches et 7 pages de fractale. Commencer par MAMA, la faire relire, puis suivre l'ordre Cauchemars, Observatoire détruit, Pic de Sunqua, Ressac silencieux, Tour solitaire, Deuil du foyer, Trône solitaire.
6. Convergences : contenu à ajouter plus tard (voir « Page des raids » dans [questions-raids.md](questions-raids.md)).

Ensuite : publication statique avec GitHub Pages. Le générateur de site n'est pas choisi. Il devra garder les liens relatifs vers `icones/` et accepter le format d'image retenu (voir ci-dessous).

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
