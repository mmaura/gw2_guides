# Modèle des fiches de boss de raid

Modèle v2, 22 décembre 2026. Il s'applique uniquement aux boss de raid. Exemple à imiter : [Gardien de la Vallée](../fiches/raids/aile1/gardien-de-la-vallee/gardien-de-la-vallee.md).

Chaque boss a un dossier, rangé dans celui de son aile (`fiches/raids/aileN/<boss>/`), avec deux documents : la fiche et sa page de statut (`statut.md`). Un troisième fichier, `donnees.json`, sert au site : voir [son format](donnees-du-site.md). Le créer avec chaque nouvelle fiche, et le mettre à jour si le tableau des succès change.

## Modèle de la fiche

```markdown
# <Nom français> (<nom anglais>)
(aile, mode, date de mise à jour ; un astérisque \* marque une traduction non officielle)

# Présentation
## Fiche rapide (portrait ; aile et position, PV, enrage, barre de défiance, tank, phases, mode défi)
## Résumé des trash / préliminaires
## Mécaniques clés à retenir (3 ou 4 ; le détail va dans Boss > Skills)
## Composition du groupe
### Rôles de base (une phrase, seulement ce qui est propre au boss)
### Rôles spécifiques (tableau rôle / nombre / tâche, puis « Skills utiles »)

# Trash / préliminaires
## Description
## Skills (ennemi, mécanique, réaction)
## Stratégie

# Boss
## Description (arène, placement, marqueurs)
## Skills (icône, nom, effet, signal visuel, réaction attendue)
## Déroulé par phase
## Stratégie
### Consignes communes
### Consignes par rôle
## Erreurs fréquentes

# Mode défi (si disponible)
## Différences avec le mode normal
## Adaptations de la stratégie

# Annexes
## Sous-groupes et builds conseillés
## Récompenses et succès
## Sources, crédits des images et date de mise à jour
```

Les sections sans objet se retirent selon le boss.

## Modèle de la page de statut (`statut.md`)

```markdown
# Statut de la fiche <boss>
## Images manquantes
## Références manquantes ou à vérifier
## Points où les sources divergent
## Vocabulaire non officiel
```

Ces listes ne figurent pas dans la fiche. Le site ne publie pas cette page : ne pas y renvoyer le lecteur dans le texte de la fiche. L'introduction dit seulement « Les mots suivis d'un astérisque (\*) sont des traductions non officielles. » Le seul lien vers `statut.md` est à la dernière ligne des annexes, pour qui travaille sur le dépôt.

## Règles de contenu

- Rôles de base : une phrase courte, par exemple « 2 heals (dont 1 tank), 8 DPS (dont 1 ou 2 condi) ». Ne pas citer alacrité et célérité, toujours attendues. Préciser les contraintes propres au boss (ex. Gardien rouge à DPS en condi).
- Rôles spécifiques : la partie « Skills utiles » est indispensable.
- Sous-groupes et builds : tout en annexe, avec la date de chaque build.
- Nombres abrégés avec unité : 1000 devient 1k, 22 021 440 devient 22,02M. Exception : les « 1000 points d'assistance » des succès « Mentor de raid » s'écrivent en entier.
- Vocabulaire : noms officiels du glossaire, « barre de défiance » et non « barre de défi ».
- Sources en désaccord : donner les deux valeurs avec leur source, et les lister dans la page de statut.
- GuildJen est « tous droits réservés » : reformuler en citant, ne pas reprendre ses captures.

## Reformuler les sources dès la rédaction

Décision du 23 décembre 2026. Les textes du wiki (GFDL) et des guides (tous droits réservés) ne peuvent pas passer sous notre licence CC BY-NC-SA, même traduits.

- **Réutilisable** : les faits (chiffres, durées, noms de skills, positions, ordre des événements).
- **À éviter** : traduire une phrase, ou garder sa tournure et l'enchaînement de ses idées.
- **Méthode** : noter les faits, fermer la source, puis écrire la consigne du point de vue du joueur (quoi faire, puis pourquoi). Une liste de valeurs vaut mieux qu'une phrase calquée.
- **Contrôle avant de rendre la fiche** : relire l'extrait de l'outil 1 à côté de la fiche. Regarder surtout les consignes par rôle, le déroulé par phase et les préliminaires, où les phrases calquées de l'aile 1 se trouvaient. Traiter d'abord GuildJen, puis le wiki.
- **Ne rien changer au sens** : vérifier chiffres et conditions après chaque reformulation.

Exemple. Source : *Moving onto a lit section early is preferred over getting there late*. Calqué : « Changer de dalle un peu en avance plutôt qu'en retard ». Reformulé : « Quitter une dalle avant qu'elle s'allume, sans attendre les premiers dégâts ».

## Images et icônes

Obligatoires :

- Fiche rapide : portrait du boss
- Composition du groupe : icônes des skills utiles et des ennemis cités ; en annexe, icônes des spécialisations
- Boss > Description : vue de l'arène annotée (placement, marqueurs, zones dangereuses)
- Boss > Skills : icône de chaque skill ou effet, plus capture des attaques à repérer visuellement
- Boss > Déroulé par phase : schéma de placement pour chaque phase où le groupe bouge
- Récompenses : icônes des objets, de l'or et du karma
- Succès : icône officielle du succès ; s'il rapporte un point de maîtrise, icône du point de maîtrise de la bonne extension (HoT, SotO, ...)

Recommandées selon le boss : trash (ennemis prioritaires ou plan du trajet), mode défi (mécaniques nouvelles ou modifiées).

Sans image : résumé des trash, mécaniques clés (simples icônes), erreurs fréquentes, sources.

Plans annotés et schémas de phase : dessinés par-dessus une carte ou une capture du jeu, avec les icônes officielles et la mention « schéma ».

## Captures d'attaques introuvables

Décision du 23 décembre 2026 : dessiner un schéma en attendant une vraie capture. Exemples dans les trois fiches de l'aile 1.

Ordre à suivre :

1. **Chercher sur les wikis** anglais, français, allemand et espagnol (`wiki`, `wiki-fr`, `wiki-de`, `wiki-es`), par leur `api.php` : images d'une page (`prop=images`) et recherche de fichiers (`list=search`, `srnamespace=6`). Chercher le boss, l'aile et chaque attaque. Pour les ailes 1 et 2, aucune des attaques manquantes n'y figure. Les pages contiennent surtout le portrait, l'arène et des icônes.
2. **Chercher dans les publications officielles d'ArenaNet** : articles de guildwars2.com et chaîne YouTube Guild Wars (« Behind the Scenes », « Guild Chat », recherche dans la chaîne). ArenaNet est l'ayant droit du jeu, pas un tiers. Parcourir la vidéo en planche-contact (`ffmpeg`, filtre `tile`), couper les logos et les incrustations, puis citer la vidéo et le moment dans les crédits. N'attribuer une image à une attaque qu'après comparaison avec sa description. Résultat pour l'aile 2 : 4 images sur les vidéos de 2016.
3. **Sinon, dessiner un schéma** : `images/signal-<attaque>.jpg`.
4. **Le remplacer par une vraie capture** dès que possible, extraite d'une vidéo de raid du responsable du projet (`ffmpeg`), en masquant le chat et les noms des joueurs : le dépôt est public.

Ne pas générer d'image par IA : elle aurait l'air vraie avec des signaux inventés. Ne pas reprendre les captures de guides ou de vidéos de tiers sans l'accord de leur auteur.

Règles des schémas `signal-*` :

- Ne dessiner que ce que les sources décrivent (forme, couleur, position). Ce qui est supposé se note dans la page de statut.
- Affichage à 170 px dans les tableaux : quelques grandes formes, presque sans texte, mention « SCHÉMA » en gros. Contrôler le rendu à cette taille.
- Base : carte ou vue de l'arène. Le wiki a aussi des modèles détourés de certains boss (`<boss> front right render.png`), utiles quand la pose compte ; les réduire et ajouter leur crédit dans la fiche.
- Code : `signal()` et `joueur()` sont dans `aile2/schemas-source/commun.py`, à importer pour les fiches suivantes au lieu de recopier les fonctions.
- Placer les ennemis à leur vraie position dans l'arène, comme sur les autres schémas de la fiche.
- Un schéma ne montre pas bien une pose ou un geste (Impact spectral) : ces captures sont prioritaires.
- Dans la page de statut, les lister sous « Images manquantes », avec la capture souhaitée.

Le script réécrit toutes les images de la fiche. Une autre version de Pillow peut changer les fichiers sans changement visible : dessiner avec `--sortie /tmp/essai`, puis ne copier que les images voulues.

## Méthode constatée

- Builds : Snow Crows affiche une date par build. La comparer au dernier équilibrage du wiki (`Game updates/AAAA-MM-JJ`).
- Orientation de l'arène : la vérifier sur la capture et la carte. Hardstuck se trompe sur la dalle verte du Gardien de la Vallée, qui est au nord-ouest.
- Succès : API `/v2/achievements`. Une récompense de type `Mastery` donne la région (Maguuma = HoT). Sans champ `icon`, prendre l'icône de la catégorie (`/v2/achievements/categories`).
- Icône de maîtrise : outil 2, avec `"fichier:Mastery point (Heart of Thorns).png"`.

## Relire une fiche avant de la rendre

Constat du 23 décembre 2026, sur les ailes 4 à 7. Relire la fiche à côté de son extrait et des guides, en cherchant surtout :

- **Éléments inventés** : combats préliminaires (Horreur sans âme), barre de défiance (jumeaux Largos). Tout ce qui n'est dans aucune source se retire.
- **DPS minimal** : compter tous les ennemis obligatoires (les deux Guldhem de Samarog, les dix mains d'Adina).
- **Schémas** : les comparer au texte. Erreurs trouvées : placement contraire à la consigne, joueur dessiné dans la zone dangereuse, étiquette qui masque un ennemi, angle faux.
- **Images** : vérifier que le portrait et les captures montrent bien le bon ennemi et la bonne attaque.
- **Succès** : voir la comparaison avec l'API dans les [pages d'aile](pages-d-aile.md).

## Confier une aile à un thread

Demande du responsable du projet, 23 décembre 2026 : un thread dédié par aile, un seul à la fois. Consignes à donner au thread :

- lire `AGENTS.md` et ce modèle, ne toucher qu'à son aile et à `icones/`, ne lancer aucun autre agent ;
- ne rien commiter, et ne pas écraser sans les lire des fichiers que git ne suit pas encore ;
- écrire les fichiers temporaires hors du dépôt ;
- laisser `memoire/` et `outils/` au coordinateur, et lui rapporter les constats et questions ouvertes ;
- rédiger une fiche à la fois et l'enregistrer aussitôt : le thread de l'aile 8 a été coupé par la limite d'usage avant d'avoir rien écrit.
