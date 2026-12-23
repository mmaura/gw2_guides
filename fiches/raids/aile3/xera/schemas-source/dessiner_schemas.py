# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Xera et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile3/xera/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile3/xera/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "aile2/schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Xera")
FOND = fond_carte(C / "Carte_Chateau.png", (250, 250), 245, .4, 3)
XERA = (C / "Xera.jpg", (.5, .19, .2))
ILLUSION = (C / "Xera_Illusion.jpg", (.52, .3, .19))
ECLAT = C / "Bloodstone_Fragment_Xera.jpg"
SOL, BORD = (88, 100, 112, 245), (165, 175, 185)
PF = {n: 70 - 60 * (n - 1) for n in range(1, 7)}
# demi-disque couvert par le puits : angle de départ, sens anti-horaire depuis l'est
MOITIES = {"est": -120, "nord": -30, "ouest": 60, "sud": 150}
REPERES = {"flèche": (-.17, .17), "cercle": (.17, -.17), "cœur": (.66, -.5), "carré": (.4, .66), "étoile": (-.66, .52)}


def tour(titre="", r=1.1):
    p = Panneau(FOND, titre)
    p.cercle((0, 0), r, SOL, BORD, 8)
    for i in range(12):
        ImageDraw.Draw(p.im).line([p.pos(pol(r * .2, 30 * i)), p.pos(pol(r * .98, 30 * i))], fill=(120, 132, 145), width=2)
    return p


def eclat(p, pos, taille=66, zone=None):
    if zone:
        p.cercle(pos, zone, (255, 150, 60, 70), OR, 4)
    p.icone(ECLAT, pos, taille, ROUGE)


# 1. Les plates-formes
a = Panneau(FOND, "Ouverture : deux groupes, un par côté")
b = Panneau(FOND, "À 50 % : le tour complet, ensemble")
for p in (a, b):
    p.cercle((0, 0), .52, SOL, BORD, 6)
    for n, g in PF.items():
        p.cercle(pol(1.02, g), .27, SOL, BORD, 6)
for n, g in PF.items():
    a.texte({1: "1\ndépart", 2: "2\norbes", 3: "3\nboutons", 4: "4\nréunion", 5: "5\nboutons", 6: "6\norbes"}[n], *a.pos(pol(1.02, g)), 24)
    b.jeton(str(n), pol(1.02, g), 34, BLEU)
for n, m in ((1, 2), (2, 3), (3, 4)):
    a.arc(1.02, PF[n] - 18, PF[m] + 20, VERT, 10)
for n, m in ((1, 6), (6, 5), (5, 4)):
    a.arc(1.02, PF[n] + 18, (PF[m] + 360 if PF[m] < PF[n] else PF[m]) - 20, OR, 10)
for i in range(5):
    g = PF[4] - 60 * i
    b.arc(1.02, g - 18, g - 40, JAUNE, 10)
a.tete(*XERA, (0, 0), 120)
b.tete(*XERA, (0, 0), 120)
b.fleche(pol(.34, PF[4]), pol(.72, PF[4]), JAUNE, 10)
bande([a, b], S / "schema-plates-formes.jpg", "Nord en haut. Numéros : ceux de Snow Crows.", 1500)

# 2. Les deux épreuves
a = tour("Orbes : une par brèche")
eclat(a, (0, 0), 110)
a.cercle((0, 0), .27, (120, 200, 255, 60), BLEU, 6)
for i in range(3):
    g = 90 + 120 * i
    a.cercle(pol(.72, g), .12, (255, 235, 150, 255), JAUNE, 6)
    a.cercle(pol(.72, g - 60), .15, (190, 90, 255, 220), VIOLET, 6)
    a.arc(.72, g - 14, g - 40, JAUNE, 9)
    a.cercle(pol(.43, g - 28), .1, (255, 120, 20, 150), OR, 5)
    a.joueur(pol(.76, g + 20), BLEU, 1.1)
a.texte("Pousser dans le sens horaire,\nhors des cercles orange", 450, 850, 30)
b = tour("Boutons : trois joueurs, à tour de rôle")
eclat(b, (0, 0), 110)
for i in range(3):
    g = 90 + 120 * i
    b.cercle(pol(.72, g), .2, (90, 200, 255, 120), BLEU, 6)
    b.joueur(pol(.72, g), BLEU, 1.3)
    b.arc(.72, g - 20, g - 98, JAUNE, 9)
b.texte("À 9 charges, tout le monde passe\nau bouton suivant en même temps", 450, 850, 30)
bande([a, b], S / "schema-epreuves.jpg", "Places approximatives.", 1500)

# 3. Ordre des puits
ORDRES = (("De 100 à 50 %, toutes les 30 s", ("est", "nord", "ouest", "sud")), ("De 50 à 0 %, toutes les 25 s", ("ouest", "nord", "sud", "est")))
im = Image.new("RGB", (1500, 900), (20, 20, 24))
d = ImageDraw.Draw(im)
for i, (titre, ordre) in enumerate(ORDRES):
    d.text((20, 32 + 420 * i), titre, font=police(27), fill=JAUNE, anchor="lm")
    for j, m in enumerate(ordre):
        p = tour()
        p.secteur((0, 0), 1.08, MOITIES[m], MOITIES[m] + 180, (255, 90, 200, 170), (255, 160, 230))
        im.paste(p.fini().crop((95, 120, 805, 830)).resize((330, 330), Image.LANCZOS), (25 + 370 * j, 60 + 420 * i))
        d.text((190 + 370 * j, 410 + 420 * i), f"{j + 1}. {m}", font=police(24), fill=BLANC, anchor="mm")
d.text((20, 872), "En rose : moitié à quitter. Nord en haut.", font=police(24), fill=BLANC, anchor="lm")
d.text((1480, 872), "SCHÉMA", font=police(24), fill=(255, 220, 90), anchor="rm")
im.save(S / "schema-puits.jpg", quality=88)

# 4. Placement de Xera
a = tour("De 100 à 50 %")
b = tour("De 50 à 0 %")
a.arc(1.02, -92, -190, ROUGE, 11)
b.arc(1.02, -88, 10, ROUGE, 11)
for p, trajet in ((a, ("flèche", "cœur", "cercle", "carré")), (b, ("cercle", "étoile", "cercle", "carré", "cœur"))):
    vus = {}
    for i, nom in enumerate(trajet, 1):
        vus.setdefault(nom, []).append(str(i))
    for nom, rangs in vus.items():
        x, y = REPERES[nom]
        p.cercle((x, y), .13, (30, 60, 90, 255), BLEU, 6)
        p.texte(", ".join(rangs), *p.pos((x, y)), 30, JAUNE)
        u, v = p.pos((x, y))
        p.texte(nom, u, v + 58, 23)
a.texte("Éclats : du sud, sens horaire", 450, 862, 28, (255, 150, 150))
b.texte("Éclats : du sud, sens antihoraire", 450, 862, 28, (255, 150, 150))
bande([a, b], S / "schema-placement.jpg", "Nombres : ordre des positions. Nord en haut.", 1500)

# Signaux
p = tour()
p.secteur((0, 0), 1.6, -90, 90, (255, 90, 200, 150), (255, 170, 230))
p.joueur((-.6, 0), VERT, 2)
p.joueur((.55, 0), ROUGE, 2)
p.fleche((.35, .35), (-.2, .35), JAUNE, 18)
signal(p, S / "signal-puits.jpg")
p = tour()
p.calque(lambda t: t.rectangle([418, 0, 482, 480], fill=(205, 110, 255, 210)))
p.cercle((0, 0), .2, (205, 110, 255, 200), BLANC, 6)
for g in (200, 235, 340, 305, 20, 160):
    p.cercle(pol(.62, g), .09, (255, 60, 70, 255), (0, 0, 0), 5)
    p.fleche(pol(.74, g), pol(.98, g), ROUGE, 10)
signal(p, S / "signal-laser.jpg")
p = tour()
p.cercle((0, -.1), .62, (90, 180, 255, 120), BLEU, 12)
for x, y in ((-.28, -.1), (0, .1), (.28, -.1), (0, -.35)):
    p.joueur((x, y), BLEU, 1.4)
for x in (-1.02, 1.02):
    p.tete(*ILLUSION, (x, .3), 150, ROUGE)
    p.fleche((x * .82, .12), (x * .66, 0), ROUGE, 14)
signal(p, S / "signal-intervention.jpg")
p = tour()
p.tete(*XERA, (-.45, 0), 200)
p.secteur((-.45, 0), 1.05, -35, 35, (255, 60, 80, 130), ROUGE)
p.joueur((.35, 0), OR, 1.8)
for y in (-.3, 0, .3):
    p.joueur((-1.08, y), BLEU, 1.1)
signal(p, S / "signal-frenesie.jpg")

# Plan du Château corrompu, sur la carte de l'aile publiée par le wiki
CARTE = Path(__file__).resolve().parents[2] / "schemas-source/captures/Stronghold_of_the_Faithful_map.jpg"
G, H, Z = 90, 962, 1.8
im = Image.open(CARTE).convert("RGB").crop((G, H, 620, 1600))
im = ImageEnhance.Brightness(im.resize((round(im.width * Z), round(im.height * Z)), Image.LANCZOS)).enhance(.8)
im2 = Image.new("RGB", (im.width, im.height + 145), (20, 20, 24))
im2.paste(im)
d = ImageDraw.Draw(im2)
ROSE = (255, 150, 235)


def z(x, y):
    return (x - G) * Z, (y - H) * Z


def trace(points, couleur):
    for c, w in (((0, 0, 0), 12), (couleur, 6)):
        d.line([z(*p) for p in points], fill=c, width=w, joint="curve")


def marque(p, t, couleur, carre=False, r=19):
    x, y = z(*p)
    (d.rectangle if carre else d.ellipse)((x - r, y - r, x + r, y + r), fill=(20, 20, 25), outline=couleur, width=4)
    d.text((x, y), t, font=police(23), fill=couleur, anchor="mm")


for t in ([(339, 975), (339, 1046), (395, 1046)], [(304, 1119), (361, 1151)], [(406, 1163), (372, 1194)],
          [(364, 1456), (327, 1456), (327, 1405), (341, 1385), (262, 1400), (227, 1412), (227, 1459)],
          [(226, 1197), (226, 1240), (174, 1240), (174, 1440), (248, 1495), (322, 1533), (440, 1533), (452, 1544)]):
    trace(t, BLEU)
trace([(406, 1163), (471, 1206)], VERT)
trace([(406, 1163), (442, 1131)], JAUNE)
trace([(543, 1446), (519, 1468)], JAUNE)
trace([(505, 1379), (510, 1297), (473, 1297)], ROUGE)
for p, t in (((395, 1046), "1"), ((304, 1119), "1"), ((361, 1151), "2"), ((406, 1163), "2"), ((372, 1194), "3"), ((364, 1456), "3"), ((320, 1430), "B"),
             ((505, 1379), "B"), ((336, 1400), "4"), ((226, 1197), "4"), ((442, 1131), "A"), ((543, 1446), "A")):
    marque(p, t, ROSE)
for p, t in (((471, 1206), "1"), ((519, 1468), "2"), ((362, 1379), "3"), ((227, 1459), "4"), ((473, 1297), "5")):
    marque(p, t, JAUNE, True)
x, y = z(355, 1283)
d.ellipse((x - 60, y - 60, x + 60, y + 60), outline=ROUGE, width=6)
for (x, y), t, k in ((z(339, 975), "Départ", BLANC), (z(355, 1283), "Ne pas regarder", ROUGE), (z(470, 1572), "Cloche", BLANC)):
    b = d.textbbox((x, y), t, font=police(20), anchor="mm")
    d.rounded_rectangle((b[0] - 7, b[1] - 5, b[2] + 7, b[3] + 5), 7, fill=(0, 0, 0))
    d.text((x, y), t, font=police(20), fill=k, anchor="mm")
u = im.height
for x, y, t, k in ((18, 28, "Ronds : portails", ROSE), (300, 28, "Carrés : boutons", JAUNE), (18, 70, "Bleu : groupe", BLEU), (300, 70, "Vert : saut vers 1", VERT),
                   (600, 70, "Jaune : portail A, bouton 2", JAUNE), (18, 112, "Rouge : portail B, bouton 5", ROUGE)):
    d.text((x, u + y), t, font=police(21), fill=k, anchor="lm")
d.text((im.width - 18, u + 112), "SCHÉMA, nord en haut", font=police(21), fill=(255, 220, 90), anchor="rm")
im2.save(S / "schema-chateau.jpg", quality=88)

# Captures. Silhouettes_video.jpg vient d'une vidéo officielle d'ArenaNet : lien dans la fiche.
cote_a_cote(((C / "Xera.jpg", "Xera", (.5, .1)), (C / "Xera_Illusion.jpg", "Son illusion", (.5, .4))), S / "portrait-xera.jpg")
capture(C / "Bloodstone_Fragment_Xera.jpg", S / "capture-eclat.jpg")
capture(C / "Silhouettes_video.jpg", S / "capture-silhouettes.jpg", 900)
cote_a_cote(((C / "Haunting_Statue.jpg", "Statue envoûtante", (.5, .3)), (C / "Portal_Twisted_Castle.jpg", "Portail actif", (.5, .5)), (C / "Fountain.jpg", "Fontaine", (.5, .5))), S / "chateau-elements.jpg", (330, 420))
