# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Decima, l'antienne de la tempête et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile8/decima-l-antienne-de-la-tempete/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile8/decima-l-antienne-de-la-tempete/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Decima, l'antienne de la tempête")
DECIMA = (C / "Decima.jpg", (.5, .15, .12))
CONDUIT = (C / "Enlightened_Conduit.jpg", (.48, .55, .38))
FOND = fond_carte(C / "tuile_arene.png", (364, 190), 150, .7, 3)
VIDE = fond_carte(C / "tuile_arene.png", (364, 190), 90, .55, 5)
ECLAIR = (130, 200, 255)


def arene(titre, charges=(), decal=0):
    p = Panneau(FOND, titre)
    p.cercle((0, 0), .3, (255, 60, 60, 40), ROUGE, 4)
    for r, d in ((.45, 0), (.72, 20), (.98, 40)):
        for i in range(6):
            t = d + decal + i * 60
            n = (r, i) in charges
            if n:
                p.cercle(pol(r, t), .11, (90, 150, 255, 120), ECLAIR, 3)
            p.cercle(pol(r, t), .04, (240, 240, 255, 255) if n else (150, 150, 165, 255), (20, 20, 30), 3)
    p.tete(*DECIMA, (0, 0), 110)
    return p


def etincelle(p, a, r=.09, n="1"):
    p.cercle(a, r, (80, 230, 110, 150), VERT, 5)
    p.texte(n, *p.pos(a), 20, VERT)


a = arene("100 à 75 %", {(.72, 0), (.98, 0)})
a.joueur((.93, -.28), VERT, .9)
a.fleche((.2, -.08), (.8, -.25), OR, 10)
for x, y in ((-.3, .1), (-.34, -.06), (-.26, -.2)):
    a.joueur((x, y), BLEU, .75)
etincelle(a, (.4, .24))
b = arene("75 à 40 % : deux groupes", {(.72, 3), (.45, 3)})
for n, t in enumerate((-32, -20, -8, 4, 16), 1):
    b.fleche(pol(.3, t), pol(.86, t), ROUGE if n == 3 else OR, 7)
    b.joueur(pol(.97, t), VERT if n == 3 else JAUNE, .7)
for x, y in ((-.3, .1), (-.34, -.06), (-.26, -.2)):
    b.joueur((x, y), BLEU, .75)
etincelle(b, (-.5, .14))
c = arene("40 à 0 % : flèche verte", {(.45, 0)})
for t in (-30, -14, 2, 18):
    c.fleche(pol(.3, t), pol(.86, t), OR, 7)
    c.joueur(pol(.97, t), JAUNE, .7)
c.joueur((1.18, -.02), VERT, .8)
c.fleche(pol(.24, 180), pol(.9, 180), VERT, 14)
for x in (-.42, -.55, -.68):
    c.joueur((x, .06), BLEU, .7)
bande([a, b, c], S / "schema-groupes.jpg", "Vert : kiter. Jaune : distance. Bleu : mêlée. Points : conduits. Places approximatives.", 1600)

p = Panneau(VIDE)
p.fleche((-.6, 0), (.42, 0), OR, 26)
p.tete(*DECIMA, (-.85, 0), 170)
p.joueur((.72, .05), VERT, 1.6)
signal(p, S / "signal-fleche-orange.jpg")
p = Panneau(VIDE)
p.fleche((-.6, 0), (.12, 0), ROUGE, 26)
p.tete(*DECIMA, (-.85, 0), 170)
p.tete(*CONDUIT, (.35, 0), 130, ECLAIR)
p.joueur((.82, .05), VERT, 1.6)
signal(p, S / "signal-fleche-rouge.jpg")
p = Panneau(VIDE)
p.fleche((-.55, 0), (.45, 0), (90, 230, 120), 34)
p.tete(*DECIMA, (-.85, 0), 170)
p.tete(*CONDUIT, (.72, 0), 130, ECLAIR)
for x in (-.32, -.05, .22):
    p.joueur((x, .05), BLEU, 1.2)
signal(p, S / "signal-fleche-verte.jpg")
p = Panneau(VIDE)
p.tete(*CONDUIT, (.85, .05), 130, ECLAIR)
for x, r, n in ((.3, .2, "1"), (-.45, .36, "3")):
    p.cercle((x, 0), r, (80, 230, 110, 130), VERT, 10)
p.joueur((.3, 0), BLEU, 1)
for x, y in ((-.62, -.05), (-.45, .12), (-.27, -.05)):
    p.joueur((x, y), BLEU, 1)
p.fleche((.05, 0), (-.06, 0), BLANC, 6)
signal(p, S / "signal-etincelles.jpg")
p = Panneau(VIDE)
for x, y in ((-.7, .28), (-.1, -.2), (.25, .4)):
    p.cercle((x, y), .24, (255, 140, 40, 130), OR, 9)
    p.joueur((x, y), BLEU, 1.1)
p.tete(*CONDUIT, (.85, -.02), 130, ECLAIR)
signal(p, S / "signal-chorus.jpg")
p = Panneau(VIDE)
p.cercle((0, 0), .38, (255, 60, 40, 150), ROUGE, 10)
for r in (.62, .92):
    p.cercle((0, 0), r, None, OR, 14)
p.tete(*DECIMA, (0, 0), 150)
p.joueur((.52, .02), BLEU, 1.2)
p.fleche((.68, 0), (1.05, 0), BLANC, 9)
signal(p, S / "signal-crash.jpg")
p = Panneau(VIDE)
p.tete(*DECIMA, (0, -.08), 240)
p.cercle((0, -.08), .5, None, ECLAIR, 14)
p.barre()
signal(p, S / "signal-nova.jpg")
capture(C / "Decima.jpg", S / "portrait-decima.jpg", 960)
capture(C / "Enlightened_Conduit.jpg", S / "decor-conduit.jpg", 420)
