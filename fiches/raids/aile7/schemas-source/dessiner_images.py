# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 7 et dessine ses plans. Dépendance : Pillow.

    python3 fiches/raids/aile7/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile7/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte de l'aile publiée par le wiki allemand. Les fonctions communes sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'aile 7")
police, OR, BLEU, BLANC, VERT = commun.police, commun.OR, commun.BLEU, commun.BLANC, commun.VERT
CADRE, ECHELLE, PANNEAU = (100, 100, 1800, 1560), .75, 330
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
# position de la pastille sur la carte du wiki, couleur, contenu, lieu
ETAPES = [
    ((965, 1330), BLEU, "Fragments et porte", "Sanctuaire prismatique"),
    ((965, 855), BLEU, "Fontaine, carrefour", "Axe des pierres des lignes de force"),
    ((1518, 830), OR, "Cardinale Adina", "Arène de basalte"),
    ((375, 640), OR, "Cardinal Sabir", "Conservatoire fracturé"),
    ((965, 350), OR, "Qadim l'Inégalé", "Stade du souverain"),
]
LIVRES = [(925, 812), (1187, 822), (1352, 787), (1362, 756), (613, 576), (248, 783)]
ESPION = (1122, 251)


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5 if r > 20 else 3)
    d.text((x, y), str(texte), font=police(taille), fill=couleur, anchor="mm")


def carte(lumiere):
    im = Image.open(C / "Schluessel_von_Ahdashim_Karte.jpg").convert("RGB").crop(CADRE)
    im = im.resize([round(c * ECHELLE) for c in im.size], Image.LANCZOS)
    return ImageEnhance.Brightness(im).enhance(lumiere)


def place(p):
    return (p[0] - CADRE[0]) * ECHELLE, (p[1] - CADRE[1]) * ECHELLE


fond = carte(.85)
im = Image.new("RGB", (fond.width, fond.height + PANNEAU), SOMBRE)
im.paste(fond)
d = ImageDraw.Draw(im)
h = fond.height
d.text((30, h + 42), "La clé d'Ahdashim", font=police(29), fill=BLANC, anchor="lm")
d.text((im.width - 30, h + 42), "Schéma, nord en haut. Étapes 3 et 4 : ordre au choix.", font=police(20), fill=GRIS, anchor="rm")
for n, (p, couleur, contenu, lieu) in enumerate(ETAPES, 1):
    pastille(d, *place(p), n, couleur)
    g, ly = 30 + (n - 1) % 3 * 420, h + 115 + (n - 1) // 3 * 85
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 66, ly - 15), contenu, font=police(23), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 17), lieu, font=police(17), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat de boss"), (BLEU, "Avant les boss"))):
    g, ly = 30 + i * 420, h + 285
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(19), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)

fond = carte(.7)
im = Image.new("RGB", (fond.width, fond.height + 60), SOMBRE)
im.paste(fond)
d = ImageDraw.Draw(im)
for n, p in enumerate(LIVRES, 1):
    x, y = place(p)
    pastille(d, x + (20 if n == 4 else 0), y - (10 if n == 4 else 0), n, VERT, 18, 21)
pastille(d, *place(ESPION), "?", OR, 18, 22)
d.text((30, fond.height + 30), "1 à 6 : livres.  ? : l'espion de Zommoros.  Nord en haut.", font=police(21), fill=BLANC, anchor="lm")
d.text((im.width - 30, fond.height + 30), "SCHÉMA", font=police(24), fill=(255, 220, 90), anchor="rm")
im.save(S / "schema-livres.jpg", quality=88)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "The_Key_of_Ahdashim_loading_screen.jpg", "banniere-la-cle-d-ahdashim.jpg", (1024, 512))
for source, nom in (("Prism_Sanctuary", "sanctuaire-prismatique"), ("Gates_of_Ahdashim", "portes-d-ahdashim"), ("Keys_Fountain", "fontaine-de-la-cle"),
                    ("Earthen_Shrine", "sanctuaire-de-la-terre"), ("Fractured_Conservatory", "conservatoire-fracture"),
                    ("Sovereigns_Stadium", "stade-du-souverain"), ("Well_of_Ahdashim", "puits-d-ahdashim")):
    reduire(C / f"{source}.jpg", f"decor-{nom}.jpg", (1100, 619))
AILE = C.parents[1]
for source, nom, centre in (("cardinale-adina/schemas-source/captures/Cardinale_Adina", "cardinale-adina", (.5, .08)),
                            ("cardinal-sabir/schemas-source/captures/Cardinal_Sabir", "cardinal-sabir", (.5, .1)),
                            ("qadim-l-inegale/schemas-source/captures/Qadim_the_Peerless", "qadim-l-inegale", (.5, .1))):
    reduire(AILE / f"{source}.jpg", f"vignette-{nom}.jpg", (360, 440), centre)
