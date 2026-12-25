#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Fraenir de Jormag.

    python3 fiches/strikes/epopee-du-givre/fraenir-de-jormag/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1341 (étage 60, niveau 7, environ 24 unités du jeu par pixel). Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
FRAENIR = (CAPTURES / "fraenir.jpg", (.46, .3, .24))
SENTINELLE = (CAPTURES / "sentinelle.jpg", (.47, .25, .21))
CAPTIF = (CAPTURES / "elementaire-captif.jpg", (.5, .85, .42))
ORANGE, ROUGE = (255, 150, 40, 130), (255, 70, 60, 120)


def panneau(titre="", demi=105):
    # centre de l'arène : pixel 124,2 ; 121,8 de l'extrait de carte
    return c.Panneau(c.fond_carte(CAPTURES / "carte-arene.png", (124.2, 121.8 - demi * 25 / 450), demi, .6, 2), titre)


def groupe(p, x, y, k=.9):
    for dx, dy in ((-.13, 0), (.13, 0), (0, -.08)):
        p.joueur((x + dx, y + dy), k=k)


def zones(p, points, r, ep=5):
    for xy in points:
        p.cercle(xy, r, ORANGE, c.OR, ep)


# Arène
p = panneau("Combattre au centre")
p.cercle((0, 0), .67, None, c.VERT, 6)
p.tete(*FRAENIR, (0, .1), 120, c.ROUGE)
groupe(p, 0, -.3)
p.texte("Estrade ronde", 450, 235, 24, c.VERT)
p.texte("Escouade contre le boss", 450, 730, 24)
p.texte("Nord ↑", 800, 100, 28)
c.bande([p], SORTIE / "schema-arene.jpg", "Dessin sur la carte officielle, positions approximatives", 760)

# Phase du Fraenir : deux temps
a = panneau("1. Torrent de glace : au centre")
b = panneau("2. Projectile gelé : flèche au large")
zones(a, [c.pol(.95, x) for x in range(15, 360, 45)] + [c.pol(.52, x) for x in (45, 135, 225, 315)], .17)
a.tete(*FRAENIR, (0, .06), 100, c.ROUGE)
groupe(a, 0, -.24, .7)
b.tete(*FRAENIR, (0, .1), 100, c.ROUGE)
groupe(b, 0, -.3)
b.fleche((.2, .13), (.92, .33), (255, 60, 50), 20)
b.joueur((1.1, .36), c.VERT)
b.texte("Le joueur visé\ns'écarte du groupe", 690, 250, 26, c.VERT)
c.bande([a, b], SORTIE / "schema-fraenir.jpg", "Nombre et place des zones approximatifs", 1100)

# Phase de la Sentinelle : deux temps
a = panneau("1. Balayage : passer dans l'autre moitié")
b = panneau("2. Bombes de glace : s'écarter")
a.secteur((0, 0), 1.25, 90, 270, ROUGE, c.ROUGE)
a.arc(.95, 110, 245, c.BLANC, 14)
a.fleche((-.25, -.45), (.4, -.45), c.VERT, 12)
groupe(a, .62, -.4)
for xy in ((.25, -.55), (.62, .1), (.95, -.4)):
    b.cercle(xy, .2, ORANGE, c.OR, 6)
    b.joueur(xy, k=.9)
b.tete(*CAPTIF, (-.8, .55), 90, c.BLEU)
b.texte("Élémentaire captif", 230, 400, 24, c.BLEU)
for q in (a, b):
    q.tete(*SENTINELLE, taille=150, bord=c.ROUGE)
c.bande([a, b], SORTIE / "schema-sentinelle.jpg", "Boss tourné vers le sud, côtés supposés", 1100)

# Signaux
p = panneau()
p.tete(*FRAENIR, (0, 0), 170, c.ROUGE)
zones(p, [c.pol(.62, x) for x in (45, 135, 225, 315)] + [(-1.05, 0), (1.05, 0), (-1.05, .8), (1.05, .8), (-1.05, -.8)], .24, 10)
c.signal(p, SORTIE / "signal-torrent-de-glace.jpg")

p = panneau()
p.tete(*FRAENIR, (-.95, .3), 170, c.ROUGE)
p.fleche((-.6, .2), (.5, -.12), (255, 60, 50), 44)
p.joueur((.85, -.35), k=2.2)
p.cercle((.85, .3), .17, (20, 20, 20, 220), c.BLANC, 6)
p.secteur((.85, .3), .15, -180, 90, (255, 90, 90, 255))
c.signal(p, SORTIE / "signal-projectile-gele.jpg")

p = panneau()
for r, t in ((.36, .12), (.65, .19), (1.02, .27)):
    zones(p, [c.pol(r, x) for x in (0, 90, 180, 270)], t, 8)
p.tete(*FRAENIR, (0, 0), 120, c.ROUGE)
c.signal(p, SORTIE / "signal-gerbe-de-glace.jpg")

p = panneau()
p.cercle((0, 0), .72, None, c.BLANC, 26)
for angle in (45, 135, 225):
    p.fleche(c.pol(.36, angle), c.pol(.64, angle), c.BLANC, 12)
p.tete(*FRAENIR, (0, 0), 170, c.ROUGE)
p.joueur((1.02, -.2), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-seisme-de-glace.jpg")

p = panneau()
p.secteur((0, 0), 1.25, 90, 270, ROUGE, c.ROUGE)
p.arc(.85, 115, 235, c.BLANC, 22)
p.tete(*SENTINELLE, taille=230, bord=c.ROUGE)
p.joueur((.85, -.2), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-balayage.jpg")

p = panneau()
p.cercle((0, 0), .78, None, c.BLANC, 26)
zones(p, [(-1.05, .7), (1.08, .65), (-1.05, -.6)], .19, 9)
p.tete(*SENTINELLE, taille=230, bord=c.ROUGE)
c.signal(p, SORTIE / "signal-onde-de-choc.jpg")

p = panneau()
zones(p, [(-1.02, .3), (1.05, .35), (-.8, -.62), (.45, -.72)], .23, 9)
p.tete(*SENTINELLE, (0, 0), 260, c.ROUGE)
p.barre()
c.signal(p, SORTIE / "signal-compression-sismique.jpg")

p = panneau()
p.tete(*SENTINELLE, (-.85, .35), 230, c.ROUGE)
for xy in ((.2, .5), (.95, .3), (.1, -.45)):
    p.cercle(xy, .33, (255, 150, 40, 90), c.OR, 10)
    p.cercle(xy, .2, (255, 120, 30, 150))
    p.joueur(xy, k=1.5)
c.signal(p, SORTIE / "signal-salve-glaciale.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "fraenir.jpg", SORTIE / "portrait-fraenir-de-jormag.jpg", 400)
c.capture(CAPTURES / "sentinelle.jpg", SORTIE / "portrait-sentinelle-couvegivre.jpg", 560)
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 760, (0, .22, .9, .85))
c.capture(CAPTURES / "elementaire-captif.jpg", SORTIE / "capture-elementaire-captif.jpg", 340)
c.capture(CAPTURES / "elementaire-libere.jpg", SORTIE / "capture-elementaire-libere.jpg", 340)
c.capture(CAPTURES / "gele.jpg", SORTIE / "capture-gele.jpg", 340)
