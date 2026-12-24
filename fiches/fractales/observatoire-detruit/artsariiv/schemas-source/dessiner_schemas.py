#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Artsariiv et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/observatoire-detruit/artsariiv/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/observatoire-detruit/artsariiv/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py, la carte dans les captures de Skorvald.
Les distances sont en unités du jeu ; positions des copies, rayons et ordre des cercles viennent d'Elite Insights.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Artsariiv")
CARTE = Path(__file__).resolve().parents[2] / "skorvald-le-brise/schemas-source/captures/Carte_Observatoire.jpg"
ARTS = (C / "Artsariiv.jpg", (.67, .125, .12))
AGATHE = (C / "Agathe.jpg", (.5, .5, .49))
# Carte : pixel du centre de la plateforme et unités du jeu par pixel, calés sur les cartes d'Elite Insights
CENTRE, UNITES = (1403.5, 851), 24.07
COIN = 1073
COINS = {"NO": (-COIN, 1050), "NE": (COIN, 1063), "SO": (-COIN, -1073), "SE": (COIN, -1065)}
BORDS = {"N": (0, 1063), "E": (COIN, 0), "S": (0, -1073), "O": (-COIN, 0)}
# Cercles qui suivent l'Oblitération : (écart au centre sur chaque axe, rayon)
VAGUES = ((1073, 400), (580, 290), (247, 180), (74, 70))
UNI = Image.new("RGBA", (COTE, COTE), (46, 48, 58, 255))
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)
COUP = (225, 50, 40, 190)
MIASME = (170, 50, 200, 130)
DOME = (90, 170, 255, 90)
MARGE = 66


def carte(titre=""):
    return Panneau(fond_carte(CARTE, CENTRE, MARGE, .95, 1), titre, rayon=COTE / 2 / MARGE / UNITES, decalage=0)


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


# 1. Plateforme
p = carte("La plateforme, nord en haut")
for nom, pos in COINS.items():
    p.cercle(pos, 230, MIASME if nom == "NO" else (0, 0, 0, 110), VIOLET, 5)
    if nom != "NO":
        p.jeton(nom, pos, 38, BLANC)
p.tete(*ARTS, COINS["NO"], 110)
p.cercle((0, 0), 230, DOME, (120, 190, 255), 6)
p.texte("Premier coin", 325, 125, 24, VIOLET)
p.texte("Anomalie temporelle,\npuis dôme", 450, 570, 25, (150, 205, 255))
bande([p], S / "schema-arene.jpg", "Elle change de coin pendant le combat. Taille du dôme approchée.", 900)

# 2. Placement quand elle est dans un coin
p = carte("Artsariiv dans un coin")
p.cercle(COINS["NO"], 230, MIASME, VIOLET, 5)
p.tete(*ARTS, COINS["NO"], 100)
for pos in ((-690, 860), (-640, 640), (-850, 560)):
    p.joueur(pos, BLEU, .95)
p.texte("Groupe : au contact, hors du violet", 560, 178, 22, BLEU)
p.cercle((0, 0), 230, DOME, (120, 190, 255), 6)
crane(p, (0, 130), 25)
p.joueur((0, -60), ROUGE, .95)
p.texte("Joueur désigné :\nseul dans le dôme", 450, 575, 22, ROUGE)
p.cercle((700, -560), 230, (255, 255, 255, 60), BLANC, 6)
p.tete(*AGATHE, (700, -390), 95)
p.joueur((700, -640), VERT, .95)
p.texte("Receveur : sous l'agathe\n(sous 66 %)", 690, 745, 22, VERT)
bande([p], S / "schema-coin.jpg", "Exemple au nord-ouest. Lieu du rebond donné à titre d'exemple.", 900)

# 3. Séparations
panneaux = []
for titre, places in (("66 % : cinq copies", COINS), ("33 % : neuf copies", {**COINS, **BORDS})):
    p = carte(titre)
    for pos in places.values():
        p.cercle(pos, 200, MIASME, VIOLET, 4)
        p.tete(*ARTS, pos, 92)
    p.cercle((0, 0), 200, MIASME, OR, 6)
    p.tete(*ARTS, (0, 0), 110, OR)
    p.texte("650 de défiance chacune" if len(places) == 4 else "375 de défiance chacune", 450, 300, 27)
    p.texte("À briser en premier", 450, 565, 27, OR)
    panneaux.append(p)
bande(panneaux, S / "schema-separations.jpg", "Positions des copies d'après Elite Insights.", 1200)

# 4. Oblitération puis cercles
a = carte("Oblitération : 3,2 s")
a.cercle((0, 0), 1300, ZONE, BORD, 6)
a.tete(*ARTS, (0, 0), 100)
for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    a.joueur((sx * 1130, sy * 1130), VERT, .95)
a.texte("Bloquer, esquiver,\nou attendre dans un coin", 450, 650, 27, VERT)
b = carte("Puis quatre vagues de cercles")
for i, (e, r) in enumerate(VAGUES):
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        b.cercle((sx * e, sy * e), r, (225, 50, 40, 190 - 30 * i), ROUGE, 5)
        if i < 3:
            b.jeton(str(i + 1), (sx * e, sy * e), (36, 32, 26)[i], BLANC)
b.jeton("4", (0, 0), 24, BLANC)
for pos in ((0, 900), (0, -900), (900, 0), (-900, 0)):
    b.joueur(pos, VERT, 1.1)
b.texte("Quitter les\ndiagonales", 450, 262, 23, VERT)
bande([a, b], S / "schema-obliteration.jpg", "Rayons, positions et ordre d'après Elite Insights.", 1200)

# Signaux des attaques, sur fond uni pour rester lisibles à 170 px
q = vue(1000)
for d in (-32, 0, 32):
    bandeau(q, (-900, 0), d, 2500, 180, COUP, ROUGE)
q.tete(*ARTS, (-900, 0), 160)
u, v = q.pos((-900, 640))
d = ImageDraw.Draw(q.im)
d.ellipse([u - 80, v - 42, u + 80, v + 42], fill=BLANC, outline=(0, 0, 0), width=5)
d.ellipse([u - 34, v - 34, u + 34, v + 34], fill=(200, 30, 30))
q.joueur((560, -420), VERT, 1.6)
signal(q, S / "signal-sourire.jpg")

q = vue(700)
q.cercle((0, 0), 560, DOME, (150, 210, 255), 12)
q.cercle((0, 0), 360, None, BLANC, 6)
q.joueur((0, -190), BLEU, 2.6)
crane(q, (0, 250), 75)
signal(q, S / "signal-reaffectation.jpg")

q = vue(700)
pts = ((-820, -300), (-330, 60), (130, -260), (560, 60))
for x, y in zip(pts, pts[1:]):
    q.fleche(x, y, JAUNE, 16)
for r in (330, 470):
    q.cercle((560, 60), r, None, ROUGE, 11)
q.tete(*ARTS, (560, 60), 150)
signal(q, S / "signal-bond.jpg")

q = vue(700)
for x, y, r in ((-650, 330, 260), (-120, 380, 200), (430, 330, 300), (-330, -170, 300), (270, -210, 230), (-780, -380, 200), (760, -90, 190)):
    q.cercle((x, y), r, ZONE, BORD, 8)
    q.cercle((x, y), r * .6, None, JAUNE, 5)
q.joueur((60, 60), VERT, 1.7)
signal(q, S / "signal-afflux.jpg")

q = vue(700)
q.cercle((0, 0), 520, ZONE, ROUGE, 16)
q.cercle((0, 0), 250, MIASME, VIOLET, 5)
q.tete(*ARTS, (0, 0), 170)
q.joueur((700, -40), VERT, 2)
signal(q, S / "signal-ecrasement.jpg")

q = vue(700)
q.tete(*ARTS, (-700, 0), 160)
q.fleche((-420, 0), (130, 0), JAUNE, 16)
for x, y in ((250, 220), (420, 270), (230, -200), (440, -230), (600, 40), (590, 190)):
    q.cercle((x, y), 48, ROUGE, (0, 0, 0), 3)
q.cercle((360, 0), 150, (215, 20, 20), (255, 200, 190), 9)
signal(q, S / "signal-bille.jpg")

q = vue(700)
q.cercle((-300, -200), 380, (255, 255, 255, 60), BLANC, 14)
q.joueur((-300, -240), VERT, 2.2)
q.tete(*AGATHE, (-300, 390), 210)
q.fleche((-300, 90), (-300, -60), JAUNE, 14)
q.cercle((520, 170), 190, (255, 255, 255, 40), BLANC, 9)
q.fleche((90, 0), (300, 90), JAUNE, 14)
signal(q, S / "signal-agathe.jpg")

# Captures
capture(C / "Artsariiv.jpg", S / "portrait-artsariiv.jpg", 480)
capture(C / "Agathe.jpg", S / "agathe.jpg", 320)
