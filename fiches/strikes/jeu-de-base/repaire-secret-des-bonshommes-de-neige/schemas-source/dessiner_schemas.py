#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Repaire secret des Bonshommes de neige.

    python3 fiches/strikes/jeu-de-base/repaire-secret-des-bonshommes-de-neige/schemas-source/dessiner_schemas.py \
        --sortie /tmp/essai

Fond : `Secret Lair of the Snowmen map.jpg` du wiki, recadrée, à 24 unités du jeu par pixel (même échelle que les
tuiles officielles). Repère des panneaux : unités du jeu, centre de l'arène en 0, nord en haut. Anneau du Blizzard,
rayon des tessons : Elite Insights. Positions des joueurs et des ennemis : exemples. Dépendance : Pillow.
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
FRISQUET = (CAPTURES / "frisquet.jpg", (.455, .16, .2))
COEUR = (CAPTURES / "coeur.jpg", (.5, .42, .5))
LANCEUR = (CAPTURES / "lanceur.jpg", (.5, .3, .3))
GLACE = (CAPTURES / "elementaire.jpg", (.45, .32, .35))
TAS = (CAPTURES / "tas.jpg", (.5, .45, .48))
BOULE = (CAPTURES / "boule-geante.jpg", (.6, .5, .3))
ORANGE, BLEUTE, MAUVE = (255, 150, 40, 120), (150, 225, 255, 235), (185, 80, 255, 190)
CENTRE = (166.8, 137.5)                             # milieu du fond du puits, en pixels de carte.jpg
SOURCE = c.Image.open(CAPTURES / "carte.jpg").convert("RGB")


class Arene(c.Panneau):
    """Panneau dont les positions sont en unités du jeu ; 300 pixels valent `unite` unités."""

    def __init__(self, titre="", unite=1000, lumiere=.75):
        k = unite / 300 * c.COTE / 2 / 24
        x, y = CENTRE
        im = SOURCE.transform((c.COTE, c.COTE), c.Image.EXTENT, (x - k, y - k, x + k, y + k), c.Image.BICUBIC)
        self.unite = unite
        super().__init__(im.point(lambda v: int(v * lumiere)).convert("RGBA"), titre, rayon=300 / unite, decalage=0)

    def ligne(self, a, b, couleur, ep):
        q = [self.pos(a), self.pos(b)]
        self.calque(lambda d: d.line(q, fill=couleur, width=ep))

    def groupe(self, m, n, k=.8, pas=170):
        for i in range(n):
            self.joueur((m[0] + (i % 3 - (min(n, 3) - 1) / 2) * pas, m[1] - (i // 3) * pas), k=k)

    def anneau(self, interieur, exterieur, couleur):
        def dessiner(d):
            (x, y), k = self.pos((0, 0)), 300 / self.unite
            r = (interieur + exterieur) / 2 * k, (exterieur - interieur) * k
            d.ellipse((x - r[0] - r[1] / 2, y - r[0] - r[1] / 2, x + r[0] + r[1] / 2, y + r[0] + r[1] / 2),
                      outline=couleur, width=int(r[1]))
        self.calque(dessiner)


def polaire(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def spirale(p, n=11, depart=20):
    for i in range(n):
        p.cercle(polaire(230 + 72 * i, depart + 41 * i), 120, ORANGE, c.OR, 5)


# Trajet, sur la carte entière (panneau rectangulaire dessiné à part)
im = SOURCE.resize((SOURCE.width * 2, SOURCE.height * 2), c.Image.BICUBIC)
d = c.ImageDraw.Draw(im)
POINTS = [(380, 815), (445, 672), (300, 610), (388, 432), (240, 255), (166, 145)]
CHEMIN = [(380, 815), (450, 735), (445, 672), (330, 675), (300, 610), (345, 520), (380, 470), (395, 395), (330, 300),
          (240, 262)]
d.line([(x * 2, y * 2) for x, y in CHEMIN], fill=(255, 235, 60), width=9, joint="curve")
for i, (x, y) in enumerate(POINTS, 1):
    d.ellipse((x * 2 - 34, y * 2 - 34, x * 2 + 34, y * 2 + 34), fill=(25, 60, 130), outline="white", width=5)
    d.text((x * 2, y * 2), str(i), font=c.police(40), fill="white", anchor="mm")
x, y = 405 * 2, 590 * 2
d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(150, 100, 20), outline="white", width=5)
d.text((x, y), "O", font=c.police(34), fill="white", anchor="mm")
im = im.resize((im.width * 5 // 8, im.height * 5 // 8), c.Image.LANCZOS)
d = c.ImageDraw.Draw(im)
d.rectangle((0, im.height - 34, im.width, im.height), fill=(15, 20, 35))
d.text((im.width // 2, im.height - 17), "SCHÉMA. Carte officielle. Emplacements approximatifs", font=c.police(19), fill="white",
       anchor="mm")
im.save(SORTIE / "schema-trajet.jpg", quality=88)

# Placement général
p = Arene()
for t in range(35, 100, 13):
    p.fleche(polaire(230, t), polaire(700, t), BLEUTE, 7)
p.tete(*FRISQUET, (0, 0), 130, c.ROUGE)
p.groupe((-250, -330), 9, .85, 150)
p.tete(*BOULE, polaire(960, 150), 90, c.OR)
p.arc(960, 162, 214, c.OR, 10)
p.joueur(polaire(960, 226), couleur=c.VIOLET, k=1.2)
p.texte("Joueur visé : fuir le long du bord", 450, 830, 26, c.VIOLET)
p.texte("Escouade : au contact,\njamais sous le boss", 640, 700, 24, c.BLEU)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. Placement : exemple", 700)

# Phase du cœur
a, b = Arene("1. Soigner le cœur"), Arene("2. Arrêter les cyclones")
for q in (a, b):
    q.tete(*FRISQUET, (-190, 60), 105, c.ROUGE)
    q.tete(*COEUR, (240, 60), 115, c.VERT)
for m in ((560, -430), (-60, -620), (480, 620)):
    a.tete(*TAS, m, 80, c.BLANC)
    a.joueur((m[0] + 130, m[1] - 60), k=1)
    a.fleche((m[0] + (240 - m[0]) * .3, m[1] + (60 - m[1]) * .3),
             (m[0] + (240 - m[0]) * .68, m[1] + (60 - m[1]) * .68), c.VERT, 9)
a.texte("Ramasser, lancer, recommencer", 450, 815, 27, c.VERT)
for t in (100, 172, 245):
    m = polaire(900, t)
    b.tete(*GLACE, m, 85, c.ROUGE)
    b.fleche((m[0] * .82, m[1] * .82), (m[0] * .45 - 80, m[1] * .45 + 20), c.ROUGE, 9)
b.joueur((-470, 330), couleur=c.JAUNE, k=1.1)
b.joueur((-470, -190), couleur=c.JAUNE, k=1.1)
b.tete(*LANCEUR, polaire(980, 20), 75, c.OR)
b.tete(*LANCEUR, polaire(980, -40), 75, c.OR)
b.texte("Rouge : cyclones, à tuer. Or : lanceurs, à ignorer", 450, 815, 25)
c.bande([a, b], SORTIE / "schema-coeur.jpg", "Positions : exemple", 1100)

# Signaux
p = Arene()
for t in range(-24, 25, 12):
    p.fleche(polaire(230, 90 + t), polaire(980, 90 + t), BLEUTE, 14)
p.tete(*FRISQUET, (0, 0), 150, c.ROUGE)
p.joueur(polaire(700, -60), k=1.7)
c.signal(p, SORTIE / "signal-cone-de-glace.jpg")

p = Arene()
p.ligne((0, 0), (750, 640), c.BLEU, 16)
p.tete(*FRISQUET, (0, 0), 150, c.ROUGE)
p.tete(*GLACE, (750, 640), 140, c.BLEU)
c.signal(p, SORTIE / "signal-barriere-de-glace.jpg")

p = Arene(unite=1300)
for t in range(30, 390, 60):
    p.ligne((0, 0), polaire(1100, t), BLEUTE, 30)
p.tete(*FRISQUET, (0, 0), 130, c.ROUGE)
p.joueur(polaire(640, 0), k=1.7, couleur=c.VERT)
c.signal(p, SORTIE / "signal-parterre-de-givre.jpg")

p = Arene(unite=1300)
p.ligne((0, 0), polaire(1130, 40), MAUVE, 60)
p.arc(700, 52, 92, c.JAUNE, 14)
p.tete(*FRISQUET, (0, 0), 150, c.ROUGE)
p.joueur(polaire(430, 108), couleur=c.VIOLET, k=1.8)
c.signal(p, SORTIE / "signal-rayon-d-aurore.jpg")

p = Arene(unite=1300)
p.anneau(760, 1000, (255, 130, 30, 170))
for t in range(0, 360, 45):
    p.cercle(polaire(420, t), 120, ORANGE, c.OR, 5)
for t in range(22, 382, 90):
    p.fleche(polaire(280, t), polaire(720, t + 14), c.BLANC, 14)
p.tete(*FRISQUET, (0, 0), 130, c.ROUGE)
c.signal(p, SORTIE / "signal-blizzard.jpg")

p = Arene(unite=1300)
spirale(p)
p.tete(*FRISQUET, (0, 0), 120, c.ROUGE)
c.signal(p, SORTIE / "signal-tessons-de-glace.jpg")

# Captures du wiki, recadrées
c.capture(CAPTURES / "frisquet.jpg", SORTIE / "portrait-frisquet.jpg", 400)
c.capture(CAPTURES / "coeur.jpg", SORTIE / "capture-coeur-gele.jpg", 340)
c.capture(CAPTURES / "coeur-soigne.jpg", SORTIE / "capture-coeur-soigne.jpg", 340)
c.capture(CAPTURES / "boule-geante.jpg", SORTIE / "capture-boule-de-neige-geante.jpg", 500)
c.capture(CAPTURES / "tourelle.jpg", SORTIE / "capture-tourelle.jpg", 500)
c.capture(CAPTURES / "breche.jpg", SORTIE / "capture-breche-engourdissante.jpg", 500)
c.capture(CAPTURES / "lanceur.jpg", SORTIE / "capture-lanceur-de-glace.jpg", 340)
c.capture(CAPTURES / "tas.jpg", SORTIE / "capture-tas-de-boules-de-neige.jpg", 300)
c.capture(CAPTURES / "grotte.jpg", SORTIE / "capture-pont.jpg", 900)
