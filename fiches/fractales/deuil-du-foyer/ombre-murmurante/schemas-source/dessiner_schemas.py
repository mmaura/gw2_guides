#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Ombre murmurante et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/deuil-du-foyer/ombre-murmurante/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/deuil-du-foyer/ombre-murmurante/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Distances en unités du jeu, depuis le centre de l'arène. Rayons et angles : Elite Insights.
Carte du wiki : salle ronde de droite, centre au pixel 703 ; 447 (à l'œil), 24 unités par pixel
(échelle donnée par l'API pour la carte 1584). Elite Insights cadre le combat sur 3 695 unités de côté.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Ombre murmurante")
CARTE = C / "Kinfall_Fractal_map.jpg"
OMBRE = (C / "Legendary_Whispering_Shadow.jpg", (.42, .2, .24))
ZONE, TRAIT = (255, 130, 30, 95), (255, 160, 60)
COUP = (225, 50, 40, 150)
GLACE, CIEL = (190, 235, 255), (120, 200, 255)
SOL = (30, 48, 66, 255)


def arene(titre="", demi=1950, lumiere=.6):
    """Carte du wiki centrée sur l'arène ; `demi` : unités entre le centre et le bord du cadre."""
    return Panneau(fond_carte(CARTE, (703, 447), demi / 24, lumiere, 2), titre, rayon=COTE / 2 / demi, decalage=0)


def vue(portee, titre=""):
    return Panneau(Image.new("RGBA", (COTE, COTE), SOL), titre, rayon=290 / portee, decalage=25)


def segment(p, a, b, couleur, ep, lisere=6):
    d = ImageDraw.Draw(p.im)
    d.line([p.pos(a), p.pos(b)], fill=(0, 0, 0), width=ep + lisere)
    d.line([p.pos(a), p.pos(b)], fill=couleur, width=ep)


def croix(p, c, k, ep=16):
    x, y = c
    segment(p, (x - k, y - k), (x + k, y + k), (235, 40, 40), ep)
    segment(p, (x - k, y + k), (x + k, y - k), (235, 40, 40), ep)


def feu_vital(p, c):
    p.cercle(c, 250, (190, 235, 255, 45), GLACE, 5)


# 1. Arène
p = arene()
p.secteur((0, 0), 1200, 175, 365, (255, 130, 30, 75), TRAIT)
p.tete(*OMBRE, (0, 0), 120, ROUGE)
for x in (-190, 190):
    feu_vital(p, (x, 290))
    p.joueur((x, 290), BLEU, 1.1)
for c in ((-60, 400), (60, 200), (-330, 180)):
    p.joueur(c, VERT, .9)
p.texte("Deux porteurs du feu vital,\ngroupe derrière le boss", 450, 270, 22, BLEU)
p.texte("Éventail glacial :\n190° devant, rayon 1 200", 450, 645, 22, OR)
p.texte("Nord", 805, 36, 24)
bande([p], S / "schema-arene.jpg", "Place et orientation du boss données à titre d'exemple.", 760)

# 2. Les deux flashs
SPIRES = [pol(560, a) for a in (30, 90, 150, 210, 270, 330)]
a = vue(700, "Flash terrestre : il faut monter")
for r in (260, 420, 720):
    a.cercle((0, 0), r, None, GLACE, 9)
for i, c in enumerate(SPIRES):
    a.cercle(c, 130, ZONE, TRAIT, 6)
    if i in (0, 1, 2):
        a.joueur((c[0], c[1] - 20), BLEU, 1.2)
    a.fleche((c[0] + 75, c[1] - 60), (c[0] + 75, c[1] + 110), ROUGE, 9)
a.tete(*OMBRE, (0, 0), 120, ROUGE)
a.texte("Onde de choc au sol,\npas d'orbe : entrer dans un cercle", 450, 838, 24, BLEU)
b = vue(700, "Flash aérien : il faut rester au sol")
for c in SPIRES:
    b.cercle(c, 130, ZONE, TRAIT, 6)
    croix(b, c, 62, 13)
b.tete(*OMBRE, (0, 0), 120, ROUGE)
b.cercle((0, 260), 95, (240, 250, 255, 235), GLACE, 8)
for c in ((-900, 60), (-800, -90), (-960, -120)):
    b.joueur(c, BLEU, 1.2)
b.texte("Orbe blanc au-dessus du boss,\ncroix rouges : s'éloigner des cercles", 450, 838, 24, BLEU)
bande([a, b], S / "schema-flash.jpg", "Nombre et place des cercles : exemple.", 1300)

# 3. Cercles sur les joueurs
a = vue(700, "Averse de grêle : s'écarter")
for c in (pol(620, k) for k in (18, 90, 162, 234, 306)):
    a.cercle(c, 250, ZONE, TRAIT, 7)
    a.joueur(c, BLEU, 1.3)
a.tete(*OMBRE, (0, 0), 120, ROUGE)
b = vue(700, "Orbe hivernal : se regrouper")
b.cercle((-430, 0), 240, (60, 190, 90, 110), VERT, 9)
for c in ((-430, 100), (-560, 10), (-300, 10), (-500, -110), (-360, -110)):
    b.joueur(c, BLEU, 1.2)
b.tete(*OMBRE, (380, 0), 120, ROUGE)
bande([a, b], S / "schema-cercles.jpg", "Rayons : 250 (orange) et 240 (vert).", 1300)

# Signaux, lisibles à 170 px
q = vue(1200)
for i in range(5):
    q.fleche(pol(200, 90 + 72 * i), pol(1150, 90 + 72 * i), (255, 150, 40), 34)
q.tete(*OMBRE, (0, 0), 150, ROUGE)
signal(q, S / "signal-dents.jpg")

q = vue(1000)
for r in (420, 700, 1000):
    q.cercle((0, 0), r, None, GLACE, 20)
q.tete(*OMBRE, (0, 0), 150, ROUGE)
c = (760, 60)
q.cercle(c, 270, (255, 130, 30, 140), TRAIT, 12)
q.fleche((c[0], c[1] - 180), (c[0], c[1] + 330), (235, 40, 40), 34)
signal(q, S / "signal-terrestre.jpg")

q = vue(1000)
q.cercle((0, 520), 240, (240, 250, 255, 240), GLACE, 18)
q.fleche((330, 300), (330, 760), BLANC, 22)
q.tete(*OMBRE, (0, -120), 230, ROUGE)
for x in (-900, 900):
    q.cercle((x, -430), 250, (255, 130, 30, 140), TRAIT, 12)
    croix(q, (x, -430), 130, 30)
signal(q, S / "signal-aerien.jpg")

q = vue(1250)
q.secteur((0, 0), 1200, 175, 365, (255, 130, 30, 150), TRAIT)
q.tete(*OMBRE, (0, 0), 150, ROUGE)
q.joueur((0, 560), BLEU, 2.4)
q.fleche((330, -420), (330, 520), BLANC, 24)
signal(q, S / "signal-eventail.jpg")

q = vue(1000)
for k in range(4):
    for n in range(4):
        q.cercle(pol(300 + 210 * n, 45 + 90 * k + 26 * n), 200 if n == 3 else 70, (225, 50, 40, 60 + 40 * n), ROUGE, 6)
q.tete(*OMBRE, (0, 0), 150, ROUGE)
signal(q, S / "signal-vortex.jpg")

q = vue(1000)
for k in range(7):
    ang = 20 + 32 * k
    q.fleche(pol(1080, ang), pol(420, ang), (255, 150, 40), 24)
q.icone(ICONES / "divers/targeted-vishen-steelshot.png", (0, 330), 120, ROUGE)
q.joueur((0, -60), BLEU, 3)
signal(q, S / "signal-froid.jpg")

q = vue(600)
q.cercle((0, 0), 480, (60, 190, 90, 130), VERT, 18)
for x in (-230, 0, 230):
    q.joueur((x, 0), BLEU, 2.4)
signal(q, S / "signal-orbe.jpg")

q = vue(800)
for x in (-640, 0, 640):
    q.cercle((x, 0), 270, (255, 130, 30, 140), TRAIT, 16)
    q.joueur((x, 0), BLEU, 2.2)
signal(q, S / "signal-averse.jpg")

q = vue(1000)
q.barre()
q.tete(*OMBRE, (-560, -60), 210, VIOLET)
q.cercle((560, -120), 400, (190, 235, 255, 60), GLACE, 12)
q.joueur((560, -120), BLEU, 2.6)
q.fleche((190, -90), (-170, -90), VIOLET, 26)
signal(q, S / "signal-lumiere.jpg")

# Images du wiki
capture(C / "Legendary_Whispering_Shadow.jpg", S / "portrait-ombre-murmurante.jpg", 500)
capture(C / "Absolution_screenshot_16.jpg", S / "capture-arene.jpg", 1000)
capture(C / "Absolution_screenshot_17.jpg", S / "capture-couvegivres.jpg", 900)
capture(C / "Kinfall_Fractal_CM_-_Dont_take_circle.jpg", S / "capture-croix-rouge.jpg")
