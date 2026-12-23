# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Dhuum et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile5/dhuum/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile5/dhuum/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Dhuum")
BOSS = (C / "Dhuum.jpg", (.575, .26, .085))
VERTE = (70, 230, 100, 110)
# Faucheurs, dans l'ordre des cercles verts : angle depuis l'est, premier passage
FAUCHEURS = ((26, "1"), (-26, "2"), (-77, "3"), (-128, "4"), (180, "5"), (128, "6"), (77, "7"))


def salle(titre="", k=1, noms=True):
    p = Panneau(Image.new("RGBA", (COTE, COTE), (18, 22, 28, 255)), titre, RAYON * k)
    (u, v), (w, z) = p.pos((-1.12, 1.1)), p.pos((1.12, -1.1))
    p.calque(lambda d: d.rounded_rectangle((u, v, w, z), 80, fill=(44, 54, 60, 255), outline=(110, 130, 130), width=5))
    p.cercle((0, 0), 1, (66, 80, 86, 255), (130, 160, 155), 6)
    q = []
    for i in range(7):
        a = FAUCHEURS[i][0]
        b = FAUCHEURS[(i + 1) % 7][0]
        q += [p.pos(pol(.8, a)), p.pos(pol(.5, (a + (b if b < a else b - 360)) / 2))]
    p.calque(lambda d: d.polygon(q, fill=(36, 44, 50, 255)))
    p.cercle((.98, 0), .2, (60, 220, 140, 120), (90, 255, 170), 5)
    if noms:
        p.texte("trône", *p.pos((1.08, 0)), 21, VERT)
        p.texte("porte", *p.pos((-1.18, 0)), 21)
    return p


def faucheurs(p, r=30, numeros=True, k=1):
    for a, n in FAUCHEURS:
        p.jeton(n if numeros else "F", pol(.8, a), round(r * k), VERT)


# 1. Salle : ordre des cercles verts et apparitions
a = salle("Faucheurs et cercles verts")
faucheurs(a, 32)
for x, y in ((.78, 1.0), (.78, -1.0), (-.95, -.82), (-.95, .82)):
    a.jeton("S", (x, y), 26, ROUGE)
for x, y in ((-.1, .3), (-.1, -.3), (-.32, -.12), (-.32, .12)):
    a.jeton("M", (x, y), 20, OR)
a.arc(.62, 20, -20, JAUNE, 9)
a.texte("Un cercle toutes les 30 s,\nsens horaire, dès 9:30", 450, 846, 24, VERT)
b = salle("Marque de mort supérieure")
b.cercle((0, 0), .3, (255, 150, 40, 130), OR, 7)
b.tete(*BOSS, (0, 0), 120)
for x in (-.16, 0, .16):
    b.joueur((x, .9), BLEU, .85)
b.fleche((.32, .82), (.32, 1.02), JAUNE, 9)
b.texte("dos au mur, au nord", *b.pos((0, 1.14)), 21, BLEU)
b.texte("Repousse vers l'arrière du joueur,\npuis Dhuum aspire", 450, 846, 24, OR)
c = salle("À 10 % : les sept sceaux")
faucheurs(c, 30)
c.cercle((0, 0), .38, (120, 200, 255, 100), BLEU, 7)
c.tete(*BOSS, (0, 0), 110)
for g, _ in FAUCHEURS:
    c.fleche(pol(.42, g), pol(.64, g), JAUNE, 8)
c.texte("Un joueur par sceau, à 10 s près,\npuis retour dans la bulle", 450, 846, 24, JAUNE)
bande([a, b, c], S / "schema-salle.jpg", "1 à 7 : faucheurs, dans l'ordre. S : sbires. M : messagers. Nord en haut.", 1600)

# 2. Où combattre Dhuum
q = []
for titre, tank, groupe, marques, cible in (
        ("8:00 : au nord-est, dos au centre", (.56, .78), (.33, .46), (), None),
        ("Après une marque supérieure : au centre", (.0, -.2), (.0, .12), (), None),
        ("Après une petite marque : on se décale", (.54, -.72), (.33, -.44), ((0, 0),), None)):
    p = salle(titre)
    faucheurs(p, 24)
    for m in marques:
        p.cercle(m, .33, (60, 220, 90, 130), VERT, 8)
        p.texte("2 min", *p.pos(m), 22, VERT)
    p.tete(*BOSS, tuple((x + y) / 2 for x, y in zip(tank, groupe)), 100)
    p.joueur(tank, OR, .9)
    for dx in (-.13, .05, .2):
        p.joueur((groupe[0] + dx, groupe[1] - .06 if groupe[1] > .3 else groupe[1] + .04), BLEU, .7)
    q.append(p)
bande(q, S / "schema-placement.jpg", "Orange : tank, devant Dhuum. Bleu : groupe, derrière lui. Places approximatives.", 1600)

# Signaux
p = salle(k=1.2, noms=False)
p.cercle((0, .02), .55, VERTE, VERT, 16)
p.jeton("F", (0, .02), 60, VERT)
p.joueur((.28, -.12), BLEU, 1.8)
signal(p, S / "signal-cercle-vert.jpg")
p = salle(k=1.2, noms=False)
for r, o in ((.95, 50), (.62, 80), (.32, 130)):
    p.cercle((0, -.05), r, (255, 60, 60, o))
p.joueur((0, -.05), OR, 2)
p.calque(lambda d: d.pieslice((400, 215, 500, 315), -90, 150, fill=(255, 60, 60, 255), outline=(255, 255, 255), width=4))
for x in (-1, -.85):
    p.joueur((x, -.35), BLEU, 1.4)
signal(p, S / "signal-affliction.jpg")
p = salle(k=1.2, noms=False)
p.cercle((0, 0), .62, (60, 220, 90, 130), None)
p.cercle((0, 0), .62, None, (120, 255, 120), 20)
p.tete(*BOSS, (-.3, .1), 170)
p.joueur((-.95, .1), BLEU, 1.8)
signal(p, S / "signal-marque.jpg")
p = salle(k=1.2, noms=False)
for t in (100, 135, 160, 190, 215, 245):
    z = [p.pos((.55 + r * math.cos(math.radians(t + s)), r * math.sin(math.radians(t + s)))) for r, s in ((0, 0), (.45, 6), (.8, -5), (1.4, 3))]
    p.calque(lambda d: d.line(z, fill=(120, 255, 90, 240), width=16, joint="curve"))
p.tete(*BOSS, (.75, 0), 170)
p.joueur((-.5, .12), BLEU, 1.6)
signal(p, S / "signal-massacre.jpg")
p = salle(k=1.2, noms=False)
u, v = p.pos((-.6, 0)), p.pos((.6, 0))
p.calque(lambda d: d.line((u, v), fill=(120, 220, 255, 255), width=14))
for x in (-.55, .55):
    p.fleche((x * 1.2, .3), (x * 1.95, .3), JAUNE, 14)
    p.joueur((x, 0), BLEU, 2)
signal(p, S / "signal-entrave.jpg")
p = salle(k=1.2, noms=False)
p.secteur((-.6, 0), 1.3, -30, 30, (255, 150, 40, 140), OR)
p.fleche((1, 0), (.4, 0), VIOLET, 16)
p.tete(*BOSS, (-.65, 0), 200)
p.joueur((-.12, .68), BLEU, 1.6)
signal(p, S / "signal-taillade.jpg")

capture(C / "Dhuum.jpg", S / "portrait-dhuum.jpg", 760)
