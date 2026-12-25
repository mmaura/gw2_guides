#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Décharge de Xunlai Jade.

    python3 fiches/strikes/end-of-dragons/decharge-de-xunlai-jade/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1450 (étage 70, niveau 7, un pixel par unité de continent, soit 24 unités du
jeu). L'extrait `carte.png` commence au point (30700, 101800) du continent. Repère des panneaux : celui de
`commun.py`, centre de la zone en (0, 0) ; le rayon 1 vaut 1000 unités du jeu en zone 1, 800 ailleurs. Place des
trois zones, taille des attaques et place des Étreintes : Elite Insights. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
ANKKA = (CAPTURES / "ankka.jpg", (.5, .37, .33))
RANCOEUR = (CAPTURES / "rancoeur.jpg", (.6, .3, .24))
HAINE = (CAPTURES / "haine.jpg", (.41, .15, .14))
ALLONGE = (CAPTURES / "allonge.jpg", (.32, .3, .3))
LICHE = (CAPTURES / "liche.jpg", (.52, .36, .3))
ANTIPATHIE = (CAPTURES / "antipathie.jpg", (.41, .41, .17))
ORANGE, ROUGES, CLAIR = (255, 150, 40, 120), (255, 60, 60, 120), (255, 255, 255, 110)
VERTS, AMBRE = (70, 220, 90, 110), (255, 190, 90)
ZONES = {1: (-3941.8, 66.8), 2: (2113.7, 1289.9), 3: (-2097.6, 5016.4)}  # coordonnées du jeu
HALLU = c.ICONES / "divers/hallucinations.png"


def pixel(x, y):
    """Coordonnées du jeu vers pixels de carte.png."""
    return 29185 + (x + 46080) / 24 - 30700, 100890 + (30720 - y) / 24 - 101800


class Zone(c.Panneau):
    def __init__(self, n, titre="", lumiere=.6):
        self.unite = 1000 if n == 1 else 800
        super().__init__(c.fond_carte(CAPTURES / "carte.png", pixel(*ZONES[n]), self.unite / 16, lumiere, 1), titre,
                         decalage=0)

    def rond_jeu(self, p, r, fond, bord, ep=5):
        """Cercle en unités du jeu, autour du centre de la zone."""
        self.cercle((p[0] / self.unite, p[1] / self.unite), r / self.unite, fond, bord, ep)


def groupe(p, m, n, k=.8, pas=.1):
    for i in range(n):
        p.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)


# Vue des trois zones
CENTRE, DEMI = (334, 272), 212
p = c.Panneau(c.fond_carte(CAPTURES / "carte.png", CENTRE, DEMI, .95, 1), decalage=0)


def repere(x, y):
    u, v = pixel(x, y)
    return (u - CENTRE[0]) / DEMI * 1.5, (CENTRE[1] - v) / DEMI * 1.5


Z = {n: repere(*q) for n, q in ZONES.items()}
for n, coul in ((1, c.VERT), (2, c.OR), (3, c.ROUGE)):
    p.cercle(Z[n], .31, (*coul, 45), coul, 6)
for a, b in ((1, 2), (2, 3)):
    (x, y), (u, v) = Z[a], Z[b]
    p.fleche((x + (u - x) * .28, y + (v - y) * .28), (x + (u - x) * .7, y + (v - y) * .7), c.JAUNE, 9)
p.tete(*ANKKA, Z[1], 78, c.VERT)
p.jeton("2", Z[2], 32, c.OR)
p.jeton("3", Z[3], 32, c.ROUGE)
for n, t, coul in ((1, "Zone 1 : départ\n100 à 75 %", c.VERT), (2, "Zone 2\n75 à 40 %", c.OR), (3, "Zone 3, la plus petite\n40 à 1 %", c.ROUGE)):
    u, v = p.pos(Z[n])
    p.texte(t, min(max(u, 150), 760), v + (-128 if n == 3 else 128), 24, coul)
p.texte("Nord en haut", 780, 30, 24)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Limites et trajets simplifiés", 760)

# Phase 1
a, b = Zone(1, "1. Main de la mort : poser les cercles ensemble"), Zone(1, "2. Étreinte de la mort : fuir le centre")
a.tete(*ANKKA, (-.35, -.2), 105, c.ROUGE)
groupe(a, (-.35, -.5), 7)
for q in ((.8, .55), (.88, .47), (.76, .43)):
    a.cercle(q, .3, (255, 150, 40, 60), c.OR, 5)
for q in ((.8, .55), (.9, .45), (.72, .42)):
    a.joueur(q, k=.8)
a.texte("Les 3 joueurs visés", 690, 455, 24, c.OR)
a.texte("Le groupe reste sur Ankka", 345, 730, 24, c.BLEU)
b.rond_jeu((0, 0), 500, ROUGES, c.ROUGE, 8)
b.tete(*ANKKA, (0, 0), 105, c.ROUGE)
for z in (20, 95, 160, 215, 270, 325):
    b.joueur(c.pol(.78, z), k=.8)
    b.fleche(c.pol(.95, z), c.pol(1.25, z), c.BLEU, 9)
c.bande([a, b], SORTIE / "schema-phase-1.jpg", "Cercles à l'échelle, positions des joueurs : exemple", 1100)

# Phase 2
a, b = Zone(2, "1. Rituel : une équipe par Rancœur"), Zone(2, "2. Étreinte : quatre cercles")
a.tete(*ANKKA, (0, 0), 115, c.VIOLET)
a.texte("Invulnérable", 450, 540, 24, c.VIOLET)
for z in (90, 210, 330):
    q = c.pol(1.0, z)
    a.fleche(c.pol(.85, z), c.pol(.3, z), c.VIOLET, 6)
    a.tete(*RANCOEUR, q, 105, c.ROUGE)
    for i in (-1, 0, 1):
        a.joueur((q[0] + .13 * i, q[1] - .3), k=.8)
COINS = {"no": (-450, 450), "ne": (450, 450), "so": (-450, -450), "se": (450, -450)}


def etreinte(p, r, verts):
    for k, q in COINS.items():
        p.rond_jeu(q, r, VERTS if k in verts else ROUGES, c.VERT if k in verts else c.ROUGE, 8)


etreinte(b, 340, ("ne",))
b.tete(*ANKKA, (450 / 800, 450 / 800), 105, c.VERT)
b.texte("Rayon vert :\nl'attraction part d'ici", 690, 90, 24, c.VERT)
groupe(b, (-.02, .06), 3, .7)
groupe(b, (-1.2, -.1), 3, .8)
b.texte("Milieu", 450, 520, 24, c.BLEU)
b.texte("Bord", 95, 560, 24, c.BLEU)
c.bande([a, b], SORTIE / "schema-phase-2.jpg", "Place des Rancœurs : exemple. Étreintes à l'échelle", 1100)

# Phase 3
p = Zone(3, "Étreinte : trois cercles à la suite")
etreinte(p, 380, ("no", "ne", "so"))
for i, k in enumerate(("no", "ne", "so"), 1):
    x, y = (v / 800 for v in COINS[k])
    if i == 1:
        p.tete(*ANKKA, (x, y), 105, c.VERT)
    p.jeton(str(i), (x + (.27 if i == 1 else 0), y + (.2 if i == 1 else 0)), 32, c.VERT)
p.fleche((-.36, .6), (.4, .6), c.VERT, 8)
p.fleche((.47, .47), (-.42, -.42), c.VERT, 8)
p.texte("Suivre les rayons verts", 450, 850, 26, c.VERT)
c.bande([p], SORTIE / "schema-phase-3.jpg", "Étreintes à l'échelle. Ordre : exemple", 620)

# Mode défi, phase 3
a, b = Zone(3, "Sanctuaires et trajet de l'Antipathie"), Zone(3, "Main de la mort : cercles séparés, au bord")
SANCT = {"O": ((-1.05, 0), "1"), "N": ((0, 1.05), "2"), "S": ((0, -1.05), "3"), "E": ((1.05, 0), "4")}
for p in (a, b):
    for q, _ in SANCT.values():
        p.cercle(q, .24, CLAIR, c.BLANC, 6)
for k, (q, n) in SANCT.items():
    a.jeton(n, (q[0], q[1] + .13), 25, c.OR)
a.tete(*ANTIPATHIE, (-1.05, -.05), 85, c.ROUGE)
a.fleche((-.85, .22), (-.27, .85), c.OR, 7)
a.fleche((.05, .78), (.05, -.78), c.OR, 7)
a.fleche((.27, -.85), (.88, -.25), c.OR, 7)
for p in (a, b):
    p.tete(*ANKKA, (.72, -.02), 95, c.ROUGE)
groupe(a, (1.07, -.02), 6, .65, .09)
groupe(b, (1.07, -.02), 5, .65, .09)
for q in ((.75, .95), (.75, -.95), (-.75, .9)):
    b.rond_jeu((q[0] * 800, q[1] * 800), 380, ORANGE, c.OR, 6)
    b.joueur(q, k=.9)
c.bande([a, b], SORTIE / "schema-mode-defi.jpg", "Taille et place exacte des sanctuaires : approximatives", 1100)


# Signaux
def fond(n=1):
    return Zone(n, lumiere=.5)


O = (0, -.05)
p = fond()
for z in (90, 210, 330):
    x, y = c.pol(.42, z)
    p.cercle((x - .35, y + O[1]), .27, ROUGES, c.ROUGE, 10)
p.cercle((.85, .3), .27, ROUGES, c.ROUGE, 10)
p.tete(*ANKKA, (-.35, O[1]), 170, c.BLANC)
p.joueur((.85, .3), k=2)
c.signal(p, SORTIE / "signal-horreur-avide.jpg")

p = fond()
p.ecran((255, 220, 60))
p.cercle((0, .02), .6, ORANGE, c.OR, 16)
p.joueur((0, .02), k=2.8)
c.signal(p, SORTIE / "signal-main-de-la-mort.jpg")

p = fond()
p.cercle(O, .72, ROUGES, c.ROUGE, 14)
p.tete(*ANKKA, O, 200, c.ROUGE)
for s in (-1, 1):
    p.joueur((1.12 * s, .1), k=2.1)
    p.fleche((.95 * s, .02), (.5 * s, .02), c.BLANC, 16)
c.signal(p, SORTIE / "signal-etreinte-de-la-mort.jpg")

p = fond()
for x in (-.88, 0, .88):
    p.cercle((x, .32), .42, ROUGES, c.ROUGE, 14)
    p.icone(HALLU, (x, .42), 110, c.VIOLET)
    p.fleche((x, .1), (x, -.42), c.BLANC, 16)
p.joueur((-.44, -.62), k=2)
c.signal(p, SORTIE / "signal-mur-de-peur.jpg")

p = fond()
p.cercle((-.55, .05), .6, ROUGES, c.ROUGE, 14)
u, v = p.pos((-.3, .05)), p.pos((.85, -.1))
p.calque(lambda d: d.line([u, v], fill=(150, 220, 255, 255), width=20))
p.tete(*LICHE, (-.55, .05), 230, c.VIOLET)
p.joueur((.88, -.05), k=2.6)
c.signal(p, SORTIE / "signal-apparition-terrifiante.jpg")

p = fond()
for q in ((-.75, .4), (.1, .5), (-.3, -.4), (.8, .15)):
    p.cercle(q, .36, ORANGE, c.OR, 14)
    p.icone(HALLU, q, 90, c.VIOLET)
p.joueur((-.3, .12), k=2)
c.signal(p, SORTIE / "signal-vague-de-tourment.jpg")

p = fond()
o = c.Image.new("L", p.im.size, 0)
d = c.ImageDraw.Draw(o)
u, v = p.pos((-.68, .08))
d.ellipse((u - 190, v - 190, u + 190, v + 190), fill=130)
d.ellipse((u - 114, v - 114, u + 114, v + 114), fill=0)
p.im.paste(c.Image.new("RGBA", p.im.size, (255, 150, 40, 255)), (0, 0), o)
p.cercle((-.68, .08), 190 / 300, None, c.OR, 10)
p.cercle((-.68, .08), 114 / 300, None, c.OR, 10)
p.cercle((.68, .08), .56, ORANGE, c.OR, 10)
for s in (-.68, .68):
    p.tete(*ALLONGE, (s, .08), 150, c.VERT)
c.signal(p, SORTIE / "signal-allonge-de-zhaitan.jpg")

p = fond()
p.barre()
p.tete(*RANCOEUR, (-.62, -.12), 300, c.ROUGE)
p.fleche((-.05, -.12), (.42, -.12), c.VIOLET, 20)
p.tete(*ANKKA, (.8, -.12), 200, c.VIOLET)
c.signal(p, SORTIE / "signal-rituel-necrotique.jpg")

# Captures
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 900)
c.capture(CAPTURES / "sanctuaire.jpg", SORTIE / "capture-prisme-du-sanctuaire.jpg")
c.capture(CAPTURES / "antipathie.jpg", SORTIE / "capture-antipathie.jpg")
c.capture(CAPTURES / "haine.jpg", SORTIE / "capture-haine.jpg", 420)
c.capture(CAPTURES / "rancoeur.jpg", SORTIE / "capture-rancoeur.jpg", 420)
