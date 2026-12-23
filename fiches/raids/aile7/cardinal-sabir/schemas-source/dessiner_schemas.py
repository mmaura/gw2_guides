# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Cardinal Sabir et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile7/cardinal-sabir/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile7/cardinal-sabir/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Cardinal Sabir")
SABIR = (C / "Cardinal_Sabir.jpg", (.5, .3, .2))
FOND = fond_carte(C / "tuile_arene.png", (228, 254), 53, .5, 2)
FOLLET = (120, 210, 255, 255)
ROUGE_SOMBRE = (255, 120, 40, 150)


def dalle(titre="", k=1.0):
    p = Panneau(FOND, titre, RAYON * k)
    q = [p.pos(c) for c in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    p.calque(lambda d: d.rectangle((*q[0], *q[2]), fill=(60, 95, 140, 90), outline=(200, 220, 240, 255), width=6))
    return p


def tornade(p, x, y, r=.09, couleur=(240, 240, 235, 235)):
    u, v = p.pos((x, y))
    r *= p.rayon
    for i in range(4):
        w = r * (1 - i * .22)
        p.calque(lambda d: d.ellipse((u - w, v - r + i * r * .55 - 7, u + w, v - r + i * r * .55 + 9), fill=couleur, outline=(40, 40, 50, 255), width=3))


def tourne(p, sens, dedans=True):
    """Petites tornades : quatre dans les coins, deux à l'est et à l'ouest. sens : 1 inverse des aiguilles, -1 aiguilles."""
    for x, y in ((.74, .74), (-.74, .74), (-.74, -.74), (.74, -.74), (.48, 0), (-.48, 0)):
        tornade(p, x, y + .04, .085)
    if sens:
        for t in (112, 292):
            p.arc(.9, t - 12 * sens, t + 12 * sens, BLANC, 7)
    p.tete(*SABIR, (0, 0), 96)


def groupe(p, x=0, y=-.3):
    for k in (-.1, 0, .1):
        p.joueur((x + k, y), BLEU, .62)


a = dalle("100 à 80 %")
a.tete(*SABIR, (0, 0), 100)
b = dalle("80 à 60 %")
tourne(b, 1)
c = dalle("60 à 50 %")
tourne(c, -1)
for p in (a, b, c):
    groupe(p)
bande([a, b, c], S / "schema-plateformes.jpg", "Blanc : petites tornades et leur sens de rotation. Bleu : groupe, devant Sabir. Nord en haut.", 1600)

a = dalle("50 % : la grande tornade")
tourne(a, 0)
a.cercle((-.62, 0), .27, ROUGE_SOMBRE, OR, 6)
a.arc(.62, 150, 112, OR, 11)
groupe(a, 0, -.42)
a.fleche((-.2, -.42), (-.42, -.3), JAUNE, 9)
b = dalle("Fureur : l'abri derrière elle")
b.calque(lambda d: d.rectangle((*b.pos((-1, 1)), *b.pos((1, -1))), fill=(255, 130, 30, 90)))
b.tete(*SABIR, (0, 0), 96)
b.cercle((0, .62), .27, ROUGE_SOMBRE, OR, 6)
b.arc(.62, 60, 22, OR, 11)
for x, y in ((.7, .7), (-.7, -.7)):
    b.cercle((x, y), .2, (235, 245, 255, 170), BLANC, 6)
for k in (-.08, .08):
    b.joueur((-.7 + k, -.72), BLEU, .62)
b.texte("plus sûr", *b.pos((-.62, -1.12)), 26, JAUNE)
b.texte("moins sûr", *b.pos((.62, 1.12)), 26)
c = dalle("Grands follets")
c.tete(*SABIR, (0, 0), 96)
for n, x, y, u, v in (("40", -1.27, 0, 0, 1), ("30", 0, 1.2, 1, 0), ("20", 1.27, 0, 0, 1), ("10", 0, -1.2, 1, 0)):
    c.calque(lambda d: d.rectangle((*c.pos((x - .17, y + .17)), *c.pos((x + .17, y - .17))), fill=(60, 95, 140, 220), outline=(200, 220, 240, 255), width=4))
    c.jeton(n, (x, y), 34, FOLLET[:3])
for x, y in ((.92, .92), (-.92, .92), (-.92, -.92), (.92, -.92)):
    c.cercle((x, y), .075, (170, 255, 235, 230), BLANC, 5)
bande([a, b, c], S / "schema-finale.jpg", "Orange : mortel. Cercles blancs : abris. 40 à 10 : follets, en % de vie du boss. Ronds clairs des coins : courants.", 1600)

# montée : disposition simplifiée, sans géographie
m = Image.new("RGB", (1300, 360), (28, 34, 46))
d = ImageDraw.Draw(m)
q = Panneau(fond_carte(C / "Voltaic_Wisp.jpg", (795, 780), 480, 1, 0))
petit = q.im.convert("RGB").resize((74, 74), Image.LANCZOS)
places = [(20, 300, 130), (185, 262, 84), (300, 230, 84), (415, 198, 84), (530, 166, 360), (930, 120, 84), (1060, 88, 210)]
for i, (x, y, l) in enumerate(places):
    d.rectangle((x, y, x + l, y + 24), fill=(70, 105, 150), outline=(200, 220, 240), width=3)
    if i in (1, 2, 3, 5):
        m.paste(petit, (x + 5, y - 78))
    if i < 6:
        g, h = x + l, places[i + 1][1]
        d.line((g + 4, y - 6, places[i + 1][0] - 4, h - 4), fill=(255, 225, 110), width=6)
tetes = Image.open(C / "Cardinal_Sabir.jpg").convert("RGB")
k = tetes.width
tetes = tetes.crop((round(.3 * k), round(.1 * k), round(.7 * k), round(.5 * k))).resize((78, 78), Image.LANCZOS)
m.paste(tetes, (1126, 6))
for x, coul in ((585, (240, 240, 235)), (670, (255, 140, 50)), (755, (240, 240, 235)), (840, (255, 140, 50))):
    for i in range(4):
        w = 26 - i * 6
        d.ellipse((x - w, 96 + i * 18, x + w, 106 + i * 18), fill=coul, outline=(30, 30, 40), width=2)
f = police(21)
d.text((20, 344), "départ", font=f, fill=BLANC, anchor="lm")
d.text((190, 316), "follet, puis courant", font=f, fill=(150, 220, 255), anchor="lm")
d.text((534, 212), "tornades : blanches pour monter,\norange mortelles", font=f, fill=BLANC, anchor="la")
d.text((904, 168), "follet", font=f, fill=(150, 220, 255), anchor="la")
d.text((1064, 134), "grande\nplate-forme", font=f, fill=BLANC, anchor="la")
d.text((1284, 340), "SCHÉMA", font=police(24), fill=(255, 220, 90), anchor="rm")
m.save(S / "schema-montee.jpg", quality=88)

p = dalle(k=1.1)
for t in (20, 140, 260):
    x, y = pol(1.3, t)
    p.calque(lambda d: d.line((p.pos((0, 0)), p.pos((x, y))), fill=(255, 140, 40, 210), width=44))
p.tete(*SABIR, (0, -.02), 170)
p.arc(.62, 40, 80, JAUNE, 11)
p.joueur((-.62, .12), BLEU, 1.5)
p.fleche((-.62, -.2), (-.34, -.12), JAUNE, 11)
p.barre()
signal(p, S / "signal-repulsion.jpg")
p = dalle(k=1.1)
for x, y in ((-.7, .3), (-.15, -.25), (.25, .35), (.7, -.05)):
    p.cercle((x, y), .24, (255, 140, 40, 130), OR, 9)
    p.joueur((x, y), BLEU, 1)
signal(p, S / "signal-bris.jpg")
p = dalle(k=1.1)
for r, c_, e in ((.92, OR, 8), (.7, OR, 8), (.45, (170, 220, 255), 24)):
    p.cercle((0, 0), r, None, c_, e)
p.tete(*SABIR, (0, 0), 140)
tornade(p, .72, -.05, .2)
p.joueur((.72, .28), BLEU, 1.3)
signal(p, S / "signal-tempete.jpg")
p = dalle(k=1.1)
p.tete(*SABIR, (0, -.1), 230)
p.cercle((0, -.1), .46, None, (120, 210, 255), 16)
p.barre()
signal(p, S / "signal-bouclier.jpg")
p = dalle(k=1.1)
p.calque(lambda d: d.rectangle((0, 0, 900, 900), fill=(255, 130, 30, 110)))
p.cercle((.55, .3), .34, (235, 245, 255, 235), BLANC, 10)
p.joueur((.55, .3), BLEU, 1.6)
p.tete(*SABIR, (-.35, -.05), 170)
signal(p, S / "signal-fureur.jpg")
p = dalle(k=1.1)
p.cercle((-.2, 0), .62, (255, 110, 30, 120), OR, 12)
tornade(p, -.2, .02, .42, (255, 170, 110, 240))
p.joueur((.75, .05), BLEU, 1.5)
p.fleche((.75, -.22), (.75, -.5), JAUNE, 11)
signal(p, S / "signal-tornade.jpg")
capture(C / "Cardinal_Sabir.jpg", S / "portrait-sabir.jpg", 480)
capture(C / "Nirvanas_Ascent.jpg", S / "decor-ascension.jpg", 900)
capture(C / "Tornado.jpg", S / "decor-tornade.jpg", 420)
capture(C / "The_Key_of_Ahdashim_screenshot_4.jpg", S / "capture-epees.jpg", 700, (.25, .1, .97, 1))
capture(C / "Paralyzing_Wisp.jpg", S / "capture-follet-paralysant.jpg", 500)
capture(C / "Voltaic_Wisp.jpg", S / "capture-follet-voltaique.jpg", 500)
