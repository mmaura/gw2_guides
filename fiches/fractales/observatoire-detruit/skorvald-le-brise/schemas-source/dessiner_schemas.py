# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Skorvald et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/observatoire-detruit/skorvald-le-brise/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/observatoire-detruit/skorvald-le-brise/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Les distances sont en unités du jeu ; angles et portées viennent d'Elite Insights.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Skorvald")
CARTE = C / "Carte_Observatoire.jpg"
SKOR = (C / "Skorvald.jpg", (.56, .16, .12))
FINAL = (C / "Skorvald_phase_finale.jpg", (.57, .12, .12))
ANOMALIE = (C / "Anomalie_marteau.jpg", (.64, .13, .12))
FLEUR = (C / "Floraison.jpg", (.5, .5, .4))
# Carte : pixel du centre de la plateforme et unités du jeu par pixel, échelle commune à toute la carte (calage d'Artsariiv)
CENTRE, UNITES = (156, 173), 24.07
ILES = {"1": (-1640, -1710), "2": (1730, -1840), "3": (1880, 1690), "4": (-1960, 1930)}
UNI = Image.new("RGBA", (COTE, COTE), (46, 48, 58, 255))
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)
COUP = (225, 50, 40, 190)


def carte(demi, titre=""):
    return Panneau(fond_carte(CARTE, CENTRE, demi, .85, 1), titre, rayon=COTE / 2 / demi / UNITES, decalage=0)


def vue(portee):
    """Fond uni pour un signal, `portee` unités entre le centre et le haut du cadre."""
    return Panneau(UNI, rayon=290 / portee, decalage=25)


def bandeau(p, origine, angle, longueur, demi, fond, bord, debut=0):
    """Rectangle partant de `origine` dans la direction `angle`."""
    ux, uy = pol(1, angle)
    pts = [p.pos((origine[0] + ux * l - uy * e, origine[1] + uy * l + ux * e))
           for l, e in ((debut, demi), (longueur, demi), (longueur, -demi), (debut, -demi))]
    p.calque(lambda d: d.polygon(pts, fill=fond, outline=bord, width=4))


# 1. Plateforme centrale
p = carte(58, "La plateforme centrale, nord en haut")
p.cercle((0, 0), 330, (140, 255, 160, 70), VERT, 5)
p.tete(*SKOR, (0, 0), 130)
p.texte("Groupe : au contact, autour de lui", 450, 625, 25, VERT)
p.texte("Bord : chute mortelle", 450, 835, 26, ROUGE)
bande([p], S / "schema-arene.jpg", "Skorvald au centre. Places approchées.", 900)

# 2. Îles
p = carte(125, "66 % et 33 % : quatre îles, dans cet ordre")
p.tete(*SKOR, (0, 0), 90)
p.fleche((-600, -600), (-1210, -1240), JAUNE, 11)
p.fleche((-1210, -1880), (1160, -1950), JAUNE, 11)
p.fleche((1840, -1320), (1910, 1160), JAUNE, 11)
p.fleche((1420, 1840), (-1420, 1950), JAUNE, 11)
p.fleche((-1530, 1500), (-640, 640), VERT, 11)
for n, pos in ILES.items():
    p.jeton(n, pos, 44, OR)
p.texte("Retour", 300, 285, 24, VERT)
bande([p], S / "schema-iles.jpg", "Les courants ascendants relient les îles.", 900)

# 3. Phase finale
p = carte(58, "Après 33 % : Cyclone solaire")
for d, f in ((250, 45), (295, 95), (340, 190)):
    bandeau(p, (0, 0), d, 1050, 90, (225, 50, 40, f), ROUGE, 200)
p.cercle((0, 0), 230, (220, 20, 20, 190), ROUGE, 6)
p.tete(*FINAL, (0, 0), 130, ROUGE)
p.arc(620, 350, 398, ROUGE, 13)
p.joueur(pol(400, 60), VERT, 1.2)
p.arc(400, 48, -8, VERT, 11)
p.texte("Les coups tournent\n(sens antihoraire)", 745, 215, 22, ROUGE)
p.texte("Aller à leur rencontre :\nune seule esquive", 235, 215, 22, VERT)
p.texte("Zone rouge au centre : ne jamais rester dans son corps", 450, 835, 24, ROUGE)
bande([p], S / "schema-phase-finale.jpg", "Taille de la zone centrale supposée.", 900)

# Signaux des attaques, sur fond uni pour rester lisibles à 170 px
q = vue(1000)
for i, d in enumerate((90, 45, 0, 135)):
    for o in (d, d + 180):
        q.secteur((0, 0), 1200, o - 22, o + 22, COUP if i == 0 else (255, 130, 30, 130 - 28 * i), BORD)
for n, d in zip("1234", (90, 45, 0, 135)):
    for o in (d, d + 180):
        q.jeton(n, pol(690, o), 44, BLANC)
q.tete(*SKOR, (0, 0), 150)
signal(q, S / "signal-horizon.jpg")

q = vue(1000)
q.secteur((0, 0), 1200, -57, 237, COUP, ROUGE)
q.tete(*SKOR, (0, 0), 150)
q.joueur((0, -600), VERT, 2.2)
signal(q, S / "signal-aube.jpg")

q = vue(700)
for r in (250, 430):
    q.cercle((0, 0), r, None, ROUGE, 9)
q.tete(*SKOR, (0, 0), 130)
for x, y in ((-640, 330), (640, 330), (-640, -330), (560, -80)):
    q.cercle((x, y), 230, ZONE, ROUGE, 8)
    q.joueur((x, y), BLEU, 1.6)
signal(q, S / "signal-fureur.jpg")

q = vue(1000)
q.secteur((-800, 0), 2100, -28, 28, ZONE, BORD)
q.tete(*SKOR, (-800, 0), 160)
q.joueur((350, 0), BLEU, 2.2)
u, v = q.pos((350, 0))
ImageDraw.Draw(q.im).ellipse([u - 95, v - 80, u + 95, v + 110], outline=ROUGE, width=9)
for a, b in (((u, v - 125), (u, v - 45)), ((u, v + 75), (u, v + 155)), ((u - 140, v + 15), (u - 60, v + 15)), ((u + 60, v + 15), (u + 140, v + 15))):
    ImageDraw.Draw(q.im).line([a, b], fill=ROUGE, width=9)
signal(q, S / "signal-colere.jpg")

q = vue(700)
for d in (-35, 0, 35):
    bandeau(q, (-560, 0), d, 1300, 90, ZONE, BORD, 60)
q.tete(*SKOR, (-560, 0), 150)
signal(q, S / "signal-cascade.jpg")

q = vue(700)
q.cercle((250, 0), 420, ZONE, BORD, 8)
q.joueur((250, -40), BLEU, 2.2)
u, v = q.pos((250, 260))
d = ImageDraw.Draw(q.im)
d.ellipse([u - 42, v - 42, u + 42, v + 42], fill=(20, 20, 20), outline=ROUGE, width=7)
d.line([(u + 28, v - 30), (u + 58, v - 62)], fill=JAUNE, width=10)
q.tete(*SKOR, (-680, 0), 130)
q.fleche((-480, 0), (-190, 0), JAUNE, 16)
signal(q, S / "signal-enveloppement.jpg")

q = vue(1000)
for y in (-480, 0, 480):
    bandeau(q, (-900, y), 0, 2300, 85, COUP, ROUGE)
q.tete(*SKOR, (-900, 0), 160)
u, v = q.pos((-900, 640))
d = ImageDraw.Draw(q.im)
d.ellipse([u - 80, v - 42, u + 80, v + 42], fill=BLANC, outline=(0, 0, 0), width=5)
d.ellipse([u - 34, v - 34, u + 34, v + 34], fill=(90, 60, 200))
q.joueur((450, 270), VERT, 1.5)
signal(q, S / "signal-sourire.jpg")

q = vue(1000)
bandeau(q, (-1100, 0), 0, 2300, 200, ZONE, BORD)
q.tete(*SKOR, (-1000, 0), 150)
q.joueur((200, 0), VIOLET, 2.2)
q.fleche((-690, 0), (-60, 0), JAUNE, 18)
q.fleche((460, 0), (1000, 0), JAUNE, 18)
signal(q, S / "signal-ruee.jpg")

q = vue(700)
q.cercle((-420, 0), 430, ZONE, BORD, 8)
q.tete(*FLEUR, (-420, 0), 170)
ImageDraw.Draw(q.im).line([q.pos((-200, 0)), q.pos((540, 0))], fill=VIOLET, width=12)
q.joueur((640, 0), BLEU, 2.2)
signal(q, S / "signal-floraison.jpg")

q = vue(1000)
for d, f in ((270, 50), (315, 110), (0, 200)):
    bandeau(q, (0, 0), d, 1500, 150, (225, 50, 40, f), ROUGE, 180)
q.cercle((0, 0), 330, (220, 20, 20, 170), ROUGE, 8)
q.tete(*FINAL, (0, 0), 130, ROUGE)
q.arc(620, 20, 80, JAUNE, 18)
signal(q, S / "signal-cyclone.jpg")

q = vue(700)
q.cercle((0, 0), 280, ZONE, BORD, 8)
for r in (430, 590):
    q.cercle((0, 0), r, None, ROUGE, 10)
q.tete(*ANOMALIE, (0, 0), 150)
bandeau(q, (740, -700), 90, 1400, 70, (105, 100, 92, 255), (0, 0, 0))
q.joueur((590, -20), VERT, 1.8)
signal(q, S / "signal-ecrasement.jpg")

# Captures
capture(C / "Skorvald.jpg", S / "portrait-skorvald.jpg", 480)
capture(C / "Skorvald_phase_finale.jpg", S / "portrait-skorvald-phase-finale.jpg", 480)
capture(C / "Floraison.jpg", S / "capture-floraison.jpg", 480)
cote_a_cote([(C / "Anomalie_marteau.jpg", "Marteau", (.5, .3)), (C / "Anomalie_hache.jpg", "Hache et masse", (.5, .3)),
             (C / "Anomalie_sceptres.jpg", "Deux sceptres", (.5, .3)), (C / "Anomalie_epees.jpg", "Deux épées", (.5, .3))], S / "anomalies.jpg")
