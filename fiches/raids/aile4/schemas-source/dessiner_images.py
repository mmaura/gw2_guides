# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 4 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile4/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile4/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte de l'aile publiée par le wiki. Les fonctions communes sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'aile 4")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
CADRE, ECHELLE, PANNEAU = (0, 60, 1600, 840), .8, 330
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
# position de la pastille sur la carte du wiki, couleur, contenu, lieu
ETAPES = [
    ((1472, 563), BLEU, "Départ avec Glenna", "Eaux mystiques"),
    ((1224, 407), OR, "Cairn l'Indomptable", "Perchoir de Cairn"),
    ((748, 205), BLEU, "La pelle et l'éboulis", "Couloir de la mort"),
    ((746, 340), OR, "Surveillant mursaat", "Salle de jeux"),
    ((476, 362), OR, "Samarog", "Bureau du gardien"),
    ((297, 364), OR, "Deimos", "Cellule d'isolement"),
]


def pastille(d, x, y, numero, couleur, r=25):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(numero), font=police(28), fill=couleur, anchor="mm")


carte = Image.open(C / "Bastion_of_the_Penitent_map.jpg").convert("RGB").crop(CADRE)
carte = ImageEnhance.Brightness(carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)).enhance(.9)
im = Image.new("RGB", (carte.width, carte.height + PANNEAU), SOMBRE)
im.paste(carte)
d = ImageDraw.Draw(im)
h = carte.height
d.text((30, h + 42), "Bastion du pénitent", font=police(29), fill=BLANC, anchor="lm")
d.text((im.width - 30, h + 42), "Schéma, nord en haut. Parcours de l'est vers l'ouest.", font=police(20), fill=GRIS, anchor="rm")
for n, ((x, y), couleur, contenu, lieu) in enumerate(ETAPES, 1):
    pastille(d, (x - CADRE[0]) * ECHELLE, (y - CADRE[1]) * ECHELLE, n, couleur)
    g, ly = 30 + (n - 1) % 3 * 420, h + 115 + (n - 1) // 3 * 85
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 66, ly - 15), contenu, font=police(23), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 17), lieu, font=police(19), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat de boss"), (BLEU, "Étape sans combat"))):
    g, ly = 30 + i * 420, h + 285
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(19), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Bastion_of_the_Penitent_loading_screen.jpg", "banniere-bastion-du-penitent.jpg", (1024, 512))
for source, nom in (("Mystic_Waters", "decor-eaux-mystiques"), ("Death_Row", "decor-couloir-de-la-mort"),
                    ("Recreation_Sector", "decor-salle-de-jeux"), ("The_Wardens_Office", "decor-bureau-du-gardien"),
                    ("The_Lockdown", "decor-confinement")):
    reduire(C / f"{source}.jpg", f"{nom}.jpg", (1100, 619))
AILE = C.parents[1]
reduire(AILE / "cairn-l-indomptable/schemas-source/captures/Cairn_the_Indomitable_Arena.jpg", "decor-perchoir-de-cairn.jpg", (1100, 619))
for boss, source, centre in (("cairn-l-indomptable", "Cairn_the_Indomitable", (.45, .2)), ("surveillant-mursaat", "Mursaat_Overseer", (.5, .1)),
                             ("samarog", "Samarog", (.5, .9)), ("deimos", "Deimos", (.55, .3))):
    reduire(AILE / boss / "schemas-source/captures" / f"{source}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
