#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Murmure de Jormag.

    python3 fiches/strikes/epopee-du-givre/murmure-de-jormag/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1359 (étage -41, niveau 7, 24 unités du jeu par pixel). L'arène y fait environ
1100 unités de rayon, soit 1 dans le repère des panneaux. Les tailles des zones viennent d'Elite Insights.
Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
BOSS = (CAPTURES / "murmure.jpg", (.62, .19, .16))
GUIVRE = c.ICONES / "skills/summon-flesh-wurm.png"
ORANGE, VERT, ROUGE = (255, 150, 40, 120), (60, 200, 90, 130), (255, 60, 50, 110)
GLACE = (190, 235, 255, 150)
CHAINE = (120, 200, 255)
DEMI = 69  # demi-côté du fond, en pixels de carte : le bord de l'arène tombe au rayon 1
ARENE = 1100


def u(unites):
    return unites / ARENE


def panneau(titre="", zoom=1):
    d = DEMI / zoom
    p = c.Panneau(c.fond_carte(CAPTURES / "carte-arene.png", (100, 100 - d * 25 / 450), d, .5, 2), titre, c.RAYON * zoom)
    p.cercle((0, 0), 1, None, (170, 220, 245, 200), 5)
    return p


def groupe(p, x, y, k=.8, couleur=c.BLEU, e=.09):
    for dx, dy in ((-e, 0), (e, 0), (0, -e * .8)):
        p.joueur((x + dx, y + dy), couleur, k)


def chaine(p, xy, ep=24):
    a, b = p.pos((0, 0)), p.pos(xy)
    p.calque(lambda d: d.line((a, b), fill=(255, 60, 50, 120), width=ep * 2))
    p.calque(lambda d: d.line((a, b), fill=CHAINE, width=ep // 3))


# Arène
p = panneau()
p.tete(*BOSS, (0, 0), 130, c.ROUGE)
groupe(p, .33, -.33)
p.texte("Groupe contre le boss,\njamais dedans", 450, 712, 24, c.BLEU)
for angle in (0, 90, 180, 270):
    p.fleche(c.pol(.27, angle), c.pol(.5, angle), c.BLANC, 8)
p.texte("Le boss fait face à l'un\ndes quatre points cardinaux", 450, 262, 24)
p.texte("Nord ↑", 800, 100, 28)
c.bande([p], SORTIE / "schema-arene.jpg", "Contour : carte officielle. Boss et groupe : approximatifs", 760)

# Cercles orange et cercle vert
a = panneau("Cercles orange : s'écarter")
b = panneau("Cercle vert : se regrouper")
for i in range(10):
    xy = c.pol(.42 if i % 2 else .82, i * 36 + 18)
    a.cercle(xy, u(350) * .72, ORANGE, c.OR, 4)
    a.joueur(xy, k=.75)
a.tete(*BOSS, (0, 0), 110, c.ROUGE)
b.cercle((0, -.52), u(260), VERT, c.VERT, 6)
b.tete(*BOSS, (0, 0), 130, c.ROUGE)
for dx, dy in ((-.13, .06), (0, .11), (.13, .06), (-.08, -.07), (.08, -.07)):
    b.joueur((dx, -.52 + dy), c.BLEU, .75)
b.texte("Quatre joueurs au moins\ndans le cercle", 450, 805, 24, c.VERT)
c.bande([a, b], SORTIE / "schema-cercles.jpg", "Places approximatives, cercles orange réduits", 1100)

# Chaînes de givre
a = panneau("Bien : trois rayons séparés")
b = panneau("Mal : on traverse, ou on reste dans le boss")
for xy in (c.pol(.5, 90), c.pol(.5, 210), c.pol(.5, 330)):
    chaine(a, xy)
    a.joueur(xy, c.JAUNE, .9)
for angle in (30, 150, 270):
    groupe(a, *c.pol(.42, angle), .6, c.BLEU, .06)
a.tete(*BOSS, (0, 0), 120, c.ROUGE)
a.texte("Enchaînés", 450, 240, 24, c.JAUNE)
for xy in (c.pol(.75, 90), c.pol(.75, 225), c.pol(.75, 300)):
    chaine(b, xy)
    b.joueur(xy, c.JAUNE, .9)
b.arc(.5, 20, 110, c.ROUGE, 10)
b.joueur(c.pol(.52, 12), c.ROUGE, .9)
b.tete(*BOSS, (0, 0), 120, c.ROUGE)
b.joueur((.04, -.1), c.ROUGE, .9)
c.bande([a, b], SORTIE / "schema-chaines.jpg", "Places approximatives, chaînes épaissies", 1100)

# Givre sifflant
a = panneau("1. Avec une guivre : tout éclate au centre")
b = panneau("2. Sans guivre : passer entre les orbes")
a.cercle((0, 0), u(300) + .06, (255, 150, 40, 150), c.OR, 7)
a.tete(*BOSS, (0, .04), 110, c.ROUGE)
a.icone(GUIVRE, (.07, -.13), 70, c.VERT)
groupe(a, 0, -.62)
a.texte("Hors de l'explosion", 450, 795, 24, c.BLEU)
for i in range(8):
    b.fleche(c.pol(.25, i * 45), c.pol(.95, i * 45), (170, 220, 255), 4)
    b.cercle(c.pol(.6, i * 45), .08, (120, 200, 255, 230), c.BLANC, 4)
b.tete(*BOSS, (0, 0), 110, c.ROUGE)
for i in range(8):
    b.joueur(c.pol(.78, i * 45 + 22.5), k=.75)
c.bande([a, b], SORTIE / "schema-orbes.jpg", "Nombre d'orbes et places : exemples", 1100)

# Signaux
p = panneau()
for i in range(4):
    x, y = (-1, 1)[i % 2], (-1, 1)[i // 2]
    p.fleche((x * .36, y * .2), (x * .72, y * .42), c.BLANC, 16)
    p.cercle((x * .95, y * .55), .25, ORANGE, c.ROUGE, 12)
p.tete(*BOSS, (0, 0), 190, c.ROUGE)
c.signal(p, SORTIE / "signal-orage-de-glace.jpg")

p = panneau()
for x in (-.76, 0, .76):
    p.cercle((x, -.42), u(395), ORANGE, c.OR, 12)
p.tete(*BOSS, (0, .45), 220, c.ROUGE)
c.signal(p, SORTIE / "signal-eclatement-de-glace.jpg")

p = panneau(zoom=1.7)
for x in (-.42, 0, .42):
    p.cercle((x, -.3), .17, GLACE, (60, 130, 220), 12)
    p.fleche((x, -.2), (x, .16), c.BLANC, 20)
    p.joueur((x, .33), k=1.7)
c.signal(p, SORTIE / "signal-heurt.jpg")

p = panneau(zoom=1.7)
for x in (-.4, .4):
    p.cercle((x, 0), u(350), ORANGE, c.OR, 14)
    p.joueur((x, 0), k=2)
c.signal(p, SORTIE / "signal-glace-envahissante.jpg")

p = panneau(zoom=1.7)
p.cercle((0, 0), .42, VERT, c.VERT, 16)
for dx, dy in ((-.2, .08), (0, .18), (.2, .08), (-.11, -.14), (.11, -.14)):
    p.joueur((dx, dy), k=1.5)
c.signal(p, SORTIE / "signal-coalescence.jpg")

p = panneau()
for angle in (25, 155, 270):
    q = c.pol(1.0 if angle != 270 else .72, angle)
    chaine(p, q, 40)
    p.joueur(q, c.JAUNE, 1.7)
p.tete(*BOSS, (0, 0), 200, c.ROUGE)
c.signal(p, SORTIE / "signal-chaines.jpg")

p = panneau()
p.icone(c.ICONES / "divers/windfall.png", (-.95, -.3), 170, CHAINE)
p.icone(c.ICONES / "divers/windfall.png", (.95, .1), 170, CHAINE)
p.tete(*BOSS, (0, -.02), 260, c.ROUGE)
p.barre()
c.signal(p, SORTIE / "signal-vortex.jpg")

p = panneau()
p.secteur((0, 0), 1.23, -10, 190, (255, 150, 40, 170), c.OR)
p.tete(*BOSS, (0, 0), 200, c.ROUGE)
p.joueur((0, -.62), c.VERT, 1.8)
c.signal(p, SORTIE / "signal-balayage.jpg")

p = panneau()
for i in range(8):
    p.cercle(c.pol(.72, i * 45 + 22.5), .15, (120, 200, 255, 235), c.BLANC, 9)
p.tete(*BOSS, (0, 0), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-givre-sifflant.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "murmure.jpg", SORTIE / "portrait-murmure-de-jormag.jpg", 560)
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 760, (.12, .2, .95, 1))
c.capture(CAPTURES / "alter-ego.jpg", SORTIE / "capture-alter-ego.jpg", 340, (0, .02, 1, .62))
c.cote_a_cote([(CAPTURES / "formation-vigilance.jpg", "Vigilance", (.48, .5)),
               (CAPTURES / "formation-resilience.jpg", "Résilience", (.5, .5)),
               (CAPTURES / "formation-bravoure.jpg", "Bravoure", (.5, .5))], SORTIE / "capture-formations.jpg", (300, 300))
