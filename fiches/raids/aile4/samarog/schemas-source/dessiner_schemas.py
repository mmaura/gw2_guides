# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Samarog et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile4/samarog/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile4/samarog/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Samarog")
FOND = fond_carte(C / "Carte_arene.png", (183, 165), 130, .8, 1)
BOSS = (C / "Samarog.jpg", (.5, .78, .2))
L, H = .52, .68  # demi-largeur et demi-hauteur de la cour


def cour(titre=""):
    p = Panneau(FOND, titre)
    for x0, y0, x1, y1 in ((-L, H, L, H), (-L, -H, L, -H), (-L, -H, -L, H), (L, -H, L, H)):
        a, b = p.pos((x0, y0)), p.pos((x1, y1))
        p.calque(lambda d: d.line([a, b], fill=(255, 60, 60, 210), width=16))
    return p


def lance(p, pos, r=.17, k=1):
    p.cercle(pos, r, (255, 50, 50, 90), ROUGE, 5)
    u, v = p.pos(pos)
    d = ImageDraw.Draw(p.im)
    d.line([(u, v + 30 * k), (u, v - 26 * k)], fill=(225, 225, 235), width=round(8 * k))
    d.polygon([(u - 12 * k, v - 24 * k), (u + 12 * k, v - 24 * k), (u, v - 58 * k)], fill=(225, 225, 235))


# 1. Placement et phase des prisonniers
a = cour("Contre Samarog")
a.secteur((0, .05), .46, 0, 180, (255, 80, 60, 90), ROUGE)
a.tete(*BOSS, (0, .05), 110)
a.joueur((0, .36), OR, 1)
for x, y in ((-.16, -.22), (.02, -.28), (.19, -.22)):
    a.joueur((x, y), BLEU, .9)
for q in ((.35, .54), (-.33, -.5), (.34, -.5)):
    lance(a, q, .13, .7)
a.texte("joueur fixé", *a.pos((0, .57)), 21, OR)
a.texte("groupe", *a.pos((.02, -.5)), 21, BLEU)
a.texte("Le bord rouge tue", 450, 850, 28, ROUGE)
b = cour("À 66 % et 33 % : les deux prisonniers")
b.tete(*BOSS, (-.74, 0), 110, ROUGE)
b.fleche((-.12, 0), (-.54, 0), JAUNE, 12)
b.jeton("R", (-.27, 0), 32, JAUNE)
b.joueur((-.03, .02), OR, 1)
b.texte("pousseur", *b.pos((.02, -.17)), 21, OR)
b.jeton("G", (-.18, .38), 34, OR)
for x in (-.38, -.02, .12):
    b.joueur((x, .5), BLEU, .9)
b.texte("Pousser R dans Samarog,\npuis frapper G", 450, 850, 27, JAUNE)
b.texte("alcôve", *b.pos((-.82, .27)), 21)
bande([a], S / "schema-cour.jpg", "Nord en haut.", 760)
bande([b], S / "schema-prisonniers.jpg", "R : Rigom. G : Guldhem. Nord en haut.", 760)

# 2. Mode défi : ordre des lances (grille de 4 sur 3, comme sur le plan du wiki)
MOTIFS = (("Vagues 1, 5 et 9", "12 11 10 9 3 2 1 8 4 5 6 7"), ("Vagues 2, 6 et 10", "5 6 7 8 4 3 2 1 12 11 10 9"),
          ("Vagues 3, 7 et 11", "3 7 8 6 2 9 10 5 1 11 12 4"), ("Vagues 4, 8 et 12", "12 2 3 9 1 7 8 4 11 6 5 10"))
im = Image.new("RGB", (1500, 400), (20, 20, 24))
d = ImageDraw.Draw(im)
for i, (t, ordre) in enumerate(MOTIFS):
    x0 = 25 + i * 372
    d.text((x0 + 164, 36), t, font=police(24), fill=JAUNE, anchor="mm")
    for j, n in enumerate(ordre.split()):
        x, y, k = x0 + j % 4 * 82, 70 + j // 4 * 82, int(n)
        d.rectangle((x, y, x + 78, y + 78), fill=(210 - 12 * k, 60 + 6 * k, 60 + 9 * k), outline=(0, 0, 0), width=3)
        d.text((x + 39, y + 39), n, font=police(30), fill=BLANC, anchor="mm")
d.text((25, 362), "Nombre : ordre de chute des lances dans la cour. Rouge : les premières.", font=police(22), fill=BLANC, anchor="lm")
d.text((1475, 362), "SCHÉMA", font=police(22), fill=(255, 220, 90), anchor="rm")
im.save(S / "schema-lances-defi.jpg", quality=88)

# Signaux
p = cour()
p.tete(*BOSS, (-.3, 0), 230)
p.secteur((-.3, 0), 1.15, -90, 90, (255, 80, 60, 110), ROUGE)
p.arc(.62, -50, 48, JAUNE, 16)
p.joueur((-1.02, -.02), BLEU, 2)
signal(p, S / "signal-balayage.jpg")
p = cour()
for r in (.55, .85):
    p.cercle((0, 0), r, None, (255, 235, 190), 22)
p.tete(*BOSS, (0, 0), 200)
p.joueur((.85, .38), BLEU, 2)
p.fleche((1.12, .3), (1.12, .62), JAUNE, 14)
signal(p, S / "signal-onde.jpg")
p = cour()
p.cercle((-.1, 0), .68, (255, 150, 40, 110), OR, 14)
p.cercle((-.1, 0), .3, (70, 230, 100, 120), VERT, 14)
p.joueur((-.22, 0), OR, 1.7)
p.joueur((.02, 0), VERT, 1.7)
for y in (.25, -.25):
    p.joueur((.98, y), BLEU, 1.6)
signal(p, S / "signal-trahison.jpg")
p = cour()
lance(p, (-.4, 0), .5, 3)
p.cercle((.65, 0), .42, (255, 150, 40, 120), OR, 14)
signal(p, S / "signal-lances.jpg")
p = cour()
p.tete(*BOSS, (0, .12), 260, VIOLET)
p.joueur((0, -.42), OR, 2)
p.calque(lambda d: d.rounded_rectangle((210, 190, 690, 232), 10, fill=(20, 20, 20, 255), outline=(255, 255, 255), width=4))
p.calque(lambda d: d.rectangle((220, 199, 560, 223), fill=(90, 210, 230, 255)))
signal(p, S / "signal-brutalisation.jpg")

capture(C / "Samarog.jpg", S / "portrait-samarog.jpg", 520, (0, .28, 1, 1))
