#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Temple des moissons.

    python3 fiches/strikes/end-of-dragons/temple-des-moissons/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1437 (étage 71, niveau 7, un pixel par unité de continent, soit 24 unités du
jeu). L'extrait `carte.png` commence au point (34050, 104480) du continent. Le nord est en haut.
Repère des panneaux : unités du jeu depuis le centre de la plateforme, dont le rayon vaut environ 1440. Tailles et
points cardinaux : Elite Insights, wiki et Hardstuck. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
CARTE, CENTRE, R = CAPTURES / "carte.png", (125.5, 127.75), 1440


def t(nom, *repere):
    return CAPTURES / f"{nom}.jpg", repere


SOO, JOR = t("soo-won", .6, .575, .2), t("jormag", .56, .27, .24)
PRI, KRA = t("primordius", .49, .41, .36), t("kralkatorrik", .5, .53, .32)
MOR, ZHA = t("mordremoth", .5, .65, .35), t("zhaitan", .54, .26, .22)
CHR, DRA = t("chronomancien", .7, .56, .22), t("dragonne", .74, .87, .2)
GEA, AMA = t("geant", .47, .17, .16), t("amalgame", .54, .46, .3)
OBL, GOL = t("obliterateur", .41, .24, .2), t("goliath", .65, .17, .16)
CJO, CSO = t("coeur-jormag", .5, .45, .4), t("coeur-soo-won", .5, .45, .4)
FON = t("fondeur", .5, .4, .3)
ORANGE, ROUGES, VERTS = (255, 150, 40, 110), (255, 60, 60, 110), (70, 220, 90, 120)
GLACE, POISON, VIDE = (110, 210, 255, 120), (120, 170, 60, 150), (40, 0, 15, 200)
BOSS = (0, -1130)       # d'après la morsure de Primordius dans Elite Insights


class Plan(c.Panneau):
    """Panneau dont les positions sont en unités du jeu."""

    def __init__(self, titre="", lumiere=.55, demi=71, unite=1704 / 450, decalage=0):
        super().__init__(c.fond_carte(CARTE, CENTRE, demi, lumiere, 1), titre, 1 / unite, decalage)

    def polygone(self, pts, fond, bord=None, ep=6):
        q = [self.pos(x) for x in pts]
        self.calque(lambda d: d.polygon(q, fill=fond, outline=bord, width=ep))

    def rect(self, x0, y0, x1, y1, fond=ORANGE, bord=c.OR, ep=6):
        self.polygone([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fond, bord, ep)

    def cone(self, p, r, vers, angle, fond=ORANGE, bord=c.OR, ep=6):
        self.polygone([p] + [(p[0] + x, p[1] + y) for x, y in
                             (c.pol(r, vers - angle / 2 + angle * i / 30) for i in range(31))], fond, bord, ep)

    def groupe(self, m, n, k=.75, pas=130):
        for i in range(n):
            self.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)

    def orbe(self, p=(0, 0), r=330):
        """Orbe du Vide et zone qui grandit autour."""
        self.cercle(p, r, VIDE, (255, 60, 60), 5)
        self.cercle(p, 70, (120, 60, 170, 255), c.BLANC, 3)

    def flot(self, a, b, couleur, ep):
        q = [self.pos(a), self.pos(b)]
        self.calque(lambda d: d.line(q, fill=couleur, width=ep))


# Arène
p = Plan(lumiere=.9)
p.orbe()
for q in ((0, 1150), (1150, 0), (-1150, 0)):
    p.cercle(q, 130, VIDE, c.VIOLET, 5)
p.cercle((0, -1010), 100, VIDE, c.VIOLET, 5)
p.tete(*SOO, (0, -1330), 120, c.ROUGE)
p.groupe((-420, -1000), 6)
p.texte("N", 450, 28, 26)
p.texte("Orbe du Vide\npendant les dragons", 450, 330, 23, c.ROUGE)
p.texte("Violet : quatre orbes\npendant les purifications", 450, 235, 23, c.VIOLET)
p.texte("Escouade", 235, 660, 23, c.BLEU)
p.texte("Dragon", 610, 800, 23, c.ROUGE)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Places approximatives", 700)

# Purifications
a, b, d = Plan("1. Pousser depuis l'opposé"), Plan("2. Mage avant le dernier cercle"), Plan("3. Dragonne devant le premier")
for q in (a, b, d):
    q.cercle((700, -700), 280, (255, 255, 255, 110), c.BLANC)
    q.jeton("1", (700, -700), 34, c.BLANC)
    q.fleche((190, -190), (440, -440), c.JAUNE, 11)
a.tete(*CJO, (0, 0), 110, c.BLEU)
a.groupe((-260, 420), 3, .9)
a.texte("La sphère fuit celui qui la frappe", 450, 850, 24, c.JAUNE)
for q in ((1050, -300), (420, -1080), (1000, -900)):
    a.tete(*FON, q, 62, c.ROUGE)
a.texte("Fondeurs", 720, 480, 22, c.ROUGE)
b.jeton("", (0, 0), 52, c.VERT)
b.cercle((-700, 700), 280, (255, 255, 255, 110), c.BLANC)
b.tete(*CHR, (-560, 560), 115, c.ROUGE)
b.groupe((-860, 420), 5, .8)
b.fleche((520, -330), (-280, 390), c.BLANC, 7)
b.texte("Dernier\ncercle", 170, 170, 23)
d.tete(*CSO, (0, 0), 110, c.BLEU)
d.tete(*DRA, (420, -420), 125, c.ROUGE)
d.groupe((100, -760), 6, .8)
d.texte("La tuer avant de pousser", 450, 850, 24, c.JAUNE)
c.bande([a, b, d], SORTIE / "schema-purifications.jpg", "Nord en haut. Places approximatives", 1500)

# Primordius
a, b = Plan("1. Mâchoires : fuir au nord, écartés"), Plan("2. Coup de menton : coller le bord est")
a.cercle((-9, -1129), 1450, ORANGE, c.OR)
a.orbe()
a.tete(*PRI, BOSS, 130, c.ROUGE)
for x, y in ((-1000, 640), (-690, 880), (-330, 1060), (60, 1130), (440, 1010), (800, 800), (1060, 540)):
    a.cercle((x, y), 170, ORANGE, c.OR, 4)
    a.joueur((x, y), k=.75)
b.cercle((-60, -1129), 580, ORANGE, c.OR)
b.orbe()
b.tete(*PRI, BOSS, 130, c.ROUGE)
b.groupe((690, -920), 6, .75, 110)
b.texte("Abri au contact", 660, 610, 24, c.BLEU)
c.bande([a, b], SORTIE / "schema-primordius.jpg", "Tailles : Elite Insights. Joueurs : exemple", 1100)

# Kralkatorrik
a, b = Plan("1. Deux rayons : rester au milieu"), Plan("2. Un rayon : passer sur un côté")
for x in (-700, 700):
    a.rect(x - 350, -1450, x + 350, 1450)
b.rect(-350, -1450, 350, 1450)
for q in (a, b):
    q.orbe()
    q.tete(*KRA, BOSS, 125, c.ROUGE)
a.groupe((0, -760), 6, .75, 120)
b.groupe((-600, -920), 6, .75, 120)
for x in (520, 760):
    b.joueur((x, 180), k=.8, couleur=c.VIOLET)
b.cercle((640, 180), 300, ROUGES, c.ROUGE)
b.texte("Bassins, loin du groupe", 640, 300, 23, c.ROUGE)
c.bande([a, b], SORTIE / "schema-kralkatorrik.jpg", "Largeur des rayons : Elite Insights. Écart entre les deux : supposé", 1100)

# Mordremoth et Zhaitan
a, b = Plan("Mordremoth : s'étaler le long du bord"), Plan("Zhaitan : géants tués au nord")
for r in (480, 800, 1120):
    a.cercle((0, 0), r, None, c.BLANC, 9)
a.orbe()
a.tete(*MOR, BOSS, 125, c.ROUGE)
for z in (188, 209, 230, 251, 289, 310, 331, 352):
    q = c.pol(1270, z)
    a.cercle(q, 215, ORANGE, c.OR, 4)
    a.joueur(q, k=.75)
a.texte("Sauter chaque onde\nface au centre", 450, 225, 24)
b.cercle((-9, -1129), 1720, (255, 80, 60, 70), c.ROUGE)
b.orbe()
b.tete(*ZHA, BOSS, 125, c.ROUGE)
b.cercle((-1000, -350), 330, ORANGE, c.OR)
for x in (-190, 0, 190):
    b.tete(*GEA, (x, 830), 78, c.ROUGE)
b.groupe((0, 1180), 9, .7, 120)
b.texte("Rouge : le Cri", 660, 620, 23, c.ROUGE)
b.texte("Frappe d'aile", 175, 640, 23, c.OR)
c.bande([a, b], SORTIE / "schema-mordremoth-zhaitan.jpg", "Portée du Cri et place de la Frappe d'aile : approximatives", 1100)

# Soo-Won
a, b = Plan("1. Coup de griffe : abri au sud-ouest"), Plan("2. Coup de queue : bassins au nord")
O = (250, -1230)
a.cone(O, 1060, 99.6, 145, ROUGES, c.ROUGE)
for z in (40, 62, 84, 106, 128, 150):
    v = c.pol(1120, z)
    w = c.pol(1700, z)
    if (O[0] + w[0]) ** 2 + (O[1] + w[1]) ** 2 < 1500 ** 2:
        a.fleche((O[0] + v[0], O[1] + v[1]), (O[0] + w[0], O[1] + w[1]), c.OR, 8)
a.tete(*SOO, BOSS, 115, c.ROUGE)
a.groupe((-560, -1190), 2, .7, 130)
for z in (40, 84, 128):
    q = c.pol(1190, z)
    q = (O[0] + q[0], O[1] + q[1])
    a.cercle(q, 215, ORANGE, c.OR, 4)
    a.joueur(q, k=.75)
a.texte("Écartés, au pied des flèches", 450, 200, 24, c.BLEU)
b.rect(-1450, -375, 1450, 375, ROUGES, c.ROUGE)
b.tete(*SOO, BOSS, 115, c.ROUGE)
b.groupe((-430, -900), 6, .75, 120)
for q in ((-500, 1030), (-300, 1080)):
    b.cercle(q, 300, ROUGES, c.ROUGE)
    b.joueur(q, k=.8, couleur=c.VIOLET)
b.texte("Queue, puis onde à sauter", 450, 450, 25, c.ROUGE)
c.bande([a, b], SORTIE / "schema-soo-won.jpg", "Tailles : Elite Insights. Place exacte de la griffe et de la queue : approximative", 1100)

# Amalgame du Vide
p = Plan("Deux groupes, un de chaque côté")
p.fleche((-150, 0), (-640, 0), c.JAUNE, 11)
p.fleche((150, 0), (640, 0), c.JAUNE, 11)
p.tete(*AMA, (0, 0), 170, c.ROUGE)
p.groupe((-900, 60), 5, .95, 150)
p.groupe((900, 60), 5, .95, 150)
p.texte("L'orbe part vers un groupe : l'autre arrête de frapper", 450, 660, 24, c.JAUNE)
p.texte("Jamais jusqu'au bord", 450, 180, 24, c.ROUGE)
c.bande([p], SORTIE / "schema-amalgame.jpg", "Axe est-ouest : exemple", 700)

# Mode défi : cercles verts
VERT = {"Jormag": ((-900, 200), (900, 200), (330, -760)), "Primordius": ((-960, 640), (60, 1080), (900, 720)),
        "Zhaitan": ((-800, 760), (800, 760), (-60, -790)), "Soo-Won": ((820, 760), (1010, -330), (330, -830))}
ps = []
for (nom, qs), tete in zip(VERT.items(), (JOR, PRI, ZHA, SOO)):
    p = Plan(nom)
    p.orbe(r=500)
    p.tete(*tete, BOSS, 115, c.ROUGE)
    for q in qs:
        p.cercle(q, 200, VERTS, c.VERT, 8)
        for x in (-85, 85):
            p.joueur((q[0] + x, q[1]), k=.75)
    ps.append(p)
c.bande(ps, SORTIE / "schema-mode-defi.jpg", "Points cardinaux : Elite Insights et Hardstuck. Distance au centre : approximative", 1800)


# Signaux : positions en pixels depuis le centre du cadre
def fond():
    return Plan(lumiere=.5, demi=45, unite=1, decalage=25)


def signal(p, nom):
    c.signal(p, SORTIE / f"signal-{nom}.jpg")


p = fond()
p.cercle((-60, 0), 260, VIDE, (255, 50, 50), 12)
p.cercle((-60, 0), 60, (130, 70, 190, 255), c.BLANC, 6)
p.joueur((330, 0), k=2)
signal(p, "influence-du-vide")

p = fond()
for q in ((-270, 60), (0, -90), (270, 60)):
    p.cercle(q, 130, ORANGE, c.OR, 14)
    p.joueur(q, k=1.9)
signal(p, "expulsion-ciblee")

p = fond()
p.cercle((-190, 0), 190, ROUGES, c.ROUGE, 14)
for x in (-250, -130):
    p.joueur((x, 0), k=1.9)
p.cercle((240, 0), 170, (200, 20, 30, 210), c.ROUGE, 10)
signal(p, "bassin-du-vide")

p = fond()
for r in (190, 290):
    p.cercle((0, 0), r, None, c.BLANC, 22)
p.tete(*CJO, (0, 0), 230, c.BLEU)
signal(p, "decharge-magique")

p = fond()
for x in (-230, 0, 230):
    p.flot((x - 90, -270), (x + 90, 270), (*GLACE[:3], 190), 90)
p.joueur((-115, -60), k=2)
signal(p, "souffle-de-jormag")

p = fond()
p.cercle((0, 0), 285, GLACE, c.BLANC, 6)
p.cercle((0, 0), 165, ORANGE, c.OR, 14)
signal(p, "meteore-de-givre")

p = fond()
p.ecran((255, 210, 40))
for z in range(0, 360, 60):
    p.fleche(c.pol(250, z), c.pol(110, z), (110, 210, 255), 16)
p.joueur((0, 0), k=2)
signal(p, "etreinte-de-jormag")

p = fond()
p.cercle((0, -330), 520, ORANGE, c.OR, 14)
p.tete(*PRI, (0, -120), 270, c.ROUGE)
for s in (-1, 1):
    p.joueur((330 * s, 210), k=1.8)
signal(p, "machoires-de-destruction")

p = fond()
p.cercle((-90, -40), 240, ORANGE, c.OR, 14)
p.tete(*PRI, (-90, -40), 230, c.ROUGE)
p.joueur((290, -60), k=2.2)
signal(p, "coup-de-menton")

p = fond()
for x in (-250, 250):
    p.rect(x - 125, -300, x + 125, 300, ORANGE, c.OR, 12)
p.tete(*KRA, (0, -160), 200, c.ROUGE)
p.joueur((0, 90), k=2.2)
signal(p, "rayon-stigmatise")

p = fond()
for q in ((-280, 110), (-90, -90), (120, 120), (290, -70)):
    p.cercle(q, 105, ORANGE, c.OR, 12)
    p.cercle(q, 38, (190, 80, 230, 255), c.BLANC, 5)
signal(p, "barrage-de-cristaux")

for nom, bord in (("rugissement-empoisonne", c.OR), ("deluge-putride", c.ROUGE)):
    p = fond()
    for q in ((-310, 170), (-110, 60), (110, 180), (310, 60), (-310, -90), (-90, -170), (130, -60)):
        p.cercle(q, 85, POISON, bord, 10)
    p.joueur((310, -140), k=2)
    signal(p, nom)

p = fond()
for r in (130, 270, 400):
    p.cercle((0, 0), r, None, c.BLANC, 20)
p.tete(*MOR, (0, 0), 200, c.ROUGE)
signal(p, "onde-de-choc")

p = fond()
p.cercle((0, 0), 400, (255, 90, 50, 130), c.ROUGE, 14)
p.tete(*ZHA, (0, 20), 330, c.ROUGE)
signal(p, "cri-de-zhaitan")

p = fond()
p.cercle((-200, 0), 180, ORANGE, c.OR, 14)
p.cercle((-200, 0), 85, (45, 45, 50, 255), c.OR, 10)
p.cercle((210, 0), 160, ORANGE, c.OR, 14)
p.fleche((-200, 175), (-200, 60), c.BLANC, 14)
p.fleche((210, 20), (210, 190), c.BLANC, 14)
signal(p, "emprise-de-zhaitan")

p = fond()
p.cone((40, -270), 390, 99, 145, ROUGES, c.ROUGE, 12)
for z in (55, 90, 125):
    x, y = c.pol(400, z)
    u, v = c.pol(545, z)
    p.fleche((40 + x, -270 + y), (40 + u, -270 + v), c.OR, 16)
p.tete(*SOO, (40, -210), 160, c.ROUGE)
signal(p, "coup-de-griffe")

p = fond()
for r in (170, 280):
    p.cercle((0, -60), r, None, (120, 210, 255), 18)
p.cercle((0, -60), 85, ROUGES, c.ROUGE, 12)
for z in (30, 60, 90, 120, 150):
    x, y = c.pol(290, z)
    p.cercle((x, -90 + y), 48, (110, 60, 170, 230), c.OR, 7)
signal(p, "coup-de-tsunami")

p = fond()
p.rect(-420, -100, 420, 100, ROUGES, c.ROUGE, 12)
for s in (-1, 1):
    p.fleche((0, 120 * s), (0, 270 * s), (120, 210, 255), 24)
p.texte("onde", 640, 270, 40, (120, 210, 255))
signal(p, "coup-de-queue")

p = fond()
for x in (-280, -95, 95, 280):
    p.fleche((x * .55, -250), (x, 230), c.OR, 26)
p.tete(*SOO, (0, -210), 150, c.ROUGE)
signal(p, "rayon-du-vide")

p = fond()
p.cercle((-150, 0), 140, POISON, c.OR, 10)
p.fleche((0, 0), (360, 0), c.OR, 30)
p.jeton("", (-150, 0), 85, c.VERT)
signal(p, "essaim-de-mordremoth")

p = fond()
for z in range(18, 378, 72):
    p.fleche(c.pol(110, z), c.pol(290, z), (120, 210, 255), 20)
p.tete(*CSO, (0, 0), 200, c.BLEU)
p.joueur(c.pol(260, 126), k=1.8)
signal(p, "eaux-corrompues")

p = fond()
for z in range(18, 378, 72):
    m = c.pol(175, z)
    p.flot(c.pol(90, z), m, (190, 110, 255, 255), 16)
    for s in (-22, 22):
        p.fleche(m, c.pol(310, z + s), (190, 110, 255), 12)
p.tete(*AMA, (0, 0), 200, c.ROUGE)
signal(p, "emprise-du-vide")

p = fond()
p.cercle((0, 0), 240, VERTS, c.VERT, 16)
for x in (-85, 85):
    p.joueur((x, 0), k=2.2)
for z in range(0, 360, 90):
    p.fleche(c.pol(290, z + 45), c.pol(200, z + 45), c.BLANC, 14)
signal(p, "partage-du-vide")

# Captures
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 900)
c.capture(CAPTURES / "coeur-soo-won.jpg", SORTIE / "capture-coeur-soo-won.jpg", 500)
c.capture(CAPTURES / "soo-won.jpg", SORTIE / "portrait-vide-draconique.jpg", 600)
for nom in ("jormag", "primordius", "kralkatorrik", "mordremoth", "zhaitan", "chronomancien", "dragonne", "geant",
            "obliterateur", "goliath", "amalgame"):
    c.capture(CAPTURES / f"{nom}.jpg", SORTIE / f"portrait-{nom}.jpg", 420)
