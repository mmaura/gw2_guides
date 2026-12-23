# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 6 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile6/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile6/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte de l'aile publiée par le wiki. Les fonctions communes sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'aile 6")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
CADRE, ECHELLE, PANNEAU = (0, 0, 1600, 1600), .8, 330
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
# position de la pastille sur la carte du wiki, couleur, contenu, lieu
ETAPES = [
    ((330, 1420), BLEU, "Visite avec Zommoros", "Piles d'acquisition"),
    ((640, 1300), OR, "Amalgame conjuré", "Piles d'acquisition"),
    ((1006, 1280), BLEU, "Salles de tri, requin", "Tri et évaluation"),
    ((1248, 905), OR, "Jumeaux Largos", "Sources des arcanes"),
    ((1020, 434), BLEU, "Gardiens du bûcher", "Grande chaussée"),
    ((490, 434), OR, "Qadim", "Chaudron forgeconte"),
]


def pastille(d, x, y, numero, couleur, r=25):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(numero), font=police(28), fill=couleur, anchor="mm")


carte = Image.open(C / "Mythwright_Gambit_map.jpg").convert("RGB").crop(CADRE)
carte = ImageEnhance.Brightness(carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)).enhance(.9)
im = Image.new("RGB", (carte.width, carte.height + PANNEAU), SOMBRE)
im.paste(carte)
d = ImageDraw.Draw(im)
h = carte.height
d.text((30, h + 42), "Gambit de forgeconte", font=police(29), fill=BLANC, anchor="lm")
d.text((im.width - 30, h + 42), "Schéma, nord en haut. Parcours du sud-ouest vers le nord-ouest.", font=police(20), fill=GRIS, anchor="rm")
for n, ((x, y), couleur, contenu, lieu) in enumerate(ETAPES, 1):
    pastille(d, (x - CADRE[0]) * ECHELLE, (y - CADRE[1]) * ECHELLE, n, couleur)
    g, ly = 30 + (n - 1) % 3 * 420, h + 115 + (n - 1) // 3 * 85
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 66, ly - 15), contenu, font=police(23), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 17), lieu, font=police(19), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat de boss"), (BLEU, "Entre les boss"))):
    g, ly = 30 + i * 420, h + 285
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(19), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Mythwright_Gambit_loading_screen.jpg", "banniere-gambit-de-forgeconte.jpg", (1024, 512))
AILE = C.parents[1]
AMALGAME, LARGOS, QADIM = (AILE / f"{b}/schemas-source/captures" for b in ("amalgame-conjure", "jumeaux-largos", "qadim"))
for source, nom in ((C / "Mystic_Forge_Acquisition_Piles", "decor-piles-d-acquisition"), (C / "Miniature-Pet_Menagerie", "decor-menagerie-des-miniatures"),
                    (C / "Ectoplasmic_Containment", "decor-confinement-ectoplasmique"), (LARGOS / "Sorting_and_Appraisal", "decor-tri-et-evaluation"),
                    (C / "Arcane_Springs", "decor-sources-des-arcanes"), (QADIM / "Reliquary_Bridge", "decor-grande-chaussee"),
                    (QADIM / "Mythwright_Cauldron", "decor-chaudron-forgeconte")):
    reduire(f"{source}.jpg", f"{nom}.jpg", (1100, 619))
reduire(AMALGAME / "Conjured_Amalgamate.jpg", "vignette-amalgame-conjure.jpg", (360, 440), (.5, .3))
jumeaux = Image.new("RGB", (360, 440))
for i, (nom, centre) in enumerate((("Nikare", (.5, .1)), ("Kenut", (.4, .1)))):
    jumeaux.paste(ImageOps.fit(Image.open(LARGOS / f"{nom}.jpg").convert("RGB"), (179, 440), Image.LANCZOS, centering=centre), (i * 181, 0))
jumeaux.save(S / "vignette-jumeaux-largos.jpg", quality=88)
reduire(QADIM / "Qadim.jpg", "vignette-qadim.jpg", (360, 440), (.5, .2))
