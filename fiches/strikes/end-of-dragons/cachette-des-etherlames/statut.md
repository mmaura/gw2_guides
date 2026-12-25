# Statut de la fiche Cachette des Étherlames

Suivi de la fiche [Cachette des Étherlames](cachette-des-etherlames.md), au 25 décembre 2026. Première fiche de strike avec un mode défi.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (9 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 13 |
| **Points où les sources divergent** | 14 |

## Images manquantes

Aucun emplacement vide. De vraies captures restent souhaitées pour ces schémas, dessinés d'après les descriptions et Elite Insights :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-fissure-de-tourment.jpg` | Les quatre bandes en croix | Boss > Skills |
| `signal-fusillade-cauchemardesque.jpg` | Le cône de Mai Trin | Boss > Skills |
| `signal-destruction-concentree.jpg` | Le cercle vert, dans les deux modes | Boss > Skills |
| `signal-chaos-kaleidoscopique.jpg` | Les cercles orange | Boss > Skills |
| `signal-explosion-electrique.jpg` | La spirale de zones | Boss > Skills |
| `signal-vague-du-tourment.jpg` | Le cercle orange et l'onde | Boss > Skills |
| `signal-balle-toxique.jpg` | Les files de boules rouges | Boss > Skills |
| `signal-breche-des-lignes-de-force.jpg` | Le rayon, l'écran bleu et le champ | Boss > Skills |
| `signal-tir-de-flanc.jpg` | La ligne du tir et les trois cercles | Boss > Skills |

`File:Mai trin savespot.jpg` (wiki) est le dessin d'un joueur : non repris, il confirme seulement la place du cercle sûr.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Schémas | Centre de l'arène et bord (rayon 1k) déduits de la carte et d'Elite Insights ; places exactes des spectres approximatives | Une vidéo du combat |
| Schéma des bombes | Les angles des croix viennent d'Elite Insights. Les bombes au nord-est, au nord-ouest et au sud sont déduites (première bombe au nord-est, trois bombes à égale distance) | Une vidéo du mode défi |
| Capture de l'Orbe toxique | La page de l'image ne nomme pas l'attaque : attribution d'après la description (« immense », lente) | Une vidéo |
| Bon cercle | Règle « loin du tir » donnée par toutes les sources ; GuildJen ajoute que c'est toujours le même cercle | En jeu |
| Cercle vert en mode défi | Quatre joueurs dedans : sans danger immédiat ? Le wiki signale « trop de joueurs » par des flèches vers l'extérieur, sans dire l'effet | En jeu |
| Joueurs déjà marqués | GuildJen seul dit que le cercle vert ne vise pas un joueur sous Saturation photonique | Journal de combat |
| Attaques imblocables | La mise à jour du 1er mars 2022 en rend deux imblocables, sans les nommer | En jeu |
| Durée de l'étourdissement des boss (10 s) | Mise à jour du 10 mai 2022 ; pas de valeur plus récente trouvée | En jeu |
| Mode légendaire | Le wiki n'en signale pas, et les succès n'en citent pas d'autre que le mode défi | Interface des raids en jeu |
| Grand coffre de raid | Nom français et contenu | Client du jeu en français |
| `boss_ids` de `donnees.json` | 24033 (Mai Trin), 24768 et 25247 (Écho en mode normal et en mode défi) viennent d'Elite Insights : dps.report est refusé par le réseau. Le journal est sans doute rangé sous 24033 | https://dps.report/docs/bossIds.txt |
| `killproof_items` de `donnees.json` | Le wiki cite les deux malles. Chacune a deux numéros : un ancien (95638, 97269) et un nouveau depuis la fusion avec les raids (107067, 106935). Les quatre sont dans le fichier | Un compte qui les possède |
| Rôles, ordre des spectres, groupes 3-3-4, builds | Propositions de la fiche, tirées de GuildJen et de Hardstuck | Avis de l'escouade |

fr.gw2treasures.com est aussi refusé par le réseau ; il n'a pas manqué, tous les succès étant dans l'API.

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Seuils des spectres de Mai Trin | 60 et 30 % (wiki) ; 50 et 33 % (Hardstuck) ; environ 30 % seulement (GuildJen) | Wiki |
| Fin de Mai Trin | 10 % (wiki, Hardstuck) ; 15 % (GuildJen) | 10 % |
| Retrait des avantages | Deux fois (texte du wiki) ; une seule depuis le 3 juin 2025 (historique du wiki) | Une fois |
| PV des petits spectres | 19 662 ou 31 459 (deux endroits de la même page du wiki) | Non donnés |
| Cercle vert en mode défi | 3 au moins (wiki) ; 3 exactement (GuildJen, qui propose pourtant un groupe de 4) | 3, le quatrième sort |
| Intervalle des cercles verts | 40 s (texte du wiki) ; 30 s (fiche du skill) | 40 s environ |
| Dégâts de Chaos kaléidoscopique | « Énormes » en contact (wiki) ; 20 et 60 %, 33 et 200 % en mode défi (Elite Insights) | Elite Insights |
| Auteur du tir à 60 et 20 % | Un spectre (wiki, Hardstuck, Elite Insights) ; Mai Trin (GuildJen) | Un spectre |
| Hors d'un cercle sûr | Mort (wiki) ; à terre (Hardstuck, GuildJen) | À terre en mode normal ; mortel en mode défi (wiki) |
| Durée de l'épreuve en mode normal | 10 s (wiki) ; 12 s (Elite Insights) | 10 à 12 s |
| Début de Brèche des lignes de force | Après les spectres de 80 % (wiki) ; pendant (Hardstuck) | Dès 80 % |
| Éviter la Vague du tourment | Blocage, esquive, saut (wiki) ; Stabilité aussi (Hardstuck). La Stabilité ne retire pas les dégâts | Sans la Stabilité |
| Charges de Tourment de la Fusillade | 3 (wiki anglais) ; 4 (wiki allemand) | 3 |
| Éclats de magnétite en session rapide | 4 ou 8 (wiki anglais) ; 4 (wiki allemand) | 4 ou 8 |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul lieu, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Écho de Scarlet Briar | second boss | Echo of Scarlet Briar. Nom du wiki français. L'API écrit « Scarlet Bruyère » ailleurs (succès 1315, skill 77066) et « l'Écho » dans les succès du combat |
| Spectre de Scarlet, spectre d'élite | doubles de Scarlet | Scarlet Phantom |
| Exposé | dégâts reçus augmentés | Exposed ; pas de nom officiel fixe (« Détection » dans le succès 6550) |
| Saturation photonique | marque du cercle vert en mode défi | Photon Saturation |
| Inversez la polarité ! | skill d'action spéciale des bombes | Reverse the Polarity! |
| Bombe ferreuse, bombe magnétique | bombes du mode défi | ferrous bomb, magnetic bomb ; mots repris du succès 6530 |
| Grand coffre de raid | récompense quotidienne | Grand Raid Chest |
| Mode défi | version plus difficile | usage des joueurs ; l'objet s'appelle « Particule de défi » |
| Cercle sûr, tir, croix | éléments de l'épreuve à 60 et 20 % | termes de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
