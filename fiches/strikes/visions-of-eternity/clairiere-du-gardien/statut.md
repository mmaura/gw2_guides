# Statut de la fiche Clairière du Gardien

Suivi de la fiche [Clairière du Gardien](clairiere-du-gardien.md), au 27 décembre 2026. Premier strike de Visions of Eternity.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (8 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 17 |
| **Points où les sources divergent** | 9 |

## Images manquantes

Aucun emplacement vide. De vraies captures restent souhaitées pour ces schémas, dessinés d'après le wiki et Elite Insights. Les wikis n'ont que Kela, la vague, le crabe, le crocodile et l'artefact.

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-essaim-mordant.jpg` | Cercle orange autour du joueur désigné | Boss > Skills |
| `signal-embuscade.jpg` | Kela enfoui, puis sa sortie | Boss > Skills |
| `signal-tacle.jpg` | Lien rouge et pause du crocodile avant son bond | Boss > Skills |
| `signal-sable-mou.jpg` | Zone de sable autour d'un crabe | Boss > Skills |
| `signal-frappe-de-griffes.jpg` | Cône devant Kela | Boss > Skills |
| `signal-pietinement.jpg` | Les deux demi-cercles | Boss > Skills |
| `signal-eclair-foudroyant.jpg` | Cercles de la tempête | Boss > Skills |
| `signal-courroux.jpg` | Kela et sa barre de défiance ouverte | Boss > Skills |

Manquent aussi, sans schéma : une tornade, un crocodile d'élite à terre, l'icône violette du porteur.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Sources du combat | Un seul guide trouvé (GuildJen). Rien chez Snow Crows ni Hardstuck. metabattle.com, silverhalf.github.io, mukluklabs.com et lucky-noobs.com sont refusés par le réseau : contenu inconnu | Ouvrir ces sites depuis un autre poste |
| `boss_ids` de `donnees.json` | 27124 vient de `SpeciesIDs.cs` d'Elite Insights ; dps.report est refusé par le réseau | https://dps.report/docs/bossIds.txt |
| Mode légendaire | Aucune mention sur la page `Raid` du wiki, qui le signale pour le Cœur de l'éternité | Interface des raids en jeu |
| Barre de défiance en mode défi | Le wiki la dit plus solide, avec « ? » comme valeur | Journal de combat |
| Durée de la première phase calme | Environ 38 s sans tuer de crabe : calcul de la fiche, d'après les crans décrits par le wiki | Journal de combat |
| Durée des phases calmes suivantes | Inconnue : les crabes survivants s'y synchronisent | Journal de combat |
| DPS minimal | PV divisés par 600 s, sans l'invulnérabilité ni les crocodiles. Le seuil réel est inconnu | Journaux de victoires |
| Choix de la cible des crocodiles | Hasard ou non : le wiki en doute | Une vidéo du combat |
| Limites des couloirs | Relevées sur le petit plan de GuildJen (environ 1,2k pour le centre) ; Elite Insights dessine des vagues larges de 2k | Une vidéo du combat |
| Positions des schémas | Joueurs, crocodiles et chemin du porteur : exemples de la fiche | Avis de l'escouade |
| Forme du sable, taille des signaux | Agrandis ou réduits pour rester lisibles à 170 px | Captures |
| Garder un crocodile à l'écart | Déduit du wiki (Kela dévore ensemble ceux qui sont côte à côte) | Essai en jeu |
| Marqueurs, relais de l'essaim, lancer d'urgence de l'artefact | Conseils de la fiche | Avis de l'escouade |
| Son de Déchirure brutale | Cité par le wiki seul | En jeu |
| Pieds agiles | Le sable d'un crabe mort ne compterait pas (commentaire d'Elite Insights, qui parle d'un comportement à corriger peut-être) | En jeu |
| Build de Cataclyste | Snow Crows le date du 26 juin 2025, mais l'étiquette « November 2026 Balance » | Snow Crows |
| Récompenses | Quantités du wiki. Le coffre quotidien et son nom sont marqués à vérifier par le wiki | Une victoire de la semaine |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Stabilité contre Tacle, mode normal | Utile (tableau du wiki, GuildJen) ; sans effet (partie « Storm phase » et page du skill sur le wiki) | Utile, désaccord signalé |
| Blocage de Tacle | Impossible (wiki) ; Égide conseillée en mode normal (GuildJen) | Impossible, « selon le wiki » |
| Tuer les crabes en phase calme | Dès que possible, pour retarder la tempête (wiki) ; les laisser, sauf s'ils sont à portée (GuildJen) | GuildJen en mode normal ; crabes d'abord en mode défi |
| Crabes pendant Courroux | Ils continuent d'arriver (wiki) ; aucun n'arrive (GuildJen) | Wiki, avec les deux versions dans le mode défi |
| Vague bouillante | Inévitable (wiki) ; on y survit regroupé et soigné (GuildJen) | Les deux : on ne l'évite pas, on l'encaisse en mode normal |
| Portée de l'Embuscade | 150 (wiki) ; 75 (API) ; cercle de 320 « à vérifier » (Elite Insights) | Aucune valeur, « s'écarter largement » |
| Portée de Courroux | 1500 (wiki, API) ; 1800 (Elite Insights) | Dégâts sur l'escouade, sans valeur |
| Frappe de griffes | 500 (wiki, API) ; 600 (Elite Insights) | « Large cône » ; 135° d'après Elite Insights |
| Armure lacérée | Robustesse réduite de 200 (description en jeu) ; dégâts de frappe reçus augmentés de 20 % par charge (wiki) | « Dégâts reçus augmentés » |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; ce combat n'a jamais porté l'autre nom |
| Vague bouillante | vague qui balaie un couloir | Scalding Wave, sans nom dans l'API |
| Pas de côté | déplacement qui renverse | Sidle Step, sans nom dans l'API |
| Lancer de relique | action spéciale du porteur | Throw Relic, sans nom dans l'API |
| Armure lacérée | dégâts reçus augmentés | Shredded Armor, absent de l'API |
| Sable mou, Vitesse infatigable, Tacle | effets et attaque | Officiels : textes des succès 9202 et 9214, et du skill 79425 |
| Bourreau des vagues | crabe | Officiel : texte du succès 9075, où il est écrit sans majuscule |
| Kela, sénéchal des vagues ; Artefact maudit | boss et objet | Noms du wiki français ; « Kela » est dans l'API, au masculin |
| Traqué | joueur visé par un crocodile | Hunted, sans nom trouvé pour l'effet |
| Grand coffre de raid | récompense quotidienne | Grand Raid Chest |
| Phase calme, tempête | les deux phases | « Calm phase », « Storm phase » (wiki) ; « Progression de la tempête » est l'objectif affiché en jeu |
| Porteur, relais, crabe, appât | rôles et surnoms | termes de la fiche |
| Couloir | tiers de l'arène | « lane » (GuildJen) |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS, enrage, tank | jargon courant | |
