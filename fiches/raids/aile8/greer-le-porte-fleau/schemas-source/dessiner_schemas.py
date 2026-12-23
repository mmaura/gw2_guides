# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Greer, le porte-fléau et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile8/greer-le-porte-fleau/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile8/greer-le-porte-fleau/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Greer, le porte-fléau")
GREER = (C / "Greer.jpg", (.5, .2, .1))
GREE = (C / "Gree.jpg", (.5, .2, .12))
REEG = (C / "Reeg.jpg", (.5, .2, .12))
FOND = fond_carte(C / "tuile_arene.png", (395, 470), 128, .6, 2)
VERT_FONCE = (70, 200, 90, 130)

def rejetons(q, gree, reeg, ereg):
    for (x, y), nom, tete in ((gree, "Gree", GREE), (reeg, "Reeg", REEG)):
        q.tete(*tete, (x, y), 90)
        q.texte(nom, *q.pos((x, y - .24)), 24)
    q.jeton("E", ereg, 40, VIOLET)
    q.texte("Ereg, en défi", *q.pos((ereg[0], ereg[1] - .22)), 22, VIOLET)


a = Panneau(FOND, "Greer : phases 1 et 2")
rejetons(a, (-.38, .6), (.08, -.8), (.7, .2))
a.tete(*GREER, (.1, .03), 120)
for de, vers in (((-.24, .43), (-.05, .2)), ((.09, -.6), (.1, -.24)), ((.54, .16), (.34, .09))):
    a.fleche(de, vers, VIOLET, 8)
a.joueur((.1, .36), OR, .8)
for x, y in ((-.12, -.26), (-.02, -.36), (.22, -.36), (.32, -.26)):
    a.joueur((x, y), BLEU, .7)
b = Panneau(FOND, "Séparations 1 et 2")
b.cercle((.1, .03), .27, (120, 220, 120, 110), VERT, 6)
b.tete(*GREER, (.1, .03), 90)
rejetons(b, (.5, .5), (-.48, .45), (-.61, -.34))
for x, y in ((-.2, .42), (-.22, .56), (-.3, .68)):
    b.joueur((x, y), BLEU, .7)
b.joueur((.2, .74), VERT, .8)
b.fleche((.08, .74), (-.12, .68), VERT, 8)
bande([a], S / "schema-placement.jpg", "Orange : tank. Violet : orbes. Places approximatives.", 820)
bande([b], S / "schema-separation.jpg", "Vert : joueur qui attire Gree. Places approximatives.", 820)

VIDE = fond_carte(C / "tuile_arene.png", (395, 470), 100, .45, 4)
p = Panneau(VIDE)
p.cercle((-.45, .05), .24, (110, 170, 40, 255), (200, 255, 120), 8)
for t in range(0, 360, 45):
    x, y = pol(.36, t)
    p.cercle((-.45 + x, .05 + y), .035, (170, 230, 80, 255))
p.fleche((-.1, .05), (.3, .05), BLANC, 11)
p.joueur((.62, .05), BLEU, 1.6)
p.cercle((.62, .05), .3, None, (120, 210, 255), 9)
for t in range(0, 360, 90):
    x, y = pol(.23, t), pol(.39, t)
    p.calque(lambda d: d.line((p.pos((.62 + x[0], .05 + x[1])), p.pos((.62 + y[0], .05 + y[1]))), fill=(120, 210, 255, 255), width=9))
signal(p, S / "signal-blob.jpg")
p = Panneau(VIDE)
for x in (-.5, .5):
    p.cercle((x, 0), .4, VERT_FONCE, VERT, 12)
    p.joueur((x - .13, 0), BLEU, 1.3)
    p.joueur((x + .15, .04), BLEU, 1.3)
signal(p, S / "signal-verts.jpg")
p = Panneau(VIDE)
p.cercle((0, 0), .92, (255, 140, 40, 70), OR, 9)
p.cercle((0, 0), .32, (255, 50, 40, 170), ROUGE, 10)
p.tete(*GREER, (0, 0), 130)
p.joueur((1.16, .1), BLEU, 1.3)
signal(p, S / "signal-saut.jpg")
p = Panneau(VIDE)
for i in range(6):
    p.cercle((-.55 + i * .22, .1 * (-1) ** i), .17, (255, 140, 40, 120), OR, 6)
p.tete(*GREER, (-.85, 0), 140)
p.joueur((.78, 0), BLEU, 1.6)
signal(p, S / "signal-spores.jpg")
p = Panneau(VIDE)
for t in (-60, 0, 60):
    p.secteur((-.3, 0), 1.0, t - 28, t + 28, (150, 60, 190, 140), VIOLET)
p.tete(*GREER, (-.3, 0), 160)
p.joueur((-.95, 0), BLEU, 1.5)
p.fleche((-.62, .5), (-.95, .3), JAUNE, 9)
signal(p, S / "signal-miasmes.jpg")
p = Panneau(VIDE)
for t in (-80, -40, 0, 40, 80):
    x, y = pol(.62, t)
    p.fleche((-.55, 0), (-.55 + x * 1.35, y * .95), OR, 13)
    p.cercle((-.55 + x * 1.75, y * 1.2), .15, (150, 60, 190, 150), VIOLET, 6)
p.tete(*GREER, (-.55, 0), 150)
signal(p, S / "signal-cage.jpg")
p = Panneau(VIDE)
p.cercle((0, 0), .92, None, OR, 9)
p.cercle((0, 0), .6, None, VIOLET, 26)
p.tete(*GREER, (0, 0), 180)
p.joueur((.8, .1), BLEU, 1.5)
p.fleche((.8, .28), (.8, .5), JAUNE, 11)
signal(p, S / "signal-vague.jpg")
p = Panneau(VIDE)
p.tete(*GREER, (0, -.08), 260)
p.cercle((0, -.08), .52, None, VERT, 14)
p.barre()
signal(p, S / "signal-barre.jpg")
capture(C / "Greer.jpg", S / "portrait-greer.jpg", 960)
cote_a_cote([(C / "Gree.jpg", "Gree : mêlée", (.5, .3)), (C / "Reeg.jpg", "Reeg : distance", (.5, .3))], S / "portraits-rejetons.jpg", (460, 380))
capture(C / "Greer_combat.jpg", S / "decor-greer-combat.jpg", 960)
