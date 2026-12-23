# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Trio de bandits et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile2/trio-de-bandits/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile2/trio-de-bandits/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Trio de bandits")
CARTE = C / "Trio.jpg"  # plan du wiki ; les positions ci-dessous y sont relevées, en pixels
BERG = (C / "Berg.jpg", (.48, .125, .1))
ZANE = (C / "Zane.jpg", (.4, .175, .17))
NARELLA = (C / "Narella.jpg", (.52, .17, .17))
SABOTEUR = (C / "Bandit_Saboteur_Forsaken_Thicket.jpg", (.5, .2, .2))
PLAN = (9, 8, 505, 544)
K = 2


# 1. Plan du camp
carte = Image.open(CARTE).convert("RGB").crop(PLAN)
carte = ImageEnhance.Brightness(carte.resize((carte.width * K, carte.height * K), Image.LANCZOS)).enhance(.75)
L, H = carte.size
q = Panneau(Image.new("RGBA", (COTE, COTE)))  # ne sert que pour ses méthodes de dessin
q.im = Image.new("RGBA", (L + 560, H), (20, 20, 24, 255))
q.im.paste(carte)
q.pos = lambda p: ((p[0] - PLAN[0]) * K, (p[1] - PLAN[1]) * K) if p[0] < 1000 else (p[0] - 1000, p[1])
for t, p in (("5:05", (433, 278)), ("4:05", (421, 340)), ("3:04", (392, 479)), ("2:15", (305, 244)), ("2:05", (70, 324))):
    u, v = q.pos(p)
    q.texte(t, u, v, 26, OR)
for p in ((432, 301), (415, 364), (444, 396), (444, 446), (490, 471), (301, 269), (72, 349)):
    q.jeton("M", p, 27, OR)
for p in ((154, 169), (261, 393), (459, 419)):
    q.jeton("T", p, 30, VERT)
q.jeton("C", (55, 277), 38, ROUGE)
for tete, p in ((BERG, (212, 218)), (ZANE, (223, 451)), (NARELLA, (87, 158))):
    q.tete(*tete, p, 96, JAUNE)
g = L + 40
d = ImageDraw.Draw(q.im)
d.text((g, 60), "Le camp de prisonniers", font=police(34), fill=BLANC, anchor="lm")
d.text((g, 105), "Schéma, nord en haut", font=police(22), fill=(190, 190, 200), anchor="lm")
for i, (tete, nom, detail) in enumerate(((BERG, "Berg, 6:50", "porte est"), (ZANE, "Zane, 4:50", "porte sud"),
                                         (NARELLA, "Narella, 2:47", "porte ouest"))):
    y = 200 + i * 130
    q.tete(*tete, (1000 + g + 50, y), 96, JAUNE)
    d = ImageDraw.Draw(q.im)
    d.text((g + 125, y - 18), nom, font=police(30), fill=JAUNE, anchor="lm")
    d.text((g + 125, y + 20), detail, font=police(24), fill=BLANC, anchor="lm")
for i, (l, c, t) in enumerate((("C", ROUGE, "Cage à défendre"), ("T", VERT, "Plate-forme de saut"),
                               ("M", OR, "Mortier et son heure"))):
    y = 610 + i * 90
    q.jeton(l, (1000 + g + 50, y), 34, c)
    ImageDraw.Draw(q.im).text((g + 125, y), t, font=police(26), fill=BLANC, anchor="lm")
ImageDraw.Draw(q.im).multiline_text((g, 910), "Heures : temps restant\nau compteur du combat.", font=police(24), fill=(190, 190, 200), spacing=8)
q.im.convert("RGB").resize((1100, round(H * 1100 / (L + 560))), Image.LANCZOS).save(S / "schema-camp.jpg", quality=88)


# 2. Placement contre chaque champion
# Les pictogrammes et les heures du plan du wiki sont estompés : ces panneaux ont leurs propres repères.
propre = Image.open(CARTE).convert("RGB")
masque = Image.new("L", propre.size, 0)
for x, y, m in ((87, 158, 28), (212, 218, 28), (223, 451, 28), (55, 277, 20), (154, 169, 16), (261, 393, 16),
                (72, 348, 18), (70, 324, 24), (301, 268, 18), (305, 244, 24), (34, 323, 9)):
    ImageDraw.Draw(masque).ellipse([x - m, y - m, x + m, y + m], fill=255)
sol = propre.copy()
sol.paste((120, 105, 75), mask=masque)
propre.paste(sol.filter(ImageFilter.GaussianBlur(9)), mask=masque.filter(ImageFilter.GaussianBlur(3)))
propre.save(S / "_plan.png")


def zone(centre, demi, titre):
    p = Panneau(fond_carte(S / "_plan.png", centre, demi, .55, 2), titre, COTE / 2 / demi, 0)
    base = p.pos
    p.pos = lambda c: base((c[0] - centre[0], centre[1] - c[1]))
    return p


a = zone((150, 235), 120, "Berg : porte est")
a.secteur((212, 218), 62, -40, 40, (255, 90, 20, 120), ROUGE)
a.tete(*BERG, (212, 218), 120)
a.jeton("E", (247, 218), 42, VERT)
a.jeton("C", (55, 277), 42, ROUGE)
a.texte("Se placer à l'est :\nBerg tourne le dos à la cage", 450, 800, 32, VERT)
b = zone((165, 385), 135, "Zane : porte sud")
b.secteur((223, 435), 62, 235, 305, (255, 90, 20, 120), ROUGE)
b.tete(*ZANE, (223, 435), 120)
b.jeton("E", (223, 475), 42, VERT)
b.jeton("C", (55, 277), 42, ROUGE)
b.texte("Tous serrés au sud de Zane :\nses tirs partent loin de la cage", 450, 120, 32, VERT)
c = zone((120, 200), 120, "Narella : porte ouest")
c.tete(*NARELLA, (87, 158), 120)
c.jeton("E", (120, 178), 42, VERT)
c.jeton("H", (87, 112), 38, OR)
c.fleche((87, 122), (87, 138), OR, 10)
c.jeton("C", (55, 277), 42, ROUGE)
c.icone(C / "Beehive_bundle.jpg", (85, 277), 74, JAUNE)
c.texte("H : lanceur de barils,\nsur le rebord nord", 640, 150, 30, OR)
c.texte("Ruche devant la cage :\nelle arrête les saboteurs", 560, 810, 30, JAUNE)
bande([a, b, c], S / "schema-champions.jpg", "E : escouade. C : cage. Positions indicatives, fond : plan du wiki.", 1600)

(S / "_plan.png").unlink()

# Signaux, sur un fond neutre pris dans la cour
COUR = fond_carte(CARTE, (165, 290), 45, .5, 6)


def cour():
    return Panneau(COUR)


p = cour()
p.secteur((-.45, 0), 1.6, -50, 50, (255, 110, 20, 150), ROUGE)
p.tete(*BERG, (-.55, 0), 190)
p.calque(lambda d: d.rounded_rectangle([200, 270, 500, 306], 8, fill=(60, 190, 220, 255), outline=(255, 255, 255, 255), width=5))
signal(p, S / "signal-coup-de-marteau.jpg")
p = cour()
for r, o in ((1.9, 70), (1.35, 100), (.85, 140)):
    p.secteur((-.95, 0), r, -8 - 11 * r, 8 + 11 * r, (255, 90, 20, o), ROUGE)
p.tete(*ZANE, (-1.0, 0), 180)
for i, x in enumerate((-.35, .15, .68)):
    p.jeton(str(i + 1), (x, 0), 46, JAUNE)
signal(p, S / "signal-pluie-de-balles.jpg")
p = cour()
p.cercle((-.7, -.1), .5, (255, 150, 40, 130), OR, 8)
p.fleche((-.5, .15), (.45, .15), VIOLET, 18)
p.tete(*ZANE, (.72, .1), 170)
p.joueur((1.1, -.35), BLEU, 1.6)
signal(p, S / "signal-assaut-implacable.jpg")
p = cour()
p.secteur((-.6, .1), 1.0, -30, 25, (255, 130, 20, 170), JAUNE)
p.tete(*NARELLA, (-.75, .1), 180)
for x, y in ((.75, .5), (1.0, .1), (.8, -.35)):
    p.cercle((x, y), .19, (225, 60, 10, 190), (255, 150, 40), 6)
p.joueur((1.0, .08), OR, 1.4)
signal(p, S / "signal-tirs-de-narella.jpg")

# Captures
cote_a_cote(((C / "Berg.jpg", "Berg (6:50)", (.5, 0)), (C / "Zane.jpg", "Zane (4:50)", (.5, 0)), (C / "Narella.jpg", "Narella (2:47)", (.5, 0))),
            S / "trois-champions.jpg")
cote_a_cote(((C / "Beehive_Salvation_Pass.jpg", "Ruche : Berg", (.5, .3)), (C / "Veteran_Tortured_Warg_caged.jpg", "Cages : Zane", (.12, .5)),
             (C / "Oil_Keg.jpg", "Baril : Narella", (.5, .3))), S / "trois-faiblesses.jpg", (350, 380))
cote_a_cote(((C / "Bandit_Cleric.jpg", "Clerc", (.5, 0)), (C / "Bandit_Deathsayer.jpg", "Prédicatrice de mort", (.5, 0)),
             (C / "Bandit_Sniper.jpg", "Tireur embusqué", (.5, 0))), S / "trois-bandits.jpg")
capture(C / "Cage_Salvation_Pass.jpg", S / "capture-cage.jpg", 480)
capture(C / "Bandit_Saboteur_Forsaken_Thicket.jpg", S / "capture-saboteur.jpg")
capture(C / "Fiery_Tornado.jpg", S / "capture-tornade.jpg", 300, (0, .1, 1, .95))
