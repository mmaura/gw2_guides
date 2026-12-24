# Avancement

Mis à jour le 24 décembre 2026.

## Fait

- Raids : les huit ailes et la [page des raids](../fiches/raids/index.md) sont rédigées, en relecture. Détail et questions ouvertes : [questions-raids.md](questions-raids.md).
- Outils 1 à 5 : extracteur, icônes, glossaire, générateur, vérificateur. Outil 8 : [lecteur de source](../outils/lecteur-source/LISEZMOI.md).
- Fractales CM (24 décembre 2026) : outils 1, 4 et 5 adaptés, [modèle](fiches-boss-de-fractale.md), [page d'accueil](../fiches/fractales/index.md) et [page des instabilités](../fiches/fractales/instabilites.md). Fiche de [MAMA](../fiches/fractales/cauchemars/mama/mama.md) rédigée et relue : elle sert de référence. Fiche de [Siax](../fiches/fractales/cauchemars/siax-le-corrompu/siax-le-corrompu.md) rédigée, à relire par le responsable du projet.

## À faire, dans l'ordre

**Prochaine tâche : fiche d'Ensolyss (Cauchemars, CM)**, d'après le [modèle](fiches-boss-de-fractale.md) et la [fiche de MAMA](../fiches/fractales/cauchemars/mama/mama.md). Puis les huit autres : un thread par fiche, un seul à la fois.

Le reste :

1. « Mentor de raid » : l'API laisse un blanc dans le texte, mais son palier (`tiers[].count`) et le wiki donnent 1000 joueurs. Remplacer « Aider des joueurs » par « Aider 1k joueurs » dans les fiches des ailes 1 à 7, d'un seul coup. L'aile 8 est déjà à jour.
2. Outil 6 : générateur de schémas. Y inclure les signaux d'attaque (`signal()` et `joueur()`, copiés dans deux scripts). Base conseillée : `aile2/schemas-source/commun.py`, module commun aux scripts des ailes 2 et 3. Il resterait à le déplacer dans `outils/` et à y raccorder l'aile 1, dont les scripts ont chacun leur copie. Celles de Gorseval et de Sabetha dessinent sur la carte vue de dessus, avec un repère simple (centre en 0, bord au rayon 1) et des panneaux côte à côte.
3. Outil 7 : extracteur de journaux dps.report. Il servirait notamment à trancher la durée de Tempête magique (voir [questions-raids.md](questions-raids.md)).

4. Fiches des strikes : aucune n'est commencée. La liste, avec les noms français, est dans la [page des raids](../fiches/raids/index.md).
5. Fractales CM : 9 fiches et 7 pages de fractale, dans l'ordre Cauchemars (Ensolyss, puis la page), Observatoire détruit, Pic de Sunqua, Ressac silencieux, Tour solitaire, Deuil du foyer, Trône solitaire.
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

- PV en CM : le wiki ne les donne que pour Kanaxai ; ceux de MAMA et de Siax viennent d'un relevé de 2023. L'outil 7 (journaux dps.report) aiderait à les confirmer.
- Noms français à lire en jeu : MAMA (peut-être « AMAM »), Siax the Corrupted (peut-être « Oratuss des Cauchemars »), The Eternal Tyrant (traduits par nous), titres complets d'Ensolyss et d'Ai.
