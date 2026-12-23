# Statut de la fiche Ura, la vapeur fulminante

Suivi de la fiche [Ura, la vapeur fulminante](ura-la-vapeur-fulminante.md), au 23 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, en relecture |
| **Images manquantes** | 0 (6 schémas à remplacer par une capture) |
| **Références manquantes ou à vérifier** | 8 |
| **Points où les sources divergent** | 11 |

## Images manquantes

Aucun emplacement vide, mais ces schémas sont dessinés d'après la description des attaques : formes, couleurs et tailles sont approximatives. Une vraie capture reste souhaitée. L'ajouter dans `images/` sous le nom `capture-…`, changer le lien dans la fiche, puis retirer le schéma et son dessin dans `dessiner_schemas.py`.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-bulle.jpg` | Le cercle orange, puis un joueur en bulle | Boss > Skills |
| `signal-propulsion.jpg` | La flèche de la Propulsion | Boss > Skills |
| `signal-bond.jpg` | Le bond qui crée un geyser de rejeton de Titan | Boss > Skills |
| `signal-conduit.jpg` | Un joueur visé par le Conduit éruptif | Boss > Skills |
| `signal-prison.jpg` | La Prison de vapeur | Boss > Skills |
| `signal-barre.jpg` | Ura et sa barre de défiance | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Hausse de pression, Résistance titanesque, Aura bouillante | Noms donnés par le wiki français, absents de l'API | Survoler les effets en jeu, client en français |
| Dissipation, Dissuasion | Aucun nom français trouvé | Survoler l'action spéciale en jeu, client en français |
| Ordre des geysers en mode normal | Les numéros viennent d'un guide du mode défi ; MetaBattle décrit le même trajet en normal, sans numéros | Comparer à un combat |
| Geyser de rejeton de Titan en mode normal | Le wiki signale un bug de juin 2025 : la barre brisée n'arrêtait plus les ennemis. Rien n'indique s'il est corrigé. | Comparer à un combat |
| Marqueurs | Places choisies pour cette fiche en mode normal | Essai en raid |
| Point de maîtrise | La région « Wild » de l'API est lue comme Janthir Wilds | Ouvrir le succès en jeu |
| Sous-groupes conseillés | Assemblage proposé pour cette fiche, sans guide qui le donne tel quel | Essai en raid |
| Schémas | Places calées sur la carte du jeu à partir d'un plan, donc approximatives | Comparer à un combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| PV totaux avec la remontée | 82,54M et 123,45M (Silverhalf, calcul exact sur les PV actuels) ; 91,71M et 137,17M (note du wiki, d'avant la baisse d'avril 2026) | 82,54M et 123,45M |
| PV d'Ura | 55,21M, 71,77M, 94,96M (wiki anglais) ; 61,35M, 79,75M, 105,51M (wiki français, d'avant avril 2026) | Wiki anglais |
| Remontée en mode légendaire | 30 %, jusqu'à 31 % (wiki, Silverhalf, notes du 24 juin 2025) ; 41 % (légende d'une image du wiki) | 30 % |
| Délai du fragment au sol | 3 s (MetaBattle) ; 4 à 5 s (wiki, Silverhalf) | 3 à 5 s |
| Limite d'ennemis en mode légendaire | 7, commune aux Fumerolles et aux Tirevents, ou 4 Tirevents (wiki) ; 6 (Silverhalf) | Valeur non donnée |
| Geysers sulfuriques en mode défi | Permanents (wiki) ; 5 minutes (Silverhalf) | 5 minutes |
| Sortir de la prison par téléportation | Possible (wiki, MetaBattle, Silverhalf) ; impossible sauf par portail (GuildJen) | Possible |
| Bond interrompu | Il évite le geyser (tableau du wiki, MetaBattle) ; le geyser apparaît quand même depuis le 11 mars 2025 (historique du wiki) | Le geyser apparaît |
| Prison | La sortir du groupe (MetaBattle, Silverhalf) ; l'accepter au milieu du groupe (GuildJen) | Les deux méthodes |
| Geysers toxiques et Hausse de pression | Ils donnent Protection, Résolution et Pouvoir (wiki, MetaBattle, Silverhalf) ; ils ajoutent de la Hausse de pression (GuildJen) | Les trois avantages |
| Saturation au premier usage | Rien tant qu'on ne reprend pas de fragment (wiki, MetaBattle, Silverhalf) ; une charge dès le premier ramassage (GuildJen) | Après usage |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Dissipation\* | action spéciale du porteur de fragment | « Dispel » ; un texte officiel emploie « dissiper » |
| Dissuasion\* | protection du porteur contre les bulles | « Deterrence » |
| Ura la Hurleuse divine | Ura en mode défi | « Godscream Ura » ; nom donné par le wiki français |
| Hausse de pression, Résistance titanesque, Aura bouillante | effets d'Ura | « Rising Pressure », « Titanic Resistance », « Scalding Aura » ; wiki français |
| Fragment | Fragment de pierre de sang | « Bloodstone Shard » ; terme d'un texte officiel |
| Geyser de rejeton de Titan | geyser qui crée des ennemis | « Titanspawn Geyser » |
| Croûte | protection des geysers | « Hardened Crust », « Hardened Shell » |
| Exposition | effet qui augmente les dégâts subis | « Exposed » |
| Mode légendaire | second niveau du mode défi | « legendary mode » |
| Bulle | joueur enfermé par l'Explosion de pression | « bubble » |
| Appât | joueur qui choisit où Ura saute | « baiter » |
| Soutien | joueur qui donne les avantages, heal ou DPS | « support » |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Condi | dégâts par altération | « condition damage » |
| Power | dégâts de frappe | « strike damage » |
| Tank | joueur que le boss suit | jargon courant |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss devient bien plus dangereux | jargon courant |
| Trash | ennemis ou épreuves à passer avant le boss | jargon courant |
| Aile | partie d'un raid | Chemin de raid |
