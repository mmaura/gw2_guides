#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de la Tour solitaire et dessine son plan. Dépendance : Pillow.

    python3 fiches/fractales/tour-solitaire/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/tour-solitaire/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

La carte du wiki ne montre que l'extérieur de la tour. L'intérieur est donc un plan de principe, sans
échelle, tiré des guides : départ, couloir de droite, couloir de gauche. L'arène d'Eparch est placée sur
la carte avec le calage de sa fiche (centre au pixel 672 ; 143, 28 unités par pixel, rayon 1190).
Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de la Tour solitaire")
police, OR, BLEU, BLANC, ROUGE = commun.police, commun.OR, commun.BLEU, commun.BLANC, commun.ROUGE
CAPTURES = C.parents[1] / "eparch/schemas-source/captures"
SOMBRE, GRIS, SALLE, COULOIR = (20, 20, 25), (190, 190, 200), (52, 56, 72), (38, 41, 52)
LARGEUR, HAUT = 1000, 560
CADRE = (40, 15, 960, 475)  # partie utile de la carte
E = LARGEUR / (CADRE[2] - CADRE[0])
PLAN = round((CADRE[3] - CADRE[1]) * E)


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), texte, font=police(taille), fill=couleur, anchor="mm")


def fleche(d, a, b, couleur=BLANC):
    """Flèche horizontale ou verticale."""
    (x, y), (u, v) = a, b
    d.line((x, y, u, v), fill=couleur, width=6)
    s = 1 if u + v > x + y else -1
    if y == v:
        d.polygon(((u + 14 * s, v), (u - 8 * s, v - 14), (u - 8 * s, v + 14)), fill=couleur)
    else:
        d.polygon(((u, v + 14 * s), (u - 14, v - 8 * s), (u + 14, v - 8 * s)), fill=couleur)


def salle(d, cadre, numero, titre, lignes, couleur):
    d.rounded_rectangle(cadre, 16, fill=SALLE, outline=couleur, width=4)
    x = (cadre[0] + cadre[2]) / 2
    pastille(d, x, cadre[1], numero, couleur)
    d.text((x, cadre[1] + 52), titre, font=police(23), fill=couleur, anchor="mm")
    for i, ligne in enumerate(lignes):
        d.text((x, cadre[1] + 88 + i * 29), ligne, font=police(20), fill=GRIS, anchor="mm")


im = Image.new("RGB", (LARGEUR, HAUT + PLAN + 80), SOMBRE)
d = ImageDraw.Draw(im)
d.text((30, 38), "Dans la tour", font=police(28), fill=BLANC, anchor="lm")
d.text((LARGEUR - 30, 38), "Schéma de principe, sans échelle", font=police(21), fill=GRIS, anchor="rm")

# couloirs, avec leurs zones de désespoir
for x0, x1, nom in ((270, 390, "gauche"), (610, 730, "droite")):
    d.rectangle((x0, 385, x1, 455), fill=COULOIR, outline=GRIS, width=2)
    for i in range(3):
        x = x0 + 25 + i * 35
        d.ellipse((x - 11, 409 + i % 2 * 22 - 11, x + 11, 409 + i % 2 * 22 + 11), outline=ROUGE, width=4)
    d.text(((x0 + x1) / 2, 478), nom, font=police(20), fill=GRIS, anchor="mm")
salle(d, (390, 330, 610, 510), "1", "Départ", ("Présage", "Singularité"), BLEU)
salle(d, (730, 330, 970, 510), "2", "Première salle", ("4 purificateurs",), BLEU)
salle(d, (30, 330, 270, 510), "3", "Porte", ("1 purificateur",), BLEU)
salle(d, (30, 100, 390, 260), "4", "Cérus et Deimos", ("Les deux en même temps",), OR)
fleche(d, (616, 370), (712, 370))
fleche(d, (384, 370), (288, 370))
fleche(d, (72, 324), (72, 280))
fleche(d, (396, 180), (560, 180), OR)
d.text((590, 166), "Portail vers", font=police(22), fill=OR, anchor="lm")
d.text((590, 196), "les jardins (plan du bas)", font=police(22), fill=OR, anchor="lm")
d.ellipse((590, 232, 612, 254), outline=ROUGE, width=4)
d.text((624, 243), "Zones de désespoir", font=police(20), fill=GRIS, anchor="lm")

# extérieur
carte = Image.open(CAPTURES / "Lonely_Tower_Fractal_map.jpg").convert("RGB").crop(CADRE).resize((LARGEUR, PLAN), Image.LANCZOS)
im.paste(ImageEnhance.Brightness(carte).enhance(.75), (0, HAUT))
d = ImageDraw.Draw(im)
x, y, r = (672 - CADRE[0]) * E, HAUT + (143 - CADRE[1]) * E, 1190 / 28 * E
d.ellipse((x - r, y - r, x + r, y + r), outline=OR, width=5)
pastille(d, x, y, "5", OR)
d.text((x + r + 14, y), "Eparch", font=police(26), fill=OR, anchor="lm", stroke_width=4, stroke_fill=SOMBRE)
d.text((30, HAUT + PLAN + 40), "Dans les jardins", font=police(28), fill=BLANC, anchor="lm")
d.text((LARGEUR - 30, HAUT + PLAN + 40), "Schéma, nord en haut, arène placée à l'œil", font=police(21), fill=GRIS, anchor="rm")
im.save(S / "schema-parcours.jpg", quality=88)


def reduire(source, nom, taille, centre=(.5, .5), lumiere=1.):
    im = ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre)
    ImageEnhance.Brightness(im).enhance(lumiere).save(S / nom, quality=88)


reduire(C / "The_Wizards_Tower_fractal.jpg", "banniere-tour-solitaire.jpg", (1024, 480), (.5, .3), 1.25)
reduire(CAPTURES / "Astral_Purifier_Node.jpg", "decor-purificateur.jpg", (560, 420))
reduire(C / "Cerus_fractal_02.jpg", "decor-cerus.jpg", (560, 420))
reduire(C / "Eparch_versus_Isgarren.jpg", "decor-eparch-isgarren.jpg", (560, 420), (.75, .5), 1.3)
reduire(CAPTURES / "Eparch.jpg", "vignette-eparch.jpg", (360, 440))
