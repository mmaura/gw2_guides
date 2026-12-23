# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Jumeaux Largos et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile6/jumeaux-largos/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile6/jumeaux-largos/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Jumeaux Largos")
CARTE = C / "Carte_aile.jpg"
NIKARE = (C / "Nikare.jpg", (.5, .2, .11))
KENUT = (C / "Kenut.jpg", (.4, .19, .13))
PLACES = {"1": (1248, 965), "2": (1248, 852), "3o": (1150, 798), "3e": (1348, 798), "4o": (1150, 681), "4e": (1348, 681)}
LAC = fond_carte(CARTE, (1249, 830), 205, 1, 0)
PLAQUE = fond_carte(CARTE, PLACES["2"], 45, .75, 2)


def lac(cle):
    x, y = PLACES[cle]
    return (x - 1249) * 2.195 / 300, (830 - y) * 2.195 / 300 + DECALAGE / 300


def panneau(titre):
    return Panneau(LAC, titre)


a = panneau("Ensemble : deux plates-formes")
for cle, t in (("1", NIKARE), ("2", KENUT)):
    a.tete(*t, lac(cle), 92)
a.fleche((lac("1")[0] - .27, lac("1")[1]), (lac("2")[0] - .27, lac("2")[1] - .02), JAUNE, 9)
a.texte("1. Nikare\n100 à 50 %", *a.pos((lac("1")[0] + .5, lac("1")[1])), 22)
a.texte("2. Kenut\n100 à 50 %", *a.pos((lac("2")[0] + .5, lac("2")[1])), 22)
b = panneau("Séparés : cinq joueurs de chaque côté")
for cle, t in (("3o", NIKARE), ("4o", NIKARE), ("3e", KENUT), ("4e", KENUT)):
    b.tete(*t, lac(cle), 92)
for c_ in "oe":
    s = -1 if c_ == "o" else 1
    b.fleche((lac("3" + c_)[0] + .27 * s, lac("3" + c_)[1]), (lac("4" + c_)[0] + .27 * s, lac("4" + c_)[1] - .04), JAUNE, 9)
b.texte("50 à 25 %", *b.pos((0, lac("3o")[1])), 22)
b.texte("25 à 0 %", *b.pos((0, lac("4o")[1])), 22)
b.texte("Achever les deux ensemble", 450, 846, 26, JAUNE)
bande([a, b], S / "schema-parcours.jpg", "Chaque plate-forme coule en 2 minutes. Nord en haut.", 1300)


def dalle(titre="", k=1):
    p = Panneau(PLAQUE, titre, RAYON * k)
    q = [p.pos(pol(1.08, t)) for t in range(0, 360, 60)]
    p.calque(lambda d: d.polygon(q, fill=(70, 100, 120, 90), outline=(190, 210, 210, 255), width=6))
    return p


a = dalle("Nikare : mares au bord sud")
for x, r in ((-.45, .3), (-.05, .24), (.3, .16)):
    a.cercle((x, -.72), r, (60, 140, 255, 150), BLEU, 5)
a.tete(*NIKARE, (0, .28), 105)
a.joueur((0, .62), OR, 1)
for x in (-.18, .02, .22):
    a.joueur((x, -.18), BLEU, .8)
a.texte("geyser vers la suite au nord", *a.pos((0, 1.04)), 20)
b = dalle("Kenut : un appât à distance")
b.tete(*KENUT, (0, .1), 105)
b.joueur((0, .45), OR, 1)
for x in (-.2, .0, .2):
    b.joueur((x, -.25), BLEU, .8)
b.joueur((.85, -.35), VERT, 1)
b.fleche((.18, .02), (.68, -.24), VIOLET, 10)
for x, y, u, v in ((-.75, .35, -.4, .6), (-.6, -.55, -.85, -.2), (.55, .6, .85, .25)):
    b.cercle((x, y), .14, (60, 200, 255, 160), BLEU, 5)
    b.fleche((x, y), (u, v), BLANC, 6)
b.texte("tourbillons : passer derrière", 450, 846, 24)
bande([a, b], S / "schema-placement.jpg", "Orange : tank. Vert : joueur le plus éloigné, qui attire la téléportation.", 1300)

p = dalle(k=1.2)
for r, o in ((.6, 90), (.42, 130), (.22, 170)):
    p.cercle((0, .05), r, (50, 130, 255, o), BLEU, 6)
p.joueur((.85, .1), BLEU, 1.8)
signal(p, S / "signal-mare.jpg")
p = dalle(k=1.2)
for x, y in ((-.4, .1), (.25, -.02)):
    p.cercle((x, y), .46, (255, 140, 40, 130), OR, 12)
p.joueur((.95, .1), BLEU, 1.7)
signal(p, S / "signal-geyser.jpg")
p = dalle(k=1.2)
p.fleche((-.95, .1), (-.1, .45), BLEU, 18)
p.fleche((-.1, .45), (.85, .3), BLEU, 18)
p.fleche((.85, .3), (.1, -.35), BLEU, 18)
p.tete(*NIKARE, (-.95, .1), 150)
p.joueur((.15, -.5), OR, 1.7)
signal(p, S / "signal-bouffee.jpg")
p = dalle(k=1.2)
for r, c_, e in ((.95, (255, 160, 60), 8), (.62, (120, 220, 255), 26)):
    p.cercle((0, 0), r, None, c_, e)
p.tete(*KENUT, (0, 0), 170)
p.joueur((.72, .2), BLEU, 1.8)
p.fleche((.72, .3), (.72, .62), JAUNE, 12)
signal(p, S / "signal-houle.jpg")
p = dalle(k=1.2)
u, v = p.pos((-.25, .22))
p.calque(lambda d: d.rectangle((u, v, u + 300, v + 150), fill=(255, 140, 40, 150), outline=(255, 175, 80, 255), width=9))
p.tete(*KENUT, (-.45, .02), 150)
p.joueur((.2, 0), VERT, 1.8)
signal(p, S / "signal-jet.jpg")
p = dalle(k=1.2)
p.tete(*NIKARE, (0, -.05), 240)
for t in range(20, 360, 45):
    p.cercle(pol(.75, t), .06, (120, 210, 255, 255), (20, 40, 80), 4)
p.barre()
signal(p, S / "signal-barrage.jpg")
cote_a_cote([(C / "Nikare.jpg", "Nikare", (.5, .3)), (C / "Kenut.jpg", "Kenut", (.45, .3))], S / "portraits-jumeaux.jpg", (380, 460))
capture(C / "Sorting_and_Appraisal.jpg", S / "decor-triage.jpg", 900)
