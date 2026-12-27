#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Clairière du Gardien.

    python3 fiches/strikes/visions-of-eternity/clairiere-du-gardien/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1609 (étage 1, niveau 7, un pixel par unité de continent, soit 24 unités du
jeu). L'extrait `carte.png` commence au point (9700, 58270) du continent. Il est tourné pour que l'eau, d'où partent
les vagues, soit en haut. Repère des panneaux : unités du jeu, x vers la droite, y vers l'eau. Taille des attaques :
Elite Insights et wiki ; limites des trois couloirs : relevées sur le plan de GuildJen. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
KELA = (CAPTURES / "kela.jpg", (.555, .29, .2))
CROCO = (CAPTURES / "crocodile.jpg", (.66, .27, .25))
CRABE = (CAPTURES / "executeur.jpg", (.5, .4, .3))
ORANGE, EAU, SABLE = (255, 150, 40, 110), (90, 200, 255, 90), (240, 215, 120, 120)
CENTRE = (260, 228.7)                               # milieu du couloir central, en pixels de carte.png
VERS_EAU, DROITE = (.731, -.682), (.682, .731)
COULOIR = 620                                       # demi-largeur du couloir central
SOURCE = c.Image.open(CAPTURES / "carte.png").convert("RGB")


class Plage(c.Panneau):
    """Panneau dont les positions sont en unités du jeu ; 300 pixels valent `unite` unités."""

    def __init__(self, titre="", unite=1450, lumiere=.75, centre=(0, 0)):
        s, m = unite / 300 / 24, c.COTE / 2
        (rx, ry), (ux, uy) = DROITE, VERS_EAU
        x0 = CENTRE[0] + (rx * centre[0] + ux * centre[1]) / 24
        y0 = CENTRE[1] + (ry * centre[0] + uy * centre[1]) / 24
        coef = (rx * s, -ux * s, x0 - rx * s * m + ux * s * m, ry * s, -uy * s, y0 - ry * s * m + uy * s * m)
        im = SOURCE.transform((c.COTE, c.COTE), c.Image.AFFINE, coef, c.Image.BICUBIC, fillcolor=(40, 50, 30))
        super().__init__(im.point(lambda v: int(v * lumiere)).convert("RGBA"), titre, rayon=300 / unite, decalage=0)

    def polygone(self, pts, fond, bord=None, ep=6):
        q = [self.pos(x) for x in pts]
        self.calque(lambda d: d.polygon(q, fill=fond, outline=bord, width=ep))

    def ligne(self, a, b, couleur, ep):
        q = [self.pos(a), self.pos(b)]
        self.calque(lambda d: d.line(q, fill=couleur, width=ep))

    def groupe(self, m, n, k=.8, pas=150):
        for i in range(n):
            self.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)

    def couloirs(self):
        for x in (-COULOIR, COULOIR):
            for i in range(-9, 9):
                self.ligne((x, i * 240), (x, i * 240 + 130), (255, 255, 255, 220), 6)

    def vague(self, x):
        self.polygone([(x - COULOIR, -2100), (x + COULOIR, -2100), (x + COULOIR, 2100), (x - COULOIR, 2100)], EAU)
        for d in (-300, 300):
            self.fleche((x + d, 1500), (x + d, 900), c.ROUGE, 12)

    def croco_a_terre(self, p, taille=80):
        self.cercle(p, 190, (120, 230, 120, 90), c.VERT)
        self.tete(*CROCO, p, taille, c.VERT)


# Arène et placement
p = Plage()
p.couloirs()
for x in (-1250, 1250):
    p.fleche((x, 1500), (x, 850), (120, 215, 255), 14)
p.tete(*KELA, (0, 0), 150, c.ROUGE)
p.joueur((0, 620), couleur=c.VIOLET, k=1.2)
p.groupe((0, -560), 9, .9, 190)
p.texte("Eau : départ des vagues", 450, 40, 26, (150, 225, 255))
p.texte("Côté", 130, 480, 26)
p.texte("Côté", 770, 480, 26)
p.texte("Porteur de\nl'artefact", 600, 330, 22, c.VIOLET)
p.texte("Couloir central : Kela y reste", 450, 850, 26, c.OR)
p.fleche((-1600, -1700), (-1600 - 420 * .731, -1700 + 420 * .682), c.BLANC, 8)
p.texte("Nord", 165, 820, 20)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle, tournée", 700)

# Phase calme
a, b = Plage("1. L'essaim arrive : s'écarter", 900), Plage("2. Un joueur atteint : se regrouper", 900)
for q in (a, b):
    q.secteur((0, 0), 600, 22, 158, ORANGE, c.OR)
    q.joueur((0, 420), couleur=c.VIOLET, k=1)
    q.tete(*KELA, (0, 0), 140, c.ROUGE)
for i, x in enumerate(((-620, -260), (-330, -420), (0, -340), (330, -420), (620, -260), (-480, -760), (-160, -800),
                       (160, -800), (480, -760))):
    a.joueur(x, k=.9)
b.groupe((-60, -380), 8, .9, 130)
b.cercle((620, -560), 110, ORANGE, c.OR)
b.joueur((620, -560), k=.9)
b.texte("Essaim : à côté\ndu groupe", 660, 800, 24, c.OR)
b.texte("Soigneur : le prend\nquand les dégâts montent", 260, 800, 24, c.BLEU)
c.bande([a, b], SORTIE / "schema-phase-calme.jpg", "Eau en haut. Positions des joueurs : exemple", 1100)

# Tempête
a, b = Plage("1. Mettre les crocodiles à terre"), Plage("2. Laisser Kela les dévorer")
for q in (a, b):
    q.couloirs()
CORPS = ((-900, -500), (-620, -720), (-1050, -850))
for x in CORPS:
    a.tete(*CROCO, x, 80, c.ROUGE)
a.groupe((-1000, 60), 6, .8, 170)
a.groupe((-560, -1130), 3, .8, 170)
a.cercle((700, 300), 320, ORANGE, c.OR)
a.tete(*KELA, (700, 300), 110, c.ROUGE)
a.joueur((1130, -350), couleur=c.VIOLET, k=1.1)
a.fleche((820, 80), (1050, -180), c.JAUNE, 10)
a.texte("Porteur : au bord opposé", 640, 700, 24, c.VIOLET)
a.texte("Escouade : tout sur\nles crocodiles", 260, 800, 24, c.BLEU)
for x in CORPS:
    b.croco_a_terre(x)
b.cercle((-250, -420), 320, ORANGE, c.OR)
b.tete(*KELA, (-250, -420), 110, c.ROUGE)
b.fleche((-420, -470), (-700, -590), c.JAUNE, 10)
b.joueur((-1500, -650), couleur=c.VIOLET, k=1.1)
b.groupe((800, 500), 9, .8, 180)
b.texte("Escouade : loin des appâts", 640, 250, 24, c.BLEU)
b.texte("Porteur : au-delà des corps", 270, 810, 24, c.VIOLET)
c.bande([a, b], SORTIE / "schema-tempete.jpg", "Eau en haut. Positions : exemple", 1100)

# Mode défi : crocodiles
p = Plage("Tempête : éloigner les crocodiles", 1450)
p.couloirs()
p.vague(1240)
for x, y in ((-950, -420), (-850, -900)):
    p.tete(*CROCO, (x, y), 85, c.ROUGE)
    p.ligne((x + 170, y - 40), (x + 560, y - 90), (255, 60, 60, 200), 7)
    p.joueur((x + 640, y - 80), couleur=c.ROUGE, k=1)
p.groupe((-1650, -480), 6, .8, 170)
p.texte("Rouge : joueurs traqués,\nle long du bord loin de l'eau", 480, 830, 24, c.ROUGE)
p.texte("Les autres : derrière\nles crocodiles", 170, 440, 24, c.BLEU)
p.texte("Vague : mort\nimmédiate", 706, 480, 24, (150, 225, 255))
c.bande([p], SORTIE / "schema-mode-defi.jpg", "Eau en haut. Positions : exemple", 700)


# Signaux
def fond():
    return Plage(unite=900, lumiere=.6)


p = fond()
p.secteur((0, 200), 800, -157, -23, ORANGE, c.OR)
p.tete(*KELA, (0, 200), 200, c.ROUGE)
p.joueur((0, -300), couleur=c.VIOLET, k=1.8)
c.signal(p, SORTIE / "signal-frappe-de-griffes.jpg")

p = fond()
p.secteur((0, 0), 780, 90, 270, ORANGE, c.OR)
p.secteur((0, 0), 780, -90, 90, (255, 225, 90, 60), c.JAUNE)
p.tete(*KELA, (0, 0), 200, c.ROUGE)
p.fleche((0, 330), (0, 640), c.BLANC, 24)
p.jeton("1", (-520, 0), 62, c.OR)
p.jeton("2", (520, 0), 62, c.JAUNE)
c.signal(p, SORTIE / "signal-pietinement.jpg")

p = fond()
p.cercle((0, 0), 430, (255, 110, 20, 130), c.OR, 14)
p.joueur((0, 60), k=3)
c.signal(p, SORTIE / "signal-essaim-mordant.jpg")

p = fond()
for x in ((-650, 350), (0, 480), (620, 300), (-420, -300), (260, -250)):
    p.cercle(x, 250, ORANGE, c.OR, 10)
p.joueur((-60, 80), k=1.8)
c.signal(p, SORTIE / "signal-eclair-foudroyant.jpg")

p = fond()
p.cercle((0, -100), 560, ORANGE, c.OR, 12)
p.fleche((0, 560), (0, 60), c.ROUGE, 36)
c.signal(p, SORTIE / "signal-embuscade.jpg")

p = fond()
p.cercle((430, -100), 400, ORANGE, c.OR, 10)
p.ligne((-600, 150), (430, -40), (255, 50, 50, 235), 14)
p.tete(*CROCO, (-600, 150), 200, c.ROUGE)
p.joueur((430, -60), k=2.2)
c.signal(p, SORTIE / "signal-tacle.jpg")

p = fond()
p.cercle((0, 0), 720, SABLE, c.JAUNE, 12)
p.tete(*CRABE, (0, 0), 230, c.ROUGE)
c.signal(p, SORTIE / "signal-sable-mou.jpg")

p = fond()
for r in (1100, 820, 560):
    p.cercle((0, -120), r, (255, 50, 50, 60), c.ROUGE, 12)
p.barre()
p.tete(*KELA, (0, -120), 230, c.ROUGE)
c.signal(p, SORTIE / "signal-courroux.jpg")

# Captures
c.capture(CAPTURES / "vague.jpg", SORTIE / "capture-vague-bouillante.jpg", 900)
c.capture(CAPTURES / "kela.jpg", SORTIE / "capture-kela-en-combat.jpg", 900)
for n in ("crocodile", "executeur", "artefact"):
    c.capture(CAPTURES / f"{n}.jpg", SORTIE / f"portrait-{n}.jpg", 360)
