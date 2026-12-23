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
FOND = fond_carte(C / "tuile_arene.png", (230, 256), 172, .6, 1)
VIDE = fond_carte(C / "tuile_arene.png", (230, 256), 110, .45, 5)
TOXIQUE, SOUFRE = (170, 220, 60, 170), (240, 190, 60, 170)


def geyser(p, a, r, couleur, bord):
    p.cercle(a, r, couleur, bord, 5)
    p.cercle(a, r * .28, (50, 40, 25, 255), bord, 3)


a = Panneau(FOND, "100 à 70 %")
for x, y in ((.75, .6), (.52, .48), (.72, .3)):
    geyser(a, (x, y), .13, TOXIQUE, (210, 255, 110))
a.tete(*URA, (0, 0), 120)
for x, y in ((-.3, -.18), (-.38, -.05), (-.24, -.3)):
    a.joueur((x, y), BLEU, .75)
a.joueur((-.8, -.45), VERT, .85)
a.fleche((-.12, -.2), (-.6, -.55), JAUNE, 9)
a.cercle((-.55, .25), .13, (255, 140, 40, 130), OR, 5)
a.joueur((-.55, .25), OR, .7)
b = Panneau(FOND, "70 à 40 %")
b.tete(*URA, (0, 0), 120)
for x, y in ((-.3, -.18), (-.38, -.05), (-.24, -.3)):
    b.joueur((x, y), BLEU, .75)
geyser(b, (-.36, -.18), .24, (240, 190, 60, 80), (255, 215, 110))
geyser(b, (.25, .82), .15, SOUFRE, (255, 215, 110))
geyser(b, (.5, -.35), .13, (255, 90, 50, 170), ROUGE)
b.jeton("F", (.32, -.3), 24, ROUGE)
c = Panneau(FOND, "40 à 0 %")
c.tete(*URA, (0, 0), 120)
for x, y in ((.7, -.55), (.5, -.42), (.3, -.32), (.45, -.65), (.25, -.6)):
    geyser(c, (x, y), .12, TOXIQUE, (210, 255, 110))
geyser(c, (-.6, .6), .15, SOUFRE, (255, 215, 110))
geyser(c, (.55, .5), .13, (255, 90, 50, 170), ROUGE)
for x, y in ((-.3, -.1), (-.38, .03), (-.24, -.22)):
    c.joueur((x, y), BLEU, .75)
c.joueur((-.85, .1), VERT, .85)
bande([a, b, c], S / "schema-geysers.jpg", "Vert-jaune : toxique. Jaune : sulfurique. Rouge : rejeton de Titan (F : ennemi). Joueur vert : appât.", 1600)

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
cote_a_cote([(C / "Toxic_Geyser.jpg", "Geyser toxique", (.5, .5)), (C / "Bloodstone_Shard.jpg", "Éclat de pierre de sang", (.5, .5))], S / "decor-geyser-eclat.jpg", (380, 380))
