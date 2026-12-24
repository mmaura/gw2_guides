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

- **PV et barres de défiance** : le wiki ne donne les PV en CM que pour Kanaxai. Discretize les donne pour les anciennes fractales (`discretize.eu/fractals/nightmare`, archive d'août 2023) et gw2wingman pour tous les boss (`gw2wingman.nevermindcreations.de/api/bosses`, champs `health` et `defiance`, parfois arrondis). Toujours dater ; ne rien estimer.
- **Rayons et durées des attaques** : code d'Elite Insights (GitHub `baaron4/GW2-Elite-Insights-Parser`, un fichier `.cs` par boss sous `LogLogic/Fractals/`). Il relie aussi les noms de skills aux mécaniques.
- **Schémas à l'échelle** : Elite Insights donne aussi des positions (échos de Siax) et gw2wingman une carte par boss (`map`). Les comparer au dessin du sol sur la carte du wiki pour la caler. Exemple : script de la fiche de Siax.
- **Guides CM de Hardstuck** : `hardstuck.gg/gw2/guides/fractal-cms/<fractale>-cm/`, lisibles sans JavaScript.
- **Artsariiv** remplace Viirastra en CM : l'extrait donne Viirastra comme mode normal.
- **Ai** reprend les mécaniques des trois boss du mode normal, que le CM saute : l'extrait les contient tous.
- **Eparch** : sa page du wiki décrit aussi d'autres combats. L'extracteur ne garde que la fractale.
- **Tyran éternel** : la page du boss ne donne aucun skill, et le guide GuildJen n'a pas de partie CM (24 décembre 2026). À rédiger en dernier, en regardant si les sources se sont complétées.
- **Builds** : `snowcrows.com/builds/fractals`, sans aucun soigneur : prendre un build de raid et le signaler. Leurs pages citent parfois une instabilité : chercher « instability ».
- **Résistance à l'agonie** : valeurs du wiki, à un point près selon le personnage.
- **Succès** : le générateur attribue ceux qui nomment le boss ou « le dernier boss ». Ceux de toute la fractale sont listés dans la page de statut et vont dans la page de la fractale.
