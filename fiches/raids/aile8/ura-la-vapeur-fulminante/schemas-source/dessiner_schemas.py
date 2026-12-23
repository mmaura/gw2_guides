# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Ura, la vapeur fulminante et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile8/ura-la-vapeur-fulminante/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile8/ura-la-vapeur-fulminante/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Ura, la vapeur fulminante")
URA = (C / "Ura.jpg", (.5, .2, .12))
ECLAT = (C / "Bloodstone_Shard.jpg", (.5, .24, .2))
FOND = fond_carte(C / "tuile_arene.png", (225, 268), 130, .6, 1)
VIDE = fond_carte(C / "tuile_arene.png", (230, 256), 110, .45, 5)
TOXIQUE, SOUFRE = (170, 220, 60, 170), (240, 190, 60, 170)


def geyser(p, a, r, couleur, bord):
    p.cercle(a, r, couleur, bord, 5)
    p.cercle(a, r * .28, (50, 40, 25, 255), bord, 3)


def g(x, y):
    """Position relevée sur un plan de l'arène de 752 x 800 pixels, ramenée au repère du panneau."""
    return ((.625 * x + 149) * .575 - 225) / 86.7, (275.2 - (.644 * y + 215) * .575) / 86.7


DEPART = g(367, 449)
TOXIQUES = [(610, 383), (542, 254), (594, 516), (542, 442), (460, 365), (425, 238), (517, 593),
            (448, 472), (366, 331), (446, 607), (371, 481), (268, 375), (331, 605), (224, 515)]
TITANS = [(390, 346), (502, 411), (494, 521), (355, 552), (290, 445)]
ZONE = [(100, 390), (115, 300), (200, 185), (290, 120), (415, 125), (420, 175), (325, 260), (235, 320), (205, 400)]

a = Panneau(FOND, "Geysers toxiques : ordre d'apparition")
a.cercle(DEPART, .2, (90, 170, 255, 90), BLEU, 4)
a.tete(*URA, DEPART, 100)
for n, q in enumerate(TOXIQUES, 1):
    a.jeton(str(n), g(*q), 27, (190, 235, 90))
bande([a], S / "schema-arene.jpg", "Début : 1. Sous 70 % en défi : 8. Sous 40 % : 7.", 820)

b = Panneau(FOND, "Dès 70 %")
b.calque(lambda d: d.polygon([b.pos(g(*q)) for q in ZONE], fill=(110, 230, 120, 110), outline=(140, 255, 160, 255)))
b.texte("Geysers sulfuriques", *b.pos(g(250, 235)), 24, VERT)
b.tete(*URA, DEPART, 100)
for q in TITANS:
    b.jeton("T", g(*q), 27, ROUGE)
for x, y in ((320, 385), (345, 370), (300, 400)):
    b.joueur(g(x, y), BLEU, .7)
b.joueur(g(285, 330), OR, .8)
b.fleche(g(270, 318), g(225, 280), OR, 8)
bande([b], S / "schema-phases.jpg", "T : rejeton de Titan. Orange : joueur visé. Places approximatives.", 820)

p = Panneau(VIDE)
p.cercle((-.45, -.05), .34, (255, 140, 40, 120), OR, 10)
p.joueur((-.45, -.05), BLEU, 1.4)
p.cercle((.5, .2), .3, (150, 210, 255, 110), BLANC, 8)
p.joueur((.5, .2), BLEU, 1.2)
p.cercle((.5, -.35), .16, (255, 255, 255, 200), BLANC, 5)
p.fleche((-.05, 0), (.12, .06), JAUNE, 10)
signal(p, S / "signal-bulle.jpg")
p = Panneau(VIDE)
for r in (.2, .38, .58):
    p.cercle((0, 0), r, None, OR, 11)
p.joueur((0, .02), BLEU, 1.5)
u, v = p.pos((0, .33))
p.calque(lambda d: d.ellipse((u - 28, v - 28, u + 28, v + 28), fill=(20, 20, 20, 255), outline=(255, 255, 255, 255), width=5))
p.calque(lambda d: d.line((u, v, u, v - 18), fill=(255, 255, 255, 255), width=5))
p.calque(lambda d: d.line((u, v, u + 13, v + 5), fill=(255, 255, 255, 255), width=5))
p.ecran((255, 130, 200))
signal(p, S / "signal-conduit.jpg")
p = Panneau(VIDE)
p.cercle((0, 0), .72, None, OR, 40)
for t in range(0, 360, 24):
    p.cercle(pol(.72, t), .075, (130, 105, 75, 255), (40, 30, 20), 4)
for x, y in ((-.15, 0), (.12, .08), (.05, -.2)):
    p.joueur((x, y), BLEU, 1.1)
signal(p, S / "signal-prison.jpg")
p = Panneau(VIDE)
p.fleche((-.55, 0), (.4, 0), OR, 30)
p.cercle((.6, 0), .32, (255, 60, 40, 130), ROUGE, 10)
p.tete(*URA, (-.8, 0), 170)
p.joueur((.6, .02), VERT, 1.4)
signal(p, S / "signal-propulsion.jpg")
p = Panneau(VIDE)
p.cercle((0, 0), .85, (255, 140, 40, 110), OR, 12)
p.tete(*URA, (0, .1), 180)
p.fleche((0, -.28), (0, -.55), JAUNE, 13)
signal(p, S / "signal-bond.jpg")
p = Panneau(VIDE)
p.tete(*URA, (0, -.08), 250)
p.barre()
signal(p, S / "signal-barre.jpg")
capture(C / "Ura.jpg", S / "portrait-ura.jpg", 960)
cote_a_cote([(C / "Toxic_Geyser.jpg", "Geyser toxique", (.5, .5)), (C / "Bloodstone_Shard.jpg", "Fragment de pierre de sang", (.5, .5))], S / "decor-geyser-eclat.jpg", (380, 380))
cote_a_cote([(C / "Fumaroller.jpg", "Fumerolle", (.5, .5)), (C / "Ventshot.jpg", "Tirevent", (.5, .5))], S / "portraits-ennemis.jpg", (400, 340))
