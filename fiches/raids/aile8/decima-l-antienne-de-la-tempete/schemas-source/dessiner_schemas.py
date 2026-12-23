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


def equipe(p, places, couleur, k=.75):
    for x in places:
        p.joueur(x, couleur, k)


MELEE = [pol(.42, t) for t in (106, 122, 138)]
DISTANCE = [pol(.62, -38), pol(.7, -22), pol(.55, -14), pol(.78, -34)]

a = arene("100 à 75 %", {(.72, 3), (.45, 3)}, -20)
a.fleche(pol(.24, 189), pol(.8, 189), OR, 10)
a.joueur(pol(.92, 189), VERT, .9)
equipe(a, MELEE + [pol(.56, t) for t in (100, 116, 132)], BLEU)
etincelle(a, pol(.58, 172))
bande([a], S / "schema-arene.jpg", "Vert : kiter. Bleu : groupe. Points : conduits. Places approximatives.", 820)

b = arene("75 à 40 %", {(.72, 3), (.45, 3)}, -20)
b.fleche(pol(.24, 200), pol(.92, 200), ROUGE, 10)
b.joueur(pol(1.14, 200), VERT, .9)
for t in (-38, -30, -22, -14):
    b.fleche(pol(.24, t), pol(.5, t), OR, 6)
equipe(b, DISTANCE, JAUNE)
equipe(b, MELEE, BLEU)
etincelle(b, pol(.58, 172))
c = arene("40 à 0 %", {(.72, 0), (.45, 0)}, 8)
for t in (-38, -30, -22, -14):
    c.fleche(pol(.24, t), pol(.5, t), OR, 6)
equipe(c, DISTANCE, JAUNE)
c.joueur(pol(.92, 12), VERT, .9)
c.fleche(pol(.24, 192), pol(.92, 192), (90, 230, 120), 14)
equipe(c, [pol(r, 190) for r in (.4, .54, .68)], BLEU)
bande([b, c], S / "schema-groupes.jpg", "Vert : kiter. Jaune : distance. Bleu : mêlée. Points : conduits. Places approximatives.", 1300)

d = Panneau(FOND, "Mode défi : trois cages")
for (x, y), t in (((.55, 0), "Decima"), ((-.35, .58), "Rocher"), ((-.35, -.58), "Rocher")):
    pts = [(x + u, y + v) for u, v in (pol(.36, k * 60) for k in range(6))]
    for k in range(6):
        d.calque(lambda e, k=k: e.line((d.pos(pts[k]), d.pos(pts[(k + 1) % 6])), fill=(170, 90, 255, 230), width=8))
    for q in pts:
        d.cercle(q, .04, (240, 240, 255, 255), (20, 20, 30), 3)
    if t == "Decima":
        d.tete(*DECIMA, (x, y), 100)
    else:
        d.jeton("R", (x, y), 36, OR)
equipe(d, [(-.58, .64), (-.56, .5), (-.42, .76)], JAUNE)
equipe(d, [(-.16, -.5), (-.18, -.64), (-.3, -.4)], BLEU)
d.fleche((-.02, .5), (.26, .2), VIOLET, 8)
d.fleche((-.02, -.5), (.26, -.2), VIOLET, 8)
bande([d], S / "schema-defi.jpg", "R : rochers. Violet : retour par portail. Places approximatives.", 820)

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
capture(C / "Decima_combat.jpg", S / "decor-barrieres.jpg", 960)
