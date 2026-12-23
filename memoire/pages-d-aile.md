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

## Méthode constatée

- Images propres à la page dans `aileN/images/`, script et captures d'origine dans `aileN/schemas-source/`. Partir de `dessiner_images.py` de l'aile 1.
- Bannière : écran de chargement de l'aile sur le wiki (`File:Spirit Vale loading screen.jpg` pour l'aile 1). Captures des lieux : chercher les fichiers au nom du lieu.
- Plan : tuiles officielles `https://tiles.guildwars2.com/1/1/6/<x>/<y>.jpg` (x et y : coordonnées divisées par 512). Positions et noms français des lieux : API `/v2/continents/1/floors/1/regions/10/maps/<id>?lang=fr` (1062 pour l'aile 1, 1149 pour l'aile 2, 1156 pour l'aile 3 ; à vérifier pour les autres).
- Le wiki a parfois une carte complète de l'aile (`File:Salvation Pass map.jpg`), plus nette que les tuiles : utilisée pour l'aile 2.
- Noms français des maîtrises : API `/v2/masteries?ids=all&lang=fr`. Le glossaire ne les trouve pas.
- Succès : catégorie de l'aile dans l'API (124 pour l'aile 1, 134 pour l'aile 2, 138 pour l'aile 3) ; titres dans `/v2/titles`.
- Le vérificateur (outil 5) ne contrôle pas ces pages : vérifier les liens à part.
