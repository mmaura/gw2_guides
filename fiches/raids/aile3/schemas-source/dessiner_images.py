# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 3 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile3/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile3/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte de l'aile publiée par le wiki. Les fonctions communes sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'aile 3")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
CADRE, ECHELLE, PANNEAU = (0, 230, 956, 1800), .64, 480
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
ETAPES = [
    ((608, 285), BLEU, "Enceinte et tunnel du répit", "Escorte de Glenna"),
    ((337, 894), OR, "Bastion du dévot", "Titan du fort"),
    ((348, 1263), BLEU, "Labyrinthe", "Château corrompu"),
    ((360, 1530), OR, "Tours au-dessus du château", "Xera"),
]


def pastille(d, x, y, numero, couleur, r=25):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(numero), font=police(28), fill=couleur, anchor="mm")


carte = Image.open(C / "Stronghold_of_the_Faithful_map.jpg").convert("RGB").crop(CADRE)
carte = ImageEnhance.Brightness(carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)).enhance(.85)
im = Image.new("RGB", (carte.width + PANNEAU, carte.height), SOMBRE)
im.paste(carte)
d = ImageDraw.Draw(im)
g = carte.width + 30
d.text((g, 50), "Forteresse des Fidèles", font=police(29), fill=BLANC, anchor="lm")
d.text((g, 92), "Schéma, nord en haut", font=police(20), fill=GRIS, anchor="lm")
for n, ((x, y), couleur, lieu, contenu) in enumerate(ETAPES, 1):
    pastille(d, (x - CADRE[0]) * ECHELLE, (y - CADRE[1]) * ECHELLE, n, couleur)
    ly = 190 + (n - 1) * 130
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 68, ly - 17), contenu, font=police(26), fill=couleur, anchor="lm")
    d.text((g + 68, ly + 18), lieu, font=police(20), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat de boss"), (BLEU, "Rencontre sans boss principal"))):
    ly = 760 + i * 45
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 68, ly), texte, font=police(20), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Stronghold_of_the_Faithful_loading_screen.jpg", "banniere-forteresse-des-fideles.jpg", (1024, 512))
for source, nom in (("Tunnel_of_Respite", "decor-tunnel-du-repit"), ("Zealots_Bastion", "decor-bastion-du-devot"),
                    ("Twisted_Castle", "decor-chateau-corrompu"), ("Temple_of_Awakening", "decor-temple-de-l-eveil")):
    reduire(C / f"{source}.jpg", f"{nom}.jpg", (1100, 619))
AILE = C.parents[1]
for boss, source, centre in (("titan-du-fort", "Keep_Construct", (.55, .2)), ("xera", "Xera", (.5, .05))):
    reduire(AILE / boss / "schemas-source/captures" / f"{source}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
