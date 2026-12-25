# Extracteur de wiki : boss de raid, de strike et de fractale CM

Lit le wiki anglais de Guild Wars 2 et les guides de guildjen.com, et ne garde que l'essentiel d'un boss : PV, enrage, skills, phases, mode défi, composition, rôles, stratégie et images disponibles. Le résultat est un fichier Markdown court dans `outils/extracteur-wiki/extraits/`, quel que soit le dossier d'où la commande est lancée.

## Utilisation

Commandes à lancer depuis la racine du dépôt :

```bash
python3 outils/extracteur-wiki/extraire_boss.py "Gardien de la Vallée"
python3 outils/extracteur-wiki/extraire_boss.py --liste
python3 outils/extracteur-wiki/extraire_boss.py Gorseval --sections fiche,skills
python3 outils/extracteur-wiki/extraire_boss.py "Vale Guardian" --sections prelim
python3 outils/extracteur-wiki/extraire_boss.py Gorseval --sections fiche,skills,phases,defi,images   # wiki seul
python3 outils/extracteur-wiki/extraire_boss.py Gorseval --sections guildjen                           # GuildJen seul
python3 outils/extracteur-wiki/extraire_boss.py --tous
```

Le nom peut être français ou anglais, même partiel (« Gorseval »). La commande n'affiche que le chemin du fichier, sa taille et les alertes.

| Section | Contenu | Rubrique de la fiche |
| --- | --- | --- |
| `fiche` | PV, enrage, fixation, barre de défi | Fiche rapide |
| `skills` | comportement, effets, skills, recharge, icône | Boss > Skills |
| `phases` | arène, phases et stratégies du wiki | Déroulé par phase, Stratégie |
| `defi` | mode défi | Mode défi |
| `guildjen` | composition, rôles, mécaniques et stratégie selon GuildJen | Composition du groupe, Stratégie, Mode défi |
| `images` | noms des images du wiki, liens des captures GuildJen | Images |
| `prelim` | préliminaires du wiki, sur demande seulement ; avec `guildjen`, ajoute aussi ceux de GuildJen | Trash / préliminaires |

## À savoir

- Le dossier `extraits/` est ignoré par git, parce que les extraits contiennent le texte de GuildJen. Il se recrée en relançant la commande : ne jamais le publier.
- Il faut Python 3.9 ou plus et l'accès à `wiki.guildwars2.com` et `guildjen.com`. Si guildjen.com ne répond pas, l'extrait se fait avec le wiki seul et une alerte le signale.
- Les textes et captures de GuildJen sont « tous droits réservés » : reformuler, citer la source, et ne pas republier les captures sans accord.
- Dans le guide GuildJen, `[Temporal Curtain]` remplace l'icône d'un skill du jeu ; `(images : …)` indique les captures placées à cet endroit.
- Le texte reste en anglais : la traduction se fait à la rédaction de la fiche.
- Les alertes en fin de fichier signalent ce qui manque ou a été écarté.
- Le wiki peut se contredire entre la page du boss et celle de l'aile, ou contredire GuildJen. L'extrait garde chaque version sous sa source.
- Les aptitudes volées, dialogues, récompenses et succès ne sont pas extraits.
- Boss couverts : les 24 rencontres des ailes 1 à 8 et les 11 boss des sept fractales CM. Pour ajouter un raid, compléter la liste `BOSS` du script ; pour une fractale, compléter aussi `FRACTALES` et `PLAN_FRACTALE` (titres à lire).
- Strikes : compléter `STRIKES` et `BOSS`. Fichier : `strike-<strike>.md`.
- Fractales : « Déroulé et phases » donne le mode normal, dont le CM reprend les bases, et « Mode défi » le CM. Le guide GuildJen est découpé de la même façon. Fichier : `fractale-<fractale>-<boss>.md`.
