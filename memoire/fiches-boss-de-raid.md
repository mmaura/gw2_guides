# Modèle des fiches de boss de raid

Modèle v2, 22 décembre 2026. Il s'applique uniquement aux boss de raid. Exemple à imiter : [Gardien de la Vallée](../fiches/raids/aile1/gardien-de-la-vallee/gardien-de-la-vallee.md).

Chaque boss a un dossier, rangé dans celui de son aile (`fiches/raids/aileN/<boss>/`), avec deux documents : la fiche et sa page de statut (`statut.md`).

## Modèle de la fiche

```markdown
# <Nom français> (<nom anglais>)
(aile, mode, date de mise à jour, lien vers statut.md ; un astérisque \* marque une traduction non officielle)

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

Ces listes ne figurent pas dans la fiche.

## Règles de contenu

- Rôles de base : une phrase courte, par exemple « 2 heals (dont 1 tank), 8 DPS (dont 1 ou 2 condi) ». Ne pas citer alacrité et célérité, toujours attendues. Préciser les contraintes propres au boss (ex. Gardien rouge à DPS en condi).
- Rôles spécifiques : la partie « Skills utiles » est indispensable.
- Sous-groupes et builds : tout en annexe, avec la date de chaque build.
- Nombres abrégés avec unité : 1000 devient 1k, 22 021 440 devient 22,02M.
- Vocabulaire : noms officiels du glossaire, « barre de défiance » et non « barre de défi ».
- Sources en désaccord : donner les deux valeurs avec leur source, et les lister dans la page de statut.
- GuildJen est « tous droits réservés » : reformuler en citant, ne pas reprendre ses captures.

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

## Méthode constatée

- Builds : Snow Crows affiche une date par build. La comparer au dernier équilibrage du wiki (`Game updates/AAAA-MM-JJ`).
- Orientation de l'arène : la vérifier sur la capture et la carte. Hardstuck se trompe sur la dalle verte du Gardien de la Vallée, qui est au nord-ouest.
- Succès : API `/v2/achievements`. Une récompense de type `Mastery` donne la région (Maguuma = HoT). Sans champ `icon`, prendre l'icône de la catégorie (`/v2/achievements/categories`).
- Icône de maîtrise : outil 2, avec `"fichier:Mastery point (Heart of Thorns).png"`.
