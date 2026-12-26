#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Belvédère de Kaineng.

    python3 fiches/strikes/end-of-dragons/belvedere-de-kaineng/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1451 (étage 73, niveau 7, un pixel par unité de continent, soit 24 unités du
jeu). L'extrait `carte.png` commence au point (25830, 99844) du continent. Il est tourné pour que la plateforme de Li
soit en haut : c'est ce que voit l'escouade en arrivant, et les deux plateformes deviennent des rectangles droits.
Repère des panneaux : unités du jeu depuis le centre de la plateforme, x vers la droite, y vers Li. Taille des
attaques : Elite Insights et wiki. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
LI = (CAPTURES / "li.jpg", (.5, .17, .16))
EXEC = (CAPTURES / "executeur.jpg", (.54, .33, .2))
LAME = (CAPTURES / "lamesprit.jpg", (.51, .22, .18))
RITU = (CAPTURES / "ritualiste.jpg", (.48, .29, .22))
MECH = (CAPTURES / "mech.jpg", (.48, .3, .3))
TIR = (CAPTURES / "tireuse.jpg", (.5, .2, .2))
ORANGE, ROUGES, VERTS = (255, 150, 40, 110), (255, 60, 60, 110), (70, 220, 90, 110)
BAS, HAUT = (195, 146), (125, 197)      # centres des plateformes, en pixels de carte.png
VERS_LI, DROITE = (-.802, .597), (-.597, -.802)
DEMI_BAS, DEMI_HAUT = (890, 700), 485   # demi-côtés, en unités du jeu
SOURCE = c.Image.open(CAPTURES / "carte.png").convert("RGB")


def fond_tourne(centre, unite, lumiere):
    """Carré de carte tourné ; 300 pixels du panneau valent `unite` unités du jeu."""
    s = unite / 300 / 24
    (rx, ry), (ux, uy), m = DROITE, VERS_LI, c.COTE / 2
    coef = (rx * s, -ux * s, centre[0] - rx * s * m + ux * s * m, ry * s, -uy * s, centre[1] - ry * s * m + uy * s * m)
    im = SOURCE.transform((c.COTE, c.COTE), c.Image.AFFINE, coef, c.Image.BICUBIC, fillcolor=(60, 60, 60))
    return im.point(lambda v: int(v * lumiere)).convert("RGBA")


class Plan(c.Panneau):
    """Panneau dont les positions sont en unités du jeu."""

    def __init__(self, centre, unite, titre="", lumiere=.6):
        super().__init__(fond_tourne(centre, unite, lumiere), titre, rayon=300 / unite, decalage=0)

    def ligne(self, pts, couleur, ep):
        q = [self.pos(x) for x in pts]
        self.calque(lambda d: d.line(q, fill=couleur, width=ep, joint="curve"))

    def polygone(self, pts, fond, bord=None, ep=6):
        q = [self.pos(x) for x in pts]
        self.calque(lambda d: d.polygon(q, fill=fond, outline=bord, width=ep))

    def cone(self, p, r, vers, angle, fond=ORANGE, bord=c.OR, ep=6):
        self.polygone([p] + [(p[0] + x, p[1] + y) for x, y in
                             (c.pol(r, vers - angle / 2 + angle * i / 30) for i in range(31))], fond, bord, ep)

    def groupe(self, m, n, k=.8, pas=60):
        for i in range(n):
            self.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)


def haut(titre="", lumiere=.6):
    return Plan(HAUT, 400, titre, lumiere)


def bas(titre="", lumiere=.6):
    return Plan(BAS, 720, titre, lumiere)


C = 330     # distance d'un coin à chaque axe, sur la plateforme de Li
FG, FD, EG, ED = (-C, C), (C, C), (-C, -C), (C, -C)     # fond ou entrée, gauche ou droite

# Les deux plateformes
p = Plan((160, 171), 1230, lumiere=.95)
DY = 1035    # moitié de l'écart entre les deux centres
for y, (a, b), coul in ((-DY, DEMI_BAS, c.OR), (DY, (DEMI_HAUT, DEMI_HAUT), c.ROUGE)):
    p.polygone([(-a, y - b), (a, y - b), (a, y + b), (-a, y + b)], (*coul, 30), coul)
p.fleche((0, -250), (0, 480), c.JAUNE, 14)
p.tete(*LI, (0, DY), 130, c.ROUGE)
p.texte("Plateforme haute : ministre Li\n100 à 66 %, 66 à 33 %, 33 à 0 %", 450, 40, 24, c.ROUGE)
p.texte("Tyrolienne", 560, 420, 24, c.JAUNE)
for x, y, t in ((-500, 330, LAME), (0, 330, EXEC), (500, 330, RITU), (-300, -330, MECH), (300, -330, TIR)):
    p.tete(*t, (x, -DY + y), 105, c.OR)
p.texte("Premier groupe : 66 %", 450, 702, 22, c.OR)
p.texte("Second groupe : 33 %", 450, 862, 22, c.OR)
p.texte("Départ", 700, 862, 22)
p.fleche((1080, 420), (1080 + .802 * 420, 420 - .597 * 420), c.BLANC, 8)
p.texte("Nord", 800, 445, 22)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle, tournée", 700)

# Li, phase 1
a, b = haut("1. Vague : rester dans son dos"), haut("2. Déchaînement : les numéros d'un côté")
a.cone(FG, 1000, -45, 160)
a.tete(*LI, FG, 110, c.ROUGE)
a.groupe((-420, 455), 3, .8, 65)
a.joueur((-470, 330), k=.8)
a.texte("Le cône s'arrête à son dos", 590, 640, 24, c.OR)
b.tete(*LI, (0, 0), 110, c.ROUGE)
for i, q in enumerate(((-370, 180), (0, 390), (370, 180)), 1):
    b.ligne([(0, 0), q], (255, 190, 90, 150), 26)
    b.cercle(q, 95, ORANGE, c.OR)
    b.joueur(q, k=.8)
    b.jeton("I" * i, (q[0], q[1] + 95), 25, c.OR)
b.tete(*LI, (0, 0), 110, c.ROUGE)
b.groupe((0, -330), 6)
b.texte("Le groupe, côté tyrolienne", 450, 860, 24, c.BLEU)
c.bande([a, b], SORTIE / "schema-phase-1.jpg", "Vu depuis la tyrolienne. Positions des joueurs : exemple", 1100)

# Lieutenants, phase 2
a = bas("1. Séparer l'Exécuteur du Lamesprit")
b, d = bas("2. Quatre esprits : dans un coin"), bas("3. Deux esprits : au bord, ou dessous")
a.tete(*RITU, (-90, 440), 100, c.VIOLET)
a.tete(*LAME, (150, 400), 100, c.ROUGE)
a.groupe((30, 230), 7, .75, 100)
a.joueur((330, 400), k=.9, couleur=c.VIOLET)
a.tete(*EXEC, (560, -420), 100, c.ROUGE)
a.joueur((740, -560), k=.9, couleur=c.VIOLET)
a.fleche((400, 230), (520, -210), c.JAUNE, 7)
a.fleche((520, -210), (400, 230), c.JAUNE, 7)
a.texte("Violet : joueurs fixés", 250, 740, 24, c.VIOLET)
for q in ((0, 470), (0, -470), (520, 0), (-520, 0)):
    b.cercle(q, 380, ORANGE, c.OR)
    b.jeton("E", q, 28, c.VIOLET)
for x in (-1, 1):
    for y in (-1, 1):
        b.cercle((800 * x, 610 * y), 85, VERTS, c.VERT)
b.groupe((-800, 640), 3, .7, 70)
for x in (-450, 450):
    d.cercle((x, 0), 500, ORANGE, c.OR)
    d.cercle((x, 0), 100, VERTS, c.VERT)
for y in (-620, 620):
    d.polygone([(-860, y - 60), (860, y - 60), (860, y + 60), (-860, y + 60)], VERTS, c.VERT)
d.groupe((0, 620), 3, .7, 90)
c.bande([a, b, d], SORTIE / "schema-phase-2.jpg", "Plateforme de Li en haut. Place des esprits : supposée", 1500)

# Li, phases 3 et 5
a, b = haut("66 à 33 % : Vague, puis Expulsion"), haut("Sous 33 % : le cercle vert dans son dos")
for p in (a, b):
    p.cone(FG, 1000, -45, 160, (255, 150, 40, 50))
VISES = ((-420, -60), (-140, -120), (60, 60), (110, 330), (330, -100))
for p, qs in ((a, VISES), (b, VISES)):
    for q in qs:
        p.cercle(q, 115, ORANGE, c.OR)
        p.joueur(q, k=.8)
b.cercle((-420, 430), 180, VERTS, c.VERT)
for p in (a, b):
    p.tete(*LI, FG, 100, c.ROUGE)
    p.groupe((-420, 465), 3, .7, 60)
for q in VISES[:3]:
    x, y = q[0] + 420, q[1] - 430
    n = (x * x + y * y) ** .5
    b.fleche((q[0] - x / n * 60, q[1] - y / n * 60), (q[0] - x / n * 190, q[1] - y / n * 190), c.VERT, 7)
a.texte("Les cinq visés s'écartent,\npuis esquivent la Vague", 560, 780, 24, c.OR)
b.texte("Expulsion passée :\ncourir dans le vert", 560, 780, 24, c.VERT)
c.bande([a, b], SORTIE / "schema-phase-3.jpg", "Coin du fond à gauche, vu depuis la tyrolienne. Positions : exemple", 1100)

# Mech et tireuse, phase 4
a, b = bas("1. Le Mech tourné à l'opposé du groupe"), bas("2. Tir vert : le groupe dans le cercle")
a.cone((0, 0), 480, 0, 75)
a.tete(*MECH, (0, 0), 130, c.ROUGE)
a.joueur((250, 0), k=1, couleur=c.VIOLET)
a.groupe((-250, 60), 8, .75, 90)
a.tete(*TIR, (-560, 60), 95, c.ROUGE)
a.texte("Tank", 640, 400, 24, c.VIOLET)
a.texte("Dos du Mech : à l'abri du Canon", 330, 640, 24, c.BLEU)
b.tete(*MECH, (0, 0), 130, c.ROUGE)
b.tete(*TIR, (780, 760), 95, c.ROUGE)
b.ligne([(740, 720), (240, 330)], (90, 255, 120, 220), 9)
b.cercle((200, 300), 180, VERTS, c.VERT)
b.groupe((200, 350), 7, .7, 85)
b.fleche((560, 380), (800, 620), c.JAUNE, 10)
b.joueur((500, 360), k=.9)
b.texte("Perchoir, par\nla tyrolienne", 760, 380, 24, c.JAUNE)
b.texte("Après l'explosion du cercle,\nun ou deux joueurs montent\nbriser la barre", 450, 700, 24, c.JAUNE)
c.bande([a, b], SORTIE / "schema-phase-4.jpg", "Place de la tireuse : exemple (sept perchoirs)", 1100)

# Mode défi : tour des coins
a, b = haut("66 à 33 % : tour horaire"), haut("Sous 33 % : tour antihoraire")
for p, ordre, txt in ((a, (FG, FD, ED, EG), ("2 verts", "écartement", "2 verts", "écartement")),
                      (b, (FG, EG, ED, FD), ("écartement\net numéros", "écartement\net 2 verts", "2 verts\net numéros",
                                             "écartement\net 2 verts"))):
    for i, q in enumerate(ordre):
        n = ordre[(i + 1) % 4] if i < 3 else (0, 0)
        p.fleche((q[0] + (n[0] - q[0]) * .3, q[1] + (n[1] - q[1]) * .3), (q[0] + (n[0] - q[0]) * .7, q[1] + (n[1] - q[1]) * .7), c.JAUNE, 9)
    for i, q in enumerate(ordre, 1):
        p.jeton(str(i), q, 32, c.OR)
        x, y = p.pos(q)
        p.texte(txt[i - 1], x, y + (85 if q[1] < 0 else -80), 24)
    p.jeton("5", (0, 0), 32, c.OR)
a.texte("numéros", 450, 520, 24)
b.texte("écartement, vert\net numéros, 2 fois", 450, 535, 24)
c.bande([a, b], SORTIE / "schema-mode-defi.jpg", "Tyrolienne en bas. Mécaniques du mode défi à chaque arrêt de Li", 1100)


# Signaux
def fond():
    return haut(lumiere=.5)


p = fond()
p.cone((0, -220), 900, 90, 160, ORANGE, c.OR, 14)
p.tete(*LI, (0, -220), 200, c.ROUGE)
p.joueur((-330, -270), k=2)
c.signal(p, SORTIE / "signal-vague.jpg")

p = fond()
p.fleche((-250, 0), (430, 0), c.ROUGE, 44)
p.tete(*LI, (-330, 0), 220, c.ROUGE)
c.signal(p, SORTIE / "signal-ruee.jpg")

p = fond()
p.ecran((255, 160, 50))
for i, x in enumerate((-300, 0, 300), 1):
    p.joueur((x, -130), k=2.1)
    p.jeton("I" * i, (x, 70), 58, c.OR)
c.signal(p, SORTIE / "signal-dechainement.jpg")

p = fond()
for q in ((-290, 60), (0, -80), (290, 60)):
    p.cercle(q, 135, ORANGE, c.OR, 14)
    p.joueur(q, k=1.9)
c.signal(p, SORTIE / "signal-expulsion.jpg")

p = fond()
p.cercle((0, 0), 300, VERTS, c.VERT, 16)
for q in ((-130, 60), (130, 60), (0, -120)):
    p.joueur(q, k=2)
c.signal(p, SORTIE / "signal-destruction-partagee.jpg")

p = fond()
A, B, G, H = (-420, 270), (420, 270), (420, -270), (-420, -270)
for coul, ep in (((255, 90, 30, 255), 44), ((255, 200, 60, 255), 16)):
    p.ligne([A, B, H, G, A], coul, ep)
p.tete(*EXEC, (0, 0), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-justice-precipitee.jpg")

p = fond()
p.cercle((0, 0), 270, ROUGES, c.ROUGE, 16)
p.tete(*EXEC, (0, 0), 260, c.ROUGE)
for s in (-1, 1):
    p.joueur((420 * s, -20), k=2)
c.signal(p, SORTIE / "signal-ordre-tonitruant.jpg")

p = fond()
for z in range(30, 390, 60):
    q = c.pol(290, z)
    p.fleche(c.pol(170, z), c.pol(420, z), c.BLANC, 14)
    p.cercle(q, 88, ROUGES, c.ROUGE, 12)
p.tete(*LAME, (0, 0), 180, c.BLANC)
c.signal(p, SORTIE / "signal-tempete-d-epees.jpg")

p = fond()
p.cercle((-265, 0), 230, ORANGE, c.OR, 14)
p.jeton("E", (-265, 0), 60, c.VIOLET)
p.cercle((265, 0), 230, ORANGE, c.OR, 14)
p.cercle((265, 0), 90, VERTS, c.VERT, 12)
p.jeton("E", (265, 0), 45, c.VIOLET)
c.signal(p, SORTIE / "signal-esprits.jpg")

p = fond()
p.cone((-330, 0), 700, 0, 75, ORANGE, c.OR, 10)
p.cone((-330, 0), 700, 0, 35, ROUGES, c.ROUGE, 10)
p.tete(*MECH, (-330, 0), 240, c.ROUGE)
c.signal(p, SORTIE / "signal-chute-de-hache.jpg")

p = fond()
p.polygone([(-330, -190), (520, -190), (520, 190), (-330, 190)], ROUGES, c.ROUGE, 14)
p.tete(*MECH, (-270, 0), 270, c.ROUGE)
p.joueur((-450, -120), k=2)
c.signal(p, SORTIE / "signal-canon-briseur-de-jade.jpg")

p = fond()
for z in range(0, 360, 90):
    for i in range(5):
        q = c.pol(170 + 62 * i, z + 20 * i)
        p.cercle(q, 30, (90, 255, 140, 230), c.BLANC, 5)
p.tete(*MECH, (0, 0), 200, c.ROUGE)
c.signal(p, SORTIE / "signal-mine-de-jade.jpg")

p = fond()
for q in ((-330, 180), (-110, 80), (-330, -90), (-60, -200)):
    p.cercle(q, 95, ORANGE, c.OR, 12)
p.cercle((300, 0), 150, (70, 255, 120, 190), c.VERT, 16)
c.signal(p, SORTIE / "signal-pluie-electrique.jpg")

for nom, coul, r, ok in (("ricochet-de-jade", (255, 150, 40, 255), 330, False), ("tir-de-laser-de-jade", (90, 255, 120, 255), 0, True)):
    p = fond()
    p.ligne([(-420, 230), (170, -70)], coul, 22)
    p.tete(*TIR, (-400, 230), 200, coul[:3])
    if r:
        p.cercle((180, -70), r, None, c.ROUGE, 12)
    p.joueur((180, -40), k=2.4)
    if ok:
        p.barre()
    c.signal(p, SORTIE / f"signal-{nom}.jpg")

p = fond()
for i in range(5):
    p.cercle((-400 + 170 * i, 230 - 115 * i), 120, ROUGES, c.ROUGE, 12)
p.cercle((330, 30), 150, ORANGE, c.OR, 14)
p.joueur((330, 40), k=2.4)
c.signal(p, SORTIE / "signal-pluie-de-lames.jpg")

# Captures
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 900)
c.capture(CAPTURES / "tireuse.jpg", SORTIE / "portrait-tireuse-d-elite.jpg", 600)
