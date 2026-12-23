# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche Paressor et prépare ses captures. Dépendance : Pillow.

    python3 fiches/raids/aile2/paressor/schemas-source/dessiner_schemas.py                      # écrit dans images/
    python3 fiches/raids/aile2/paressor/schemas-source/dessiner_schemas.py --sortie /tmp/essai   # écrit ailleurs

Les fonctions de dessin sont dans aile2/schemas-source/commun.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "schemas-source"))
from commun import *  # noqa: E402,F403

C, S = preparer(__file__, "Schémas de la fiche Paressor")
FOND = fond_carte(C / "Carte_Antre.png", (201, 261), 105, .4, 3)
BOSS = (C / "Giant_Sloth.jpg", (.215, .27, .17))
VERMISSEAU = (C / "Slubling.jpg", (.3, .2, .2))
CRANE = ICONES / "divers/volatile-poison-overhead-icon.png"
FIXE = ICONES / "divers/fixated-purple.png"
CHAMPIGNONS = {1: 90, 2: 180, 3: 270, 4: 0}
SOL, POISON = (70, 62, 48, 235), (90, 200, 30, 120)


def antre(titre="", poison=True):
    p = Panneau(FOND, titre)
    p.cercle((0, 0), 1.12, SOL, (30, 25, 20), 8)
    if poison:
        p.cercle((0, 0), 1.1, POISON)
    return p


def enchantes(p):
    for n, a in CHAMPIGNONS.items():
        p.cercle(pol(.88, a), .13, (90, 190, 255, 150), BLEU, 5)
        p.jeton(str(n), pol(.88, a), 28, BLEU)


# 1. Arène
p = antre("L'antre vu de dessus, nord en haut")
enchantes(p)
for a in range(4):
    p.arc(.88, 108 + 90 * a, 162 + 90 * a, JAUNE, 9)
p.tete(*BOSS, (0, 0), 120)
p.texte("Entrée : le champignon 1\nlance le combat", 450, 98, 22, BLEU)
p.texte("Paressor, endormi", 450, 565, 22)
p.texte("Un nouveau champignon toutes les\n50 à 60 s, sens anti-horaire", 450, 850, 22, JAUNE)
bande([p], S / "schema-arene.jpg", "Bleu : champignons enchantés. Vert : sol empoisonné.", 900)

# 2. Les deux trajets et le placement
a = antre("Trajet par le centre")
for r, t in ((.6, 90), (.3, 115), (.3, 160), (.6, 180)):
    a.cercle(pol(r, t), .27, SOL)
enchantes(a)
a.fleche(pol(.72, 90), pol(.38, 100), VERT, 9)
a.fleche(pol(.3, 105), pol(.3, 165), VERT, 9)
a.fleche(pol(.36, 170), pol(.7, 180), VERT, 9)
a.texte("Vermisseaux regroupés et tués vite,\nmais peu de place pour les poisons", 450, 850, 24)
b = antre("Trajet le long du mur")
for t in range(90, 181, 15):
    b.cercle(pol(.82, t), .27, SOL)
enchantes(b)
b.arc(.84, 106, 164, VERT, 9)
b.texte("Plus de place, poisons faciles à poser,\nmais vermisseaux dispersés", 450, 850, 24)
c = antre("Placement pendant le trajet")
for t in range(90, 196, 15):
    c.cercle(pol(.72, t), .32, SOL)
c.tete(*BOSS, pol(.72, 140), 110)
c.icone(FIXE, pol(.62, 172), 62, VIOLET)
c.jeton("E", pol(.78, 112), 36, VERT)
c.tete(*VERMISSEAU, pol(.86, 200), 70, BLEU)
c.cercle(pol(1.0, 82), .2, (170, 20, 20, 170), ROUGE, 5)
c.icone(CRANE, pol(1.0, 82), 56, ROUGE)
c.arc(1.2, 120, 165, JAUNE, 9)
c.texte("Vermisseau allié :\nouvre la voie", 160, 690, 24, BLEU)
c.texte("Joueur fixé : devant,\nboss tourné vers le centre", 640, 470, 24, VIOLET)
c.texte("Poison volatil : derrière,\ncontre le mur", 690, 110, 24, (255, 150, 150))
c.texte("E : escouade, derrière Paressor", 450, 850, 24, VERT)
bande([a, b, c], S / "schema-trajets.jpg", "Exemple entre les champignons 1 et 2. Positions et tailles approximatives.", 1600)

# Signaux
p = antre(poison=False)
for x, y in ((-.75, .35), (.7, .35), (-.55, -.45), (.6, -.4)):
    for dx, dy in ((0, 0), (.09, .06), (.17, -.03)):
        p.cercle((x + dx, y + dy), .24, (255, 150, 30, 70), (255, 170, 60), 6)
    p.joueur((x + .1, y), BLEU, 1.2)
p.tete(*BOSS, (0, .1), 170)
signal(p, S / "signal-courroux.jpg")
p = antre(poison=False)
p.secteur((-.5, 0), 1.75, -28, 28, (255, 100, 10, 190), JAUNE)
p.tete(*BOSS, (-.62, 0), 190)
p.joueur((.55, .05), VIOLET, 1.6)
for y in (.35, -.3):
    p.joueur((-1.15, y), VERT, 1.3)
signal(p, S / "signal-halitose.jpg")
p = antre(poison=False)
p.cercle((0, -.1), .78, (120, 200, 20, 90), (170, 230, 60), 10)
p.cercle((0, -.1), .42, (120, 200, 20, 130))
p.joueur((0, -.12), BLEU, 2)
p.icone(CRANE, (0, .3), 100, VERT)
p.ecran((255, 220, 40))
signal(p, S / "signal-poison-volatil.jpg")
p = antre(poison=False)
for i in range(12):
    p.fleche(pol(.36, i * 30), pol(.62 if i % 2 else .8, i * 30), VERT, 8)
    p.cercle(pol(.74 if i % 2 else .95, i * 30), .08, (190, 90, 220, 220), VIOLET, 4)
p.tete(*BOSS, (0, 0), 180)
signal(p, S / "signal-spores.jpg")

# Captures
capture(C / "Giant_Sloth.jpg", S / "portrait-paressor.jpg", 500)
# Sommeil_video.jpg vient d'une vidéo officielle d'ArenaNet : lien dans la fiche.
capture(C / "Sommeil_video.jpg", S / "capture-sommeil.jpg", 480, (0, .13, 1, 1))
capture(C / "Slubling.jpg", S / "capture-vermisseau.jpg", 480)
capture(C / "Golden_Slubling_bundle.jpg", S / "capture-vermisseau-dore.jpg")
cote_a_cote(((C / "Imbued_Mushroom.jpg", "Enchanté : à manger", (.5, .8)), (C / "Poison_Mushroom.jpg", "Toxique : à faire dévorer", (.5, .3))),
            S / "deux-champignons.jpg", (370, 380))
