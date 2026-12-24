# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Siax et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/cauchemars/siax-le-corrompu/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/cauchemars/siax-le-corrompu/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py, la carte dans le dossier de MAMA.
Les distances sont en unités du jeu ; rayons et places des échos viennent d'Elite Insights.
"""
import sys
from pathlib import Path

FRACTALE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRACTALE.parents[1] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Siax")
CARTE = FRACTALE / "mama/schemas-source/captures/Carte_Cauchemars.jpg"
SIAX = (C / "Siax.jpg", (.495, .13, .13))
VOLATILE = (C / "Hallucination_volatile.jpg", (.25, .21, .16))
# Carte : pixel du centre de la salle, demi-côté affiché, unités du jeu par pixel (calé sur le sol clair)
CENTRE, DEMI, UNITES = (231, 492), 52, 25
ECHELLE = COTE / 2 / DEMI / UNITES
SALLE = fond_carte(CARTE, CENTRE, DEMI, .75, 2)
UNI = Image.new("RGBA", (COTE, COTE), (52, 46, 44, 255))
ECHOS_66 = {"N": (170, 829), "E": (799, -254), "S": (-129, -959), "O": (-794, 57)}
ECHOS_33 = {"NE": (855, 405), "SE": (592, -879), "SO": (-810, -688), "NO": (-664, 797)}
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)


def salle(titre=""):
    return Panneau(SALLE, titre, rayon=ECHELLE, decalage=0)


def vue(portee):
    """Fond uni pour un signal, `portee` unités entre le centre et le haut du cadre."""
    return Panneau(UNI, rayon=290 / portee, decalage=25)


def anneau(p, centre, interieur, exterieur, fond, bord=None):
    """Couronne pleine : ce que cercle() ne sait pas dessiner."""
    u, v = p.pos(centre)
    a, b = interieur * p.rayon, exterieur * p.rayon

    def d(o):
        o.ellipse([u - b, v - b, u + b, v + b], fill=fond, outline=bord, width=4)
        o.ellipse([u - a, v - a, u + a, v + a], fill=(0, 0, 0, 0), outline=bord, width=4)
    p.calque(d)


# 1. Arène
p = salle("La salle vue de dessus, nord en haut")
p.cercle((0, 0), 600, None, BORD, 4)
p.tete(*SIAX, (0, 0), 130)
p.fleche((1240, -640), (880, -560), JAUNE, 14)
p.texte("Arrivée", 800, 610, 26, JAUNE)
p.fleche((0, 800), (0, 1010), VERT, 14)
p.texte("Vers Ensolyss", 600, 135, 24, VERT)
p.texte("Cercle orange : portée de la Ruade de queue (600)", 450, 860, 24, BORD)
bande([p], S / "schema-arene.jpg", "Siax au centre. Places approchées.", 900)

# 2. Échos à 66 % et à 33 %
a = salle("66 % : les quatre points cardinaux")
b = salle("33 % : un cran dans le sens horaire")
for p, echos, c in ((a, ECHOS_66, BLEU), (b, ECHOS_33, OR)):
    p.tete(*SIAX, (0, 0), 110)
    for nom, pos in echos.items():
        p.jeton(nom, pos, 46 if len(nom) == 1 else 50, c)
for de, vers in zip(ECHOS_66.values(), ECHOS_33.values()):
    b.cercle(de, 45, (*BLEU, 200), (0, 0, 0), 3)
    k = .2
    b.fleche([d + (v - d) * k for d, v in zip(de, vers)], [d + (v - d) * .72 for d, v in zip(de, vers)], BLEU, 10)
bande([a, b], S / "schema-echos.jpg", "Points bleus : places de 66 %. Chacun suit sa flèche.", 1200)

# Signaux des attaques, sans fond de carte pour rester lisibles à 170 px
q = vue(700)
anneau(q, (0, 0), 420, 2500, (220, 20, 20, 170), ROUGE)
q.tete(*SIAX, (0, 0), 170)
for d in (30, 150, 210, 330):
    q.fleche(pol(850, d), pol(500, d), JAUNE, 16)
q.barre()
signal(q, S / "signal-explosion.jpg")

q = vue(700)
q.tete(*SIAX, (0, 0), 170)
for d in (45, 135, 225, 315):
    for r in (330, 520, 710):
        q.cercle(pol(r, d), 62, (*ROUGE, 255), BLANC, 4)
q.joueur((30, -190), VERT, 1.6)
signal(q, S / "signal-barrage.jpg")

q = vue(480)
q.cercle((0, 0), 360, (255, 110, 30, 90), BORD, 10)
q.cercle((0, 0), 235, (235, 40, 30, 170), ROUGE, 6)
for d in (0, 90, 180, 270):
    q.fleche(pol(150, d), pol(335, d), JAUNE, 16)
q.joueur((0, 20), BLEU, 1.8)
signal(q, S / "signal-hallucination.jpg")

q = vue(480)
q.cercle((-250, 0), 240, ZONE, BORD, 8)
q.tete(*VOLATILE, (-250, 0), 190, VIOLET)
ImageDraw.Draw(q.im).line([q.pos((-80, 0)), q.pos((330, 0))], fill=(235, 90, 235), width=14)
q.joueur((400, 10), BLEU, 2.6)
signal(q, S / "signal-volatile.jpg")

q = vue(640)
# Siax regarde vers le haut
q.secteur((0, -150), 600, 18, 162, ZONE, BORD)
q.tete(*SIAX, (0, -150), 170)
signal(q, S / "signal-queue.jpg")

q = vue(480)
q.tete(*SIAX, (-420, 170), 170)
q.fleche((-230, 110), (0, 40), VERT, 18)
q.cercle((250, -40), 240, (90, 170, 50, 190), VERT, 8)
q.joueur((250, -20), BLEU, 2.2)
signal(q, S / "signal-crachat.jpg")

q = vue(500)
q.secteur((-330, 0), 620, -28, 28, ZONE, BORD)
q.joueur((-360, 0), BLEU, 3)
q.joueur((160, 60), OR, 2.4)
signal(q, S / "signal-cone-toxique.jpg")

q = vue(700)
for i in (1, 3, 5):
    anneau(q, (0, 0), 50 + 100 * i, 150 + 100 * i, (255, 130, 30, 170), BORD)
q.tete(*SIAX, (0, 0), 120)
signal(q, S / "signal-cascade.jpg")

# Captures
capture(C / "Siax.jpg", S / "portrait-siax.jpg", 480)
capture(C / "Autel.jpg", S / "capture-autel.jpg", 900)
capture(C / "Hallucination_cauchemar.jpg", S / "capture-hallucination.jpg", 480, (.1, .0, 1, 1))
capture(C / "Hallucination_volatile.jpg", S / "capture-volatile.jpg", 480)
cote_a_cote([(C / "Hypnoss.jpg", "Hypnoss des Cauchemars", (.45, .3)),
             (C / "Nimross.jpg", "Nimross des Cauchemars", (.5, .3))], S / "kraits.jpg")
