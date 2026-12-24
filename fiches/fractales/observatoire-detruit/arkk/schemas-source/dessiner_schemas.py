#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Arkk et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/observatoire-detruit/arkk/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/observatoire-detruit/arkk/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py, la carte et la floraison dans les captures de Skorvald.
Les distances sont en unités du jeu ; réacteurs, bords, dalles et angles viennent d'Elite Insights.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Arkk")
SKORVALD = Path(__file__).resolve().parents[2] / "skorvald-le-brise/schemas-source/captures"
CARTE = SKORVALD / "Carte_Observatoire.jpg"
FLEUR = (SKORVALD / "Floraison.jpg", (.5, .5, .4))
ARKK = (C / "Arkk.jpg", (.5, .29, .25))
DEVIN = (C / "Elite_Archdiviner.jpg", (.55, .2, .17))
GLADIATEUR = (C / "Elite_Brazen_Gladiator.jpg", (.52, .3, .24))
# Carte : pixel du centre de la plateforme et unités du jeu par pixel, échelle commune à toute la carte
CENTRE, UNITES = (224.7, 1616), 24.07
MARGE = 66
R = 1007  # réacteurs, sur chaque axe
REACTEURS = {"NE": (R, R), "SE": (R, -R), "SO": (-R, -R), "NO": (-R, R)}
B = 860  # départ approché des floraisons, près des bords
FLEURS = {"NE": (0, B), "SE": (B, 0), "SO": (0, -B), "NO": (-B, 0)}  # floraison : réacteur à viser
UNI = Image.new("RGBA", (COTE, COTE), (46, 48, 58, 255))
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)
COUP = (225, 50, 40, 190)
DOME, CIEL = (255, 255, 255, 80), (90, 170, 255)
HALO = (60, 200, 90, 90)


def carte(titre=""):
    return Panneau(fond_carte(CARTE, CENTRE, MARGE, .85, 1), titre, rayon=COTE / 2 / MARGE / UNITES, decalage=0)


def vue(portee):
    """Fond uni pour un signal, `portee` unités entre le centre et le haut du cadre."""
    return Panneau(UNI, rayon=290 / portee, decalage=25)


def bandeau(p, origine, angle, longueur, demi, fond, bord, debut=0):
    """Rectangle partant de `origine` dans la direction `angle`."""
    ux, uy = pol(1, angle)
    pts = [p.pos((origine[0] + ux * l - uy * e, origine[1] + uy * l + ux * e))
           for l, e in ((debut, demi), (longueur, demi), (longueur, -demi), (debut, -demi))]
    p.calque(lambda d: d.polygon(pts, fill=fond, outline=bord, width=4))


def crane(p, pos, r):
    """Crâne noir cerné de rouge, signal du joueur désigné ; `r` en pixels."""
    u, v = p.pos(pos)
    d = ImageDraw.Draw(p.im)
    d.rounded_rectangle([u - r * .55, v + r * .3, u + r * .55, v + r * 1.25], r * .2, fill=(15, 15, 15), outline=ROUGE, width=max(3, int(r * .12)))
    d.ellipse([u - r, v - r, u + r, v + r * .8], fill=(15, 15, 15), outline=ROUGE, width=max(3, int(r * .12)))
    d.rectangle([u - r * .42, v + r * .4, u + r * .42, v + r * .8], fill=(15, 15, 15))
    for x in (-.4, .4):
        d.ellipse([u + (x - .24) * r, v - r * .28, u + (x + .24) * r, v + r * .24], fill=ROUGE)
    for x in (-.2, .2):
        d.line([(u + x * r, v + r * .75), (u + x * r, v + r * 1.1)], fill=ROUGE, width=max(2, int(r * .08)))


def oeil(p, pos, k=1.):
    u, v = p.pos(pos)
    d = ImageDraw.Draw(p.im)
    d.ellipse([u - 80 * k, v - 42 * k, u + 80 * k, v + 42 * k], fill=BLANC, outline=(0, 0, 0), width=5)
    d.ellipse([u - 34 * k, v - 34 * k, u + 34 * k, v + 34 * k], fill=(90, 60, 200))


def bords(p):
    """Bande extérieure électrifiée, entre les réacteurs."""
    for a in (0, 90, 180, 270):
        bandeau(p, (0, 0), a, 1360, R - 190, (255, 220, 60, 85), JAUNE, 1017)


def reacteurs(p, r=36):
    for nom, pos in REACTEURS.items():
        p.jeton(nom, pos, r, CIEL)


def anomalie(p, pos, r=30):
    u, v = p.pos(pos)
    ImageDraw.Draw(p.im).polygon([(u, v - r), (u + r, v), (u, v + r), (u - r, v)], fill=CIEL, outline=BLANC, width=4)


# 1. Plateforme
p = carte("La plateforme, nord en haut")
bords(p)
reacteurs(p)
p.tete(*ARKK, (0, 0), 130)
p.texte("Groupe : au contact d'Arkk", 450, 560, 25, VERT)
p.texte("Bord électrifié", 450, 107, 24, JAUNE)
p.texte("Un réacteur\ndans chaque coin", 450, 710, 25, (150, 205, 255))
bande([p], S / "schema-arene.jpg", "Arkk au centre au début du combat. Ensuite, il peut bouger.", 900)

# 2. Floraisons
p = carte("80 %, 50 % et 30 % : floraisons solaires")
reacteurs(p)
p.tete(*ARKK, (0, 0), 100)
for (cible, pos), n in zip(FLEURS.items(), "1234"):
    x, y = pos
    cx, cy = REACTEURS[cible]
    dx, dy = (cx - x) / R, (cy - y) / R
    p.tete(*FLEUR, pos, 76, OR)
    # flèche le long du bord, vers la droite quand on regarde le bord
    p.fleche((x + (cx - x) * .2, y + (cy - y) * .2), (x + (cx - x) * .78, y + (cy - y) * .78), JAUNE, 13)
    p.jeton(n, (x * .72, y * .72), 28, VERT)
p.joueur((330, -200), BLEU, 1.1)
p.texte("5e joueur : anomalie,\npuis cercle vert", 450, 553, 22, BLEU)
p.texte("Chacun regarde son bord\net part vers la droite", 450, 330, 23, JAUNE)
bande([p], S / "schema-floraisons.jpg", "Sens horaire. Points de départ approchés.", 900)

# 3. Bombe et cercle vert
p = carte("Crâne et cercle vert en même temps")
reacteurs(p, 30)
p.tete(*ARKK, (0, 0), 110)
p.cercle((-150, -230), 180, HALO, VERT, 6)
for pos in ((-150, -170), (-230, -270), (-60, -280)):
    p.joueur(pos, VERT, .85)
p.texte("Cercle vert : au moins deux,\nsi possible trois", 400, 640, 22, VERT)
p.cercle((620, 520), 220, DOME, BLANC, 6)
crane(p, (620, 640), 24)
p.joueur((620, 460), ROUGE, .95)
p.texte("Dôme : joueur désigné,\nseul", 655, 420, 22, ROUGE)
bande([p], S / "schema-crane-vert.jpg", "Exemple : l'anomalie, donc le dôme, apparaît à un endroit variable.", 900)

# 4. Sol qui disparaît
p = carte("Sous 40 % : le sol disparaît")
for x, y, vide in ((-495, 165, True), (165, 495, True), (495, -165, False), (-165, -495, False), (495, 495, False), (-495, -495, True)):
    u, v = p.pos((x, y))
    k = 165 * p.rayon
    boite = [u - k, v - k, u + k, v + k]
    p.calque(lambda d: d.rectangle(boite, fill=(8, 8, 14, 235) if vide else (255, 60, 40, 130), outline=ROUGE, width=5))
reacteurs(p, 30)
p.tete(*ARKK, (-165, 0), 100)
p.texte("Marquée en rouge : va tomber", 560, 672, 22, ROUGE)
p.texte("Absente : chute", 330, 250, 22)
bande([p], S / "schema-sol.jpg", "Dalles choisies à titre d'exemple ; taille d'après Elite Insights.", 900)

# Signaux des attaques, sur fond uni pour rester lisibles à 170 px
q = vue(1000)
q.tete(*ARKK, (-560, -150), 190)
oeil(q, (-560, 470), 1.25)
q.joueur((520, -150), VERT, 2.6)
q.fleche((720, -150), (1150, -150), VERT, 18)
signal(q, S / "signal-oeil.jpg")

q = vue(700)
q.tete(*ARKK, (0, -20), 160)
q.cercle((0, 420), 135, (215, 20, 20), (255, 200, 190), 9)
for r in (330, 430):
    q.cercle((0, -20), r, None, ROUGE, 9)
for s in (-1, 1):
    for x, r in ((560, 95), (800, 110)):
        q.cercle((s * x, -60 if x == 560 else 60), r, (200, 40, 170, 180), VIOLET, 6)
signal(q, S / "signal-fureur.jpg")

q = vue(700)
q.cercle((0, 0), 470, HALO, VERT, 14)
for x, y, c in ((0, 80, VERT), (-240, -130, BLEU), (240, -130, BLEU)):
    q.joueur((x, y), c, 2)
signal(q, S / "signal-vert.jpg")

q = vue(700)
q.cercle((390, 0), 470, DOME, BLANC, 12)
q.joueur((390, -130), ROUGE, 2.3)
crane(q, (390, 260), 65)
anomalie(q, (-640, 0), 95)
q.fleche((-400, 0), (-150, 0), JAUNE, 16)
signal(q, S / "signal-reaffectation.jpg")

q = vue(1000)
q.secteur((-800, 0), 2100, -28, 28, ZONE, BORD)
q.tete(*ARKK, (-800, 0), 160)
q.joueur((350, 0), BLEU, 2.2)
u, v = q.pos((350, 0))
ImageDraw.Draw(q.im).ellipse([u - 95, v - 80, u + 95, v + 110], outline=ROUGE, width=9)
for a, b in (((u, v - 125), (u, v - 45)), ((u, v + 75), (u, v + 155)), ((u - 140, v + 15), (u - 60, v + 15)), ((u + 60, v + 15), (u + 140, v + 15))):
    ImageDraw.Draw(q.im).line([a, b], fill=ROUGE, width=9)
signal(q, S / "signal-rage.jpg")

# Cinq paires de triangles de 30 degrés, tous les 36 degrés
q = vue(1000)
for i in range(5):
    for o in (90 + 36 * i, 270 + 36 * i):
        q.secteur((0, 0), 1200, o - 15, o + 15, COUP if i == 0 else (255, 130, 30, 140 - 22 * i), BORD)
for i in range(5):
    for o in (90 + 36 * i, 270 + 36 * i):
        q.jeton(str(i + 1), pol(720, o), 38, BLANC)
q.tete(*ARKK, (0, 0), 150)
signal(q, S / "signal-horizon.jpg")

q = vue(700)
q.cercle((0, 0), 240, ZONE, BORD, 6)
for r in (400, 540, 670):
    q.cercle((0, 0), r, None, VIOLET, 12)
q.tete(*ARKK, (0, 0), 150)
q.joueur((540, 60), VERT, 1.9)
q.fleche((760, -150), (760, 210), VERT, 14)
signal(q, S / "signal-cascade.jpg")

q = vue(700)
q.cercle((-250, 0), 400, ZONE, ROUGE, 12)
q.tete(*ARKK, (-250, 0), 170)
for d in (-40, -15, 15, 40):
    x, y = pol(560, d)
    q.cercle((x - 250, y), 45, ROUGE, (0, 0, 0), 3)
q.joueur((560, -20), VERT, 2)
signal(q, S / "signal-ecrasement.jpg")

q = vue(700)
q.tete(*ARKK, (-720, 0), 160)
q.fleche((-480, 0), (-250, 0), ROUGE, 16)
q.cercle((60, 0), 170, (215, 20, 20), (255, 200, 190), 9)
q.joueur((560, 330), VERT, 2)
signal(q, S / "signal-chaos.jpg")

q = vue(1000)
for y in (-470, 0, 470):
    bandeau(q, (-1300, y), 0, 2700, 110, COUP, ROUGE)
oeil(q, (-900, 240), .9)
q.joueur((350, 235), VERT, 1.6)
signal(q, S / "signal-rayons.jpg")

# Captures
capture(C / "Arkk.jpg", S / "portrait-arkk.jpg", 480)
cote_a_cote([(C / "Elite_Archdiviner.jpg", "Archidevin élite (70 %)", (.5, .3)),
             (C / "Elite_Brazen_Gladiator.jpg", "Gladiateur élite (40 %)", (.5, .3))], S / "renforts.jpg")
