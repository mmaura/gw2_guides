#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche du Col des Cimefroides.

    python3 fiches/strikes/epopee-du-givre/col-des-cimefroides/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte (niveau 7, 24 unités du jeu par pixel). Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
TETE = (CAPTURES / "sentinelle.jpg", (.49, .28, .13))
GLACE = (190, 235, 255)


def panneau(titre=""):
    # centre de l'arène : pixel 150 ; 156 de l'extrait de carte, rayon d'environ 67 pixels
    return c.Panneau(c.fond_carte(CAPTURES / "carte-arene.png", (150, 150.5), 100, .55, 3), titre)


def groupe(p, x, y):
    for dx, dy in ((-.13, 0), (.13, 0), (0, -.13)):
        p.joueur((x + dx, y + dy), k=.9)


def blocs(p, rayons=(.52, .66, .8)):
    for i, r in enumerate(rayons):
        for k in range(4):
            p.cercle(c.pol(r, 90 * k + 30 * i + 20), .045, (*GLACE, 255), (20, 40, 90), 4)


def plateforme(p, xy, sure):
    p.cercle(xy, .17, (*GLACE, 235), c.VERT if sure else c.ROUGE, 8)


# Placement général
p = panneau("Placement de base : contre le boss")
p.cercle((0, 0), .9, None, c.BLANC, 5)
p.cercle((0, 0), .42, (90, 255, 130, 70), c.VERT, 6)
blocs(p)
p.arc(.73, 100, 62, c.BLANC, 8)
p.tete(*TETE, taille=130, bord=c.ROUGE)
groupe(p, 0, -.27)
p.texte("Zone sûre", 450, 340, 26, c.VERT)
p.texte("Blocs de glace\nen orbite", 450, 815, 24, GLACE)
c.bande([p], SORTIE / "schema-arene.jpg", "Dessin sur la carte officielle, distances approximatives", 760)

# Sous 50 % : deux temps
a = panneau("1. Les plateformes tirent : rester au boss")
b = panneau("2. Les tirs cessent : monter, puis sauter")
for q, sure in ((a, False), (b, True)):
    q.cercle((0, 0), .9, None, c.BLANC, 5)
    for xy in ((-.62, -.2), (.62, -.2)):
        plateforme(q, xy, sure)
for sens in (-1, 1):
    for y in (.28, -.2, -.68):
        a.fleche((sens * .62, -.2), (sens * .9, y), GLACE, 6)
a.cercle((0, 0), .36, (90, 255, 130, 70), c.VERT, 6)
a.tete(*TETE, taille=130, bord=c.ROUGE)
groupe(a, 0, -.27)
b.cercle((0, 0), .4, None, c.ROUGE, 14)
for angle in (90, 270):
    b.fleche(c.pol(.42, angle), c.pol(.72, angle), c.ROUGE, 9)
b.tete(*TETE, taille=130, bord=c.ROUGE)
for x in (-.62, .62):
    b.joueur((x, -.17), k=1.1)
b.texte("Onde de choc", 450, 215, 26, c.ROUGE)
c.bande([a, b], SORTIE / "schema-sous-50.jpg", "Position et nombre des plateformes approximatifs", 1100)

# Balayage du bras : moitié de l'arène, avec le tourbillon
p = panneau()
p.secteur((0, 0), .9, 0, 180, (255, 90, 90, 150), c.ROUGE)
p.arc(.68, 165, 15, c.BLANC, 14)
p.tete(*TETE, taille=170, bord=c.ROUGE)
p.joueur((0, -.55), c.VERT, 1.9)
c.signal(p, SORTIE / "signal-balayage-du-bras.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "sentinelle.jpg", SORTIE / "portrait-sentinelle-couvegivre.jpg", 480, (.18, 0, .82, 1))
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 760)
c.capture(CAPTURES / "onde-de-choc.jpg", SORTIE / "capture-onde-de-choc.jpg", 480, (.15, 0, .9, 1))
c.capture(CAPTURES / "glace-tournoyante.jpg", SORTIE / "capture-glace-tournoyante.jpg", 480, (.08, .08, 1, 1))
c.capture(CAPTURES / "plateformes.jpg", SORTIE / "capture-plateformes.jpg", 640, (0, .05, 1, 1))
