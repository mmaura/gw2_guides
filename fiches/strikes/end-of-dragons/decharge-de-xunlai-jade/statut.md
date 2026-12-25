# Statut de la fiche Décharge de Xunlai Jade

Suivi de la fiche [Décharge de Xunlai Jade](decharge-de-xunlai-jade.md), au 25 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (8 schémas et 1 image à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 17 |
| **Points où les sources divergent** | 12 |

## Images manquantes

Aucun emplacement vide. De vraies captures restent souhaitées pour ces images, dessinées d'après les descriptions et Elite Insights :

| Image actuelle | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-etreinte-de-la-mort.jpg` | Le cercle au centre, puis le rayon vert | Boss > Skills |
| `signal-main-de-la-mort.jpg` | Le cercle orange et le bord d'écran jaune | Boss > Skills |
| `signal-horreur-avide.jpg` | Les champs et les bras | Boss > Skills |
| `signal-mur-de-peur.jpg` | La ligne de kraits | Boss > Skills |
| `signal-apparition-terrifiante.jpg` | La liche et son lien | Boss > Skills |
| `signal-vague-de-tourment.jpg` | Les quaggans et leurs cercles | Boss > Skills |
| `signal-rituel-necrotique.jpg` | Une Rancœur réanimée, avec son lien vers Ankka | Boss > Skills |
| `signal-allonge-de-zhaitan.jpg` | L'anneau et le disque | Boss > Skills |
| `capture-haine.jpg` | La Haine réanimée dans ce combat : l'image montre un autre ennemi, du même modèle | Boss > Skills |

Les images du wiki pour l'Antipathie et le Prisme du sanctuaire ont été recadrées pour retirer des noms de joueurs.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Schéma des trois zones | Centres tirés d'Elite Insights et bien placés sur la carte ; bords et trajet des couloirs approximatifs | Une vidéo du combat |
| Place des Rancœurs réanimées | Le wiki dit seulement « aux bords de la zone » : places dessinées en exemple | En jeu |
| Sanctuaires | Milieu des quatre côtés (wiki) ; taille et distance exactes inconnues | Une vidéo du mode défi |
| Couleur des champs d'Horreur avide | Non décrite : dessinée en rouge | En jeu |
| Étreinte en trois temps | Ordre des cercles, au hasard ou non : inconnu. Les flèches du schéma sont un exemple | En jeu |
| Sens de passage des kraits | Du sud au nord dans la troisième zone (wiki, mode défi) ; inconnu ailleurs | En jeu |
| Se tenir à l'est en mode défi | Déduit de deux faits du wiki : dernier prisme attaqué, et place pour éviter les kraits. Aucune source ne le recommande clairement | Avis de l'escouade |
| Barre de défiance d'Ankka en mode normal | Le wiki met un point d'interrogation ; 3k en mode défi. Même manque pour la Haine réanimée | Journal de combat |
| Limite de 10 minutes en mode défi | Wiki seul, sans dire ce qui se passe ensuite | En jeu |
| Tirs d'embaumement en mode défi | Charges d'Empoisonnement données par balle : « une » dans le tableau du wiki, « beaucoup » dans son guide | Journal de combat |
| Effets de contrôle sur les Allonges | Barre de défiance signalée par le wiki, valeur inconnue | En jeu |
| Lieu de la capture de l'arène | Le wiki ne dit pas laquelle des trois zones elle montre | En jeu |
| Grand coffre de raid | Nom français et contenu | Client du jeu en français |
| Mode légendaire | Le wiki n'en signale que pour deux autres raids, et les succès ne citent que le mode défi | Interface des raids en jeu |
| `boss_ids` de `donnees.json` | 23957 vient d'Elite Insights : dps.report est refusé par le réseau | https://dps.report/docs/bossIds.txt |
| `killproof_items` de `donnees.json` | Deux malles citées par le wiki, avec deux numéros chacune : ancien (95982, 96638) et nouveau depuis la fusion avec les raids (106954, 106999). Les quatre sont dans le fichier | Un compte qui les possède |
| Rôles, équipes du Rituel, marqueurs, builds | Propositions de la fiche, tirées de GuildJen, du wiki et de Hardstuck | Avis de l'escouade |

Sources refusées par le réseau : dps.report (identifiants des logs) et YouTube (vidéos officielles, pour des captures). fr.gw2treasures.com l'est aussi, mais n'a pas manqué : tous les succès sont dans l'API. Le wiki allemand n'a pas encore de description du combat, le wiki français non plus.

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Ordre des attaques | Le wiki et Hardstuck donnent des suites différentes pour les trois phases. Hardstuck date de 2022, sans doute d'avant le mode défi, qui a changé le nombre de Rituels | Wiki |
| Durée du Pouvoir du Vide, mode normal | 60 s (wiki) ; jusqu'à ce que la barre d'Ankka soit brisée (Hardstuck) | 60 s |
| Quaggans | Dégâts « inévitables » (wiki) ; esquive et blocage possibles (Hardstuck) ; s'écarter (GuildJen) | Sortir des cercles, sans parler d'esquive |
| Protection du Sanctuaire | 10 s (wiki, texte de l'effet) ; 15 s (GuildJen) | Les deux, le plan de jeu suit 10 s |
| Mains de la mort en mode défi | Superposées, elles tuent (wiki, tableau ; GuildJen) ; « les superposer autant que possible » au bord (wiki, conseils) | Séparées |
| Cible des balles d'Ankka | Tous les joueurs (wiki) ; le joueur le plus loin, en mode défi (GuildJen) | Wiki, et GuildJen cité en mode défi |
| Apparition de la Haine réanimée | Dès 40 % en mode normal (wiki, Hardstuck) ; GuildJen n'en parle qu'en mode défi | Wiki |
| Cible de la Haine réanimée | Le joueur le plus loin (wiki) ; un joueur, sans précision (Hardstuck, GuildJen) | Wiki |
| Dégâts d'Horreur avide | Moyens (wiki) ; faibles (Hardstuck) | Moyens |
| Allonges de Zhaïtan en phase 1, mode normal | Absentes avant 75 % (wiki) ; possibles dès la phase 1 (Hardstuck, GuildJen) | Wiki |
| Fin du combat | 1 % (wiki) ; 0 % (GuildJen, Hardstuck) | 1 % |
| Succès Clarté | Sans mourir ni être blessé (GuildJen) ; sans être blessé par une hallucination (API) | API |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Mode défi | version plus dure | « Challenge Mode » ; l'objet qui l'active est la « Particule de défi » |
| Rancœur réanimée, Rancœurs réanimées | les trois ennemis du Rituel | Reanimated Spite |
| Malveillance réanimée, Malveillances réanimées | les araignées | Reanimated Malice |
| Haine réanimée | l'ennemi qui suit un joueur | Reanimated Hatred |
| Antipathie réanimée | l'œil qui détruit les sanctuaires | Reanimated Antipathy |
| Allonges de Zhaïtan, Allonge de Zhaïtan | les têtes de serpent | Zhaitan's Reach |
| Rituel nécrotique | Ankka invulnérable, renforcée par les Rancœurs | Necrotic Ritual |
| Haine consumante | attaque de la Haine réanimée | Consuming Hatred |
| Vide débilitant | soins reçus réduits de moitié | Debilitating Void |
| Prisme du sanctuaire, Prismes du sanctuaire | cristal au centre d'un cercle blanc | Sanctuary Prism |
| Sanctuaire | effet qui protège du Vide dévorant | Sanctuary |
| Exposé | dégâts subis augmentés | Exposed ; le succès 6550 traduit « Détection » |
| Salto arrière | saut d'Ankka derrière un joueur | Backflip |
| Grand coffre de raid | récompense quotidienne | Grand Raid Chest |
| Pouvoir du Vide, Vide dévorant | effets | Noms repris du texte officiel des succès 6526 et 6551 |
| Krait, liche, quaggan | les trois hallucinations | Noms d'usage ; les skills ont un nom officiel |
| Coureur | joueur qui arrive le premier dans la zone suivante | terme de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power, condi | dégâts de frappe, dégâts par altération | « strike damage », « condition damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
