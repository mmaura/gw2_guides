# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Qadim l'Inégalé et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile7/qadim-l-inegale/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile7/qadim-l-inegale/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Qadim l'Inégalé")
QADIM = (C / "Qadim_the_Peerless.jpg", (.5, .3, .18))
PYLONE = (C / "Pylon.jpg", (.5, .45, .4))
FOND = fond_carte(C / "tuile_arene.png", (214, 201), 162, .55, 1)
PYLONES = {"N": 90, "SO": 210, "SE": 330}
ORBES = {"NE": 30, "NO": 150, "S": 270}
LAVE = (255, 110, 30, 170)


MARCHE = (120, 235, 235)


def arene(titre="", detruits=()):
    p = Panneau(FOND, titre)
    for n in detruits:
        p.cercle(pol(.6, PYLONES[n]), .32, LAVE, OR, 6)
    for n, t in PYLONES.items():
        if n not in detruits:
            p.jeton("P", pol(.6, t), 28, JAUNE)
    for t in ORBES.values():
        p.cercle(pol(.6, t), .15, (200, 120, 255, 110), VIOLET, 5)
    return p


def marche(p, de, vers):
    a, b = pol(.6, ORBES[de]), pol(.6, PYLONES[vers]) if vers else (0, 0)
    n = math.dist(a, b)
    r = .13 if vers else .22
    p.fleche(a, (b[0] + (a[0] - b[0]) * r / n, b[1] + (a[1] - b[1]) * r / n), MARCHE, 9)


def groupe(p, y=-.29):
    for x in (-.11, 0, .11):
        p.joueur((x, y), BLEU, .62)


a = arene("Combat normal")
a.tete(*QADIM, (0, 0), 100)
for t in (60, 120):
    a.fleche(pol(.38, t), pol(.95, t), VIOLET, 12)
    a.joueur(pol(.29, t), OR, .75)
for t in PYLONES.values():
    a.joueur(pol(.8, t), VERT, .7)
groupe(a)
b = arene("Flaques et trajet des distorsions")
for t, n in ((60, "80"), (180, "80"), (300, "80"), (0, "60"), (120, "60"), (240, "60")):
    u, v = pol(.6, t)
    b.cercle((u, v), .15, LAVE, OR, 5)
for de, vers in (("NE", "N"), ("NO", "SO"), ("S", "SO")):
    marche(b, de, vers)
for t, n in ((60, "80"), (180, "80"), (300, "80"), (0, "60"), (120, "60"), (240, "60")):
    b.texte(n + " %", *b.pos(pol(.87, t)), 24, OR)
b.tete(*QADIM, (0, 0), 100)
bande([a, b], S / "schema-arene.jpg", "P : pylône. Violet : chute d'orbe, route. Orange : tank, flaques. Vert : porteurs. Bleu : groupe.", 1300)

a = arene("40 à 30 %", ("N",))
b = arene("30 à 20 %", ("N", "SO"))
c = arene("Sous 20 %", ("N", "SO", "SE"))
for p, trajets in ((a, (("NE", "SE"), ("NO", "SO"), ("S", "SO"))), (b, (("NE", "SE"), ("S", "SE"), ("NO", None))),
                   (c, (("NE", None), ("NO", None), ("S", None)))):
    for de, vers in trajets:
        marche(p, de, vers)
    p.tete(*QADIM, (0, 0), 90)
for p, restants in ((a, ("SO", "SE")), (b, ("SE",))):
    p.joueur((0, .23), OR, .6)
    for n in restants:
        p.joueur(pol(.8, PYLONES[n]), VERT, .7)
b.joueur((.15, .2), VERT, .6)
for x, y, k in ((0, .23, OR), (-.15, .2, VERT), (.15, .2, VERT)):
    c.joueur((x, y), k, .6)
for p in (a, b, c):
    groupe(p, -.24)
bande([a, b, c], S / "schema-pylones.jpg", "Orange : tank, lave d'un pylône détruit. Vert : porteurs. Flèches claires : distorsions. Nord en haut.", 1600)

a = arene("Tornades mortelles")
b = arene("Pylône détruit : l'abri", ("N",))
for t in (30, 150, 270):
    a.cercle(pol(1.1, t), .15, (255, 90, 50, 200), ROUGE, 6)
    a.arc(1.1, t + 12, t + 42, ROUGE, 9)
a.tete(*QADIM, (0, 0), 100)
b.tete(*QADIM, pol(.6, 90), 100)
b.cercle(pol(.6, 270), .2, (120, 200, 255, 150), BLEU, 9)
for x in (-.08, 0, .08):
    b.joueur((x, -.62), BLEU, .55)
bande([a, b], S / "schema-defi.jpg", "Rouge : tornades, au-delà des pylônes. Cercle bleu : seul endroit sûr. Nord en haut.", 1300)

VIDE = fond_carte(C / "tuile_arene.png", (214, 201), 120, .4, 4)
p = Panneau(VIDE)
p.secteur((-.8, 0), 1.7, -30, 30, (255, 140, 40, 120), OR)
for x, y in ((.1, .2), (.35, -.1), (.6, .2)):
    p.cercle((x, y), .1, (255, 255, 255, 190), BLANC, 5)
p.tete(*QADIM, (-.8, 0), 170)
p.joueur((-.15, -.05), OR, 1.5)
signal(p, S / "signal-cone.jpg")
p = Panneau(VIDE)
u, v = p.pos((-.7, .17))
p.calque(lambda d: d.rectangle((u, v, u + 660, v + 100), fill=(110, 40, 170, 220), outline=(215, 150, 255, 255), width=7))
p.tete(*QADIM, (-.8, 0), 170)
p.joueur((.25, .45), OR, 1.5)
p.fleche((.0, .1), (.12, .3), JAUNE, 11)
signal(p, S / "signal-route.jpg")
p = Panneau(VIDE)
for x, r in ((-.95, .14), (-.42, .27), (.45, .48)):
    p.cercle((x, .0), r, (255, 140, 40, 120), OR, 9)
p.joueur((.45, .02), BLEU, 1.5)
p.ecran((255, 205, 60))
signal(p, S / "signal-pluie.jpg")
p = Panneau(VIDE)
p.fleche((-.55, .02), (.35, .02), ROUGE, 16)
for x in (-.3, .02, .3):
    p.cercle((x, .02), .08, (190, 90, 255, 255), BLANC, 5)
p.tete(*QADIM, (-.8, 0), 170)
p.joueur((.7, .12), BLEU, 1.6)
p.fleche((.7, .3), (.7, .52), JAUNE, 11)
signal(p, S / "signal-chaos.jpg")
p = Panneau(VIDE)
p.cercle((0, 0), .92, None, OR, 10)
p.cercle((0, 0), .55, None, ROUGE, 24)
p.tete(*QADIM, (0, 0), 170)
p.joueur((.78, .05), BLEU, 1.5)
p.fleche((.66, -.2), (.4, -.12), JAUNE, 12)
signal(p, S / "signal-onde.jpg")
p = Panneau(VIDE)
p.cercle((.35, 0), .42, (200, 120, 255, 100), VIOLET, 10)
p.cercle((.35, .28), .13, (225, 170, 255, 255), BLANC, 6)
p.joueur((.35, -.08), VERT, 1.5)
p.tete(*PYLONE, (-.7, 0), 190, JAUNE)
p.fleche((-.05, -.3), (-.4, -.2), JAUNE, 12)
signal(p, S / "signal-orbe.jpg")
p = Panneau(VIDE)
p.tete(*PYLONE, (.65, 0), 180, JAUNE)
for r, o in ((.24, 120), (.15, 255)):
    p.cercle((-.45, 0), r, (150, 60, 220, o), VIOLET, 7)
p.fleche((-.15, 0), (.25, 0), VIOLET, 13)
for x, y in ((-.62, -.12), (-.3, .14)):
    p.cercle((x, y), .3, (255, 110, 30, 90), OR, 6)
p.barre()
signal(p, S / "signal-distorsion.jpg")
capture(C / "Qadim_the_Peerless.jpg", S / "portrait-qadim-l-inegale.jpg", 480)
capture(C / "Pylon.jpg", S / "decor-pylone.jpg", 420)
capture(C / "Pylon_player.jpg", S / "decor-pylone-allie.jpg", 420)
