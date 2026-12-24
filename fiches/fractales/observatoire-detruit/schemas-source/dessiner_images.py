# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Prépare les images de la page de l'Observatoire détruit et dessine son plan. Dépendance : Pillow.

    python3 fiches/fractales/observatoire-detruit/schemas-source/dessiner_images.py                     # écrit dans images/
    python3 fiches/fractales/observatoire-detruit/schemas-source/dessiner_images.py --sortie /tmp/essai   # écrit ailleurs

Le fond est la carte publiée par le wiki (captures de la fiche de Skorvald), dont on garde les trois lieux du parcours.
Les places des clés viennent du plan du succès « Études extrascolaires du genre astral » du wiki, ramené à cette carte.
Fonctions communes : raids/aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "raids/aile2/schemas-source"))
import commun  # noqa: E402

C, S = commun.preparer(__file__, "Images de la page de l'Observatoire détruit")
police, OR, BLEU, BLANC, VERT = commun.police, commun.OR, commun.BLEU, commun.BLANC, commun.VERT
FRACTALE = C.parents[1]
SOMBRE, GRIS = (20, 20, 25), (190, 190, 200)
LARGEUR, HAUTEUR, PANNEAU = 994, 645, 600
# lieu : cadre sur la carte du wiki, coin du panneau dans l'image, échelle, titre
LIEUX = [
    ((20, 45, 275, 300), (0, 0), 434 / 255, "Observatoire"),
    ((100, 1542, 440, 1691), (0, 455), 434 / 340, "Plateforme d'Arkk"),
    ((1325, 448, 1775, 985), (454, 0), 1.2, "Galaxie"),
]
# position sur la carte, couleur, contenu, précision
ETAPES = [
    ((48, 170), BLEU, "Arrivée", "Présage du mode défi"),
    ((156, 173), OR, "Skorvald", "Quatre îles à 66 % et 33 %"),
    ((1600, 527), BLEU, "Trois portails", "Yokko ouvre celui du sud"),
    ((1575, 712), BLEU, "Îlots", "Golems à détruire"),
    ((1676, 868), BLEU, "Agathe", "À faire rebondir"),
    ((1560, 902), BLEU, "Golem élite", "Dernier îlot"),
    ((1403, 851), OR, "Artsariiv", "Après le golem élite"),
    ((224, 1615), OR, "Arkk", "Par le portail de l'ouest"),
]
CLES = [((1679, 723), "A"), ((1566, 667), "B"), ((1729, 879), "C"), ((1514, 930), "D"), ((1533, 746), "E")]
TRAJETS = [
    [(48, 170), (75, 193), (105, 197), (156, 173)],
    [(1600, 527), (1420, 527), (1420, 590)],
    [(1735, 697), (1690, 697), (1575, 712), (1676, 868), (1560, 902), (1403, 851)],
    [(1420, 527), (1362, 527)],
    [(422, 1615), (224, 1615)],
]


def pastille(d, x, y, texte, couleur, r=25, taille=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SOMBRE, outline=couleur, width=5)
    d.text((x, y), texte, font=police(taille), fill=couleur, anchor="mm")


def ecran(p):
    for (x0, y0, x1, y1), (g, h), e, _ in LIEUX:
        if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
            return g + (p[0] - x0) * e, h + (p[1] - y0) * e
    raise ValueError(f"point hors des trois lieux : {p}")


carte = Image.open(FRACTALE / "skorvald-le-brise/schemas-source/captures/Carte_Observatoire.jpg").convert("RGB")
im = Image.new("RGB", (LARGEUR, HAUTEUR + PANNEAU), SOMBRE)
for cadre, coin, e, _ in LIEUX:
    v = carte.crop(cadre)
    im.paste(ImageEnhance.Brightness(v.resize([round(c * e) for c in v.size], Image.LANCZOS)).enhance(.75), coin)
d = ImageDraw.Draw(im)
for t in TRAJETS:
    d.line([ecran(p) for p in t], fill=BLANC, width=5, joint="curve")
for _, (g, h), _, titre in LIEUX:
    d.text((g + 14, 600 if titre == "Galaxie" else h + 12), titre, font=police(23), fill=BLANC, stroke_width=4, stroke_fill=SOMBRE, anchor="la")
for p, texte, ancre in (((1334, 468), "Vers Arkk", "lm"), ((1440, 596), "Vers les îlots", "lm")):
    d.text(ecran(p), texte, font=police(20), fill=BLANC, stroke_width=4, stroke_fill=SOMBRE, anchor=ancre)
for p, lettre in CLES:
    pastille(d, *ecran(p), lettre, VERT, 17, 20)
h = HAUTEUR
d.text((30, h + 45), "Observatoire détruit", font=police(30), fill=BLANC, anchor="lm")
d.text((LARGEUR - 30, h + 45), "Schéma, nord en haut", font=police(21), fill=GRIS, anchor="rm")
for n, (p, couleur, contenu, precision) in enumerate(ETAPES, 1):
    pastille(d, *ecran(p), str(n), couleur)
    g, ly = 30 + (n - 1) % 2 * 480, h + 115 + (n - 1) // 2 * 87
    pastille(d, g + 25, ly, str(n), couleur)
    d.text((g + 66, ly - 16), contenu, font=police(24), fill=couleur, anchor="lm")
    d.text((g + 66, ly + 18), precision, font=police(21), fill=GRIS, anchor="lm")
for (g, ly), couleur, texte in (((30, h + 475), OR, "Boss"), ((510, h + 475), BLEU, "Étape sans boss"),
                                ((30, h + 530), VERT, "A à E : clés de données (succès du mode normal)")):
    d.ellipse((g + 14, ly - 11, g + 36, ly + 11), outline=couleur, width=5)
    d.text((g + 66, ly), texte, font=police(21), fill=GRIS, anchor="lm")
im.save(S / "schema-parcours.jpg", quality=90)


def reduire(source, nom, taille, centre=(.5, .5)):
    ImageOps.fit(Image.open(source).convert("RGB"), taille, Image.LANCZOS, centering=centre).save(S / nom, quality=88)


reduire(C / "Shattered_Observatory_Fractal.jpg", "banniere-observatoire-detruit.jpg", (1024, 512), (.5, .6))
for n, lettre in enumerate("abcde", 1):
    reduire(C / f"Data_Key_{n}_location.jpg", f"cle-{lettre}.jpg", (600, 400))
for boss, source, centre in (("skorvald-le-brise", "Skorvald_phase_finale", (.5, .1)), ("artsariiv", "Artsariiv", (.5, .1)),
                             ("arkk", "Arkk", (.5, .05))):
    reduire(FRACTALE / boss / "schemas-source/captures" / f"{source}.jpg", f"vignette-{boss}.jpg", (360, 440), centre)
