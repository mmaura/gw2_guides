#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page du Ressac silencieux et dessine son plan. Dépendance : Pillow.

    python3 fiches/fractales/ressac-silencieux/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/ressac-silencieux/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte publiée par le wiki. Les places des textes viennent du plan du succès « Enquête
sinistre » du wiki, ramené à cette carte (décalage de 26 ; 75 pixels). La plateforme de Kanaxai est placée
d'après le texte F, posé sur son île du sud-est (24 unités du jeu par pixel).
Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page du Ressac silencieux")
police, OR, BLEU, BLANC, VERT = commun.police, commun.OR, commun.BLEU, commun.BLANC, commun.VERT
CAPTURES = C.parents[1] / "kanaxai/schemas-source/captures"
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
CADRE = (60, 60, 1060, 1160)  # partie utile de la carte
LARGEUR = 1000
E = LARGEUR / (CADRE[2] - CADRE[0])
PLAN = round((CADRE[3] - CADRE[1]) * E)
ETAPES = [
    ((770, 392), BLEU, "Épave", "Présage du mode défi"),
    ((905, 545), BLEU, "Première corniche", "Mode normal seulement"),
    ((345, 1030), BLEU, "Dernière série de sauts", "Mode normal seulement"),
    ((272, 384), OR, "Dolus", "Début du mode défi"),
    ((326, 455), OR, "Kanaxai", "En contrebas de la corniche"),
]
# lettres : numéros 1 à 6 du plan du wiki
LETTRES = [((788, 319), "A"), ((836, 520), "B"), ((834, 563), "C"), ((273, 1057), "D"), ((234, 325), "E"), ((399, 537), "F")]


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), texte, font=police(taille), fill=couleur, anchor="mm")


def ecran(p):
    return (p[0] - CADRE[0]) * E, (p[1] - CADRE[1]) * E


carte = Image.open(C / "Carte_Ressac.jpg").convert("RGB").crop(CADRE).resize((LARGEUR, PLAN), Image.LANCZOS)
im = Image.new("RGB", (LARGEUR, PLAN + 450), SOMBRE)
im.paste(ImageEnhance.Brightness(carte).enhance(.8), (0, 0))
d = ImageDraw.Draw(im)
x, y = ecran(ETAPES[4][0])
d.ellipse((x - 46, y - 46, x + 46, y + 46), outline=OR, width=4)
for p, lettre in LETTRES:
    pastille(d, *ecran(p), lettre, VERT, 17, 20)
d.text((30, PLAN + 45), "Ressac silencieux", font=police(30), fill=BLANC, anchor="lm")
d.text((LARGEUR - 30, PLAN + 45), "Schéma, nord en haut", font=police(21), fill=GRIS, anchor="rm")
for n, (p, couleur, contenu, precision) in enumerate(ETAPES, 1):
    pastille(d, *ecran(p), str(n), couleur)
    g, ly = 30 + (n - 1) % 2 * 480, PLAN + 115 + (n - 1) // 2 * 87
    pastille(d, g + 25, ly, str(n), couleur)
    d.text((g + 66, ly - 16), contenu, font=police(24), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 18), precision, font=police(21), fill=GRIS, anchor="lm")
for (g, ly), couleur, texte in (((30, PLAN + 370), OR, "Combat du mode défi"), ((400, PLAN + 370), BLEU, "Autre étape"),
                                ((30, PLAN + 415), VERT, "A à F : textes (succès du mode normal)")):
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 50, ly), texte, font=police(21), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=88)


def reduire(source, nom, taille, centre=(.5, .5), lumiere=1.):
    im = ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre)
    ImageEnhance.Brightness(im).enhance(lumiere).save(S / nom, quality=88)


reduire(CAPTURES / "World_Cleaver.jpg", "banniere-ressac-silencieux.jpg", (1024, 480), (.5, .5), 1.6)
reduire(C / "Bouncing_Mushroom.jpg", "decor-champignon.jpg", (560, 420))
reduire(C / "Zip_Line.jpg", "decor-tyrolienne.jpg", (560, 420), (.5, .3))
reduire(CAPTURES / "Kanaxai.jpg", "vignette-kanaxai.jpg", (360, 440), (.4, .1))
