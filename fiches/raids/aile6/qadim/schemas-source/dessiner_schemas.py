# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Qadim et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile6/qadim/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile6/qadim/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Qadim")
QADIM = (C / "Qadim.jpg", (.5, .28, .16))
HYDRE = (C / "Elemental_Hydra.jpg", (.5, .22, .2))
HERAUT = (C / "Destroyer_Emberknight.jpg", (.5, .2, .2))
PATRIARCHE = (C / "Wyvern_Patriarch.jpg", (.42, .27, .1))
MATRIARCHE = (C / "Wyvern_Matriarch.jpg", (.5, .19, .15))
FOND = fond_carte(C / "Mythwright_Cauldron.jpg", (700, 620), 260, .3, 8)
OR_SOMBRE = (150, 118, 40, 255)

# Plates-formes relevées sur le plan du wiki, en coordonnées propres à chaque vue
VUES = {
    "hydre": ([[(-137, 0), (-69, -42), (-69, -119), (-2, -81), (-2, 79), (-69, 118), (-69, 42)], [(2, -81), (69, -119), (69, -42), (137, 0), (69, 42), (69, 118), (2, 79)]], []),
    "gardiens 1": ([[(-131, 0), (65, -112), (65, 112)], [(-87, -151), (-21, -113), (-87, -76)], [(109, -38), (175, 0), (109, 38)], [(-87, 75), (-21, 113), (-87, 151)]], [(-44, -72), (87, 0), (-44, 74)]),
    "destructeur": ([[(-133, 0), (-3, -76), (-3, 75)], [(4, -76), (135, 0), (4, 75)]], []),
    "gardiens 2": ([[(-65, -119), (131, 0), (0, 76), (-60, 128), (-60, 53), (0, 20), (-19, -9), (-77, 25), (-77, -50), (-65, -44)], [(-186, -14), (-120, -51), (-120, 24)], [(22, -114), (88, -151), (88, -76)], [(27, 117), (93, 80), (93, 154)]], [(-98, -14), (43, -76), (49, 78)]),
    "vouivres": ([[(-109, -162), (-44, -125), (22, -162), (22, -87), (-44, -50), (-109, -87)], [(-36, -31), (37, -55), (17, 17), (34, 31), (-38, 53), (-21, -19)], [(-21, 83), (45, 46), (110, 83), (110, 158)]], [(-7, -56), (5, 53)]),
    "fin": ([[(-152, 0), (-87, -37), (-87, 38)], [(-51, -37), (15, 0), (-51, 38)]], [(-69, 0)]),
}


def vue(nom, titre="", k=1.0, dx=0, dy=0):
    # 125 px du plan = rayon 1
    p = Panneau(FOND, titre, RAYON * k)
    p.n = lambda x, y: ((x + dx) / 125, -(y + dy) / 125)
    formes, ponts = VUES[nom]
    for f in formes:
        q = [p.pos(p.n(*s)) for s in f]
        p.calque(lambda d: d.polygon(q, fill=(96, 92, 72, 255)))
        p.calque(lambda d: d.line(q + q[:2], fill=OR_SOMBRE, width=9, joint="curve"))
    for x, y in ponts:
        p.cercle(p.n(x, y), .06, (90, 170, 255, 255), BLANC, 3)
    return p


a = vue("hydre", "1. L'Hydre (100 %)")
a.tete(*QADIM, a.n(-105, 0), 88)
a.joueur(a.n(-76, 27), VERT, .85)
a.jeton("L", a.n(0, 0), 27, VERT)
a.tete(*HYDRE, a.n(45, 0), 96, ROUGE)
a.joueur(a.n(28, -26), OR, .85)
for x, y in ((62, 38), (78, 24), (50, 50)):
    a.joueur(a.n(x, y), BLEU, .75)
b = vue("destructeur", "3. Le Destructeur (66 %)")
b.tete(*QADIM, b.n(-100, 0), 88)
b.joueur(b.n(-66, 27), VERT, .85)
b.jeton("L", b.n(0, 0), 27, VERT)
b.tete(*HERAUT, b.n(48, 0), 96, ROUGE)
b.joueur(b.n(40, -36), OR, .85)
for x, y in ((40, 40), (58, 34), (74, 24)):
    b.joueur(b.n(x, y), BLEU, .75)
c = vue("vouivres", "5. Les Vouivres (33 %)")
c.tete(*QADIM, c.n(70, 96), 84)
c.joueur(c.n(45, 59), VERT, .75)
c.jeton("L", c.n(-6, 26), 24, VERT)
c.tete(*MATRIARCHE, c.n(-80, -116), 84, ROUGE)
c.tete(*PATRIARCHE, c.n(-14, -92), 84, ROUGE)
c.joueur(c.n(-98, -90), OR, .7)
c.joueur(c.n(8, -116), OR, .7)
for x, y in ((-40, -78), (-28, -68)):
    c.joueur(c.n(x, y), BLEU, .7)
c.texte("Matriarche", *c.pos(c.n(-88, -152)), 21)
c.texte("Patriarche", *c.pos(c.n(56, -92)), 21)
bande([a, b, c], S / "schema-creatures.jpg", "Vert : kiter et entrée de la lampe (L). Orange : tank. Bleu : groupe. Places approximatives.", 1600)

a = vue("gardiens 1", "2. Gardiens du bûcher", .95, -20)
a.tete(*QADIM, a.n(0, 0), 96)
for t, x, y, k in (("P", -65, -113, ROUGE), ("S", 131, 0, JAUNE), ("R", -65, 113, VIOLET)):
    a.jeton(t, a.n(x, y), 30, k)
b = vue("gardiens 2", "4. Un cran plus loin", .95, 24)
b.tete(*QADIM, b.n(15, 5), 96)
for t, x, y, k in (("P", -141, -14, ROUGE), ("S", 66, -114, JAUNE), ("R", 71, 117, VIOLET)):
    b.jeton(t, b.n(x, y), 30, k)
c = vue("fin", "6. Dernière plate-forme", 1.5, 70)
c.tete(*QADIM, c.n(-128, 0), 96)
c.fleche(c.n(-88, 0), c.n(-52, 0), JAUNE, 9)
c.texte("vers 15 % : sauter à l'est", *c.pos(c.n(-50, 62)), 24, JAUNE)
bande([a, b, c], S / "schema-gardiens.jpg", "P : Protection. S : Stabilité. R : Résolution. Points bleus : orbes qui propulsent.", 1600)

# Chemins de la lampe : cases à suivre, de l'angle nord-ouest à l'angle sud-est
CHEMINS = (("100 %", "00 10 20 21 22 32 33", {"10": "Grawls", "20": "Initiés", "21": "Jotuns", "22": "Chaks", "32": "Dévoreurs"}),
           ("66 %", "00 01 02 12 22 23 33", {"01": "Quaggans", "02": "Lapins", "12": "Karkas", "22": "Ours", "23": "Moas noirs"}),
           ("33 %", "00 10 11 12 13 23 33", {"10": "Esprits", "11": "Chevau-\ncheurs\ndu vent", "12": "Fantômes", "13": "Alliance\nde la Fusion", "23": "Géants"}))
im = Image.new("RGB", (1500, 560), (20, 20, 24))
d = ImageDraw.Draw(im)
for i, (t, chemin, noms) in enumerate(CHEMINS):
    x0, cases = 20 + i * 497, chemin.split()
    d.text((x0 + 232, 26), f"Lampe à {t}", font=police(26), fill=JAUNE, anchor="mm")
    for x in range(4):
        for y in range(4):
            s = f"{x}{y}"
            r = (x0 + x * 116, 52 + y * 108, x0 + x * 116 + 112, 52 + y * 108 + 104)
            d.rectangle(r, fill=(46, 120, 66) if s in cases else (52, 52, 58), outline=(0, 0, 0), width=2)
            n = "Départ" if s == "00" else "Allié" if s == "33" else noms.get(s, "")
            d.multiline_text(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2 + 8), n, font=police(16), fill=BLANC, anchor="mm", align="center")
            if s in cases:
                d.text((r[0] + 14, r[1] + 16), str(cases.index(s) + 1), font=police(18), fill=(255, 225, 110), anchor="mm")
d.text((20, 530), "Vert : salles à traverser, dans l'ordre. Nord en haut.", font=police(22), fill=BLANC, anchor="lm")
d.text((1480, 530), "SCHÉMA", font=police(22), fill=(255, 220, 90), anchor="rm")
im.save(S / "schema-lampe.jpg", quality=88)

# Signaux
def dalle():
    # une seule plate-forme triangulaire, dans le repère habituel d'un panneau
    p = Panneau(FOND)
    p.coins = [(-1.05, 0), (.75, 1.03), (.75, -1.03)]
    q = [p.pos(s) for s in p.coins]
    p.calque(lambda d: d.polygon(q, fill=(96, 92, 72, 255)))
    p.calque(lambda d: d.line(q + q[:2], fill=OR_SOMBRE, width=14, joint="curve"))
    return p


p = dalle()
p.tete(*QADIM, (-.45, .05), 200)
for t in (-35, 0, 35):
    x, y = pol(.75, t)
    p.cercle((-.35 + x, .05 + y), .1, (255, 130, 30, 255), JAUNE, 5)
p.arc(1.05, -45, 45, ROUGE, 14)
p.joueur((.92, -.05), VERT, 1.7)
signal(p, S / "signal-vague.jpg")
p = dalle()
for r, c_, e in ((.95, OR, 8), (.62, ROUGE, 26)):
    p.cercle((0, 0), r, None, c_, e)
p.tete(*QADIM, (0, 0), 180)
p.joueur((.75, .15), BLEU, 1.8)
signal(p, S / "signal-frappe.jpg")
p = dalle()
q, m = [p.pos(c) for c in p.coins], p.pos((.15, 0))
p.calque(lambda d: d.line(q + q[:1], fill=(255, 110, 30, 255), width=26, joint="curve"))
for c in q:
    p.calque(lambda d: d.line((c, m), fill=(255, 110, 30, 255), width=20))
p.joueur((.5, .02), BLEU, 1.7)
signal(p, S / "signal-lignes.jpg")
p = dalle()
p.tete(*QADIM, (0, -.05), 260)
p.barre()
signal(p, S / "signal-riposte.jpg")
p = dalle()
p.tete(*HYDRE, (0, 0), 260)
p.cercle((0, 0), .66, (255, 40, 40, 70), ROUGE, 12)
p.joueur((.95, 0), BLEU, 1.8)
p.fleche((.45, .3), (.85, .3), JAUNE, 14)
signal(p, S / "signal-teleportation.jpg")
capture(C / "Reliquary_Bridge.jpg", S / "decor-chaussee.jpg", 900)
capture(C / "Qadim.jpg", S / "portrait-qadim.jpg", 480)
