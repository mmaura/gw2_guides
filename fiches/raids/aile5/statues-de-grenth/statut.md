# Statut de la fiche Rivière des âmes et Statues de Grenth

Suivi de la fiche [Rivière des âmes et Statues de Grenth](statues-de-grenth.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (5 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 5 |
| **Points où les sources divergent** | 6 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-grele.jpg` | Un cercle vert et son bloc de glace | Boss > Skills |
| `signal-breche.jpg` | Les lignes de glace au sol | Boss > Skills |
| `signal-miasme.jpg` | Le cône vomi par le Mangeur d'âmes | Boss > Skills |
| `signal-ingestion.jpg` | Le Mangeur d'âmes et sa barre | Boss > Skills |
| `signal-abysses.jpg` | Le rayon d'un œil | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| PV des deux yeux, barre du Mangeur d'âmes | Non donnés par les sources | Lire un journal dps.report |
| Noms français des ennemis de la Rivière, Esprit égaré | Donnés par le wiki français seulement, absents de l'API | Les cibler en jeu, client en français |
| Places des débilitatrices, bombardiers et murs | Relevées sur le plan du wiki, reportées sur la carte du jeu | Comparer en jeu |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Tailles et positions approximatives, dessinées d'après les sources | Comparer à un combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Orbes rouges nécessaires | 20 (wiki, GuildJen) ; 18 (Snow Crows, 3 par torche) | 20, soit deux dalles : suffisant dans les deux cas |
| Durée d'une charge de Vent gelé | 45 s (wiki, Snow Crows) ; 50 s (MetaBattle) | 45 s |
| DPS contre le Roi brisé | 75k visés, danger sous 60k (Hardstuck) ; de 47 à 118k (MetaBattle) ; 46,8k par calcul | Le calcul, puis « 60 à 75k » |
| Cercles du Roi brisé | Tous les 2 % (wiki, Snow Crows) ; tous les 1 % (GuildJen) | Tous les 2 % |
| Premier Esprit égaré | 40 s puis toutes les 50 s (wiki) ; 30 s, puis 35 s après la fin du précédent (Snow Crows) | « Environ toutes les 50 s » |
| Murs de la Rivière | Mettent à terre (wiki, Snow Crows, MetaBattle) ; tuent (GuildJen) | Mettent à terre |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Œil du destin | second boss de la statue des ténèbres | « Eye of Fate ». « Œil du jugement », « Mangeur d'âmes », « Esprit détraqué » et « Voleur de lumière » sont officiels (miniatures, notes de version) |
| Toile | attaque de l'Esprit détraqué | « Spinner's Web » |
| Vent gelé | charges du Roi brisé | « Frozen Wind » |
| Dalle | rectangle à cinq cercles | « domino », « tile » |
| Esprit égaré | esprit qui ouvre un cercle vert | « Lost Spirit » (nom du wiki français) |
| Débilitatrice, Bombardier vide, Brèche spatiale, Horde spirituelle | ennemis de la Rivière | « Enervator », « Hollowed Bomber », « Spatial Rift », « Spirit Horde » (noms du wiki français) |
| Bombe, mur | Torrent sans âme ; vague qui traverse le chemin | « Soulless Torrent », « Soul Wave » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
