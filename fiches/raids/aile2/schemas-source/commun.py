# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Outils de dessin communs aux scripts de schémas de l'aile 2. Dépendance : Pillow.

Repère d'un panneau : centre en (0, 0), bord de l'arène au rayon 1, nord en haut (y positif).
"""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ICONES = Path(__file__).resolve().parents[4] / "icones"
COTE = 900
RAYON = 300
DECALAGE = 25
BLANC, JAUNE, BLEU = (255, 255, 255), (255, 225, 110), (150, 220, 255)
ROUGE, VERT, OR, VIOLET = (255, 90, 90), (140, 255, 160), (255, 175, 80), (205, 140, 255)
POLICE = "DejaVuSans-Bold.ttf"


def preparer(script, titre):
    """Lit les options et renvoie (dossier des captures, dossier de sortie)."""
    global POLICE
    ici = Path(script).resolve().parent
    a = argparse.ArgumentParser(description=titre)
    a.add_argument("--sortie", type=Path, default=ici.parent / "images")
    a.add_argument("--police", default=POLICE, help="police grasse TrueType")
    a = a.parse_args()
    POLICE = a.police
    a.sortie.mkdir(parents=True, exist_ok=True)
    return ici / "captures", a.sortie


def police(taille):
    return ImageFont.truetype(POLICE, taille)


def pol(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def fond_carte(fichier, centre, demi, lumiere=.5, flou=2):
    """Carré de carte de demi-côté `demi` pixels autour de `centre`, agrandi au format d'un panneau."""
    x, y = centre
    im = Image.open(fichier).convert("RGB").resize((COTE, COTE), Image.BICUBIC, box=(x - demi, y - demi, x + demi, y + demi))
    return ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(flou))).enhance(lumiere).convert("RGBA")


class Panneau:
    def __init__(self, fond, titre="", rayon=RAYON, decalage=DECALAGE):
        self.im, self.titre, self.rayon, self.decalage = fond.copy(), titre, rayon, decalage

    def pos(self, p):
        return COTE / 2 + p[0] * self.rayon, COTE / 2 + self.decalage - p[1] * self.rayon

    def calque(self, dessiner):
        o = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        dessiner(ImageDraw.Draw(o))
        self.im = Image.alpha_composite(self.im, o)

    def cercle(self, p, r, fond=None, bord=None, ep=5):
        u, v = self.pos(p)
        r *= self.rayon
        self.calque(lambda d: d.ellipse([u - r, v - r, u + r, v + r], fill=fond, outline=bord, width=ep))

    def secteur(self, p, r, de, vers, fond, bord=None):
        # angles dans le sens anti-horaire depuis l'est
        u, v = self.pos(p)
        r *= self.rayon
        self.calque(lambda d: d.pieslice([u - r, v - r, u + r, v + r], -vers, -de, fill=fond, outline=bord, width=4))

    def fleche(self, a, b, couleur=BLANC, ep=9):
        d = ImageDraw.Draw(self.im)
        p, q = self.pos(a), self.pos(b)
        t = math.atan2(q[1] - p[1], q[0] - p[0])
        for plus, c in ((6, (0, 0, 0)), (0, couleur)):
            pointe = (q[0] + plus * .8 * math.cos(t), q[1] + plus * .8 * math.sin(t))
            k = ep * 3.2 + plus * 1.4
            d.line([p, (q[0] - ep * 2.4 * math.cos(t), q[1] - ep * 2.4 * math.sin(t))], fill=c, width=ep + plus)
            d.polygon([pointe] + [(pointe[0] - k * math.cos(t + z), pointe[1] - k * math.sin(t + z)) for z in (.5, -.5)], fill=c)

    def arc(self, r, de, vers, couleur, ep=11):
        pts = [pol(r, de + (vers - de) * i / 16) for i in range(17)]
        ligne = [self.pos(x) for x in pts[:-1]]
        d = ImageDraw.Draw(self.im)
        d.line(ligne, fill=(0, 0, 0), width=ep + 6, joint="curve")
        d.line(ligne, fill=couleur, width=ep, joint="curve")
        self.fleche(pts[-2], pts[-1], couleur, ep)

    def rond(self, image, p, taille, bord=BLANC):
        u, v = self.pos(p)
        r = taille / 2 + 5
        ImageDraw.Draw(self.im).ellipse([u - r, v - r, u + r, v + r], fill=(15, 15, 20), outline=bord, width=5)
        masque = Image.new("L", (taille, taille), 0)
        ImageDraw.Draw(masque).ellipse([0, 0, taille - 1, taille - 1], fill=255)
        dessous = Image.new("RGBA", (taille, taille), (15, 15, 20, 255))
        dessous.alpha_composite(image.convert("RGBA").resize((taille, taille), Image.LANCZOS))
        self.im.paste(dessous, (int(u - taille / 2), int(v - taille / 2)), masque)

    def icone(self, fichier, p, taille, bord=BLANC):
        im = Image.open(fichier).convert("RGBA")
        c = min(im.size)
        self.rond(im.crop(((im.width - c) // 2, 0, (im.width - c) // 2 + c, c)), p, taille, bord)

    def tete(self, fichier, repere, p=(0, 0), taille=100, bord=BLANC):
        # repere : centre x, centre y et demi-côté, en fraction de la largeur de la capture
        im = Image.open(fichier).convert("RGB")
        x, y, k = (n * im.width for n in repere)
        self.rond(im.crop((round(x - k), round(y - k), round(x + k), round(y + k))), p, taille, bord)

    def jeton(self, texte, p, r=30, couleur=BLEU):
        u, v = self.pos(p)
        d = ImageDraw.Draw(self.im)
        d.ellipse([u - r, v - r, u + r, v + r], fill=couleur, outline=(0, 0, 0), width=4)
        d.text((u, v), texte, font=police(int(r * .95)), fill=(0, 0, 0), anchor="mm")

    def joueur(self, p, couleur=BLEU, k=1.3):
        u, v = self.pos(p)
        d = ImageDraw.Draw(self.im)
        d.pieslice([u - 27 * k, v - 2 * k, u + 27 * k, v + 58 * k], 180, 360, fill=couleur, outline=(0, 0, 0), width=4)
        d.ellipse([u - 15 * k, v - 28 * k, u + 15 * k, v + 2 * k], fill=couleur, outline=(0, 0, 0), width=4)

    def texte(self, t, u, v, taille=24, couleur=BLANC):
        f = police(taille)
        b = ImageDraw.Draw(self.im).multiline_textbbox((u, v), t, font=f, anchor="mm", align="center", spacing=6)
        self.calque(lambda d: d.rounded_rectangle([b[0] - 10, b[1] - 7, b[2] + 10, b[3] + 7], 9, fill=(0, 0, 0, 205)))
        ImageDraw.Draw(self.im).multiline_text((u, v), t, font=f, fill=couleur, anchor="mm", align="center", spacing=6)

    def ecran(self, couleur):
        # bord de l'écran coloré, dans le cadre gardé par signal()
        for i in range(60):
            self.calque(lambda d: d.rectangle([50 + i, 175 + i, 849 - i, 774 - i], outline=(*couleur, 235 - 4 * i)))

    def barre(self):
        # barre de défiance entamée, en haut du cadre gardé par signal()
        self.calque(lambda d: d.rounded_rectangle((210, 200, 690, 242), 10, fill=(20, 20, 20, 255), outline=(255, 255, 255), width=4))
        self.calque(lambda d: d.rectangle((220, 209, 600, 233), fill=(90, 210, 230, 255)))

    def fini(self):
        if self.titre:
            self.texte(self.titre, COTE / 2, 36, 30)
        return self.im.convert("RGB")


def bande(panneaux, chemin, legende, largeur):
    n, ecart, pied = len(panneaux), 10, 60
    im = Image.new("RGB", (COTE * n + ecart * (n - 1), COTE + pied), (20, 20, 24))
    for i, p in enumerate(panneaux):
        im.paste(p.fini(), (i * (COTE + ecart), 0))
    d = ImageDraw.Draw(im)
    f = police({1: 20, 2: 26}.get(n, 34))
    d.text((16, COTE + pied / 2), legende, font=f, fill=BLANC, anchor="lm")
    d.text((im.width - 16, COTE + pied / 2), "SCHÉMA", font=f, fill=(255, 220, 90), anchor="rm")
    im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS).save(chemin, quality=88)


def signal(q, chemin):
    im = q.im.convert("RGB").crop((50, 175, 850, 775))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([590, 546, 794, 594], 10, fill=(0, 0, 0))
    d.text((692, 570), "SCHÉMA", font=police(38), fill=(255, 220, 90), anchor="mm")
    im.save(chemin, quality=88)


def capture(source, chemin, largeur=None, boite=None):
    # boite : gauche, haut, droite, bas, en fraction des dimensions
    im = Image.open(source).convert("RGB")
    if boite:
        im = im.crop([round(b * c) for b, c in zip(boite, im.size * 2)])
    if largeur and im.width > largeur:
        im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    im.save(chemin, quality=90)


def cote_a_cote(sources, chemin, taille=(350, 560)):
    # sources : (fichier, titre, centre du cadrage)
    l, h = taille
    s = Image.new("RGB", ((l + 10) * len(sources), h + 80), (20, 20, 24))
    for i, (f, t, centre) in enumerate(sources):
        s.paste(ImageOps.fit(Image.open(f).convert("RGB"), taille, Image.LANCZOS, centering=centre), (5 + i * (l + 10), 10))
        ImageDraw.Draw(s).text((5 + i * (l + 10) + l / 2, h + 45), t, font=police(24), fill=BLANC, anchor="mm")
    s.save(chemin, quality=90)
