# Cour du vieux Lion (Old Lion's Court)

Strike du jeu de base contre le Triumvirat, trois automates de Scarlet Bruyère : les prototypes Vermillon (Vermilion), Arsénite (Arsenite) et Indigo. Le jeu l'appelle « combat de raid » depuis février 2026. Fiche en mode normal et en mode défi, à jour au 27 décembre 2026. Les mots suivis d'un astérisque (\*) sont des traductions non officielles.

# Présentation

## Fiche rapide

<img src="images/portrait-vermillon.jpg" alt="Prototype Vermillon, rouge, armé d'un marteau" width="180"> <img src="images/portrait-arsenite.jpg" alt="Prototype Arsénite, vert, armé d'un espadon" width="180"> <img src="images/portrait-indigo.jpg" alt="Prototype Indigo, bleu, armé d'un bâton" width="180">

| | Mode normal | Mode défi |
|---|---|---|
| **Combat** | Strike à trois boss, jeu de base | Le même, plus long |
| **Difficulté** | 4, sur une échelle du wiki qui va jusqu'à 5 | erreurs nettement plus punies |
| **Points de vie** | 14,16M par prototype, soit 42,47M | 23,59M par prototype, soit 70,78M |
| **Enrage** | aucun | 13 minutes, puis mort de toute l'escouade |
| **DPS d'escouade minimal** | aucun | environ 90,7k (calcul : 70,78M en 780 s, sans temps mort) |
| **Barre de défiance** | 1,8k par prototype | 3,6k par prototype |
| **Tank** | le joueur le plus proche à l'arrivée du prototype ; un pour Vermillon, un pour Arsénite | identique |
| **Phases** | 4, séparées par des énigmes à 80, 40 et 10 % | 3 ; énigmes à 100, 60 et 20 % |

## Mécaniques clés à retenir

1. <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="24"> **Zones mortelles** : chaque prototype couvre l'arène d'une zone qui tue d'un coup. Briser sa barre de défiance échange les côtés sûr et mortel.
2. <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="24"> **Énigmes** : les trois zones arrivent ensemble et une seule barre est la bonne. En mode normal, l'ordre est fixe : **Arsénite, Vermillon, Indigo**.
3. <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="24"> **Horizon double** : se placer du côté que montrent *ses propres* flèches blanches, qui change à chaque fois.
4. <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="24"> **Éther bouillonnant** : poser les flaques au bord de l'arène.

## Composition du groupe

### Rôles de base

**2 heals, 8 DPS (dont 2 tanks aux moments à deux prototypes).** Beaucoup de contrôles pour les énigmes. Les trois boss n'infligent aucune altération : les gros soins directs comptent plus que la purification.

### Rôles spécifiques

| Rôle | Nombre | Tâche |
|---|---|---|
| **Tank de Vermillon** | 1 | Prend le marqueur rouge <img src="../../../../icones/divers/fixated-red.png" alt="Fixé par Vermillon" width="24">. Longe le bord pour y laisser les flaques. Un support ou un joueur résistant. |
| **Tank d'Arsénite** | 1 | Prend le marqueur vert <img src="../../../../icones/divers/fixated-green.png" alt="Fixé par Arsénite" width="24">. Tient le boss loin des deux autres. |
| **Cible des lames** | 1 | Reste le joueur le plus éloigné d'Arsénite, au bord, pour y attirer la flaque. |
| **Meneur** | 1 | Ni tank ni cible des lames : porte un marqueur sur la tête, annonce la barre à briser et le refuge. |

Skills utiles :

- **Tous** : des contrôles gardés pour les énigmes, et <img src="../../../../icones/effets/superspeed.png" alt="Super vitesse" width="24"> Super vitesse, un bond ou une téléportation pour gagner le refuge.
- **Tank de Vermillon** : des blocages, pour encaisser le marteau.
- **Cible des lames** : deux esquives, ou une téléportation comme <img src="../../../../icones/skills/blink-10200.png" alt="Clignement" width="24"> Clignement (Envoûteur), pour traverser une flaque.

# Trash / préliminaires

## Description

Aucun ennemi avant les boss.

**Entrée**

- Avoir un personnage de niveau 80, dans une escouade en mode raid (10 joueurs). Aucune extension ni aucun chapitre d'histoire n'est exigé.
- Passer par la pierre de la Cour du Lion, à l'Arche du Lion (au sud du point de passage du Forum des commerçants), par la pierre ou Lyra à la Pierre Arborea, ou par le portail des raids de l'Aérodrome de l'Arche du Lion.
- La session rapide peut aussi tomber sur ce combat, en mode normal.

**Départ** : pour le mode défi, activer la Particule de défi avant tout. Le combat s'ouvre quand on entre dans le cercle.

L'heure du jeu à la création de l'instance décide du jour ou de la nuit, pour tout le combat.

# Boss

## Description

![Schéma de l'arène : Vermillon tenu au bord, flaques derrière lui, escouade côté fontaine](images/schema-arene.jpg)

*Schéma dessiné sur la carte officielle (© ArenaNet).*

<img src="images/capture-triumvirat.jpg" alt="De gauche à droite : les prototypes Indigo, Vermillon et Arsénite devant la Cour du Lion en ruine" width="620">

Place ronde autour de la fontaine détruite. Le bord sert de réserve pour les flaques, le centre doit rester libre : Indigo s'y pose et n'en bouge plus.

**Règles communes aux trois prototypes**

- **Ordre** : on attaque toujours Vermillon, puis Arsénite, puis Indigo. Les autres ont <img src="../../../../icones/divers/ley-energy-shield.png" alt="Bouclier tellurique" width="24"> Bouclier tellurique\* et ne prennent aucun dégât.
- **Fixé** : un prototype suit le joueur le plus proche au moment où il devient attaquable. Un son et un losange de sa couleur le signalent (<img src="../../../../icones/divers/fixated-red.png" alt="Fixé par Vermillon" width="24"> <img src="../../../../icones/divers/fixated-green.png" alt="Fixé par Arsénite" width="24"> <img src="../../../../icones/divers/fixated-blue.png" alt="Fixé par Indigo" width="24">). Si ce joueur tombe à terre, le plus proche prend le relais.
- **Impossible à semer** : le joueur fixé est <img src="../../../../icones/effets/revealed.png" alt="Révélé" width="24"> Révélé, et le prototype copie sa <img src="../../../../icones/effets/swiftness.png" alt="Rapidité" width="24"> Rapidité et sa <img src="../../../../icones/effets/superspeed.png" alt="Super vitesse" width="24"> Super vitesse.
- **Barre brisée** : en plus d'inverser la zone, elle donne <img src="../../../../icones/divers/unblockable-effect.png" alt="Bouclier déréglé" width="24"> Bouclier déréglé\*. Le prototype sera <img src="../../../../icones/effets/stun.png" alt="Étourdissement" width="24"> étourdi et <img src="../../../../icones/effets/exposed.png" alt="Exposé" width="24"> Exposé\* dès qu'il redeviendra attaquable.

**Marqueurs conseillés** : aucun repère fixe au sol n'est utile ; un seul marqueur, sur la tête du meneur.

## Skills

### Zones mortelles

![Schéma des trois zones mortelles quand la barre est intacte](images/schema-zones-barre-intacte.jpg)

![Schéma des trois zones mortelles une fois la barre brisée](images/schema-zones-barre-brisee.jpg)

| Icône | Skill | Zone mortelle | Barre brisée |
|---|---|---|---|
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Spaghettification**, de Vermillon | Toute l'arène, sauf un disque de rayon 600 autour de lui | Le disque devient mortel, le reste est sûr |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Dysapoptose** (Dysapoptosis), d'Arsénite | Une moitié de l'arène, celle à sa gauche | L'autre moitié |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Ultimatum foudroyant** (Thundering Ultimatum), d'Indigo | Tout, sauf un cône de 120° dans son dos | Le cône dans son dos |

- **Rien ne sauve** dans la zone : ni blocage, ni esquive, ni invulnérabilité, ni « Reprenez-vous ! ».
- **Délai** : environ 10 s quand un seul prototype agit, environ 20 s pendant une énigme. Briser la barre ne raccourcit pas ce délai.
- **Hors énigme, briser ou attendre ?** Une barre brisée au dernier moment tue ceux qui étaient déjà à l'abri. La briser vite, ou pas du tout, contrôles légers compris.

### Attaques communes

| Icône | Skill | Effet | Signal visuel | Réaction |
|---|---|---|---|---|
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Panache d'échappement** (Exhaust Plume) | Mort immédiate au point d'atterrissage d'un prototype. | <img src="images/signal-panache-d-echappement.jpg" alt="Schéma : petit cercle orange où un prototype va se poser" width="170"> | Quitter le cercle. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Éther bouillonnant** (Boiling Aether) | Flaque qui grandit pendant 10 s, jusqu'à un rayon de 320. Dégâts faibles, puis élevés une fois pleine. Dure 1 minute. | <img src="images/signal-ether-bouillonnant.jpg" alt="Schéma : une petite flaque qui devient un grand disque rouge" width="170"><br>Un son l'annonce. | La poser au bord ou dans une autre flaque. La quitter avant qu'elle soit pleine. |

Chaque prototype laisse sa flaque à la fin de sa première suite d'attaques, puis **une fois sur deux**.

### Vermillon : le marteau

| Icône | Skill | Effet | Signal visuel | Réaction |
|---|---|---|---|---|
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Horizon double** (Dual Horizon) | Anneau autour du boss. Le toucher : gros dégâts, 1 <img src="../../../../icones/effets/exposed.png" alt="Exposé" width="24"> Exposé\* (1 min), puis attraction ou repoussement au hasard. L'intérieur donne <img src="../../../../icones/divers/tidal-torment.png" alt="Tourment résiduel" width="24"> Tourment résiduel, l'extérieur <img src="../../../../icones/divers/ergo-shear.png" alt="Cisaillement d'erg" width="24"> Cisaillement d'erg. | <img src="images/signal-horizon-double.jpg" alt="Schéma : un anneau orange, flèches blanches vers l'intérieur ou l'extérieur" width="170"><br>Environ 4 s. | Suivre ses propres flèches : la première fois, les deux côtés sont bons, ensuite c'est toujours le côté opposé au précédent. Un joueur fixé n'a pas de flèches et peut l'ignorer, sauf l'anneau. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Vague gravitationnelle** (Gravitational Wave) | Une onde par joueur mal placé : gros dégâts à tous et 1 <img src="../../../../icones/effets/exposed.png" alt="Exposé" width="24"> Exposé\*. Ne s'évite pas. | L'onde part du boss. | Réussir Horizon double. Sinon, gros soins. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Mandrin massif** (Mass Driver), puis **Marteau gravitationnel** (Gravity Hammer) | Trois coups. Le dernier touche un disque de rayon 400 et, une fois sur deux, laisse une flaque sous le boss. | <img src="images/signal-marteau-gravitationnel.jpg" alt="Schéma : un disque orange sous Vermillon" width="170"> | Le tank tourne le boss vers l'extérieur, au bord, puis avance dès la flaque posée. |

### Arsénite : l'espadon

| Icône | Skill | Effet | Signal visuel | Réaction |
|---|---|---|---|---|
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Vortex pernicieux** (Pernicious Vortex) | Attire tout le monde pendant 5 s. Les dégâts montent en approchant ; à moins de 300, ils sont élevés et donnent 1 <img src="../../../../icones/effets/exposed.png" alt="Exposé" width="24"> Exposé\*. | <img src="images/signal-vortex-pernicieux.jpg" alt="Schéma : disque rouge autour d'Arsénite, qui attire les joueurs" width="170"><br>Des cercles défilent vers le boss. | S'éloigner en groupe. Les dégâts s'esquivent. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Lame vaporeuse toxique** (Noxious Vapor Blade), puis **Retour toxique** (Noxious Return) | La lame suit le joueur non fixé **le plus éloigné**, laisse une flaque sous lui, puis revient en touchant tout sur son passage. | <img src="images/signal-lame-vaporeuse.jpg" alt="Schéma : lien vert entre Arsénite et le joueur visé" width="170"><br>Bord de l'écran vert pour la cible. | La cible attend au bord. Le groupe quitte la ligne entre elle et le boss. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Tranchage toxique** (Toxic Slice), **Rechute** (Relapse), **Rupture** | Trois coups de plus en plus forts, devant le boss. La Rupture frappe un petit disque de rayon 180. | Un symbole au sol avant la Rupture. | Le tank tourne le boss dos au groupe. |

### Indigo : le bâton

| Icône | Skill | Effet | Signal visuel | Réaction |
|---|---|---|---|---|
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Vent crépitant** (Crackling Wind) | Repousse tout le monde. Les dégâts montent avec la distance ; au-delà de 1,1k environ, ils sont élevés et donnent 1 <img src="../../../../icones/effets/exposed.png" alt="Exposé" width="24"> Exposé\*. | <img src="images/signal-vent-crepitant.jpg" alt="Schéma : anneau rouge au loin, joueurs repoussés" width="170"><br>Des cercles défilent vers le bord. | Marcher sans arrêt vers le boss. Les dégâts s'esquivent. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Tri-éclair** (Tri-Bolt) | Trois joueurs non fixés, au hasard, portent un cercle de rayon 220 qui frappe après 2 s. | <img src="images/signal-tri-eclair.jpg" alt="Schéma : trois joueurs entourés d'un cercle orange" width="170"><br>Bord de l'écran bleu. | S'écarter un peu, sans quitter le boss. Se bloque et s'esquive. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Tribocharge**, un Tri-éclair sur deux | L'un des trois est lié à sa place. Après environ 5 s, une flaque tombe sous lui, puis il est ramené au point de départ. | <img src="images/signal-tribocharge.jpg" alt="Schéma : lien bleu entre un joueur et son point de départ" width="170"><br>Compte à rebours sur la tête. | Courir au bord et y rester : la téléportation ramène dès que la flaque est posée. |
| <img src="../../../../icones/skills/monster-skill.png" alt="icône générique des skills de monstre" width="32"> | **Statique volatile** (Volatile Static) | Éclairs sur le joueur fixé <img src="../../../../icones/divers/fixated-blue.png" alt="Fixé par Indigo" width="24">, qui sautent aux voisins ; un saut long fait plus mal. | Éclairs. | Se serrer autour du boss. |

## Déroulé par phase

Les sources comptent les phases ainsi : à chaque étape, il faut amener les trois prototypes, l'un après l'autre, au même seuil.

### Phase 1 : de 100 % à 80 %, un seul prototype

![Schéma en trois temps : Vermillon au bord, Arsénite et sa lame, Indigo et son lien](images/schema-un-prototype.jpg)

Chaque prototype se pose, lance sa zone mortelle, puis choisit sa cible et répète la même suite :

| Prototype | Suite |
|---|---|
| **Vermillon** | Horizon double, marteau avec flaque, marteau sans flaque |
| **Arsénite** | Vortex pernicieux, coups avec lame, coups sans lame |
| **Indigo** | Vent crépitant, Tri-éclair avec Tribocharge, Tri-éclair seul |

Gagner la zone sûre et laisser la barre tranquille suffit : beaucoup de groupes ne la brisent jamais ici.

### Les trois énigmes : 80 %, 40 % et 10 %

![Schéma des trois énigmes : le prototype à briser et le refuge](images/schema-enigmes.jpg)

Les trois prototypes se posent ensemble et leurs zones couvrent toute l'arène. Dès qu'une barre cède, les deux autres se verrouillent : **une seule tentative**.

| Énigme | Barre à briser | Refuge |
|---|---|---|
| **80 %** | **Arsénite** (vert) | contre Vermillon |
| **40 %** | **Vermillon** (rouge) | derrière Indigo |
| **10 %** | **Indigo** (bleu) | près de Vermillon, sur la moitié blanche de son disque |

L'orientation du schéma est un exemple. Se fier à la couleur du prototype, pas aux points cardinaux.

### Phase 2 : de 80 % à 40 %, un prototype et un renfort

On affronte encore un seul prototype, mais un autre vient par moments lancer sa zone mortelle :

| Cible | Renfort | Zone à fuir |
|---|---|---|
| **Vermillon** | Arsénite | une moitié de l'arène |
| **Arsénite** | Indigo | tout, sauf son dos |
| **Indigo** | Vermillon | tout, sauf contre lui |

- Le renfort est toujours la **cible suivante**. Une barre brisée proprement la livre donc exposée.
- Regarder le sol : le cercle d'atterrissage tue.
- Contre Indigo, choisir d'avance. Si la barre de Vermillon va céder, garder les joueurs du Tri-éclair hors du disque ; sinon, les garder dedans. La Tribocharge les y ramènera.

### Phase 3 : de 40 % à 10 %, deux prototypes

![Schéma des trois duos : garder les deux prototypes séparés](images/schema-duos.jpg)

Deux prototypes restent au sol. Le second, protégé, n'utilise que ses coups et sa flaque, sauf si les deux sont trop proches : <img src="../../../../icones/divers/spirit-energy-tracker.png" alt="Transfert d'énergie" width="24"> Transfert d'énergie\* lui rend alors Horizon double, Vortex pernicieux ou Vent crépitant.

- **Lien brun** : avertissement, on peut rester à cette distance.
- **Lien bleu** : transfert actif, les écarter aussitôt.

| Cible, avec | Placement | Renfort |
|---|---|---|
| **Vermillon**, avec Arsénite | Vermillon au bord avec le groupe, Arsénite à l'écart, plutôt vers le centre. | Indigo : amener un prototype de chaque côté du cône sûr. |
| **Arsénite**, avec Indigo | Indigo reste au centre : en éloigner Arsénite. | Vermillon : briser vite sa barre, car son disque est trop petit pour tenir deux prototypes séparés. |
| **Indigo**, avec Vermillon | Groupe sur Indigo. Vermillon loin du centre, mais à portée de soins : le Vent crépitant blesse fort son tank. | Arsénite : inutile de briser, le tank longe le bord jusqu'à la moitié sûre. |

À l'arrivée des deux prototypes, tout le monde s'écarte sauf les tanks, pour que chacun fixe le bon joueur. GuildJen situe Vermillon à l'est et Arsénite à l'ouest.

### Phase 4 : de 10 % à 0 %, les trois ensemble

- Les zones mortelles ont disparu, mais les trois prototypes attaquent.
- Tenir Vermillon et Arsénite au bord, loin l'un de l'autre et loin d'Indigo. Selon GuildJen, Vermillon arrive au nord et Arsénite au sud-ouest.
- Tuer Vermillon, puis Arsénite, puis Indigo.
- À moins de dix joueurs, une même personne peut recevoir les flaques de deux prototypes à la fois.

## Stratégie

### Consignes communes

- Rester groupé autour du meneur. Un joueur seul reçoit plus de dégâts et moins de soins.
- Garder ses contrôles pour les énigmes et compter à voix haute avant de briser.
- Ne pas copier son voisin sur Horizon double : ses flèches ne sont pas les mêmes.
- Réserver le centre aux joueurs, le bord aux flaques.

### Consignes par rôle

| Rôle | Consignes |
|---|---|
| **Tank de Vermillon** | Être le plus proche à l'arrivée. Longer le bord d'un pas après chaque flaque. Près d'Indigo, mieux vaut une flaque un peu trop au centre qu'un tank à terre. |
| **Tank d'Arsénite** | Bouger peu quand il est la cible, l'éloigner quand il est protégé. S'approcher de lui pendant le Vortex pernicieux coûte cher. |
| **Cible des lames** | Rester au bord dès qu'Arsénite frappe. Une fois la lame passée, revenir au groupe. |
| **Soigneurs** | Surveiller le tank isolé, surtout pendant Vent crépitant et Vortex pernicieux. Garder un gros soin pour les Vagues gravitationnelles. |
| **DPS** | Frapper le prototype sans bouclier. Placer les gros dégâts sur celui qui arrive étourdi après une barre brisée. |

## Erreurs fréquentes

- **Briser une barre par accident.** Le refuge devient mortel pour ceux qui s'y trouvent.
- **Toucher à la mauvaise barre pendant une énigme.** Les autres se verrouillent et il n'y a plus de refuge.
- **Suivre le groupe sur Horizon double.** Chaque erreur envoie une onde à tous.
- **Laisser les prototypes se rapprocher.** Le lien bleu déclenche une attaque de zone de plus.
- **Poser une flaque sur Indigo.** Il ne bouge pas : on ne peut plus le frapper au corps à corps.
- **Se jeter sur les prototypes à leur arrivée.** Le marqueur va au plus proche, pas forcément au tank.

# Mode défi

## Différences avec le mode normal

| | Mode normal | Mode défi |
|---|---|---|
| **Limite de temps** | aucune | 13 minutes |
| **Énigmes** | à 80, 40 et 10 %, ordre fixe | à 100, 60 et 20 %, ordre au hasard |
| **Zones des énigmes** | toujours visibles | visibles quelques secondes, puis cachées |
| **Un prototype et un renfort** | de 80 à 40 % | de 100 à 60 % |
| **Deux prototypes** | de 40 à 10 % | de 60 à 20 % |
| **Trois prototypes** | de 10 à 0 % | de 20 à 0 % |
| **Éther bouillonnant** | rayon 320, 1 minute | rayon 400, jusqu'au changement de phase |
| **Erreur sur Horizon double, Vortex pernicieux ou Vent crépitant** | dégâts et Exposé\* | en plus, 1 <img src="../../../../icones/divers/charging-energies-attack-effect.png" alt="Surpuissance" width="24"> Surpuissance pour le prototype, par joueur fautif |

<img src="../../../../icones/divers/charging-energies-attack-effect.png" alt="Surpuissance" width="24"> Surpuissance augmente les dégâts directs du prototype de 5 % par charge.

## Adaptations de la stratégie

### Résoudre une énigme au hasard

Les places relatives des prototypes suffisent : inutile de voir les zones. Le schéma des énigmes, plus haut, vaut aussi ici. Vermillon se pose toujours en premier.

| Ce que l'on voit | Barre à briser | Refuge |
|---|---|---|
| Trio serré, **Arsénite au centre** | **Vermillon** | derrière Indigo |
| Trio écarté, Arsénite **tourné vers le centre**, Vermillon dos au centre | **Arsénite** | contre Vermillon |
| Trio écarté, Arsénite **dos au centre**, Vermillon tourné vers lui | **Indigo** | moitié du disque de Vermillon |

- Chaque barre ne sert qu'une fois par essai : retenir les deux premières donne la troisième.
- Le combat commence par une énigme. On peut donc s'entraîner à la lire en relançant l'essai.

### Garder de la place

- Empiler les flaques au bord, les unes dans les autres. Elles ne partent qu'à l'énigme suivante.
- Avec la Tribocharge, viser une flaque existante : la téléportation en sort tout de suite.
- Avec la lame d'Arsénite, esquiver vers l'intérieur de la flaque au moment du choc, puis esquiver pour en sortir.
- La phase à deux prototypes est la plus dure. Y garder les gros soins et les contrôles.

### Quand briser hors des énigmes

| Renfort | Conseil de Hardstuck |
|---|---|
| **Vermillon** | Toujours briser : son petit disque force à rapprocher les autres prototypes. |
| **Indigo** | Ne pas briser, sauf urgence. Gagner vite son dos, avant l'Horizon double de Vermillon. |
| **Arsénite** | Ne pas briser, sauf pour sauver des joueurs à terre dans sa moitié. |

# Annexes

## Sous-groupes et builds conseillés

Composition proposée pour cette fiche. Les builds viennent de Snow Crows, avec la date de mise à jour affichée par le site au 27 décembre 2026.

| Sous-groupe | Rôle | Build | Mis à jour le |
|---|---|---|---|
| 1 | Heal célérité, tank de Vermillon | <img src="../../../../icones/specialisations/firebrand.png" alt="Incendiaire" width="24"> Incendiaire : [Heal Quickness Firebrand](https://snowcrows.com/builds/raids/guardian/heal-quickness-firebrand-staff-axe-shield) | 11/12/2026 |
| 2 | Heal alacrité, **Super vitesse** | <img src="../../../../icones/specialisations/tempest.png" alt="Cataclyste" width="24"> Cataclyste : [Heal Alacrity Tempest](https://snowcrows.com/builds/raids/elementalist/heal-alacrity-tempest-dagger-warhorn) | 26/06/2025 |
| 1 et 2 | DPS power | <img src="../../../../icones/specialisations/dragonhunter.png" alt="Draconnier" width="24"> Draconnier : [Power Dragonhunter](https://snowcrows.com/builds/raids/guardian/power-dragonhunter-virtues-spear-greatsword) | 05/12/2026 |
| 1 et 2 | DPS power | <img src="../../../../icones/specialisations/ritualist.png" alt="Ritualiste" width="24"> Ritualiste : [Power Ritualist](https://snowcrows.com/builds/raids/necromancer/power-ritualist-greatsword-spear) | 18/12/2026 |
| 1 et 2 | DPS power | <img src="../../../../icones/specialisations/willbender.png" alt="Subjugueur" width="24"> Subjugueur : [Power Willbender](https://snowcrows.com/builds/raids/guardian/power-willbender-spear-greatsword) | 21/11/2026 |
| 1 et 2 | DPS power | <img src="../../../../icones/specialisations/virtuoso.png" alt="Virtuose" width="24"> Virtuose : [Power Virtuoso](https://snowcrows.com/builds/raids/mesmer/power-virtuoso-spear-greatsword) | 01/12/2026 |

Compter quatre DPS par sous-groupe. L'un d'eux, à l'aise en survie, tient Arsénite.

## Récompenses et succès

| | Récompense, à chaque victoire |
|---|---|
| <img src="images/objet-eclat-de-magnetite.png" alt="Éclat de magnétite" width="32"> | 14 Éclats de magnétite |

S'y ajoute un Grand coffre de raid\*, une fois par jour. En session rapide : 7 ou 14 Éclats de magnétite par victoire, et 5k karma une fois par semaine.

| | Récompense, une fois par semaine |
|---|---|
| <img src="images/objet-coffre-des-chevaliers-d-assaut.png" alt="Coffre des chevaliers d'assaut" width="32"> | Coffre des chevaliers d'assaut |
| <img src="images/monnaie-piece-d-or.png" alt="Pièce d'or" width="32"> | 2 pièces d'or |
| <img src="images/monnaie-karma.png" alt="Karma" width="32"> | 10k karma |
| | Une arme ou une pièce d'armure exotique au hasard |

| | Récompense du mode défi, en plus, une fois par semaine |
|---|---|
| <img src="images/objet-coffre-magnifique-des-chevaliers-d-assaut.png" alt="Coffre magnifique des chevaliers d'assaut" width="32"> | Coffre magnifique des chevaliers d'assaut |
| <img src="images/objet-pierre-d-invocation-antique.png" alt="Pierre d'invocation antique" width="32"> | Pierre d'invocation antique |
| <img src="images/objet-eclat-de-magnetite.png" alt="Éclat de magnétite" width="32"> | 10 Éclats de magnétite |
| <img src="images/monnaie-piece-d-or.png" alt="Pièce d'or" width="32"> | 2 pièces d'or |
| <img src="images/monnaie-karma.png" alt="Karma" width="32"> | 10k karma |
| | Une arme ou une pièce d'armure exotique au hasard |
| <img src="images/objet-techniques-de-fabrication-d-armure.png" alt="Les techniques de fabrication d'armure oubliées" width="32"> | Les techniques de fabrication d'armure oubliées, tant que la première collection de l'armure d'émissaire n'est pas ouverte |
| <img src="images/objet-mecanisme-a-rotation-perpetuelle.png" alt="Mécanisme à rotation perpétuelle" width="32"> | Par chance : Mécanisme à rotation perpétuelle, qui donne une Infusion mécanique au choix |

| | Succès | Condition | Points | Point de maîtrise |
|---|---|---|---|---|
| <img src="images/succes-cour-du-vieux-lion.png" alt="Succès d'End of Dragons" width="32"> | **Cour du vieux Lion** | Terminer le combat. | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |
| <img src="images/succes-cour-du-vieux-lion.png" alt="Succès d'End of Dragons" width="32"> | **Aversion pour l'éther** | Vaincre le Triumvirat sans mourir ni subir de dégâts d'Éther bouillonnant. | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |
| <img src="images/succes-cour-du-vieux-lion.png" alt="Succès d'End of Dragons" width="32"> | **Cour du vieux Lion légendaire** | Terminer le combat en mode défi. | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |
| <img src="images/succes-cour-du-vieux-lion.png" alt="Succès d'End of Dragons" width="32"> | **Synergie statique-dynamique** | En mode défi, ne déclencher aucune Vague gravitationnelle, éviter la zone de dégâts maximaux de Vent crépitant et de Vortex pernicieux, puis vaincre le Triumvirat sans mourir. | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |
| <img src="images/succes-cour-du-vieux-lion.png" alt="Succès d'End of Dragons" width="32"> | **Même pas preux** | En mode défi, briser la barre de chaque renfort avant sa zone mortelle, et gagner sans qu'une telle zone tue un joueur. Donne le titre « Défenseur de la Cour du Lion ». | 5 <img src="../../../../icones/divers/ap.png" alt="Points de succès" width="20"> |  |

- **Aversion pour l'éther** : le plus simple est de laisser les deux marqueurs de tank et le rôle de cible des lames à d'autres. Si la lame arrive, esquiver.
- **Synergie statique-dynamique** : rester contre Indigo, loin d'Arsénite, et garder un déplacement rapide pour Horizon double.
- **Même pas preux** : comme chaque barre doit céder, attendre directement dans la zone rouge, qui deviendra sûre. Si la barre tient, le succès est perdu de toute façon.
- L'API ne précise pas que les deux derniers demandent le mode défi ; le wiki les y range.
- Ces succès n'ont pas d'icône propre dans le jeu : l'icône est celle de leur catégorie, End of Dragons. Aucun ne donne de point de maîtrise (API officielle, vérifiée le 27 décembre 2026).
- Malgré son nom, « Cour du vieux Lion légendaire » récompense le mode défi. Aucun mode légendaire n'est signalé.
- Aucun « Mentor de raid » n'existe pour ce combat.

## Sources, crédits des images et date de mise à jour

**Sources**

- Guild Wars 2 Wiki : [Old Lion's Court](https://wiki.guildwars2.com/wiki/Old_Lion%27s_Court) (révision 3193785 du 12 septembre 2026), [Prototype Vermilion](https://wiki.guildwars2.com/wiki/Prototype_Vermilion) (révision 3120795 du 28 mars 2026), [Prototype Arsenite](https://wiki.guildwars2.com/wiki/Prototype_Arsenite) (révision 3120794 du 28 mars 2026), [Prototype Indigo](https://wiki.guildwars2.com/wiki/Prototype_Indigo) (révision 3120793 du 28 mars 2026), [Boiling Aether](https://wiki.guildwars2.com/wiki/Boiling_Aether) (révision 3145589 du 22 mai 2026), [succès d'End of Dragons](https://wiki.guildwars2.com/wiki/End_of_Dragons_(achievements)) (révision 3225625 du 9 décembre 2026), [Raid](https://wiki.guildwars2.com/wiki/Raid) (révision 3221368 du 26 novembre 2026)
- Wiki allemand : [Alter Löwenhof](https://wiki-de.guildwars2.com/wiki/Alter_L%C3%B6wenhof) (révision 886517), pour les récompenses
- GuildJen : [Old Lion's Court Raid Guide](https://guildjen.com/old-lions-court-raid-guide/), mis à jour le 7 avril 2026 (reformulé, aucune image reprise)
- Hardstuck : [Old Lion's Court](https://hardstuck.gg/gw2/guides/strikes/old-lions-court/) et [Old Lion's Court (CM)](https://hardstuck.gg/gw2/guides/strikes/old-lions-court-cm/) (guides anciens, reformulés, aucune image reprise)
- Elite Insights : [OldLionsCourt.cs](https://github.com/baaron4/GW2-Elite-Insights-Parser) (taille, angle et durée des attaques)
- Snow Crows : [builds de raid](https://snowcrows.com/builds/raids)
- API officielle de Guild Wars 2 : noms français des skills, objets, lieux et succès

**Images** : Guild Wars 2, © ArenaNet, LLC. Tous droits réservés. Icônes issues de l'[API officielle](https://wiki.guildwars2.com/wiki/API:Main) et du [Guild Wars 2 Wiki](https://wiki.guildwars2.com). Captures issues du wiki : [Vermillon](https://wiki.guildwars2.com/wiki/File:Prototype_Vermilion.jpg), [Arsénite](https://wiki.guildwars2.com/wiki/File:Prototype_Arsenite.jpg), [Indigo](https://wiki.guildwars2.com/wiki/File:Prototype_Indigo.jpg), [le trio](https://wiki.guildwars2.com/wiki/File:Battle_for_Lion%27s_Arch_screenshot_2.jpg). Les schémas sont des dessins ajoutés sur la carte officielle du jeu ; ils ne sont pas officiels. Les places des prototypes dans les énigmes ont été relevées sur les plans du wiki.

**Dernière mise à jour** : 27 décembre 2026. Suivi de la fiche : [page de statut](statut.md).
