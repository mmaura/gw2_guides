#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Cœur de l'éternité.

    python3 fiches/strikes/visions-of-eternity/coeur-de-l-eternite/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : `The Mists (area) map.jpg` du wiki (663 px), carte officielle de la plateforme. Son échelle de 24 unités du jeu
par pixel est déduite : c'est celle des cartes officielles, et la plateforme a alors la taille du plan d'Elite Insights.
Repère des panneaux : unités du jeu, centre de l'arène en 0, nord en haut. Taille et durée des attaques : Elite
Insights. Positions des joueurs et des ennemis invoqués : exemples. Dépendance : Pillow.
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
BATON = (CAPTURES / "vloxx-baton.jpg", (.5, .52, .34))
LANCE = (CAPTURES / "vloxx-lance.jpg", (.49, .47, .27))
EPEE = (CAPTURES / "vloxx-epee.jpg", (.67, .42, .27))
SEUIL = (CAPTURES / "vloxx-seuil.jpg", (.53, .56, .42))
PERCEUR = (CAPTURES / "perceur.jpg", (.5, .35, .42))
REMPART = (CAPTURES / "rempart.jpg", (.5, .35, .45))
FENDEUR = (CAPTURES / "fendeur.jpg", (.5, .4, .45))
ASPECT = (CAPTURES / "aspect-baton.jpg", (.3, .28, .3))
ORANGE, VERT, MUR = (255, 150, 40, 110), (80, 220, 90, 100), (150, 210, 255, 235)
FLAQUE, ROUGE = (60, 60, 230, 130), (255, 50, 50, 90)
CENTRE = (337, 326)                                 # milieu de la plateforme, en pixels de carte.jpg
SOURCE = c.Image.open(CAPTURES / "carte.jpg").convert("RGB")


class Arene(c.Panneau):
    """Panneau dont les positions sont en unités du jeu ; 300 pixels valent `unite` unités."""

    def __init__(self, titre="", unite=1750, lumiere=.6, centre=(0, 0)):
        k = unite / 300 * c.COTE / 2 / 24
        x, y = CENTRE[0] + centre[0] / 24, CENTRE[1] - centre[1] / 24
        im = SOURCE.transform((c.COTE, c.COTE), c.Image.EXTENT, (x - k, y - k, x + k, y + k), c.Image.BICUBIC)
        super().__init__(im.point(lambda v: int(v * lumiere)).convert("RGBA"), titre, rayon=300 / unite, decalage=0)

    def ligne(self, a, b, couleur, ep):
        q = [self.pos(a), self.pos(b)]
        self.calque(lambda d: d.line(q, fill=couleur, width=ep))

    def bande(self, a, angle, longueur, largeur, fond, bord=None):
        t = math.radians(angle)
        u, n = (math.cos(t), math.sin(t)), (-math.sin(t) * largeur / 2, math.cos(t) * largeur / 2)
        b = (a[0] + u[0] * longueur, a[1] + u[1] * longueur)
        q = [self.pos(p) for p in ((a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]),
                                   (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1]))]
        self.calque(lambda d: d.polygon(q, fill=fond, outline=bord, width=5))

    def groupe(self, m, n, k=.8, pas=190, couleur=c.BLEU):
        for i in range(n):
            self.joueur((m[0] + (i % 3 - (min(n, 3) - 1) / 2) * pas, m[1] - (i // 3) * pas), k=k, couleur=couleur)

    def vert(self, m, n, r=240):
        self.cercle(m, r, VERT, c.VERT, 6)
        ecarts = ((-105, 0), (105, 0), (0, -120)) if n == 3 else ((-70, 0), (70, 0))
        for x, y in ecarts:
            self.joueur((m[0] + x, m[1] + y), k=.75)


# Arène et placement
p = Arene()
p.secteur((0, 0), 1650, 22, 158, ORANGE, c.OR)
p.tete(*BATON, (0, 0), 130, c.ROUGE)
p.joueur((0, 800), couleur=c.VIOLET, k=1.2)
p.groupe((0, -560), 9, .9, 210)
p.texte("Joueur fixé : il oriente\nles attaques", 450, 200, 24, c.VIOLET)
p.texte("Escouade : dans le dos", 450, 720, 24, c.BLEU)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Placement : exemple", 700)

# Cercles verts
a, b = Arene("Jugement de l'éternité : 3 × 3", 1200), Arene("Sacrifice de l'ascension : 3 × 2", 1200)
for q in (a, b):
    q.tete(*BATON, (0, 250), 130, c.ROUGE)
for m in ((-820, -250), (0, -560), (820, -250)):
    a.vert(m, 3)
a.texte("Trois joueurs par cercle,\ncercles séparés", 450, 815, 26, c.VERT)
for m in ((-900, -450), (0, -900), (900, -450)):
    b.ligne((0, 250), m, (255, 220, 90, 220), 7)
    b.vert(m, 2, 150)
b.tete(*BATON, (0, 250), 130, c.ROUGE)
b.texte("Cible enchaînée et soulevée :\nse libérer, puis être deux", 450, 815, 26, c.VERT)
c.bande([a, b], SORTIE / "schema-cercles-verts.jpg", "Positions : exemple", 1100)

# Déplacements de Vloxx vers le joueur fixé
titres = ("Bâton : Orbe d'annihilation", "Lance : Charge cosmique", "Épée : Réalité tranchée")
q1, q2, q3 = (Arene(t) for t in titres)
D, F = (-900, -500), (700, 650)
AXE = math.degrees(math.atan2(F[1] - D[1], F[0] - D[0]))
for q in (q1, q2, q3):
    q.bande(D, AXE, 1850, 110, ORANGE, c.OR)
    q.joueur((F[0] + 260, F[1] + 190), couleur=c.VIOLET, k=1.2)
for r in (1150, 750):
    q1.cercle(F, r, None, (235, 235, 255), 8)
q1.cercle((-250, -33), 180, (70, 120, 255, 200), c.ROUGE, 8)
q1.fleche((-60, 100), (330, 375), c.BLANC, 10)
q1.tete(*BATON, D, 110, c.ROUGE)
q1.texte("Laisser passer l'orbe,\npuis sauter l'onde de choc", 450, 790, 28)
for i in range(7):
    q2.cercle((D[0] + i * 235, D[1] + i * 169), 160, FLAQUE, (130, 130, 255), 4)
q2.tete(*LANCE, F, 110, c.ROUGE)
q2.texte("Quitter la ligne : la traînée\nblesse pendant 10 s", 450, 790, 28)
q3.cercle(D, 220, (130, 70, 220, 160), c.VIOLET, 8)
q3.cercle(F, 220, (130, 70, 220, 160), c.VIOLET, 8)
q3.tete(*EPEE, F, 100, c.ROUGE)
for t in (100, 190, 280, 10):
    m = math.radians(t)
    q3.fleche((D[0] + 720 * math.cos(m), D[1] + 720 * math.sin(m)),
              (D[0] + 300 * math.cos(m), D[1] + 300 * math.sin(m)), c.JAUNE, 9)
q3.texte("S'éloigner du portail d'entrée,\nqui attire", 450, 790, 28)
c.bande([q1, q2, q3], SORTIE / "schema-deplacements.jpg",
        "Violet : joueur fixé. Orange : trajet annoncé au sol. Positions : exemple", 1300)

# Pause à 70, 40 et 10 %
a, b = Arene("1. Tuer les trois créatures"), Arene("2. Briser la barre, prendre les orbes")
a.cercle((0, 0), 560, ORANGE, c.OR)
a.tete(*BATON, (0, 0), 110, c.ROUGE)
a.tete(*PERCEUR, (0, 1050), 120, c.ROUGE)
for x in (-950, 950):
    a.tete(*PERCEUR, (x, -600), 80, c.OR)
a.groupe((-520, 1150), 3, .7, 190)
a.groupe((520, 1150), 3, .7, 190)
a.texte("Champion", 450, 165, 24, c.ROUGE)
a.texte("Élite", 288, 640, 22, c.OR)
a.texte("Élite", 612, 640, 22, c.OR)
b.tete(*BATON, (0, 0), 130, (90, 210, 230))
b.groupe((0, -540), 9, .8, 200)
for x, y in ((-900, 500), (800, 800), (1100, -250)):
    b.cercle((x, y), 95, (190, 90, 255, 230), c.BLANC, 5)
b.fleche((420, -430), (950, -290), c.BLANC, 9)
b.texte("Orbes violets", 290, 250, 24, c.VIOLET)
b.texte("Escouade : tous les contrôles", 450, 800, 26, c.BLEU)
c.bande([a, b], SORTIE / "schema-pause.jpg", "Exemple à 70 %. Positions des créatures et des orbes : inconnues", 1100)

# Murs de Perce-monde
p = Arene()
for t in (55, 90, 125):
    p.bande((0, 0), t, 2350, 40, MUR, c.BLANC)
p.secteur((0, 0), 1650, -157, -23, ORANGE, c.OR)
p.tete(*LANCE, (0, 0), 130, c.ROUGE)
p.joueur((0, -900), couleur=c.VIOLET, k=1.2)
p.groupe((-900, 330), 3, .8)
p.groupe((900, 330), 3, .8)
p.texte("Murs : esquiver à travers,\nou les contourner", 450, 130, 24, (150, 210, 255))
p.texte("Cône de Mille coups", 450, 760, 24, c.OR)
c.bande([p], SORTIE / "schema-perce-monde.jpg", "Direction des trois murs : exemple", 700)

# Dernière phase
p = Arene()
for x, y in ((-250, 1500), (1350, -900), (-1400, 1000)):
    p.cercle((x, y), 200, ORANGE, c.OR)
p.secteur((1500, 700), 500, 60, 240, ORANGE, c.OR)
p.tete(*SEUIL, (0, 0), 150, c.ROUGE)
for m in ((-800, -550), (0, -900), (800, -550)):
    p.vert(m, 3)
p.texte("Vloxx reste au centre", 450, 345, 24)
p.texte("Trois groupes déjà formés", 450, 730, 24, c.VERT)
c.bande([p], SORTIE / "schema-seuil.jpg", "Zones orange et cercles verts : exemple", 700)


# Signaux
def fond(unite=1000):
    return Arene(unite=unite, lumiere=.5)


p = fond()
for t in range(-60, 61, 15):
    m = math.radians(t + 90)
    for r in (480, 800):
        p.cercle((r * math.cos(m) * 1.2, r * math.sin(m) - 350), 60, (190, 90, 255, 240), c.BLANC, 5)
p.tete(*BATON, (0, -350), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-reflexion-eternelle.jpg")

p = fond(600)
p.cercle((0, 0), 440, ORANGE, c.OR, 14)
for t in range(0, 360, 60):
    m = math.radians(t)
    p.fleche((760 * math.cos(m), 540 * math.sin(m)), (330 * math.cos(m), 300 * math.sin(m)), c.VIOLET, 22)
p.joueur((0, 0), k=2.6)
c.signal(p, SORTIE / "signal-malediction-encerclante.jpg")

p = fond(1300)
for t in (50, 90, 130):
    m = math.radians(t)
    p.fleche((0, -900), (1500 * math.cos(m), -900 + 1600 * math.sin(m)), c.ROUGE, 34)
p.tete(*LANCE, (0, -850), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-perce-monde.jpg")

p = fond(1500)
p.secteur((0, -700), 1650, 22, 158, ORANGE, c.OR)
p.tete(*LANCE, (0, -700), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-mille-coups.jpg")

p = fond(420)
for x, y in ((-280, 120), (60, -120), (330, 170)):
    p.cercle((x, y), 150, ORANGE, c.OR, 12)
    p.fleche((x, y + 330), (x, y + 30), (120, 220, 255), 26)
c.signal(p, SORTIE / "signal-tempete-dechainee.jpg")

p = fond(700)
p.secteur((0, 0), 600, 45, 225, ORANGE, c.OR)
for t in (100, 170):
    m = math.radians(t)
    p.cercle((640 * math.cos(m), 500 * math.sin(m)), 95, ROUGE, c.ROUGE, 12)
    p.fleche((420 * math.cos(m), 330 * math.sin(m)), (760 * math.cos(m), 590 * math.sin(m)), c.ROUGE, 20)
p.tete(*EPEE, (0, 0), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-lame-remanente.jpg")

p = fond(600)
p.secteur((90, 60), 500, 60, 240, ORANGE, c.OR)
p.secteur((90, -60), 500, 120, 300, ORANGE, c.OR)
p.joueur((-60, 0), k=2.6)
p.fleche((130, 0), (560, 0), c.BLANC, 24)
c.signal(p, SORTIE / "signal-excision-extremis.jpg")

p = fond(1200)
p.bande((-1000, 0), 0, 2000, 1200, ORANGE, c.OR)
p.tete(*EPEE, (-1000, 0), 210, c.ROUGE)
c.signal(p, SORTIE / "signal-division-eternelle.jpg")

p = fond(700)
p.cercle((-330, 40), 280, ORANGE, c.OR, 14)
p.joueur((-330, 40), k=2.4)
p.cercle((400, -40), 280, FLAQUE, (130, 130, 255), 14)
p.fleche((-20, 0), (110, 0), c.BLANC, 24)
c.signal(p, SORTIE / "signal-distribution-des-probabilites.jpg")

p = fond(800)
p.cercle((0, 0), 560, ORANGE, c.OR, 14)
p.cercle((0, 0), 330, ORANGE, c.JAUNE, 10)
p.barre()
p.tete(*BATON, (0, 0), 230, c.ROUGE)
c.signal(p, SORTIE / "signal-visions-d-eternite.jpg")

# Captures
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 900, (.1, .28, .9, 1))
c.capture(CAPTURES / "vloxx-baton.jpg", SORTIE / "portrait-vloxx.jpg", 420)
c.cote_a_cote([(CAPTURES / "vloxx-baton.jpg", "100 à 70 %", (.5, .5)), (CAPTURES / "vloxx-lance.jpg", "70 à 40 %", (.4, .5)),
               (CAPTURES / "vloxx-epee.jpg", "40 à 10 %", (.5, .5)), (CAPTURES / "vloxx-seuil.jpg", "sous 10 %", (.5, .55))],
              SORTIE / "capture-formes.jpg")
for nom in ("perceur", "rempart", "fendeur", "aspect-baton", "aspect-lance", "aspect-epee"):
    c.capture(CAPTURES / f"{nom}.jpg", SORTIE / f"portrait-{nom}.jpg", 220)
