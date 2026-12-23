# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Amalgame conjuré et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile6/amalgame-conjure/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile6/amalgame-conjure/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Amalgame conjuré")
BOSS = (C / "Conjured_Amalgamate.jpg", (.5, .19, .11))
FOND = Image.new("RGBA", (COTE, COTE), (30, 34, 40, 255))
CENTRE = (.8, .08)


def polaire(r, deg):
    x, y = pol(r, deg)
    return CENTRE[0] + x, y


def tranche(p, r0, r1, a0, a1, fond, bord=None, ep=5):
    q = [p.pos(polaire(r1, a0 + (a1 - a0) * i / 24)) for i in range(25)] + [p.pos(polaire(r0, a1 - (a1 - a0) * i / 24)) for i in range(25)]
    p.calque(lambda d: d.polygon(q, fill=fond))
    if bord:
        p.calque(lambda d: d.line(q + q[:2], fill=bord, width=ep, joint="curve"))


def arene(titre="", k=.93, boss=150):
    # plate-forme en croissant, ouverte à l'est où se tient le boss ; quatre quartiers
    p = Panneau(FOND, titre, RAYON * k)
    for i in range(4):
        tranche(p, .62, 1.55, 100 + i * 40, 140 + i * 40, (92, 84, 66, 255), (180, 160, 110, 255))
    p.tete(*BOSS, CENTRE, boss)
    return p


a = arene("Avant : rester dans un seul quartier")
tranche(a, .62, 1.55, 180, 220, (255, 80, 60, 110), ROUGE)
a.fleche(polaire(.3, 215), polaire(.95, 200), ROUGE, 16)
for r, t in ((1.05, 190), (1.12, 200), (1.0, 209)):
    a.joueur(polaire(r, t), BLEU, .85)
for r, t in ((1.35, 192), (1.4, 206)):
    a.jeton("É", polaire(r, t), 25, OR)
a.texte("Le bras frappe le quartier\nle plus peuplé", 450, 846, 24, ROUGE)
b = arene("Bras détruit : ramasser les orbes")
for t0, t1, c, r in ((105, 252, OR, 1.14), (255, 108, VERT, .93)):
    pts = [b.pos(polaire(r, t0 + (t1 - t0) * i / 24)) for i in range(25)]
    b.calque(lambda d: d.line(pts, fill=(*c, 255), width=7))
    b.fleche(polaire(r, t1 - (t1 - t0) * .04), polaire(r, t1), c, 9)
b.joueur(polaire(1.14, 106), OR, 1.1)
b.joueur(polaire(.93, 254), VERT, 1.1)
for t in (172, 180, 188):
    b.joueur(polaire(.73, t), BLEU, .8)
b.texte("épées, puis retour", *b.pos((-.75, 1.22)), 21, OR)
b.texte("boucliers, puis retour", *b.pos((-.72, -1.02)), 21, VERT)
c = arene("Mur de ferraille")
tranche(c, .62, 1.55, 100, 132, (120, 60, 40, 170))
q = [c.pos(CENTRE), c.pos(polaire(1.6, 130)), c.pos(polaire(1.6, 142))]
c.calque(lambda d: d.polygon(q, fill=(255, 160, 50, 220), outline=(255, 90, 40, 255)))
c.fleche(polaire(1.2, 148), polaire(1.2, 176), JAUNE, 12)
c.cercle(polaire(1.05, 240), .22, (200, 90, 255, 130), VIOLET, 7)
for d_ in (-.08, .08):
    c.joueur((polaire(1.05, 240)[0] + d_, polaire(1.05, 240)[1] + .02), BLEU, .8)
c.texte("Il part du côté du bras détruit.\nPoser le bouclier juste avant.", 450, 846, 24, VIOLET)
bande([a], S / "schema-arene.jpg", "É : Espadons conjurés. Nord en haut.", 620)
bande([b, c], S / "schema-orbes.jpg", "Orange : épées. Vert : boucliers. Violet : zone de protection.", 1300)

p = arene(k=1.2, boss=190)
tranche(p, .62, 1.55, 140, 180, (255, 80, 60, 120), ROUGE, 9)
p.fleche(polaire(.35, 160), polaire(1.1, 160), ROUGE, 30)
signal(p, S / "signal-pulverisation.jpg")
p = arene(k=1.2, boss=200)
for y in (.62, -.62):
    p.fleche((.35, y * 1.35), (.42, y * .25), JAUNE, 30)
p.cercle((-.45, 0), .4, (200, 90, 255, 130), VIOLET, 12)
p.joueur((-.45, 0), BLEU, 1.7)
signal(p, S / "signal-tonnerre.jpg")
p = arene(k=1.2, boss=170)
q = [p.pos(CENTRE), p.pos(polaire(1.7, 150)), p.pos(polaire(1.7, 168))]
p.calque(lambda d: d.polygon(q, fill=(255, 160, 50, 230), outline=(255, 90, 40, 255)))
p.fleche(polaire(1.15, 174), polaire(1.15, 200), JAUNE, 18)
signal(p, S / "signal-mur.jpg")
p = Panneau(FOND)
for x, c_, f in ((-.85, VIOLET, "nue"), (0, VERT, "trait"), (.85, VERT, "anneau")):
    if f == "anneau":
        p.cercle((x, .1), .32, None, BLANC, 14)
    p.cercle((x, .1), .2, (*c_, 230), (20, 20, 20), 5)
    if f == "trait":
        u, v = p.pos((x, .1))
        p.calque(lambda d: d.line((u, v - 105, u, v + 105), fill=(255, 255, 255, 255), width=14))
for x, t in ((-.85, "dégâts"), (0, "épée"), (.85, "bouclier")):
    p.texte(t, *p.pos((x, -.42)), 34)
signal(p, S / "signal-orbes.jpg")
cote_a_cote([(C / "Conjured_Greatsword.jpg", "Espadon conjuré", (.5, .5)), (C / "Conjured_Shield.jpg", "Bouclier conjuré", (.5, .5))], S / "decor-armes.jpg", (380, 330))
capture(C / "Conjured_Amalgamate.jpg", S / "portrait-amalgame-conjure.jpg", 760)
