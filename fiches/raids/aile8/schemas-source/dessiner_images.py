# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 8 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile8/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile8/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est assemblé depuis les tuiles officielles de la carte (étage 1, zoom 7 : un pixel par unité de carte).
Les positions viennent de l'API (carte 1564, région 18). Les fonctions communes sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'aile 8")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
ORIGINE = (36608, 14592)  # coordonnées du coin haut gauche des tuiles assemblées
CADRE, ECHELLE, PANNEAU = (36640, 14640, 38090, 16120), .85, 330
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
# coordonnées de la carte du jeu, couleur, contenu, lieu
ETAPES = [
    ((36920, 15969), BLEU, "Le pont", "Traversée d'Eldrin"),
    ((37161, 15565), BLEU, "Sauver Glenna", "Camp de base"),
    ((36830, 14899), OR, "Decima", "Cour de l'antienne de la tempête"),
    ((37886, 15736), OR, "Greer", "Cour du porte-fléau"),
    ((37510, 15052), OR, "Ura", "Cour de la vapeur fulminante"),
]


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(texte), font=police(taille), fill=couleur, anchor="mm")


def place(p):
    return (p[0] - CADRE[0]) * ECHELLE, (p[1] - CADRE[1]) * ECHELLE


fond = Image.open(C / "tuiles_mont_balrior.png").convert("RGB")
fond = fond.crop([c - ORIGINE[i % 2] for i, c in enumerate(CADRE)])
fond = ImageEnhance.Brightness(fond.resize([round(c * ECHELLE) for c in fond.size], Image.LANCZOS)).enhance(.85)
im = Image.new("RGB", (fond.width, fond.height + PANNEAU), SOMBRE)
im.paste(fond)
d = ImageDraw.Draw(im)
h = fond.height
d.text((30, h + 42), "Mont Balrior", font=police(29), fill=BLANC, anchor="lm")
d.text((im.width - 30, h + 42), "Schéma, nord en haut. Étapes 3 et 4 : ordre au choix.", font=police(20), fill=GRIS, anchor="rm")
for n, (p, couleur, contenu, lieu) in enumerate(ETAPES, 1):
    pastille(d, *place(p), n, couleur)
    g, ly = 30 + (n - 1) % 3 * 400, h + 115 + (n - 1) // 3 * 85
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 66, ly - 15), contenu, font=police(23), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 17), lieu, font=police(17), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat de boss"), (BLEU, "Avant les boss"))):
    g, ly = 30 + i * 400, h + 285
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(19), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Mount_Balrior_loading_screen.jpg", "banniere-mont-balrior.jpg", (1024, 512))
for source, nom in (("Path_to_Balrior_raid_entrance", "chemin-vers-balrior"), ("Eldrin_Crossing", "traversee-d-eldrin"),
                    ("Base_Camp", "camp-de-base"), ("Stormsingers_Court", "cour-de-l-antienne-de-la-tempete"),
                    ("Greers_Lab", "laboratoire-de-greer"), ("Steamshriekers_Court", "cour-de-la-vapeur-fulminante"),
                    ("Uras_Throne", "trone-d-ura"), ("Magma_Confluence", "confluence-de-magma")):
    reduire(C / f"{source}.jpg", f"decor-{nom}.jpg", (1100, 619))
AILE = C.parents[1]
for source, nom, centre in (("greer-le-porte-fleau/schemas-source/captures/Greer", "greer-le-porte-fleau", (.5, .1)),
                            ("decima-l-antienne-de-la-tempete/schemas-source/captures/Decima", "decima-l-antienne-de-la-tempete", (.5, .1)),
                            ("ura-la-vapeur-fulminante/schemas-source/captures/Ura", "ura-la-vapeur-fulminante", (.5, .1))):
    reduire(AILE / f"{source}.jpg", f"vignette-{nom}.jpg", (360, 440), centre)
