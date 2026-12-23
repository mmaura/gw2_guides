# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile1/sabetha-la-saboteuse/schemas-source/dessiner_schemas.py                    # écrit dans images/
    python3 fiches/raids/aile1/sabetha-la-saboteuse/schemas-source/dessiner_schemas.py --sortie /tmp/essai  # écrit ailleurs

Repère des schémas : centre de la plate-forme en (0, 0), bord au rayon 1, nord en haut (y positif).
"""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ICI = Path(__file__).resolve().parent
CAPTURES = ICI / "captures"
ICONES = ICI.parents[4] / "icones"

args = argparse.ArgumentParser(description="Schémas de la fiche Sabetha la saboteuse")
args.add_argument("--sortie", type=Path, default=ICI.parent / "images")
args.add_argument("--police", help="police grasse TrueType (défaut : DejaVu Sans Bold)")
args = args.parse_args()
args.sortie.mkdir(parents=True, exist_ok=True)


def trouver_police():
    noms = [args.police] if args.police else [
        "DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
        "arialbd.ttf", "Arial Bold.ttf"]
    for nom in noms:
        try:
            ImageFont.truetype(nom, 20)
            return nom
        except OSError:
            pass
    raise SystemExit("Police introuvable : installer DejaVu Sans, ou indiquer une police avec --police")


POLICE = trouver_police()
COTE = 900          # côté d'un panneau, en pixels
RAYON = 268         # rayon de la plate-forme sur un panneau
DECALAGE = 25       # la plate-forme est dessinée un peu plus bas, pour laisser la place du titre
CENTRE = (120, 120)  # centre de la plate-forme sur la carte du jeu
RAYON_CARTE = 52    # rayon de la plate-forme sur cette carte
BLANC, JAUNE, BLEU = (255, 255, 255), (255, 225, 110), (150, 220, 255)
ROUGE, VERT, OR = (255, 90, 90), (140, 255, 160), (255, 175, 80)
# Direction des plates-formes de saut, relevée sur la carte
SAUTS = {"N": 82, "E": -6, "S": 265, "O": 173}


def police(taille):
    return ImageFont.truetype(POLICE, taille)


def pol(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def fond():
    demi = RAYON_CARTE * COTE / 2 / RAYON
    x, y = CENTRE
    bas = DECALAGE * RAYON_CARTE / RAYON
    carte = Image.open(CAPTURES / "Carte_Poelon.png").convert("RGB")
    im = carte.resize((COTE, COTE), Image.BICUBIC, box=(x - demi, y - bas - demi, x + demi, y - bas + demi))
    return ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(1))).enhance(.62).convert("RGBA")


FOND = fond()


class Panneau:
    def __init__(self, titre):
        self.im = FOND.copy()
        self.titre = titre

    def pos(self, p):
        return COTE / 2 + p[0] * RAYON, COTE / 2 + DECALAGE - p[1] * RAYON

    def calque(self, dessiner):
        o = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        dessiner(ImageDraw.Draw(o))
        self.im = Image.alpha_composite(self.im, o)

    def cercle(self, p, r, fond, bord=None, ep=5):
        u, v = self.pos(p)
        r *= RAYON
        self.calque(lambda d: d.ellipse([u - r, v - r, u + r, v + r], fill=fond, outline=bord, width=ep))

    def anneau(self, r0, r1, couleur):
        u, v = self.pos((0, 0))
        def trace(d):
            d.ellipse([u - r1 * RAYON, v - r1 * RAYON, u + r1 * RAYON, v + r1 * RAYON], fill=couleur)
            if r0:
                d.ellipse([u - r0 * RAYON, v - r0 * RAYON, u + r0 * RAYON, v + r0 * RAYON], fill=(0, 0, 0, 0))
        self.calque(trace)

    def fleche(self, a, b, couleur=BLANC, ep=9):
        d = ImageDraw.Draw(self.im)
        p, q = self.pos(a), self.pos(b)
        t = math.atan2(q[1] - p[1], q[0] - p[0])
        for plus, c in ((6, (0, 0, 0)), (0, couleur)):
            pointe = (q[0] + plus * .8 * math.cos(t), q[1] + plus * .8 * math.sin(t))
            k = ep * 3.2 + plus * 1.4
            base = (q[0] - ep * 2.4 * math.cos(t), q[1] - ep * 2.4 * math.sin(t))
            d.line([p, base], fill=c, width=ep + plus)
            d.polygon([pointe] + [(pointe[0] - k * math.cos(t + z), pointe[1] - k * math.sin(t + z)) for z in (.5, -.5)], fill=c)

    def secteur(self, p, r, de, vers, fond, bord=None):
        # secteur de disque, angles dans le sens anti-horaire depuis l'est
        u, v = self.pos(p)
        r *= RAYON
        self.calque(lambda d: d.pieslice([u - r, v - r, u + r, v + r], -vers, -de, fill=fond, outline=bord, width=4))

    def arc(self, r, de, vers, couleur, ep=11):
        n = 16
        pts = [pol(r, de + (vers - de) * i / n) for i in range(n + 1)]
        ligne = [self.pos(x) for x in pts[:-1]]
        d = ImageDraw.Draw(self.im)
        d.line(ligne, fill=(0, 0, 0), width=ep + 6, joint="curve")
        d.line(ligne, fill=couleur, width=ep, joint="curve")
        self.fleche(pts[-2], pts[-1], couleur, ep)

    def icone(self, fichier, p, taille, bord=BLANC):
        u, v = self.pos(p)
        ic = Image.open(fichier).convert("RGBA")
        c = min(ic.size)
        ic = ic.crop(((ic.width - c) // 2, 0, (ic.width - c) // 2 + c, c)).resize((taille, taille), Image.LANCZOS)
        r = taille / 2 + 5
        ImageDraw.Draw(self.im).ellipse([u - r, v - r, u + r, v + r], fill=(15, 15, 20), outline=bord, width=5)
        masque = Image.new("L", (taille, taille), 0)
        ImageDraw.Draw(masque).ellipse([0, 0, taille - 1, taille - 1], fill=255)
        dessous = Image.new("RGBA", (taille, taille), (15, 15, 20, 255))
        dessous.alpha_composite(ic)
        self.im.paste(dessous, (int(u - taille / 2), int(v - taille / 2)), masque)

    def tete(self, fichier, boite, p=(0, 0), taille=92, bord=BLANC):
        # tête découpée dans une capture officielle
        u, v = self.pos(p)
        im = Image.open(CAPTURES / fichier).convert("RGB").crop(boite).resize((taille, taille), Image.LANCZOS)
        r = taille / 2 + 5
        ImageDraw.Draw(self.im).ellipse([u - r, v - r, u + r, v + r], fill=(15, 15, 20), outline=bord, width=5)
        masque = Image.new("L", (taille, taille), 0)
        ImageDraw.Draw(masque).ellipse([0, 0, taille - 1, taille - 1], fill=255)
        self.im.paste(im, (int(u - taille / 2), int(v - taille / 2)), masque)

    def boss(self, p=(0, 0), taille=92):
        self.tete("Sabetha_the_Saboteur.jpg", (200, 50, 410, 260), p, taille)

    def jeton(self, texte, p, r=30, couleur=BLEU):
        u, v = self.pos(p)
        d = ImageDraw.Draw(self.im)
        d.ellipse([u - r, v - r, u + r, v + r], fill=couleur, outline=(0, 0, 0), width=4)
        d.text((u, v), texte, font=police(int(r * .95)), fill=(0, 0, 0), anchor="mm")

    def texte(self, t, u, v, taille=24, couleur=BLANC):
        b = ImageDraw.Draw(self.im).multiline_textbbox((u, v), t, font=police(taille), anchor="mm", align="center", spacing=6)
        self.calque(lambda d: d.rounded_rectangle([b[0] - 10, b[1] - 7, b[2] + 10, b[3] + 7], 9, fill=(0, 0, 0, 200)))
        ImageDraw.Draw(self.im).multiline_text((u, v), t, font=police(taille), fill=couleur, anchor="mm", align="center", spacing=6)

    def fini(self):
        self.texte(self.titre, COTE / 2, 36, 28)
        return self.im.convert("RGB")


def bande(panneaux, nom, legende, largeur):
    n, ecart, pied = len(panneaux), 10, 60
    im = Image.new("RGB", (COTE * n + ecart * (n - 1), COTE + pied), (20, 20, 24))
    for i, p in enumerate(panneaux):
        im.paste(p, (i * (COTE + ecart), 0))
    d = ImageDraw.Draw(im)
    taille = {1: 22, 2: 26}.get(n, 40)
    d.text((16, COTE + pied / 2), legende, font=police(taille), fill=BLANC, anchor="lm")
    d.text((im.width - 16, COTE + pied / 2), "SCHÉMA", font=police(taille), fill=(255, 220, 90), anchor="rm")
    im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS).save(args.sortie / nom, quality=88)


CANON = CAPTURES / "Cannon_Sabetha.jpg"
BOMBE = ICONES / "divers/sapper-bomb.png"
NOMS = {"N": "Nord", "E": "Est", "S": "Sud", "O": "Ouest"}
OPPOSE = {"N": "S", "S": "N", "E": "O", "O": "E"}


def canon(q, cote, taille=84, bord=ROUGE, r=1.36):
    q.icone(CANON, pol(r, SAUTS[cote]), taille, bord)


def saut(q, cote, r=.12):
    q.cercle(pol(.87, SAUTS[cote]), r, (150, 220, 255, 70), BLEU, 6)


# 1. Arène
p = Panneau("Arène vue de dessus, nord en haut")
for c in SAUTS:
    canon(p, c)
    saut(p, c)
    p.jeton(c, pol(.87, SAUTS[c]), 24, JAUNE)
p.boss()
p.texte("Sabetha, immobile\nau centre", 450, 565, 22)
p.texte("Pont d'arrivée,\ndétruit au début", 745, 185, 22)
p.fleche((.9, .92), (.74, .74), BLANC, 6)
p.texte("Canon", 610, 100, 22, (255, 150, 150))
p.texte("Plate-forme\nde saut", 235, 235, 22, BLEU)
p.fleche((-.5, .95), (-.03, .88), BLEU, 6)
bande([p.fini()], "schema-arene.jpg", "Une plate-forme de saut et un canon par point cardinal", 900)

# 2. Placement de l'escouade pendant les phases de Sabetha
a = Panneau("Entre deux Tempêtes de flammes")
a.boss()
saut(a, "S")
canon(a, "S")
a.jeton("E", pol(.36, 250), 40, VERT)
a.cercle(pol(.74, 195), .17, (255, 90, 20, 120), ROUGE, 4)
a.jeton("K", pol(.74, 195), 32, OR)
a.cercle(pol(.72, 330), .27, (255, 150, 40, 90), OR, 5)
a.jeton("B", pol(.72, 330), 30)
a.fleche(pol(.3, 300), pol(.5, 325), BLEU, 8)
a.texte("E : escouade, entre Sabetha\net le prochain canon", 190, 640, 22, VERT)
a.texte("K : kiter, le plus loin,\nattire Tir antiaérien", 180, 390, 22, OR)
a.texte("B : porteur de la Bombe\nà retardement, s'écarte", 715, 735, 22, BLEU)
b = Panneau("Bombe de sapeur : exemple du canon sud")
b.boss()
canon(b, "S")
saut(b, "S")
b.tete("Bandit_Sapper.jpg", (120, 130, 330, 340), pol(.74, SAUTS["N"]), 76, VERT)
b.jeton("K", pol(.72, 150), 32, OR)
b.jeton("C", pol(.87, SAUTS["S"]), 28, JAUNE)
b.fleche(pol(.6, 88), pol(.62, 138), VERT, 7)
b.fleche(pol(.6, 158), pol(.72, 254), VERT, 9)
b.fleche(pol(1.0, 265), pol(1.18, 265), JAUNE, 9)
b.texte("1. Sapeur, à l'opposé du canon :\ndonne la bombe au joueur\nle plus à l'ouest", 675, 170, 22, VERT)
b.texte("2. Il la lance sur\nla plate-forme de saut", 170, 560, 22, OR)
b.texte("3. C, le canonnier,\nest projeté vers\nle canon", 705, 760, 22, JAUNE)
bande([a.fini(), b.fini()], "schema-placement.jpg", "Positions indicatives. Cercles orange : zones à éviter.", 1600)

# 3. Tempête de flammes
a = Panneau("1. La flèche apparaît")
a.boss()
a.fleche(pol(.2, 270), pol(1.0, 270), ROUGE, 16)
a.jeton("E", pol(.34, 238), 38, VERT)
a.texte("Face à Sabetha, passer\nà gauche de la flèche", 220, 730, 24, VERT)
a.texte("Flèche rouge : départ du mur", 660, 800, 22, (255, 150, 150))
b = Panneau("2. Le mur tourne, l'escouade le suit")
b.secteur((0, 0), 1.0, 312, 324, (255, 90, 10, 210), (255, 220, 90))
b.boss()
b.arc(1.1, 330, 415, ROUGE)
b.jeton("E", pol(.34, 285), 38, VERT)
b.arc(.55, 262, 298, VERT, 8)
b.jeton("K", pol(.4, 245), 28, OR)
b.texte("Sens anti-horaire,\nun tour complet", 715, 150, 24, (255, 150, 150))
b.texte("E et K : près de Sabetha,\nle trajet est plus court", 220, 760, 24, VERT)
bande([a.fini(), b.fini()], "schema-tempete-de-flammes.jpg", "Toucher le mur est mortel. L'exemple part du sud, comme la première Tempête.", 1600)

# 4. Rotation des canons
ps = []
temps = ("8:30", "8:00", "7:30", "7:00", "6:30", "6:00", "5:30", "5:00")
for i, (c, t) in enumerate(zip("SONESNOE", temps)):
    q = Panneau("")
    impair = i % 2 == 0
    couleur = JAUNE if impair else BLEU
    q.boss(taille=110)
    canon(q, c, 150, couleur, 1.3 if c == "S" else 1.36)
    saut(q, c, .16)
    q.fleche(pol(.36, SAUTS[c]), pol(.7, SAUTS[c]), couleur, 20)
    q.texte(f"{i + 1}. {NOMS[c]}  {t}", COTE / 2, 60 if c != "N" else 835, 72, couleur)
    q.texte("Canonnier 1/3" if impair else "Canonnier 2/4", COTE / 2, 835 if c not in "SN" else (735 if c == "N" else 160), 50, couleur)
    ps.append(q.im.convert("RGB"))
haut, bas = args.sortie / "_h.jpg", args.sortie / "_b.jpg"
bande(ps[:4], haut.name, "Première série", 1600)
bande(ps[4:], bas.name, "Seconde série, puis on recommence à 1", 1600)
h, k = Image.open(haut), Image.open(bas)
im = Image.new("RGB", (1600, h.height + k.height + 8), (20, 20, 24))
im.paste(h, (0, 0))
im.paste(k, (0, h.height + 8))
im.save(args.sortie / "schema-canons.jpg", quality=88)
haut.unlink()
bas.unlink()

# 5. Lieutenants
a = Panneau("Kernan (75 %)")
for r, op in ((1.0, 60), (.75, 90), (.5, 120)):
    a.secteur((0, 0), r, 60, 120, (255, 90, 20, op), ROUGE)
a.tete("Kernan.jpg", (90, 5, 270, 185))
a.jeton("E", (0, -.36), 40, VERT)
a.texte("Trois tirs en cône,\nle dernier est le plus grand", 450, 800, 34)
b = Panneau("Mornifle (50 %)")
b.tete("Knuckles.jpg", (240, 10, 420, 190))
for deg in (30, 150, 270):
    b.fleche(pol(.5, deg), pol(1.12, deg), ROUGE, 14)
b.jeton("E", (0, -.36), 40, VERT)
b.texte("Briser la barre, sinon\ntout le monde est projeté", 450, 800, 34)
c = Panneau("Karde (25 %)")
c.secteur((0, 0), .8, 60, 120, (255, 90, 20, 130), ROUGE)
c.tete("Karde.jpg", (240, 10, 420, 190))
for deg in (20, 160, 310):
    c.jeton("T", pol(.75, deg), 38, OR)
c.jeton("E", (0, -.36), 40, VERT)
c.texte("T : tourelles à détruire", 450, 800, 34, OR)
bande([a.fini(), b.fini(), c.fini()], "schema-lieutenants.jpg", "E : escouade, derrière la cible. Tailles approximatives.", 1600)


# Captures
def capture(source, nom, largeur=None, boite=None):
    im = Image.open(CAPTURES / source).convert("RGB")
    if boite:
        im = im.crop(boite)
    if largeur and im.width > largeur:
        im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    im.save(args.sortie / nom, quality=90)


capture("Sabetha_the_Saboteur.jpg", "portrait-sabetha-la-saboteuse.jpg")
capture("Launch_Pad.jpg", "capture-plate-forme-de-saut.jpg", 400)
capture("Cannon_Sabetha.jpg", "capture-canon.jpg", 500)
capture("Heavy_Bomb_countdown.jpg", "capture-bombe-lourde.jpg")


def cote_a_cote(sources, nom):
    s = Image.new("RGB", (360 * len(sources), 640), (20, 20, 24))
    for i, (f, t) in enumerate(sources):
        im = Image.open(CAPTURES / f).convert("RGB")
        im = im.resize((round(im.width * 560 / im.height), 560), Image.LANCZOS)
        if im.width > 350:
            im = im.crop(((im.width - 350) // 2, 0, (im.width + 350) // 2, 560))
        s.paste(im, (180 + i * 360 - im.width // 2, 10))
        ImageDraw.Draw(s).text((180 + i * 360, 605), t, font=police(24), fill=BLANC, anchor="mm")
    s.save(args.sortie / nom, quality=90)


cote_a_cote((("Kernan.jpg", "Kernan (75 %)"), ("Knuckles.jpg", "Mornifle (50 %)"), ("Karde.jpg", "Karde (25 %)")), "trois-lieutenants.jpg")
cote_a_cote((("Bandit_Sapper.jpg", "Sapeur"), ("Bandit_Thug.jpg", "Larron"), ("Bandit_Arsonist.jpg", "Pyromane")), "trois-bandits.jpg")

# Signaux visuels des attaques, dessinés d'après leur description en attendant de vraies captures.
# Ils s'affichent en petit dans les tableaux : formes simples, presque sans texte.
def joueur(q, p, couleur=BLEU, k=1.0):
    u, v = q.pos(p)
    d = ImageDraw.Draw(q.im)
    d.pieslice([u - 27 * k, v - 2 * k, u + 27 * k, v + 58 * k], 180, 360, fill=couleur, outline=(0, 0, 0), width=4)
    d.ellipse([u - 15 * k, v - 28 * k, u + 15 * k, v + 2 * k], fill=couleur, outline=(0, 0, 0), width=4)


def signal(q, nom, boite=(50, 175, 850, 775)):
    im = q.im.convert("RGB").crop(boite).resize((800, 600), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([590, 546, 794, 594], 10, fill=(0, 0, 0))
    d.text((692, 570), "SCHÉMA", font=police(38), fill=(255, 220, 90), anchor="mm")
    im.save(args.sortie / nom, quality=88)


# Tempête de flammes : la flèche au sol, puis le mur qui tourne dans le sens anti-horaire
p = Panneau("")
p.secteur((0, 0), 1, -52, -40, (255, 100, 10, 225), JAUNE)
p.arc(1.08, -36, 28, ROUGE, 15)
p.fleche((0, -.2), (0, -1.02), ROUGE, 24)
p.boss(taille=140)
signal(p, "signal-tempete-de-flammes.jpg")

# Bombe à retardement : grand cercle orange qui se remplit autour du joueur marqué
p = Panneau("")
p.cercle((0, 0), .92, (255, 140, 20, 80), (255, 170, 50), 12)
p.cercle((0, 0), .58, (255, 120, 10, 120))
joueur(p, (0, 0), OR, 2)
p.icone(ICONES / "divers/time-bomb-spirit-vale.png", (0, .36), 84, OR)
for x, y in ((-1.2, .5), (-1.3, .05), (-1.2, -.45)):
    joueur(p, (x, y), BLEU, 1.3)
signal(p, "signal-bombe-a-retardement.jpg")

# Tir antiaérien : flaques de feu au bord, sous le joueur le plus éloigné
p = Panneau("")
for x, y, r in ((-.68, .36, .19), (-.76, 0, .2), (-.66, -.36, .19)):
    p.cercle((x, y), r, (225, 60, 10, 190), (255, 150, 40), 6)
    p.cercle((x, y), r * .55, (255, 190, 50, 200))
p.fleche((-.24, -.11), (-.47, -.25), JAUNE, 12)
joueur(p, (-.66, -.36), OR, 1.2)
p.boss(taille=140)
for x, y in ((.52, .12), (.55, -.25), (.2, -.55)):
    joueur(p, (x, y), BLEU, 1.2)
signal(p, "signal-tir-antiaerien.jpg")

# Bombe de sapeur : cercle vert sous le joueur, bord de l'écran orange
p = Panneau("")
p.cercle((0, -.05), .56, (60, 230, 90, 120), VERT, 12)
joueur(p, (0, -.1), BLEU, 2)
p.icone(BOMBE, (0, .27), 84, VERT)
for i in range(60):
    p.calque(lambda d: d.rectangle([50 + i, 175 + i, 849 - i, 774 - i], outline=(255, 130, 20, 235 - 4 * i)))
signal(p, "signal-bombe-de-sapeur.jpg")
