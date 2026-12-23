# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Cardinale Adina et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile7/cardinale-adina/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile7/cardinale-adina/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Cardinale Adina")
ADINA = (C / "Cardinale_Adina.jpg", (.57, .24, .24))
FOND = fond_carte(C / "tuile_arene.png", (143, 135), 72, .55, 1)
SABLE = fond_carte(C / "tuile_arene.png", (143, 135), 72, .42, 14)
PIERRE = (150, 112, 86, 255)
LIGNE, COLONNE = .0465, .0805  # demi-hauteur et pas des dalles dans le repère d'un panneau


def lire_dalles():
    plans, nom = {}, None
    for ligne in (C.parent / "dalles.txt").read_text(encoding="utf-8").splitlines():
        if ligne.startswith("="):
            nom = ligne[2:]
            plans[nom] = []
        elif nom:
            plans[nom].append(ligne)
    return {n: [(c - 11, r - 20, v) for r, l in enumerate(q) for c, v in enumerate(l) if v != "."] for n, q in plans.items()}


def arene(nom, titre=""):
    p = Panneau(SABLE, titre)
    a, h = COLONNE * p.rayon * .66, LIGNE * p.rayon
    im = ImageDraw.Draw(p.im)
    for c, r, v in DALLES[nom]:
        u, w = p.pos((c * COLONNE, -r * LIGNE))
        q = [(u - a, w), (u - a / 2, w - h), (u + a / 2, w - h), (u + a, w), (u + a / 2, w + h), (u - a / 2, w + h)]
        im.polygon(q, fill=(104, 118, 58) if v == "o" else (128, 92, 72), outline=(52, 36, 28))
    p.tete(*ADINA, (0, 0), 84)
    return p


def pilier(p, x, y, r=.075):
    p.cercle((x, y), r, PIERRE, (40, 28, 20), 5)
    p.cercle((x - r * .2, y + r * .25), r * .5, (190, 150, 120, 255))


DALLES = lire_dalles()
a = arene("100", "Départ : cinq piliers déjà debout")
for x, y in ((0, 8), (-5, 1), (5, 1), (-3, -7), (3, -7)):
    x, y = x * COLONNE, y * LIGNE
    pilier(a, x, y, .06)
    n = math.hypot(x, y)
    for s, k in ((-1, VERT), (1, BLEU)):
        a.joueur((x * (1 + .17 / n) - s * y / n * .075, y * (1 + .17 / n) + s * x / n * .075), k, .6)
b = arene("100", "Ensuite : piliers en croissant")
b.joueur((0, -.24), OR, .85)
for x, y in ((-.22, -.42), (0, -.5), (.22, -.42), (-.12, -.58), (.12, -.58)):
    u, v = b.pos((x, y))
    b.calque(lambda d: d.polygon([(u - 14, v + 12), (u, v - 22), (u + 14, v + 12)], fill=(240, 215, 140, 255), outline=(60, 40, 20, 255), width=3))
for t in (0, 45, 90, 135, 180):
    pilier(b, *pol(.56, t), .065)
    for s in (-9, 9):
        b.joueur(pol(.74, t + s), VERT if s < 0 else BLEU, .6)
bande([a, b], S / "schema-arene.jpg", "Vert : porteurs. Bleu : leurs partenaires. Orange : tank. Pointes : stalagmites. Nord en haut.", 1300)

ZONES = {"É": VIOLET, "R": OR}
panneaux = []
for nom, titre, mains, trajet in (
        ("mains75", "À 75 % : deux mains", (("É", -1, 1), ("R", 1, 1)), (((-.25, .65), (.25, .65)),)),
        ("mains50", "À 50 % : quatre mains", (("É", -1, 1), ("R", 1, 1), ("É", 1, -1), ("R", -1, -1)), None),
        ("mains25", "À 25 % : quatre mains", (("É", -1, 1), ("R", 1, 1), ("É", 1, -1), ("R", -1, -1)), None)):
    p = arene(nom, titre)
    for lettre, x, y in mains:
        p.jeton(lettre, (x * .53, y * .74), 36, ZONES[lettre])
    for d, f in trajet or (((.25, -.65), (-.25, -.65)), ((-.32, -.45), (-.32, .45)), ((-.25, .65), (.25, .65))):
        p.fleche(d, f, JAUNE, 9)
    p.texte("départ", *p.pos((-.8, .5) if trajet else (.8, -.5)), 26, JAUNE)
    panneaux.append(p)
bande(panneaux, S / "schema-mains.jpg", "É : Main d'érosion. R : Main d'éruption. Flèches : trajet du groupe. Nord en haut.", 1600)
bande([arene("75", "75 à 50 %"), arene("50", "50 à 25 %"), arene("25", "25 à 0 %")], S / "schema-dalles.jpg",
      "Brun : dalles présentes. Entre elles, du sable mouvant. Nord en haut.", 1600)

p = Panneau(FOND)
for x, o in ((-.6, 90), (0, 150)):
    p.cercle((x, .05), .24, (255, 140, 40, o), OR, 9)
pilier(p, .6, .05, .17)
p.cercle((.6, .05), .32, None, ROUGE, 10)
p.joueur((-.6, .05), BLEU, 1.4)
p.fleche((-.33, .05), (-.24, .05), JAUNE, 9)
p.fleche((.26, .05), (.3, .05), JAUNE, 9)
signal(p, S / "signal-piliers.jpg")
p = Panneau(FOND)
p.tete(*ADINA, (-.75, .1), 150)
pilier(p, .25, .1, .17)
for y in (.25, -.05):
    p.fleche((-.45, y), (.05, y * .6 + .04), ROUGE, 13)
for y in (.24, -.08):
    p.joueur((.62, y), BLEU, 1.2)
signal(p, S / "signal-rochers.jpg")
p = Panneau(FOND)
p.secteur((-.8, .05), 1.6, -28, 28, (255, 140, 40, 130), OR)
p.tete(*ADINA, (-.8, .05), 160)
p.joueur((.3, .05), OR, 1.7)
signal(p, S / "signal-cone.jpg")
p = Panneau(FOND)
for t in (25, 205):
    p.secteur((0, 0), 1.25, t - 7, t + 7, (240, 200, 120, 215), JAUNE)
p.tete(*ADINA, (0, 0), 150)
p.arc(.8, 60, 110, JAUNE, 13)
p.arc(.8, 240, 290, JAUNE, 13)
p.joueur((.6, -.08), BLEU, 1.4)
signal(p, S / "signal-mur.jpg")
p = Panneau(FOND)
for x, y in ((-.5, .2), (-.2, .36), (-.25, -.05), (.1, .15), (.35, .38), (.4, -.02), (.05, -.25)):
    u, v = p.pos((x, y))
    p.calque(lambda d: d.ellipse((u - 44, v - 14, u + 44, v + 26), fill=(255, 140, 40, 130)))
    p.calque(lambda d: d.polygon([(u - 26, v + 12), (u, v - 66), (u + 26, v + 12)], fill=(222, 196, 150, 255), outline=(40, 28, 20, 255), width=5))
signal(p, S / "signal-stalagmites.jpg")
capture(C / "Cardinale_Adina.jpg", S / "portrait-cardinale-adina.jpg", 420)
capture(C / "Access_the_Basalt_Arena.jpg", S / "decor-elementaire.jpg", 900)
capture(C / "Branded_Djinn.jpg", S / "decor-djinn-stigmatise.jpg", 420)
capture(C / "The_Key_of_Ahdashim_screenshot_6.jpg", S / "capture-oeil.jpg", 700, (.2, .08, .8, 1))
capture(C / "Hand_of_erosion_attack.jpg", S / "capture-main-erosion.jpg", 500, (0, 0, .85, .8))
capture(C / "Hand_of_eruption.jpg", S / "capture-main-eruption.jpg")
