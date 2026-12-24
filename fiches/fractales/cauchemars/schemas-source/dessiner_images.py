# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de la fractale des Cauchemars et dessine son plan. Dépendance : Pillow.

    python3 fiches/fractales/cauchemars/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/cauchemars/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte publiée par le wiki (captures de la fiche de MAMA). Les places des cadavres viennent du plan
du succès « Escouade de récupération » du wiki. Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de la fractale des Cauchemars")
police, OR, BLEU, BLANC, VERT = commun.police, commun.OR, commun.BLEU, commun.BLANC, commun.VERT
FRACTALE = C.parents[1]
CADRE, ECHELLE, PANNEAU = (60, 35, 560, 575), 1.8, 560
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
# position sur la carte du wiki, couleur, contenu, précision
ETAPES = [
    ((118, 97), BLEU, "Arrivée", "Présage du mode défi"),
    ((318, 108), OR, "MAMA", "Après trois chevaliers d'assaut"),
    ((452, 229), BLEU, "Deux autels", "Un de chaque côté"),
    ((457, 325), BLEU, "Trois autels", "Ouest, centre, est"),
    ((432, 462), BLEU, "Lac et rampe", "Explosions sur la rampe"),
    ((230, 490), OR, "Siax", "Après les hallucinations"),
    ((229, 303), OR, "Ensolyss", "Accès par le tremplin"),
]
CADAVRES = [((108, 212), "A"), ((416, 150), "B"), ((400, 314), "C"), ((346, 446), "D"), ((203, 434), "E")]
TRAJET = [(118, 97), (112, 150), (128, 188), (165, 160), (205, 125), (240, 105), (318, 108), (395, 125), (440, 165), (452, 229), (457, 325),
          (484, 375), (478, 425), (432, 462), (370, 505), (295, 528), (230, 490), (230, 420), (229, 303)]


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), texte, font=police(taille), fill=couleur, anchor="mm")


def ecran(p):
    return (p[0] - CADRE[0]) * ECHELLE, (p[1] - CADRE[1]) * ECHELLE


carte = Image.open(FRACTALE / "mama/schemas-source/captures/Carte_Cauchemars.jpg").convert("RGB").crop(CADRE)
carte = ImageEnhance.Brightness(carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)).enhance(.9)
im = Image.new("RGB", (carte.width, carte.height + PANNEAU), SOMBRE)
im.paste(carte)
d = ImageDraw.Draw(im)
h = carte.height
d.line([ecran(p) for p in TRAJET], fill=BLANC, width=5, joint="curve")
for p, lettre in CADAVRES:
    pastille(d, *ecran(p), lettre, VERT, 17, 20)
d.text((30, h + 42), "Fractale des Cauchemars", font=police(29), fill=BLANC, anchor="lm")
d.text((im.width - 30, h + 42), "Schéma, nord en haut", font=police(20), fill=GRIS, anchor="rm")
for n, (p, couleur, contenu, precision) in enumerate(ETAPES, 1):
    pastille(d, *ecran(p), str(n), couleur)
    g, ly = 30 + (n - 1) % 2 * 430, h + 110 + (n - 1) // 2 * 85
    pastille(d, g + 25, ly, str(n), couleur)
    d.text((g + 66, ly - 15), contenu, font=police(23), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 17), precision, font=police(19), fill=GRIS, anchor="lm")
for (g, ly), couleur, texte in (((30, h + 460), OR, "Boss"), ((460, h + 460), BLEU, "Étape sans boss"),
                                ((30, h + 510), VERT, "A à E : cadavres du succès « Escouade de récupération »")):
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(19), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Tower_of_Nightmares_loading_screen.jpg", "banniere-tour-des-cauchemars.jpg", (1024, 512))
reduire(C / "Nightmare_Fractal.jpg", "decor-premiere-salle.jpg", (1100, 619))
reduire(C / "Harbinger_of_Woe.jpg", "presage.jpg", (480, 584))
reduire(FRACTALE / "siax-le-corrompu/schemas-source/captures/Autel.jpg", "decor-autel.jpg", (1000, 563))
for boss, source, centre in (("mama", "MAMA", (.5, .5)), ("siax-le-corrompu", "Siax", (.5, .3)), ("ensolyss", "Ensolyss", (.5, .3))):
    reduire(FRACTALE / boss / "schemas-source/captures" / f"{source}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
