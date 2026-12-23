# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Cairn l'Indomptable et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile4/cairn-l-indomptable/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile4/cairn-l-indomptable/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Cairn l'Indomptable")
FOND = fond_carte(C / "Carte_arene.png", (130, 130), 84, .75, 1)
CAIRN = (C / "Cairn_the_Indomitable.jpg", (.42, .24, .2))
VIF, EAU = (60, 230, 90), (10, 30, 90, 215)


def arene(titre=""):
    p = Panneau(FOND, titre)
    p.cercle((0, 0), .27, None, (255, 240, 150), 5)
    return p


def vert(p, x, y, n):
    r = {1: .07, 2: .11, 4: .17, 0: .13}[n]
    p.cercle((x, y), r, EAU, VIF, 6)
    if n:
        p.texte(str(n), *p.pos((x, y)), 24, VIF)


# 1. Placement
a = arene("Placement dans la rune")
a.tete(*CAIRN, (0, 0), 90)
a.cercle(pol(.27, 90), .1, (90, 190, 255, 120), BLEU, 5)
for i, g in enumerate((0, 180, 270)):
    a.cercle(pol(.3, g), .19, (255, 60, 60, 70), ROUGE, 5)
    a.joueur(pol(.3, g), ROUGE, .8)
a.texte("groupe", *a.pos((0, .5)), 26, BLEU)
a.texte("Agonie", *a.pos((.72, 0)), 26, ROUGE)
a.texte("Rune : hors des éclats de la Nuée", 450, 850, 28, JAUNE)
b = arene("La lame, selon la vie de Cairn")
b.tete(*CAIRN, (0, 0), 90)
for t, g in (("100 %", -90), ("75 %", 0), ("50 %", 90), ("25 %", 180)):
    b.calque(lambda d: d.line([b.pos(pol(.16, g)), b.pos(pol(1, g))], fill=(90, 210, 255, 220), width=20))
    b.texte(t, *b.pos(pol(.68, g)), 25, BLANC)
    b.arc(.9, g + 8, g + 34, JAUNE, 9)
b.texte("Elle tourne dans le sens antihoraire", 450, 850, 28, JAUNE)
bande([a, b], S / "schema-placement.jpg", "Nord en haut. Départ de la lame : au sud, puis un quart de tour par palier.", 1500)

# 2. Cercles verts numérotés
MOTIFS = (("100 à 75 %", ((-.18, .3, 4), (-.47, .16, 2), (-.27, -.44, 2), (.1, .29, 1), (.1, -.29, 1))),
          ("75 à 50 %", ((-.14, .27, 2), (.48, .34, 2), (.2, -.28, 4), (-.48, -.22, 1), (-.09, -.48, 1))),
          ("50 à 25 %", ((-.28, .49, 2), (.38, .61, 2), (.85, .05, 1), (-.65, -.3, 1), (-.1, -.66, 4))),
          ("25 à 0 %", ((-.46, .62, 4), (.69, .59, 1), (.48, .22, 2), (.81, .1, 1), (.21, -.8, 2))))
ps = []
for titre, liste in MOTIFS:
    p = arene(titre)
    for x, y, n in liste:
        vert(p, x, y, n)
    p.tete(*CAIRN, (0, 0), 70)
    ps.append(p)
bande(ps, S / "schema-cercles.jpg", "Nombre : joueurs nécessaires. Nord en haut.", 1600)

# Signaux
p = arene()
p.tete(*CAIRN, (0, .3), 170)
for x, y in ((-.55, -.2), (.1, -.35), (.65, .05)):
    p.cercle((x, y), .24, (20, 10, 40, 220), OR, 14)
signal(p, S / "signal-deplacement.jpg")
p = arene()
p.cercle((-.1, -.05), .62, (255, 40, 40, 90), ROUGE, 14)
p.joueur((-.1, -.05), ROUGE, 2.4)
for x in (.85, 1.05):
    p.joueur((x, .3), BLEU, 1.8)
signal(p, S / "signal-agonie.jpg")
p = arene()
for (x, y), r, n in (((-.5, .05), .4, 2), ((.55, .1), .3, 1)):
    p.cercle((x, y), r, EAU, VIF, 14)
    for i in range(n):
        p.cercle((x + (i - (n - 1) / 2) * .2, y + .22), .06, (255, 245, 190, 255), JAUNE, 4)
for x in (-.65, -.35, .55):
    p.joueur((x, -.12), BLEU, 1.5)
signal(p, S / "signal-cercles-verts.jpg")
p = arene()
p.calque(lambda d: d.line([p.pos((0, .1)), p.pos((1.2, -.25))], fill=(90, 210, 255, 230), width=46))
p.tete(*CAIRN, (0, .1), 190)
p.arc(.75, 0, 60, JAUNE, 18)
signal(p, S / "signal-balayage.jpg")
p = arene()
for r in (.45, .75, 1.08):
    p.cercle((0, 0), r, None, (10, 10, 14), 30)
    p.cercle((0, 0), r, None, VIOLET, 8)
p.tete(*CAIRN, (0, 0), 170)
p.fleche((.95, -.35), (.4, -.15), JAUNE, 18)
signal(p, S / "signal-onde.jpg")

capture(C / "Cairn_the_Indomitable.jpg", S / "portrait-cairn.jpg", 560)
capture(C / "Cairn_the_Indomitable_Arena.jpg", S / "decor-arene.jpg", 1000)
