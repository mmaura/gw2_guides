#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas et recadre les captures de la fiche Observatoire cosmique.

    python3 fiches/strikes/secrets-of-the-obscure/observatoire-cosmique/schemas-source/dessiner_schemas.py --sortie /tmp/essai

Fond : carte officielle 1515 (`File:Cosmic Observatory map.jpg` du wiki, un pixel pour 24 unités du jeu). L'extrait
`carte.png` commence au point (150, 100) de cette image. Repère des panneaux : celui de `commun.py`, centre de
l'arène en (0, 0) ; le rayon 1 est le bord de la plateforme, soit 1500 unités du jeu. Centre, tailles et durées des
attaques : Elite Insights. Dépendance : Pillow.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
import commun as c  # noqa: E402

CAPTURES, SORTIE = c.preparer(__file__, __doc__)
CENTRE = (256 + 305.27 / 24 - 150, 256 - 920.6 / 24 - 100)
DAGDA = (CAPTURES / "dagda.jpg", (.445, .5, .21))
TOURMENTE = (CAPTURES / "tourmente.jpg", (.42, .3, .24))
ROUGES, ORANGE = (255, 60, 60, 120), (255, 150, 40, 110)
VERTS, BLANCS = (70, 220, 90, 120), (255, 255, 255, 235)
SOMBRE, CYAN = (190, 30, 90, 170), (130, 235, 245)
U = 1500


class Arene(c.Panneau):
    def __init__(self, titre="", lumiere=.6):
        super().__init__(c.fond_carte(CAPTURES / "carte.png", CENTRE, U * 1.5 / 24, lumiere, 1), titre, decalage=0)

    def ligne(self, a, b, couleur, ep):
        u, v = self.pos(a), self.pos(b)
        self.calque(lambda d: d.line([u, v], fill=couleur, width=ep))

    def orbe(self, p, r=.055, couleur=BLANCS):
        self.cercle(p, r, couleur, (90, 90, 90), 3)

    def cones(self, alpha=120):
        """Huit cônes de 30 degrés, séparés par des couloirs de 15 degrés ; orientation supposée."""
        for i in range(8):
            self.secteur((0, 0), 1, 45 * i - 15, 45 * i + 15, (255, 60, 60, alpha), c.ROUGE)


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def groupe(p, m, n, k=.8, pas=.1):
    for i in range(n):
        p.joueur((m[0] + (i % 3 - 1) * pas, m[1] - (i // 3) * pas), k=k)


def rayon_vert(p, a, b, ep):
    p.ligne(a, b, (70, 220, 90, 150), ep)
    p.fleche((a[0] + (b[0] - a[0]) * .8, a[1] + (b[1] - a[1]) * .8), b, c.VERT, max(9, ep // 3))


# Arène
p = Arene(lumiere=.95)
p.cercle((0, 0), 1, None, c.BLANC, 6)
p.cercle((0, 0), 800 / U, (255, 60, 60, 60), c.ROUGE, 6)
p.tete(*DAGDA, (0, 0), 120, c.ROUGE)
groupe(p, (0, -.3), 9, .75, .09)
p.texte("Dagda, presque toujours au centre", 450, 345, 22, c.ROUGE)
p.texte("Motif central : à quitter\nà 75, 50 et 25 %", 450, 225, 22, c.ROUGE)
p.texte("L'escouade", 450, 640, 22, c.BLEU)
p.texte("Bord de la plateforme", 450, 772, 22)
p.texte("Nord en haut", 780, 30, 24)
c.bande([p], SORTIE / "schema-arene.jpg", "Fond : carte officielle. À l'échelle", 760)

# Attaques communes
a, b = Arene("1. Étoiles filantes : cinq joueurs devant la cible"), Arene("2. Fièvre démoniaque : s'écarter")
rayon_vert(a, (0, 0), (0, -1.0), 40)
a.tete(*DAGDA, (0, 0), 115, c.ROUGE)
groupe(a, (0, -.32), 9, .8, .1)
a.joueur((0, -.88), c.VERT, .95)
a.texte("La cible, seule derrière", 690, 725, 24, c.VERT)
a.texte("Le groupe,\nsur la flèche", 660, 555, 24, c.BLEU)
b.tete(*DAGDA, (0, 0), 115, c.ROUGE)
for r, z in ((.3, 90), (.3, 210), (.3, 330), (.62, 30), (.62, 150), (.62, 270), (.72, 85)):
    q = c.pol(r, z)
    b.cercle(q, 285 / U, ORANGE, c.OR, 5)
    b.joueur(plus(q, (0, .02)), k=.75)
for z in (205, 320, 345):
    b.joueur(c.pol(.9, z), k=.75)
b.texte("Les 7 joueurs visés :\naucun cercle ne se touche", 450, 800, 24, c.OR)
c.bande([a, b], SORTIE / "schema-attaques-communes.jpg", "Cercles à l'échelle, positions des joueurs : exemple", 1100)

# Changements de phase
a, b = Arene("1. Sortir du centre, entre deux cônes"), Arene("2. Se regrouper et tuer les Tourmentés")
a.cones(110)
a.cercle((0, 0), 800 / U, (190, 20, 40, 130), c.ROUGE, 7)
a.tete(*DAGDA, (0, 0), 105, c.ROUGE)
a.texte("Invulnérable", 450, 530, 22, c.VIOLET)
for i in range(4, 8):
    z = 45 * i + 22.5
    a.joueur(c.pol(.82, z), k=.8)
for z in (202.5, 292.5):
    a.fleche(c.pol(.42, z), c.pol(.7, z), c.BLEU, 9)
b.cercle((0, 0), 800 / U, (190, 20, 40, 130), c.ROUGE, 7)
b.tete(*DAGDA, (0, 0), 105, c.VIOLET)
groupe(b, (0, -.72), 9, .8, .1)
for q in ((-.36, -.68), (.36, -.68)):
    b.tete(*TOURMENTE, q, 95, c.ROUGE)
for q in ((-.88, .1), (.88, .1)):
    b.tete(*TOURMENTE, q, 95, c.ROUGE)
    b.fleche(plus(q, (0, -.2)), (q[0] * .72, -.52), c.BLANC, 9)
b.texte("Le centre reste mortel\njusqu'à leur mort", 450, 255, 24, c.ROUGE)
c.bande([a, b], SORTIE / "schema-changement-de-phase.jpg", "Orientation des cônes et place des Tourmentés : exemple", 1100)

# Phase 2
a, b = Arene("1. Nébuleuse : reculer sans la suivre"), Arene("2. Festin d'âme : l'éloigner, puis la lumière")
q = (.05, .72)
a.cercle(q, 300 / U, (130, 235, 245, 90), CYAN, 6)
for z in (215, 240, 265, 290, 315):
    for r in (.36, .62, .88):
        a.orbe(plus(q, c.pol(r, z)), .035, (*CYAN, 255))
a.tete(*DAGDA, q, 100, c.ROUGE)
a.cercle((0, 0), .12, None, c.BLANC, 5)
a.texte("Elle reviendra ici", 450, 505, 22)
for z in (200, 232, 304, 340):
    a.joueur(plus((.02, 0), c.pol(.88, z)), k=.8)
b.tete(*DAGDA, (0, 0), 105, c.ROUGE)
f = (.62, .5)
b.cercle(f, .16, SOMBRE, c.ROUGE, 6)
b.joueur((.98, .82), c.OR, .9)
b.fleche((.72, .59), (.88, .73), c.ROUGE, 9)
b.texte("Le joueur poursuivi", 715, 130, 22, c.OR)
b.texte("Festin d'âme", 800, 365, 22, c.ROUGE)
groupe(b, (-.05, -.32), 7, .8, .1)
b.orbe((.62, -.42))
b.orbe((-.7, .35))
b.joueur((.62, -.33), c.VERT, .9)
b.ligne((.62, -.2), (.62, .3), (255, 255, 200, 230), 12)
b.fleche((.62, .1), (.62, .32), (255, 255, 200), 10)
b.texte("Orbe ramassé :\nviser le Festin", 700, 645, 22, c.VERT)
b.texte("Second orbe", 240, 295, 22)
c.bande([a, b], SORTIE / "schema-phase-2.jpg", "Places de Dagda, du Festin et des orbes : exemple", 1100)

# Phase 3
a, b = Arene("1. Pluie de comètes : l'autre moitié"), Arene("2. Écrasement de planète : tout le monde contrôle")
a.secteur((0, 0), 1400 / U, 0, 180, ROUGES, c.ROUGE)
a.tete(*DAGDA, (0, 0), 105, c.ROUGE)
groupe(a, (0, -.28), 7, .8, .1)
for x in (-.5, .5):
    a.joueur((x, .38), k=.8)
    a.fleche((x, .22), (x, -.2), c.BLEU, 9)
b.cercle((0, 0), 1, (255, 150, 40, 55), c.OR, 6)
b.tete(*DAGDA, (0, 0), 130, c.ROUGE)
b.calque(lambda d: d.rounded_rectangle((300, 335, 600, 367), 8, fill=(20, 20, 20, 255), outline=(255, 255, 255), width=4))
b.calque(lambda d: d.rectangle((308, 343, 520, 359), fill=(90, 210, 230, 255)))
b.texte("Barre à briser", 450, 305, 24, CYAN)
for z in range(200, 341, 28):
    b.joueur(c.pol(.42, z), k=.8)
b.texte("Attaque sur toute l'arène", 450, 700, 24, c.OR)
c.bande([a, b], SORTIE / "schema-phase-3.jpg", "Moitié touchée : exemple", 1100)

# Mode défi
a, b, d = (Arene("1. Charge de constellation"), Arene("2. Crash de météore"), Arene("3. Bassins démoniaques"))
a.tete(*DAGDA, (0, 0), 105, c.ROUGE)
for i, z in enumerate((150, 85, 20, 325, 215), 1):
    q = c.pol(.78, z)
    a.ligne(c.pol(.2, z), c.pol(1, z), (255, 150, 40, 150), 26)
    a.joueur(q, c.OR, .9)
    a.jeton("I II III IV V".split()[i - 1], c.pol(1.12, z), 34, c.OR)
groupe(a, (0, -.4), 5, .8, .1)
a.texte("Les autres : hors des lignes", 450, 790, 28, c.BLEU)
b.tete(*DAGDA, (0, 0), 105, c.ROUGE)
for x in (-.17, .17):
    b.cercle((x, -.42), 160 / U * 1.25, VERTS, c.VERT, 6)
    groupe(b, (x, -.4), 5, .55, .075)
b.texte("Au moins 3 joueurs\npar cercle", 450, 690, 28, c.VERT)
d.tete(*DAGDA, (0, 0), 105, c.ROUGE)
for i in range(8):
    d.cercle(c.pol(.98, 45 * i + 22.5), 300 / U, SOMBRE, c.ROUGE, 6)
groupe(d, (0, -.4), 7, .8, .1)
d.texte("Restent 20 s : ne plus\nreculer jusqu'au bord", 450, 300, 28, c.ROUGE)
c.bande([a, b, d], SORTIE / "schema-mode-defi.jpg", "Places des joueurs et des bassins : exemple. Cercles verts agrandis", 1300)


# Signaux
def fond():
    p = Arene(lumiere=.5)
    return p


p = fond()
rayon_vert(p, (-1.0, 0), (1.15, 0), 110)
p.tete(*DAGDA, (-.95, 0), 190, c.ROUGE)
for x in (-.42, -.18, .06, .3, .54):
    p.joueur((x, .02), k=1.35)
p.joueur((.88, .02), c.VERT, 2.1)
c.signal(p, SORTIE / "signal-etoiles-filantes.jpg")

p = fond()
p.cercle((0, 0), .48, (130, 235, 245, 110), CYAN, 12)
for z in range(0, 360, 45):
    p.orbe(c.pol(.72, z), .085, (*CYAN, 255))
    p.orbe(c.pol(1.0, z + 22), .085, (*CYAN, 255))
p.tete(*DAGDA, (0, 0), 190, c.ROUGE)
c.signal(p, SORTIE / "signal-nebuleuse.jpg")

p = fond()
p.rayon = 400
p.cones(170)
p.tete(*DAGDA, (0, 0), 170, c.ROUGE)
p.joueur(c.pol(.72, 202.5), k=1.8)
c.signal(p, SORTIE / "signal-explosion-demoniaque.jpg")

p = fond()
for q in ((-.85, .45), (.05, .5), (.9, .35), (-.45, -.5), (.4, -.45)):
    p.cercle(q, .36, ORANGE, c.OR, 14)
    p.joueur(q, k=1.8)
c.signal(p, SORTIE / "signal-fievre-demoniaque.jpg")

p = fond()
p.cercle((-.45, 0), .55, SOMBRE, c.ROUGE, 14)
p.fleche((.0, 0), (.5, 0), c.ROUGE, 20)
p.joueur((.88, 0), c.OR, 2.6)
c.signal(p, SORTIE / "signal-festin-d-ame.jpg")

p = fond()
p.secteur((0, 0), 1.3, 90, 270, (255, 60, 60, 150), c.ROUGE)
p.tete(*DAGDA, (0, 0), 180, c.ROUGE)
p.joueur((.7, 0), k=2.4)
c.signal(p, SORTIE / "signal-pluie-de-cometes.jpg")

p = fond()
p.calque(lambda d: d.rectangle((0, 0, 900, 900), fill=(255, 250, 225, 105)))
p.barre()
p.tete(*DAGDA, (0, -.1), 300, c.ROUGE)
c.signal(p, SORTIE / "signal-ecrasement-de-planete.jpg")

p = fond()
p.ecran((255, 160, 50))
p.joueur((0, -.25), c.OR, 2.6)
p.jeton("II", (0, .4), 80, c.OR)
c.signal(p, SORTIE / "signal-charge-de-constellation.jpg")

p = fond()
for x in (-.65, .65):
    p.cercle((x, .05), .5, VERTS, c.VERT, 16)
    for i in (-1, 0, 1):
        p.joueur((x + .28 * i, .05), k=1.4)
c.signal(p, SORTIE / "signal-crash-de-meteore.jpg")

p = fond()
p.rayon = 250
for i in range(8):
    p.cercle(c.pol(1, 45 * i + 22.5), .27, SOMBRE, c.ROUGE, 12)
p.tete(*DAGDA, (0, 0), 170, c.ROUGE)
c.signal(p, SORTIE / "signal-bassins-demoniaques.jpg")

# Captures
c.capture(CAPTURES / "arene.jpg", SORTIE / "capture-arene.jpg", 900)
c.capture(CAPTURES / "tourmente.jpg", SORTIE / "portrait-tourmente.jpg", 360)
