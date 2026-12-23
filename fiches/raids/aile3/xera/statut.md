# Statut de la fiche Xera

Suivi de la fiche [Xera](xera.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (4 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 8 |
| **Points où les sources divergent** | 11 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-intervention.jpg` | La bulle bleue et les silhouettes, bras en arrière | Boss > Skills |
| `signal-puits.jpg` | Le voile rose sur une moitié de la salle | Boss > Skills |
| `signal-laser.jpg` | Le rayon central et ses orbes | Boss > Skills |
| `signal-frenesie.jpg` | Xera pendant sa rafale de coups | Boss > Skills |

`capture-silhouettes.jpg` vient d'une vidéo officielle d'ArenaNet et montre la cinématique de fin, pas l'attaque elle-même. Une image des silhouettes pendant le combat serait plus juste. Une image des rubans, des orbes et des boutons serait utile aussi.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Madness, Void Zone, Bloodstone Fragment, Deadly Attack, effets des boutons | Aucun nom français trouvé dans l'API ; un succès traduit Madness par « démence » | Lire les effets en jeu, client en français |
| Conjonction exquise, statue envoûtante, chevalier du Blanc-Manteau | Noms du wiki français ou d'un succès, sans fiche propre dans l'API | Cibler les ennemis en jeu |
| Déséquilibre | Nom lu dans des descriptions officielles de skills | Lire l'effet en jeu |
| Repères, moitiés des puits | Placés d'après les plans des guides ; angles approximatifs | Comparer à un combat |
| Schéma du château | Portails et boutons placés d'après les plans des guides ; boutons 6 et 7 non dessinés | Refaire le trajet en jeu |
| Temps utile | Le DPS minimal ne retire pas la durée des plates-formes | Lire un journal dps.report |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Regarder l'entrée de l'aile en jeu |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Barre de défiance | 3k (wiki, Snow Crows) ; 2k (MetaBattle) | Les deux valeurs |
| Attaque mortelle après 50 % | 40, 20 et 10 % (Snow Crows, MetaBattle, GuildJen) ; 35, 15 et 10 % (Hardstuck) | 40, 20 et 10 %, l'autre version citée |
| Chute sur un bouton | 10 charges (MetaBattle, GuildJen, texte de l'effet) ; 11 (wiki, Snow Crows, Hardstuck) | Changer à 9 |
| Retour du rayon | 40 s (GuildJen) ; environ 1 min (Hardstuck) ; 65 à 70 s (MetaBattle) | Environ toutes les minutes |
| Durée du puits | 5 s (MetaBattle) ; 7 s (Snow Crows) | Non chiffrée |
| Ordre des puits après 50 % | Ouest, nord, sud, est (wiki, GuildJen) ; simplement « sens horaire » (Hardstuck) | Ouest, nord, sud, est |
| Silhouettes de l'attaque mortelle | 3 (MetaBattle) ; 4 (Snow Crows) | Nombre non donné |
| Rythme de la folie | Une charge toutes les 5 s, une par seconde face au pilier (wiki, Snow Crows) ; une ou deux toutes les 3 s (Hardstuck) | Valeurs du wiki |
| Maîtrise pour les fontaines | Magie oubliée (wiki, Snow Crows) ; Eaux du Taillis abandonné (page Fontaine du wiki, GuildJen, Hardstuck) | Non tranché dans la fiche ; les deux sont citées sur la page de l'aile |
| Boire à la fontaine | Protège de la folie due au regard seulement (wiki) ; de la folie passive seulement (Snow Crows) | « Protège 30 s », sans détail |
| Confusion due à Déséquilibre | Dès 20 charges (Snow Crows) ; dès 30 (wiki) | Les deux valeurs |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Folie | charges reçues dans le château | « Madness » ; « démence » dans un succès |
| Faux sol | dalle à travers laquelle on tombe | « fake floor » |
| Éclat de pierre de sang, éclat | cristal rouge à détruire ou à éviter | « Bloodstone Fragment », « Bloodstone Shard » |
| Attaque mortelle | attaque des silhouettes géantes | « Deadly Attack » |
| Effets de chaos | charges reçues sur les boutons | « Bending Chaos », « Twisting Chaos », « Shifting Chaos » |
| Rubans | zone de dégâts qui enveloppe une plate-forme | « Xera's Ribbons », effet « Void Zone » |
| Brèche | faille où pousser une orbe | « Unstable Ley Rift » |
| Bulle | zone protectrice de l'Intervention | « bubble » |
| Rayon | faisceau au centre de la salle | « laser » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss frappe bien plus fort | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
