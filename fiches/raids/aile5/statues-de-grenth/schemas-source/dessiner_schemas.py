# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Statues de Grenth et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile5/statues-de-grenth/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile5/statues-de-grenth/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Statues de Grenth")
FOND_GLACE = fond_carte(C / "Carte_aile.png", (545, 130), 62, .6, 1)
FOND_MORT = fond_carte(C / "Carte_aile.png", (511, 449), 57, .75, 1)
ROI = (C / "Broken_King.jpg", (.6, .42, .18))
MANGEUR = (C / "Eater_of_Souls.jpg", (.5, .3, .2))
OEIL = (C / "Eye_of_Fate.jpg", (.5, .3, .22))
VERTE = (70, 230, 100, 110)

# 1. Rivière des âmes : la carte du jeu, et les dangers de chaque portion
im = Image.open(C / "Carte_aile.png").convert("RGB").crop((190, 195, 630, 400)).resize((1500, 699), Image.LANCZOS)
K = 1500 / 440
d = ImageDraw.Draw(im)


def etiquette(t, x, y, c=BLANC, n=25):
    u, v = (x - 190) * K, (y - 195) * K
    b = d.multiline_textbbox((u, v), t, font=police(n), anchor="mm", align="center")
    d.rounded_rectangle((b[0] - 9, b[1] - 7, b[2] + 9, b[3] + 7), 8, fill=(0, 0, 0))
    d.multiline_text((u, v), t, font=police(n), fill=c, anchor="mm", align="center")


def point(x, y, c, t=""):
    u, v = (x - 190) * K, (y - 195) * K
    d.ellipse((u - 18, v - 18, u + 18, v + 18), fill=c, outline=(0, 0, 0), width=3)
    d.text((u, v), t, font=police(22), fill=(0, 0, 0), anchor="mm")


# places du plan publié par le wiki, ramenées à la carte du jeu


def releve(x, y):
    return 190 + (130 + (x - 127) * .955) / K, 195 + (258 + (y - 211) * .93) / K


for couleur, lettre, places in (
        ((220, 220, 230), "M", ((836, 352), (828, 400), (845, 448), (925, 550), (1015, 607), (1030, 560), (1143, 400), (1192, 258))),
        (ROUGE, "B", ((437, 232), (660, 206), (752, 222), (895, 592), (975, 590), (1084, 530), (1100, 565), (1186, 402))),
        (OR, "D", ((491, 207), (708, 190), (956, 566), (1165, 450), (1197, 316)))):
    for x, y in places:
        point(*releve(x, y), couleur, lettre)
etiquette("Départ : parler à Desmina", 247, 222, JAUNE)
etiquette("Arrivée", 603, 238, VERT)
etiquette("Début : débilitatrices\net bombardiers", 320, 318)
etiquette("Dès le grand virage :\nles murs en plus", 471, 341, n=20)
pied = Image.new("RGB", (1500, 760), (20, 20, 24))
pied.paste(im, (0, 0))
d = ImageDraw.Draw(pied)
d.text((16, 730), "D : débilitatrice. B : bombardier. M : murs. Places approximatives, nord en haut.", font=police(24), fill=BLANC, anchor="lm")
d.text((1484, 730), "SCHÉMA", font=police(24), fill=(255, 220, 90), anchor="rm")
pied.save(S / "schema-riviere.jpg", quality=88)

# 2. Les trois statues
a = Panneau(FOND_GLACE, "Glace : le Roi brisé")
a.cercle((0, 0), .95, (190, 215, 240, 50), BLANC, 5)
for t in (20, 75, 140, 200, 250, 320):
    q = [a.pos(pol(r, t + z)) for r, z in ((.25, 0), (.5, 7), (.72, -4), (.92, 3))]
    a.calque(lambda e: e.line(q, fill=(60, 90, 255, 230), width=13, joint="curve"))
a.secteur((0, 0), .9, 82, 128, (255, 130, 40, 110), OR)
a.tete(*ROI, (0, 0), 110)
a.joueur((-.28, .95), OR, 1)
for x, y in ((.62, -.1), (-.62, .1), (.18, -.66)):
    a.cercle((x, y), .19, VERTE, VERT, 6)
    a.joueur((x, y), BLEU, .8)
a.texte("tank au nord, loin", *a.pos((.28, 1.05)), 20, OR)
a.texte("Un joueur par cercle vert", 450, 850, 26, VERT)
b = Panneau(FOND_MORT, "Mort : le Mangeur d'âmes")
for i, t in enumerate((45, 135, 225, 315)):
    u, v = b.pos(pol(.66, t))
    actif = i == 0
    b.calque(lambda e: e.rounded_rectangle((u - 62, v - 88, u + 62, v + 88), 12, fill=(60, 230, 90, 120) if actif else (40, 40, 50, 170), outline=VERT if actif else (170, 170, 170), width=6))
    for x, y in ((-28, -52), (28, -52), (0, 0), (-28, 52), (28, 52)):
        b.calque(lambda e: e.ellipse((u + x - 15, v + y - 15, u + x + 15, v + y + 15), fill=(255, 220, 90, 255) if actif else (20, 20, 25, 255), outline=(0, 0, 0), width=2))
b.tete(*MANGEUR, (.47, .58), 84)
b.joueur((.8, .82), OR, 1)
b.jeton("A", (-.45, 0), 28, ROUGE)
b.cercle((0, -.62), .2, VERTE, VERT, 6)
b.jeton("P", (0, -.62), 26, VERT)
for x in (.34, .47, .6):
    b.joueur((x, .27), BLEU, .65)
b.texte("Le « tuer » sur la dalle pleine", 450, 850, 26, VERT)
c = Panneau(Image.new("RGBA", (COTE, COTE), (26, 28, 38, 255)), "Ténèbres : les deux yeux")
for y0, y1, g in ((.98, .22, (45, 50, 66)), (.2, -.2, (112, 104, 86)), (-.22, -.98, (45, 50, 66))):
    (u, v), (w, z) = c.pos((-1.15, y0)), c.pos((1.15, y1))
    c.calque(lambda e: e.rectangle((u, v, w, z), fill=(*g, 255), outline=(150, 150, 160), width=4))
for x, y, l, h in ((-.8, .8, .04, .3), (-.45, .55, .3, .04), (.35, .8, .04, .3), (.75, .5, .3, .04), (-.8, -.5, .3, .04), (-.35, -.8, .04, .3), (.45, -.52, .3, .04), (.8, -.8, .04, .3)):
    (u, v), (w, z) = c.pos((x - l / 2, y + h / 2)), c.pos((x + l / 2, y - h / 2))
    c.calque(lambda e: e.rectangle((u, v, w, z), fill=(150, 150, 165, 255)))
for s, x in ((1, .02), (-1, .1)):
    c.cercle((x, .66 * s), .25, (255, 240, 170, 80), JAUNE, 5)
    c.tete(*OEIL, (x, .66 * s), 100)
    for dx in (-.36, .3):
        c.joueur((x + dx, .62 * s), BLEU, .8)
for x in (-.6, 0, .6):
    c.cercle((x, 0), .07, (255, 245, 190, 255), JAUNE, 5)
c.joueur((-.32, .02), OR, .9)
c.joueur((.32, .02), OR, .9)
c.fleche((-.26, .14), (-.08, .42), JAUNE, 9)
c.fleche((.32, -.16), (.18, -.42), JAUNE, 9)
c.texte("Orbes lancés d'en haut, un œil par équipe", 450, 850, 24, JAUNE)
bande([a, b, c], S / "schema-statues.jpg", "Orange : tank ou lanceurs. A : araignée. P : esprit égaré. Places approximatives.", 1600)

# Signaux
p = Panneau(FOND_GLACE)
p.cercle((0, 0), .55, VERTE, VERT, 16)
u, v = p.pos((0, .35))
p.calque(lambda e: e.polygon([(u - 46, v - 40), (u + 46, v - 40), (u, v + 90)], fill=(190, 235, 255, 255), outline=(20, 40, 60)))
p.fleche((.3, .55), (.3, .12), BLANC, 14)
p.joueur((-.02, -.32), BLEU, 1.8)
signal(p, S / "signal-grele.jpg")
p = Panneau(FOND_GLACE)
for t in (15, 80, 160, 215, 300):
    q = [p.pos(pol(r, t + z)) for r, z in ((.1, 0), (.5, 9), (.85, -6), (1.3, 4))]
    p.calque(lambda e: e.line(q, fill=(50, 80, 255, 240), width=26, joint="curve"))
p.joueur((-.62, -.08), BLEU, 1.8)
signal(p, S / "signal-breche.jpg")
p = Panneau(FOND_MORT)
p.secteur((-.5, 0), 1.4, -32, 32, (120, 220, 50, 150), VERT)
p.tete(*MANGEUR, (-.5, 0), 210)
p.joueur((-1, -.05), OR, 1.6)
p.joueur((-.35, .65), BLEU, 1.6)
signal(p, S / "signal-miasme.jpg")
p = Panneau(FOND_MORT)
p.tete(*MANGEUR, (0, -.1), 230)
for t in (30, 150, 270):
    p.fleche(pol(1.1, t), pol(.5, t), VIOLET, 16)
p.calque(lambda d: d.rounded_rectangle((210, 200, 690, 242), 10, fill=(20, 20, 20, 255), outline=(255, 255, 255), width=4))
p.calque(lambda d: d.rectangle((220, 209, 560, 233), fill=(90, 210, 230, 255)))
signal(p, S / "signal-ingestion.jpg")
p = Panneau(Image.new("RGBA", (COTE, COTE), (26, 28, 38, 255)))
p.tete(*OEIL, (-.7, .25), 190)
p.fleche((-.38, .2), (.72, .02), (200, 120, 255), 22)
p.calque(lambda d: d.rectangle((*p.pos((.1, -.2)), *p.pos((.3, -.9))), fill=(150, 150, 165, 255), outline=(0, 0, 0), width=4))
p.joueur((.6, -.55), BLEU, 1.8)
p.joueur((.85, .02), OR, 1.8)
signal(p, S / "signal-abysses.jpg")

cote_a_cote([(C / "Broken_King.jpg", "Roi brisé", (.5, .3)), (C / "Eater_of_Souls.jpg", "Mangeur d'âmes", (.5, .5)), (C / "Eye_of_Fate.jpg", "Œil du destin", (.5, .5))], S / "portraits-statues.jpg", (330, 460))
for f, g in (("River_of_Souls", "riviere"), ("Statue_of_Ice", "glace"), ("Statue_of_Death_and_Resurrection", "mort"), ("Statue_of_Darkness", "tenebres")):
    capture(C / f"{f}.jpg", S / f"decor-{g}.jpg", 900)
