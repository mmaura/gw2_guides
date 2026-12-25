#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Désosseur.

    python3 fiches/strikes/epopee-du-givre/desosseur/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1339 (étage 61, niveau 7, environ 24 unités du jeu par pixel) : les six torches y
sont visibles. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
BOSS = (CAPTURES / "desosseur.jpg", (.4, .31, .17))
FOLLET = (CAPTURES / "follet.jpg", (.5, .58, .45))
ALLUMEE = (CAPTURES / "torche-allumee.jpg", (.5, .3, .48))
ETEINTE = (CAPTURES / "torche-eteinte.jpg", (.4, .3, .4))
ORANGE, ROUGE, NOIR = (255, 150, 40, 130), (255, 60, 50, 110), (25, 5, 20, 215)
FEU = (255, 60, 50)
DEMI = 68
# torches : pixels relevés sur l'extrait de carte agrandi quatre fois, dans l'ordre horaire depuis le nord-ouest
CENTRE = (130.9, 130)
TORCHES = [((x / 4 - CENTRE[0]) * 450 / DEMI / c.RAYON, (CENTRE[1] - y / 4) * 450 / DEMI / c.RAYON)
           for x, y in ((420, 357), (634, 361), (722, 527), (637, 689), (440, 700), (327, 522))]
NO, NE, EST, SE, SO, OUEST = range(6)


def panneau(titre="", eteintes=(), torches=True, taille=62):
    p = c.Panneau(c.fond_carte(CAPTURES / "carte-arene.png", (CENTRE[0], CENTRE[1] - DEMI * 25 / 450), DEMI, .5, 2), titre)
    for i, xy in enumerate(TORCHES if torches else ()):
        p.tete(*(ETEINTE if i in eteintes else ALLUMEE), xy, taille, (120, 120, 130) if i in eteintes else c.OR)
    return p


def groupe(p, x, y, k=.8, couleur=c.BLEU):
    for dx, dy in ((-.09, 0), (.09, 0), (0, -.07)):
        p.joueur((x + dx, y + dy), couleur, k)


def griffes(p, x, y, r=.11):
    for dx, dy in ((0, .02), (-.05, -.04), (.05, -.04)):
        p.cercle((x + dx, y + dy), r, NOIR, c.ROUGE, 4)


# Arène
p = panneau()
p.tete(*BOSS, (0, .08), 130, c.ROUGE)
groupe(p, 0, -.32)
groupe(p, 0, -.58, .7, c.VERT)
p.texte("Mêlée", 640, 560, 24, c.BLEU)
p.texte("Distance, juste derrière", 450, 862, 24, c.VERT)
p.texte("Six torches", 450, 215, 26, c.OR)
p.texte("Nord ↑", 800, 100, 28)
c.bande([p], SORTIE / "schema-arene.jpg", "Torches : carte officielle. Boss et groupe : approximatifs", 760)

# Étreinte : le pas de côté
a = panneau("1. Cercles orange : tous collés", (NO,))
b = panneau("2. Un seul pas à gauche, ensemble", (NO,))
for q in (a, b):
    q.tete(*BOSS, (0, .1), 130, c.ROUGE)
for dx, dy in ((0, .03), (-.06, -.04), (.06, -.04)):
    a.cercle((dx, -.38 + dy), .15, ORANGE, c.OR, 5)
groupe(a, 0, -.37)
griffes(b, .52, -.12)
griffes(b, 0, -.4, .15)
b.fleche((-.03, -.62), (-.4, -.42), c.VERT, 12)
groupe(b, -.47, -.18)
b.texte("Griffes encore\nactives", 690, 610, 24, c.ROUGE)
c.bande([a, b], SORTIE / "schema-griffes.jpg", "« Gauche » : en regardant le boss. Zones agrandies, places approximatives", 1100)

# À 75, 50 et 25 % : charge puis saut
a = panneau("1. Charge : quitter le trajet", (NO,))
b = panneau("2. Retour au centre : esquiver", (NO, EST))
a.fleche((.12, 0), (.86, 0), FEU, 40)
a.tete(*BOSS, (0, 0), 130, c.ROUGE)
groupe(a, -.2, -.5)
a.texte("Torche détruite", 740, 390, 24, c.ROUGE)
b.cercle((0, 0), 1.32, (255, 60, 50, 60), c.ROUGE, 8)
b.cercle((0, 0), .8, (255, 60, 50, 60), c.ROUGE, 5)
b.tete(*BOSS, (0, 0), 130, c.ROUGE)
for angle in (90, 210, 330):
    b.fleche(c.pol(.3, angle), c.pol(.75, angle), c.BLANC, 10)
groupe(b, -.2, -.5)
b.texte("Esquiver quand le cercle\natteint presque le bord", 450, 855, 24)
c.bande([a, b], SORTIE / "schema-charge.jpg", "Torche visée et place du groupe : exemples", 1100)

# Signaux
p = panneau(eteintes=(NO,), taille=100)
p.secteur((0, 0), 1.37, 105, 135, (255, 150, 40, 170), c.OR)
p.tete(*BOSS, (0, 0), 190, c.ROUGE)
p.joueur((.75, -.35), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-vent-de-la-mort.jpg")

p = panneau(torches=False)
p.tete(*BOSS, (0, .45), 230, c.ROUGE)
for x in (-.7, 0, .7):
    p.cercle((x, -.42), .3, ORANGE, c.OR, 12)
    p.joueur((x, -.42), k=1.6)
c.signal(p, SORTIE / "signal-etreinte.jpg")

p = panneau(torches=False)
for i, (y, l) in enumerate(((.34, .16), (.12, .3), (-.14, .46), (-.44, .64), (-.78, .84))):
    u, v = p.pos((0, y))
    h = 24 + 5 * i
    p.calque(lambda d: d.rectangle((u - l * 300, v - h, u + l * 300, v + h), fill=ORANGE, outline=c.ROUGE, width=6))
p.tete(*BOSS, (0, .68), 190, c.ROUGE)
p.joueur((.5, .62), c.VERT, 1.6)
c.signal(p, SORTIE / "signal-cascade.jpg")

p = panneau(eteintes=range(6), taille=90)
p.cercle((0, 0), 1.25, (30, 5, 10, 130), (255, 120, 40), 16)
p.tete(*BOSS, (0, 0), 190, c.ROUGE)
c.signal(p, SORTIE / "signal-aura-du-tourment.jpg")

p = panneau(eteintes=(EST,), taille=100)
p.fleche((.1, 0), (.8, 0), FEU, 52)
p.tete(*BOSS, (-.1, 0), 210, c.ROUGE)
p.joueur((-.02, -.72), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-charge.jpg")

p = panneau(eteintes=range(6), taille=90)
p.cercle((0, 0), .55, ROUGE, c.ROUGE, 18)
for angle in (30, 150, 210, 330):
    p.fleche(c.pol(1.05, angle), c.pol(.62, angle), c.BLANC, 26)
p.joueur((0, 0), k=2.2)
c.signal(p, SORTIE / "signal-pluie-de-tenebres.jpg")

p = panneau(torches=False)
p.tete(*BOSS, (0, .12), 250, c.ROUGE)
for x in (-.95, .95):
    p.tete(*FOLLET, (x, -.4), 170, (110, 220, 120))
p.barre()
c.signal(p, SORTIE / "signal-barre-de-defiance.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "desosseur.jpg", SORTIE / "portrait-desosseur.jpg", 560, (.12, .05, .85, .95))
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 760, (0, .3, 1, 1))
c.capture(CAPTURES / "follet.jpg", SORTIE / "capture-follet.jpg", 340, (0, .1, 1, .7))
c.capture(CAPTURES / "pylone.jpg", SORTIE / "capture-pylone.jpg", 300)
c.cote_a_cote([(CAPTURES / "torche-allumee.jpg", "Allumée", (.5, .3)), (CAPTURES / "torche-eteinte.jpg", "Éteinte", (.4, .3))],
              SORTIE / "capture-torches.jpg", (300, 380))
