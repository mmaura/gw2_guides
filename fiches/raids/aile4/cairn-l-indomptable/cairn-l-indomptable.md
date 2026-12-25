# Cairn l'Indomptable (Cairn the Indomitable)

Premier boss de l'aile 4, le Bastion du pénitent (Bastion of the Penitent). Fiche en mode normal et en mode défi, à jour au 23 décembre 2026. Les mots suivis d'un astérisque (\*) sont des traductions non officielles, expliquées dans la [page de statut](statut.md), avec ce qui reste à vérifier ou à fournir.

# Présentation

## Fiche rapide

<img src="images/portrait-cairn.jpg" alt="Cairn l'Indomptable, assemblage de cristaux rouges et noirs" width="360">

| | |
|---|---|
| **Aile et position** | Aile 4, Bastion du pénitent, 1er boss sur 4 |
| **Points de vie** | 20M, en mode normal comme en mode défi |
| **Enrage** | 8 minutes ; ensuite, plus rien ne retire Fardeau invisible |
| **DPS d'escouade minimal** | environ 41,7k (calcul : PV divisés par 480 s) |
| **Barre de défiance** | grisée : elle ne se brise pas |
| **Tank** | aucun ; Cairn vise le joueur le plus éloigné |
| **Phases** | 1 seule, avec de nouvelles attaques et un cycle qui repart à 75, 50 et 25 % |
| **Mode défi** | oui |

## Mécaniques clés à retenir

1. <img src="../../../../icones/divers/celestial-dash.png" alt="Ruement céleste" width="24"> **Ruement céleste**\* : la touche d'action spéciale. C'est l'outil qui rattrape presque toutes les erreurs.
2. <img src="../../../../icones/divers/shared-agony.png" alt="Agonie partagée" width="24"> **Agonie partagée** : le joueur marqué garde son cercle rouge loin des autres.
3. <img src="../../../../icones/divers/wrath.png" alt="Manipulation spatiale" width="24"> **Cercles verts** : y entrer, ou encaisser l'attaque avec de la Stabilité.
4. **La rune du centre** : à l'intérieur, les éclats de Cairn ne touchent personne.

## Composition du groupe

### Rôles de base

**2 heals, 8 DPS (dont 2 qui donnent alacrité ou célérité).**

Une seule cible, une seule phase, aucun moment où elle disparaît : les altérations y donnent leur pleine mesure. Un troisième soigneur reste raisonnable pour un groupe qui débute, car le temps n'est pas serré.

### Rôles spécifiques

| Rôle | Nombre | Tâche |
|---|---|---|
| **Porteurs d'Agonie** | 3 au maximum | Se placer sur trois côtés de la rune, sans toucher personne. |
| **Stabilité** | 1 ou 2 | Couvrir tout le groupe juste avant chaque Manipulation spatiale. |
| **Appât** (facultatif) | 1 | Rester loin de Cairn, à l'opposé du groupe, pour attirer ses attaques. |

Skills utiles :

- **Stabilité** <img src="../../../../icones/effets/stability.png" alt="Stabilité" width="24"> Stabilité : <img src="../../../../icones/skills/stand-your-ground.png" alt="« Tenez bon ! »" width="24"> « Tenez bon ! » (Gardien), <img src="../../../../icones/skills/inspiring-reinforcement.png" alt="Renforcement mobilisateur" width="24"> Renforcement mobilisateur (Revenant).
- **Contre les éclats** : blocages et destruction de projectiles. **Aucun renvoi** : pas de <img src="../../../../icones/skills/wall-of-reflection-9251.png" alt="Mur de renvoi" width="24"> Mur de renvoi ni de <img src="../../../../icones/skills/feedback.png" alt="Rétroaction" width="24"> Rétroaction. Un éclat renvoyé projette vos alliés.
- **Maîtrise** Principes du deltaplane : obligatoire pour atteindre la plate-forme.

# Boss

## Description

<img src="images/decor-arene.jpg" alt="La plate-forme ronde de Cairn, suspendue par des chaînes" width="620">

L'arène est un disque sans rebord, tenu par des chaînes au-dessus d'un gouffre. Une rune est gravée au centre. Si elle ne se voit pas, augmenter le réglage graphique des shaders.

![Schéma : groupe au nord de la rune, trois porteurs d'Agonie sur les autres côtés ; à droite, position de la lame selon la vie de Cairn](images/schema-placement.jpg)

*Schéma dessiné sur une image du jeu (© ArenaNet).*

**Début du combat.** Passer sous la cascade donne le Ruement céleste : un bond de 1,2k de portée, qui esquive tout pendant le trajet. Cairn n'apparaît qu'après une conversation avec Glenna, restée à l'entrée. L'escouade peut donc attendre sur la plate-forme pendant qu'un joueur va lui parler puis la rejoint.

**Marqueurs conseillés** : un au nord de la rune pour le groupe, un à l'est, au sud et à l'ouest pour l'Agonie.

## Skills

| Icône | Skill | Effet | Signal visuel | Réaction |
|---|---|---|---|---|
| <img src="../../../../icones/divers/unseen-burden.png" alt="Fardeau invisible" width="32"> | **Fardeau invisible** (Unseen Burden) | Une charge par seconde. Chaque charge ralentit de 1 %, jusqu'à 99. | Le personnage marche de moins en moins vite. | Esquives, Ruement céleste et skills de déplacement gardent leur vitesse. Un cercle vert réussi retire 25 charges. |
| <img src="../../../../icones/divers/bolt-break.png" alt="Impact" width="32"> | **Impact**, puis **Nuée de météores** (Meteor Swarm) | Deux coups de bras, puis un éventail d'éclats qui repoussent et ajoutent des charges de Fardeau. | Le bras gauche part en arrière. | Rester dans la rune. Dehors : bloquer ou esquiver. |
| <img src="../../../../icones/divers/shared-agony-skill.png" alt="Agonie partagée" width="32"> | **Agonie partagée** (Shared Agony) | Dure 1 minute. Le porteur perd 10 % de sa vie toutes les 3 s. Les trois alliés les plus proches dans son cercle perdent 25, 50 et 75 %. Plusieurs cercles se cumulent. À terre, le porteur ne blesse plus personne. | <img src="images/signal-agonie.jpg" alt="Schéma : un joueur entouré d'un grand cercle rouge, le groupe à l'écart" width="170"><br>Grand cercle rouge qui suit le joueur. | S'écarter, sans quitter la portée des soins. |
| <img src="../../../../icones/divers/bud-of-the-pale-tree.png" alt="Déplacement" width="32"> | **Déplacement** (Displacement) | Téléporte à un endroit au hasard, parfois au bord du vide. | <img src="images/signal-deplacement.jpg" alt="Schéma : trois petits cercles sombres à bord orange près de Cairn" width="170"><br>Trois cercles près de Cairn, toutes les 4 s. Ils agissent après 2 s. Bord de l'écran jaune si l'on est dedans. | Un pas de côté, une esquive ou un blocage. Téléporté : revenir aussitôt avec le Ruement céleste. |
| <img src="../../../../icones/divers/wrath.png" alt="Manipulation spatiale" width="32"> | **Manipulation spatiale** (Spatial Manipulation) | Gros dégâts, joueur soulevé et 25 charges de Fardeau pour qui n'est pas dans un cercle valide. | <img src="images/signal-cercles-verts.jpg" alt="Schéma : deux cercles verts avec les orbes qui indiquent le nombre de joueurs" width="170"><br>Cairn se ramasse, des cercles verts apparaissent. | Voir ci-dessous. |
| <img src="../../../../icones/divers/mantra-of-recovery.png" alt="Énergie" width="32"> | **Renforcement d'énergie** (Energy Surge) | Cairn traverse l'arène en cinq bonds et repousse ceux qui sont sur sa route. | Une flèche à ses pieds montre la direction. | Rester au centre jusqu'à son retour, puis rejoindre un cercle. |
| <img src="../../../../icones/divers/throw-balloon.png" alt="Balayage orbital" width="32"> | **Balayage orbital** (Orbital Sweep) | Un long bras de jade fait le tour de l'arène et projette au loin. | <img src="images/signal-balayage.jpg" alt="Schéma : lame bleue qui tourne dans le sens antihoraire" width="170"><br>Le bras s'allonge et s'abat au sol. | Attendre la lame et l'esquiver. Elle fait un peu plus d'un tour : prévoir une esquive **et** le Ruement céleste. |
| <img src="../../../../icones/divers/tailor-icon-white.png" alt="Onde de gravité" width="32"> | **Onde de gravité** (Gravity Wave), sous 25 % | Trois ondes qui repoussent vers le bord. | <img src="images/signal-onde.jpg" alt="Schéma : trois ondes sombres autour de Cairn" width="170"><br>Vagues noires qui partent du centre. | Collé à Cairn, on ne risque rien. Sinon, esquiver **vers** lui. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Aura cosmique** (Cosmic Aura) | Dégâts faibles et constants sur tous. | | Soins de zone. |

**Les trois sortes de cercles verts**

| Quand | Joueurs nécessaires | Délai |
|---|---|---|
| Après 1 à 4 enchaînements | le nombre d'orbes au-dessus du cercle : 1, 2 ou 4 | 6 s |
| Après Renforcement d'énergie | un seul suffit ; au-dessus de 50 %, il y en a toujours un au centre | 3 s |
| Après Balayage orbital | un seul suffit | 3 s |

**Avec ou sans cercles ?** Beaucoup d'escouades les ignorent : avec <img src="../../../../icones/effets/stability.png" alt="Stabilité" width="24"> Stabilité, on n'est pas soulevé et on continue de frapper. Il faut alors des soins solides et accepter d'être très lent. Un groupe qui apprend a intérêt à prendre les petits et moyens cercles, et à oublier ceux à quatre orbes.

## Déroulé par phase

Le cycle est toujours le même : cercles numérotés, attaques, Renforcement d'énergie, cercles, attaques, Balayage orbital, cercles, attaques. Il repart de zéro à 75, 50 et 25 %.

![Schéma : place des cercles verts numérotés selon la vie de Cairn](images/schema-cercles.jpg)

*Schéma dessiné sur une image du jeu (© ArenaNet).*

| Moment | Ce qui se passe |
|---|---|
| **Départ** | Un enchaînement, puis les premiers cercles. Tout le groupe peut prendre celui du nord. |
| **7:37** | Première Agonie sur le joueur le plus éloigné, puis une toutes les 20 s. Quand un quatrième joueur est marqué, le plus ancien porteur est libéré. |
| **À chaque palier** | La lame change de point de départ : sud, puis est, nord et ouest. |
| **Sous 25 %** | L'Onde de gravité suit parfois le Balayage. Se serrer contre Cairn. |

## Stratégie

### Consignes communes

- **Vivre dans la rune.** C'est la seule zone sûre contre la Nuée, et les avantages y arrivent à tout le monde.
- **Garder le Ruement céleste en réserve.** Sa recharge est courte (5 s) : l'utiliser souvent, mais pas à l'approche d'un cercle vert ou de la lame. Visé sous ses pieds, il sert d'esquive simple.
- **Agonie et cercles** : un porteur prend un cercle à une orbe, seul, au dernier moment. Deux porteurs dans le même cercle cumulent leurs dégâts.
- **Ne pas sacrifier un allié au DPS** : chaque mort rend la fin, la partie la plus dure, plus difficile à soigner.

### Consignes par rôle

| Rôle | Consignes |
|---|---|
| **Soigneurs** | Rester avec le groupe plutôt que d'aller chercher l'Agonie, sauf si c'est convenu : le premier marqué est souvent un soigneur volontaire. |
| **Porteurs d'Agonie** | Annoncer son côté de rune. Ne jamais traverser le groupe. |
| **Stabilité** | Compter les enchaînements de Cairn : les cercles arrivent après le quatrième au plus tard. Lancer la Stabilité quand il se ramasse, pas avant. |
| **Appât** | Se placer au bord, face à Cairn et loin des autres. Choisir un build qui se soigne seul : l'Agonie revient souvent sur le joueur le plus éloigné. |
| **DPS** | Regarder ses pieds : les cercles orange se confondent avec les effets du combat. |

## Erreurs fréquentes

- **Garder un skill qui renvoie les projectiles.** Le groupe est projeté alors qu'il se croyait à l'abri.
- **Courir vers un cercle pendant les bonds de Cairn.** Il vous percute en chemin.
- **Se faire téléporter, puis marcher.** Avec 60 charges de Fardeau, la Nuée arrive avant vous.
- **Prendre un cercle à quatre orbes à trois.** Il ne protège personne.

# Mode défi

## Différences avec le mode normal

- <img src="../../../../icones/divers/countdown.png" alt="Compte à rebours" width="24"> Compte à rebours\* : sans Ruement céleste pendant 10 s, il part tout seul, à portée maximale, droit devant le personnage.
- À 99 charges de Fardeau invisible, le joueur est **pétrifié** : seul le Ruement céleste fonctionne encore.
- Les points de vie ne changent pas.

## Adaptations de la stratégie

- Lancer le Ruement à ses pieds à chaque recharge, comme un skill de rotation.
- Regarder vers le centre de l'arène : en cas d'oubli, le bond ne mène pas dans le vide.
- Prendre les cercles verts. Les ignorer finit en pétrification.
- Le joueur resté avec Glenna active la particule de défi juste avant de planer vers l'arène. Ceux qui y sont déjà doivent aussitôt utiliser le Ruement, sans attendre l'arrivée de Cairn.
- Prévenir les porteurs d'Agonie : un bond oublié peut les envoyer au milieu du groupe.

# Annexes

## Sous-groupes et builds conseillés

Composition proposée pour cette fiche. Les builds viennent de Snow Crows, avec la date de mise à jour affichée par le site.

| Sous-groupe | Rôle | Build | Mis à jour le |
|---|---|---|---|
| 1 | Heal célérité, **Stabilité** | <img src="../../../../icones/specialisations/firebrand.png" alt="Incendiaire" width="24"> Incendiaire : [Heal Quickness Firebrand](https://snowcrows.com/builds/raids/guardian/heal-quickness-firebrand-staff-axe-shield) | 11/12/2026 |
| 1 | DPS alacrité, condi | <img src="../../../../icones/specialisations/scourge.png" alt="Fléau" width="24"> Fléau : [Condition Alacrity Scourge](https://snowcrows.com/builds/raids/necromancer/condition-alacrity-scourge-scepter-torch-pistol) | 15/11/2026 |
| 1 | DPS condi | <img src="../../../../icones/specialisations/firebrand.png" alt="Incendiaire" width="24"> Incendiaire : [Condition Firebrand](https://snowcrows.com/builds/raids/guardian/condition-firebrand-axe-torch-pistol-pistol) | 15/11/2026 |
| 1 | DPS condi | <img src="../../../../icones/specialisations/virtuoso.png" alt="Virtuose" width="24"> Virtuose : [Condition Virtuoso](https://snowcrows.com/builds/raids/mesmer/condition-virtuoso-dagger-sword-pistol) | 01/12/2026 |
| 1 | DPS condi | <img src="../../../../icones/specialisations/willbender.png" alt="Subjugueur" width="24"> Subjugueur : [Condition Willbender](https://snowcrows.com/builds/raids/guardian/condition-willbender-pistol-torch-pistol) | 05/12/2026 |
| 2 | Heal alacrité | <img src="../../../../icones/specialisations/scourge.png" alt="Fléau" width="24"> Fléau : [Heal Alacrity Scourge](https://snowcrows.com/builds/raids/necromancer/heal-alacrity-scourge-staff-dagger-warhorn) | 11/11/2026 |
| 2 | DPS célérité, condi, **Stabilité** | <img src="../../../../icones/specialisations/firebrand.png" alt="Incendiaire" width="24"> Incendiaire : [Condition Quickness Firebrand](https://snowcrows.com/builds/raids/guardian/condition-quickness-firebrand-axe-torch-pistol-pistol) | 18/11/2026 |
| 2 | DPS condi | <img src="../../../../icones/specialisations/harbinger.png" alt="Augure" width="24"> Augure : [Condition Harbinger](https://snowcrows.com/builds/raids/necromancer/condition-harbinger-pistol-torch-scepter-dagger) | 12/11/2026 |
| 2 | DPS condi | <img src="../../../../icones/specialisations/berserker.png" alt="Berserker" width="24"> Berserker : [Condition Berserker](https://snowcrows.com/builds/raids/warrior/condition-berserker-longbow-sword-torch) | 24/11/2026 |
| 2 | DPS condi | <img src="../../../../icones/specialisations/weaver.png" alt="Tissesort" width="24"> Tissesort : [Condition Weaver](https://snowcrows.com/builds/raids/elementalist/condition-weaver-scepter-warhorn) | 05/12/2026 |

## Récompenses et succès

| | Récompense |
|---|---|
| <img src="images/objet-eclat-de-magnetite.png" alt="Éclat de magnétite" width="32"> | 8 Éclats de magnétite |
| <img src="images/objet-malle-de-cairn.png" alt="Malle de Cairn" width="32"> | Malle de Cairn |
| <img src="images/monnaie-piece-d-or.png" alt="Pièce d'or" width="32"> | 2 pièces d'or |
| <img src="images/monnaie-karma.png" alt="Karma" width="32"> | 10k karma |
| | Un équipement exotique au hasard |
| <img src="images/objet-pistolet-indomptable-assaillant.png" alt="Pistolet indomptable assaillant" width="32"> <img src="images/objet-glaive-indomptable-assaillant.png" alt="Glaive indomptable assaillant" width="32"> | Par chance : pistolet ou épée de Cairn, en quatre variantes de statistiques |
| <img src="images/objet-mini-cairn-l-indomptable.png" alt="Mini-Cairn l'Indomptable" width="32"> | Par chance : Mini-Cairn l'Indomptable |

**Succès**

| | Succès | Condition | Points | Point de maîtrise |
|---|---|---|---|---|
| <img src="images/succes-bastion-du-penitent.png" alt="Succès de l'aile" width="32"> | **Effraction** | Vaincre Cairn. | 10 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> | <img src="../../../../icones/divers/mastery-point-heart-of-thorns.png" alt="Point de maîtrise Heart of Thorns" width="28"> Heart of Thorns (HoT) |
| <img src="images/succes-bastion-du-penitent.png" alt="Succès de l'aile" width="32"> | **Trêve de galéjades** | Le vaincre avec la particule de défi active. | 15 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |
| <img src="images/succes-bastion-du-penitent.png" alt="Succès de l'aile" width="32"> | **Mentor de raid : Cairn** | Atteindre 1000 points d'assistance en battant le boss avec des joueurs qui ne l'ont jamais vaincu, ou pas encore cette semaine (moins de points). | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |

## Sources, crédits des images et date de mise à jour

**Sources**

- Guild Wars 2 Wiki : [Cairn the Indomitable](https://wiki.guildwars2.com/wiki/Cairn_the_Indomitable) (révision 3113678 du 4 mars 2026), [Bastion of the Penitent](https://wiki.guildwars2.com/wiki/Bastion_of_the_Penitent) (révision 3222488 du 1er décembre 2026), dont les plans des cercles verts, redessinés ici
- GuildJen : [Bastion of the Penitent – Wing 4 Raid Guide](https://guildjen.com/bastion-of-the-penitent-wing-4-raid-guide/), mis à jour le 24 août 2025 (reformulé, aucune image reprise)
- Snow Crows : [guide de Cairn](https://snowcrows.com/guides/raids/bastion-penitent/cairn-the-indomitable) et [builds de raid](https://snowcrows.com/builds/raids)
- Hardstuck : [Cairn the Indomitable](https://hardstuck.gg/gw2/guides/w4-bastion-of-the-penitent/cairn-the-indomitable/)
- Wiki français : [Ruement céleste](https://wiki-fr.guildwars2.com/wiki/Ruement_céleste), pour le nom du skill
- API officielle de Guild Wars 2 : noms français des skills, objets et succès

**Images** : Guild Wars 2, © ArenaNet, LLC. Tous droits réservés. Icônes issues de l'[API officielle](https://wiki.guildwars2.com/wiki/API:Main) et du [Guild Wars 2 Wiki](https://wiki.guildwars2.com). Captures issues du wiki : [Cairn](https://wiki.guildwars2.com/wiki/File:Cairn_the_Indomitable.jpg), [arène](https://wiki.guildwars2.com/wiki/File:Cairn_the_Indomitable_Arena.jpg). Fond des schémas : carte officielle du jeu (service de tuiles de l'API). Les schémas sont des dessins ajoutés sur des images du jeu ; ils ne sont pas officiels.

**Dernière mise à jour** : 23 décembre 2026. Suivi de la fiche : [page de statut](statut.md).
