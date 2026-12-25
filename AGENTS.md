# Documentation Guild Wars 2 : consignes de travail

Ce fichier s'adresse à toute personne ou tout agent qui reprend le projet. Avec ce seul dépôt, on doit pouvoir continuer le travail.

## But

Produire des fiches en français sur Guild Wars 2, en Markdown, illustrées avec les images et icônes officielles. Elles couvrent les boss de raid (ailes 1 à 8) et, depuis décembre 2026, les fractales en mode défi (CM) et les strikes. Ce dépôt n'est pas publié lui-même (pas de GitHub Pages) : il sert de source de données au site [gw2_guide_www](https://github.com/mmaura/gw2_guide_www), qui lit sa branche `main`. Tout changement d'arborescence ou de format affecte donc le site.

## Par où commencer

1. Lire ce fichier, puis [l'avancement](memoire/avancement.md) pour savoir quoi faire ensuite.
2. Avant toute fiche de boss, lire le [modèle des fiches de boss de raid](memoire/fiches-boss-de-raid.md) ; pour une fractale ou un strike, lire en plus ce qui change ([fractales](memoire/fiches-boss-de-fractale.md), [strikes](memoire/fiches-boss-de-strike.md)).
3. Regarder la fiche de référence : [Gardien de la Vallée](fiches/raids/aile1/gardien-de-la-vallee/gardien-de-la-vallee.md) et sa [page de statut](fiches/raids/aile1/gardien-de-la-vallee/statut.md).

### Quoi lire, selon la tâche

Ne lire que le nécessaire : tout ce qui est affiché est relu à chaque étape suivante.

| Tâche | À lire, en plus de ce fichier et de l'avancement |
|---|---|
| Fiche de raid | modèle des raids, fiche de référence et son statut, extrait du boss |
| Fiche de fractale CM | modèles des raids et des fractales, extrait du boss, et **une seule** fiche d'exemple, [celle de MAMA](fiches/fractales/cauchemars/mama/mama.md), avec son statut. Ne pas ouvrir les autres fiches en entier ; dans le modèle des raids, sauter « Confier une aile à un thread » |
| Fiche de strike | modèles des raids et des strikes, extrait du boss, et la fiche du [Col des Cimefroides](fiches/strikes/epopee-du-givre/col-des-cimefroides/col-des-cimefroides.md) avec son statut |
| Page d'aile ou de fractale | `memoire/pages-d-aile.md` |
| Reprise d'un raid | `memoire/questions-raids.md`, seulement la partie de l'aile concernée |

Pour une recherche hors de l'extrait (page de wiki ou guide) : `outils/lecteur-source/lire_source.py`, qui n'affiche que l'utile et dit ce qu'il a coupé.

Au besoin seulement : les `LISEZMOI.md` (commandes utiles plus bas), `memoire/outils.md` (y chercher la source ou l'outil avec `grep`), et le code des outils.

### Économiser le contexte

- **6 000 caractères affichés au plus par commande.** Au-delà (page web, réponse d'API, journal, code, comparaison avant et après) : écrire dans un fichier temporaire hors du dépôt, mesurer avec `wc -c`, puis n'afficher que les passages utiles (`grep`, `sed -n`, `cut -c`). Ne pas grouper plusieurs fichiers entiers dans une commande. Exceptions, à lire en entier : ce fichier, les modèles, la fiche d'exemple, et l'extrait du boss, qui se relit avant de rendre la fiche.
- **Démarrage** : ce fichier et l'avancement suffisent. Ne pas afficher la liste des fichiers du dépôt : l'organisation est décrite plus bas.
- **Ne pas chercher deux fois** : builds, récompenses et sources communes des fractales sont dans le [modèle des fractales](memoire/fiches-boss-de-fractale.md).
- **Images** : les contrôler ensemble sur une planche-contact, puis n'ouvrir en grand que les douteuses. Garder le contrôle des schémas à 170 px.
- **Un contexte neuf par tâche** : une session, ou un sous-agent neuf lancé par un coordinateur, ne fait qu'une fiche ou qu'une page. À la fin, noter l'état dans `memoire/avancement.md`. Le coordinateur ne rédige rien et ne lance qu'un sous-agent à la fois.

## Organisation du dépôt

| Chemin | Contenu |
|---|---|
| `AGENTS.md` | ce fichier : but, règles, commandes |
| `COPYRIGHT.md` | droits et licences sur le contenu du projet et crédits des tiers |
| `LICENSES/` | textes des licences : MIT (scripts), CC BY-NC-SA 4.0 (textes et dessins) |
| `memoire/` | décisions, modèles et constats, un document par sujet |
| `memoire/avancement.md` | ce qui est fait, ce qui reste, questions ouvertes |
| `memoire/questions-raids.md` | questions ouvertes et historique des raids |
| `memoire/fiches-boss-de-raid.md` | modèle et règles des fiches de boss |
| `memoire/fiches-boss-de-fractale.md` | ce qui change pour les fiches de fractale CM |
| `memoire/fiches-boss-de-strike.md` | ce qui change pour les fiches de strike |
| `memoire/pages-d-aile.md` | modèle et méthode des pages de présentation des ailes |
| `memoire/donnees-du-site.md` | format et règles des `donnees.json` |
| `memoire/outils.md` | constats sur les outils et leurs sources |
| `outils/` | scripts ; chaque outil a son `LISEZMOI.md` |
| `donnees.json` | à côté de chaque fiche et de chaque page d'aile ou de fractale : identifiants lus par le site ([format](memoire/donnees-du-site.md)) |
| `icones/` | icônes partagées par toutes les fiches ; `sources.json` garde l'origine de chacune |
| `fiches/raids/aileN/<boss>/` | une fiche, rangée dans le dossier de son aile (`aile1/`, `aile2/`…) : `<boss>.md`, `statut.md`, `donnees.json`, `images/`, `schemas-source/` |
| `fiches/raids/aileN/index.md` | présentation de l'aile, avec ses propres `images/` et `schemas-source/` |
| `fiches/strikes/<extension>/<strike>/` | une fiche de strike, avec les mêmes fichiers |
| `fiches/fractales/<fractale>/<boss>/` | une fiche de fractale CM, avec les mêmes fichiers |
| `fiches/fractales/index.md` | page d'accueil des fractales CM |
| `fiches/fractales/instabilites.md` | liste et effets des instabilités, communs à toutes les fractales |

Les noms de dossiers et de fichiers sont en minuscules, sans accent ni espace, avec des tirets.

## Règles

**Contenu**

- Écrire en français, avec les noms officiels du jeu. Vérifier chaque terme avec le glossaire et signaler les traductions non officielles.
- Ne rien inventer. Citer les sources ; si elles se contredisent, donner les deux valeurs et le noter dans la page de statut.
- Ne jamais traduire une phrase du wiki ou d'un guide : reprendre les faits, avec nos propres phrases. Méthode dans le [modèle](memoire/fiches-boss-de-raid.md), « Reformuler les sources dès la rédaction ».
- Vérifier en ligne ce qui change avec les mises à jour du jeu (builds, équilibrage) et dater l'information.

**Images et droits**

- N'utiliser que des images et icônes officielles (API, wiki), avec la ligne de crédit : Guild Wars 2, © ArenaNet, LLC.
- GuildJen est « tous droits réservés » : reformuler et citer. Ne jamais mettre dans le dépôt ses textes bruts ni ses captures.
- Les schémas sont des dessins ajoutés sur une image du jeu : toujours y écrire « schéma ».
- Les droits du projet et ceux des tiers sont décrits dans [COPYRIGHT.md](COPYRIGHT.md) : le compléter si une nouvelle source est utilisée.
- Commencer chaque nouveau script par les deux lignes `SPDX` des scripts existants, juste après `#!`.

**Dépôt**

- Il peut devenir public : aucune donnée personnelle, aucun mot de passe, aucun chemin propre à un ordinateur.
- Utiliser des liens relatifs, valables depuis n'importe quelle copie. Depuis une fiche : `../../../../icones/…`.
- Ne pas faire de commit ni de push sans demande du responsable du projet.

**Mémoire**

- Noter une décision ou un constat durable dans le document de `memoire/` qui traite ce sujet, dès qu'il est connu. Un document par sujet.
- Une correction qui vaut pour toutes les fiches d'un type s'ajoute au modèle de ce type.
- Mettre à jour `memoire/avancement.md` à la fin de chaque tâche. Supprimer les points terminés au lieu de les cocher, sauf s'il faut s'en souvenir pour ne pas reposer la question : les garder alors en une ligne sous « Déjà tranché ».

## Commandes des outils

Il faut Python 3.9 ou plus, sans rien installer, sauf pour les schémas (`python3 -m pip install numpy pillow`, et une police grasse comme DejaVu Sans). Toutes les commandes, ici comme dans les `LISEZMOI.md`, se lancent depuis la racine du dépôt. Les scripts trouvent leurs propres fichiers seuls, mais les chemins donnés en argument (`--fiche`, `--extrait`) partent du dossier courant.

```bash
# 1. Extraire l'essentiel d'un boss (wiki anglais et GuildJen)
python3 outils/extracteur-wiki/extraire_boss.py --liste
python3 outils/extracteur-wiki/extraire_boss.py "Gorseval"
python3 outils/extracteur-wiki/extraire_boss.py MAMA                 # boss de fractale CM
python3 outils/extracteur-wiki/extraire_boss.py "Col des Cimefroides" # strike
python3 outils/extracteur-wiki/extraire_boss.py "Gorseval" --sections prelim,guildjen

# 2. Récupérer des icônes et la ligne à coller dans la fiche
python3 outils/recuperateur-icones/recuperer_icones.py "Célérité" Firebrand --taille 24 \
  --fiche fiches/raids/aile1/gardien-de-la-vallee/gardien-de-la-vallee.md

# 3. Trouver le nom officiel d'un terme
python3 outils/glossaire/glossaire.py "Magic Storm" "Célérité"
python3 outils/glossaire/glossaire.py --extrait outils/extracteur-wiki/extraits/<fichier>.md

# 4. Créer la fiche préremplie d'un boss et sa page de statut
python3 outils/generateur-fiche/generer_fiche.py "Gorseval" --essai   # bilan, sans créer la fiche
python3 outils/generateur-fiche/generer_fiche.py "Gorseval"

# 5. Vérifier une fiche et sa page de statut (toutes les fiches si aucun chemin)
python3 outils/verificateur-fiche/verifier_fiche.py fiches/raids/aile1/gardien-de-la-vallee --detail

# 8. Lire une page de wiki ou de guide sans tout afficher
python3 outils/lecteur-source/lire_source.py "Nightmare Fractal" --section MAMA
python3 outils/lecteur-source/lire_source.py "fr:Singularité de Gardebrume" https://… --chercher "terme|autre terme"

# 9. Vérifier les donnees.json (n'affiche que les erreurs)
python3 outils/verificateur-donnees/verifier_donnees.py

# Redessiner les schémas du Gardien de la Vallée
python3 fiches/raids/aile1/gardien-de-la-vallee/schemas-source/dessiner_schemas.py --sortie /tmp/essai
```

Détails : [extracteur](outils/extracteur-wiki/LISEZMOI.md), [icônes](outils/recuperateur-icones/LISEZMOI.md), [glossaire](outils/glossaire/LISEZMOI.md), [générateur de fiche](outils/generateur-fiche/LISEZMOI.md), [vérificateur](outils/verificateur-fiche/LISEZMOI.md), [lecteur de source](outils/lecteur-source/LISEZMOI.md), [vérificateur des données](outils/verificateur-donnees/LISEZMOI.md).

Les outils lisent `wiki.guildwars2.com`, `guildjen.com`, `api.guildwars2.com` et `render.guildwars2.com` ; l'outil 9 lit aussi `dps.report` et, au besoin, `raw.githubusercontent.com`. Le glossaire et le vérificateur marchent sans réseau. L'extracteur écrit dans `outils/extracteur-wiki/extraits/`, que git ignore : sur une nouvelle copie, relancer la commande.

## Rédiger une nouvelle fiche de boss

1. Lancer le générateur : il crée `fiches/raids/aileN/<boss>/`, `fiches/strikes/<extension>/<strike>/` ou `fiches/fractales/<fractale>/<boss>/`, la fiche préremplie, `statut.md` et l'extrait à lire. Passer ensuite le glossaire avec `--extrait` sur cet extrait.
2. Remplacer chaque marque `[À RÉDIGER]`, `[À VÉRIFIER]` ou `[À FOURNIR]` en suivant le modèle, et retirer les skills sans intérêt.
3. Récupérer les autres icônes, puis placer les images propres à la fiche dans son dossier `images/`.
4. Dessiner les schémas de placement en partant du script de la fiche de référence. Si la capture d'une attaque est introuvable, suivre « Captures d'attaques introuvables » dans le [modèle](memoire/fiches-boss-de-raid.md).
5. Compléter `statut.md` : images manquantes, points à vérifier, désaccords entre sources, vocabulaire non officiel.
6. Créer `donnees.json` dans le dossier de la fiche, en suivant [son format](memoire/donnees-du-site.md), et le contrôler avec l'outil 9. Même règle pour une page d'aile ou de fractale qui a un tableau de succès.
7. Comparer la fiche à l'extrait et reformuler toute phrase calquée sur une source.
8. Lancer le vérificateur et corriger ses erreurs et alertes, puis mettre à jour `memoire/avancement.md`.
