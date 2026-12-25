# Statut de la fiche Amalgame conjuré

Suivi de la fiche [Amalgame conjuré](amalgame-conjure.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (4 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 5 |
| **Points où les sources divergent** | 4 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-pulverisation.jpg` | Le bras au-dessus d'un quartier | Boss > Skills |
| `signal-tonnerre.jpg` | Les deux mains levées | Boss > Skills |
| `signal-mur.jpg` | Le Mur de ferraille en mouvement | Boss > Skills |
| `signal-orbes.jpg` | Les trois sortes d'orbes | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Mur de ferraille, Protection conjurée, Sceptres conjurés | Noms français officiels non trouvés | Lire les infobulles en jeu, client en français |
| Bras détruit avant 7:11, puis troisième coup | Le wiki se demande si le Coup de tonnerre revient quand le premier bras tarde encore | Chronométrer un combat lent |
| DPS minimal | PV des bras absents des sources ; calcul sans eux | Lire un journal dps.report |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Tailles et positions approximatives, dessinées d'après les sources | Comparer à un combat |
| Identifiant 44885 dans `donnees.json` | dps.report le dit propre au mode défi, Elite Insights au client chinois. Les deux identifiants (43974 et 44885) sont gardés | Journal de combat en CM |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Côté des épées et des boucliers | Donné selon l'orientation du joueur (GuildJen, Snow Crows) ou en points cardinaux (wiki) | Points cardinaux : épées au nord, boucliers au sud |
| Fracturé | 50 % de dégâts en plus par charge (effet du jeu, Snow Crows, Hardstuck) ; 10 % (texte du wiki) | 50 % |
| Retour des deux bras | À 25 % (wiki, Snow Crows, Hardstuck) ; aussi après la deuxième fenêtre de dégâts (GuildJen, wiki) | Les deux |
| Deux heals ou un | Un seul suffit (wiki) ; non précisé ailleurs | 1 ou 2 |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Mur de ferraille | jet de débris qui balaie la plate-forme | « Junk Wall » |
| Protection conjurée | action spéciale des boucliers | « Conjured Protection » |
| Sceptres conjurés | ennemis du mode défi | « Conjured Scepter » |
| Fracturé | effet qui augmente les dégâts subis | « Fractured » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
