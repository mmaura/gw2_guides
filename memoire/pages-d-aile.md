# Modèle des pages d'aile

Décision du 22 décembre 2026 : chaque aile de raid (1 à 8) aura sa page de présentation, `fiches/raids/aileN/index.md`. Exemple à imiter : [aile 1](../fiches/raids/aile1/index.md).

## Modèle

```markdown
# Aile N : <nom français> (<nom anglais>)
(bannière ; histoire en deux phrases ; raid, date de sortie, nombre de boss, modes défi ; date de mise à jour)

## Les boss (tableau : lien vers la fiche, portrait, idée principale, PV et enrage, tank)
## Le parcours (schéma numéroté, puis une courte partie par étape, avec une capture du lieu)
## Avant de partir (conditions, entrée, maîtrises)
## Succès de l'aile (seulement ceux qui concernent l'aile entière)
## Sources et crédits
```

Le détail des combats reste dans les fiches de boss : la page d'aile y renvoie.

Chaque page a un [`donnees.json`](donnees-du-site.md) à côté d'elle, avec les succès de son tableau. Pour une fractale, il contient tous les succès de la fractale, et ceux des fiches de boss restent vides.

## Méthode constatée

- Images propres à la page dans `aileN/images/`, script et captures d'origine dans `aileN/schemas-source/`. Partir de `dessiner_images.py` de l'aile 1.
- Bannière : écran de chargement de l'aile sur le wiki (`File:Spirit Vale loading screen.jpg` pour l'aile 1). Captures des lieux : chercher les fichiers au nom du lieu.
- Plan : tuiles officielles `https://tiles.guildwars2.com/1/1/6/<x>/<y>.jpg` (x et y : coordonnées divisées par 512). Positions et noms français des lieux : API `/v2/continents/1/floors/1/regions/10/maps/<id>?lang=fr` (étage et région : ceux des ailes 1 à 3 ; voir le tableau pour les autres).

  | Aile | Carte | Étage / région | Catégorie de succès |
  |---|---|---|---|
  | 1 | 1062 | 1 / 10 | 124 |
  | 2 | 1149 | 1 / 10 | 134 |
  | 3 | 1156 | 1 / 10 | 138 |
  | 4 | 1188 | non noté | 155 |
  | 5 | 1264 | -32 / 1 | 195 |
  | 6 | 1303 | -38 / 12 | 215 |
  | 7 | 1323 | 49 / 12 | 229 |
  | 8 | 1564 | 1 / 18 | 438 |

- Le wiki a parfois une carte complète de l'aile, plus nette que les tuiles : `File:Salvation Pass map.jpg` (aile 2), `File:Bastion of the Penitent map.jpg` (aile 4). Pour l'aile 7, celle du wiki allemand (`Datei:Schlüssel von Ahdashim Karte.jpg`) n'a pas les traits de secteurs.
- Tuiles deux fois plus nettes : même adresse avec le niveau 7 (`/1/1/7/<x>/<y>.jpg`) et des coordonnées divisées par 256. Utilisées pour l'aile 8.
- Captures de lieux : la page du lieu n'en montre souvent aucune, mais `File:<nom anglais du lieu>.jpg` existe presque toujours.
- Aile horizontale (aile 4) : placer la légende sous le plan.
- Noms français des maîtrises : API `/v2/masteries?ids=all&lang=fr`. Le glossaire ne les trouve pas.
- Succès : catégorie de l'aile dans l'API (tableau ci-dessus) ; titres dans `/v2/titles`. Comparer la catégorie entière aux succès cités dans les fiches et la page d'aile : le vérificateur ne signale pas un oubli. Normaliser d'abord les espaces insécables, que l'API met avant certains « : ».
- « Mentor de raid : … » (5 points) est l'oubli le plus fréquent. L'API ne liste pas ceux de Paressor (9151), de l'Horreur sans âme (9133), de Dhuum (9167) et de Sabir (9165) : voir [les données du site](donnees-du-site.md). Le trio n'en a pas. Ceux de l'aile 8 rapportent 0 point, et non 5 (API).
- Le vérificateur (outil 5) ne contrôle pas ces pages : vérifier à part les liens, les images et les ancres.

## Pages de fractale CM

Exemple à imiter : [Cauchemars](../fiches/fractales/cauchemars/index.md). Différences avec une page d'aile :

- tableau des boss : barre de défiance à la place du tank ; pas d'enrage si aucune source n'en donne ;
- « Avant de partir » : accès au mode défi, agonie, composition et consommables, à la place de l'entrée et des maîtrises ;
- partie « Récompenses » : seulement le total garanti par jour, avec un lien vers la fiche du dernier boss pour le reste ;
- succès : ceux qui ouvrent le mode défi, puis ceux du mode défi. Pour un succès propre à un boss, renvoyer à sa fiche ;
- fond du plan : `File:<nom anglais> map.jpg` sur le wiki. Partir de `schemas-source/dessiner_images.py` des Cauchemars, ou de celui de l'[Observatoire détruit](../fiches/fractales/observatoire-detruit/index.md) si les lieux sont éloignés sur la carte (un panneau par lieu). Si la carte ne montre pas l'intérieur, comme à la [Tour solitaire](../fiches/fractales/tour-solitaire/index.md), dessiner un plan de principe « sans échelle » et le dire sous l'image ;
- trajet et objets à trouver : lire aussi le wiki allemand (`de:<nom allemand>`, donné en bas de la page de succès anglaise), qui décrit parfois le parcours porte par porte quand le wiki anglais ne le fait pas ;
- une fois la page écrite, y relier la page des fractales, les fiches (« Récompenses et succès ») et leurs statuts.
