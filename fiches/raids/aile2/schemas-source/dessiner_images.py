# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 2 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile2/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile2/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte de l'aile publiée par le wiki. Les lieux sont ceux de l'API (continents/1/floors/1/
regions/10/maps/1149), convertis en pixels d'après la position du temple sur cette carte.
"""
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

import commun

C, S = commun.preparer(__file__, "Images de la page de l'aile 2")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
TEMPLE, PIXEL, PAR_UNITE = (35720.6, 29196.4), (182, 647), 1.1715
CADRE, ECHELLE, PANNEAU = (0, 330, 991, 1950), .62, 470
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
ETAPES = [
    ((36297.1, 29445.6), OR, "Antre du Paressor", "Paressor"),
    ((35893.1, 29866.6), OR, "Camp de prisonniers", "Trio de bandits"),
    ((35935.3, 29314.7), BLEU, "Camp de travail", "Bandits des ruines"),
    ((35720.6, 29196.4), OR, "Temple de la rédemption", "Matthias Gabrel"),
]


def pastille(d, x, y, numero, couleur, r=25):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(numero), font=police(28), fill=couleur, anchor="mm")


carte = Image.open(C / "Salvation_Pass_map.jpg").convert("RGB").crop(CADRE)
carte = ImageEnhance.Brightness(carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)).enhance(.85)
im = Image.new("RGB", (carte.width + PANNEAU, carte.height), SOMBRE)
im.paste(carte)
d = ImageDraw.Draw(im)
g = carte.width + 30
d.text((g, 50), "Passage de la rédemption", font=police(29), fill=BLANC, anchor="lm")
d.text((g, 92), "Schéma, nord en haut", font=police(20), fill=GRIS, anchor="lm")
for n, ((x, y), couleur, lieu, contenu) in enumerate(ETAPES, 1):
    u, v = ((PIXEL[i] + (c - TEMPLE[i]) * PAR_UNITE - CADRE[i]) * ECHELLE for i, c in enumerate((x, y)))
    pastille(d, u, v, n, couleur)
    ly = 190 + (n - 1) * 130
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 68, ly - 17), contenu, font=police(26), fill=couleur, anchor="lm")
    d.text((g + 68, ly + 18), lieu, font=police(20), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat principal"), (BLEU, "Étape entre deux combats"))):
    ly = 760 + i * 45
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 68, ly), texte, font=police(20), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Salvation_Pass_loading_screen.jpg", "banniere-passage-de-la-redemption.jpg", (1024, 512))
for source, nom in (("Slothasors_Den", "decor-antre-du-paressor"), ("Prison_Camp", "decor-camp-de-prisonniers"),
                    ("Labor_Camp", "decor-camp-de-travail"), ("Temple_of_Salvation_interior", "decor-temple-de-la-redemption")):
    reduire(C / f"{source}.jpg", f"{nom}.jpg", (1100, 619))
AILE = C.parents[1]
for boss, source, centre in (("paressor", "Giant_Sloth", (.4, .2)), ("trio-de-bandits", "Berg", (.45, 0)),
                             ("matthias-gabrel", "Matthias_Gabrel", (.5, .3))):
    reduire(AILE / boss / "schemas-source/captures" / f"{source}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
