# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile1/gorseval-le-disparate/schemas-source/dessiner_schemas.py                    # écrit dans images/
    python3 fiches/raids/aile1/gorseval-le-disparate/schemas-source/dessiner_schemas.py --sortie /tmp/essai  # écrit ailleurs

Repère des schémas : centre de la plate-forme en (0, 0), bord au rayon 1, nord en haut (y positif).
"""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ICI = Path(__file__).resolve().parent
CAPTURES = ICI / "captures"
ICONES = ICI.parents[4] / "icones"

args = argparse.ArgumentParser(description="Schémas de la fiche Gorseval le Disparate")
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
CENTRE = (504, 541.5)  # centre de la plate-forme sur la carte du jeu
BLANC, JAUNE, BLEU = (255, 255, 255), (255, 225, 110), (150, 220, 255)
ROUGE, VERT, OR = (255, 90, 90), (140, 255, 160), (255, 175, 80)
COINS = {"NO": 135, "NE": 45, "SE": -45, "SO": -135}


def police(taille):
    return ImageFont.truetype(POLICE, taille)


def pol(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def fond():
    demi = 64 * COTE / 2 / RAYON  # la plate-forme fait 64 pixels de rayon sur la carte
    x, y = CENTRE
    bas = DECALAGE * 64 / RAYON
    carte = Image.open(CAPTURES / "Spirit_Vale_map.jpg").convert("RGB")
    im = carte.resize((COTE, COTE), Image.BICUBIC, box=(x - demi, y - bas - demi, x + demi, y - bas + demi))
    return ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(1.5))).enhance(.62).convert("RGBA")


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

    def barriere(self, deg, couleur=(120, 190, 255), casse=False):
        u, v = self.pos((0, 0))
        r = 1.03 * RAYON
        morceaux = [(-20, -9), (9, 20)] if casse else [(-20, 20)]
        for a, b in morceaux:
            boite = [u - r, v - r, u + r, v + r]
            d = ImageDraw.Draw(self.im)
            d.arc(boite, -deg + a, -deg + b, fill=(0, 0, 0), width=22)
            d.arc(boite, -deg + a, -deg + b, fill=couleur, width=14)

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

    def boss(self, p=(0, 0), taille=92):
        # tête de Gorseval, découpée dans la capture officielle
        u, v = self.pos(p)
        tete = Image.open(CAPTURES / "Gorseval_the_Multifarious.jpg").convert("RGB").crop((790, 40, 1290, 540)).resize((taille, taille), Image.LANCZOS)
        r = taille / 2 + 5
        ImageDraw.Draw(self.im).ellipse([u - r, v - r, u + r, v + r], fill=(15, 15, 20), outline=BLANC, width=5)
        masque = Image.new("L", (taille, taille), 0)
        ImageDraw.Draw(masque).ellipse([0, 0, taille - 1, taille - 1], fill=255)
        self.im.paste(tete, (int(u - taille / 2), int(v - taille / 2)), masque)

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


COURANT = ICONES / "divers/updraft-map-icon.png"
AME = CAPTURES / "Charged_Soul.jpg"

# 1. Arène
p = Panneau("Arène vue de dessus, nord en haut")
for coin, deg in COINS.items():
    p.barriere(deg)
    p.icone(COURANT, pol(1.3, deg), 60, VERT)
    p.jeton({"NO": "1", "NE": "2", "SE": "3", "SO": "4"}[coin], pol(.8, deg), 28, JAUNE)
p.boss()
p.texte("Nord-ouest", 150, 120, 24)
p.texte("Nord-est", 750, 120, 24)
p.texte("Sud-ouest", 150, 830, 24)
p.texte("Sud-est", 750, 830, 24)
p.texte("Gorseval, au centre", 450, 558, 22)
p.texte("Barrière d'esprit", 450, 170, 24, (150, 205, 255))
p.fleche((-.38, 1.04), (-.52, .94), (150, 205, 255), 6)
p.fleche((.38, 1.04), (.52, .94), (150, 205, 255), 6)
p.texte("Courant ascendant,\nutilisable une fois", 450, 815, 24, VERT)
p.fleche((-.56, -1.2), (-.78, -1.02), VERT, 6)
p.fleche((.56, -1.2), (.78, -1.02), VERT, 6)
bande([p.fini()], "schema-arene.jpg", "1 à 4 : marqueurs conseillés, dans l'ordre des âmes", 900)

# 2. Dévoreur de monde : rester ou planer
a = Panneau("Rester : la phase sera passée à temps")
a.cercle((0, 0), .62, (255, 40, 40, 70), ROUGE)
a.boss()
a.jeton("T", (0, .3), 28, JAUNE)
a.jeton("E", (0, -.34), 40)
a.texte("T : tank", 450, 330, 24, JAUNE)
a.texte("E : escouade groupée\nderrière le boss", 450, 640, 24, BLEU)
a.texte("Cercle rouge : Dévoreur de monde,\nmortel quand il remplit l'arène", 450, 800, 24, (255, 150, 150))
b = Panneau("Planer : la phase ne sera pas passée")
b.cercle((0, 0), .62, (255, 40, 40, 70), ROUGE)
b.barriere(45, casse=True)
b.icone(COURANT, pol(1.42, 45), 64, VERT)
b.boss(pol(.5, 45))
b.jeton("E", pol(.8, 45), 36)
b.fleche(pol(.95, 45), pol(1.27, 45), VERT, 10)
b.fleche(pol(1.36, 32), pol(.97, 22), BLEU, 8)
b.texte("1. Boss amené près\nde la barrière", 250, 400, 24)
b.texte("2. Barrière\ndétruite", 520, 130, 24, (150, 205, 255))
b.texte("3. Tous ensemble,\njuste avant que\nle cercle soit plein", 750, 640, 24, VERT)
b.texte("4. Revenir sur la plate-forme\naprès l'explosion", 450, 800, 24, BLEU)
bande([a.fini(), b.fini()], "schema-phase-1.jpg", "Le coin nord-est est un exemple : prendre un courant encore disponible.", 1600)

# 3. Âmes chargées
a = Panneau("Escouade groupée, sens horaire")
b = Panneau("Variante : deux groupes")
for q in (a, b):
    for i, deg in enumerate(COINS.values(), 1):
        q.fleche(pol(.68, deg), pol(.3, deg), ROUGE, 7)
        q.icone(AME, pol(.82, deg), 72, ROUGE)
    q.boss(taille=80)
def arc(q, de, vers, couleur, r=1.13):
    n = 10
    pts = [pol(r, de + (vers - de) * i / n) for i in range(n + 1)]
    ligne = [q.pos(x) for x in pts[:-1]]
    d = ImageDraw.Draw(q.im)
    d.line(ligne, fill=(0, 0, 0), width=17, joint="curve")
    d.line(ligne, fill=couleur, width=11, joint="curve")
    q.fleche(pts[-2], pts[-1], couleur, 11)
for de, vers in ((122, 58), (32, -32), (-58, -122)):
    arc(a, de, vers, BLEU)
for i, deg in enumerate(COINS.values(), 1):
    a.jeton(str(i), pol(1.14, deg), 32)
a.jeton("R", (0, -.62), 32, OR)
a.fleche((.13, -.62), (.38, -.6), OR, 7)
a.fleche((-.13, -.62), (-.38, -.6), OR, 7)
a.texte("R : 1 ou 2 joueurs ralentissent\nles âmes 3 et 4", 450, 835, 24, OR)
arc(b, 122, 58, BLEU)
arc(b, -122, -58, OR)
for t, deg, c in (("1", 135, BLEU), ("2", 45, BLEU), ("1", -135, OR), ("2", -45, OR)):
    b.jeton(t, pol(1.14, deg), 32, c)
b.texte("Sous-groupe 1 : nord", 450, 105, 24, BLEU)
b.texte("Sous-groupe 2 : sud", 450, 835, 24, OR)
bande([a.fini(), b.fini()], "schema-ames.jpg", "Flèches rouges : les âmes marchent vers Gorseval. Une seule qui l'atteint, et l'escouade est vaincue.", 1600)

# 4. Motifs du Saccage effroyable
NOIR = (10, 25, 45, 215)
motifs = [("Anneau", .27, .62, (0, -.19)), ("Petite tache", 0, .30, (0, -.42)),
          ("Tache moyenne", 0, .52, (0, -.66)), ("Grande tache", 0, .74, (0, -.87)), ("Toute l'arène", 0, 1, None)]
ps = []
for titre, r0, r1, sur in motifs:
    q = Panneau("")
    q.anneau(r0, r1, NOIR)
    q.boss(taille=80)
    if sur:
        q.jeton("E", sur, 38, VERT)
    q.texte(titre, COTE / 2, 70, 62)
    ps.append(q.im.convert("RGB"))
bande(ps, "schema-saccage.jpg", "Sombre = matière noire. E vert = où l'escouade se tient. Tailles approximatives.", 1600)

# 5. Prison effrayante
a = Panneau("1. Se regrouper avant l'attaque")
b = Panneau("2. Sortir tous du même côté")
centre = (0, -.45)
decal = [(-.09, .06), (.09, .07), (0, -.07), (-.13, -.06), (.13, -.06)]
for q in (a, b):
    for dx, dy in decal:
        q.cercle((centre[0] + dx, centre[1] + dy), .15, (255, 140, 30, 75), (255, 150, 40), 4)
    q.boss()
for dx, dy in decal:
    a.jeton("", (centre[0] + dx, centre[1] + dy), 14)
    b.jeton("", (centre[0] + dx + .52, centre[1] + dy + .12), 14)
b.fleche((.2, -.42), (.34, -.38), BLEU, 9)
a.texte("Cercles orange : un sous chaque joueur,\nsuperposés si l'escouade est groupée", 450, 800, 24, OR)
b.texte("Un cercle prend aussi le voisin :\nquitter tous les cercles, pas seulement le sien", 450, 800, 24, OR)
bande([a.fini(), b.fini()], "schema-phase-5.jpg", "Ni esquive ni blocage possibles : il faut marcher hors des cercles.", 1600)


# Captures
def capture(source, nom, largeur=None, boite=None):
    im = Image.open(CAPTURES / source).convert("RGB")
    if boite:
        im = im.crop(boite)
    if largeur and im.width > largeur:
        im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    im.save(args.sortie / nom, quality=90)


capture("Gorseval_the_Multifarious.jpg", "portrait-gorseval-le-disparate.jpg", 700, (400, 0, 1700, 1080))
capture("Ghastly_Rampage.jpg", "capture-matiere-noire.jpg", 500)
capture("Spirit_Barrier.jpg", "capture-barriere-d-esprit.jpg", 500)
capture("Updraft.jpg", "capture-courant-ascendant.jpg", 300)
capture("Charged_Soul.jpg", "capture-ame-chargee.jpg")
capture("Spirit_Vale_spectral_rifts_locations.jpg", "carte-breches-spectrales.jpg", 900)
capture("Spirit_Vale_ground_pad_locations.jpg", "carte-dalles-cimetiere.jpg")

s = Image.new("RGB", (720, 640), (20, 20, 24))
for i, (f, t) in enumerate((("Angered_Spirit.jpg", "Esprit courroucé"), ("Enraged_Spirit.jpg", "Esprit enragé"))):
    im = Image.open(CAPTURES / f).convert("RGB")
    im = im.resize((round(im.width * 560 / im.height), 560), Image.LANCZOS)
    s.paste(im, (180 + i * 360 - im.width // 2, 10))
    ImageDraw.Draw(s).text((180 + i * 360, 605), t, font=police(26), fill=BLANC, anchor="mm")
s.save(args.sortie / "deux-esprits.jpg", quality=90)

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


# Dévoreur de monde : le cercle rouge part du centre et gagne le bord
p = Panneau("")
p.cercle((0, 0), .66, (225, 30, 30, 130), ROUGE, 10)
for deg in (0, 90, 180, 270):
    p.fleche(pol(.68, deg), pol(.97, deg), BLANC, 13)
p.boss(taille=150)
signal(p, "signal-devoreur-de-monde.jpg")

# Ténèbres spectrales : à gauche l'orbe et sa zone, à droite les deux orbes dorés une fois l'orbe détruit
p = Panneau("")
p.cercle((-.55, 0), .56, (70, 190, 255, 140), (170, 230, 255), 8)
p.cercle((-.55, 0), .15, (15, 10, 30, 255), (170, 120, 255), 8)
for deg in (45, 135, 225, 315):
    x, y = pol(.24, deg)
    x2, y2 = pol(.50, deg)
    p.fleche((x - .55, y), (x2 - .55, y2), BLANC, 8)
p.fleche((.10, 0), (.46, 0), BLANC, 15)
for y in (.2, -.2):
    p.cercle((.80, y), .17, (255, 200, 40, 90))
    p.cercle((.80, y), .09, (255, 215, 70, 255), (255, 250, 200), 5)
signal(p, "signal-tenebres-spectrales.jpg")

# Prison effrayante : un cercle orange sous chaque joueur
p = Panneau("")
p.boss((0, .5), 130)
for x, y in ((-.75, .1), (-.42, -.42), (.08, -.25), (.5, -.55), (.8, .05)):
    p.cercle((x, y), .22, (255, 140, 20, 130), (255, 175, 60), 8)
    joueur(p, (x, y))
signal(p, "signal-prison-effrayante.jpg")

# Impact spectral : modèle officiel de Gorseval, zone de frappe devant et sous lui
p = Panneau("")
p.im = Image.new("RGBA", (COTE, COTE), (38, 44, 54, 255))
p.calque(lambda d: d.ellipse([110, 520, 830, 760], fill=(225, 40, 40, 130), outline=ROUGE, width=8))
g = Image.open(CAPTURES / "Gorseval_front_right_render.png").convert("RGBA")
g = ImageEnhance.Brightness(g.resize((720, round(g.height * 720 / g.width)), Image.LANCZOS)).enhance(1.35)
p.im.alpha_composite(g, (80, 245))
p.fleche(((775 - 450) / RAYON, (475 - 440) / RAYON), ((775 - 450) / RAYON, (475 - 205) / RAYON), JAUNE, 20)
signal(p, "signal-impact-spectral.jpg")
