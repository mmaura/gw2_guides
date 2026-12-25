# Statut de la fiche Fraenir de Jormag

Suivi de la fiche [Fraenir de Jormag](fraenir-de-jormag.md), au 25 décembre 2026.

| | État |
|---|---|
| **Fiche** | Rédigée, à relire par le responsable du projet |
| **Images manquantes** | 0 (8 schémas à remplacer par des captures) |
| **Références manquantes ou à vérifier** | 13 |
| **Points où les sources divergent** | 10 |

## Images manquantes

Aucun emplacement vide. Le wiki n'a pas de capture des attaques dans cette arène, et l'image de la Sentinelle y est prise en extérieur. De vraies captures restent souhaitées à la place de ces schémas, dessinés d'après la description des attaques :

| Schéma actuel | Capture souhaitée | Section de la fiche |
|---|---|---|
| `signal-torrent-de-glace.jpg` | Torrent de glace, avec les quatre cercles autour du boss | Boss > Skills |
| `signal-seisme-de-glace.jpg` | Séisme de glace, au moment où l'onde part | Boss > Skills |
| `signal-projectile-gele.jpg` | Projectile gelé : flèche rouge et minuteur | Boss > Skills |
| `signal-gerbe-de-glace.jpg` | Gerbe de glace, avec les trois séries de zones | Boss > Skills |
| `signal-onde-de-choc.jpg` | Onde de choc glacée de la Sentinelle, dans cette arène | Boss > Skills |
| `signal-balayage.jpg` | Balayage du bras de glace ou Fléau glacial | Boss > Skills |
| `signal-compression-sismique.jpg` | Compression sismique, barre de défiance ouverte | Boss > Skills |
| `signal-salve-glaciale.jpg` | Salve glaciale sur plusieurs joueurs | Boss > Skills |

## Références manquantes ou à vérifier

| Sujet | Ce qui manque | Comment vérifier |
|---|---|---|
| Schémas | Nombre et place des zones, moitié balayée et sens du balayage, orientation de la Sentinelle : supposés. Les sources ne donnent que « la moitié de l'arène » et « le côté gauche » | Une vidéo du combat |
| Gerbe de glace | Disposition en croix des quatre zones de chaque série : supposée | Une vidéo du combat |
| Barre de défiance du Fraenir | Le wiki lui prête une barre (1k, « Ice Shield » puis étourdissement de 2 s), mais ses tableaux du combat n'en parlent pas. Non reprise dans la fiche | Le combat en jeu |
| DPS minimal | Suppose que le Fraenir perd 25 % deux fois et que la Sentinelle doit mourir ; temps morts non comptés | Journal de combat |
| Coffres bonus (moins de 3 et 5 minutes) | Hardstuck (guide ancien). Le wiki parle encore de « Bonus rewards obtained: x/2 » dans les objectifs, sans durée ni contenu. Non repris dans la fiche | Le minuteur en jeu |
| Attaque des élémentaires | GuildJen parle d'une attaque coordonnée capable de tuer l'escouade ; ni le wiki ni Hardstuck ne la décrivent | Le combat en jeu |
| Place du pylône | Visible sur la capture de l'arène, mais son emplacement sur la carte n'est pas connu : absent du schéma | Le combat en jeu |
| Élégie élémentaire | Les 10 élémentaires se cumulent-ils sur plusieurs combats ? L'API et le wiki ne le disent pas | Suivi du succès en jeu |
| Mode défi | Le wiki n'en signale pas ; pas de confirmation officielle trouvée | Interface des raids en jeu |
| Session rapide | Absent de la liste du wiki (page `Raid`) | Recherche de groupe en jeu |
| Rôles, marqueur et tableau des élémentaires | Propositions de la fiche, tirées des conseils de GuildJen, de Hardstuck et du wiki | Avis de l'escouade |
| `donnees.json` | dps.report refusé par le réseau de l'environnement : `boss_ids` pris dans `SpeciesIDs.cs` d'Elite Insights (22492 et 22436). Identifiants non contrôlés par l'outil 9, lancé avec `--hors-ligne` ; succès vérifiés à la main dans l'API | Relancer l'outil 9 avec dps.report accessible |
| Capture du joueur gelé | Prise à la Frontière de Bjora ; le wiki emploie le même objet (Ice Shard) pour les deux combats | Une capture du combat |

## Points où les sources divergent

| Sujet | Valeurs | Choix de la fiche |
|---|---|---|
| Enrage | 10 minutes (wiki) ; 12 minutes (Hardstuck, guide ancien) | 10 minutes |
| Briser la barre de la Sentinelle | À faire, sauf près de 70 % (wiki) ; ne jamais le faire, car l'invulnérabilité arrive plus vite (Hardstuck) | Les deux avis sont donnés |
| Élémentaires | Les tuer vite (GuildJen) ; les ignorer dans un bon groupe (Hardstuck) ; les frapper une fois libres pour l'action spéciale (wiki) | Tableau des deux méthodes |
| Zones sous les joueurs, à partir de 70 % | Salve de la Sentinelle (wiki, Hardstuck) ; GuildJen les attribue sans doute aux élémentaires | Salve de la Sentinelle |
| Effet du Projectile gelé | Projection (wiki, API) ; repoussement (Hardstuck) | Projection |
| Dégâts du Fraenir | Moyens (wiki) ; légers (Hardstuck) | Wiki |
| Dégâts du balayage | Moyens (page du combat) ; élevés (page de la Sentinelle) | « Dégâts », sans adjectif |
| Fléau glacial | Repoussement (page du combat) ; renversement (description du skill, Hardstuck) | Repoussement ; la réaction est la même |
| Points du succès Élégie élémentaire | 10 (API) ; 5 (GuildJen) | 10 |
| Éclats de magnétite | 8 à chaque victoire (wikis anglais et allemand) ; 8 dans le coffre hebdomadaire (wiki espagnol) | À chaque victoire |

## Vocabulaire non officiel

| Terme de la fiche | Sens | Nom officiel ou anglais |
|---|---|---|
| Strike | combat court, pour 10 joueurs | « combat de raid » en jeu ; « mission d'attaque » avant février 2026 |
| Gerbe de glace | trois séries de zones autour du Fraenir | Flare of Ice (« Ice Flare » chez Hardstuck) |
| Bond du corbeau | saut du Fraenir | Raven Leap |
| Gelé | joueur enfermé dans la glace | Frozen ; l'API dit « prisonniers de la glace » |
| Se débattre | skill 1 du joueur gelé | Struggle to Escape |
| Balayage du bras de glace | attaque sur la moitié de l'arène | Ice Arm Swing |
| Bras brisé | transition à 70 % | Shatter Arm |
| Salve glaciale | bombes de glace sous les joueurs | Frigid Fusillade |
| Élémentaire de glace lié | bloc à détruire | Bound Ice Elemental ; l'API écrit « élémentaires de glace liés » dans la description du Fléau glacial |
| Élémentaire couvegivre vétéran | élémentaire sorti du bloc | Veteran Icebrood Elemental |
| Pylône de bravoure | objet qui donne des orbes d'essence | Pylon of Valor |
| Power of Valor | effet à 30 charges d'essence | gardé en anglais, absent de l'API |
| Terreur nocturne | action spéciale | Night Terror ; nom lu dans le texte officiel du succès 5122 |
| Anti-projectiles | joueur qui renvoie ou détruit les projectiles | terme de la fiche |
| Heal, soigneur | joueur chargé des soins | « healer » |
| Power, condi | dégâts de frappe, dégâts par altération | « strike damage », « condition damage » |
| DPS | dégâts par seconde, ou joueur chargé des dégâts | jargon courant |
| Enrage | limite de temps, ici mortelle | jargon courant |
| Tank | joueur que le boss suit | jargon courant |
