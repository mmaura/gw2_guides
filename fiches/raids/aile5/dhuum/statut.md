# Statut de la fiche Dhuum

Suivi de la fiche [Dhuum](dhuum.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (6 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 6 |
| **Points où les sources divergent** | 3 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-cercle-vert.jpg` | Un Faucheur et son cercle vert | Boss > Skills |
| `signal-affliction.jpg` | Un joueur portant la bombe | Boss > Skills |
| `signal-marque.jpg` | La petite marque, une fois posée | Boss > Skills |
| `signal-massacre.jpg` | Les fissures vertes | Boss > Skills |
| `signal-entrave.jpg` | Deux joueurs enchaînés | Boss > Skills |
| `signal-taillade.jpg` | Le cône de Taillade | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Marqueurs des Faucheurs | Déduits en croisant le guide GuildJen et le plan horaire du wiki | Comparer avec une escouade en jeu |
| « Mentor de raid : Dhuum » | L'API ne renvoie pas ce succès (9167). Nom formé sur le modèle des autres ailes. Dans `donnees.json`, son `id` vaut donc `null` (25 décembre 2026) | Lire le panneau des succès en jeu |
| Sbire | Nom français officiel de « Dhuum's Enforcer » non trouvé | Le cibler en jeu, client en français |
| DPS minimal | Calcul sur 90 % des PV, sans les Sbires ni les déplacements | Lire un journal dps.report |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Tailles et positions approximatives, dessinées d'après les sources | Comparer à un combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Attente après un cercle vert | 80 s (wiki, Snow Crows) ; une minute et demie (GuildJen) | 80 s |
| Bombes : les faire sauter tôt | Laisser finir (Snow Crows, Hardstuck) ; tôt si le trajet l'exige (GuildJen) | Laisser finir |
| Sbires, résistance | Moins sensibles aux altérations (GuildJen, Snow Crows) ; non mentionné (wiki) | Un ou deux DPS power dans la composition |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Mentor de raid : Dhuum | succès d'entraide | « Raid Mentor: Dhuum » |
| Faucheur | esprit allié à protéger | « Reaper » |
| Sbire | grand squelette | « Dhuum's Enforcer ». « Exécuteur » est évité : en français, le jeu donne ce nom à Dhuum lui-même |
| Messager | golem de chair que le kiter emmène | « Dhuum's Messenger » ; « messager de Dhuum » vient des notes de version officielles, comme « Écho de l'exécuteur » |
| Kiter | joueur qui se fait suivre par des ennemis | jargon courant |
| Petite marque, marque supérieure | les deux Marques de mort | « Lesser » et « Greater Death Mark » |
| Sceau | endroit à activer sous 10 % | « seal » |
| Vert | joueur chargé d'un cercle vert | « green » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
