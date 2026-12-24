#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page du Pic de Sunqua et dessine son plan. Dépendance : Pillow.

    python3 fiches/fractales/pic-de-sunqua/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/pic-de-sunqua/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte publiée par le wiki (captures de la fiche d'Ai). Les places des lettres viennent
du plan du succès « Une autre face de l'histoire » du wiki, ramené à cette carte.
Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page du Pic de Sunqua")
police, OR, BLEU, BLANC, VERT = commun.police, commun.OR, commun.BLEU, commun.BLANC, commun.VERT
CAPTURES = C.parents[1] / "ai/schemas-source/captures"
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
CADRE = (80, 20, 1180, 1180)  # partie utile de la carte
LARGEUR = 1000
E = LARGEUR / (CADRE[2] - CADRE[0])
PLAN = round((CADRE[3] - CADRE[1]) * E)
ETAPES = [
    ((925, 890), BLEU, "Arrivée", "Présage du mode défi"),
    ((385, 988), OR, "Voix de la montagne", "Mode normal seulement"),
    ((440, 668), BLEU, "Bassin", "Élémentaire à libérer"),
    ((553, 413), OR, "Fureur de la montagne", "Mode normal seulement"),
    ((705, 250), BLEU, "Monuments", "Trois tombes à honorer"),
    ((921, 536), OR, "Ai", "Les deux combats du CM"),
]
# lettres : numéros du plan du wiki
LETTRES = [((742, 1052), "A"), ((702, 1040), "B"), ((543, 859), "C"), ((924, 956), "D"), ((319, 878), "E"),
           ((636, 226), "F"), ((676, 650), "G"), ((955, 440), "H")]


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), texte, font=police(taille), fill=couleur, anchor="mm")


def ecran(p):
    return (p[0] - CADRE[0]) * E, (p[1] - CADRE[1]) * E


carte = Image.open(CAPTURES / "Carte_Sunqua.jpg").convert("RGB").crop(CADRE).resize((LARGEUR, PLAN), Image.LANCZOS)
im = Image.new("RGB", (LARGEUR, PLAN + 450), SOMBRE)
im.paste(ImageEnhance.Brightness(carte).enhance(.8), (0, 0))
d = ImageDraw.Draw(im)
for p, lettre in LETTRES:
    pastille(d, *ecran(p), lettre, VERT, 17, 20)
d.text((30, PLAN + 45), "Pic de Sunqua", font=police(30), fill=BLANC, anchor="lm")
d.text((LARGEUR - 30, PLAN + 45), "Schéma, nord en haut", font=police(21), fill=GRIS, anchor="rm")
for n, (p, couleur, contenu, precision) in enumerate(ETAPES, 1):
    pastille(d, *ecran(p), str(n), couleur)
    g, ly = 30 + (n - 1) % 2 * 480, PLAN + 115 + (n - 1) // 2 * 87
    pastille(d, g + 25, ly, str(n), couleur)
    d.text((g + 66, ly - 16), contenu, font=police(24), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 18), precision, font=police(21), fill=GRIS, anchor="lm")
for (g, ly), couleur, texte in (((30, PLAN + 370), OR, "Boss"), ((180, PLAN + 370), BLEU, "Étape sans boss"),
                                ((30, PLAN + 415), VERT, "A à H : lettres (succès du mode normal)")):
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 50, ly), texte, font=police(21), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=88)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Sunqua_Peak_Fractal.jpg", "banniere-pic-de-sunqua.jpg", (1024, 512), (.5, .4))
reduire(C / "Sunqua_Peak_screenshot_1.jpg", "decor-porte.jpg", (800, 450))
reduire(C / "Sunqua_Peak_screenshot_2.jpg", "decor-caverne.jpg", (800, 450))
reduire(CAPTURES / "Sorrowful_Spellcaster.jpg", "vignette-ai-elementaire.jpg", (360, 440), (.5, .02))
reduire(CAPTURES / "Ai_Keeper_of_the_Peak.jpg", "vignette-ai-sombre.jpg", (360, 440), (.5, .06))
