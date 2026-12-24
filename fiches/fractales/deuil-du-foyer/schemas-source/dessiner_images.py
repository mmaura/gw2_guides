#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page du Deuil du foyer et dessine son parcours. Dépendance : Pillow.

    python3 fiches/fractales/deuil-du-foyer/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/deuil-du-foyer/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Fond : carte du wiki, dans les captures de la fiche du boss. Les six fragments sont placés d'après
« All That Remains map.jpg » (wiki), qui montre la même carte en plus grand : `pt()` convertit ses pixels.
Cette carte ne nomme pas les points. Leur ordre et le trajet sont déduits du parcours écrit par le wiki
allemand et par Hardstuck, en partant du point de passage situé à l'est.
Les captures sont réduites à 1600 px de large. Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page du Deuil du foyer")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
CAPTURES = C.parents[1] / "ombre-murmurante/schemas-source/captures"
SOMBRE, GRIS, ROSE = (20, 20, 25), (190, 190, 200), (255, 150, 190)
CADRE = (150, 200, 820, 560)  # partie utile de la carte
LARGEUR = 1200
E = LARGEUR / (CADRE[2] - CADRE[0])
PLAN = round((CADRE[3] - CADRE[1]) * E)


def pt(x, y):
    """Pixel de la carte des fragments vers pixel du schéma."""
    return (175 + (x - 80) * .6355 - CADRE[0]) * E, (222 + (y - 37) * .637 - CADRE[1]) * E


def pastille(d, p, texte, couleur, r=23, taille=27):
    x, y = p
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=4)
    d.text((x, y), texte, font=police(taille), fill=couleur, anchor="mm")


def trait(d, points):
    """Ligne pointillée qui suit les points, en pixels de la carte des fragments."""
    points = [pt(*p) for p in points]
    for (x, y), (u, v) in zip(points, points[1:]):
        n = max(1, round(((u - x) ** 2 + (v - y) ** 2) ** .5 / 13))
        for i in range(n):
            a, b = x + (u - x) * i / n, y + (v - y) * i / n
            d.ellipse((a - 4, b - 4, a + 4, b + 4), fill=BLANC, outline=SOMBRE)


im = Image.open(CAPTURES / "Kinfall_Fractal_map.jpg").convert("RGB").crop(CADRE).resize((LARGEUR, PLAN), Image.LANCZOS)
fond = Image.new("RGB", (LARGEUR, PLAN + 130), SOMBRE)
fond.paste(ImageEnhance.Brightness(im).enhance(.8), (0, 0))
d = ImageDraw.Draw(fond)

trait(d, [(610, 317), (555, 290), (500, 215), (443, 160), (410, 205), (345, 235), (320, 185), (290, 150),
          (240, 185), (150, 200), (125, 260), (188, 298), (195, 345), (255, 410), (320, 400), (370, 420), (455, 398)])
for numero, p in (("1", (610, 317)), ("2", (443, 152)), ("3", (290, 150)), ("4", (165, 235)), ("5", (195, 300)), ("6", (460, 396))):
    pastille(d, pt(*p), numero, BLEU)
for lettre, p in zip("ABCDEF", ((542, 380), (581, 212), (210, 136), (92, 166), (162, 350), (359, 385))):
    pastille(d, pt(*p), lettre, ROSE, 18, 22)
pastille(d, pt(915, 370), "7", OR, 28, 32)
d.text((pt(915, 370)[0], pt(915, 370)[1] + 50), "Ombre murmurante", font=police(24), fill=OR, anchor="mm", stroke_width=4, stroke_fill=SOMBRE)

y = PLAN + 38
pastille(d, (45, y), "1", BLEU)
d.text((80, y), "Étapes du parcours", font=police(23), fill=BLANC, anchor="lm")
pastille(d, (400, y), "A", ROSE, 18, 22)
d.text((430, y), "Fragments mnémoniques", font=police(23), fill=BLANC, anchor="lm")
pastille(d, (820, y), "7", OR)
d.text((855, y), "Boss", font=police(23), fill=BLANC, anchor="lm")
d.text((30, y + 58), "Schéma, nord en haut. Trajet et ordre des lettres déduits des guides, non officiels", font=police(22), fill=GRIS, anchor="lm")
fond.save(S / "schema-parcours.jpg", quality=88)


def reduire(source, nom, taille, centre=(.5, .5), lumiere=1.):
    im = ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre)
    ImageEnhance.Brightness(im).enhance(lumiere).save(S / nom, quality=88)


reduire(C / "Absolution_screenshot_14.jpg", "banniere-deuil-du-foyer.jpg", (1024, 480), (.5, .6), 1.2)
reduire(C / "Absolution_screenshot_13.jpg", "decor-kodans.jpg", (640, 360), (.5, .5), 1.15)
reduire(C / "Absolution_screenshot_12.jpg", "decor-ruines.jpg", (560, 420))
reduire(C / "Absolution_screenshot_06.jpg", "decor-crevasse.jpg", (560, 420), (.35, .5))
reduire(CAPTURES / "Legendary_Whispering_Shadow.jpg", "vignette-ombre-murmurante.jpg", (360, 440))
