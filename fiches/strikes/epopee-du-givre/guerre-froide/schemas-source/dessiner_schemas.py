#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Guerre froide.

    python3 fiches/strikes/epopee-du-givre/guerre-froide/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1374 (étage -43, niveau 7, un pixel par unité de continent, soit 24 unités du
jeu). L'extrait `carte.jpg` commence au point (50480, 18224) du continent. Les positions sont en pixels de cet extrait.
Dépendance : Pillow.
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
VARINIA = (CAPTURES / "varinia.jpg", (.5, .24, .19))
CENTRE = (370, 240)
ORANGE, VERTS, GLACE = (255, 150, 40, 120), (70, 220, 90, 110), (130, 215, 255, 150)
CYAN, FEU = (150, 230, 255), (255, 110, 30)


class Carte(c.Panneau):
    """Panneau dont les points se donnent en pixels de l'extrait de carte."""

    def __init__(self, demi, titre="", centre=CENTRE, lumiere=.55, flou=1.2):
        self.centre, self.demi = centre, demi
        super().__init__(c.fond_carte(CAPTURES / "carte.jpg", centre, demi, lumiere, flou), titre)

    def pos(self, p):
        return tuple(c.COTE / 2 * (1 + (v - m) / self.demi) for v, m in zip(p, self.centre))

    def disque(self, p, pixels, fond=None, bord=None, ep=5):
        self.cercle(p, pixels / self.demi * c.COTE / 2 / self.rayon, fond, bord, ep)

    def trait(self, a, b, couleur, ep):
        pts = [self.pos(a), self.pos(b)]
        self.calque(lambda d: d.line(pts, fill=(0, 0, 0, 200), width=ep + 8))
        self.calque(lambda d: d.line(pts, fill=(*couleur, 255), width=ep))

    def varinia(self, taille=120, dx=0, dy=0):
        self.tete(*VARINIA, (CENTRE[0] + dx, CENTRE[1] + dy), taille, c.ROUGE)


def pt(dx, dy):
    return CENTRE[0] + dx, CENTRE[1] + dy


def carre(p, demi, ecart, couleur, ep, fleche=0):
    """Quatre murs autour du centre ; `fleche` indique leur avancée."""
    for ux, uy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        m = (ux * ecart, uy * ecart)
        p.trait(pt(m[0] - uy * demi, m[1] + ux * demi), pt(m[0] + uy * demi, m[1] - ux * demi), couleur, ep)
        if fleche:
            p.fleche(pt(*m), pt(m[0] - ux * fleche, m[1] - uy * fleche), c.BLANC, max(6, ep // 2))


# Arène
p = Carte(190, lumiere=.75, flou=.4)
p.disque(CENTRE, 105, None, c.BLEU, 6)
p.varinia(120)
for dx, dy in ((-14, 34), (0, 40), (14, 34)):
    p.joueur(pt(dx, dy), k=.9)
p.texte("Pont", 312, 70, 28)
p.texte("Varinia au centre", 450, 345, 26, c.ROUGE)
p.texte("Escouade", 450, 610, 26, c.BLEU)
p.texte("Mur bleu : on ne sort plus\n(contour approximatif)", 450, 800, 26, c.BLEU)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Places approximatives", 760)

# Deux placements opposés
a = Carte(75, "1. Cercles orange : s'écarter")
b = Carte(75, "2. Cercle vert : se regrouper")
for i in range(10):
    r = 57 if i % 2 else 33
    x = 36 * i + 18
    q = pt(r * math.cos(math.radians(x)), r * math.sin(math.radians(x)))
    a.disque(q, 9, ORANGE, c.OR, 5)
    a.joueur(q, k=.8)
b.disque(pt(0, 36), 23, VERTS, c.VERT, 8)
for i in range(9):
    b.joueur(pt((i % 3 - 1) * 10, 27 + i // 3 * 10), k=.8)
b.joueur(pt(-46, 24), k=.8)
b.fleche(pt(-41, 26), pt(-26, 31), c.BLANC, 8)
for p in (a, b):
    p.varinia(120)
c.bande([a, b], SORTIE / "schema-placements.jpg", "Places et tailles approximatives", 1100)

# Murs de flammes
a = Carte(85, "1. Deux séries de quatre murs")
b = Carte(85, "2. Elles avancent vers le centre")
carre(a, 38, 38, FEU, 16)
carre(a, 38, 66, (255, 175, 60), 16)
carre(b, 38, 30, FEU, 16, 14)
carre(b, 38, 58, (255, 175, 60), 16, 14)
a.varinia(110)
b.varinia(110)
c.bande([a, b], SORTIE / "schema-murs-de-flammes.jpg", "Première série en carré, seconde derrière chaque côté. Distances supposées", 1100)

# Signaux
def fond(demi=60):
    return Carte(demi)


p = fond()
for dx in (-22, 8):
    p.disque(pt(dx, 0), 19, ORANGE, c.OR, 16)
p.disque(pt(40, 8), 13, ORANGE, c.OR, 16)
for dx, dy in ((-22, 0), (8, 0), (40, 8)):
    p.joueur(pt(dx, dy), k=2)
c.signal(p, SORTIE / "signal-assassins.jpg")

p = fond()
for dy in (-16, 16):
    p.fleche(pt(-46, dy), pt(32, dy), c.ROUGE, 24)
    (u, v), (w, z) = p.pos(pt(-44, dy - 8)), p.pos(pt(-20, dy + 8))
    p.calque(lambda d: d.rounded_rectangle((u, v, w, z), 14, fill=(95, 85, 80, 255), outline=(255, 255, 255), width=6))
for dx, dy in ((0, 0), (22, 28), (-32, 29), (42, -2), (8, -29)):
    p.icone(c.ICONES / "divers/energy-defense.png", pt(dx, dy), 74, c.OR)
c.signal(p, SORTIE / "signal-chars.jpg")

p = Carte(85)
carre(p, 32, 32, FEU, 26)
carre(p, 24, 47, (255, 175, 60), 26)
p.varinia(170)
c.signal(p, SORTIE / "signal-murs-de-flammes.jpg")

p = fond()
for dx, dy, r in ((-34, -20, 11), (-8, -26, 9), (24, -22, 12), (40, 6, 10), (-38, 14, 10), (8, 26, 11), (-14, 26, 8)):
    p.disque(pt(dx, dy), r, GLACE, CYAN, 12)
p.icone(CAPTURES / "chaman.jpg", pt(0, 0), 210, CYAN)
c.signal(p, SORTIE / "signal-torrent.jpg")

p = fond()
p.fleche(pt(-26, 0), pt(24, 0), c.ROUGE, 26)
p.varinia(220, -34)
p.disque(pt(37, 0), 13, None, c.ROUGE, 16)
p.joueur(pt(37, 0), k=2)
c.signal(p, SORTIE / "signal-griffes.jpg")

p = fond()
for ux, uy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
    for k in (21, 32):
        p.disque(pt(ux * k * 1.25, uy * k), 6, GLACE, CYAN, 10)
p.varinia(220)
c.signal(p, SORTIE / "signal-rafale.jpg")

p = fond()
for r in (16, 22, 28):
    p.disque(CENTRE, r, None, c.ROUGE, 9)
p.disque(CENTRE, 37, None, CYAN, 30)
p.varinia(170)
c.signal(p, SORTIE / "signal-gelure-eclair.jpg")

p = fond()
for ux, uy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
    p.icone(c.ICONES / "divers/frigid-vortex-cold-war.png", pt(ux * 28, uy * 22), 130, CYAN)
    p.fleche(pt(ux * 12, uy * 10), pt(ux * 20, uy * 16), c.BLANC, 12)
p.varinia(170)
c.signal(p, SORTIE / "signal-vortex.jpg")

p = fond()
p.disque(CENTRE, 34, VERTS, c.VERT, 20)
for dx, dy in ((-14, -10), (14, -10), (-14, 14), (14, 14), (0, 2)):
    p.joueur(pt(dx, dy), k=2)
c.signal(p, SORTIE / "signal-coalescence.jpg")

# Captures du wiki, recadrées
for source, cible, largeur, boite in (
        ("varinia", "portrait-varinia-sonnefoudre", 560, None), ("arene", "capture-arene", 760, None),
        ("ballon", "capture-ballon", 340, None), ("bombardier", "capture-bombardier", 340, None),
        ("canonnier", "capture-canonnier", 400, None), ("maitre-epeiste", "capture-maitre-epeiste", 340, None),
        ("specialiste", "capture-specialiste", 400, None), ("chaman", "capture-chaman", 400, None)):
    c.capture(CAPTURES / f"{source}.jpg", SORTIE / f"{cible}.jpg", largeur, boite)
c.cote_a_cote([(CAPTURES / f"{f}.jpg", t, r) for f, t, r in (
    ("kodan", "Kodan", (.5, 0)), ("geant", "Géant", (.5, .5)), ("bete", "Bête", (.5, .5)),
    ("goliath", "Goliath", (.5, .5)))], SORTIE / "capture-champions.jpg", (260, 400))
