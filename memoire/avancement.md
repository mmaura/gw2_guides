# Avancement

Mis à jour le 22 décembre 2026.

## Fait

- Outil 1 : extracteur wiki et GuildJen (24 rencontres, ailes 1 à 8).
- Outil 2 : récupérateur d'icônes. Avantages, altérations, professions et spécialisations d'élite déjà téléchargés.
- Outil 3 : glossaire français-anglais.
- Outil 4 : générateur de fiche, qui crée aussi la page de statut. Essayé sur les 24 rencontres ; aucune fiche générée n'est encore dans le dépôt.
- Outil 5 : vérificateur de fiche (marques, liens et images, plan du modèle, crédit, vocabulaire, nombres, page de statut). Sans erreur ni alerte sur la fiche de référence.
- Première fiche : [Gardien de la Vallée](../fiches/raids/aile1-gardien-de-la-vallee/gardien-de-la-vallee.md), aile 1, relue et corrigée. Elle sert de référence.
- Projet réuni dans ce dépôt, qui est désormais le lieu de travail.

## À faire, dans l'ordre

6. Générateur de schémas. Base possible : `schemas-source/dessiner_schemas.py` de la première fiche.
7. Extracteur de journaux dps.report. Il servirait notamment à trancher la durée de Tempête magique (voir plus bas).

Ensuite : publication statique avec GitHub Pages. Le générateur de site n'est pas choisi. Il devra accepter les balises `<img>` dans le Markdown et garder les liens relatifs vers `icones/`.

## Questions ouvertes sur le Gardien de la Vallée

- Trois captures en jeu à fournir : `images/a-fournir-*.png`.
- Durée maximale de Tempête magique : 20 ou 30 s selon la page du wiki. Pour trancher, il faut un combat où la barre de défiance n'est pas brisée. En attendant, la fiche donne les deux valeurs.
- Nombre de DPS condi : la fiche dit « 1 ou 2 », les guides en conseillent 2 ou 3. À confirmer par le responsable du projet.
- Le reste est dans la [page de statut](../fiches/raids/aile1-gardien-de-la-vallee/statut.md).
