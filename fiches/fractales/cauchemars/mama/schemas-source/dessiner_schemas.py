# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche MAMA et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/cauchemars/mama/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/cauchemars/mama/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Les distances sont en unités du jeu ; les rayons viennent d'Elite Insights.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche MAMA")
MAMA = (C / "MAMA.jpg", (.34, .13, .1))
CHEVALIER = (C / "Chevalier_rappele.jpg", (.45, .26, .27))
# Carte : pixel du centre de la salle, demi-côté affiché, unités du jeu par pixel (calage à l'œil)
CENTRE, DEMI, UNITES = (325, 116), 52, 25.6
ECHELLE = COTE / 2 / DEMI / UNITES
SALLE = fond_carte(C / "Carte_Cauchemars.jpg", CENTRE, DEMI, .7, 2)
UNI = Image.new("RGBA", (COTE, COTE), (52, 46, 44, 255))
EST, NORD_OUEST, SUD = (700, -20), (-230, 610), (-200, -610)
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)
DANGER = (220, 30, 30, 120)


def salle(titre=""):
    return Panneau(SALLE, titre, rayon=ECHELLE)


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
p.cercle((0, 0), 540, None, (255, 90, 90), 4)
p.tete(*MAMA, (0, 0), 120)
for pos, t in ((EST, "75 %"), (NORD_OUEST, "50 %"), (SUD, "25 %")):
    p.cercle(pos, 300, (90, 220, 120, 70), VERT, 4)
    p.tete(*CHEVALIER, pos, 90, VERT)
    u, v = p.pos(pos)
    p.texte(t, u, v + 72, 26, VERT)
p.texte("Cercles verts : abri de l'Extraction", 450, 830, 24, VERT)
p.texte("Cercle rouge : futur Miasme", 450, 870, 24, (255, 150, 150))
bande([p], S / "schema-arene.jpg", "Chevaliers : est, nord-ouest, puis sud.", 900)

# 2. Les deux grandes attaques d'un chevalier
a = salle("1. Extraction : sous le chevalier")
anneau(a, EST, 300, 2000, DANGER, ROUGE)
a.tete(*MAMA, (0, 0), 100)
a.tete(*CHEVALIER, EST, 80, VERT)
for x, y in ((-170, -110), (-60, -215), (90, -215)):
    a.joueur((EST[0] + x, EST[1] + y), BLEU, .8)
a.texte("À moins de 300 : à l'abri", 450, 850, 30, VERT)
b = salle("2. Bond : s'éloigner ou bloquer")
b.cercle(EST, 600, ZONE, BORD, 5)
b.tete(*MAMA, (0, 0), 100)
b.tete(*CHEVALIER, EST, 80, ROUGE)
b.fleche((560, -260), (290, -760), BLEU)
b.joueur((220, -800), BLEU, 1)
b.texte("Rayon 600, deux coups de suite", 450, 850, 30, OR)
bande([a, b], S / "schema-chevalier.jpg", "Exemple avec le chevalier de l'est. MAMA attaque toujours.", 1200)

# 3. Fin du combat
a = salle("33 à 25 % : sortir du Miasme")
a.cercle((0, 0), 540, DANGER, ROUGE, 5)
a.tete(*MAMA, (0, 0), 110)
a.fleche((-60, -230), (-150, -700), BLEU)
a.joueur((-170, -760), BLEU, 1.1)
a.joueur((-20, -760), BLEU, 1.1)
a.texte("Sortir par le sud :\nle dernier chevalier y apparaît", 450, 845, 28)
b = salle("25 % : le chevalier du sud d'abord")
b.cercle((0, 0), 540, DANGER, ROUGE, 5)
b.cercle(SUD, 300, (90, 220, 120, 90), VERT, 5)
b.tete(*CHEVALIER, SUD, 90, VERT)
b.tete(*MAMA, (330, -330), 100)
for x, y in ((-190, -90), (-90, -200), (70, -210)):
    b.joueur((SUD[0] + x, SUD[1] + y), BLEU, .8)
b.texte("MAMA est mobile : garder une esquive\npour son bond", 450, 845, 28)
bande([a, b], S / "schema-phase-finale.jpg", "Zone rouge : Miasme, rayon 540.", 1200)

# Signaux des attaques, sans fond de carte pour rester lisibles à 170 px
q = vue(620)
q.cercle((0, 0), 530, ZONE, BORD, 8)
q.tete(*MAMA, (0, 0), 170)
for d in (20, 200):
    q.arc(330, d, d + 120, JAUNE, 16)
q.barre()
signal(q, S / "signal-explosion.jpg")

q = vue(700)
for i in (1, 3, 5):
    anneau(q, (0, 0), 50 + 100 * i, 150 + 100 * i, (255, 130, 30, 170), BORD)
q.tete(*MAMA, (0, 0), 120)
signal(q, S / "signal-cascade.jpg")

q = vue(700)
q.tete(*MAMA, (-600, 0), 180)
for x, y, c in ((-150, 280, ROUGE), (60, 60, ROUGE), (-120, -230, ROUGE), (380, 330, VERT)):
    q.cercle((x, y), 60, (*c, 255), BLANC, 4)
q.cercle((520, -120), 200, (60, 160, 70, 170), VERT, 6)
signal(q, S / "signal-orbes.jpg")

q = vue(500)
q.secteur((-330, 0), 620, -28, 28, ZONE, BORD)
q.joueur((-360, 0), BLEU, 3)
q.joueur((160, 60), OR, 2.4)
signal(q, S / "signal-cone-toxique.jpg")

q = vue(700)
anneau(q, (0, 0), 300, 2500, (200, 20, 20, 170), ROUGE)
q.cercle((0, 0), 300, (80, 150, 255, 150), BLEU, 10)
q.joueur((-110, -10), BLEU, 2.2)
q.joueur((110, -10), BLEU, 2.2)
signal(q, S / "signal-bulle-arkk.jpg")

q = vue(700)
anneau(q, (0, 0), 300, 2500, (220, 60, 20, 150), ROUGE)
q.tete(*CHEVALIER, (0, 0), 190, VERT)
for d in (30, 150, 210, 330):
    q.fleche(pol(720, d), pol(390, d), JAUNE, 16)
signal(q, S / "signal-extraction.jpg")

q = vue(700)
q.cercle((0, 0), 600, ZONE, BORD, 8)
q.tete(*CHEVALIER, (0, 130), 190)
q.fleche((0, -130), (0, -480), JAUNE, 20)
signal(q, S / "signal-bond-chevalier.jpg")

q = vue(700)
# MAMA regarde vers le haut : premier coup derrière elle, puis sens horaire
for n, (de, vers, r) in enumerate(((225, 315, 640), (150, 210, 520), (60, 120, 520), (-30, 30, 520)), 1):
    q.secteur((0, 0), r, de, vers, ZONE if n > 1 else (230, 40, 30, 170), BORD)
    q.jeton(str(n), pol(400, (de + vers) / 2), 48, JAUNE)
q.tete(*MAMA, (0, 0), 130)
signal(q, S / "signal-courroux.jpg")

q = vue(1000)
for r in (560, 760, 960):
    q.cercle((0, 0), r, None, JAUNE, 12)
q.cercle((0, 0), 350, (230, 40, 30, 170), ROUGE, 8)
q.tete(*MAMA, (0, 0), 170)
signal(q, S / "signal-bond.jpg")

q = vue(700)
q.cercle((0, 0), 540, (190, 20, 30, 190), ROUGE, 8)
q.tete(*MAMA, (0, 0), 150)
signal(q, S / "signal-miasme.jpg")

# Captures
capture(C / "Chevalier_rappele.jpg", S / "capture-chevalier.jpg", 420, (.0, .0, .85, .8))
cote_a_cote([(C / f"Legendary_{n}_Assault_Knight.jpg", t, c) for n, t, c in (
    ("Red_Static", "Statique rouge", (.5, .3)),
    ("Blue_Dynamic", "Dynamique bleu", (.42, .3)),
    ("Green_Synergetic", "Synergétique vert", (.55, .3)))], S / "chevaliers-d-assaut.jpg")
