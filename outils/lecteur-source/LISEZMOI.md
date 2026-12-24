# Lecteur de source

Lit une page des wikis de Guild Wars 2 ou d'un guide. Le texte complet va dans un fichier temporaire, hors du dépôt ; seul ce qui est demandé s'affiche. À utiliser pour les recherches qui complètent l'extrait de l'outil 1, qui se lit toujours en entier.

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/lecteur-source/lire_source.py MAMA                               # wiki anglais
python3 outils/lecteur-source/lire_source.py "fr:Singularité de Gardebrume"     # wikis fr:, de: ou es:
python3 outils/lecteur-source/lire_source.py https://hardstuck.gg/gw2/guides/fractal-cms/nightmare-cm/ --sommaire
python3 outils/lecteur-source/lire_source.py https://hardstuck.gg/gw2/guides/fractal-cms/nightmare-cm/ --section M.A.M.A.
python3 outils/lecteur-source/lire_source.py MAMA "Nightmare Fractal" --chercher "miasma|33%" --chercher "defiance|breakbar"
```

| Option | Effet |
| --- | --- |
| `--section` | cette section et ses sous-sections ; un morceau du titre suffit ; répétable |
| `--chercher` | seulement les lignes trouvées, sans tenir compte des accents ni des majuscules ; `a\|b` accepté ; répétable ; se combine avec `--section` |
| `--contexte 2` | montre aussi les lignes autour (0 par défaut) |
| `--max` | caractères affichés au plus par source (6000 par défaut) |
| `--sommaire` | titres et tailles seulement |
| `--actualiser` | ignore la copie locale, gardée 24 h |

## Ce que l'outil annonce

- Le texte coupé par `--max`, avec sa taille et ses sections, et les sections non lues.
- Une section ou un terme introuvable : il affiche alors le sommaire et renvoie le code 1.
- Une page redirigée, presque vide (JavaScript) ou absente du wiki, avec les titres proches.
- `[icône non lue]` : le site affiche une icône dont la page ne donne pas le nom.

## À savoir

- Commencer par `--section` pour un boss : `--chercher` manque une mécanique que la source nomme autrement.
- Les icônes de Hardstuck sont rendues par leur identifiant (`[aegis]`), celles de Snow Crows par leur numéro (`[skills 28516]`, à donner à l'outil 2 sous la forme `skill:28516`).
- Le wiki est rendu dans son code d'origine : une page faite de modèles peut ne pas montrer ce qu'ils affichent en ligne.
- Les guides sont « tous droits réservés » : ne jamais copier ces textes dans le dépôt.
