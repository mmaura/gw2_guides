#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Cour du vieux Lion.

    python3 fiches/strikes/jeu-de-base/cour-du-vieux-lion/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de l'étage 75, région 4 (carte 1485), un pixel pour 24 unités du jeu. `carte.png` est
centrée sur la fontaine. Repère des panneaux : celui de `commun.py`, centre de l'arène en (0, 0) ; le rayon 1 est le
bord, soit environ 1870 unités (mesuré sur la carte). Tailles et angles des attaques : Elite Insights. Places des
trois prototypes dans les énigmes : relevées sur les plans du wiki. Dépendance : Pillow.
"""

import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
U = 1870
CYAN = (120, 200, 255)
V = (CAPTURES / "vermilion.jpg", (.375, .38, .16), c.ROUGE)
A = (CAPTURES / "arsenite.jpg", (.47, .57, .17), c.VERT)
I = (CAPTURES / "indigo.jpg", (.465, .33, .14), CYAN)
DANGER, SUR = (255, 45, 30, 125), (255, 255, 255, 135)
ORANGE, FLAQUE = (255, 150, 40, 120), (190, 20, 20, 190)


class Arene(c.Panneau):
    def __init__(self, titre="", lumiere=.65, demi=1.5):
        super().__init__(c.fond_carte(CAPTURES / "carte.png", (140, 140), U * demi / 24, lumiere, 1), titre,
                         rayon=450 / demi, decalage=0)

    def boss(self, qui, p, taille=84):
        self.tete(qui[0], qui[1], p, taille, qui[2])

    def regard(self, p, angle, couleur=c.BLANC, r=.16, ep=9):
        """Flèche courte : direction dans laquelle le prototype regarde."""
        self.fleche(plus(p, c.pol(r, angle)), plus(p, c.pol(r + .16, angle)), couleur, ep)

    def anneau(self, p, r1, r2, couleur, bord=None):
        u, v = self.pos(p)
        a, b = r1 * self.rayon, r2 * self.rayon

        def dessiner(d):
            d.ellipse([u - b, v - b, u + b, v + b], fill=couleur)
            d.ellipse([u - a, v - a, u + a, v + a], fill=(0, 0, 0, 0))
            if bord:
                d.ellipse([u - a, v - a, u + a, v + a], outline=bord, width=6)
        self.calque(dessiner)

    def ligne(self, a, b, couleur, ep=9):
        u, v = self.pos(a), self.pos(b)
        self.calque(lambda d: d.line([u, v], fill=couleur, width=ep))

    def groupe(self, m, n=5, k=.7, pas=.09):
        for i in range(n):
            self.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)

    def flaque(self, p, r=320):
        self.cercle(p, r / U, FLAQUE, c.ROUGE, 5)

    def bord(self):
        self.cercle((0, 0), 1, None, c.BLANC, 4)

    def zone(self, test, couleur):
        """Colore les points de l'arène pour lesquels test(x, y) est vrai."""
        def dessiner(d):
            for u in range(0, c.COTE, 3):
                for v in range(0, c.COTE, 3):
                    x, y = (u - c.COTE / 2) / self.rayon, (c.COTE / 2 - v) / self.rayon
                    if math.hypot(x, y) <= 1 and test(x, y):
                        d.rectangle([u, v, u + 2, v + 2], fill=couleur)
        self.calque(dessiner)


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def ecart(p, x, y, angle):
    """Angle signé, en degrés, entre le regard d'un prototype et le point (x, y) ; positif à sa gauche."""
    return (math.degrees(math.atan2(y - p[1], x - p[0])) - angle + 180) % 360 - 180


# Zones mortelles avant barre brisée : vrai si le point est mortel.
def z_vermillon(p, angle=0):
    return lambda x, y: math.hypot(x - p[0], y - p[1]) > 600 / U


def z_arsenite(p, angle):
    return lambda x, y: ecart(p, x, y, angle) > 0


def z_indigo(p, angle):
    return lambda x, y: abs(ecart(p, x, y, angle)) < 120


ZONES = {"V": z_vermillon, "A": z_arsenite, "I": z_indigo}
QUI = {"V": V, "A": A, "I": I}


def inverse(f):
    return lambda x, y: not f(x, y)


# Arène
p = Arene(lumiere=.95)
p.bord()
for z in (12, 38, 64):
    p.flaque(c.pol(.84, z))
p.boss(V, (-.03, .74), 96)
p.joueur((-.03, .95), c.OR, .8)
p.groupe((-.05, .47), 6)
p.fleche((-.2, .78), (-.52, .62), c.OR, 9)
p.texte("Le joueur fixé garde le boss au bord et avance", 450, 105, 22, c.OR)
p.texte("Flaques laissées\nderrière lui", 770, 215, 22, c.ROUGE)
p.texte("L'escouade,\ncôté fontaine", 235, 325, 22, c.BLEU)
p.texte("Fontaine", 450, 450, 22)
p.texte("Limite du combat (mesurée sur la carte)", 450, 790, 22)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Places : exemple", 760)


# Zones mortelles, barre intacte puis brisée
def zones(brisee, fichier, legende):
    pan = []
    for cle, titre, mot in (("V", "Vermillon", ("Sûr : contre lui", "Mortel : contre lui")),
                            ("A", "Arsénite", ("Sûr : à sa droite", "Sûr : à sa gauche")),
                            ("I", "Indigo", ("Sûr : dans son dos", "Mortel : dans son dos"))):
        q = Arene(titre)
        f = ZONES[cle]((0, 0), 90)
        g = inverse(f) if brisee else f
        q.zone(g, DANGER)
        q.zone(inverse(g), SUR)
        q.boss(QUI[cle], (0, 0), 110)
        if cle != "V":
            q.regard((0, 0), 90, r=.24, ep=12)
        q.texte(mot[brisee], 450, 800, 34)
        pan.append(q)
    c.bande(pan, SORTIE / fichier, legende, 1100)


zones(0, "schema-zones-barre-intacte.jpg", "Barre intacte. Rouge : mortel ; blanc : sûr ; flèche : regard")
zones(1, "schema-zones-barre-brisee.jpg", "Barre brisée : tout s'inverse. Rouge : mortel ; blanc : sûr")

# Énigmes : (place, regard) de chaque prototype, prototype à briser
ENIGMES = [("1. Briser Arsénite", "A", {"V": ((-.342, -.297), 315), "A": ((.368, -.297), 135), "I": ((-.124, .411), 45)},
            "Refuge : contre Vermillon", (-.342, -.297)),
           ("2. Briser Vermillon", "V", {"V": ((.26, .274), 225), "A": ((0, 0), 0), "I": ((.261, -.271), 135)},
            "Refuge : derrière Indigo", (.5, -.52)),
           ("3. Briser Indigo", "I", {"V": ((-.514, 0), 0), "A": ((.531, 0), 0), "I": ((0, .54), 270)},
            "Refuge : moitié du disque\nde Vermillon", (-.514, -.12))]
pan = []
for titre, cible, places, mot, refuge in ENIGMES:
    q = Arene(titre)
    f = {k: ZONES[k](*places[k]) for k in places}
    f[cible] = inverse(f[cible])
    q.zone(lambda x, y: any(g(x, y) for g in f.values()), DANGER)
    q.zone(lambda x, y: not any(g(x, y) for g in f.values()), (255, 255, 255, 175))
    for k, (lieu, angle) in places.items():
        q.boss(QUI[k], lieu, 78)
        q.regard(lieu, angle, r=.15, ep=9)
    u, v = q.pos(places[cible][0])
    v -= 118 if cible == "V" else 0  # au-dessus de Vermillon, serré contre Arsénite
    q.calque(lambda d: d.rounded_rectangle((u - 60, v + 48, u + 60, v + 70), 6, fill=(20, 20, 20, 255),
                                           outline=(255, 255, 255), width=3))
    q.calque(lambda d: d.rectangle((u - 54, v + 53, u + 20, v + 65), fill=(90, 210, 230, 255)))
    for dx in (-.07, .07):
        q.joueur(plus(refuge, (dx, -.12 if cible != "V" else 0)), k=.75)
    q.texte(mot, 450, 825, 32)
    pan.append(q)
c.bande(pan, SORTIE / "schema-enigmes.jpg", "Barre bleue : le prototype à briser ; flèche : son regard ; blanc : refuge", 1300)

# Un prototype à la fois
a, b, d = Arene("Vermillon"), Arene("Arsénite"), Arene("Indigo")
for q in (a, b, d):
    q.bord()
a.flaque(c.pol(.86, 45))
a.boss(V, c.pol(.78, 90), 96)
a.joueur((0, 1.0), c.OR, .9)
a.groupe((0, .5))
a.fleche((-.2, .76), (-.5, .6), c.OR, 10)
a.texte("Tourné vers l'extérieur,\npuis avancer après la flaque", 450, 800, 34, c.OR)
b.boss(A, (0, .1), 96)
b.joueur((0, .36), c.OR, .9)
b.groupe((0, -.14))
q = c.pol(.86, 215)
b.ligne((-.1, .02), q, (*c.VERT, 230), 10)
b.flaque(q)
b.joueur(q, c.VERT, 1)
b.texte("Un joueur loin,\nau bord, prend la lame", 450, 800, 34, c.VERT)
d.boss(I, (0, 0), 96)
d.groupe((0, -.2), 4)
for z in (150, 90, 30):
    q = c.pol(.45, z)
    d.cercle(q, 220 / U, ORANGE, c.OR, 5)
    d.joueur(q, k=.8)
q = c.pol(.86, 20)
d.ligne(c.pol(.45, 30), q, (*CYAN, 230), 10)
d.flaque(q)
d.joueur(q, CYAN, .9)
d.texte("Lien bleu : courir au bord,\nle retour est automatique", 450, 800, 34, CYAN)
c.bande([a, b, d], SORTIE / "schema-un-prototype.jpg", "Orange : joueur fixé. Rouge : flaque. Places : exemple", 1300)

# Les trois duos
a, b, d = Arene("Cible : Vermillon"), Arene("Cible : Arsénite"), Arene("Cible : Indigo")
for q in (a, b, d):
    q.bord()
a.boss(V, c.pol(.78, 90), 96)
a.joueur((0, 1.0), c.OR, .9)
a.groupe((0, .5))
a.boss(A, (.1, -.2), 84)
a.joueur((.1, -.46), c.OR, .9)
b.boss(I, (0, 0), 84)
b.boss(A, c.pol(.74, 90), 96)
b.joueur((0, .97), c.OR, .9)
b.groupe((.33, .72), 5)
d.boss(I, (0, 0), 96)
d.groupe((0, -.22))
d.boss(V, c.pol(.74, 90), 84)
d.joueur((0, .97), c.OR, .9)
for q, t in ((a, "Arsénite tenu à l'écart,\nprès du centre"), (b, "Indigo ne bouge pas :\néloigner Arsénite"),
             (d, "Vermillon tenu loin,\nà portée de soins")):
    q.texte(t, 450, 780, 34)
c.bande([a, b, d], SORTIE / "schema-duos.jpg", "Garder les deux prototypes séparés. Places : exemple", 1300)


# Signaux
def fond(demi=1.0):
    return Arene(lumiere=.5, demi=demi)


p = fond(.45)
p.anneau((0, 0), 340 / U, 440 / U, (255, 120, 20, 220))
p.boss(V, (-.03, .06), 120)
p.fleche((-.38, 0), (-.25, 0), c.BLANC, 20)
p.fleche((.25, 0), (.38, 0), c.BLANC, 20)
p.joueur((-.03, -.1), k=1.5)
p.joueur((.33, -.14), k=1.5)
c.signal(p, SORTIE / "signal-horizon-double.jpg")

p = fond(.62)
p.cercle((0, 0), 400 / U, ORANGE, c.OR, 12)
p.boss(V, (0, 0), 200)
p.joueur((0, .235), c.OR, 1.9)
c.signal(p, SORTIE / "signal-marteau-gravitationnel.jpg")

p = fond(.55)
p.cercle((0, 0), 300 / U, (255, 30, 20, 170), c.ROUGE, 12)
p.boss(A, (0, 0), 130)
for z in (0, 35, 145, 180, 215, 325):
    p.fleche(c.pol(.45, z), c.pol(.22, z), c.VERT, 16)
c.signal(p, SORTIE / "signal-vortex-pernicieux.jpg")

p = fond(1.0)
p.ligne((-.6, .3), (.55, -.2), (*c.VERT, 235), 20)
p.boss(A, (-.6, .3), 190)
p.cercle((0, .04), .1, (90, 255, 120, 230), c.VERT, 8)
p.joueur((.6, -.2), c.VERT, 2.6)
c.signal(p, SORTIE / "signal-lame-vaporeuse.jpg")

p = fond(1.0)
p.anneau((0, 0), 1120 / U, 1.6, (255, 45, 30, 170), c.ROUGE)
p.boss(I, (0, 0), 160)
for z in (0, 90, 180, 270):
    p.fleche(c.pol(.22, z), c.pol(.5, z), CYAN, 16)
c.signal(p, SORTIE / "signal-vent-crepitant.jpg")

p = fond(.7)
for q in ((-.4, .12), (.05, -.13), (.4, .14)):
    p.cercle(q, 220 / U, ORANGE, c.OR, 12)
    p.joueur(q, k=2)
c.signal(p, SORTIE / "signal-tri-eclair.jpg")

p = fond(.8)
p.ligne((-.5, .2), (.4, -.1), (*CYAN, 235), 20)
p.cercle((-.5, .2), .07, (*CYAN, 255), c.BLANC, 8)
p.cercle((.4, -.1), 220 / U, ORANGE, c.OR, 12)
p.joueur((.4, -.1), CYAN, 2.2)
c.signal(p, SORTIE / "signal-tribocharge.jpg")

p = fond(.7)
p.cercle((-.36, 0), 110 / U, (170, 190, 200, 200), c.ROUGE, 8)
p.fleche((-.24, 0), (-.03, 0), c.BLANC, 16)
p.cercle((.28, 0), 320 / U, FLAQUE, c.ROUGE, 14)
c.signal(p, SORTIE / "signal-ether-bouillonnant.jpg")

p = fond(.5)
p.cercle((0, 0), 200 / U, ORANGE, c.OR, 16)
p.cercle((0, 0), 160 / U, None, c.OR, 6)
p.joueur((-.28, -.02), k=2.4)
p.fleche((-.17, 0), (-.215, 0), c.BLANC, 10)
c.signal(p, SORTIE / "signal-panache-d-echappement.jpg")
