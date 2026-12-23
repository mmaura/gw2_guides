# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'aile 5 et dessine son plan. Dépendance : Pillow.

    python3 fiches/raids/aile5/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/raids/aile5/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte de l'aile publiée par le wiki. Les fonctions communes sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'aile 5")
police, OR, BLEU, BLANC = commun.police, commun.OR, commun.BLEU, commun.BLANC
CADRE, ECHELLE, PANNEAU = (0, 0, 1600, 853), .8, 405
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
# position de la pastille sur la carte du wiki, couleur, contenu, lieu
ETAPES = [
    ((225, 405), BLEU, "Arrivée avec Glenna", "Ruines assiégées"),
    ((378, 397), OR, "Horreur sans âme", "Provenance de la rivière"),
    ((785, 575), BLEU, "Escorte de Desmina", "Rivière des âmes"),
    ((905, 150), OR, "Roi brisé", "Statue de la glace"),
    ((850, 695), OR, "Mangeur d'âmes", "Statue de la mort"),
    ((1230, 180), OR, "Les deux yeux", "Statue des ténèbres (grotte)"),
    ((1290, 395), OR, "Dhuum", "Hall du jugement"),
]


def pastille(d, x, y, numero, couleur, r=25):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), str(numero), font=police(28), fill=couleur, anchor="mm")


carte = Image.open(C / "Hall_of_Chains_map.jpg").convert("RGB").crop(CADRE)
carte = ImageEnhance.Brightness(carte.resize([round(c * ECHELLE) for c in carte.size], Image.LANCZOS)).enhance(.9)
im = Image.new("RGB", (carte.width, carte.height + PANNEAU), SOMBRE)
im.paste(carte)
d = ImageDraw.Draw(im)
h = carte.height
d.text((30, h + 42), "Salle des chaînes", font=police(29), fill=BLANC, anchor="lm")
d.text((im.width - 30, h + 42), "Schéma, nord en haut. Parcours de l'ouest vers l'est.", font=police(20), fill=GRIS, anchor="rm")
for n, ((x, y), couleur, contenu, lieu) in enumerate(ETAPES, 1):
    pastille(d, (x - CADRE[0]) * ECHELLE, (y - CADRE[1]) * ECHELLE, n, couleur)
    g, ly = 30 + (n - 1) % 3 * 420, h + 115 + (n - 1) // 3 * 85
    pastille(d, g + 25, ly, n, couleur)
    d.text((g + 66, ly - 15), contenu, font=police(23), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 17), lieu, font=police(19), fill=GRIS, anchor="lm")
for i, (couleur, texte) in enumerate(((OR, "Combat"), (BLEU, "Étape sans combat"))):
    g, ly = 30 + i * 420, h + 360
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(19), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


AILE = C.parents[1]
STATUES = AILE / "statues-de-grenth/schemas-source/captures"
reduire(C / "Hall_of_Chains_loading_screen.jpg", "banniere-salle-des-chaines.jpg", (1024, 512))
for source, nom in ((C / "Besieged_Ruins.jpg", "ruines-assiegees"), (C / "Rivers_Provenance.jpg", "provenance-de-la-riviere"),
                    (STATUES / "River_of_Souls.jpg", "riviere-des-ames"), (STATUES / "Statue_of_Ice.jpg", "statue-de-la-glace"),
                    (STATUES / "Statue_of_Death_and_Resurrection.jpg", "statue-de-la-mort"),
                    (STATUES / "Statue_of_Darkness.jpg", "statue-des-tenebres"), (C / "Hall_of_Judgment.jpg", "hall-du-jugement")):
    reduire(source, f"decor-{nom}.jpg", (1100, 619))
for boss, source, centre in (("horreur-sans-ame", "Soulless_Horror", (.5, .1)), ("statues-de-grenth", "Broken_King", (.5, .3)),
                             ("dhuum", "Dhuum", (.58, .5))):
    reduire(AILE / boss / "schemas-source/captures" / f"{source}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
