# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 1 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile1/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile1/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Carte_Vallee.jpg vient des tuiles officielles (tiles.guildwars2.com/1/1/6) : coin nord-ouest en
ORIGINE, deux unités de carte par pixel. Les lieux sont ceux de l'API (continents/1/floors/1/
regions/10/maps/1062).
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

ICI = Path(__file__).resolve().parent
CAPTURES = ICI / "captures"
AILE = ICI.parent

args = argparse.ArgumentParser(description="Images de la page de l'aile 1")
args.add_argument("--sortie", type=Path, default=AILE / "images")
args.add_argument("--police", default="DejaVuSans-Bold.ttf", help="police grasse TrueType")
args = args.parse_args()
args.sortie.mkdir(parents=True, exist_ok=True)

ORIGINE = (36224, 27396)
CADRE = (60, 690, 440, 1500)  # partie utile de Carte_Vallee.jpg, en pixels
ECHELLE = 1.5
PANNEAU = 470
SOMBRE, BLANC, GRIS = (20, 20, 25), (255, 255, 255), (190, 190, 200)
OR, BLEU = (255, 200, 90), (150, 220, 255)
ETAPES = [
    ((36664, 29918), OR, "Pylônes mystérieux", "Gardien de la Vallée"),
    ((36742, 29422), BLEU, "Avant-poste abandonné", "Bois des esprits"),
    ((36638, 29242), BLEU, "Repos du bandit", "Cimetière"),
    ((36932, 29245), OR, "Perchoir de Gorseval", "Gorseval le Disparate"),
    ((36651, 28925), OR, "Le Poêlon", "Sabetha la saboteuse"),
]


def police(taille):
    return ImageFont.truetype(args.police, taille)


def pastille(d, x, y, numero, couleur, r=25):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(numero), font=police(28), fill=couleur, anchor="mm")


def plan():
    carte = Image.open(CAPTURES / "Carte_Vallee.jpg").convert("RGB").crop(CADRE)
    carte = carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)
    carte = ImageEnhance.Brightness(carte).enhance(.85)
    im = Image.new("RGB", (carte.width + PANNEAU, carte.height), SOMBRE)
    im.paste(carte)
    d = ImageDraw.Draw(im)
    points = [(((x - ORIGINE[0]) / 2 - CADRE[0]) * ECHELLE, ((y - ORIGINE[1]) / 2 - CADRE[1]) * ECHELLE)
              for (x, y), *_ in ETAPES]
    g = carte.width + 30
    d.text((g, 50), "Vallée des esprits", font=police(34), fill=BLANC, anchor="lm")
    d.text((g, 92), "Schéma, nord en haut", font=police(20), fill=GRIS, anchor="lm")
    for n, ((x, y), (_, couleur, lieu, contenu)) in enumerate(zip(points, ETAPES), 1):
        pastille(d, x, y, n, couleur)
        ly = 190 + (n - 1) * 130
        pastille(d, g + 25, ly, n, couleur)
        d.text((g + 68, ly - 17), contenu, font=police(26), fill=couleur, anchor="lm")
        d.text((g + 68, ly + 18), lieu, font=police(20), fill=GRIS, anchor="lm")
    for i, (couleur, texte) in enumerate(((OR, "Boss"), (BLEU, "Étape entre deux boss"))):
        ly = 880 + i * 45
        d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
        d.text((g + 68, ly), texte, font=police(20), fill=GRIS, anchor="lm")
    im.save(args.sortie / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    im = Image.open(source).convert("RGB")
    ImageOps.fit(im, taille, Image.LANCZOS, centering=centre).save(args.sortie / nom, quality=88)


plan()
reduire(CAPTURES / "Spirit_Vale_loading_screen.jpg", "banniere-vallee-des-esprits.jpg", (1024, 512))
for source, nom in (("Spirit_Woods", "decor-bois-des-esprits"), ("Gorsevals_Perch", "decor-perchoir-de-gorseval"),
                    ("The_Skillet", "decor-le-poelon")):
    reduire(CAPTURES / f"{source}.jpg", f"{nom}.jpg", (1100, 619))
for boss, centre in (("gardien-de-la-vallee", (.5, .2)), ("gorseval-le-disparate", (.5, .5)),
                     ("sabetha-la-saboteuse", (.5, .1))):
    reduire(AILE / boss / "images" / f"portrait-{boss}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
