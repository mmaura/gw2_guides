#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et prépare les captures de la fiche Temple de Febe.

    python3 fiches/strikes/secrets-of-the-obscure/temple-de-febe/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : `File:Temple of Febe arena map.jpg` du wiki (un pixel pour 24 unités du jeu). L'extrait `carte.png` commence au
point (50, 70) de cette image. Repère des panneaux : celui de `commun.py`, centre de l'arène en (0, 0) ; le rayon 1 est
le bord de la plateforme, soit environ 2090 unités du jeu. Tailles et durées : wiki et Elite Insights.
Les six captures d'attaque sont des images tirées des animations du wiki. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
CENTRE, U = (153, 155), 2090
CERUS = (CAPTURES / "cerus.jpg", (.495, .2, .17))
ORANGE, ROUGES, VERTS = (255, 150, 40, 120), (255, 50, 50, 150), (70, 220, 90, 120)
# Émotion : icône, angle de l'incarnation autour du centre (points cardinaux du wiki), nom, couleur
ASPECTS = {"regret": (0, "Regret"), "rage": (45, "Rage"), "despair": (135, "Désespoir"), "gluttony": (180, "Gloutonnerie"),
           "malice": (225, "Malice"), "envy": (315, "Envie")}
EST = ("regret", "rage", "envy")


class Arene(c.Panneau):
    def __init__(self, titre="", lumiere=.7):
        super().__init__(c.fond_carte(CAPTURES / "carte.png", CENTRE, U * 1.5 / 24, lumiere, 1), titre, decalage=0)

    def mur(self, angle, couleur=ROUGES, ep=30, r=1.0):
        u, v = self.pos((0, 0)), self.pos(c.pol(r, angle))
        self.calque(lambda d: d.line([u, v], fill=couleur, width=ep))

    def boss(self, taille=105, bord=c.ROUGE):
        self.tete(*CERUS, (0, 0), taille, bord)

    def lien(self, a, b, couleur=(255, 255, 255, 200), ep=6):
        u, v = self.pos(a), self.pos(b)
        self.calque(lambda d: d.line([u, v], fill=couleur, width=ep))

    def aspect(self, nom, r=.62, taille=80, bord=c.BLANC, texte=True):
        z, fr = ASPECTS[nom]
        q = c.pol(r, z)
        self.icone(c.ICONES / f"divers/{nom}-attunement.png", q, taille, bord)
        if texte:
            u, v = self.pos(q)
            self.texte(fr, u, v + taille / 2 + 24, 21)
        return q


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def groupe(p, m, n, k=.75, pas=.09):
    for i in range(n):
        p.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)


# Arène
p = Arene(lumiere=1)
p.cercle((0, 0), 1, None, c.BLANC, 6)
p.boss(120)
for a in ASPECTS:
    p.aspect(a)
groupe(p, (0, -.27), 9)
p.texte("L'escouade", 450, 640, 22, c.BLEU)
p.texte("Cérus ne quitte pas le centre", 450, 205, 22, c.ROUGE)
p.texte("Bord : chute", 450, 775, 22)
p.texte("Nord en haut", 780, 30, 24)
c.bande([p], SORTIE / "schema-arene.jpg", "Distance des incarnations au centre : approximative", 760)

# Phase 1 : flaques et ombre
a, b = Arene("1. Complainte : flaques loin du boss"), Arene("2. Intention malveillante : ombre au loin")
for i in range(9):
    q = c.pol(.62 + .14 * (i % 2), 190 + 20 * i)
    a.cercle(q, 120 / U * 1.4, ORANGE, c.OR, 5)
    a.joueur(plus(q, (0, .02)), k=.6)
a.boss()
a.cercle((0, 0), .3, None, c.BLANC, 5)
a.texte("Garder cet anneau libre\npour tourner avec le mur", 450, 300, 24)
a.texte("Puis revenir au boss", 450, 760, 24, c.BLEU)
q = c.pol(.85, 270)
b.lien((0, 0), q)
b.boss()
groupe(b, (0, -.3), 8, .75, .1)
b.cercle(q, .09, (190, 30, 90, 200), c.ROUGE, 5)
b.joueur(plus(q, (.17, .02)), c.OR, .85)
b.fleche(c.pol(.74, 270), c.pol(.56, 270), c.ROUGE, 9)
b.texte("Le joueur visé", 700, 690, 24, c.OR)
b.texte("L'ombre marche\nvers Cérus", 255, 690, 24, c.ROUGE)
c.bande([a, b], SORTIE / "schema-phase-1.jpg", "Places des joueurs : exemple. Zones orange un peu agrandies", 1100)

# Regard envieux
a, b = Arene("1. Mur simple : passer derrière lui"), Arene("2. Mur renforcé : courir devant lui")
for p in (a, b):
    p.mur(270)
    p.cercle((0, 0), 140 / U * 1.9, (255, 60, 60, 90), c.ROUGE, 5)
    p.boss(90)
    p.arc(.93, 278, 318, c.ROUGE, 12)
a.joueur(c.pol(.32, 235), k=1)
a.arc(.32, 285, 400, c.BLEU, 10)
a.texte("Se décaler\nici d'abord", 245, 600, 24, c.BLEU)
a.texte("Puis suivre le mur\ndans le même sens", 690, 350, 24, c.BLEU)
a.texte("Mur : un tour\ncomplet", 740, 690, 24, c.ROUGE)
b.mur(90, (255, 130, 220, 150))
b.boss(90)
b.arc(.93, 98, 150, (255, 150, 225), 12)
b.joueur(c.pol(.34, 310), k=1)
b.arc(.34, 330, 400, c.BLEU, 10)
b.texte("Second mur :\ndeux fois plus rapide", 305, 400, 24, (255, 170, 230))
b.texte("Mur principal", 440, 790, 24, c.ROUGE)
b.texte("Partir de ce côté,\nrester devant", 700, 560, 24, c.BLEU)
c.bande([a, b], SORTIE / "schema-regard-envieux.jpg", "Vu de dessus. Ici, le joueur visé est au sud", 1100)

# Séparations
panneaux = []
for titre, grands, ordre in (("Les grandes sont à l'est", EST, ("envy", "rage")),
                             ("Les grandes sont à l'ouest", ("gluttony", "malice", "despair"), ("despair", "malice"))):
    p = Arene(titre)
    for n in ASPECTS:
        gros = n in grands
        p.aspect(n, .74, taille=104 if gros else 58, bord=c.ROUGE if n in ordre else c.BLANC, texte=gros)
    for i, n in enumerate(ordre, 1):
        z = {45: 27, 315: 333, 135: 153, 225: 207}[ASPECTS[n][0]]
        p.jeton(str(i), c.pol(.97, z), 32, c.OR)
    groupe(p, (0, .05), 9)
    p.fleche(c.pol(.2, ASPECTS[ordre[0]][0]), c.pol(.42, ASPECTS[ordre[0]][0]), c.OR, 10)
    p.texte("Celle du milieu reste en vie", 450, 750, 24)
    panneaux.append(p)
c.bande(panneaux, SORTIE / "schema-separation.jpg", "Ordre conseillé en mode normal. Distance au centre : approximative", 1100)

# Phase 3 : orbes et cri
a, b = Arene("1. Faim insatiable : arrêter les gros orbes"), Arene("2. Cri de rage : à l'échelle")
for z in range(0, 360, 20):
    a.cercle(c.pol(.7 + .12 * (z % 3), z), .018, (255, 210, 190, 255), c.ROUGE, 2)
for i, z in enumerate((40, 110, 190, 260, 330)):
    q = c.pol(.66, z)
    a.cercle(q, .065, (255, 235, 225, 255), c.ROUGE, 7)
    if i in (0, 2, 3):
        a.fleche(c.pol(.58, z), c.pol(.44, z), c.ROUGE, 8)
        a.joueur(c.pol(.36, z), k=.85)
a.boss()
a.texte("3 gros orbes,\n5 si l'attaque est renforcée", 450, 760, 24)
b.cercle((0, 0), 1250 / U, (255, 60, 60, 70), c.ROUGE, 7)
b.cercle((0, 0), 1000 / U, ORANGE, c.OR, 7)
b.boss()
b.texte("Simple : 1k", 450, 350, 24, c.OR)
b.texte("Renforcé : 1,25k", 450, 232, 24, c.ROUGE)
groupe(b, (0, -.78), 6)
b.fleche((0, -.2), (0, -.6), c.BLEU, 9)
c.bande([a, b], SORTIE / "schema-phase-3.jpg", "Place des orbes : exemple", 1100)

# Mode défi
a, b, d = Arene("1. Cercles verts renforcés"), Arene("2. Gros orbes : trois joueurs"), Arene("3. Ordre des incarnations")
a.boss()
for x, y in ((-.45, -.3), (0, -.55), (.45, -.3)):
    a.cercle((x, y), .19, VERTS, c.VERT, 6)
    for i in (-1, 0, 1):
        a.joueur((x + i * .1, y + .02), k=.75)
a.texte("Trois joueurs par cercle.\nLes cercles ne se touchent pas", 450, 775, 28, c.VERT)
b.boss()
q = c.pol(.75, 270)
b.cercle(q, .1, (255, 235, 225, 255), c.ROUGE, 8)
b.fleche((0, -.62), (0, -.5), c.ROUGE, 9)
for i in (-1, 0, 1):
    b.joueur((i * .13, -.4), k=.9)
b.texte("Chaque joueur touché\nretire une charge", 450, 280, 28)
for i, n in enumerate(("malice", "despair", "envy", "regret", "rage", "gluttony"), 1):
    d.aspect(n, taille=95, texte=False)
    d.jeton(str(i), c.pol(.92, ASPECTS[n][0]), 36, c.OR)
d.boss()
d.texte("Phases 1 et 2. La phase 3\ncommence par 5, puis 6", 450, 775, 28)
c.bande([a, b, d], SORTIE / "schema-mode-defi.jpg", "Places des joueurs : exemple. Cercles verts agrandis", 1300)

# Signaux
p = Arene(lumiere=.5)
for z in (200, 235, 270, 305, 340):
    p.lien((0, 0), c.pol(.75, z), (190, 235, 255, 230), 14)
    p.joueur(c.pol(.75, z), k=1.5)
p.barre()
p.tete(*CERUS, (0, .1), 240, c.ROUGE)
c.signal(p, SORTIE / "signal-petrification.jpg")

p = Arene(lumiere=.5)
for r in (1.25, .95, .65):
    p.cercle((0, 0), r, (255, 50, 50, 70), c.ROUGE, 14)
p.tete(*CERUS, (0, 0), 250, c.ROUGE)
c.signal(p, SORTIE / "signal-ecrasement-enrage.jpg")

# Captures
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 900)
for n in ("regret-ecrasant", "complainte-de-desespoir", "regard-envieux", "intention-malveillante", "faim-insatiable", "cri-de-rage"):
    c.capture(CAPTURES / f"{n}.png", SORTIE / f"capture-{n}.jpg")
