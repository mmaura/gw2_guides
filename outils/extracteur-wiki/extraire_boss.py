#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Extrait du wiki anglais de Guild Wars 2 et de guildjen.com l'essentiel d'un boss de raid, de strike ou de fractale CM.

    python3 outils/extracteur-wiki/extraire_boss.py "Gardien de la Vallée"
    python3 outils/extracteur-wiki/extraire_boss.py MAMA
    python3 outils/extracteur-wiki/extraire_boss.py --liste
    python3 outils/extracteur-wiki/extraire_boss.py Gorseval --sections fiche,skills
    python3 outils/extracteur-wiki/extraire_boss.py --tous

Le résultat va dans un fichier Markdown ; seul un résumé s'affiche.
Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

API = "https://wiki.guildwars2.com/api.php"
AGENT = "gw2-doc-extractor/1.0"
SORTIE = Path(__file__).resolve().parent / "extraits"
SECTIONS = ("fiche", "skills", "phases", "defi", "prelim", "guildjen", "images")
DEFAUT = tuple(s for s in SECTIONS if s != "prelim")
GUILDJEN = "https://guildjen.com/wp-json/wp/v2/posts"
GENERIQUE = "Monster Skill.png"  # icône commune du wiki, sans intérêt pour distinguer un skill
SEP = "\n\n@@BLOC@@\n\n"

AILES = {
    1: "Spirit Vale", 2: "Salvation Pass", 3: "Stronghold of the Faithful",
    4: "Bastion of the Penitent", 5: "Hall of Chains", 6: "Mythwright Gambit",
    7: "The Key of Ahdashim", 8: "Mount Balrior",
}
# (aile, nom affiché, pages du wiki, titre de section dans la page de l'aile,
#  titre de la section des préliminaires, autres noms acceptés)
BOSS = [
    (1, "Vale Guardian", ["Vale Guardian"], "Vale Guardian", "Colored Guardians", ["Gardien de la Vallée", "VG"]),
    (1, "Gorseval the Multifarious", ["Gorseval the Multifarious"], "Gorseval the Multifarious", "Spirit Woods", ["Gorseval le Disparate"]),
    (1, "Sabetha the Saboteur", ["Sabetha the Saboteur"], "Sabetha the Saboteur", "Bandits", ["Sabetha la saboteuse"]),
    (2, "Slothasor", ["Slothasor"], "Slothasor", "Slublings", ["Paressor"]),
    (2, "Bandit Trio", ["Berg", "Zane", "Narella"], "Protect the caged prisoners", None, ["Trio de bandits", "Berg", "Zane", "Narella"]),
    (2, "Matthias Gabrel", ["Matthias Gabrel"], "Matthias Gabrel", None, []),
    (3, "Keep Construct", ["Keep Construct"], "Keep Construct", "Siege the Stronghold", ["Titan du fort", "KC"]),
    (3, "Xera", ["Xera"], "Xera", "Twisted Castle", []),
    (4, "Cairn the Indomitable", ["Cairn the Indomitable"], "Cairn the Indomitable", None, ["Cairn l'Indomptable"]),
    (4, "Mursaat Overseer", ["Mursaat Overseer"], "Mursaat Overseer", None, ["Surveillant mursaat", "MO"]),
    (4, "Samarog", ["Samarog"], "Samarog", None, []),
    (4, "Deimos", ["Deimos"], "Deimos", None, []),
    (5, "Soulless Horror", ["Soulless Horror"], "Soulless Horror", None, ["Horreur sans âme", "SH"]),
    (5, "Statues of Grenth", ["Broken King", "Eater of Souls (Hall of Chains)", "Eye of Judgment", "Eye of Fate"], "Statues of Grenth", "River of Souls", ["Statues de Grenth", "Broken King", "Eater of Souls", "Eye of Judgment", "Eye of Fate"]),
    (5, "Dhuum", ["Dhuum"], "The Voice in the Void", None, []),
    (6, "Conjured Amalgamate", ["Conjured Amalgamate"], "Conjured Amalgamate", None, ["CA"]),
    (6, "Twin Largos", ["Nikare", "Kenut"], "Twin Largos", "Sorting & Appraisal", ["Largos jumeaux", "Nikare", "Kenut"]),
    (6, "Qadim", ["Qadim"], "Qadim", None, []),
    (7, "Cardinal Adina", ["Cardinal Adina"], "Cardinal Adina", "Access to the Basalt Arena", ["Cardinale Adina"]),
    (7, "Cardinal Sabir", ["Cardinal Sabir"], "Cardinal Sabir", "Access to Fractured Conservatory", []),
    (7, "Qadim the Peerless", ["Qadim the Peerless"], "Qadim the Peerless", None, ["Qadim l'Inégalé", "QTP"]),
    (8, "Greer, the Blightbringer", ["Greer, the Blightbringer"], "Blightbringer's Court", "Cleanse the camp", ["Greer, le porte-fléau"]),
    (8, "Decima, the Stormsinger", ["Decima, the Stormsinger"], "Stormsinger's Court", "Cleanse the camp", []),
    (8, "Ura", ["Ura"], "Steamshrieker's Court", "Cleanse the camp", ["Ura, the Steamshrieker"]),
]
# Guides de guildjen.com : un article par aile, un titre « h2 » par rencontre.
GUIDES = {
    1: "spirit-vale-wing-1-raid-guide", 2: "salvation-pass-wing-2-raid-guide",
    3: "stronghold-of-the-faithful-wing-3-raid-guide", 4: "bastion-of-the-penitent-wing-4-raid-guide",
    5: "hall-of-chains-wing-5-raid-guide", 6: "mythwright-gambit-wing-6-raid-guide",
    7: "the-key-of-ahdashim-wing-7-raid-guide", 8: "mount-balrior-wing-8-guide",
}
GUIDE_TITRES = {"Greer, the Blightbringer": "Greer", "Decima, the Stormsinger": "Decima"}
GUIDE_PRELIM = {"Vale Guardian": "Getting Started", "Gorseval the Multifarious": "Spirit Woods",
                "Keep Construct": "Siege the Stronghold", "Xera": "Twisted Castle",
                "Statues of Grenth": "River of Souls", "Cardinal Adina": "Gate", "Cardinal Sabir": "Gate"}
# Fractales avec un mode défi (CM). La clé, qui remplace le numéro d'aile, est aussi le nom du dossier
# dans fiches/fractales/ : (page du wiki et catégorie de succès de l'API, niveau du CM, guide GuildJen).
FRACTALES = {
    "trone-solitaire": ("Solitary Throne Fractal", 94, "solitary-throne-fractal-guide"),
    "deuil-du-foyer": ("Kinfall Fractal", 95, "kinfall-fractal-guide"),
    "cauchemars": ("Nightmare Fractal", 96, "nightmare-fractal-guide"),
    "observatoire-detruit": ("Shattered Observatory Fractal", 97, "shattered-observatory-fractal-guide"),
    "pic-de-sunqua": ("Sunqua Peak Fractal", 98, "sunqua-peak-fractal-guide"),
    "ressac-silencieux": ("Silent Surf Fractal", 99, "silent-surf-fractal-guide"),
    "tour-solitaire": ("Lonely Tower Fractal", 100, "the-lonely-tower-fractal-guide"),
}
AILES.update({cle: f[0] for cle, f in FRACTALES.items()})
GUIDES.update({cle: f[2] for cle, f in FRACTALES.items()})
BOSS += [
    ("trone-solitaire", "The Eternal Tyrant", ["The Eternal Tyrant"], None, None, ["Tyran éternel"]),
    ("deuil-du-foyer", "Legendary Whispering Shadow", ["Legendary Whispering Shadow"], None, None, ["Ombre murmurante", "Whispering Shadow"]),
    ("cauchemars", "MAMA", ["MAMA", "Green Synergetic Assault Knight"], None, None, []),
    ("cauchemars", "Siax the Corrupted", ["Siax the Corrupted"], None, None, ["Siax"]),
    ("cauchemars", "Ensolyss of the Endless Torment", ["Ensolyss of the Endless Torment"], None, None, ["Ensolyss"]),
    ("observatoire-detruit", "Skorvald the Shattered", ["Skorvald the Shattered"], None, None, ["Skorvald le brisé"]),
    ("observatoire-detruit", "Artsariiv", ["Artsariiv"], None, None, []),
    ("observatoire-detruit", "Arkk", ["Arkk"], None, None, []),
    ("pic-de-sunqua", "Ai, Keeper of the Peak", ["Ai, Keeper of the Peak"], None, None, []),
    ("ressac-silencieux", "Kanaxai, Scythe of House Aurkus", ["Kanaxai, Scythe of House Aurkus"], None, None, ["Kanaxai"]),
    ("tour-solitaire", "Eparch", ["Eparch"], None, None, []),
]
# Début des titres à lire pour chaque boss de fractale. « normal » : même combat hors CM, pour les mécaniques
# de base ; « defi » : sous-section du CM (absent : tout le CM) ; « prelim » : ce qui précède. gj_* : GuildJen.
PLAN_FRACTALE = {
    "The Eternal Tyrant": {"normal": ["The Eternal Tyrant"], "prelim": ["Fire Dais", "Ice Dais", "Earth Dais", "Air Dais"],
                           "gj_normal": ["The Eternal Tyrant", "Eternal Tyrant", "Isgarren"], "gj_prelim": ["Fire", "Ice", "Earth", "Air"]},
    "Legendary Whispering Shadow": {"normal": ["Legendary Whispering Shadow"], "prelim": ["Overview"],
                                    "gj_normal": ["Whispering Shadow"], "gj_prelim": ["Fractal Guide"]},
    "MAMA": {"normal": ["Rooms 1-2"], "defi": ["MAMA"], "gj_normal": ["Multiform"], "gj_defi": ["MAMA"]},
    "Siax the Corrupted": {"normal": ["Rooms 4-5"], "defi": ["Siax"], "prelim": ["Room 3", "Altars"],
                           "gj_normal": ["Siax"], "gj_defi": ["Siax"], "gj_prelim": ["Capture Points"]},
    "Ensolyss of the Endless Torment": {"normal": ["Room 6"], "defi": ["Ensolyss"],
                                        "gj_normal": ["Ensolyss"], "gj_defi": ["Ensolyss"]},
    "Skorvald the Shattered": {"normal": ["Skorvald"], "defi": ["Skorvald"],
                               "gj_normal": ["Skorvald"], "gj_defi": ["Skorvald"]},
    # Artsariiv remplace Viirastra en CM.
    "Artsariiv": {"normal": ["Viirastra"], "defi": ["Artsariiv"], "prelim": ["Galaxy islands"],
                  "gj_normal": ["Viirastra"], "gj_defi": ["Artsariiv"], "gj_prelim": ["Marbles"]},
    "Arkk": {"normal": ["Arkk"], "defi": ["Arkk"], "gj_normal": ["Arkk"], "gj_defi": ["Arkk"]},
    # Ai reprend les mécaniques des trois boss du mode normal, que le CM saute.
    "Ai, Keeper of the Peak": {
        "normal": ["Voice of the Mountain", "Free the water", "Fury of the Mountain", "Sorrowful Spellcaster"],
        "gj_normal": ["First Boss", "Second Boss", "Final Boss"]},
    "Kanaxai, Scythe of House Aurkus": {"normal": ["Kanaxai"], "prelim": ["Spelunking"],
                                        "gj_normal": ["Kanaxai"], "gj_prelim": ["Jumping Puzzle"]},
    "Eparch": {"normal": ["Eparch"], "prelim": ["Astral Purifier", "Cerus"],
               "gj_normal": ["Eparch"], "gj_prelim": ["Purifying"]},
}
# Strikes (« combats de raid » dans le jeu depuis février 2026) : un combat par mission. La clé est le nom du dossier
# dans fiches/strikes/<extension>/ : (page du wiki, dossier de l'extension, guide GuildJen, catégorie de succès de l'API).
STRIKES = {
    "col-des-cimefroides": ("Shiverpeaks Pass", "epopee-du-givre", "shiverpeaks-pass-raid-guide", "Prologue: Bound by Blood"),
    "voix-et-griffe-des-dechus": ("Voice of the Fallen and Claw of the Fallen", "epopee-du-givre",
                                  "voice-of-the-fallen-and-claw-of-the-fallen-raid-guide", "Shadow in the Ice"),
    "fraenir-de-jormag": ("Fraenir of Jormag", "epopee-du-givre", "fraenir-of-jormag-raid-guide", "Whisper in the Dark"),
    "desosseur": ("Boneskinner", "epopee-du-givre", "boneskinner-raid-guide", "Whisper in the Dark"),
    "murmure-de-jormag": ("Whisper of Jormag", "epopee-du-givre", "whisper-of-jormag-raid-guide", "Shadow in the Ice"),
    # GuildJen n'a pas de guide de ce combat : son article sur les succès de l'épisode en tient lieu.
    "forge-de-l-acier": ("Forging Steel", "epopee-du-givre", "visions-of-the-past-steel-and-fire-achievements-guide",
                         "Visions of the Past: Steel and Fire"),
    "guerre-froide": ("Cold War", "epopee-du-givre", "cold-war-raid-guide", "No Quarter"),
    "cachette-des-etherlames": ("Aetherblade Hideout", "end-of-dragons", "aetherblade-hideout-raid-guide", "End of Dragons"),
    "decharge-de-xunlai-jade": ("Xunlai Jade Junkyard", "end-of-dragons", "xunlai-jade-junkyard-raid-guide", "End of Dragons"),
    "belvedere-de-kaineng": ("Kaineng Overlook", "end-of-dragons", "kaineng-overlook-raid-guide", "End of Dragons"),
    "temple-des-moissons": ("Harvest Temple", "end-of-dragons", "harvest-temple-raid-guide", "End of Dragons"),
    "observatoire-cosmique": ("Cosmic Observatory", "secrets-of-the-obscure", "cosmic-observatory-raid-guide",
                              "Secrets of the Obscure"),
    "temple-de-febe": ("Temple of Febe", "secrets-of-the-obscure", "temple-of-febe-raid-guide",
                       "Secrets of the Obscure"),
    "clairiere-du-gardien": ("Guardian's Glade", "visions-of-eternity", "guardians-glade-raid-guide", "Guardian's Glade"),
    # Pas de guide de raid sur GuildJen au 27 décembre 2026 : article sur les succès de l'épisode.
    "coeur-de-l-eternite": ("Nexus of Eternity", "visions-of-eternity", "code-of-creation-story-achievements-guide",
                            "The Nexus of Eternity"),
    # Jeu de base, mais ses succès sont rangés avec ceux d'End of Dragons.
    "cour-du-vieux-lion": ("Old Lion's Court", "jeu-de-base", "old-lions-court-raid-guide", "End of Dragons"),
    # Combat d'Hivernel sans guide de raid sur GuildJen : son article sur les succès du festival.
    "repaire-secret-des-bonshommes-de-neige": ("Secret Lair of the Snowmen", "jeu-de-base",
                                               "wintersday-festival-achievements-guide",
                                               "The Wondrous Workshop of Toymaker Tixx"),
}
AILES.update({cle: s[0] for cle, s in STRIKES.items()})
GUIDES.update({cle: s[2] for cle, s in STRIKES.items()})
BOSS += [
    ("col-des-cimefroides", "Legendary Icebrood Construct", ["Legendary Icebrood Construct"], "Legendary Icebrood Construct",
     "Jumping puzzle", ["Col des Cimefroides", "Shiverpeaks Pass", "Sentinelle couvegivre", "Icebrood Construct"]),
    ("voix-et-griffe-des-dechus", "Voice of the Fallen and Claw of the Fallen",
     ["Voice of the Fallen", "Claw of the Fallen", "The Voice and the Claw"], "Claw of the Fallen and Voice of the Fallen",
     None, ["Voix et Griffe des déchus", "Voix des déchus", "Griffe des déchus", "Voice and Claw"]),
    ("fraenir-de-jormag", "Fraenir of Jormag",
     ["Fraenir of Jormag (NPC)", "Icebrood Construct (Sanctum Arena)"], "Fraenir of Jormag",
     None, ["Fraenir de Jormag", "Fraenir"]),
    ("desosseur", "Boneskinner", ["Boneskinner (legendary)"], "Boneskinner", None, ["Désosseur"]),
    ("murmure-de-jormag", "Whisper of Jormag", ["Whisper of Jormag (NPC)"], "Whisper of Jormag", None,
     ["Murmure de Jormag"]),
    ("forge-de-l-acier", "Ancient Forgeman", ["Ancient Forgeman"], "Ancient Forgeman", "Trip Preparations",
     ["Forge de l'acier", "Forging Steel", "Forgeron ancestral"]),
    ("guerre-froide", "Varinia Stormsounder", ["Varinia Stormsounder"], "Varinia Stormsounder", "Wave defense",
     ["Guerre froide", "Cold War", "Ministre du moral", "Minister of Morale"]),
    ("cachette-des-etherlames", "Captain Mai Trin", ["Captain Mai Trin", "Echo of Scarlet Briar", "Scarlet Phantom (elite)"],
     "Captain Mai Trin", None, ["Cachette des Étherlames", "Aetherblade Hideout", "Mai Trin", "Écho de Scarlet Briar"]),
    ("decharge-de-xunlai-jade", "Ankka", ["Ankka"], "Ankka", None,
     ["Décharge de Xunlai Jade", "Xunlai Jade Junkyard"]),
    ("belvedere-de-kaineng", "Minister Li",
     ["Minister Li", "The Enforcer", "The Mindblade", "The Ritualist", "The Mech Rider", "The Sniper"], "Minister Li", None,
     ["Belvédère de Kaineng", "Kaineng Overlook", "Ministre Li"]),
    ("temple-des-moissons", "The Dragonvoid", ["The Dragonvoid", "Void Amalgamate"], "Walkthrough", None,
     ["Temple des moissons", "Harvest Temple", "Dragonvoid"]),
    ("observatoire-cosmique", "Dagda", ["Dagda"], "Dagda", None, ["Observatoire cosmique", "Cosmic Observatory"]),
    ("temple-de-febe", "Cerus", ["Cerus"], "Walkthrough", None, ["Temple de Febe", "Temple of Febe", "Cérus"]),
    ("clairiere-du-gardien", "Kela, Seneschal of Waves", ["Kela, Seneschal of Waves"], "Walkthrough", None,
     ["Clairière du Gardien", "Guardian's Glade", "Kela"]),
    ("coeur-de-l-eternite", "Vloxx", ["Director Vloxx"], "Walkthrough", None,
     ["Cœur de l'éternité", "Nexus of Eternity"]),
    ("cour-du-vieux-lion", "Watchknight Triumvirate",
     ["Prototype Vermilion", "Prototype Arsenite", "Prototype Indigo"], "Walkthrough", None,
     ["Cour du vieux Lion", "Old Lion's Court"]),
    ("repaire-secret-des-bonshommes-de-neige", "Freezie", ["Freezie", "Freezie's Frozen Heart"], "Walkthrough", "Escort",
     ["Repaire secret des Bonshommes de neige", "Secret Lair of the Snowmen", "Frisquet"]),
]
# Pages partagées avec d'autres contenus : ces variantes ne sont pas du raid.
HORS_RAID = re.compile(r"story|fractal|convergence|world boss|open world|meta event", re.I)
CHAMPS = {"health": "PV", "enrage timer": "Enrage", "enrage effect": "Effet de l'enrage",
          "fixation mechanic": "Fixation (tank)", "masteries": "Maîtrises"}


class Erreur(Exception):
    pass


def groupe(cle):
    """Dossier du groupe de boss : « aile3 » pour un raid, « cauchemars » pour une fractale, l'extension pour un strike."""
    if cle in STRIKES:
        return STRIKES[cle][1]
    return f"aile{cle}" if isinstance(cle, int) else cle


def famille(cle):
    return "raids" if isinstance(cle, int) else "strikes" if cle in STRIKES else "fractales"


def nom_extrait(boss):
    if boss[0] in STRIKES:
        return f"strike-{boss[0]}"
    prefixe = groupe(boss[0]) if isinstance(boss[0], int) else f"fractale-{boss[0]}"
    return f"{prefixe}-{cle(boss[1]).replace(' ', '-')}"


# ---------------------------------------------------------------- API du wiki

def telecharger(url, corps=None):
    site = urllib.parse.urlsplit(url).netloc
    for essai in range(3):
        try:
            req = urllib.request.Request(url, corps, {"User-Agent": AGENT})
            with urllib.request.urlopen(req, timeout=60) as rep:
                return json.load(rep)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or essai == 2:
                raise Erreur(f"{site} répond HTTP {e.code}") from e
        except (urllib.error.URLError, TimeoutError) as e:
            if essai == 2 or "403" in str(e):
                raise Erreur(f"{site} inaccessible : {e}") from e
        except ValueError as e:
            raise Erreur(f"{site} : réponse illisible") from e
        time.sleep(2 * (essai + 1))


def api(**params):
    params.update(format="json", formatversion=2)
    donnees = telecharger(API, urllib.parse.urlencode(params).encode())
    if "error" in donnees:
        raise Erreur(f"erreur de l'API : {donnees['error'].get('info')}")
    return donnees


def lire_pages(titres):
    """{titre demandé: {titre, texte, rev, date}} ; les pages absentes sont omises."""
    trouvees = {}
    titres = list(dict.fromkeys(titres))
    for i in range(0, len(titres), 50):
        lot = titres[i:i + 50]
        q = api(action="query", prop="revisions", rvprop="content|ids|timestamp",
                rvslots="main", redirects=1, titles="|".join(lot))["query"]
        pages = {p["title"]: p for p in q["pages"] if p.get("revisions")}
        suite = {r["from"]: r["to"] for r in q.get("normalized", []) + q.get("redirects", [])}
        for t in lot:
            cible = t
            for _ in range(4):
                cible = suite.get(cible, cible)
            if cible in pages:
                r = pages[cible]["revisions"][0]
                trouvees[t] = {"titre": cible, "texte": r["slots"]["main"]["content"],
                               "rev": r["revid"], "date": r["timestamp"][:10]}
    return trouvees


def nom_francais(titre):
    p = api(action="query", prop="langlinks", lllang="fr", titles=titre)["query"]["pages"][0]
    return p["langlinks"][0]["title"] if p.get("langlinks") else None


def fichiers_existants(noms):
    ok = set()
    noms = list(dict.fromkeys(noms))
    for i in range(0, len(noms), 50):
        lot = noms[i:i + 50]
        q = api(action="query", prop="imageinfo", iiprop="url",
                titles="|".join("File:" + n for n in lot))["query"]
        vus = {p["title"][5:] for p in q["pages"] if p.get("imageinfo")}
        norm = {r["from"][5:]: r["to"][5:] for r in q.get("normalized", [])}
        ok |= {n for n in lot if norm.get(n, n) in vus}
    return ok


def developper(blocs):
    """Remplace les modèles ({{skill description|...}}) par leur texte, en un appel."""
    if not blocs:
        return []
    res = api(action="expandtemplates", prop="wikitext", title="Raid", text=SEP.join(blocs))
    sortie = res["expandtemplates"]["wikitext"].split("@@BLOC@@")
    if len(sortie) != len(blocs):
        raise Erreur("développement des modèles incohérent")
    return sortie


# ------------------------------------------------------------ lecture du wikitexte

def sans_bruit(t):
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<ref[^>]*/>", "", t)
    return re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)


def titre_nu(t):
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    return re.sub(r"<[^>]+>|'{2,}", "", t).strip(" :")


def decouper(t):
    """[(niveau, titre, corps)] ; le corps s'arrête au titre suivant."""
    morceaux = re.split(r"(?m)^(={2,6})[ \t]*(.+?)[ \t]*\1[ \t]*$", t)
    res = [(1, "", morceaux[0])]
    for i in range(1, len(morceaux), 3):
        res.append((len(morceaux[i]), titre_nu(morceaux[i + 1]), morceaux[i + 2]))
    return res


def branche(secs, test, niveau=None):
    """Section dont le titre satisfait test, suivie de ses sous-sections."""
    for i, (n, titre, _) in enumerate(secs):
        if test(titre) and (niveau is None or n == niveau):
            fin = i + 1
            while fin < len(secs) and secs[fin][0] > n:
                fin += 1
            return secs[i:fin]
    return []


def infobox(t):
    """Champs du premier modèle « ... infobox »."""
    m = re.search(r"\{\{[^{}|]*infobox", t, re.I)
    if not m:
        return {}
    champs, courant, prof = [], "", 1
    i = m.end()
    while i < len(t):
        deux = t[i:i + 2]
        if deux in ("{{", "[["):
            prof += 1
        elif deux in ("}}", "]]"):
            prof -= 1
            if prof == 0:
                break
        elif t[i] == "|" and prof == 1:
            champs.append(courant)
            courant = ""
            i += 1
            continue
        else:
            courant += t[i]
            i += 1
            continue
        courant += deux
        i += 2
    champs.append(courant)
    return {c.split("=", 1)[0].strip().lower(): c.split("=", 1)[1].strip() for c in champs if "=" in c}


def commence(debuts):
    """Test de titre : commence par l'un des débuts donnés, sans tenir compte de la casse ni de l'article."""
    debuts = [cle(d) for d in debuts]
    return lambda titre: any(cle(titre).startswith(d) for d in debuts)


def branches(secs, debuts):
    """Sections dont le titre commence par l'un des débuts, dans l'ordre donné ; sans doublon."""
    res = []
    for d in debuts:
        res += [s for s in branche(secs, commence([d])) if s not in res]
    return res


def sans_images(t):
    """(texte sans [[File:...]], [(fichier, légende)])."""
    images, res, i = [], "", 0
    for m in re.finditer(r"\[\[(?:File|Image):", t, re.I):
        if m.start() < i:
            continue
        prof, j = 0, m.start()
        while j < len(t):
            if t[j:j + 2] == "[[":
                prof, j = prof + 1, j + 2
            elif t[j:j + 2] == "]]":
                prof, j = prof - 1, j + 2
                if prof == 0:
                    break
            else:
                j += 1
        parts = re.split(r"\|(?![^\[]*\]\])(?![^{]*\}\})", t[m.end():j - 2])
        options = r"\s*(thumb|right|left|center|none|frame(less)?|border|\d*x?\d+px|(link|alt)=.*)?\s*"
        legende = parts[-1] if len(parts) > 1 and not re.fullmatch(options, parts[-1]) else ""
        images.append((parts[0].strip(), legende.strip()))
        res += t[i:m.start()]
        i = j
    return res + t[i:], images


def galerie(t):
    res = []
    for bloc in re.findall(r"<gallery[^>]*>(.*?)</gallery>", t, re.S):
        for ligne in bloc.strip().splitlines():
            nom, _, leg = ligne.partition("|")
            if nom.strip():
                res.append((re.sub(r"^(File|Image):", "", nom.strip()), leg.strip()))
    return res


# ---------------------------------------------------------------- rendu Markdown

def tableau(m):
    lignes = []
    for rang in re.split(r"(?m)^\|-.*$", m.group(0)[2:]):
        cellules = []
        for l in rang.splitlines()[0 if lignes else 1:]:
            l = l.strip()
            if l[:1] not in "|!" or l[:2] in ("|}", "|+") or not l:
                if cellules and l and l[:2] != "|}":
                    cellules[-1] += " ; " * bool(cellules[-1]) + re.sub(r"^[*#:]+\s*", "", l)
                continue
            for c in re.split(r"\|\||!!", l[1:]):
                c = re.sub(r'^\s*(?:[\w-]+\s*=\s*(?:"[^"]*"|[\w%]+)\s*)+\|', "", c)
                cellules.append(c.strip())
        if cellules:
            lignes.append(cellules)
    if not lignes:
        return ""
    largeur = max(map(len, lignes))
    lignes = [l + [""] * (largeur - len(l)) for l in lignes]
    lignes.insert(1, ["---"] * largeur)
    return "\n" + "\n".join("| " + " | ".join(l) + " |" for l in lignes) + "\n"


def markdown(t):
    t = sans_images(sans_bruit(t))[0]
    t = re.sub(r"<gallery.*?</gallery>", "", t, flags=re.S)
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", t, flags=re.S)
    t = re.sub(r"\{\|.*?^\|\}", tableau, t, flags=re.S | re.M)
    t = re.sub(r"\[\[(?:Category|[a-z]{2}):[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[([^\]|]*)\|\s*\]\]", r"\1", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[https?://\S+ ([^\]]+)\]", r"\1", t)
    t = re.sub(r"<br\s*/?>", " ; ", t)
    t = html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", "", t))
    t = re.sub(r"[\u00a0\u2009\u200a]", " ", t)
    t = re.sub(r"@@F(.*?)F@@", lambda m: re.sub(r"\s*\n[*:\s]*", ", ", m.group(1).strip("*: \n")), t, flags=re.S)
    # Gras et italique passent par des caractères réservés, pour ne pas les
    # confondre avec les « * » des listes du wiki.
    t = re.sub(r"'''''(.+?)'''''", "\x01\\1\x01", t)
    t = re.sub(r"'''(.+?)'''", "\x01\\1\x01", t)
    t = re.sub(r"''(.+?)''", "\x02\\1\x02", t)
    t = re.sub(r"'{2,}|\x01\x01", "", t)
    t = t.replace("( ", "(")
    res = []
    for l in t.splitlines():
        l = re.sub(r"[ \t]+", " ", l).strip()
        if m := re.match(r"^([*#:]+)\s*(.*)", l):
            p, reste = m.groups()
            l = "  " * (len(p) - 1) + ("1. " if p[-1] == "#" else "- ") + reste if reste else ""
        elif l.startswith(";"):
            l = "\n\x01" + l[1:].replace("\x01", "").strip(" :") + "\x01\n"
        res.append(l.rstrip(" ;") if l.strip() else "")
    t = "\n".join(res).replace("\x01", "**").replace("\x02", "*")
    if "{{" not in t:
        t = t.replace("}}", "")  # fermeture orpheline laissée par la page source
    t = re.sub(r"\*?No skill description found\.\*?", "(description absente du wiki)", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


# ----------------------------------------------------------------- guildjen.com

class Guide(HTMLParser):
    """Article -> [(niveau, titre, texte Markdown)] et liste des images."""

    def __init__(self, titres="h[2-5]"):
        super().__init__(convert_charrefs=True)
        self.motif = titres  # les guides de fractales séparent mode normal et mode défi par des « h1 »
        self.secs, self.titre, self.texte = [[1, "", ""]], None, ""
        self.listes, self.muet, self.images, self.ids, self.serie = [], 0, {}, set(), []

    def _ecrire(self, t):
        if self.titre is not None:
            self.titre += t
        else:
            self.secs[-1][2] += t

    def _images(self):
        if self.serie:
            self.secs[-1][2] += "\n\n(images : " + ", ".join(self.serie) + ")\n\n"
            self.serie = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "figcaption"):
            self.muet += 1
        if self.muet:
            return
        if tag == "img":
            url = a.get("data-url") or re.sub(r"\?.*", "", a.get("src") or "")
            url = re.sub(r"^https://i\d\.wp\.com/", "https://", url)
            if url.startswith("http"):
                nom = url.rsplit("/", 1)[-1]
                self.images[nom] = url
                if nom not in self.serie:
                    self.serie.append(nom)
            return
        if tag in ("p", "ul", "ol", "li") or re.fullmatch(self.motif, tag):
            self._images()
        if re.fullmatch(self.motif, tag):
            self.titre = ""
        elif tag in ("ul", "ol"):
            self.listes.append(tag)
        elif tag == "li":
            self._ecrire("\n" + "  " * (len(self.listes) - 1) + ("1. " if self.listes[-1:] == ["ol"] else "- "))
        elif tag == "p" and not self.listes:
            self._ecrire("\n\n")
        elif tag == "br":
            self._ecrire(" ")
        elif tag in ("strong", "b"):
            self._ecrire("\x01")
        elif tag in ("em", "i"):
            self._ecrire("\x02")
        if a.get("data-gw2-embed") and a.get("data-gw2-id", "").isdigit():
            cle_jeu = (a["data-gw2-embed"], int(a["data-gw2-id"]))
            self.ids.add(cle_jeu)
            self._ecrire(" @@%s:%d@@ " % cle_jeu)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "figcaption"):
            self.muet = max(0, self.muet - 1)
        elif self.muet:
            return
        elif re.fullmatch(self.motif, tag) and self.titre is not None:
            titre = re.sub(r"[\x01\x02]", "", self.titre).strip()
            self.titre = None
            self.secs.append([int(tag[1]), titre, ""])
        elif tag in ("ul", "ol") and self.listes:
            self.listes.pop()
            if not self.listes:
                self._ecrire("\n\n")
        elif tag in ("strong", "b"):
            self._ecrire("\x01")
        elif tag in ("em", "i"):
            self._ecrire("\x02")

    def handle_data(self, t):
        if not self.muet:
            self._ecrire(re.sub(r"\s+", " ", t))


def noms_du_jeu(ids):
    """Noms des skills, traits et objets cités par identifiant, demandés au wiki."""
    noms = {}
    for genre, contexte in (("skills", "Skill"), ("traits", "Trait"), ("items", "Item")):
        lot = sorted(i for g, i in ids if g == genre)
        for k in range(0, len(lot), 10):
            requete = ("[[Has game id::" + "||".join(map(str, lot[k:k + 10])) + f"]][[Has context::{contexte}]]"
                       "|?Has canonical name|?Has game id|limit=200")
            res = api(action="ask", query=requete)["query"]["results"]
            for page in (res.values() if isinstance(res, dict) else res):
                p = page["printouts"]
                for i in p["Has game id"]:
                    if p["Has canonical name"]:
                        noms.setdefault((genre, i), p["Has canonical name"][0])
    return noms


def finir_guide(t, noms):
    def nom(m):
        c = (m.group(1), int(m.group(2)))
        return "[" + noms.get(c, f"{c[0]} n° {c[1]}") + "]"
    t = re.sub(r"@@(\w+):(\d+)@@", nom, t.replace("\u00a0", " "))
    # espaces à l'intérieur du gras, gras vide ou collé
    for c, md in (("\x01", "**"), ("\x02", "*")):
        t = re.sub(f"{c}([^{c}\n]*){c}", lambda m: re.sub(r"^(\s*)(.*?)(\s*)$", rf"\1{c}\2{c}\3", m.group(1))
                   if m.group(1).strip() else m.group(1), t)
        t = t.replace(c + c, "").replace(c, md)
    t = re.sub(r"(?<=\S)[ \t]{2,}", " ", t)
    t = re.sub(r"[ \t]+$", "", t, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def choisir_fractale(secs, nom, avec_prelim, alertes):
    """Sections du guide GuildJen d'une fractale : préliminaires, mode normal, puis mode défi."""
    plan = PLAN_FRACTALE[nom]
    defi = branche(secs, lambda x: x.lower().startswith("challenge mode"), 1)
    normal = [s for s in secs if s not in defi]
    parties = [("Mode normal", branches(normal, plan["gj_normal"]))]
    if avec_prelim and plan.get("gj_prelim"):
        parties.insert(0, ("Avant le boss", branches(normal, plan["gj_prelim"])))
    if defi and plan.get("gj_defi"):
        choisis = branches(defi[1:], plan["gj_defi"])
        defi = [defi[0]] + choisis if choisis else []
    parties.append(("Mode défi", defi))
    res = []
    for titre, choix in parties:
        if not choix:
            alertes.append(f"guildjen.com : partie « {titre} » introuvable pour {nom}")
            continue
        haut = min(n for n, _, _ in choix)
        res += [(2, titre, "")] + [(min(5, n - haut + 3), t, c) for n, t, c in choix]
    if not res:
        raise Erreur(f"rencontre « {nom} » introuvable dans le guide")
    return res


def lire_guide(aile, nom, avec_prelim, alertes):
    """(Markdown, images, source) du guide GuildJen, ou None s'il est indisponible."""
    slug = GUIDES[aile]
    try:
        articles = telecharger(f"{GUILDJEN}?slug={slug}&_fields=link,modified,title,content")
        if not articles:
            raise Erreur(f"guide « {slug} » introuvable")
        article = articles[0]
        g = Guide() if isinstance(aile, int) else Guide("h[1-5]")
        g.feed(article["content"]["rendered"])
        g.close()
        g._images()
        if aile in FRACTALES:
            secs = choisir_fractale(g.secs, nom, avec_prelim, alertes)
        elif aile in STRIKES:  # l'article entier porte sur ce seul combat
            secs = g.secs
        else:
            titre = GUIDE_TITRES.get(nom, nom).lower()
            choix = [branche(g.secs, lambda x: x.lower().startswith(titre), 2)]
            if not choix[0]:
                raise Erreur(f"rencontre « {nom} » introuvable dans {article['link']}")
            if avec_prelim and nom in GUIDE_PRELIM:
                choix.insert(0, branche(g.secs, lambda x: x.lower().startswith(GUIDE_PRELIM[nom].lower()), 2))
            secs = [s for c in choix for s in c]
        texte = "\n\n".join(f"{'#' * (n + 1)} {t}\n\n{c}" for n, t, c in secs)
        noms = noms_du_jeu({(a, int(b)) for a, b in re.findall(r"@@(\w+):(\d+)@@", texte)})
    except (Erreur, KeyError, TypeError) as e:
        alertes.append(f"guildjen.com non utilisé : {e}")
        return None
    texte = finir_guide(texte, noms)
    if inconnus := re.findall(r"\[\w+ n° \d+\]", texte):
        alertes.append("guildjen.com : noms non retrouvés pour " + ", ".join(dict.fromkeys(inconnus)))
    cites = {n.strip() for l in re.findall(r"\(images : (.*?)\)\n", texte + "\n") for n in l.split(",")}
    images = {n: u for n, u in g.images.items() if n in cites}
    return {"texte": texte, "images": images, "lien": article["link"], "date": article["modified"][:10],
            "titre": html.unescape(article["title"]["rendered"]), "taille": len(article["content"]["rendered"].encode())}


# -------------------------------------------------------------------- extraction

def cle(s):
    s = unicodedata.normalize("NFD", s.lower().replace("’", "'"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"^(le|la|les|l|the) ", "", re.sub(r"[^a-z0-9]+", " ", s).strip())


def trouver(nom):
    n = cle(nom)
    tous = [(b, [cle(x) for x in [b[1]] + b[5]]) for b in BOSS]
    exact = [b for b, noms in tous if n in noms]
    if exact:
        return exact[0]
    partiel = [b for b, noms in tous if n and any(re.search(rf"\b{re.escape(n)}\b", x) for x in noms)]
    if len(partiel) == 1:
        return partiel[0]
    if partiel:
        raise Erreur(f"« {nom} » est ambigu : " + ", ".join(b[1] for b in partiel))
    raise Erreur(f"boss inconnu : « {nom} ». Voir --liste.")


def section_combat(texte, alertes, fractale=None):
    """Partie « Combat abilities », limitée aux variantes de raid ou, si elle est donnée, de la fractale."""
    t = re.sub(r"(?im)^\{\{collapsible section\|\s*(?:<h\d>)?(.*?)(?:</h\d>)?\s*\|(?:style=[^\n]*)?$",
               r"=== \1 ===", texte)
    if t != texte:
        t = re.sub(r"(?m)^(?:<br\s*/?>)?\}\}\s*$", "", t)
    secs = branche(decouper(t), lambda x: x.lower() == "combat abilities", 2)
    garde, saute = [], None
    if fractale:
        siennes = [i for i, (_, titre, _) in enumerate(secs) if fractale.lower() in titre.lower()]
        if siennes:  # page partagée avec d'autres contenus : ne garder que les variantes de cette fractale
            haut = min(secs[i][0] for i in siennes)
            gardees = [s for i in siennes for s in branche(secs[i:], lambda _: True)]
            alertes += [f"variante hors fractale ignorée : {s[1]}" for s in secs[1:] if s[0] == haut and s not in gardees]
            secs = secs[:1] + [s for s in secs[1:] if s in gardees]
    for n, titre, corps in secs:
        if saute and n > saute:
            continue
        saute = None
        if not fractale and HORS_RAID.search(titre) and "raid encounter" not in titre.lower():
            alertes.append(f"variante hors raid ignorée : {titre}")
            saute = n
            continue
        garde.append((n, titre, corps))
    # Le modèle « defiance » n'affiche que des images : on l'écrit en toutes lettres.
    return [(n, t, re.sub(r"\{\{defiance[^{}]*\}\}", "Defiance bar ", c, flags=re.I)) for n, t, c in garde]


LIEN_SKILL = re.compile(r"^\*+\s*'''\s*\[\[([^\]|#]+)")


def cibles_skills(secs):
    return [m.group(1).strip() for _, _, corps in secs
            for l in corps.splitlines() if (m := LIEN_SKILL.match(l))]


def enrichir(corps, skills, icones):
    """Ajoute sous chaque skill sa ligne technique (recharge, icône) et ses notes."""
    res, vus = [], set()
    for l in corps.splitlines():
        res.append(l)
        m = LIEN_SKILL.match(l)
        page = skills.get(m.group(1).strip()) if m else None
        if not page or page["titre"] in vus:
            continue
        vus.add(page["titre"])
        ib = page["ib"]
        puces = "*" * (len(re.match(r"\*+", l).group(0)) + 1)
        infos = [f"{lib} {ib[c]} s" for c, lib in (("activation", "incantation"), ("recharge", "recharge")) if ib.get(c)]
        if ib.get("facts"):
            infos.append("@@F" + re.sub(r"\}\}\s*\{\{", "}}\n{{", ib["facts"].strip()) + "F@@")
        icone = icone_de(page)
        if icone in icones and icone != GENERIQUE:
            infos.append(f"icône : {icone}")
        if infos:
            res.append(f"{puces} Données : " + " ; ".join(infos))
        for note in page["notes"]:
            res.append(puces[:-1] + note)
    return "\n".join(res)


def icone_de(page):
    return page["ib"].get("icon") or page["titre"] + ".png"


def preparer_skills(cibles):
    skills = lire_pages(cibles)
    for p in skills.values():
        texte = sans_bruit(p["texte"])
        p["ib"] = infobox(texte)
        notes = branche(decouper(texte), lambda x: x.lower() == "notes", 2)
        p["notes"] = [l for _, _, c in notes for l in c.splitlines() if l.startswith("*")]
    return {t: p for t, p in skills.items() if p["ib"]}


CHAMP = re.compile(r"(?m)^:+\s*'''(.+?)'''\s*:?[ \t]*(.*)$")


def champs_entete(corps):
    """Lignes « : '''Health''': ... » placées en tête de la section du boss."""
    res = []
    for m in CHAMP.finditer(corps):
        nom = titre_nu(m.group(1))
        lib = next((v for k, v in CHAMPS.items() if nom.lower().startswith(k)), None)
        if lib:
            precision = re.search(r"\(.*\)", nom)
            res.append((lib + (" " + precision.group(0) if precision else ""), m.group(2).lstrip(": ")))
    return res


def separer_defi(secs):
    """Sépare le mode défi, titré en « ==== » ou en « ; »."""
    normal, defi, dans = [], [], None
    for n, titre, corps in secs:
        if dans and n > dans:
            defi.append((n, titre, corps))
            continue
        dans = None
        if re.search(r"challenge\b.*\bmo[dt]e", titre, re.I):
            dans = n
            defi.append((n, titre, corps))
            continue
        blocs = re.split(r"(?m)^(?=;)", corps)
        cm = [b for b in blocs if re.match(r";.*challenge\b.*\bmo[dt]e", b, re.I)]
        normal.append((n, titre, "".join(b for b in blocs if b not in cm)))
        defi += [(n + 1, "Challenge Mode", b.split("\n", 1)[-1]) for b in cm]
    return normal, defi


def en_blocs(secs, base):
    """Sections -> wikitexte où les titres deviennent des marqueurs de niveau relatif."""
    if not secs:
        return ""
    haut = secs[0][0]
    out = []
    for i, (n, titre, corps) in enumerate(secs):
        if i:
            out.append(f"\n@@T{min(6, base + n - haut)}@@{titre}\n")
        out.append(corps)
    return "\n".join(out)


def fermer(texte_md):
    t = re.sub(r"(?m)^@@T(\d)@@(.*)$", lambda m: "\n" + "#" * int(m.group(1)) + " " + m.group(2) + "\n", texte_md)
    # titres sans contenu
    lignes = [l for l in re.sub(r"\n{3,}", "\n\n", t).strip().split("\n\n")]
    niveau = lambda l: len(re.match(r"#*", l).group(0))
    return "\n\n".join(l for i, l in enumerate(lignes)
                       if not (niveau(l) and "\n" not in l and
                               (i + 1 == len(lignes) or 0 < niveau(lignes[i + 1]) <= niveau(l))))


def parties_fractale(walk, nom, alertes):
    """(mode normal, mode défi, préliminaires) d'un boss dans le « Walkthrough » d'une fractale."""
    plan = PLAN_FRACTALE[nom]
    est_defi = lambda x: re.search(r"challenge\b.*\bmo[dt]e\b(?!.*achievements)", x, re.I)
    defi = branche(walk, est_defi)
    normal = [s for s in walk[1:] if s not in defi]
    if defi and plan.get("defi"):
        # L'introduction vaut pour toute la fractale : on la garde pour chaque boss.
        choisis = branches(defi[1:], plan["defi"])
        if not choisis:
            alertes.append(f"sous-section du mode défi introuvable pour {nom}")
        defi = defi[:1] + choisis
    elif not defi:
        alertes.append("section du mode défi introuvable sur la page de la fractale")
    prelim = branches(normal, plan.get("prelim", []))
    prelim += [s for s in branches(branche(walk, est_defi)[1:], plan.get("prelim", [])) if s not in prelim]
    # Un titre vide au-dessus : plusieurs parties de même rang gardent ainsi chacune leur titre.
    coiffer = lambda secs: [(min(n for n, _, _ in secs) - 1, "", "")] + secs if secs else []
    return coiffer(branches(normal, plan["normal"])), defi, coiffer(prelim)


def extraire(boss, sections):
    aile, nom, titres, titre_aile, titre_prelim, _ = boss
    alertes = []
    pages = lire_pages(titres + [AILES[aile]])
    for t in titres + [AILES[aile]]:
        if t not in pages:
            raise Erreur(f"page absente du wiki : {t}")
    source = sum(len(p["texte"].encode()) for p in pages.values())
    page_aile = pages[AILES[aile]]

    walk = branche(decouper(sans_bruit(page_aile["texte"])), lambda x: x == "Walkthrough", 2)
    fractale = AILES[aile].removesuffix(" Fractal") if aile in FRACTALES else None
    if fractale:
        guide, defi, prelim = parties_fractale(walk, nom, alertes)
        if not guide:
            alertes.append(f"mode normal de « {nom} » introuvable dans « {AILES[aile]} »")
    else:
        # « Walkthrough » : la page du strike ne décrit que ce combat, on en garde tout le déroulé.
        guide = (walk if titre_aile == "Walkthrough"
                 else branche(walk, lambda x: x.lower() == titre_aile.lower(), 3)
                 or branche(walk, lambda x: titre_aile.lower() in x.lower(), 3))
        if not guide:
            alertes.append(f"section « {titre_aile} » introuvable dans « {AILES[aile]} » : enrage et phases absents")
        guide, defi = separer_defi(guide)
        prelim = branche(walk, lambda x: x.lower().startswith(titre_prelim.lower()), 3) if titre_prelim else []
    images = []
    for _, _, corps in guide + (defi if fractale else []):
        images += sans_images(corps)[1]

    # Le bloc d'en-tête précède la première sous-section (ou se trouve dans l'une d'elles).
    # Les champs des sous-parties (PV des sbires, par phase) restent à leur place.
    entetes = [champs_entete(corps) for _, _, corps in guide]
    tete = next((i for i, e in enumerate(entetes) if any(l.startswith("Enrage") for l, _ in e)),
                next((i for i, e in enumerate(entetes) if e), None))
    champs = entetes[tete] if tete is not None else []
    if champs:
        n, t, c = guide[tete]
        if tete and len(titres) > 1:
            champs = [(f"{l} [{t}]", v) for l, v in champs]
        guide[tete] = (n, t, CHAMP.sub(lambda m: "" if champs_entete(m.group(0)) else m.group(0), c))
    for lib in ("PV", "Enrage"):
        if guide and not any(l.startswith(lib) and not l.startswith("Effet") for l, _ in champs):
            alertes.append(f"« {lib} » absent de l'en-tête du boss (page de l'aile) : le chercher dans le reste de l'extrait")

    combats, stats, defiance = [], [], []
    for t in titres:
        texte = sans_bruit(pages[t]["texte"])
        combat = section_combat(texte, alertes, fractale)
        if not combat:
            alertes.append(f"section « Combat abilities » absente de « {t} »")
        combats.append((t, combat))
        if any("Defiance bar" in c for _, _, c in combat):
            defiance.append(t)
        for _, titre, corps in branche(decouper(texte), lambda x: "encounter relevant enemies" in x.lower()):
            stats.append(corps)
        ib = infobox(texte)
        for c in ("image", "gallery1"):
            if ib.get(c):
                images.insert(0, (ib[c], f"portrait ou image d'infobox de {t}"))
        images += galerie(texte)
        if not ib.get("image"):
            # Sans champ « image », le wiki affiche par défaut « <page>.jpg ».
            defaut = pages[t]["titre"] + ".jpg"
            if fichiers_existants([defaut]):
                images.insert(0, (defaut, f"image d'infobox de {t}"))
    if not stats and aile in STRIKES:  # tableau placé sur la page du strike
        for _, _, corps in branche(decouper(sans_bruit(page_aile["texte"])), lambda x: "encounter relevant enemies" in x.lower()):
            stats.append(corps)
    if not stats:
        alertes.append("pas de tableau de PV sur la page du boss")

    skills, icones = {}, set()
    if "skills" in sections:
        cibles = [c for _, secs in combats for c in cibles_skills(secs)]
        skills = preparer_skills(cibles)
        sans_page = [c for c in dict.fromkeys(cibles) if c not in skills]
        if sans_page:
            alertes.append("skills sans page détaillée : " + ", ".join(sans_page))
        icones = fichiers_existants([icone_de(p) for p in skills.values()])

    blocs = {}
    if "fiche" in sections:
        blocs["fiche"] = "\n".join(f"* '''{l}''' : {v}" for l, v in dict.fromkeys(champs)) + "\n\n" + "\n\n".join(dict.fromkeys(stats))
        if fractale and not blocs["fiche"].strip():
            blocs["fiche"] = "Le wiki ne donne ni PV ni enrage pour ce boss."
    if "skills" in sections:
        parts = []
        for t, secs in combats:
            secs = [(n, ti, enrichir(re.sub(r"(?ms)^;\s*Stolen skills.*?(?=^;|\Z)", "", c), skills, icones)) for n, ti, c in secs]
            parts.append((f"\n@@T3@@{t}\n" if len(titres) > 1 else "") + en_blocs(secs, 2 + (len(titres) > 1)))
        blocs["skills"] = "\n".join(parts)
    if "phases" in sections:
        blocs["phases"] = en_blocs(guide, 2)
    if "defi" in sections and defi:
        blocs["defi"] = "\n".join(c if i == 0 else f"\n@@T3@@{t}\n{c}" for i, (_, t, c) in enumerate(defi))
    if "prelim" in sections:
        if prelim:
            blocs["prelim"] = en_blocs(prelim, 2)
            for _, _, corps in prelim:
                images += sans_images(corps)[1]
        elif titre_prelim:
            alertes.append(f"préliminaires « {titre_prelim} » introuvables")
        else:
            alertes.append("aucun préliminaire connu pour ce boss")
    if "images" in sections:
        blocs["images"] = "\n".join(f"* {n}" + (f" : {l}" if l else "") for n, l in {n.replace("_", " "): l for n, l in reversed(images)}.items())

    rendu = dict(zip(blocs, (fermer(markdown(b)) for b in developper(list(blocs.values())))))
    restes = [k for k, v in rendu.items() if re.search(r"\{\{|\}\}|\[\[|\]\]|\{\||@@|<[a-z]", v)]
    if restes:
        alertes.append("balisage wiki résiduel dans : " + ", ".join(restes))
    for k, v in rendu.items():
        if not v:
            alertes.append(f"section vide : {k}")

    guide_gj = lire_guide(aile, nom, "prelim" in sections, alertes) if "guildjen" in sections else None
    if guide_gj:
        source += guide_gj["taille"]
        rendu["guildjen"] = guide_gj["texte"]
        if "images" in sections and guide_gj["images"]:
            rendu["images_gj"] = ("Captures © GuildJen, tous droits réservés : à citer et à ne pas republier sans accord.\n\n"
                                  + "\n".join(f"- {u}" for u in guide_gj["images"].values()))

    francais = [nom_francais(pages[t]["titre"]) for t in titres]
    lien = lambda t: "https://wiki.guildwars2.com/wiki/" + urllib.parse.quote(t.replace(" ", "_"), safe="/:(),'")
    out = [f"# {nom}", "",
           "Extrait automatique du wiki anglais" + (" et de guildjen.com" if guide_gj else "")
           + ", texte d'origine non traduit. "
           "Un skill sans icône indiquée n'a que l'icône générique « " + GENERIQUE + " ».", "",
           "- Nom français : " + ", ".join(f or f"{t} (pas de lien vers le wiki français)" for t, f in zip(titres, francais)),
           f"- Fractale : {AILES[aile]}, mode défi au niveau {FRACTALES[aile][1]}" if fractale
           else f"- Strike : {AILES[aile]}" if aile in STRIKES else f"- Aile {aile} : {AILES[aile]}"]
    if defiance:
        out.append("- Barre de défi : signalée par le wiki pour " + ", ".join(defiance))
    out.append("- Mode défi : " + ("section dédiée sur le wiki" if defi else "pas de section dédiée sur le wiki"))
    noms = {"fiche": "PV et enrage", "skills": "Skills et effets", "phases": "Déroulé et phases",
            "defi": "Mode défi", "prelim": "Préliminaires", "images": "Images disponibles sur le wiki",
            "guildjen": "Guide GuildJen", "images_gj": "Images de GuildJen"}
    if fractale:
        if rendu.get("phases"):
            rendu["phases"] = "Mode normal, dont le mode défi reprend les bases.\n\n" + rendu["phases"]
    for k in (*SECTIONS, "images_gj"):
        if rendu.get(k):
            out += ["", f"## {noms[k]}", "", rendu[k]]
    out += ["", "## Sources", ""]
    out += [f"- [{p['titre']}]({lien(p['titre'])}), révision {p['rev']} du {p['date']}" for p in pages.values()]
    if guide_gj:
        out.append(f"- [{guide_gj['titre']}]({guide_gj['lien']}), GuildJen, mis à jour le {guide_gj['date']}")
    out.append(f"- Extraction du {date.today().isoformat()}")
    if alertes:
        out += ["", "## Alertes de l'extracteur", ""] + [f"- {a}" for a in dict.fromkeys(alertes)]
    return "\n".join(out) + "\n", source, list(dict.fromkeys(alertes)), champs


def main():
    p = argparse.ArgumentParser(description="Extrait du wiki GW2 et de guildjen.com l'essentiel d'un boss de raid, de strike ou de fractale CM.")
    p.add_argument("boss", nargs="?", help="nom français ou anglais, même partiel")
    p.add_argument("--liste", action="store_true", help="affiche les boss connus")
    p.add_argument("--tous", action="store_true", help="extrait tous les boss : raids, strikes et fractales")
    p.add_argument("--sections", default=",".join(DEFAUT),
                   help="parmi : " + ",".join(SECTIONS) + " (défaut : tout sauf prelim)")
    p.add_argument("--sortie", type=Path, default=SORTIE, help="dossier de sortie")
    a = p.parse_args()
    if a.liste:
        for b in BOSS:
            lieu = (f"Aile {b[0]}" if isinstance(b[0], int) else f"Strike {AILES[b[0]]}" if b[0] in STRIKES
                    else f"{AILES[b[0]]} (niveau {FRACTALES[b[0]][1]})")
            print(f"{lieu}  {b[1]}" + (f"  ({', '.join(b[5])})" if b[5] else ""))
        return 0
    if not a.boss and not a.tous:
        p.error("donner un boss, --liste ou --tous")
    sections = [s.strip() for s in a.sections.split(",") if s.strip()]
    if inconnues := set(sections) - set(SECTIONS):
        p.error("sections inconnues : " + ", ".join(sorted(inconnues)))
    code = 0
    try:
        choix = BOSS if a.tous else [trouver(a.boss)]
    except Erreur as e:
        print(f"ERREUR : {e}", file=sys.stderr)
        return 1
    a.sortie.mkdir(parents=True, exist_ok=True)
    for b in choix:
        try:
            texte, source, alertes, _ = extraire(b, sections)
        except Erreur as e:
            print(f"ERREUR {b[1]} : {e}", file=sys.stderr)
            code = 1
            continue
        nom = nom_extrait(b)
        if set(sections) != set(DEFAUT):
            nom += "-" + "-".join(s for s in SECTIONS if s in sections)
        f = a.sortie / f"{nom}.md"
        f.write_text(texte, encoding="utf-8")
        taille = len(texte.encode())
        print(f"{f} : {taille / 1024:.1f} Ko (pages source : {source / 1024:.1f} Ko)")
        for al in alertes:
            print(f"  ! {al}")
    return code


if __name__ == "__main__":
    sys.exit(main())
