# Vérificateur des données du site

Contrôle les `donnees.json` placés à côté des fiches de boss et des pages d'aile ou de fractale, d'après [leur format](../../memoire/donnees-du-site.md). Il ne modifie rien et n'affiche que les erreurs. Sans dépendance.

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/verificateur-donnees/verifier_donnees.py                 # tout, en quelques secondes
python3 outils/verificateur-donnees/verifier_donnees.py --hors-ligne    # sans réseau : forme et tableaux seulement
```

Code de retour : 0 si tout est bon, 1 s'il y a des erreurs, 2 si une source en ligne ne répond pas (identifiants non vérifiés).

## Contrôles

- **Forme** : fichier présent, JSON lisible, champs obligatoires ou inattendus, types, modes, date.
- **`null`** : `statut.md` doit contenir une note qui cite `donnees.json`.
- **Succès et page** : chaque nom en gras de la colonne « Succès » est dans le fichier (ou dans celui de la page de la fractale ou de l'aile), et chaque succès du fichier est cité dans la page. Aucun `id` dans deux fichiers.
- **En ligne** : `id` et nom français des succès et des objets, `raid_id`, `boss_ids` (dps.report, puis Elite Insights s'il en manque un).
- **Homonymes** : un succès rangé dans la catégorie d'une autre aile ou fractale est signalé. Deux dossiers de strikes peuvent toutefois partager leur catégorie principale : les succès de la Cour du vieux Lion (jeu de base) sont dans « End of Dragons ».

## À savoir

- Quatre succès absents de l'API sont acceptés avec le numéro et le nom de gw2treasures : ils sont listés dans `HORS_API`, en tête du script. Si l'API les ajoute un jour, c'est son nom qui compte.
- Les noms sont comparés sans tenir compte des majuscules ni des espaces insécables.
- L'outil ne sait pas si un identifiant valable désigne le bon boss, ni si `modes` et `nom_en` sont justes : à vérifier à la rédaction.
