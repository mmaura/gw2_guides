# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Titan du fort et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile3/titan-du-fort/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile3/titan-du-fort/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Titan du fort")
FOND = fond_carte(C / "Carte_Bastion.png", (120, 120), 105, .4, 2)
TITAN = (C / "Keep_Construct.jpg", (.52, .22, .2))
NOYAU = C / "Construct_Core.jpg"
BLANCHE, ROUGE_VIF = (240, 240, 235), (225, 35, 45)
STATUES = {"Henley": 45, "Ianim": 14, "Caulle": -14, "Engul": -45, "Galleta": 135, "Jessica": 166, "Olson": 194, "Faerla": 225}
CERCLES = {"N": 90, "SE": -35, "SO": 215}


def salle(titre="", statues=True, anneau=False):
    p = Panneau(FOND, titre)
    p.cercle((0, 0), 1.1, (112, 98, 84, 240), (170, 60, 60) if anneau else (150, 140, 130), 26 if anneau else 8)
    if statues:
        for a in STATUES.values():
            p.cercle(pol(1.1, a), .06, (150, 150, 165, 255), (30, 30, 35), 4)
    return p


def projection(p, pos, r=.3):
    p.cercle(pos, r, (255, 255, 255, 60), BLANC, 5)
    p.joueur(pos, BLANCHE, 1.5)


# 1. Arène
p = salle("Le bastion du dévot vu de dessus, nord en haut")
for nom, a in STATUES.items():
    x, y = p.pos(pol(1.1, a))
    p.texte(nom, x + (82 if x > 450 else -82), y, 21, VERT if x > 450 else OR)
for nom, a in CERCLES.items():
    p.cercle(pol(.62, a), .24, (60, 220, 90, 110), VERT, 5)
    p.texte({"N": "Flèche", "SE": "Cercle", "SO": "Cœur"}[nom], *p.pos(pol(.62, a)), 22, VERT)
p.tete(*TITAN, (0, 0), 110)
p.texte("Une statue s'allume dans chaque moitié :\nune à l'ouest, une à l'est", 450, 850, 22)
bande([p], S / "schema-arene.jpg", "Disques verts : places à tenir quand le cœur est exposé.", 900)

# 2. Les quatre temps du cycle
a = salle("1. Étreinte : amener le Titan à la statue")
a.cercle(pol(1.1, 14), .13, (255, 240, 170, 255), JAUNE, 6)
projection(a, (.72, .16))
projection(a, (-.55, -.1))
a.tete(*TITAN, (.38, .1), 120)
a.joueur((.08, .02), VIOLET, 1.3)
a.fleche((-.2, -.08), (-.02, -.02), BLANC, 8)
a.texte("Tuer chaque projection SUR le Titan,\nl'une après l'autre", 450, 850, 30)
b = salle("2. Cœur exposé : tenir les cercles", False)
for g in CERCLES.values():
    x, y = pol(.62, g)
    b.cercle((x, y), .3, (60, 220, 90, 110), VERT, 6)
    b.joueur((x - .1, y), BLEU, 1.2)
    b.joueur((x + .1, y), BLEU, 1.2)
b.texte("2 joueurs debout au moins\ndans chaque cercle, jusqu'au bout", 450, 850, 30)
c = salle("3. Brèches : pousser le cœur", False, True)
for i in range(5):
    c.cercle(pol(.82, 90 - 72 * i), .12, (190, 90, 255, 220), VIOLET, 5)
c.icone(NOYAU, (0, 0), 100, VIOLET)
c.joueur((0, -.3), BLEU, 1.3)
c.fleche((0, .2), (0, .62), JAUNE, 12)
c.arc(.82, 74, 34, JAUNE, 10)
c.texte("Frapper à l'opposé de la brèche visée.\nNe pas toucher l'anneau rouge", 450, 850, 30)
d = salle("4. 66 et 33 % : arrêter les orbes", False)
d.tete(*TITAN, (0, 0), 120)
for i in range(8):
    k = BLANCHE if i % 2 else ROUGE_VIF
    x, y = pol(.95, 22 + 45 * i)
    d.cercle((x, y), .075, (*k, 255), (0, 0, 0), 4)
    d.fleche(pol(.84, 22 + 45 * i), pol(.68, 22 + 45 * i), k, 6)
    d.joueur(pol(.5, 22 + 45 * i), k, 1)
d.texte("Prendre les orbes de sa couleur,\nun secteur chacun", 450, 850, 30)
bande([a, b], S / "_h.jpg", "Positions indicatives. Violet : joueur poursuivi.", 1500)
bande([c, d], S / "_b.jpg", "Brèches : places approximatives.", 1500)
h, k = Image.open(S / "_h.jpg"), Image.open(S / "_b.jpg")
im = Image.new("RGB", (1500, h.height + k.height + 8), (20, 20, 24))
im.paste(h, (0, 0))
im.paste(k, (0, h.height + 8))
im.save(S / "schema-phases.jpg", quality=88)
(S / "_h.jpg").unlink()
(S / "_b.jpg").unlink()

# Signaux
p = salle(statues=False)
for x, k, f in ((-.62, ROUGE_VIF, "crimson"), (.62, BLANCHE, "radiant")):
    p.joueur((x - .28, -.15), BLEU, 1.9)
    p.joueur((x + .28, -.15), (45, 35, 60), 1.9)
    for dx in (-.28, .28):
        p.icone(ICONES / f"divers/{f}-attunement-overhead-icon.png", (x + dx, .3), 84, k)
signal(p, S / "signal-fantasmes.jpg")
p = salle(statues=False)
for x, y, r in ((-.75, .25, .2), (-.2, -.2, .26), (.35, .3, .2), (.8, -.1, .24), (-.75, -.45, .18), (.2, -.6, .14)):
    p.cercle((x, y), r, (255, 120, 30, 130), OR, 8)
    p.calque(lambda t, u=p.pos((x, y + .3)): t.polygon([(u[0] - 30, u[1] - 20), (u[0] + 5, u[1] - 45), (u[0] + 32, u[1] - 8), (u[0] + 4, u[1] + 34)], fill=(140, 145, 165, 255), outline=(20, 20, 25)))
signal(p, S / "signal-accueil-furieux.jpg")
p = salle(statues=False)
p.tete(*TITAN, (.75, 0), 200)
for x, y, k in ((-.95, .3, ROUGE_VIF), (-.5, -.35, BLANCHE), (-.25, .3, ROUGE_VIF)):
    p.cercle((x, y), .13, (*k, 255), (0, 0, 0), 6)
    p.fleche((x + .17, y * .92), (x + .42, y * .7), k, 12)
signal(p, S / "signal-orbes.jpg")

# Plan de l'escorte, sur la carte de l'aile publiée par le wiki
CARTE = Path(__file__).resolve().parents[2] / "schemas-source/captures/Stronghold_of_the_Faithful_map.jpg"
G, H, Z = 225, 235, 1.9
im = Image.open(CARTE).convert("RGB").crop((G, H, 940, 665))
im = ImageEnhance.Brightness(im.resize((round(im.width * Z), round(im.height * Z)), Image.LANCZOS)).enhance(.75)
im2 = Image.new("RGB", (im.width, im.height + 100), (20, 20, 24))
im2.paste(im)
d = ImageDraw.Draw(im2)


def z(x, y):
    return (x - G) * Z, (y - H) * Z


def trace(points, couleur):
    d.line([z(*p) for p in points], fill=(0, 0, 0), width=13, joint="curve")
    d.line([z(*p) for p in points], fill=couleur, width=7, joint="curve")


def rond(p, t, couleur, r=25):
    x, y = z(*p)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(20, 20, 25), outline=couleur, width=5)
    d.text((x, y), t, font=police(round(r * 1.05)), fill=couleur, anchor="mm")


trace([(839, 369), (857, 455), (865, 535), (844, 560), (790, 500), (765, 430), (745, 365), (608, 294), (521, 292), (420, 290), (352, 325), (343, 389), (410, 436), (520, 440), (530, 540), (450, 517), (407, 517), (337, 560)], JAUNE)
trace([(782, 567), (735, 625), (695, 600), (700, 500), (650, 440), (588, 429), (609, 352)], VIOLET)
for p in ((839, 369), (857, 455), (608, 294), (521, 292), (343, 389), (407, 517), (337, 601)):
    x, y = z(*p)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=BLANC, outline=(0, 0, 0), width=4)
for i, p in enumerate(((609, 352), (526, 338), (412, 341), (450, 472), (307, 475)), 1):
    rond(p, str(i), BLEU, 28)
for p in ((844, 560), (330, 545)):
    rond(p, "W", ROUGE, 24)
rond((372, 545), "M", OR, 24)
u = im.height
for x, t, k in ((20, "1 à 5 : tours", BLEU), (290, "Ronds blancs : Glenna", BLANC), (690, "W : wargs", ROUGE), (900, "M : McLeod", OR)):
    d.text((x, u + 28), t, font=police(25), fill=k, anchor="lm")
for x, t, k in ((20, "Jaune : route de Glenna", JAUNE), (430, "Violet : tunnel du répit", VIOLET)):
    d.text((x, u + 70), t, font=police(25), fill=k, anchor="lm")
d.text((im.width - 20, u + 70), "SCHÉMA, nord en haut", font=police(25), fill=(255, 220, 90), anchor="rm")
im2.save(S / "schema-escorte.jpg", quality=88)

# Captures. Les fichiers *_video.jpg viennent d'une vidéo officielle d'ArenaNet : liens dans la fiche.
capture(C / "Keep_Construct.jpg", S / "portrait-titan-du-fort.jpg", 700)
cote_a_cote(((C / "Warg_dark_brown.jpg", "Limier warg", (.3, .5)), (C / "McLeod_the_Silent.jpg", "McLeod", (.5, .2))), S / "escorte-ennemis.jpg", (350, 420))
capture(C / "Insidious_Projection.jpg", S / "capture-projection-insidieuse.jpg", 480)
capture(C / "Construct_Core.jpg", S / "capture-coeur.jpg", 400)
for source, nom in (("Statue_allumee", "statue-allumee"), ("Projection", "projection"), ("Lames", "lames-fantasmagoriques"), ("Saut", "chute-de-tour"),
                    ("Fureur_de_Xera", "fureur-de-xera"), ("Cercles_verts", "cercles-verts"), ("Anneau_rouge", "anneau-rouge")):
    capture(C / f"{source}_video.jpg", S / f"capture-{nom}.jpg", 560)
