# Modèle des fiches de boss de fractale CM

Modèle v1, 24 décembre 2026. Il ne décrit que ce qui diffère du [modèle des raids](fiches-boss-de-raid.md) : reformulation des sources, images, captures introuvables, relecture et page de statut suivent les mêmes règles.

Première fiche : [MAMA](../fiches/fractales/cauchemars/mama/mama.md), rédigée et relue par le responsable du projet le 24 décembre 2026. Elle sert de référence.

## Principes

- **La fiche décrit le mode défi (CM).** Le mode normal n'apparaît que dans « Ce qui change par rapport au mode normal ». Il n'y a donc pas de partie « Mode défi ».
- **Groupe de 5** : pas de sous-groupes, et des builds de fractale, pas de raid. **Jamais de marqueurs** : on ne peut en poser qu'en escouade. Situer les emplacements par un point cardinal ou un repère du décor, et par le schéma.
- **Composition par défaut : 1 heal, 4 DPS** (décision du responsable du projet, 24 décembre 2026). Le heal donne la célérité ou l'alacrité, un DPS donne l'autre. Le groupe de 5 DPS sans heal n'est qu'une variante, toujours annoncée « pour un groupe expérimenté ». L'absence de soigneur chez Snow Crows, site d'optimisation, ne prouve pas qu'on peut s'en passer. Plus largement, ne pas présenter comme conseil une déduction tirée d'un silence des sources.
- **Une fiche par boss**, dans `fiches/fractales/<fractale>/<boss>/`, avec les mêmes fichiers que pour un raid. Ce qui précède un boss (autels, îles, plateformes) va dans la fiche du boss qui suit.
- **Une page par fractale**, `fiches/fractales/<fractale>/index.md`, sur le modèle des [pages d'aile](pages-d-aile.md) : accès au CM, parcours, succès et récompenses de toute la fractale.

## Différences de plan

| Section | Changement |
|---|---|
| Présentation > Fiche rapide | niveau du CM, limite de temps, cible du boss et résistance à l'agonie ; ni tank, ni DPS minimal calculé |
| Présentation > Préparation | nouvelle, obligatoire : consommables, instabilités qui changent ce combat, préparation avant le combat |
| Boss > Ce qui change par rapport au mode normal | nouvelle, obligatoire, après « Erreurs fréquentes » |
| Mode défi | supprimée |
| Annexes > Builds conseillés | remplace « Sous-groupes et builds conseillés » |

Le vérificateur applique ce plan à tout dossier `fractales/<fractale>/<boss>/`.

## Instabilités

Décision du responsable du projet, 24 décembre 2026 :

- la liste et les effets généraux sont dans une page dédiée, [instabilites.md](../fiches/fractales/instabilites.md), reliée à la page d'accueil. Ne pas les recopier dans les fiches ;
- une interaction particulière avec un boss reste dans la fiche du boss (« Préparation », et dans la stratégie si elle change le placement) ; avec toute une fractale, dans la page de la fractale.

Interactions déjà relevées dans les sources, à placer lors de la rédaction :

| Fiche | Instabilité | Interaction |
|---|---|---|
| Eparch | Piste toxique, Bombe à flux | se placer au centre du boss pour éviter les dégâts de l'aspiration ne suffit plus |
| Observatoire détruit (toute la fractale) | On n'a rien sans mal | prévoir de quoi retirer régulièrement les avantages |

Avant d'écrire une interaction, vérifier dans le tableau de la page dédiée que l'instabilité peut tomber dans cette fractale.

## Fractales et sources

Dossier, niveau du CM et boss : [page des fractales](../fiches/fractales/index.md) et `FRACTALES` dans l'extracteur.

- **PV et barres de défiance** : le wiki ne donne les PV en CM que pour Kanaxai et Eparch (page de la fractale). Discretize les donne pour les anciennes fractales (`discretize.eu/fractals/nightmare`, archive d'août 2023) et gw2wingman pour tous les boss (`gw2wingman.nevermindcreations.de/api/bosses`, champs `health` et `defiance`, parfois arrondis). Toujours dater ; ne rien estimer.
- **Rayons et durées des attaques** : code d'Elite Insights, un fichier `.cs` par boss. Il relie aussi les noms de skills aux mécaniques. Commandes dans « Données de combat sans tout afficher ».
- **Schémas à l'échelle** : Elite Insights donne aussi des positions (échos de Siax) et gw2wingman une carte par boss (`map`). Les comparer au dessin du sol sur la carte du wiki pour la caler. Exemple : script de la fiche de Siax.
- **Guides CM de Hardstuck** : `hardstuck.gg/gw2/guides/fractal-cms/<fractale>-cm/`, lisibles sans JavaScript.
- **Artsariiv** remplace Viirastra en CM : l'extrait donne Viirastra comme mode normal.
- **Ai** reprend les mécaniques des trois boss du mode normal, que le CM saute : l'extrait les contient tous.
- **Eparch** : sa page du wiki décrit aussi d'autres combats. L'extracteur ne garde que la fractale.
- **Tyran éternel** : la page du boss ne donne aucun skill, mais celle de la fractale décrit le mode normal, et Elite Insights les rayons et durées. Aucune source ne détaille le CM (24 décembre 2026) : revoir la fiche quand elles se seront complétées.
- **Builds** : `snowcrows.com/builds/fractals`, sans aucun soigneur : prendre un build de raid et le signaler. Voir « Builds et récompenses communs ».
- **Résistance à l'agonie** : valeurs du wiki, à un point près selon le personnage.
- **Succès** : le générateur attribue ceux qui nomment le boss ou « le dernier boss ». Ceux de toute la fractale sont listés dans la page de statut et vont dans la page de la fractale.

## Données de combat sans tout afficher

Les fichiers entiers font 17 à 47 Ko : les télécharger, puis filtrer.

```bash
mkdir -p /tmp/combat; cd /tmp/combat
B=https://raw.githubusercontent.com/baaron4/GW2-Elite-Insights-Parser/master/GW2EI.Library/GW2EI.Services/GW2EIEvtcParser/LogLogic/Fractals
curl -sf "$B/Nightmare/Bosses/Ensolyss.cs" -o boss.cs
# mécaniques, puis formes, rayons, durées et positions
grep -n 'Mechanic(' boss.cs | sed 's/  */ /g' | cut -c1-220
grep -nE 'CombatReplayMap|new\(-?[0-9.]+f?, ?-?[0-9.]+|(Circle|Cone|Pie|Rectangle|Doughnut)Decoration|AddShockwave|[dD]uration *=|lifespan *=' boss.cs | sed 's/  */ /g' | cut -c1-180
# PV, défiance et carte
curl -s https://gw2wingman.nevermindcreations.de/api/bosses -o bosses.json
python3 -c "
import json
for v in json.load(open('bosses.json')).values():
    if 'Ensolyss' in v.get('name',''): print({c: v.get(c) for c in ('name','health','defiance','map')})"
```

Pour l'ordre et l'alternance des attaques, que ce filtre ne montre pas, lire seulement les `case` utiles de `ComputeNPCCombatReplayActors` (`grep -n 'case '`, puis `sed -n`), pas la méthode entière. La carte `map` de gw2wingman peut montrer les zones à capturer ; son échelle est dans `CombatReplayMap`. Le champ `altLanguages` propose des noms français, à confirmer en jeu. Autres fichiers, sous `$B` : `ShatteredObservatory/Bosses/{Skorvald,Artsariiv,Arkk}.cs`, `SunquaPeak/Bosses/AiKeeperOfThePeak.cs`, `SilentSurf/Bosses/Kanaxai.cs`, `TheLonelyTower/Bosses/{CerusAndDeimos,Eparch}.cs`, `Kinfall/Bosses/WhisperingShadow.cs`, `SolitaryThrone/Bosses/EternalTyrant.cs`.

## Builds et récompenses communs

Relevé du 24 décembre 2026. Tant qu'aucune mise à jour d'équilibrage n'est sortie depuis, reprendre sans rechercher.

- **Builds** : partir de « Builds conseillés » dans la [fiche de Siax](../fiches/fractales/cauchemars/siax-le-corrompu/siax-le-corrompu.md) : tableau, dates, autre choix pour l'alacrité et variante sans soigneur. N'adapter que ce que le combat demande (contrôle, Stabilité, Égide), en ne vérifiant que le build concerné.
- **Récompenses de la fractale des Cauchemars** : reprendre le tableau de « Récompenses et succès » de la même fiche et copier ses images `objet-*.png`. Ne chercher que ce qui est propre au boss. Le dernier boss d'une fractale donne des récompenses en plus : bloc « Additionally » de la page de la fractale sur le wiki, absent de l'extrait. Pour une autre fractale, relever les récompenses à sa première fiche, puis les reprendre de même.
- **Récompenses de l'Observatoire détruit** : reprendre de même le tableau et les images `objet-*.png` de la [fiche de Skorvald](../fiches/fractales/observatoire-detruit/skorvald-le-brise/skorvald-le-brise.md). Le bloc « Additionally » du dernier boss est dans la [fiche d'Arkk](../fiches/fractales/observatoire-detruit/arkk/arkk.md).
- **Images et carte de l'Observatoire détruit** : la carte du wiki est dans les `captures` de Skorvald, à 24,07 unités par pixel (calage fait pour Artsariiv, dont le centre est au pixel 1403,5 ; 851). La plateforme d'Arkk est le carré en bas à gauche, centré au pixel 224,7 ; 1616 : même échelle, confirmée par la carte d'Elite Insights. Skorvald est au pixel 156 ; 173 ; la carte d'Elite Insights y donne plutôt 22,7, mais son dessin est approché : garder 24,07. Discretize y a aussi une liste d'attaques, archivée en 2023 : `archive.discretize.eu/fractals/shattered-observatory/`.
- **Pic de Sunqua** : récompenses dans la [fiche d'Ai](../fiches/fractales/pic-de-sunqua/ai/ai.md). Carte du wiki dans ses `captures` : arène d'Ai centrée au pixel 921 ; 536, à 22,4 unités par pixel (rayon de 1,5k d'après Elite Insights).
- **Ressac silencieux** : récompenses et images `objet-*.png` dans la [fiche de Kanaxai](../fiches/fractales/ressac-silencieux/kanaxai/kanaxai.md). Les cinq récompenses garanties sont les mêmes qu'au Pic de Sunqua.
- **Tour solitaire** : récompenses et images `objet-*.png` dans la [fiche d'Eparch](../fiches/fractales/tour-solitaire/eparch/eparch.md). Mêmes récompenses garanties qu'au Ressac silencieux. Carte du wiki dans ses `captures` : arène d'Eparch centrée au pixel 672 ; 143, à environ 28 unités par pixel (calée à l'œil).
- **Deuil du foyer** : récompenses et images `objet-*.png` dans la [fiche de l'Ombre murmurante](../fiches/fractales/deuil-du-foyer/ombre-murmurante/ombre-murmurante.md) ; 100 Reliques fractales au lieu de 80. Carte du wiki dans ses `captures` : arène centrée au pixel 703 ; 447, à 24 unités par pixel. Vues officielles de la fractale sur le wiki : `File:Absolution screenshot 03.jpg`, `06` et `12` à `17`. L'archive Discretize de cette fractale décrit surtout Kanaxai : ne pas s'en servir.
- **Trône solitaire** : le wiki n'a pas de liste de récompenses (24 décembre 2026), seulement deux boucliers, dans la [fiche du Tyran éternel](../fiches/fractales/trone-solitaire/tyran-eternel/tyran-eternel.md). Carte du wiki dans ses `captures` : estrade centrale au pixel 494 ; 492, à 21,504 unités par pixel (`map_rect` de la carte 1636 dans l'API, rapporté aux 1000 pixels de l'image). Aucune capture d'attaque sur le wiki. Les notes de mise à jour appellent le boss « Lonely Tyrant » : chercher aussi ce nom.
- **Captures des fractales récentes** : le wiki peut avoir de vraies captures d'attaques, à la page de la fractale et non à celle du boss (`File:Silent Surf Fractal guide - ….jpg`). Lister ses images (`prop=images`) avant de dessiner un signal, puis éclaircir et recadrer les scènes sombres.
- **Archive Discretize** : aussi disponible pour les fractales récentes (`archive.discretize.eu/fractals/silent-surf/`). Le résumé du lecteur de source est coupé : lire les parties CM dans le texte complet qu'il indique. Ses PV peuvent être anciens (le double de ceux du wiki pour Kanaxai).
- **Succès** : demander à l'API les seuls identifiants utiles. Cauchemars : 3180, 3199, 3205, 3208, 3209, 3211, 3218, 3236, 3243.
- **Icônes déjà présentes** : ne pas les redemander au récupérateur sans préfixe de type : « Slow » et « Weakness » ont ainsi été remplacées par une autre image. Regarder d'abord `icones/`, puis contrôler avec `git status icones/`.
- **Copier par script**, sans réafficher ni retaper ces passages, ni lire le reste de la fiche de Siax.
