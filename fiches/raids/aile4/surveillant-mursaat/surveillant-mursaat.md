# Surveillant mursaat (Mursaat Overseer)

Deuxième boss de l'aile 4, le Bastion du pénitent (Bastion of the Penitent). Fiche en mode normal et en mode défi, à jour au 23 décembre 2026. Les mots suivis d'un astérisque (\*) sont des traductions non officielles, expliquées dans la [page de statut](statut.md), avec ce qui reste à vérifier ou à fournir.

# Présentation

## Fiche rapide

<img src="images/portrait-surveillant.jpg" alt="Le Surveillant mursaat, statue de pierre posée sur un échiquier" width="320">

| | |
|---|---|
| **Aile et position** | Aile 4, Bastion du pénitent, 2e boss sur 4 |
| **Points de vie** | 22,02M ; 30M en mode défi |
| **Enrage** | 6 minutes, puis dégâts augmentés de 200 % et cases impossibles à reprendre |
| **DPS d'escouade minimal** | environ 61,2k ; 83,3k en mode défi (calcul : PV divisés par 360 s) |
| **Barre de défiance** | sans rôle dans les stratégies consultées |
| **Tank** | le joueur qui a pris **Revendiquer** |
| **Phases** | 1 seule ; les pointes changent de motif à 75, 50 et 25 % |
| **Mode défi** | oui |

## Résumé des trash / préliminaires

Pas de combat : il faut trouver une **pelle** pour dégager la porte de la salle de jeux.

## Mécaniques clés à retenir

1. <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="24"> **Pointes vertes** : quitter la case en moins de 5 s. Elles tuent sans passer par l'état à terre.
2. <img src="../../../../icones/divers/claim.png" alt="Revendiquer" width="24"> **Revendiquer** : rend sûre une case orange.
3. **Éclaireurs de jade** : les ralentir pour qu'ils n'arrivent pas tous ensemble au bout du plateau.
4. **Boucliers** : Dissiper, dès qu'il est prêt.

## Composition du groupe

### Rôles de base

**2 heals, 8 DPS power (dont 2 qui donnent alacrité ou célérité).**

Le Surveillant n'attaque pas et le combat est court : tout miser sur les dégâts. Un seul soigneur peut suffire à un groupe expérimenté.

### Rôles spécifiques

| Rôle | Nombre | Tâche |
|---|---|---|
| **Revendiquer** | 1 | Placer le boss et reprendre les cases du centre. |
| **Dissiper** | 1 | Retirer les boucliers orange des éclaireurs et des soldats. |
| **Protéger** | 1 | Attirer les soldats de jade ; poser la bulle en cas d'urgence. |
| **Tir à distance** | 1 ou 2 | Arrêter les éclaireurs des bords, au nord et au sud. |

Skills utiles :

- **Éclaireurs éloignés** : <img src="../../../../icones/skills/scorched-earth.png" alt="Terres brûlées" width="24"> Terres brûlées (Berserker), <img src="../../../../icones/skills/epidemic-10606.png" alt="Épidémie" width="24"> Épidémie (Nécromant).
- **Se sortir d'une case piquée** : <img src="../../../../icones/skills/lightning-flash-5536.png" alt="Flash éclair" width="24"> Flash éclair (Élémentaliste), <img src="../../../../icones/skills/shadowstep-13002.png" alt="Foulée de l'ombre" width="24"> Foulée de l'ombre (Voleur), <img src="../../../../icones/skills/blink-10200.png" alt="Clignement" width="24"> Clignement (Envoûteur).
- **Explosion d'un soldat** : <img src="../../../../icones/effets/aegis.png" alt="Égide" width="24"> Égide, <img src="../../../../icones/skills/shield-of-courage.png" alt="Bouclier de courage" width="24"> Bouclier de courage (Draconnier), <img src="../../../../icones/skills/rebound-29968.png" alt="« Reprenez-vous ! »" width="24"> « Reprenez-vous ! » (Cataclyste).

# Trash / préliminaires

## Description

La mort de Cairn dissipe la brume : la prison s'ouvre à l'ouest. Planer dans cette direction, puis remonter le chemin. Un éboulis bloque l'accès, près d'un mur du couloir de la mort. Aucun ennemi et aucune limite de temps.

## Stratégie

1. Parler à Glenna, puis **s'approcher des gravats** : tant que personne ne l'a fait, la pelle ne peut pas être prise.
2. Suivre le couloir vers l'ouest jusqu'au tunnel d'évasion, où la pelle est posée près d'un cadavre. Elle ne disparaît pas : plusieurs joueurs peuvent en avoir une.
3. Revenir creuser avec le premier skill de la pelle. Cinq coups suffisent, selon le wiki français. À plusieurs, le passage s'ouvre presque aussitôt.

# Boss

## Description

![Schéma : plateau de quatre cases sur quatre au départ, puis à l'arrivée d'un soldat de jade à l'est](images/schema-plateau.jpg)

*Schéma dessiné sur une image du jeu (© ArenaNet).*

Le combat se joue sur un échiquier de **16 cases**. Au départ, la moitié ouest appartient à l'ennemi. Chaque case orange inflige 3,5k dégâts par seconde.

Trois colonnes de lumière éclairent le côté allié. Chacune donne une action spéciale, une seule par joueur. **Le combat démarre quand la troisième est prise** : attendre pour cela que tout le monde soit près du boss. Un joueur qui s'est trompé de colonne rend l'action en quittant le plateau.

| Action spéciale | Effet | Si le porteur meurt |
|---|---|---|
| <img src="../../../../icones/divers/claim.png" alt="Revendiquer" width="24"> Revendiquer (Claim) | Reprend une case. Viser son centre : au bord, l'action échoue ou touche la voisine. | reprise possible après 8 s |
| **Dissiper** (Dispel) | Retire un bouclier. | après 18 s |
| <img src="../../../../icones/divers/protect.png" alt="Protéger" width="24"> Protéger (Protect) | Bulle de rayon 180, 5 s d'invulnérabilité, même contre les pointes. Recharge de 180 s. | après 180 s |

**Marqueurs conseillés** : un sur chacune des quatre cases du centre.

## Skills

| Icône | Mécanique | Effet | Signal visuel | Réaction |
|---|---|---|---|---|
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Pointes** | Tuent toute personne sur la case, sans état à terre. Rien ne les bloque, sauf Protéger. | <img src="images/signal-pointes.jpg" alt="Schéma : pointes vertes sur une moitié du plateau, joueur sur une case libre" width="170"><br>Petites pointes vertes, 5 s avant. | Changer de case, même pour une orange : ses dégâts se soignent. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Case ennemie** (Enemy Tile) | 3,5k dégâts par seconde. | <img src="images/signal-cases.jpg" alt="Schéma : cases orange à éviter, cases brunes sûres" width="170"><br>Sol orange. | Attendre Revendiquer ou se décaler. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Éclaireur de jade** (Jade Scout), 94,6k PV | Traverse le plateau d'ouest en est et prend les cases où il passe. | Petite statue qui avance lentement. | Ses PV à zéro, il s'arrête environ 20 s, puis repart. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Soldat de jade** (Jade Soldier), 250k PV | Un éclaireur arrivé à l'est. Il suit le porteur de Protéger, blesse autour de lui et inflige <img src="../../../../icones/effets/poisoned.png" alt="Empoisonnement" width="24"> Empoisonnement, <img src="../../../../icones/effets/torment.png" alt="Tourment" width="24"> Tourment et <img src="../../../../icones/effets/slow.png" alt="Lenteur" width="24"> Lenteur. Il explose en mourant. | <img src="images/signal-soldat.jpg" alt="Schéma : zone violette autour du soldat, joueur à l'écart" width="170"><br>Statue entourée d'une zone. | Le tuer vite, contre le boss. Esquiver ou bloquer l'explosion. Un nouvel éclaireur repart ensuite de l'ouest. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Bouclier du Surveillant**\* | Un éclaireur ou un soldat devient invulnérable. | <img src="images/signal-bouclier.jpg" alt="Schéma : éclaireur dans une bulle orange" width="170"><br>Bulle orange, toutes les 20 s environ. | Dissiper, sans attendre. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Surpuissance** (Empowered) | Chaque soldat vivant augmente de 25 % les dégâts du combat. | | Ne jamais en laisser deux. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Aura de châtiment** (Punishment Aura) | Dégâts sur tous, toutes les 3 s. | | Soins de zone. |

## Déroulé par phase

![Schéma : cases piquées, dans l'ordre, pour chaque quart de vie](images/schema-pointes.jpg)

*Schéma dessiné sur une image du jeu (© ArenaNet).*

- Les premières pointes vertes se voient à **5:44** et sortent 5 s après. Un nouveau motif s'annonce ensuite toutes les **10 s**.
- Chaque palier (75, 50, 25 %) fait repartir la suite au début d'une nouvelle ligne. Plus le boss est bas, moins il reste de cases.
- **Jusqu'à 25 %, une case du centre au moins est toujours sûre.** Sous 25 %, le cinquième motif ne laisse que les quatre coins.

| Vie du boss | À prévoir |
|---|---|
| **100 à 75 %** | Reprendre les cases du centre et arrêter les deux éclaireurs du milieu. |
| **75 à 50 %** | Premier soldat probable. Un seul à la fois. |
| **50 à 25 %** | Trois rangées piquées : annoncer la case sûre. |
| **25 à 0 %** | Un quart du plateau libre à chaque fois. Finir avant le cinquième motif, ou garder Protéger pour lui. |

## Stratégie

### Consignes communes

- **Rester au centre**, avec le boss. Moins le groupe se promène, moins il y a de cases à reprendre.
- **Décaler les éclaireurs.** Ceux du milieu tombent sous les attaques de zone. Pour ceux des bords, en retenir un et laisser l'autre avancer : les soldats arrivent l'un après l'autre.
- **Placer le boss à cheval sur deux cases.** Quand il faut bouger, les zones déjà posées le touchent encore.

### Consignes par rôle

| Rôle | Consignes |
|---|---|
| **Revendiquer** | Commencer par une case du centre, côté éclaireurs. Reprendre une case **après** le passage d'une statue, jamais juste avant. |
| **Dissiper** | Cibler la statue protégée, puis lancer. Garder la recharge prête pour le bouclier suivant. |
| **Protéger** | Se tenir au bord de la case du groupe et **ne plus bouger** quand un soldat arrive : il vous suit et prend toutes les cases traversées. |
| **Soigneurs** | Garder les gros soins pour la mort d'un soldat. |
| **DPS** | Passer du boss au soldat dès qu'il est à portée. |

## Erreurs fréquentes

- **Croire que la case du boss est piégée.** Il ne modifie pas les cases ; seules les statues le font.
- **Compter sur Revendiquer contre les pointes.** Seul Protéger en protège.
- **Mourir avec une action spéciale.** Elle met du temps à revenir, surtout Protéger.
- **Rater Dissiper.** Une statue protégée finit toujours par arriver.

# Mode défi

## Différences avec le mode normal

![Schéma : les quatre motifs possibles de cases bleues](images/schema-cases-bleues.jpg)

*Schéma dessiné sur une image du jeu (© ArenaNet).*

- 30M de PV au lieu de 22,02M, et des soldats à 475k PV.
- Toutes les **30 s**, à partir de 5:33, quatre cases deviennent **bleues**. Environ 4 s plus tard, tout joueur qui n'est pas sur l'une d'elles meurt.
- **Les premières cases bleues tombent en même temps que des pointes** : celles annoncées à 5:34 sortent à 5:29. Le rythme des bleues ne dépend pas de la vie du boss, celui des pointes repart à chaque palier : le croisement peut donc revenir.
- **Chaque joueur a son propre motif.** Les cases bleues d'un allié ne sont pas forcément les vôtres.
- Protéger ne sauve pas de cette attaque.

## Adaptations de la stratégie

- Chaque motif a **une case bleue parmi les quatre du centre** : au centre du plateau, elle est toujours à un pas.
- Bleu puis pointes : aller sur le bleu, puis sortir. Pointes puis bleu : attendre les pointes, puis entrer.
- Les deux en même temps : se mettre au bord de sa case bleue et en sortir d'une esquive dès que la vapeur jaillit. Le bleu agit 4 s après son apparition, les pointes 5 s.
- Le porteur de Protéger garde sa bulle pour ce cas et la pose **sur le croisement central**, à cheval sur les quatre cases.
- Garder un skill de téléportation. Une case bleue lointaine reste préférable à la mort.

# Annexes

## Sous-groupes et builds conseillés

Composition proposée pour cette fiche. Les builds viennent de Snow Crows, avec la date de mise à jour affichée par le site.

| Sous-groupe | Rôle | Build | Mis à jour le |
|---|---|---|---|
| 1 | Heal célérité | <img src="../../../../icones/specialisations/firebrand.png" alt="Incendiaire" width="24"> Incendiaire : [Heal Quickness Firebrand](https://snowcrows.com/builds/raids/guardian/heal-quickness-firebrand-staff-axe-shield) | 11/12/2026 |
| 1 | DPS alacrité | <img src="../../../../icones/specialisations/renegade.png" alt="Renégat" width="24"> Renégat : [Power Alacrity Renegade](https://snowcrows.com/builds/raids/revenant/power-alacrity-renegade-hammer-sword-sword) | 04/08/2026 |
| 1 | DPS power, **Revendiquer** | <img src="../../../../icones/specialisations/dragonhunter.png" alt="Draconnier" width="24"> Draconnier : [Power Dragonhunter](https://snowcrows.com/builds/raids/guardian/power-dragonhunter-virtues-spear-greatsword) | 05/12/2026 |
| 1 | DPS power, **tir à distance** | <img src="../../../../icones/specialisations/berserker.png" alt="Berserker" width="24"> Berserker : [Power Berserker](https://snowcrows.com/builds/raids/warrior/power-berserker-axe-axe-only) | 11/12/2026 |
| 1 | DPS power | <img src="../../../../icones/specialisations/virtuoso.png" alt="Virtuose" width="24"> Virtuose : [Power Virtuoso](https://snowcrows.com/builds/raids/mesmer/power-virtuoso-spear-greatsword) | 01/12/2026 |
| 2 | Heal alacrité, **Protéger** | <img src="../../../../icones/specialisations/scourge.png" alt="Fléau" width="24"> Fléau : [Heal Alacrity Scourge](https://snowcrows.com/builds/raids/necromancer/heal-alacrity-scourge-staff-dagger-warhorn) | 11/11/2026 |
| 2 | DPS célérité, condi | <img src="../../../../icones/specialisations/firebrand.png" alt="Incendiaire" width="24"> Incendiaire : [Condition Quickness Firebrand](https://snowcrows.com/builds/raids/guardian/condition-quickness-firebrand-axe-torch-pistol-pistol) | 18/11/2026 |
| 2 | DPS power, **Dissiper** | <img src="../../../../icones/specialisations/willbender.png" alt="Subjugueur" width="24"> Subjugueur : [Power Willbender](https://snowcrows.com/builds/raids/guardian/power-willbender-spear-greatsword) | 21/11/2026 |
| 2 | DPS power | <img src="../../../../icones/specialisations/ritualist.png" alt="Ritualiste" width="24"> Ritualiste : [Power Ritualist](https://snowcrows.com/builds/raids/necromancer/power-ritualist-greatsword-spear) | 18/12/2026 |
| 2 | DPS power | <img src="../../../../icones/specialisations/harbinger.png" alt="Augure" width="24"> Augure : [Power Harbinger](https://snowcrows.com/builds/raids/necromancer/power-harbinger-greatsword-spear) | 12/11/2026 |

## Récompenses et succès

| | Récompense |
|---|---|
| <img src="images/objet-eclat-de-magnetite.png" alt="Éclat de magnétite" width="32"> | 8 Éclats de magnétite |
| <img src="images/objet-malle-du-surveillant-mursaat.png" alt="Malle du surveillant mursaat" width="32"> | Malle du surveillant mursaat |
| <img src="images/monnaie-piece-d-or.png" alt="Pièce d'or" width="32"> | 2 pièces d'or |
| <img src="images/monnaie-karma.png" alt="Karma" width="32"> | 10k karma |
| | Un équipement exotique au hasard |
| <img src="images/objet-coffre-de-gants-de-l-obeissant.png" alt="Coffre de gants de l'obéissant" width="32"> | Par chance : Coffre de gants de l'obéissant |
| <img src="images/objet-grand-arc-de-mediateur-assaillant.png" alt="Grand arc de médiateur assaillant" width="32"> | Par chance : arc long de l'Arbitre, en quatre variantes de statistiques |
| <img src="images/objet-mini-surveillant-mursaat.png" alt="Mini-surveillant mursaat" width="32"> <img src="images/objet-mini-oeil-de-janthir.png" alt="Mini-œil de Janthir" width="32"> | Par chance : Mini-surveillant mursaat, Mini-œil de Janthir |

**Succès**

| | Succès | Condition | Points | Point de maîtrise |
|---|---|---|---|---|
| <img src="images/succes-bastion-du-penitent.png" alt="Succès de l'aile" width="32"> | **Ce n'est qu'un jeu** | Vaincre le Surveillant. | 10 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> | <img src="../../../../icones/divers/mastery-point-heart-of-thorns.png" alt="Point de maîtrise Heart of Thorns" width="28"> Heart of Thorns (HoT) |
| <img src="images/succes-bastion-du-penitent.png" alt="Succès de l'aile" width="32"> | **En affinité** | Le vaincre avec la particule de défi active. | 15 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> | titre « Engagé » |
| <img src="images/succes-bastion-du-penitent.png" alt="Succès de l'aile" width="32"> | **Mentor de raid : Surveillant mursaat** | Atteindre 1000 points d'assistance en battant le boss avec des joueurs qui ne l'ont jamais vaincu, ou pas encore cette semaine (moins de points). | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |

## Sources, crédits des images et date de mise à jour

**Sources**

- Guild Wars 2 Wiki : [Mursaat Overseer](https://wiki.guildwars2.com/wiki/Mursaat_Overseer) (révision 3113679 du 4 mars 2026), [Bastion of the Penitent](https://wiki.guildwars2.com/wiki/Bastion_of_the_Penitent) (révision 3222488 du 1er décembre 2026), dont les plans des pointes et des cases bleues, redessinés ici
- Wiki français : [Surveillant mursaat](https://wiki-fr.guildwars2.com/wiki/Surveillant_mursaat), [Bastion du pénitent](https://wiki-fr.guildwars2.com/wiki/Bastion_du_pénitent)
- GuildJen : [Bastion of the Penitent – Wing 4 Raid Guide](https://guildjen.com/bastion-of-the-penitent-wing-4-raid-guide/), mis à jour le 24 août 2025 (reformulé, aucune image reprise)
- Snow Crows : [guide du Surveillant mursaat](https://snowcrows.com/guides/raids/bastion-penitent/mursaat-overseer) et [builds de raid](https://snowcrows.com/builds/raids)
- API officielle de Guild Wars 2 : noms français des skills, objets et succès

**Images** : Guild Wars 2, © ArenaNet, LLC. Tous droits réservés. Icônes issues de l'[API officielle](https://wiki.guildwars2.com/wiki/API:Main) et du [Guild Wars 2 Wiki](https://wiki.guildwars2.com). Capture issue du wiki : [Surveillant mursaat](https://wiki.guildwars2.com/wiki/File:Mursaat_Overseer.jpg). Fond des schémas : carte officielle du jeu (service de tuiles de l'API). Les schémas sont des dessins ajoutés sur des images du jeu ; ils ne sont pas officiels.

**Dernière mise à jour** : 23 décembre 2026. Suivi de la fiche : [page de statut](statut.md).
