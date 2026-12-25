#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page du Trône solitaire et dessine son plan. Dépendance : Pillow.

    python3 fiches/fractales/trone-solitaire/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/trone-solitaire/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

La carte du wiki ne montre que l'estrade centrale : les quatre autres sont placées sur un plan de principe,
sans échelle, qui ne donne que leur ordre. Seule l'estrade centrale vient de la carte (centre au
pixel 494 ; 492, bord à 102 pixels). Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page du Trône solitaire")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
CAPTURES = C.parents[1] / "tyran-eternel/schemas-source/captures"
SOMBRE, GRIS = (20, 20, 25), (205, 205, 215)
LARGEUR, HAUTEUR = 1000, 700
# numéro, nom, danger, centre, rayon, couleur (celles des éléments dans la fiche du Tyran)
ETAPES = (
    ("1", "Départ", ("Présage",), (110, 540), 52, BLANC),
    ("2", "Feu", ("Murs", "de flammes"), (330, 540), 62, (255, 110, 50)),
    ("3", "Glace", ("Lutins", "du givre"), (550, 540), 62, (150, 220, 255)),
    ("4", "Terre", ("Anneaux", "de jade"), (770, 540), 62, (215, 170, 105)),
    ("5", "Air", ("Éclairs",), (850, 270), 62, (215, 160, 255)),
    ("6", "Estrade centrale", ("Tyran éternel",), (430, 220), 130, OR),
)


def fleche(d, a, b, ra, rb, couleur=BLANC):
    """Flèche en pointillés entre les bords de deux disques : le trajet se fait en vol."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = (dx * dx + dy * dy) ** .5
    ux, uy = dx / n, dy / n
    t, fin = ra + 16, n - rb - 34
    while t < fin:
        x, y = a[0] + ux * t, a[1] + uy * t
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=couleur)
        t += 17
    x, y = a[0] + ux * (n - rb - 12), a[1] + uy * (n - rb - 12)
    d.polygon(((x, y), (x - ux * 24 - uy * 14, y - uy * 24 + ux * 14), (x - ux * 24 + uy * 14, y - uy * 24 - ux * 14)), fill=couleur)


def texte(d, x, y, t, taille, couleur):
    d.text((x, y), t, font=police(taille), fill=couleur, anchor="mm", stroke_width=4, stroke_fill=SOMBRE)


vue = ImageOps.fit(Image.open(CAPTURES / "Solitary_Throne_Fractal.jpg").convert("RGB"), (LARGEUR, HAUTEUR), Image.LANCZOS)
im = ImageEnhance.Brightness(vue.filter(ImageFilter.GaussianBlur(14))).enhance(.38)
carte = Image.open(CAPTURES / "Solitary_Throne_Fractal_map.jpg").convert("RGB")
_, _, _, (cx, cy), r, _ = ETAPES[-1]
disque = carte.crop((392, 390, 596, 594)).resize((2 * r, 2 * r), Image.LANCZOS)
masque = Image.new("L", disque.size, 0)
ImageDraw.Draw(masque).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
im.paste(ImageEnhance.Brightness(disque).enhance(.75), (cx - r, cy - r), masque)

d = ImageDraw.Draw(im)
for a, b in zip(ETAPES, ETAPES[1:]):
    fleche(d, a[3], b[3], a[4], b[4])
for numero, nom, danger, (x, y), r, couleur in ETAPES:
    if numero != "6":
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(c // 4 for c in couleur), outline=couleur, width=5)
        texte(d, x, y, numero, 38, couleur)
        haut = y - r - 54 if numero == "5" else y + r + 24  # au-dessus : la flèche arrive par le bas
    else:
        d.ellipse((x - r, y - r, x + r, y + r), outline=couleur, width=6)
        d.ellipse((x - 32, y - 32, x + 32, y + 32), fill=SOMBRE, outline=couleur, width=5)
        texte(d, x, y, numero, 38, couleur)
        haut = y + r + 26
    texte(d, x, haut, nom, 26, couleur)
    for i, ligne in enumerate(danger):
        texte(d, x, haut + 30 + 25 * i, ligne, 21, GRIS)
d.text((24, 32), "Schéma de principe, sans échelle", font=police(22), fill=GRIS, anchor="lm", stroke_width=4, stroke_fill=SOMBRE)
im.save(S / "schema-parcours.jpg", quality=88)


def reduire(source, nom, taille, centre=(.5, .5), lumiere=1.):
    im = ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre)
    ImageEnhance.Brightness(im).enhance(lumiere).save(S / nom, quality=88)


reduire(C / "The_Burden_of_Seeing_loading_screen_Solitary_Throne.jpg", "banniere-trone-solitaire.jpg", (1024, 480), (.5, .6), 1.15)
reduire(CAPTURES / "Isgarren_Arcane_Battlestaff.jpg", "vignette-tyran-eternel.jpg", (360, 440), (.5, 0))
