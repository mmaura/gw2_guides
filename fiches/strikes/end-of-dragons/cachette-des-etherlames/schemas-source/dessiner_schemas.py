#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Cachette des Étherlames.

    python3 fiches/strikes/end-of-dragons/cachette-des-etherlames/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : tuiles officielles de la carte 1432 (étage 72, niveau 7, un pixel par unité de continent, soit 24 unités du
jeu). L'extrait `carte.png` commence au point (23740, 102480) du continent. Repère des panneaux : celui de
`commun.py`, centre de l'arène en (0, 0) ; le rayon 1 vaut 1000 unités du jeu. Tailles, distances et angles viennent
d'Elite Insights ; le centre en est déduit. Dépendance : Pillow.
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
MAI = (CAPTURES / "mai-trin.jpg", (.5, .19, .2))
ECHO = (CAPTURES / "echo.jpg", (.5, .25, .22))
SPECTRE = (CAPTURES / "spectre-tete.jpg", (.5, .5, .5))  # visage de spectre.jpg, éclairci
ORANGE, VERTS, ROUGES = (255, 150, 40, 120), (70, 220, 90, 110), (255, 60, 60, 120)
BLEUS, CLAIR = (90, 170, 255, 130), (255, 255, 255, 150)
NE, NO, SO, SE = (c.pol(.8, a) for a in (45, 135, 225, 315))


class Arene(c.Panneau):
    def __init__(self, titre="", lumiere=.6, bord=True):
        super().__init__(c.fond_carte(CAPTURES / "carte.png", (103, 90.1), 62.5, lumiere, 1), titre)
        if bord:
            self.cercle((0, 0), 1, None, (210, 210, 220), 4)

    def bande_droite(self, p, angle, long, large, fond, bord):
        """Rectangle centré en `p`, dans la direction `angle` (degrés, sens anti-horaire depuis l'est)."""
        ux, uy = c.pol(1, angle)
        q = [self.pos((p[0] + ux * a * long / 2 - uy * b * large / 2, p[1] + uy * a * long / 2 + ux * b * large / 2))
             for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        self.calque(lambda d: d.polygon(q, fill=fond))
        self.calque(lambda d: d.line(q + q[:1], fill=bord, width=5))

    def abri(self, p, bon):
        self.cercle(p, .48, None, (255, 190, 90), 4)
        self.cercle(p, .16, CLAIR, c.VERT if bon else c.ROUGE, 7)


def groupe(p, m, n, k=.9, pas=.09):
    for i in range(n):
        p.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)


# Arène
p = Arene(lumiere=.8)
p.tete(*MAI, (0, 0), 120, c.ROUGE)
groupe(p, (0, -.32), 6)
p.tete(*SPECTRE, NE, 90, c.VERT)
p.tete(*SPECTRE, SO, 90, c.OR)
for q in (NO, SE):
    p.tete(*SPECTRE, q, 62, c.BLANC)
p.texte("Nord", 450, 105, 24)
p.texte("Nord-est\ncercle vert", 745, 215, 24, c.VERT)
p.texte("Sud-ouest\nbarre de défiance", 175, 755, 24, c.OR)
p.texte("Escouade", 450, 690, 24, c.BLEU)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Places approximatives", 760)

# Spectres d'élite
a, b = Arene("1. Cercles orange : s'écarter"), Arene("2. Cercle vert : à quatre ou plus")
for i in range(10):
    q = c.pol((.85, .5)[i % 2], 36 * i + 8)
    a.cercle(q, .2, ORANGE, c.OR, 4)
    a.joueur(q, k=.8)
b.cercle((.42, .42), .165, VERTS, c.VERT, 8)
for q in ((.36, .46), (.48, .46), (.36, .37), (.48, .37), (.42, .41)):
    b.joueur(q, k=.55)
for i in range(3):
    b.joueur((-.42 + .12 * i, -.62), k=.8)
for p in (a, b):
    p.tete(*SPECTRE, NE, 80, c.VERT)
    p.tete(*SPECTRE, SO, 80, c.OR)
b.texte("Le reste s'attaque\nà la barre", 300, 745, 24, c.OR)
c.bande([a, b], SORTIE / "schema-spectres.jpg", "Positions des joueurs : exemple", 1100)


# Tir de flanc, mode normal
def tir(p, texte=True):
    p.bande_droite((-.05, .3), 180, 1.75, .3, (255, 120, 40, 130), (255, 210, 130))
    for x, y in ((-.325, .1875), (.325, .1875)):
        p.abri((x, y), False)
    p.abri((0, -.375), True)
    p.tete(*SPECTRE, (-.93, .3), 90, c.ROUGE)
    p.fleche((-.75, .3), (-.52, .3), c.ROUGE, 12)


a, b = Arene("1. Trois cercles tournent"), Arene("2. Se placer loin du tir")
for q, z in (((-.325, .1875), 150), ((.325, .1875), 30), ((0, -.375), 270)):
    a.cercle(q, .16, CLAIR, c.BLANC, 6)
    a.arc(.375, z + 32, z + 82, c.JAUNE, 7)
tir(b)
groupe(b, (0, -.33), 6, .6, .08)
b.texte("Seul cercle sûr", 450, 660, 26, c.VERT)
c.bande([a, b], SORTIE / "schema-tir-de-flanc.jpg", "Le tir peut venir d'un autre côté : le bon cercle est toujours en face", 1100)

# Bombes, mode défi
B = {"ne": c.pol(.375, 30), "no": c.pol(.375, 150), "s": c.pol(.375, 270)}


def croix(p, bombe, angle):
    for z in (angle, angle + 90):
        p.bande_droite(B[bombe], z, 2, .32, (255, 140, 30, 85), (255, 190, 90))


a, b = Arene("Correct : le cercle sûr reste vide"), Arene("Faux : une branche le traverse")
croix(a, "no", 60)
croix(a, "ne", 30)
croix(b, "no", 30)
croix(b, "ne", 60)
for p, bon in ((a, True), (b, False)):
    p.cercle(B["s"], .16, CLAIR, c.VERT if bon else c.ROUGE, 9)
    for q in ("no", "ne"):
        p.icone(c.ICONES / "divers/bomb-overhead-icon.png", B[q], 66, c.OR)
    p.texte("Bombe détruite :\ncercle sûr", 450, 690, 24, c.VERT if bon else c.ROUGE)
c.bande([a, b], SORTIE / "schema-bombes.jpg", "Angles d'après Elite Insights, place des bombes déduite", 1100)


# Signaux
def fond():
    return Arene(lumiere=.5, bord=False)


O = (0, .08)
p = fond()
for z in (0, 90, 180, 270):
    x, y = c.pol(.62, z)
    p.bande_droite((O[0] + x, O[1] + y), z, 1.15, .3, ORANGE, (255, 190, 90))
p.tete(*MAI, O, 210, c.ROUGE)
c.signal(p, SORTIE / "signal-fissure-de-tourment.jpg")

p = fond()
p.secteur((-.7, .08), 2, -45, 45, ORANGE, (255, 200, 110))
p.tete(*MAI, (-.7, .08), 230, c.ROUGE)
p.joueur((.55, .1), k=2.4)
c.signal(p, SORTIE / "signal-fusillade-cauchemardesque.jpg")

p = fond()
p.cercle(O, .165 * 4.6, VERTS, c.VERT, 20)
for q in ((-.35, .25), (.35, .25), (-.35, -.25), (.35, -.25)):
    p.joueur(q, k=2.2)
c.signal(p, SORTIE / "signal-destruction-concentree.jpg")

p = fond()
for q in ((-.75, .3), (.05, .5), (.75, .1), (-.35, -.45)):
    p.cercle(q, .32, ORANGE, c.OR, 14)
    p.joueur(q, k=1.9)
c.signal(p, SORTIE / "signal-chaos-kaleidoscopique.jpg")

p = fond()
for i in range(20):
    p.cercle(tuple(u + v for u, v in zip(O, c.pol(.42 + .03 * i, 32 * i))), .13 + .006 * i, ROUGES, c.ROUGE, 6)
p.tete(*ECHO, O, 210, c.ROUGE)
c.signal(p, SORTIE / "signal-explosion-electrique.jpg")

p = fond()
p.cercle(O, .5, ORANGE, c.OR, 8)
p.cercle(O, .82, None, c.ROUGE, 30)
p.tete(*ECHO, O, 200, c.ROUGE)
p.joueur((1.08, .02), k=2)
c.signal(p, SORTIE / "signal-vague-du-tourment.jpg")

p = fond()
p.ecran((60, 130, 255))
u, v = p.pos((0, -.25))
p.cercle((0, -.25), .42, BLEUS, c.BLEU, 12)
p.calque(lambda d: d.rectangle((u - 45, 176, u + 45, v), fill=(110, 190, 255, 190)))
p.joueur((0, -.25), k=2.4)
c.signal(p, SORTIE / "signal-breche-des-lignes-de-force.jpg")

p = fond()
for i in range(3):
    for j in range(6):
        p.cercle(tuple(u + v for u, v in zip(O, c.pol(.5 + .16 * j, 120 * i + 17 * j))), .07, (255, 60, 60, 230), (255, 190, 170), 5)
p.tete(*ECHO, O, 210, c.ROUGE)
c.signal(p, SORTIE / "signal-balle-toxique.jpg")

p = fond()
tir(p)
c.signal(p, SORTIE / "signal-tir-de-flanc.jpg")

# Captures
c.capture(CAPTURES / "mai-trin.jpg", SORTIE / "portrait-mai-trin.jpg", 500, (.05, .02, .95, .6))
c.capture(CAPTURES / "echo.jpg", SORTIE / "portrait-echo-de-scarlet-briar.jpg", 500)
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 1000)
c.capture(CAPTURES / "combat.jpg", SORTIE / "capture-mai-trin.jpg", 1000)
c.capture(CAPTURES / "orbe-toxique.jpg", SORTIE / "capture-orbe-toxique.jpg", 500, (.5, .4, .87, 1))
c.capture(CAPTURES / "bombe.jpg", SORTIE / "capture-bombe-ferreuse.jpg", 400)
c.capture(CAPTURES / "spectre.jpg", SORTIE / "capture-spectre-de-scarlet.jpg", 400, (0, .05, 1, .75))
