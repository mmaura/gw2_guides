#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Ai et prépare ses portraits. Dépendance : Pillow.

    python3 fiches/fractales/pic-de-sunqua/ai/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/pic-de-sunqua/ai/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Les distances sont en unités du jeu ; les rayons viennent d'Elite Insights.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Ai")
CARTE = C / "Carte_Sunqua.jpg"
CLAIRE = (C / "Sorrowful_Spellcaster.jpg", (.45, .19, .2))
SOMBRE = (C / "Ai_Keeper_of_the_Peak.jpg", (.45, .23, .22))
# Carte : pixel du centre de l'arène et unités du jeu par pixel (rayon de 1,5k, soit 67 pixels)
CENTRE, UNITES, MARGE = (921, 536.4), 22.4, 76
UNI = Image.new("RGBA", (COTE, COTE), (46, 48, 58, 255))
NUIT = Image.new("RGBA", (COTE, COTE), (24, 18, 38, 255))
ZONE, BORD = (255, 120, 30, 120), (255, 150, 60)
COUP = (225, 50, 40, 190)
HALO = (60, 200, 90, 90)
AIR, EAU, OMBRE = (150, 235, 255), (70, 110, 235), (150, 70, 220)
OMBRE_ZONE = (150, 70, 220, 105)


def carte(titre, lumiere=.75):
    return Panneau(fond_carte(CARTE, CENTRE, MARGE, lumiere, 1), titre, rayon=COTE / 2 / MARGE / UNITES, decalage=0)


def vue(portee, fond=UNI):
    """Fond uni pour un signal, `portee` unités entre le centre et le haut du cadre."""
    return Panneau(fond, rayon=290 / portee, decalage=25)


def trait(p, a, b, couleur, ep):
    d = ImageDraw.Draw(p.im)
    d.line([p.pos(a), p.pos(b)], fill=(0, 0, 0), width=ep + 6)
    d.line([p.pos(a), p.pos(b)], fill=couleur, width=ep)


def nuage(p, pos, k=1.):
    u, v = p.pos(pos)
    d = ImageDraw.Draw(p.im)
    for plus, c in ((5, (0, 0, 0)), (0, (235, 245, 255))):
        for x, y, r in ((-24, 4, 17), (0, -8, 23), (24, 4, 17)):
            r = r * k + plus
            d.ellipse([u + x * k - r, v + y * k - r, u + x * k + r, v + y * k + r], fill=c)


def meteore(p, pos, intact, k=1.):
    u, v = p.pos(pos)
    d = ImageDraw.Draw(p.im)
    if not intact:
        d.ellipse([u - 46 * k, v - 46 * k, u + 46 * k, v + 46 * k], fill=(255, 110, 20))
    pts = [(u + r * k * math.cos(math.radians(a)), v + r * k * math.sin(math.radians(a)))
           for a, r in ((0, 34), (50, 30), (100, 36), (150, 28), (205, 36), (255, 30), (310, 35))]
    d.polygon(pts, fill=(120, 110, 105), outline=VERT if intact else (90, 20, 0), width=6)


def anneaux(p):
    """Cercles lancés par Ai depuis le centre : distances et rayons d'Elite Insights."""
    for dist, r, n in ((400, 100, 8), (670, 160, 8), (1080, 240, 8)):
        for i in range(n):
            p.cercle(pol(dist, 360 / n * (i + .5)), r, OMBRE_ZONE, None)


def peur(p, pos, taille=30):
    u, v = p.pos(pos)
    d = ImageDraw.Draw(p.im)
    d.ellipse([u - taille, v - taille, u + taille, v + taille], fill=(20, 10, 30), outline=ROUGE, width=5)
    for x in (-.38, .38):
        d.ellipse([u + (x - .16) * taille, v - .25 * taille, u + (x + .16) * taille, v + .15 * taille], fill=ROUGE)


def demon(p, lettre, pos, couleur, r=38):
    p.jeton(lettre, pos, r, couleur)


# 1. Arène
p = carte("L'arène, nord en haut", .9)
p.cercle((0, 0), 600, (140, 255, 160, 45), VERT, 4)
p.tete(*CLAIRE, (0, 0), 110)
p.joueur((-150, -170), VERT, .9)
for a in (55, 145, 215, 325):
    p.joueur(pol(1000, a), BLEU, .9)
p.texte("Un joueur reste\nau contact", 450, 650, 22, VERT)
p.texte("Escalier et singularité", 450, 88, 22)
p.texte("Les quatre autres\ns'écartent", 745, 450, 22, BLEU)
bande([p], S / "schema-arene.jpg", "Cercles de dispersion : chacun porte à 600.", 900)

# 2. Nuages
p = carte("Air : huit nuages, quatre points d'orbes")
for i in range(8):
    nuage(p, pol(1090, 90 - 45 * i), 1.05)
for a in (90, 0, 270, 180):
    for e in (-9, 0, 9):
        p.cercle(pol(690, a + e), 42, BLANC, (40, 120, 160), 3)
p.tete(*CLAIRE, (0, 0), 90, AIR)
for a in (90, 0, 270, 180):
    p.arc(900, a - 8, a - 37, JAUNE, 9)
p.texte("3 orbes = 1 nuage", 450, 325, 22)
p.texte("Tourner tous\ndans le même sens", 450, 562, 22, JAUNE)
bande([p], S / "schema-nuages.jpg", "Places approchées ; sens de rotation au choix.", 900)

# 3. Météores
p = carte("Feu : s'abriter derrière le seul rocher intact")
p.cercle((0, 0), 1480, (255, 90, 20, 70), None)
for a in (45, 135, 315):
    meteore(p, pol(900, a), False)
abri = pol(900, 225)
p.secteur(abri, 520, 205, 245, (60, 200, 90, 150), VERT)
meteore(p, abri, True)
p.joueur(pol(1160, 225), VERT, 1)
p.tete(*CLAIRE, (0, 0), 105, OR)
p.texte("Sans flammes : sûr", 270, 560, 22, VERT)
p.texte("En flammes : éclate\navant l'explosion", 640, 205, 22, OR)
bande([p], S / "schema-meteores.jpg", "Exemple avec le rocher sûr au sud-ouest.", 900)

# 4. Orbes d'eau
p = carte("Eau : orbes sombres dans le sens horaire")
for n, a in zip("1234", (90, 0, 270, 180)):
    p.jeton(n, pol(1130, a), 40, EAU)
for a in (90, 0, 270):
    p.arc(1130, a - 17, a - 70, JAUNE, 9)
trait(p, pol(1010, 90), (0, 560), EAU, 12)
p.joueur((0, 760), VERT, 1)
p.joueur((0, 500), BLEU, 1)
p.tete(*CLAIRE, (0, 0), 100, EAU)
p.texte("Entrer dans le lien\npour le reprendre", 640, 250, 22, VERT)
bande([p], S / "schema-eau.jpg", "Premier orbe au nord. Places exactes approchées.", 900)

# 5. Tristesse, puis Culpabilité
a = carte("66 % à 33 % : une Tristesse", .4)
anneaux(a)
for ang in (45, 135, 225, 315):
    peur(a, pol(1330, ang), 28)
demon(a, "T", pol(670, 60), JAUNE)
a.tete(*SOMBRE, (0, 0), 92, VIOLET)
a.joueur((-190, -200), VERT, .8)
a.joueur((190, -200), VERT, .8)
a.texte("Contrôler depuis le centre", 450, 610, 22, VERT)
b = carte("Sous 33 % : Culpabilité et deux Tristesses", .4)
anneaux(b)
for ang in (45, 135, 225, 315):
    peur(b, pol(1330, ang), 28)
demon(b, "T", pol(700, 125), JAUNE)
demon(b, "T", pol(700, 55), JAUNE)
demon(b, "C", pol(720, 90), OMBRE)
trait(b, (0, 600), (0, 400), OMBRE, 10)
b.joueur((0, 370), BLEU, .8)
b.tete(*SOMBRE, (0, 0), 92, VIOLET)
b.texte("Se relayer dans le lien", 450, 590, 22, BLEU)
bande([a, b], S / "schema-demons.jpg", "T : Tristesse. C : Culpabilité. Crânes : Peurs. Places à titre d'exemple.", 1400)

# Signaux des attaques, sur fond uni pour rester lisibles à 170 px
q = vue(700)
for y in (-380, 0, 380):
    q.calque(lambda d, y=y: d.rectangle([*q.pos((-900, y + 70)), *q.pos((900, y - 70))], fill=ZONE, outline=BORD, width=5))
    q.fleche((-560, y), (-120, y), BLANC, 15)
q.joueur((420, 170), VERT, 1.9)
signal(q, S / "signal-lignes.jpg")

q = vue(800)
q.cercle((-480, 0), 600, ZONE, BORD, 10)
q.cercle((720, 0), 600, ZONE, BORD, 10)
q.joueur((-480, 0), BLEU, 2.1)
q.joueur((720, 0), BLEU, 2.1)
signal(q, S / "signal-dispersion.jpg")

q = vue(520)
q.secteur((-60, 0), 420, -85, 85, ZONE, BORD)
q.tete(*CLAIRE, (-60, 0), 150)
q.joueur((-500, 0), VERT, 2.2)
signal(q, S / "signal-cone.jpg")

q = vue(520)
q.cercle((0, 0), 400, COUP, ROUGE, 12)
q.tete(*CLAIRE, (0, 0), 170)
q.joueur((610, 0), VERT, 2.2)
signal(q, S / "signal-tourbillon.jpg")

q = vue(700)
q.calque(lambda d: d.rectangle([*q.pos((-800, 150)), *q.pos((950, -150))], fill=COUP))
q.tete(*SOMBRE, (-640, 0), 190, VIOLET)
q.fleche((-330, 0), (560, 0), BLANC, 22)
q.joueur((250, 400), VERT, 2)
signal(q, S / "signal-charge.jpg")

q = vue(420)
q.cercle((0, 0), 290, HALO, VERT, 14)
for x, y, c in ((0, 60, VERT), (-140, -80, BLEU), (140, -80, BLEU)):
    q.joueur((x, y), c, 2)
signal(q, S / "signal-vert.jpg")

q = vue(700, NUIT)
u, v = q.pos((-420, 0))
peur(q, (-420, 0), 105)
q.fleche((-130, 0), (170, 0), ROUGE, 18)
q.joueur((480, 0), BLEU, 2.3)
q.fleche((680, 0), (930, 0), VERT, 18)
signal(q, S / "signal-peur.jpg")

q = vue(700, NUIT)
q.cercle((0, -80), 520, (255, 120, 30, 90), BORD, 12)
demon(q, "T", (0, -80), JAUNE, 88)
q.barre()
signal(q, S / "signal-tristesse.jpg")

q = vue(700, NUIT)
demon(q, "C", (-680, 0), OMBRE, 88)
trait(q, (-470, 0), (150, 0), OMBRE, 24)
q.joueur((150, 0), VERT, 2.3)
q.joueur((680, 0), BLEU, 2.3)
signal(q, S / "signal-culpabilite.jpg")

# Portraits
capture(C / "Sorrowful_Spellcaster.jpg", S / "portrait-sorrowful-spellcaster.jpg", 360, (0, 0, 1, .6))
capture(C / "Ai_Keeper_of_the_Peak.jpg", S / "portrait-ai-keeper-of-the-peak.jpg", 360, (0, .02, 1, .52))
