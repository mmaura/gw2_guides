#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Tyran éternel et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/trone-solitaire/tyran-eternel/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/trone-solitaire/tyran-eternel/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Distances en unités du jeu, depuis le centre de l'arène. Rayons et angles : Elite Insights.
Carte du wiki : 21,504 unités par pixel (map_rect de la carte 1636 dans l'API), centre de l'estrade
au pixel 494 ; 492, bord vers 2 200 unités (à l'œil).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Tyran éternel")
CARTE = C / "Solitary_Throne_Fractal_map.jpg"
TYRAN = (C / "Isgarren_Arcane_Battlestaff.jpg", (.5, .13, .13))
GALDRA = (C / "Construct_of_Galdra.jpg", (.5, .22, .3))
ZONE, TRAIT = (255, 130, 30, 95), (255, 160, 60)
COUP = (225, 50, 40, 150)
CIEL, GLACE = (120, 200, 255), (190, 235, 255)
SOL = (34, 36, 62, 255)
BORD = 2200
ELEMENTS = ((90, (255, 110, 50)), (0, (150, 220, 255)), (270, (190, 150, 90)), (180, (215, 160, 255)))


def arene(titre="", lumiere=.6, demi=2550):
    """Carte du wiki centrée sur l'estrade ; `demi` : unités entre le centre et le bord du cadre."""
    return Panneau(fond_carte(CARTE, (494, 492), demi / 21.504, lumiere, 1.5), titre, rayon=COTE / 2 / demi, decalage=0)


def vue(portee):
    return Panneau(Image.new("RGBA", (COTE, COTE), SOL), "", rayon=290 / portee, decalage=25)


def mur(p, angle, longueur, demi_largeur, fond, bord):
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    k = demi_largeur
    pts = [p.pos(q) for q in ((-s * k, c * k), (longueur * c - s * k, longueur * s + c * k),
                              (longueur * c + s * k, longueur * s - c * k), (s * k, -c * k))]
    p.calque(lambda d: d.polygon(pts, fill=fond, outline=bord))


def champ_leger(p, c, r=150):
    """Champ de faible gravité : disque clair et flèche vers le haut."""
    p.cercle(c, r, (225, 240, 255, 120), BLANC, 5)
    p.fleche((c[0], c[1] - r * .55), (c[0], c[1] + r * .7), CIEL, 7)


# 1. Arène et dangers des quatre estrades
a = arene("Feu et foudre")
for ang in (35, 215):
    mur(a, ang, 2000, 55, (255, 90, 30, 190), OR)
a.arc(1500, 45, 78, OR)
a.arc(1500, 225, 258, OR)
for c in ((-1250, 750), (1150, -850)):
    a.cercle(c, 260, (90, 150, 255, 110), CIEL, 6)
    a.joueur(c, BLEU, .9)
a.tete(*TYRAN, (0, 0), 110, ROUGE)
a.texte("Murs de flammes : jusqu'à 2 000 du centre", 450, 800, 26, OR)
a.texte("Éclair sur\nun joueur", 245, 450, 24, CIEL)
b = arene("Terre et glace")
for r in (140, 260, 440, 780, 1340):
    b.cercle((0, 0), r, None, VERT, 6)
b.tete(C / "Rime_Sprite.jpg", (.45, .5, .4), (-1500, 900), 110, GLACE)
b.cercle((-1500, 900), 300, None, ROUGE, 6)
b.joueur((-1850, 100), JAUNE, 1.1)
b.fleche((-1600, 560), (-1770, 290), BLANC, 7)
b.tete(*TYRAN, (0, 0), 80, ROUGE)
b.texte("Lutin du givre : il suit\nson joueur marqué", 230, 520, 24, JAUNE)
b.texte("Anneaux de jade : du centre\njusqu'à 1 340 environ", 450, 800, 26, VERT)
bande([a, b], S / "schema-arene.jpg", "Rayon de l'estrade : environ 2 200. Nombre de murs non confirmé en CM.", 1200)

# 2. Phases à 70 % et à 40 %
a = arene("1. Arrêter les élémentaires")
for ang, coul in ELEMENTS:
    for e in (-14, 14):
        a.fleche(pol(1900, ang + e), pol(1150, ang + e), coul, 7)
        a.cercle(pol(2000, ang + e), 110, (*coul, 235), (0, 0, 0), 4)
for ang in (0, 90, 180, 270):
    a.joueur(pol(850, ang), BLEU, 1.1)
a.joueur((500, 500), VERT, 1.1)
a.cercle((0, 0), 330, (255, 60, 40, 70), ROUGE, 6)
a.tete(*TYRAN, (0, 0), 110, ROUGE)
a.texte("Un DPS par secteur", 450, 868, 26, BLEU)
b = arene("2. S'envoler à la fin")
b.cercle((0, 0), 2450, (255, 60, 40, 75), ROUGE, 6)
for ang, r in ((90, 1050), (0, 1050), (180, 1050), (270, 1050)):
    champ_leger(b, pol(r, ang), 230)
b.joueur((0, 1700), BLEU, 1.1)
b.joueur((1050, 650), VERT, 1.1)
b.tete(*TYRAN, (0, 0), 110, ROUGE)
b.texte("Impact céleste :\ntoute l'estrade, mortel", 450, 745, 24, ROUGE)
b.texte("Champ de faible gravité = abri", 450, 868, 26, CIEL)
bande([a, b], S / "schema-elementaires.jpg", "Places des élémentaires et des champs : exemple.", 1200)

# 3. Phase finale à 1 %
p = arene()
p.cercle((0, 0), 2450, (255, 60, 40, 75), ROUGE, 6)
for ang in (18, 90, 162, 234, 306):
    c = pol(1350, ang)
    champ_leger(p, c, 230)
    d = pol(830, ang)
    p.joueur(d, BLEU, 1)
p.tete(*TYRAN, (0, 0), 120, ROUGE)
p.texte("Chacun dans le champ le plus proche : environ 6 s", 450, 860, 26, CIEL)
bande([p], S / "schema-phase-finale.jpg", "Places des joueurs et des champs : exemple.", 760)

# 4. Signaux
q = vue(650)
q.tete(*TYRAN, (-520, 250), 170, ROUGE)
q.cercle((60, -10), 110, (240, 245, 255, 240), BLANC, 6)
q.fleche((-300, 160), (-80, 55), BLANC, 10)
q.fleche((190, -70), (330, -130), BLANC, 10)
q.joueur((480, -180), JAUNE, 2)
signal(q, S / "signal-explosion-cosmique.jpg")

q = vue(520)
q.cercle((0, 0), 450, (215, 40, 40, 120), ROUGE, 10)
q.cercle((0, 0), 250, (215, 40, 40, 90), None)
q.joueur((0, 0), JAUNE, 2)
signal(q, S / "signal-champ-gravite.jpg")

q = vue(420)
for c in ((-330, 120), (-150, -170), (-60, 130), (130, -60), (260, 170), (350, -120)):
    q.cercle(c, 100, ZONE, TRAIT, 7)
q.joueur((-60, 130), BLEU, 1.8)
signal(q, S / "signal-barrage-astral.jpg")

q = vue(480)
q.secteur((-350, 0), 600, -22.5, 22.5, ZONE, TRAIT)
q.tete(*TYRAN, (-350, 0), 170, ROUGE)
q.joueur((130, 0), JAUNE, 1.9)
signal(q, S / "signal-vague-cosmique.jpg")

q = vue(700)
for i in range(1, 8):
    q.cercle(pol(130 + i * 95, 8), 42, (190, 225, 255, 240), CIEL, 4)
q.arc(560, 25, 62, CIEL, 13)
q.tete(*TYRAN, (0, 0), 170, ROUGE)
signal(q, S / "signal-pulsation-astrale.jpg")

q = vue(1000)
for ang in (20, 200):
    mur(q, ang, 1700, 75, (255, 90, 30, 210), OR)
q.arc(700, 38, 78, OR, 13)
q.arc(700, 218, 258, OR, 13)
q.cercle((0, 0), 130, (70, 40, 30, 255), OR, 6)
q.joueur((480, -430), BLEU, 1.8)
signal(q, S / "signal-murs-flammes.jpg")

q = vue(900)
for r in (260, 440, 780):
    q.cercle((0, 0), r, None, VERT, 16)
q.cercle((0, 0), 110, (90, 80, 50, 255), VERT, 6)
for ang in (0, 180):
    q.fleche(pol(500, ang), pol(740, ang), BLANC, 11)
q.joueur((0, -590), BLEU, 1.6)
signal(q, S / "signal-anneaux-jade.jpg")

q = vue(330)
q.cercle((0, 0), 180, ZONE, CIEL, 9)
pts = [q.pos(t) for t in ((40, 320), (-45, 150), (5, 150), (-30, 40), (75, 200), (25, 200), (90, 320))]
q.joueur((0, -60), JAUNE, 2)
q.calque(lambda d: d.polygon(pts, fill=(150, 215, 255, 255), outline=(0, 0, 0)))
signal(q, S / "signal-eclair.jpg")

q = vue(620)
q.cercle((0, 0), 600, (255, 60, 40, 80), ROUGE, 8)
champ_leger(q, (0, -60), 230)
q.joueur((0, 330), BLEU, 1.9)
signal(q, S / "signal-impact-celeste.jpg")

# 5. Captures du wiki
capture(C / "Solitary_Throne_Fractal.jpg", S / "capture-estrade-centrale.jpg", 820)
capture(TYRAN[0], S / "portrait-tyran-eternel.jpg", 500, (.05, 0, .95, 1))
capture(GALDRA[0], S / "capture-construction-galdra.jpg", 420)
capture(C / "Rime_Sprite.jpg", S / "capture-lutin-du-givre.jpg", 420)
