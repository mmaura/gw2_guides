# Statut de la fiche Horreur sans âme

Suivi de la fiche [Horreur sans âme](horreur-sans-ame.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (6 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 6 |
| **Points où les sources divergent** | 2 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-mur.jpg` | Les Âmes déferlantes, avec leur trou, et la mini-carte | Boss > Skills |
| `signal-anneau.jpg` | L'Entaille tourbillonnante, disque puis anneau | Boss > Skills |
| `signal-quadruple.jpg` | Les quatre cônes | Boss > Skills |
| `signal-epanouissement.jpg` | Les huit cônes | Boss > Skills |
| `signal-barre.jpg` | Le boss pendant Mort hurlante | Boss > Skills |
| `signal-fissure.jpg` | Une zone de Fissure d'âme | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Lancer de défi, Nécrose, Mort tourmenté, Faux tournoyante, Guivre de chair élite | Noms donnés par le wiki français seulement, absents de l'API | Lire les infobulles en jeu, client en français |
| « Mentor de raid : Horreur sans âme » | L'API ne renvoie pas ce succès (9133). Nom formé sur le modèle des autres ailes. Dans `donnees.json`, son `id` vaut donc `null` (25 décembre 2026) | Lire le panneau des succès en jeu |
| Morts tourmentés dans le DPS minimal | Leur nombre dépend de la durée du combat | Lire un journal dps.report |
| Date du guide Hardstuck | La page affiche seulement « il y a deux ans » | Revoir la page |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Tailles et positions approximatives, dessinées d'après les sources | Comparer à un combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Nécrose, par charge | 40 % (wiki, GuildJen, Hardstuck) ; 10 % (Snow Crows, MetaBattle, wiki français) | Aucun chiffre dans la fiche, seulement le relais vers 3 charges |
| Relais des tanks | Vers 3 charges (Snow Crows) ; dès que ses propres charges sont tombées (GuildJen, Hardstuck) | Les deux repères, qui se complètent |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Mentor de raid : Horreur sans âme | succès d'entraide | « Raid Mentor: Soulless Horror » |
| Lancer de défi | action spéciale qui attire le boss | « Issue Challenge » (nom du wiki français) |
| Mur | Âme déferlante : rectangle mortel qui traverse l'arène | « Surging Souls », « walls » ; « Âmes déferlantes » vient des notes de version officielles |
| Guivre de chair élite, Faux tournoyante | ennemis de l'arène | « Elite Flesh Wurm », « Spinning Scythe » (noms du wiki français) |
| Mort tourmenté | golem de chair qui laisse une zone à sa mort | « Tormented Dead » (nom du wiki français) |
| Nécrose | charges qui augmentent les dégâts subis par le tank | « Necrosis » (nom du wiki français) |
| Pousseur | joueur qui repousse les Morts tourmentés | « pusher » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
