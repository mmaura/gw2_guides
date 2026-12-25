#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Voix et Griffe des déchus.

    python3 fiches/strikes/epopee-du-givre/voix-et-griffe-des-dechus/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1346 (étage 62, niveau 7, environ 24 unités du jeu par pixel). Dépendance : Pillow.
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
VOIX = (CAPTURES / "voix.jpg", (.47, .13, .11))
GRIFFE = (CAPTURES / "griffe.jpg", (.62, .105, .1))
FUSION = (CAPTURES / "fusion.jpg", (.41, .13, .085))
BORD = .92  # bord du motif au sol : 46 pixels de carte
CHAMP = (255, 70, 60, 150)
ZONE_SURE = (90, 255, 130, 70)


def panneau(titre=""):
    # centre de l'arène : pixel 135,5 ; 121,5 de l'extrait de carte
    p = c.Panneau(c.fond_carte(CAPTURES / "carte-arene.png", (135.5, 117.3), 75, .6, 2), titre)
    return p


def bordure(p):
    # champ de Douleur incessante autour de l'arène
    p.cercle((0, 0), 1.2, None, (255, 60, 50, 125), 84)
    p.cercle((0, 0), BORD, None, c.ROUGE, 5)


def groupe(p, x, y, k=.9):
    for dx, dy in ((-.13, 0), (.13, 0), (0, -.08)):
        p.joueur((x + dx, y + dy), k=k)


def ligne(p, a, b, largeur, fond):
    # bande de sol entre deux points
    (x, y), (u, v) = p.pos(a), p.pos(b)
    n = math.hypot(u - x, v - y)
    dx, dy = -(v - y) / n * largeur, (u - x) / n * largeur
    p.calque(lambda d: d.polygon([(x + dx, y + dy), (u + dx, v + dy), (u - dx, v - dy), (x - dx, y - dy)],
                                 fill=fond, outline=c.ROUGE))


# Placement de départ, au sud
p = panneau("Placement de départ, au sud")
bordure(p)
p.tete(*GRIFFE, (0, .5), 110, c.OR)
p.tete(*VOIX, (0, -.42), 110, c.ROUGE)
p.fleche((.27, .42), (.27, -.4), c.OR, 9)
groupe(p, 0, -.72)
p.texte("La Griffe\nvient au groupe", 660, 440, 24, c.OR)
p.texte("Griffe (marteau)", 450, 210, 24)
p.texte("Voix (arc)", 240, 600, 24)
p.texte("Champ qui blesse tout autour", 450, 850, 24, c.ROUGE)
p.texte("Nord ↑", 800, 100, 28)
c.bande([p], SORTIE / "schema-arene.jpg", "Dessin sur la carte officielle, positions approximatives", 760)

# Dernier boss au centre : deux temps
a = panneau("1. Trois quarts tombent : rester au sud")
b = panneau("2. Avant le sud : passer à l'ouest, sauter")
for q in (a, b):
    bordure(q)
for q, zones in ((a, ((180, "1"), (90, "2"), (0, "3"))), (b, ((270, "4"),))):
    for angle, texte in zones:
        q.secteur((0, 0), BORD, angle - 45, angle + 45, CHAMP, c.ROUGE)
        q.jeton(texte, c.pol(.68, angle), 32, c.JAUNE)
a.secteur((0, 0), BORD, 225, 315, ZONE_SURE, c.VERT)
groupe(a, 0, -.6)
b.secteur((0, 0), BORD, 135, 225, ZONE_SURE, c.VERT)
b.cercle((0, 0), .4, None, c.BLANC, 12)
for angle in (90, 0):
    b.fleche(c.pol(.42, angle), c.pol(.72, angle), c.BLANC, 9)
b.arc(.82, 262, 203, c.VERT, 11)
groupe(b, -.6, 0)
b.texte("Onde de choc", 610, 330, 26)
for q in (a, b):
    q.tete(*VOIX, taille=110, bord=c.ROUGE)
c.bande([a, b], SORTIE / "schema-dernier-boss.jpg", "Exemple avec la Voix en dernier. Ordre : ouest, nord, est, sud", 1100)

# Signaux
p = panneau()
p.tete(*VOIX, (-.95, .45), 150, c.ROUGE)
for xy in ((.1, .4), (.75, .05), (-.15, -.45)):
    p.cercle(xy, .29, (255, 150, 40, 120), c.OR, 12)
    p.joueur(xy, k=1.5)
c.signal(p, SORTIE / "signal-etreinte.jpg")

p = panneau()
p.tete(*GRIFFE, (-.85, .1), 170, c.ROUGE)
for i in range(4):
    x = -.4 + .34 * i
    (u, v), (w, z) = p.pos((x, .1 + .16 + .05 * i)), p.pos((x + .27, .1 - .16 - .05 * i))
    p.calque(lambda d: d.rectangle([u, v, w, z], fill=(255, 150, 40, 170), outline=c.OR, width=6))
p.joueur((.35, -.55), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-embardee.jpg")

p = panneau()
p.cercle((0, 0), .4, (255, 90, 90, 120), c.ROUGE, 8)
for i, angle in enumerate((20, 95, 160, 215, 320)):
    ligne(p, c.pol(.42, angle), c.pol(1.15, angle), 34, CHAMP)
    p.fleche(c.pol(.45, angle), c.pol(1.1, angle), c.JAUNE, 9)
p.tete(*GRIFFE, (0, 0), 170, c.ROUGE)
p.arc(.38, 200, 60, c.BLANC, 14)
c.signal(p, SORTIE / "signal-tourbillonnement.jpg")

p = panneau()
ligne(p, (-.75, 0), (1.15, 0), 40, (255, 70, 60, 200))
for x in (-.1, .35, .8):
    for s in (1, -1):
        ligne(p, (x, .12 * s), (x + .15, .8 * s), 22, CHAMP)
        p.fleche((x, .1 * s), (x + .13, .66 * s), c.JAUNE, 9)
p.tete(*GRIFFE, (-.85, 0), 170, c.ROUGE)
c.signal(p, SORTIE / "signal-onde-de-sol.jpg")

p = panneau()
p.cercle((0, 0), .28, (255, 90, 90, 170), c.ROUGE, 8)
p.cercle((0, 0), .72, None, c.BLANC, 26)
for angle in (45, 135, 225):
    p.fleche(c.pol(.32, angle), c.pol(.62, angle), c.BLANC, 12)
p.tete(*VOIX, (-1.02, .55), 130, c.ROUGE)
p.tete(*GRIFFE, (1.02, .55), 130, c.ROUGE)
p.joueur((.3, -.62), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-deluge.jpg")

p = panneau()
for angle in (20, 200):
    p.secteur((0, 0), 1.25, angle - 28, angle + 28, CHAMP, c.ROUGE)
p.arc(.8, 242, 300, c.BLANC, 14)
p.tete(*FUSION, taille=180, bord=c.ROUGE)
p.barre()
c.signal(p, SORTIE / "signal-synergie.jpg")

p = panneau()
p.secteur((0, 0), 1.1, 45, 135, CHAMP, c.ROUGE)
p.secteur((0, 0), 1.1, 135, 225, (255, 70, 60, 90), c.ROUGE)
p.arc(.6, 170, 100, c.BLANC, 14)
p.tete(*VOIX, taille=160, bord=c.ROUGE)
p.joueur((0, -.6), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-barrage.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "voix.jpg", SORTIE / "portrait-voix-des-dechus.jpg", 480)
c.capture(CAPTURES / "griffe.jpg", SORTIE / "portrait-griffe-des-dechus.jpg", 480)
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 760, (.18, .5, .88, 1))
c.capture(CAPTURES / "fusion.jpg", SORTIE / "capture-fusion.jpg", 760)
