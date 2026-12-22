# Récupérateur d'icônes

Cherche un skill, un boon, une profession, une spécialisation ou un trait dans l'API officielle de Guild Wars 2, range l'icône dans `icones/` et affiche la ligne Markdown à coller, suivie du crédit. Le wiki anglais complète ce que l'API ne contient pas (portraits de boss, certains effets).

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/recuperateur-icones/recuperer_icones.py "Célérité" Firebrand "Tempête magique"
python3 outils/recuperateur-icones/recuperer_icones.py --lot boons --lot professions
python3 outils/recuperateur-icones/recuperer_icones.py "skill:31539"                  # par identifiant
python3 outils/recuperateur-icones/recuperer_icones.py "Vale Guardian"                # portrait du boss
python3 outils/recuperateur-icones/recuperer_icones.py Quickness --taille 24 \
  --fiche fiches/raids/aile1/gardien-de-la-vallee/gardien-de-la-vallee.md
python3 outils/recuperateur-icones/recuperer_icones.py --chercher "pylône"            # noms EN et FR, identifiants
```

Le nom peut être français ou anglais, mais doit être exact, aux accents et majuscules près. En cas d'homonymes, l'ordre est : effet, profession, spécialisation, skill, trait. Un préfixe impose le type : `effet:` (ou `boon:`), `profession:`, `specialisation:`, `skill:`, `trait:`, `fichier:` (nom d'une image du wiki).

| Option | Effet |
| --- | --- |
| `--lot` | `boons`, `conditions`, `professions` ou `specialisations` (élites) |
| `--fiche` | fiche où coller les lignes, pour calculer les liens ; par défaut, une fiche placée dans `fiches/` |
| `--langue en` | nom affiché en anglais |
| `--taille 24` | balise `<img>` à cette largeur, car le Markdown simple ne règle pas la taille |
| `--source` | `api` ou `wiki` seulement |
| `--actualiser` | retélécharge et relit toute l'API, à faire après une mise à jour du jeu |
| `--etat` | vérifie que l'API et le wiki répondent |

## À savoir

- Il faut Python 3.9 ou plus et l'accès à `api.guildwars2.com`, `render.guildwars2.com` et `wiki.guildwars2.com`.
- `index-api.json` garde les noms FR et EN, identifiants et icônes de toute l'API. Il se crée à la première recherche ; une icône déjà téléchargée n'est pas redemandée.
- `icones/sources.json` garde la source et la date de chaque icône.
- Professions et spécialisations : le nom vient de l'API, l'image du wiki, qui a la version en couleur. L'API n'a qu'une version beige, peu lisible sur fond blanc (`--source api` pour l'obtenir).
- L'API contient aussi des skills de boss, avec leur nom français officiel. La plupart partagent l'icône générique des monstres : l'outil le signale.
- Les noms français du wiki diffèrent parfois de ceux du jeu (« Euphorie » au lieu d'« Alacrité ») : l'outil prend celui du jeu quand l'API le connaît, sinon une alerte le signale.
- Les images du wiki sans mention ArenaNet, ou marquées « unofficial », sont refusées.
- Les icônes restent la propriété d'ArenaNet : garder la ligne de crédit dans les annexes de la fiche.
