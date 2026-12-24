#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Kanaxai et prépare ses captures. Dépendance : Pillow.

    python3 fiches/fractales/ressac-silencieux/kanaxai/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/fractales/ressac-silencieux/kanaxai/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans raids/aile2/schemas-source/commun.py.
Distances en unités du jeu, depuis le centre de la plateforme. Rayons : Elite Insights.
Places des îles : carte du combat de gw2wingman (16,16 unités par pixel, centre au pixel 201,5 ; 185).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "raids/aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Kanaxai")
KANAXAI = (C / "Kanaxai.jpg", (.465, .2, .2))
OEIL = (C / "Kanaxai_Dread_Visage.jpg", (.51, .455, .24))
BORD = 1115  # rayon de la plateforme
ILES = {"N": (24, 2600), "NO": (-2350, 1730), "O": (-2900, -240), "S": (-1320, -2620), "SE": (1745, -2045)}
FOND = Image.new("RGBA", (COTE, COTE), (30, 20, 34, 255))
JADE, LISERE, ILE = (38, 92, 70, 255), (120, 200, 160), (60, 78, 76, 255)
ZONE, TRAIT = (255, 130, 30, 95), (255, 160, 60)
COUP = (225, 50, 40, 150)
CIEL = (120, 200, 255)


def plateforme(titre, demi, decalage=20):
    """Plateforme de jade ; `demi` : unités entre le centre et le bord du cadre."""
    p = Panneau(FOND, titre, rayon=COTE / 2 / demi, decalage=decalage)
    p.cercle((0, 0), BORD, JADE, LISERE, 5)
    return p


def vue(portee):
    return Panneau(Image.new("RGBA", (COTE, COTE), (36, 62, 56, 255)), rayon=290 / portee, decalage=25)


def trait(p, a, b, couleur, ep):
    d = ImageDraw.Draw(p.im)
    d.line([p.pos(a), p.pos(b)], fill=(0, 0, 0), width=ep + 6)
    d.line([p.pos(a), p.pos(b)], fill=couleur, width=ep)


def aspect(p, pos, r=30):
    p.jeton("A", pos, r, OR)


def vers(a, b, t):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


# 1. Arène et îles
p = plateforme("L'arène et ses cinq îles, nord en haut", 3300)
for nom, (x, y) in ILES.items():
    p.cercle((x, y), 360, ILE, LISERE, 4)
    p.texte({"N": "Nord", "NO": "Nord-ouest", "O": "Ouest", "S": "Sud-sud-ouest", "SE": "Sud-est"}[nom],
            p.pos((x, y))[0] + (45 if nom == "O" else 0), p.pos((x, y))[1] + (-75 if nom == "S" else 75), 21)
p.tete(*KANAXAI, (0, 0), 110, ROUGE)
p.fleche((1250, 0), (2600, 0), VERT, 14)
p.texte("Est : aucune île", p.pos((2000, 0))[0], p.pos((0, 380))[1], 22, VERT)
bande([p], S / "schema-arene.jpg", "Places et distances approchées, d'après la carte du combat.", 900)

# 2. Vitesse effrayante
p = plateforme("Vitesse effrayante : une place par joueur", 1500)
p.cercle((0, 0), 380, COUP, ROUGE, 7)
postes = [pol(830, a) for a in (126, 54, -18, -90, 198)]
for q in postes:
    p.cercle(q, 380, ZONE, TRAIT, 5)
trajet = [(0, 0)] + postes + [(0, 0)]
for a, b in zip(trajet, trajet[1:]):
    p.fleche(vers(a, b, .3), vers(a, b, .7), JAUNE, 8)
for n, q in zip("I II III IV V".split(), postes):
    p.joueur(q, BLEU, 1.1)
    u, v = p.pos(q)
    p.texte(n, u, v - 58, 26, BLANC)
p.tete(*KANAXAI, (0, 0), 100, ROUGE)
p.texte("Zone mortelle", 450, 556, 20, ROUGE)
bande([p], S / "schema-vitesse.jpg", "Exemple de placement. Cercles à l'échelle (rayon 380).", 900)

# 3. Où regarder pendant le Visage effroyable
a = plateforme("100 à 66 % : entre deux Aspects", 1650)
for ang in (90, 18, -54, -126, 162):
    aspect(a, pol(1000, ang), 34)
    a.tete(*OEIL, pol(1330, ang), 72, ROUGE)
a.tete(*OEIL, (0, 0), 120, ROUGE)
a.joueur(pol(640, -18), VERT, 1.5)
a.fleche(pol(830, -18), pol(1450, -18), VERT, 16)
a.texte("Dos à tous les yeux", 450, 610, 26, VERT)
b = plateforme("66 à 33 % : dos à l'île du boss", 3300)
for nom, q in ILES.items():
    b.cercle(q, 360, ILE, LISERE, 4)
b.tete(*OEIL, ILES["NO"], 130, ROUGE)
b.joueur((560, -200), VERT, 1.4)
b.fleche((1000, -230), (2700, -230), VERT, 16)
b.texte("Exemple : boss au nord-ouest", 450, 665, 26)
b.texte("L'est convient", 690, 330, 26, VERT)
c = plateforme("Sous 33 % : dos au boss, sans bouger", 1650)
c.cercle((0, 0), 380, COUP, ROUGE, 6)
for ang in (126, 54, -18, -90, 198):
    q = pol(830, ang)
    c.cercle(q, 380, ZONE, TRAIT, 4)
    c.fleche(pol(1040, ang), pol(1480, ang), VERT, 13)
    c.joueur(q, BLEU, 1.2)
c.tete(*OEIL, (0, 0), 120, ROUGE)
bande([a, b, c], S / "schema-regard.jpg", "Flèches vertes : où regarder. A : Aspect. Places à titre d'exemple.", 1500)

# 4. Tranche-monde
a = plateforme("1. Prendre le lien d'un Aspect", 1650)
for ang, cib in ((100, 0), (190, 1), (-35, 2)):
    q = pol(1000, ang)
    trait(a, q, pol(660, ang), OR, 12)
    aspect(a, q, 38)
    a.joueur(pol(620, ang), BLEU, 1.5)
a.tete(*KANAXAI, (0, 0), 120, ROUGE)
a.joueur((-280, -520), VERT, 1.5)
a.texte("Heal : à l'écart\ndes liens", 270, 720, 26, VERT)
b = plateforme("2. Rejoindre son île et tuer l'Aspect", 3300)
for nom, q in ILES.items():
    b.cercle(q, 360, ILE, LISERE, 4)
b.cercle((0, 0), BORD, ZONE, TRAIT, 7)
for nom in ("N", "O", "SE"):
    q = ILES[nom]
    k = math.hypot(*q)
    depart = vers((0, 0), q, 960 / k)
    b.fleche(vers((0, 0), q, 1250 / k), vers((0, 0), q, 1 - 60 / k), CIEL, 12)
    b.joueur(depart, BLEU, 1)
    aspect(b, vers((0, 0), q, 1 + 190 / k), 26)
b.tete(*KANAXAI, (0, 0), 95, ROUGE)
b.texte("Viser le fond de l'île,\ndepuis le bord", 700, 270, 26, CIEL)
bande([a, b], S / "schema-tranche-monde.jpg", "A : Aspect. Îles choisies à titre d'exemple.", 1400)

# Signaux sans capture, lisibles à 170 px
q = vue(620)
q.cercle((-60, -60), 430, ZONE, TRAIT, 14)
q.cercle((-60, -60), 270, (255, 130, 30, 110), None)
q.fleche((620, 440), (60, 20), CIEL, 24)
q.joueur((-560, 330), VERT, 2.2)
signal(q, S / "signal-vol.jpg")

q = vue(620)
q.tete(*KANAXAI, (0, -90), 330, OR)
q.barre()
signal(q, S / "signal-barre.jpg")

# Captures du wiki, recadrées en 4:3 et éclaircies : l'arène est très sombre


def eclaircir(source, nom, boite, force=1.6, largeur=480):
    im = Image.open(C / source).convert("RGB")
    im = im.crop([round(b * k) for b, k in zip(boite, im.size * 2)])
    im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    ImageEnhance.Brightness(im).enhance(force).save(S / nom, quality=88)


eclaircir("Dread_Visage.jpg", "capture-visage.jpg", (.5, .22, 1, .9), 1.2)
eclaircir("Frightening_Speed.jpg", "capture-vitesse.jpg", (.33, .12, .86, .9))
eclaircir("Rending_Storm.jpg", "capture-tempete.jpg", (.42, .22, 1, .92))
eclaircir("World_Cleaver.jpg", "capture-tranche-monde.jpg", (.05, .05, .96, 1))
eclaircir("Aspect_tether.jpg", "capture-lien.jpg", (.2, .15, .9, .95))
eclaircir("Aspect_island.jpg", "capture-ile.jpg", (.05, .15, .85, .98), 1.4)
capture(C / "Kanaxai.jpg", S / "portrait-kanaxai.jpg", 360, (.05, 0, .95, .72))
capture(C / "Corrupted_First_Mate_Dolus.jpg", S / "portrait-dolus.jpg", 300, (.2, .02, .9, .62))
