# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Deimos et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile4/deimos/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile4/deimos/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Deimos")
FOND = fond_carte(C / "Carte_arene.png", (132, 130), 84, .85, 1)
DEIMOS = (C / "Deimos.jpg", (.55, .36, .19))
SAUL = (C / "The_Prisoner.jpg", (.49, .74, .09))


def coins(p, r=.93, couleur=(70, 70, 85)):
    for i, g in enumerate((90, 0, 270, 180), 1):
        p.jeton(str(i), pol(r, g), 28, couleur if couleur != "liens" else VERT)


def huile(p, pos, r):
    p.cercle(pos, r, (10, 5, 15, 235), (220, 40, 40), 8)


def mains(p, points):
    for q in points:
        p.cercle(q, .1, (150, 30, 40, 190), ROUGE, 4)


# 1. Avant le combat
a = Panneau(FOND, "En haut : protéger le prisonnier")
for g in (90, 0, 270, 180):
    a.calque(lambda d: d.line([a.pos((0, 0)), a.pos(pol(.9, g))], fill=(110, 220, 255, 200), width=8))
for g in (30, 140, 215, 320):
    a.jeton("F", pol(.8, g), 27, ROUGE)
    a.fleche(pol(.68, g), pol(.42, g), ROUGE, 8)
a.tete(*SAUL, (0, 0), 110)
a.cercle((.42, .42), .2, (60, 220, 90, 130), VERT, 6)
b = Panneau(FOND, "En bas : détruire les quatre liens")
b.secteur((0, 0), .85, 60, 120, (255, 140, 40, 130), OR)
b.tete(*DEIMOS, (0, 0), 130)
coins(b, .9, "liens")
for x, y in ((.62, .12), (.66, -.14), (.5, -.02)):
    b.joueur((x, y), BLEU, .9)
b.texte("Rester hors du triangle", 450, 850, 27, OR)
a.texte("F : Fierté. Vert : cercle qui descend", 450, 850, 27)
bande([a, b], S / "schema-prologue.jpg", "Liens au nord, à l'est, au sud et à l'ouest. Nord en haut.", 1500)

# 2. Le combat
a = Panneau(FOND, "100 à 60 %")
a.cercle((0, 0), .3, (90, 180, 255, 110), BLEU, 6)
a.tete(*DEIMOS, (0, -.42), 120)
a.joueur((0, -.72), OR, .9)
for x in (-.14, 0, .14):
    a.joueur((x, -.02), BLEU, .8)
a.joueur((0, .8), VERT, .9)
mains(a, ((-.2, .8), (-.38, .72), (-.54, .6)))
b = Panneau(FOND, "60 à 10 %")
b.cercle((0, 0), .3, (90, 180, 255, 110), BLEU, 6)
huile(b, (-.45, -.5), .2)
huile(b, (.62, -.22), .17)
b.tete(*DEIMOS, (.12, -.62), 120)
b.fleche((.3, -.55), (.5, -.52), JAUNE, 8)
b.joueur((.1, -.88), OR, .9)
for x, y in ((-.12, -.42), (.26, -.38), (.08, -.36)):
    b.joueur((x, y), BLEU, .8)
b.joueur((0, .8), VERT, .9)
mains(b, ((.2, .8), (.38, .72), (-.2, .8), (-.4, .7)))
c = Panneau(FOND, "10 à 0 %, en bas")
for x0, x1, k in ((-1, -.35, (255, 150, 50, 120)), (-.35, .35, (255, 60, 60, 120)), (.35, 1, (255, 150, 50, 120))):
    u0, v0 = c.pos((x0, .72))
    u1, v1 = c.pos((x1, -.72))
    c.calque(lambda d: d.rectangle((u0 + 4, v0, u1 - 4, v1), fill=k))
c.tete(*DEIMOS, (0, 1.02), 170)
c.texte("1er coup", *c.pos((-.67, .45)), 25)
c.texte("3e", *c.pos((0, .45)), 25)
c.texte("2e", *c.pos((.67, .45)), 25)
for x in (-.75, -.6):
    c.joueur((x, .05), BLEU, .9)
c.texte("ou l'inverse", 450, 850, 26)
a.texte("vert : porteur des mains", 450, 850, 26, VERT)
b.texte("noir : flaques à fuir", 450, 850, 26, ROUGE)
bande([a, b, c], S / "schema-phases.jpg", "Bleu : zone de Saul et groupe. Orange : tank. Places approximatives.", 1600)

# Signaux
p = Panneau(FOND)
for g in range(0, 360, 45):
    p.secteur((0, 0), .92, g + 3, g + 42, (255, 150, 40, 150), OR)
p.tete(*DEIMOS, (0, 0), 200)
signal(p, S / "signal-annihiler.jpg")
p = Panneau(FOND)
huile(p, (.3, 0), .62)
p.cercle((-.85, .1), .3, (255, 150, 40, 130), OR, 14)
p.fleche((.3, .1), (.3, .5), ROUGE, 14)
p.fleche((.3, -.1), (.3, -.5), ROUGE, 14)
signal(p, S / "signal-pourrissement.jpg")
p = Panneau(FOND)
mains(p, ((-.7, .2), (-.5, 0), (-.25, -.1), (0, -.1), (.22, 0)))
p.joueur((.6, .1), VERT, 2.4)
p.tete(*DEIMOS, (1.05, .42), 130)
signal(p, S / "signal-mains.jpg")
p = Panneau(FOND)
p.cercle((0, 0), .4, (245, 245, 255, 150), BLANC, 16)
for g in (20, 100, 160, 250, 310):
    p.cercle(pol(.72, g), .08, (230, 40, 60, 255), (0, 0, 0), 4)
    p.fleche(pol(.84, g), pol(1.05, g), ROUGE, 10)
signal(p, S / "signal-dechirure.jpg")
p = Panneau(FOND)
p.cercle((0, 0), .72, (50, 200, 90, 150), VERT, 16)
for x in (-.35, 0, .35):
    p.joueur((x, 0), BLEU, 2)
signal(p, S / "signal-cercle-vert.jpg")

capture(C / "Deimos.jpg", S / "portrait-deimos.jpg", 560)
capture(C / "Deimos_Mindcrush.jpg", S / "capture-broyage.jpg", 900)
capture(C / "Deimos_Slam.jpg", S / "capture-frappe.jpg", 900)
capture(C / "Solitary_Confinement.jpg", S / "decor-plate-forme.jpg", 1000)
