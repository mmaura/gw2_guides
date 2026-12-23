# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Horreur sans âme et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile5/horreur-sans-ame/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile5/horreur-sans-ame/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Horreur sans âme")
FOND = fond_carte(C / "Carte_aile.png", (230, 268), 51, .6, 1)
BOSS = (C / "Soulless_Horror.jpg", (.5, .3, .2))
MORT = (C / "Tormented_Dead.jpg", (.5, .3, .28))


def arene(titre="", k=1):
    p = Panneau(FOND, titre, RAYON * k)
    p.cercle((0, 0), 1, (90, 105, 125, 90), (190, 210, 230), 6)
    return p


def mur(p, y, x0, x1):
    # tranche de mur horizontale, avec les cornes rouges de la mini-carte
    (a, b), (c, d) = p.pos((x0, y + .07)), p.pos((x1, y - .07))
    p.calque(lambda e: e.rectangle((a, b, c, d), fill=(255, 130, 30, 170), outline=(255, 90, 40, 255), width=5))


# 1. Arène, placement et poussée
a = arene("L'arène rétrécit : 90, 66 et 33 %")
for r, t, g in ((1, "90 %", (255, 80, 60, 70)), (.82, "66 %", (255, 140, 60, 60)), (.64, "33 %", (255, 200, 80, 50))):
    a.cercle((0, 0), r, None, (*g[:3], 230), 6)
    a.texte(t, *a.pos((0, r - .09)), 20, g[:3])
a.cercle((0, 0), .46, (120, 200, 255, 60), BLEU, 5)
a.texte("reste sous 33 %", *a.pos((0, -.28)), 20, BLEU)
b = arene("Placement au sud, vers 80 %")
b.tete(*BOSS, (0, -.5), 100)
b.joueur((0, -.8), OR, 1)
for x in (-.2, 0, .2):
    b.joueur((x, -.24), BLEU, .8)
b.tete(*MORT, (.42, -.3), 80, ROUGE)
b.joueur((.22, -.02), VERT, .9)
b.fleche((.5, -.42), (.98, -.85), JAUNE, 11)
b.joueur((-.42, -.55), OR, 1)
b.texte("tank fixé", *b.pos((-.33, -.92)), 21, OR)
b.texte("second tank", *b.pos((-.72, -.44)), 21, OR)
b.texte("pousseur", *b.pos((.5, .1)), 21, VERT)
b.texte("Mort tourmenté\nhors de l'arène", *b.pos((.95, -1.08)), 21, JAUNE)
c = arene("Un mur : viser le trou")
mur(c, .35, -1, -.2)
mur(c, .35, .2, .6)
for x in (-.7, -.4, .4):
    c.fleche((x, .24), (x, .02), ROUGE, 8)
c.tete(*BOSS, (0, -.35), 90)
c.joueur((0, .02), BLEU, .9)
c.fleche((0, .16), (0, .72), VERT, 12)
c.texte("Toucher le mur tue", 450, 850, 27, ROUGE)
bande([a], S / "schema-arene.jpg", "Nord en haut.", 620)
bande([b, c], S / "schema-placement.jpg", "Orange : tanks. Vert : pousseur. Bleu : groupe. Places approximatives.", 1300)

# Signaux
p = arene(k=1.2)
p.cercle((0, 0), .95, (255, 60, 50, 120), ROUGE, 10)
p.cercle((0, 0), .52, (255, 150, 40, 170), OR, 12)
p.tete(*BOSS, (0, .08), 130)
p.fleche((-.86, -.3), (-.45, -.3), JAUNE, 15)
p.joueur((-.25, -.27), BLEU, 1.2)
signal(p, S / "signal-anneau.jpg")
p = arene(k=1.2)
for t in range(0, 360, 90):
    p.secteur((0, 0), 1, t - 18, t + 18, (255, 130, 40, 150), OR)
p.tete(*BOSS, (0, 0), 170)
p.joueur((.45, .45), BLEU, 1.6)
p.arc(.78, 42, 6, JAUNE, 14)
signal(p, S / "signal-quadruple.jpg")
p = arene(k=1.2)
for t in range(0, 360, 45):
    p.secteur((0, 0), 1, t - 11, t + 11, (255, 130, 40, 150), OR)
p.tete(*BOSS, (0, 0), 150)
p.joueur((.82, .34), BLEU, 1.6)
signal(p, S / "signal-epanouissement.jpg")
p = arene(k=1.2)
mur(p, .3, -1.1, -.25)
mur(p, .3, .35, 1.1)
p.joueur((.05, -.2), BLEU, 1.8)
p.fleche((.05, .02), (.05, .62), VERT, 16)
signal(p, S / "signal-mur.jpg")
p = arene(k=1.2)
p.tete(*BOSS, (0, -.05), 280)
p.calque(lambda d: d.rounded_rectangle((210, 200, 690, 242), 10, fill=(20, 20, 20, 255), outline=(255, 255, 255), width=4))
p.calque(lambda d: d.rectangle((220, 209, 600, 233), fill=(90, 210, 230, 255)))
signal(p, S / "signal-barre.jpg")
p = arene(k=1.2)
p.cercle((0, 0), .62, (255, 50, 50, 130), ROUGE, 12)
p.tete(*MORT, (0, 0), 230, ROUGE)
signal(p, S / "signal-fissure.jpg")

capture(C / "Soulless_Horror.jpg", S / "portrait-horreur-sans-ame.jpg", 520, (0, 0, 1, .62))
capture(C / "Tormented_Dead.jpg", S / "portrait-mort-tourmente.jpg", 420)
