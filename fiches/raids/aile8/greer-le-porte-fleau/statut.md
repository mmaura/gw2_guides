# Statut de la fiche Greer, le porte-fléau

Suivi de la fiche [Greer, le porte-fléau](greer-le-porte-fleau.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (8 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 7 |
| **Points où les sources divergent** | 10 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-blob.jpg` | Un blob et le viseur bleu du joueur | Boss > Skills |
| `signal-verts.jpg` | Les cercles verts | Boss > Skills |
| `signal-miasmes.jpg` | Les trois cônes des Miasmes affaiblissants | Boss > Skills |
| `signal-cage.jpg` | Les cinq flèches et leurs prisons de ronces | Boss > Skills |
| `signal-spores.jpg` | La file de cercles de la Pluie de spores | Boss > Skills |
| `signal-saut.jpg` | Les Ondes de putrescence | Boss > Skills |
| `signal-vague.jpg` | La Vague de corruption | Boss > Skills |
| `signal-barre.jpg` | Greer pendant la Putrescence mondiale | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| `decor-greer-combat.jpg` | L'attaque visible sur cette capture officielle n'est nommée nulle part. La fiche dit seulement « ses spores ». | Comparer à un combat |
| Ordre de l'enchaînement de base | Signaux des coups de griffes décrits d'après l'animation, sans capture | Comparer à un combat |
| Marqueurs | Aucun guide n'en donne pour le mode normal ; places choisies pour cette fiche | Essai en raid |
| Point de maîtrise | La région « Wild » de l'API est lue comme Janthir Wilds | Ouvrir le succès en jeu |
| Préliminaires | Section encore vide sur le wiki : peu de détails sur la Bête corrompue | Comparer à un combat |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Tailles et positions approximatives, dessinées d'après les sources | Comparer à un combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Enrage | 10 minutes (wiki anglais, page non corrigée) ; supprimé le 14 avril 2026 en normal et en défi (notes de version, wiki français, Silverhalf) | Aucun |
| Seuils des séparations | 66 et 33 % (wiki, GuildJen) ; 65 et 35 % (MetaBattle, Silverhalf) | 66 et 33 % |
| Reeg pendant les phases de Greer | Sud-est (wiki) ; sud (MetaBattle, Silverhalf, plan du wiki) | Sud |
| Reeg pendant les séparations | Nord-ouest (Silverhalf, plan) ; sud-ouest (MetaBattle) | Nord-ouest |
| Charges par orbe | 2 (wiki, MetaBattle) ; 1 (GuildJen) ; 1 ou 2 selon la page (Silverhalf) | 2 |
| Intervalle des orbes | 10 s (wiki, Silverhalf) ; environ 15 s (MetaBattle) | 10 à 15 s |
| Miasmes en phase normale | Lancés par Reeg (Silverhalf) ; par Gree (tableau du wiki) | Reeg |
| Zone des miasmes | Conforme au dessin depuis le 10 décembre 2024 (notes de version) ; plus grande que le dessin (wiki, Silverhalf) | Conforme au dessin, avec une marge conseillée |
| Échec de la barre en mode normal | Prisons sous chaque joueur (wiki) ; plus de 30 s pour réussir, échec peut-être impossible (MetaBattle) | Prisons, sans donner de délai |
| Putrescence pestiférée en mode normal | Mode défi seulement (wiki) ; aussi par la cage en normal, 25 s (MetaBattle, page antérieure aux derniers changements) | Mode défi seulement |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Bête de surpuissance\* | petit titan qui envoie des orbes à Greer | « Empowering Beast » ; nom français introuvable dans l'API |
| Proto-rejeton\* | grand titan de la fin du mode défi | « Proto-Greerling » ; terme du wiki français |
| Greer le Faisandieu | Greer en mode défi | « Godspoil Greer » ; nom donné par le wiki français |
| Bête corrompue | boss des préliminaires | « Blighted Beast » ; nom donné par le wiki français |
| Rejeton | Gree, Reeg ou Ereg | « Greerling », « lesser titan » |
| Bulle | joueur qui bloque les projectiles pour le groupe | « bubble » |
| Appât | joueur qui attire Gree vers le groupe | « baiter » |
| Vert | cercle où il faut être plusieurs | « green » |
| Cible | effet du joueur visé par un blob | « Target » |
| Vulnérable (10 s) | effet subi quand la barre est brisée | « Exposed » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
