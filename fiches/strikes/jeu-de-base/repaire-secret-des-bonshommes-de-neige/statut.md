# Statut de la fiche Repaire secret des Bonshommes de neige

Suivi de la fiche [Repaire secret des Bonshommes de neige](repaire-secret-des-bonshommes-de-neige.md), au 27 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (6 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 12 |
| **Points où les sources divergent** | 8 |

Le combat n'est ouvert que pendant Hivernel, jusqu'au 5 janvier 2027 : vérifier en jeu avant cette date.

## Images manquantes

Aucun emplacement vide. Une vraie capture reste souhaitée pour ces schémas, dessinés d'après la description de l'attaque :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-parterre-de-givre.jpg` | Le flocon complet sous le boss | Boss > Skills |
| `signal-rayon-d-aurore.jpg` | Le rayon et l'icône violette | Boss > Skills |
| `signal-blizzard.jpg` | L'anneau extérieur et les tessons | Boss > Skills |
| `signal-tessons-de-glace.jpg` | La spirale de cercles | Boss > Skills |
| `signal-barriere-de-glace.jpg` | Le lien entre un Protecteur glacé et le boss | Boss > Skills |
| `signal-cone-de-glace.jpg` | Les cinq projectiles | Boss > Skills |

`capture-breche-engourdissante.jpg` montre les lignes du pont. Le wiki en fait une variante du Parterre de givre, mais ce n'est pas l'attaque du boss.

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Mode défi et mode légendaire | Le wiki n'en signale aucun, sans dire qu'il n'y en a pas | Interface du combat en jeu |
| PV de Frisquet au retour du cœur | Supposés pleins à chaque cycle : le DPS minimal en dépend. Si la phase finit par les 35 % du cœur, ils sont peut-être partiels | Une vidéo ou un journal de combat |
| PV selon le nombre de joueurs | GuildJen dit le combat faisable seul : les 5,90M s'ajustent peut-être | Le tenter à moins de dix |
| Barre des Protecteurs glacés | Valeur inconnue ; réduction de dégâts par protecteur non chiffrée | Journal de combat |
| Schéma du trajet | Emplacements des groupes, de la tourelle et de la porte estimés d'après le texte ; seuls les ossements sont placés par le wiki | En jeu |
| Schémas du combat | Place du cœur, des tas, des cyclones et des lanceurs : exemples. Centre et échelle de l'arène mesurés sur la carte du wiki | Une vidéo du combat |
| Sol sous les lignes de givre | « S'arrêter entre deux lignes » : le wiki dit seulement que ne pas bouger suffit | En jeu |
| Rôles spécifiques, ordre des cibles au pont et marqueur | Propositions de la fiche ; les sources ne répartissent pas les tâches | Avis de l'escouade |
| Consigne « Fuir le rayon le long du mur » | Déduite : le wiki dit que rester près du boss demande moins de mouvement | En jeu |
| Coffre hebdomadaire et Éclats de magnétite | Le wiki n'en cite pas ici, mais sa page Raid annonce des Éclats à chaque combat terminé | Récompenses en jeu |
| `boss_ids` de `donnees.json` | 21333 (Frisquet) et 21328 (cœur gelé), tirés d'Elite Insights ; dps.report est refusé par le réseau | https://dps.report/docs/bossIds.txt |
| Guides de combat | Aucun trouvé sur Hardstuck ni Snow Crows (pages absentes) ; metabattle.com et mukluklabs.com refusés par le réseau | Depuis un autre poste |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Présents d'Hivernel à chaque victoire | 30 (wiki anglais) ; 10 (wikis français et allemand) | Les deux valeurs |
| Présents d'Hivernel du coffre quotidien | 10, par chance (wiki anglais) ; 25 garantis (wiki français) ; 15 garantis et 10 par chance (wiki allemand) | Wiki anglais, le plus récent sur les objets |
| Cible de la Boule de neige géante | Joueur au hasard (page du strike) ; joueur le plus proche de son point d'apparition (page du skill) | Aucune des deux : « poursuit un joueur » |
| Aura insensible | Dégâts seuls (wiki anglais) ; elle repousse aussi vers le bord (wiki français, qui semble la confondre avec le Blizzard) | Dégâts seuls |
| Attaque ajoutée à 66 % | Blizzard et tessons (wiki anglais) ; Brèche engourdissante avec Aura insensible (wiki français) | Wiki anglais, confirmé par les noms de skills d'Elite Insights |
| Rayon d'aurore | 19,5 s et 2k de portée, ou 18,5 s et 2,5k (deux variantes du wiki anglais) | « Près de 20 s », jusqu'au mur |
| Protecteur glacé | Barrière qui réduit les dégâts (wiki anglais) ; à tuer pour pouvoir de nouveau frapper le boss (wiki français) | Réduction |
| Groupes gelés du pont | Tourelle d'abord, puis les ennemis (wikis anglais et allemand) ; le wiki anglais compte deux groupes après le pont, l'allemand un seul | Deux groupes |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat à un seul boss, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Donny, le joyeux ; Broyeur, Lanceur et Cyclone de glace ; Protecteur glacé ; Tourelle de fléchettes de glace ; Barrière de glace ; coffre d'Hivernel | alliés, ennemis, effet et coffre | Noms du wiki français, absents de l'API |
| Frisquet, Cœur gelé de Frisquet | le boss et son cœur | « Frisquet » est officiel (succès de l'API) ; le nom du cœur vient du wiki français |
| Touche d'action spéciale | touche qui lance la boule de neige | special action key |
| Phase du cœur, cycle | temps où l'on soigne le cœur ; phase du boss et phase du cœur qui la suit | heart phase ; « phase de cœur » dans l'API |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power | dégâts de frappe | « strike damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps après laquelle le boss fait bien plus mal | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
| Trash | ennemis à vaincre avant le boss | jargon courant |
