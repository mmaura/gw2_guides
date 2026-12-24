#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Eparch et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/tour-solitaire/eparch/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/tour-solitaire/eparch/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Distances en unités du jeu, depuis le centre de l'arène. Rayons : Elite Insights.
Calage de la carte du wiki, fait à l'œil avec la carte du combat de gw2wingman (3,7 unités par pixel,
centre au pixel 553 ; 458) : centre au pixel 672 ; 143, environ 28 unités par pixel, rayon de l'arène 1190.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Eparch")
CARTE = C / "Lonely_Tower_Fractal_map.jpg"
EPARCH = (C / "Eparch.jpg", (.6, .3, .26))
CRUAUTE = (C / "Incarnation_of_Cruelty_attack.jpg", (.43, .27, .2))
JUGEMENT = (C / "Incarnation_of_Judgment.jpg", (.52, .33, .4))
AVATAR = (C / "Spinegazer.jpg", (.52, .5, .42))
BORD, ECHELLE = 1190, 28
ZONE, TRAIT = (255, 130, 30, 95), (255, 160, 60)
COUP = (225, 50, 40, 150)
CIEL, ORANGE = (120, 200, 255), (255, 150, 40)
SOL = (46, 50, 44, 255)


def arene(titre, demi=1550, lumiere=.55):
    """Carte du wiki centrée sur l'arène ; `demi` : unités entre le centre et le bord du cadre."""
    p = Panneau(fond_carte(CARTE, (672, 143), demi / ECHELLE, lumiere, 3), titre, rayon=COTE / 2 / demi, decalage=0)
    p.cercle((0, 0), BORD, None, BLANC, 5)
    return p


def vue(portee):
    return Panneau(Image.new("RGBA", (COTE, COTE), SOL), rayon=290 / portee, decalage=25)


def segment(p, a, b, couleur, ep, lisere=6):
    d = ImageDraw.Draw(p.im)
    d.line([p.pos(a), p.pos(b)], fill=(0, 0, 0), width=ep + lisere)
    d.line([p.pos(a), p.pos(b)], fill=couleur, width=ep)


def faille(p, pos, champion, nom, dx=0):
    p.cercle(pos, 150, (255, 60, 40, 110), ROUGE, 6)
    p.tete(*champion, pos, 92, ROUGE)
    u, v = p.pos(pos)
    p.texte(nom, u + dx, v, 22)


# 1. Arène
p = arene("")
p.cercle((0, 0), 400, (255, 130, 30, 60), TRAIT, 5)
p.tete(*EPARCH, (0, 0), 120, ROUGE)
p.texte("Aspiration : rayon 400", 450, 595, 21, OR)
p.texte("Nord", 450, 40, 24)
p.texte("Bord de l'arène", 450, 820, 21)
bande([p], S / "schema-arene.jpg", "Nord en haut. Carte calée à l'œil.", 760)

# 2. Barre de défiance : qui se laisse prendre pour cible
p = arene("")
loin = pol(1010, 215)
segment(p, (0, 0), loin, VIOLET, 16)
p.tete(*EPARCH, (0, 0), 120, VIOLET)
p.joueur(loin, VERT, 1.5)
p.texte("Heal : le plus loin,\naffinités à zéro", 330, 790, 24, VERT)
for ang in (20, 55, 90, 125):
    p.joueur(pol(430, ang), BLEU, 1.3)
p.texte("Les autres : contrôle,\nplus près que le heal", 610, 205, 24, BLEU)
bande([p], S / "schema-barre.jpg", "Côté choisi à titre d'exemple.", 760)

# 3. Phase des failles
a = arene("")
n, s = (0, 960), (0, -960)
faille(a, n, CRUAUTE, "Faille nord", 175)
faille(a, s, JUGEMENT, "Faille sud", 170)
a.cercle((0, 0), 230, (190, 60, 220, 90), VIOLET, 5)
a.tete(*EPARCH, (0, 0), 100, VIOLET)
for x, y in ((-170, -640), (170, -600), (-40, -440)):
    a.tete(*AVATAR, (x, y), 56, OR)
a.fleche((-260, -600), (-200, -260), OR, 9)
for x in (-330, -210):
    a.joueur((x, 900), BLEU, 1.2)
a.joueur((-270, 760), ROUGE, 1.2)
a.joueur((-160, 720), ORANGE, 1.2)
a.joueur((330, -480), VERT, 1.2)
a.texte("1. Le groupe tue\nle champion du nord", 180, 210, 22, BLEU)
a.texte("Un joueur retient\nles avatars", 700, 640, 22, VERT)
a.texte("Avatars :\nne pas laisser\narriver au centre", 190, 610, 22, OR)
b = arene("")
faille(b, s, JUGEMENT, "Faille sud", 170)
b.cercle(n, 150, (255, 255, 255, 110), BLANC, 7)
b.joueur((0, 960), ROUGE, 1.4)
b.texte("2. L'affinité de rage\nferme la faille", 700, 165, 22, ROUGE)
b.tete(*EPARCH, (0, 0), 100, VIOLET)
b.fleche((-420, 800), (-420, -640), CIEL, 14)
b.joueur((-300, -830), ORANGE, 1.2)
b.joueur((-180, -780), BLEU, 1.2)
b.texte("3. Les autres partent\nvers le champion suivant", 220, 480, 22, CIEL)
bande([a, b], S / "schema-failles.jpg", "Places approchées. À 35 % : une troisième faille.", 1300)

# Signaux, lisibles à 170 px
q = vue(1250)
q.cercle((0, 0), 1190, None, (150, 155, 145), 5)
for i in range(30):
    r = 1130 - 29 * i
    q.cercle(pol(r, 25 * i), 110, COUP, ROUGE, 5)
q.tete(*EPARCH, (0, 0), 130, CIEL)
signal(q, S / "signal-pluie.jpg")

q = vue(900)
q.cercle((0, 0), 780, None, TRAIT, 30)
q.cercle((0, 0), 780, (255, 130, 30, 50), None)
q.cercle((0, 0), 260, COUP, ROUGE, 10)
q.tete(*EPARCH, (0, 0), 130, ROUGE)
q.fleche((800, 60), (1130, 60), TRAIT, 24)
q.fleche((-800, 60), (-1130, 60), TRAIT, 24)
signal(q, S / "signal-ecrasement.jpg")

q = vue(560)
cote = 220
for i in range(-3, 4):
    for j in range(-3, 4):
        cx, cy = cote * 1.5 * i, cote * math.sqrt(3) * (j + (i % 2) / 2)
        for k in (0, 60, 120):
            u, v = pol(cote, k), pol(cote, k + 60)
            segment(q, (cx + u[0], cy + u[1]), (cx + v[0], cy + v[1]), ROUGE, 16, 8)
q.joueur((0, -10), BLEU, 2.4)
signal(q, S / "signal-fissures.jpg")

q = vue(900)
for ang in (45, 135, 225, 315):
    segment(q, (0, 0), pol(830, ang), (90, 220, 100), 40, 10)
    q.fleche(pol(700, ang), pol(980, ang), (90, 220, 100), 34)
q.tete(*EPARCH, (0, 0), 140, VERT)
q.joueur((-740, 40), BLEU, 2.4)
signal(q, S / "signal-vague.jpg")

q = vue(650)
q.cercle((0, 0), 400, COUP, ROUGE, 14)
for ang in (0, 60, 120, 180, 240, 300):
    q.fleche(pol(780, ang), pol(470, ang), ORANGE, 20)
q.tete(*EPARCH, (0, 0), 140, ORANGE)
signal(q, S / "signal-aspiration.jpg")

q = vue(560)
for i, x in enumerate((-560, -330, -100)):
    q.cercle((x, -60), 100, COUP if i < 2 else ZONE, VIOLET if i < 2 else TRAIT, 10)
q.joueur((160, -40), BLEU, 2.6)
q.fleche((290, -60), (620, -60), CIEL, 24)
signal(q, S / "signal-pointes.jpg")

q = vue(620)
q.tete(*EPARCH, (-250, -60), 260, VIOLET)
segment(q, (60, -60), (560, -60), VIOLET, 30, 8)
q.joueur((640, -40), VERT, 2.6)
q.barre()
signal(q, S / "signal-consommation.jpg")

# Captures du wiki
capture(C / "Eparch.jpg", S / "portrait-eparch.jpg", 420, (0, 0, 1, 1))
cote_a_cote([(C / "Cerus.jpg", "Cérus", (.5, .4)), (C / "Deimos_(Lonely_Tower_Fractal).jpg", "Deimos", (.5, .4))],
            S / "cerus-et-deimos.jpg", (430, 400))
cote_a_cote([(C / "Incarnation_of_Cruelty_attack.jpg", "Incarnation de cruauté", (.45, .5)),
             (C / "Incarnation_of_Judgment.jpg", "Incarnation de jugement", (.5, .3)),
             (C / "Spinegazer.jpg", "Avatar de rancune", (.5, .4))], S / "ennemis-des-failles.jpg", (380, 420))
capture(C / "Astral_Purifier_Node.jpg", S / "capture-purificateur.jpg", 300, (0, .15, 1, .85))
