# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Ensolyss et prépare son portrait. Dépendance : Pillow.

    python3 fiches/fractales/cauchemars/ensolyss/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/cauchemars/ensolyss/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py, la carte dans le dossier de MAMA.
Distances en unités du jeu. Rayons et bords du Miasme : Elite Insights. Places des autels : carte de gw2wingman.
"""
import sys
from pathlib import Path

FRACTALE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRACTALE.parents[1] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Ensolyss")
CARTE = FRACTALE / "mama/schemas-source/captures/Carte_Cauchemars.jpg"
BOSS = (C / "Ensolyss.jpg", (.5, .41, .12))
# Carte : pixel du centre de la salle, demi-côté affiché, unités du jeu par pixel (calé sur le plancher)
CENTRE, DEMI, UNITES = (227, 302), 46, 25
ECHELLE = COTE / 2 / DEMI / UNITES
SALLE = fond_carte(CARTE, CENTRE, DEMI, .8, 2)
UNI = Image.new("RGBA", (COTE, COTE), (52, 46, 44, 255))
AUTELS = [(15, 452), (502, 116), (303, -440), (-282, -448), (-458, 104)]
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)
MIASME = (170, 20, 40, 130)
LIBRE = (225, 130, 200, 110)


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


# 1. Arène et avancée du Miasme
p = salle("La salle vue de dessus, nord en haut")
anneau(p, (0, 0), 850, 1150, MIASME, ROUGE)
p.cercle((0, 0), 595, None, OR, 6)
p.cercle((0, 0), 280, (70, 130, 255, 90), BLEU, 6)
p.tete(*BOSS, (0, 0), 120)
p.texte("Miasme dès le début (850)", 450, 108, 24, ROUGE)
p.texte("Bord à partir de 66 % (595)", 450, 236, 24, OR)
p.texte("Abri sous 15 % (280)", 450, 578, 24, BLEU)
bande([p], S / "schema-arene.jpg", "Rayons à l'échelle, centre de la carte approché.", 900)

# 2. Autels
p = salle("Les cinq autels, à 66 % et à 33 %")
p.cercle((0, 0), 595, None, OR, 5)
for i, a in enumerate(AUTELS, 1):
    p.cercle(a, 280, (70, 130, 255, 80), BLEU, 6)
p.cercle((0, 0), 75, (*ROUGE, 255), BLANC, 4)
for d in (54, 126, 198, 270, 342):
    p.fleche(pol(110, d), pol(330, d), ROUGE, 9)
for i, a in enumerate(AUTELS, 1):
    p.joueur([k * .8 for k in a], VERT, 1.4)
p.texte("Orbe central", 450, 522, 22, ROUGE)
p.texte("Bord du Miasme", 450, 718, 24, OR)
bande([p], S / "schema-autels.jpg", "Un joueur par cercle, du côté du centre. Flèches : ondes et orbes.", 900)

# 3. Explosion caustique
a, b = salle("1. Deux quarts opposés"), salle("2. Trois secondes après : les deux autres")
for q, angles, avant in ((a, (0, 180), ()), (b, (90, 270), (0, 180))):
    anneau(q, (0, 0), 595, 1150, MIASME, ROUGE)
    for d in angles:
        q.secteur((0, 0), 595, d - 45, d + 45, (255, 110, 20, 185), BORD)
    for d in avant:
        q.secteur((0, 0), 595, d - 45, d + 45, LIBRE, VIOLET)
    q.tete(*BOSS, (0, 0), 110)
a.joueur(pol(330, 78), VERT, 1.7)
b.cercle(pol(330, 78), 30, None, VERT, 5)
b.fleche(pol(330, 70), pol(330, 36), VERT, 10)
b.joueur(pol(350, 12), VERT, 1.7)
bande([a, b], S / "schema-explosion-caustique.jpg", "Orange : va repousser. Violet : vient d'exploser, sûr.", 1200)

# 4. Fin du combat
p = salle("Sous 15 % : l'abri au centre")
anneau(p, (0, 0), 280, 1150, MIASME, ROUGE)
p.cercle((0, 0), 280, (70, 130, 255, 90), BLEU, 6)
p.fleche(pol(860, 150), pol(860, 330), JAUNE, 22)
for x in ((20, 205), (110, 130), (185, 40), (-170, -40), (-50, -170)):
    p.joueur(x, VERT, .9)
p.texte("Miasme", 450, 170, 28, ROUGE)
p.texte("Trajet d'une hallucination (exemple)", 450, 800, 24, JAUNE)
bande([p], S / "schema-fin.jpg", "Sortir de la trajectoire sans quitter la zone bleue.", 900)

# Signaux des attaques, sans fond de carte pour rester lisibles à 170 px
q = vue(700)
anneau(q, (0, 0), 300, 2500, (220, 20, 20, 170), ROUGE)
q.cercle((0, 0), 300, (70, 130, 255, 130), BLEU, 10)
for d in (30, 150, 210, 330):
    q.fleche(pol(820, d), pol(430, d), JAUNE, 16)
q.joueur((0, 20), VERT, 2.4)
signal(q, S / "signal-bulle-arkk.jpg")

q = vue(850)
q.cercle((0, 0), 600, ZONE, BORD, 8)
q.cercle((0, 0), 760, None, JAUNE, 16)
q.tete(*BOSS, (0, 0), 190)
for d in (0, 180):
    q.fleche(pol(620, d), pol(1050, d), JAUNE, 16)
signal(q, S / "signal-coup-1.jpg")

q = vue(850)
for x in ((-620, 330), (560, 400), (-420, -420), (480, -330), (0, 60)):
    q.cercle(x, 300, ZONE, BORD, 8)
    q.tete(*BOSS, x, 110, VIOLET)
signal(q, S / "signal-coup-2.jpg")

q = vue(600)
# Ensolyss regarde vers le haut
q.secteur((0, -150), 530, 10, 170, ZONE, BORD)
q.tete(*BOSS, (0, -150), 170)
signal(q, S / "signal-queue.jpg")

q = vue(600)
u = q.pos((-520, 135)) + q.pos((760, -135))
q.calque(lambda d: d.rectangle(u, fill=ZONE, outline=BORD, width=6))
q.tete(*BOSS, (-580, 0), 190)
q.fleche((-330, 0), (640, 0), JAUNE, 22)
signal(q, S / "signal-embardee.jpg")

q = vue(780)
# Ensolyss regarde vers le haut : quart avant, puis quart gauche
q.secteur((0, -100), 700, 45, 135, (255, 90, 20, 190), BORD)
q.secteur((0, -100), 700, 135, 225, (255, 190, 60, 130), BORD)
q.tete(*BOSS, (0, -100), 150)
q.jeton("1", (0, 390), 58, OR)
q.jeton("2", (-470, -100), 58, JAUNE)
q.joueur((390, -200), VERT, 2.4)
signal(q, S / "signal-quarts.jpg")

q = vue(700)
q.cercle((0, 0), 1300, (255, 120, 30, 110))
q.tete(*BOSS, (0, 0), 190)
for d in (20, 90, 160, 200, 340):
    q.fleche(pol(790 if d != 90 else 650, d), pol(330, d), JAUNE, 18)
signal(q, S / "signal-etreinte.jpg")

q = vue(800)
q.cercle((0, 0), 380, ZONE, ROUGE, 10)
for i in range(8):
    q.fleche(pol(230, 22.5 + 45 * i), pol(690, 22.5 + 45 * i), BORD, 12)
q.cercle((0, 0), 740, None, JAUNE, 14)
q.tete(*BOSS, (0, 0), 130)
signal(q, S / "signal-saccage.jpg")

q = vue(500)
q.secteur((-330, 0), 620, -28, 28, ZONE, BORD)
q.joueur((-360, 0), BLEU, 3)
q.joueur((160, 60), OR, 2.4)
signal(q, S / "signal-cone-toxique.jpg")

capture(C / "Ensolyss.jpg", S / "portrait-ensolyss.jpg", 480)
