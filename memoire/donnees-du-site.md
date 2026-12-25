# Données pour le site (`donnees.json`)

Demande du site, transmise par le responsable du projet le 25 décembre 2026. Ces fichiers relient une fiche au compte du joueur, à ses killproofs et à ses logs. Les fiches n'ont pas d'en-tête YAML. Exemple : [Gardien de la Vallée](../fiches/raids/aile1/gardien-de-la-vallee/donnees.json).

## Champs

| Champ | Où | Contenu et source |
|---|---|---|
| `nom_en` | partout | nom anglais officiel du boss, du combat, de l'aile ou de la fractale |
| `raid_id` | fiches de raid | identifiant du combat dans `/v2/raids?ids=all` |
| `boss_ids` | fiches | identifiants des logs, dans https://dps.report/docs/bossIds.txt ; tous, si le combat a plusieurs boss ou un identifiant propre au CM |
| `modes` | fiches | modes qui existent en jeu (`"normal"`, `"cm"`), même si la fiche n'en décrit qu'un |
| `succes` | partout | `{"id", "nom"}`, un par ligne du tableau des succès, avec le même nom ; `[]` si aucun |
| `killproof_items` | fiches, facultatif | `{"id", "nom"}` des objets propres au boss, cités par la page `Kill proof` du wiki ; nom français de `/v2/items` |
| `verifie_le` | partout | date de vérification des identifiants, `AAAA-MM-JJ` |

## Règles

- Un succès n'est que dans un seul fichier. **Raid** : dans la fiche du boss, ou dans la page de l'aile s'il concerne l'aile entière. **Fractale** : tous dans la page de la fractale, même ceux cités hors du tableau ; `succes` est vide dans les fiches de boss.
- Prendre les identifiants dans l'API, jamais de mémoire, et vérifier la catégorie : « Brise-glace » est 4919 au Col des Cimefroides, 4038 à la Salle des chaînes.
- Succès absent de l'API : prendre son numéro sur le wiki et son nom français officiel sur `https://fr.gw2treasures.com/achievement/<id>`, qui garde la dernière version connue, puis l'ajouter à `HORS_API` dans l'outil 9. Le 25 décembre 2026, quatre « Mentor de raid » sont dans ce cas : Horreur sans âme (9133), Paressor (9151), Sabir (9165) et Dhuum (9167). gw2efficiency compte des joueurs qui les ont : les comptes les renvoient donc sans doute (déduction, non testée avec une clé).
- Valeur obligatoire introuvable : `null`, avec une note citant `donnees.json` dans `statut.md`.
- Contrôler avec l'[outil 9](../outils/verificateur-donnees/LISEZMOI.md).

## Constats

- L'API écrit une espace insécable avant « : », « ! » et « ? » ; les fiches et les `donnees.json` ont une espace simple. Comparer les noms après avoir normalisé les espaces.
- Le wiki n'a pas l'identifiant d'objet des coupons de l'aile 7 (sa page décrit la décoration). Ils ont été trouvés dans `/v2/items` : 91246 (Adina), 91270 (Sabir), 91175 (Ether Djinn's Token, pour Qadim l'Inégalé).
- Aile 8 : les malles magnifiques sont ajoutées aux coupons, car le wiki en fait les killproofs du mode défi.
- Le Trio de bandits, le Col des Cimefroides et les fractales n'ont pas de killproof propre.
- Boss trop récent pour dps.report : chercher dans `SpeciesIDs.cs` d'Elite Insights, comme pour le Tyran éternel (28051).
