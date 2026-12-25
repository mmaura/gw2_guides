#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Forge de l'acier.

    python3 fiches/strikes/epopee-du-givre/forge-de-l-acier/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : extrait de la carte officielle 1362 (wiki, `Forging Steel map.jpg`, un pixel par unité de continent), coupé à
partir du point (200, 100). Les positions sont données en pixels de la carte entière. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
FORGERON = (CAPTURES / "forgeron.jpg", (.49, .23, .14))
TANK = (CAPTURES / "tank.jpg", (.52, .3, .26))
HARPON = c.ICONES / "divers/harpoon-tt6-b-devourer.png"
ORANGE, LAVE, CYAN = (255, 150, 40, 130), (255, 90, 30, 150), (90, 240, 220)
BOSS, CHAR = (392, 355), (478, 362)
# Les trois premières se devinent sur la carte ; la quatrième est placée par symétrie.
RUNES = ((421, 407), (372, 406), (369, 310), (421, 308))


class Carte(c.Panneau):
    """Panneau dont les points se donnent en pixels de la carte entière."""

    def __init__(self, centre, demi, titre="", lumiere=.6, flou=1.2):
        self.centre, self.demi = centre, demi
        super().__init__(c.fond_carte(CAPTURES / "carte.jpg", (centre[0] - 200, centre[1] - 100), demi, lumiere, flou), titre)

    def pos(self, p):
        return tuple(c.COTE / 2 * (1 + (v - m) / self.demi) for v, m in zip(p, self.centre))

    def rayon_carte(self, pixels):
        return pixels / self.demi * c.COTE / 2 / self.rayon

    def trajet(self, points, couleur=c.OR, ep=9):
        pts = [self.pos(p) for p in points]
        self.calque(lambda d: d.line(pts, fill=(0, 0, 0, 255), width=ep + 7, joint="curve"))
        self.calque(lambda d: d.line(pts, fill=(*couleur, 255), width=ep, joint="curve"))
        self.fleche(points[-2], points[-1], couleur, ep)

    def runes(self, allumees=(), taille=5.5):
        for i, r in enumerate(RUNES):
            on = i in allumees
            self.cercle(r, self.rayon_carte(taille), (*CYAN, 235) if on else (70, 60, 55, 235), c.BLANC if on else (170, 170, 170), 5)

    def murs(self):
        for y in (330, 362, 394):
            (u, v), (_, w) = self.pos((452, y - 11)), self.pos((452, y + 11))
            self.calque(lambda d: d.rectangle((u - 11, v, u + 11, w), fill=(150, 150, 160, 255), outline=(20, 20, 20), width=4))

    def groupe(self, x, y, k=.9, couleur=c.BLEU, e=6):
        for dx, dy in ((-e, e), (e, e), (0, -e * .4)):
            self.joueur((x + dx, y + dy), couleur, k)


def arene(titre="", demi=88, centre=(432, 358)):
    return Carte(centre, demi, titre)


# Trajet : deux moitiés de la carte
a = Carte((800, 1300), 480, "1. Du camp à la porte naine", .75, .6)
b = Carte((800, 620), 480, "2. Des ruines à la forge", .75, .6)
a.trajet([(1160, 1625), (1080, 1705), (960, 1695), (850, 1640), (745, 1565), (610, 1475), (530, 1395), (535, 1310), (610, 1230),
          (740, 1150), (850, 1095), (870, 1010), (790, 975), (690, 975), (600, 988), (520, 978), (440, 975), (405, 915)])
b.trajet([(405, 915), (430, 840), (470, 765), (590, 740), (700, 685), (835, 690), (885, 760), (1000, 750), (1090, 690),
          (1140, 600), (1010, 560), (900, 535), (885, 440), (850, 345), (690, 350), (560, 352), (490, 360)])
for p, tours, toniques, rivaux in (
        (a, ((1006, 1525), (529, 1558)), ((1137, 1475), (542, 991)), ((876, 1047),)),
        (b, ((521, 701), (717, 605), (819, 403)), ((882, 401),), ((1068, 657),))):
    for lettre, points, couleur in (("V", tours, c.VERT), ("N", toniques, c.BLEU), ("C", rivaux, c.ROUGE)):
        for q in points:
            p.jeton(lettre, q, 27, couleur)
a.texte("Camp de la troupe", 760, 700, 24)
a.texte("Porte naine", 215, 90, 24)
b.texte("Porte naine", 215, 780, 24)
b.texte("Forge thermique", 175, 110, 24, c.OR)
b.tete(*FORGERON, BOSS, 70, c.ROUGE)
b.jeton("P", (545, 352), 25, c.JAUNE)
c.bande([a, b], SORTIE / "schema-trajet.jpg", "V : Vishen   N : Nicabar   C : Cinder   P : pont   Tracé approximatif", 1200)

# Arène
p = arene()
p.runes()
p.tete(*FORGERON, BOSS, 150, c.ROUGE)
p.tete(*TANK, CHAR, 110, c.OR)
p.groupe(500, 338)
p.texte("Forgeron dans la lave", 245, 610, 26, c.ROUGE)
p.texte("Tank", 680, 555, 26, c.OR)
p.texte("Escouade", 800, 262, 26, c.BLEU)
p.texte("Quatre runes, deux par côté", 450, 830, 26, CYAN)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Places approximatives", 760)

# Salve : runes puis murs
a = arene("1. Deux runes s'allument : un joueur sur chacune")
b = arene("2. Salve : derrière les murs")
a.runes((0, 3), 8)
for i in (0, 3):
    a.joueur(RUNES[i], c.VERT, .6)
a.icone(CAPTURES / "portail-de-flammes.jpg", (472, 302), 90, c.OR)
a.texte("Portail à détruire", 655, 235, 24, c.OR)
b.runes()
b.murs()
for y in (330, 362, 394):
    b.fleche((412, 355 + (y - 355) * .5), (444, y), (255, 130, 40), 10)
for y in (330, 394):
    b.groupe(474, y, .75, c.BLEU, 4)
for p in (a, b):
    p.tete(*FORGERON, BOSS, 130, c.ROUGE)
    p.tete(*TANK, CHAR, 95, c.OR)
a.groupe(494, 385, .75, c.BLEU, 4)
c.bande([a, b], SORTIE / "schema-salve.jpg", "Runes choisies et murs : exemple, places supposées", 1100)

# Bombes puis barre
a = arene("3. Bombes : s'écarter les uns des autres et du tank")
b = arene("4. Barre : harponner, puis tout donner")
for q in ((452, 318), (480, 310), (505, 334), (505, 390), (482, 414), (450, 406)):
    a.cercle(q, a.rayon_carte(11), ORANGE, c.OR, 5)
    a.joueur(q, k=.8)
b.fleche(CHAR, (412, 357), CYAN, 9)
b.icone(HARPON, (440, 338), 70, CYAN)
b.groupe(496, 334, .75, c.BLEU, 4)
b.groupe(496, 392, .75, c.BLEU, 4)
for p in (a, b):
    p.tete(*FORGERON, BOSS, 130, c.ROUGE)
    p.tete(*TANK, CHAR, 95, c.OR)
c.bande([a, b], SORTIE / "schema-bombes-et-barre.jpg", "Places et tailles approximatives", 1100)

# Signaux
p = arene(demi=60)
for y, x in ((324, 452), (343, 458), (376, 458), (394, 452)):
    p.fleche((405, 355 + (y - 355) * .45), (x, y), (255, 130, 40), 20)
p.tete(*FORGERON, (395, 358), 230, c.ROUGE)
p.joueur((468, 358), k=2.2)
c.signal(p, SORTIE / "signal-salve-en-fusion.jpg")

p = arene(demi=60, centre=(482, 358))
for x in (454, 512):
    p.cercle((x, 356), p.rayon_carte(23), ORANGE, c.OR, 16)
    p.joueur((x, 356), k=2.4)
c.signal(p, SORTIE / "signal-bombe-incendiaire.jpg")

p = arene(demi=60)
p.tete(*FORGERON, (418, 362), 300, c.ROUGE)
p.fleche((472, 366), (443, 363), CYAN, 18)
p.icone(HARPON, (472, 367), 130, CYAN)
p.barre()
c.signal(p, SORTIE / "signal-barre-de-defiance.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "forgeron.jpg", SORTIE / "portrait-forgeron-ancestral.jpg", 560, (.22, .04, .82, .88))
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 760)
c.capture(CAPTURES / "jet-de-feu.jpg", SORTIE / "capture-jet-de-feu.jpg", 760)
c.capture(CAPTURES / "tank.jpg", SORTIE / "capture-tank.jpg", 400)
c.capture(CAPTURES / "rune-allumee.jpg", SORTIE / "capture-rune-allumee.jpg", 340)
c.capture(CAPTURES / "portail-de-flammes.jpg", SORTIE / "capture-portail-de-flammes.jpg", 340)
c.capture(CAPTURES / "portail-des-brumes.jpg", SORTIE / "capture-portail-des-brumes.jpg", 340)
c.capture(CAPTURES / "orbe-de-defi.jpg", SORTIE / "capture-orbe-de-defi.jpg", 400)
