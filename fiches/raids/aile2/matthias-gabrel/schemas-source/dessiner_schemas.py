# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Matthias Gabrel et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile2/matthias-gabrel/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile2/matthias-gabrel/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Matthias Gabrel")
FOND = fond_carte(C / "Carte_Temple.png", (392.6, 268.4), 105, .4, 2)
HOMME = (C / "Matthias_Gabrel.jpg", (.49, .5, .18))
MONSTRE = (C / "Matthias_abomination.jpg", (.43, .47, .15))
CRANE = ICONES / "divers/volatile-poison-overhead-icon.png"
FONTAINES = {"SO": 225, "NO": 135, "NE": 45, "SE": 315}
EAU, SANG = (70, 170, 255, 220), (190, 20, 20, 220)


def temple(titre="", sales=(), fontaines=True):
    p = Panneau(FOND, titre)
    p.cercle((0, 0), 1.12, (62, 58, 62, 240), (150, 140, 130), 8)
    p.cercle((0, 0), .16, (120, 20, 30, 160), (170, 60, 60), 4)
    if fontaines:
        for nom, a in FONTAINES.items():
            p.cercle(pol(.9, a), .15, SANG if nom in sales else EAU, BLANC, 5)
    return p


# 1. Arène
p = temple("Le temple vu de dessus, nord en haut")
for nom, a in FONTAINES.items():
    p.jeton(nom, pol(.9, a), 30, BLEU)
for a in (0, 90, 180, 270):
    p.icone(CRANE, pol(.92, a), 50, VERT)
p.tete(*HOMME, (.0, .02), 110)
p.arc(.72, 206, 154, JAUNE, 9)
p.texte("Fontaines : une par Corruption,\ntoujours dans le même sens", 450, 372, 21, BLEU)
p.texte("Autel au centre :\nlieu du sacrifice", 450, 590, 21, (255, 150, 150))
p.texte("Crânes : contre le mur, entre deux fontaines,\noù poser Magie du sang instable", 450, 850, 22, VERT)
bande([p], S / "schema-arene.jpg", "Quatre fontaines, au sud-ouest, nord-ouest, nord-est et sud-est.", 900)

# 2. Les trois climats et l'abomination
a = temple("100 à 80 % : Tempête de neige")
a.tete(*HOMME, (0, 0), 100)
for x, y in ((-.45, .45), (.5, .15), (.1, -.65), (-.65, -.1)):
    a.cercle((x, y), .14, (170, 225, 255, 170), BLANC, 4)
a.jeton("E", (.22, -.25), 36, VERT)
a.joueur((.35, .4), OR, 1.1)
a.fleche((.42, .5), (.55, .56), OR, 8)
a.texte("Effacer la glace avec Brûlure\npour libérer le chemin des fontaines", 450, 850, 30)
b = temple("80 à 60 % : Vague de chaleur")
b.tete(*HOMME, (0, 0), 100)
b.jeton("E", (.22, -.25), 36, VERT)
for x, y in ((-.5, .4), (.55, -.3)):
    b.tete(C / "Fiery_Tornado.jpg", (.5, 1.15, .48), (x, y), 84, OR)
b.cercle(pol(.92, 0), .2, (170, 20, 20, 170), ROUGE, 5)
b.icone(CRANE, pol(.92, 0), 56, ROUGE)
b.fleche((.35, -.12), (.68, -.02), ROUGE, 9)
b.texte("Bouger sans cesse, poser le puits\ncontre le mur, entre deux fontaines", 450, 850, 30)
c = temple("60 à 40 % : Déluge")
c.tete(*HOMME, (0, 0), 100)
for x, y in ((0, -.6), (.55, -.15), (-.55, -.15), (.4, .5), (-.4, .5)):
    c.cercle((x, y), .29, (255, 140, 30, 90), OR, 5)
    c.joueur((x, y), BLEU, 1)
c.texte("S'écarter vite, puis ne plus bouger.\nLes cercles peuvent se croiser, pas les joueurs", 450, 850, 30)
d = temple("40 à 0 % : l'abomination")
d.calque(lambda t: t.rectangle([450 - 336, 425, 450 + 336, 525], fill=(120, 190, 255, 60)))
d.tete(*MONSTRE, (0, .3), 130)
d.joueur((-.95, 0), (200, 235, 255), 1.5)
d.fleche((-.75, 0), (.95, 0), BLEU, 14)
d.jeton("E", (.2, -.4), 36, VERT)
d.texte("Un esprit traverse la salle :\nquitter sa ligne, l'esquive ne protège pas", 450, 850, 30)
bande([a, b], S / "_h.jpg", "E : escouade. Positions indicatives.", 1500)
bande([c, d], S / "_b.jpg", "Sous 40 %, les trois climats reviennent en boucle, 30 s chacun.", 1500)
h, k = Image.open(S / "_h.jpg"), Image.open(S / "_b.jpg")
im = Image.new("RGB", (1500, h.height + k.height + 8), (20, 20, 24))
im.paste(h, (0, 0))
im.paste(k, (0, h.height + 8))
im.save(S / "schema-phases.jpg", quality=88)
(S / "_h.jpg").unlink()
(S / "_b.jpg").unlink()

# Signaux
p = temple(fontaines=False)
p.cercle((-.35, 0), .62, (220, 30, 30, 110), ROUGE, 12)
p.joueur((-.35, 0), BLEU, 2)
p.fleche((.05, 0), (.55, 0), JAUNE, 16)
p.cercle((.95, 0), .28, EAU, BLANC, 8)
signal(p, S / "signal-corruption.jpg")
p = temple(fontaines=False)
p.tete(*HOMME, (-.75, 0), 180)
p.cercle((-.75, 0), .5, (230, 30, 40, 90), (255, 70, 80), 12)
for x in (-.15, .12, .39, .66):
    p.fleche((x, .06), (x + .2, .06), ROUGE, 12)
p.joueur((1.1, .05), OR, 1.6)
signal(p, S / "signal-bouclier-de-sang.jpg")
p = temple(fontaines=False)
p.joueur((0, -.2), BLEU, 2.2)
p.fleche((0, .75), (0, .22), ROUGE, 30)
signal(p, S / "signal-sacrifice.jpg")
p = temple(fontaines=False)
p.cercle((0, -.15), .75, (180, 20, 20, 130), ROUGE, 10)
p.joueur((0, -.15), BLEU, 2)
p.icone(CRANE, (0, .33), 100, VERT)
signal(p, S / "signal-magie-du-sang.jpg")
p = temple(fontaines=False)
for x, y in ((-.68, .05), (.62, .1)):
    p.cercle((x, y), .55, (255, 140, 20, 80), OR, 10)
    p.cercle((x, y), .34, (255, 120, 10, 130))
    p.joueur((x, y), BLEU, 1.6)
signal(p, S / "signal-benediction-zelee.jpg")
p = temple(fontaines=False)
p.calque(lambda t: t.rectangle([50, 390, 850, 560], fill=(120, 190, 255, 60)))
p.cercle((-.7, 0), .28, (120, 190, 255, 120), BLEU, 8)
p.joueur((-.7, 0), (210, 240, 255), 1.9)
p.fleche((-.3, 0), (1.1, 0), BLEU, 20)
signal(p, S / "signal-esprit.jpg")

# Captures
cote_a_cote(((C / "Matthias_Gabrel.jpg", "Matthias", (.5, .2)), (C / "Matthias_abomination.jpg", "Sous 40 %", (.5, .3))), S / "portrait-matthias-gabrel.jpg")
# Les fichiers *_video.jpg viennent d'une vidéo officielle d'ArenaNet : liens dans la fiche.
capture(C / "Eclats_de_sang_video.jpg", S / "capture-eclats-de-sang.jpg", 480, (0, 0, .72, 1))
capture(C / "Fragments_de_rage_video.jpg", S / "capture-fragments-de-rage.jpg", 480, (.28, 0, 1, 1))
capture(C / "Regard_oppresseur_video.jpg", S / "capture-regard-de-l-oppresseur.jpg", 480, (0, 0, .64, 1))
capture(C / "Icy_Patch.jpg", S / "capture-plaque-de-glace.jpg")
capture(C / "Fiery_Tornado.jpg", S / "capture-tornade.jpg", 300, (0, .1, 1, .95))
