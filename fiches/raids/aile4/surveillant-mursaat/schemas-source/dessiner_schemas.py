# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Surveillant mursaat et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile4/surveillant-mursaat/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile4/surveillant-mursaat/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Surveillant mursaat")
FOND = fond_carte(C / "Carte_arene.png", (108, 111), 72, .8, 1)
BOSS = (C / "Mursaat_Overseer.jpg", (.5, .19, .17))
BRUN, ORANGE, PIC, BLEUE = (105, 78, 55, 235), (225, 150, 40, 235), (70, 215, 110, 235), (90, 205, 255, 235)
CASE = 150


def boite(l, c):
    # ligne 0 au nord, colonne 0 à l'ouest
    x, y = 450 - 2 * CASE + c * CASE, 475 - 2 * CASE + l * CASE
    return x, y, x + CASE, y + CASE


def plateau(titre="", couleur=lambda l, c: BRUN):
    p = Panneau(FOND, titre)
    for l in range(4):
        for c in range(4):
            p.calque(lambda d: d.rectangle(boite(l, c), fill=couleur(l, c), outline=(20, 15, 10), width=5))
    return p


def milieu(l, c):
    return (c - 1.5) * CASE / 300, (1.5 - l) * CASE / 300


# 1. Départ
p = plateau("Départ : la moitié ouest est à l'ennemi", lambda l, c: ORANGE if c < 2 else BRUN)
for l in range(4):
    x, y = milieu(l, 0)
    p.jeton("É", (x, y), 32, OR)
    p.fleche((x + .15, y), (x + .5, y), OR, 9)
p.calque(lambda d: d.rectangle([300, 325, 600, 625], outline=(120, 220, 255), width=10))
p.tete(*BOSS, (0, 0), 105)
p.texte("É : éclaireur de jade. Cadre bleu : les quatre cases du centre", 450, 850, 23)
q = plateau("Un soldat arrive à l'est", lambda l, c: ORANGE if (l, c) in ((0, 0), (0, 1), (0, 2), (0, 3), (3, 0), (3, 1)) else BRUN)
q.tete(*BOSS, (-.02, .02), 105)
q.jeton("S", milieu(1, 3), 38, ROUGE)
q.cercle(milieu(1, 3), .34, (170, 60, 220, 70), VIOLET, 5)
q.joueur((.52, .06), OR, 1.1)
for x, y in ((.12, .3), (.3, .32), (.18, .12)):
    q.joueur((x, y), BLEU, .9)
q.texte("Orange : joueur de Protéger, au bord de la case du groupe", 450, 850, 23)
bande([p, q], S / "schema-plateau.jpg", "Nord en haut.", 1500)

# 2. Pointes. Les motifs sont décrits nord en haut : 1 = case piquée, lignes du nord au sud, colonnes d'ouest en est.
L = lambda *n: [[1 if l in n else 0 for _ in range(4)] for l in range(4)]
K = lambda *n: [[1 if c in n else 0 for c in range(4)] for _ in range(4)]


def plus(a, b):
    return [[a[l][c] | b[l][c] for c in range(4)] for l in range(4)]


# Le plan d'origine a le nord à droite : sa ligne i devient la colonne i, sa colonne j devient la ligne 3 - j.
lig, col = (lambda i: K(i)), (lambda j: L(3 - j))
COIN = lambda i, j: [[0 if (c in i and 3 - l in j) else 1 for c in range(4)] for l in range(4)]
MOTIFS = (
    ("100 à 75 %", [lig(0), col(0), lig(1), col(1), lig(2), col(2), lig(3), col(3)]),
    ("75 à 50 %", [plus(lig(a), col(b)) for a, b in ((0, 0), (1, 1), (2, 2), (3, 3), (3, 0), (2, 1), (1, 2), (0, 3))]),
    ("50 à 25 %", [plus(plus(lig(0), lig(2)), col(0)), plus(plus(col(1), col(3)), lig(1)), plus(plus(lig(0), lig(2)), col(2)), plus(plus(col(1), col(3)), lig(3)),
                   plus(plus(lig(1), lig(3)), col(0)), plus(plus(col(1), col(3)), lig(2)), plus(plus(lig(1), lig(3)), col(2)), plus(plus(col(0), col(2)), lig(0))]),
    ("25 à 0 %", [COIN((2, 3), (2, 3)), COIN((0, 1), (2, 3)), COIN((0, 1), (0, 1)), COIN((2, 3), (0, 1)),
                  plus(plus(lig(1), lig(2)), plus(col(1), col(2))), COIN((1, 2), (1, 2))]),
)
im = Image.new("RGB", (1500, 900), (20, 20, 24))
d = ImageDraw.Draw(im)
for i, (nom, suite) in enumerate(MOTIFS):
    y0 = 40 + i * 205
    d.text((20, y0 + 72), nom, font=police(24), fill=JAUNE, anchor="lm")
    for j, m in enumerate(suite):
        x0 = 200 + j * 162
        d.text((x0 + 68, y0 - 14), str(j + 1), font=police(18), fill=BLANC, anchor="mm")
        for l in range(4):
            for c in range(4):
                b = (x0 + c * 34, y0 + l * 34, x0 + c * 34 + 34, y0 + l * 34 + 34)
                d.rectangle(b, fill=(60, 185, 95) if m[l][c] else (112, 88, 66), outline=(20, 15, 10), width=3)
        d.rectangle((x0 + 34, y0 + 34, x0 + 102, y0 + 102), outline=(150, 220, 255), width=3)
d.text((20, 872), "Vert : pointes mortelles. Cadre bleu : cases du centre. Nord en haut.", font=police(22), fill=BLANC, anchor="lm")
d.text((1480, 872), "SCHÉMA", font=police(22), fill=(255, 220, 90), anchor="rm")
im.save(S / "schema-pointes.jpg", quality=88)

# 3. Cases bleues du mode défi (plan d'origine : nord à droite)
ps = []
for i, m in enumerate(((3, 0, 1, 2), (2, 1, 0, 3), (1, 2, 3, 0), (0, 3, 2, 1))):
    bleues = {(3 - j, k) for k, j in enumerate(m)}
    ps.append(plateau(f"Motif {i + 1}", lambda l, c: BLEUE if (l, c) in bleues else BRUN))
bande(ps, S / "schema-cases-bleues.jpg", "Bleu : cases où survivre. Chaque joueur a son motif. Nord en haut.", 1600)

# Signaux
p = plateau("", lambda l, c: BRUN)
for c0 in (0, 1):
    for i in range(4):
        for j in range(4):
            x, y = 330 + 240 * c0 * 1.1 - 120 + i * 60, 300 + j * 85
            if c0 == 0:
                p.calque(lambda d: d.polygon([(x - 20, y + 30), (x + 20, y + 30), (x, y - 42)], fill=(80, 245, 130, 230), outline=(0, 60, 20)))
p.joueur((.45, .05), BLEU, 2.4)
signal(p, S / "signal-pointes.jpg")
p = plateau("", lambda l, c: ORANGE if c < 2 else BRUN)
p.joueur((.5, 0), BLEU, 2.4)
signal(p, S / "signal-cases.jpg")
p = plateau("", lambda l, c: BRUN)
p.jeton("É", (0, -.05), 105, (120, 190, 170))
p.cercle((0, -.05), .58, (255, 180, 40, 110), OR, 16)
signal(p, S / "signal-bouclier.jpg")
p = plateau("", lambda l, c: BRUN)
p.cercle((0, -.05), .72, (170, 60, 220, 110), VIOLET, 14)
p.jeton("S", (0, -.05), 95, ROUGE)
p.joueur((.98, .1), BLEU, 1.9)
signal(p, S / "signal-soldat.jpg")

capture(C / "Mursaat_Overseer.jpg", S / "portrait-surveillant.jpg", 520, (0, 0, 1, .8))
