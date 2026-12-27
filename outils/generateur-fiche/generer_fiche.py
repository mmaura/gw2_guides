#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Crée le dossier d'un boss de raid ou de fractale CM : fiche préremplie, page de statut et premières images.

    python3 outils/generateur-fiche/generer_fiche.py "Gorseval"
    python3 outils/generateur-fiche/generer_fiche.py MAMA
    python3 outils/generateur-fiche/generer_fiche.py "Gorseval" --essai
    python3 outils/generateur-fiche/generer_fiche.py "Gorseval" --extrait <fichier> --sans-images

Ne remplit que ce qu'une source donne ; le reste porte une marque [À RÉDIGER], [À VÉRIFIER] ou [À FOURNIR].
Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

OUTILS = Path(__file__).resolve().parents[1]
RACINE = OUTILS.parent
sys.dont_write_bytecode = True
for _outil in ("extracteur-wiki", "recuperateur-icones", "glossaire"):
    sys.path.insert(0, str(OUTILS / _outil))
import extraire_boss as extracteur  # noqa: E402  (outil 1)
import glossaire  # noqa: E402  (outil 3)
import recuperer_icones as icones  # noqa: E402  (outil 2)

FICHES = RACINE / "fiches"
GENERIQUE = "skills/monster-skill.png"
SANS_INTERET = "Skill.png"  # autre icône commune du wiki, fréquente sur les pages de fractales
LARGEUR = 480  # largeur maximale des portraits et captures pris sur le wiki
MOIS = ("janvier février mars avril mai juin juillet août septembre octobre novembre décembre").split()
# Texte qui désigne la rencontre dans les succès, quand ce n'est pas son nom.
INDICES = {"Bandit Trio": ["prison camp"], "Matthias Gabrel": ["Matthias"],
           "Twin Largos": ["largos"], "Dhuum": ["Voice in the Void"],
           "Siax the Corrupted": ["Siax"], "Ensolyss of the Endless Torment": ["Ensolyss"],
           "Skorvald the Shattered": ["Skorvald"], "Arkk": ["the mastermind"],
           "Legendary Whispering Shadow": ["whispering shadow", "final boss"],
           "The Eternal Tyrant": ["final boss"], "Ai, Keeper of the Peak": ["final boss"],
           "Kanaxai, Scythe of House Aurkus": ["Kanaxai", "final boss"], "Eparch": ["final boss"],
           "Legendary Icebrood Construct": ["Shiverpeaks Pass"],
           "Voice of the Fallen and Claw of the Fallen": ["Fallen", "Raven Sanctum", "Kodan"],
           "Fraenir of Jormag": ["Fraenir", "Raven Sanctum", "Legendary High Shaman"],
           "Boneskinner": ["Boneskinner", "Raven Sanctum"],
           "Whisper of Jormag": ["Whisper of Jormag"],
           "Ancient Forgeman": ["Ancient Forgeman", "Forging Steel", "strike mission"],
           "Varinia Stormsounder": ["Cold War", "Minister of Morale"],
           "Captain Mai Trin": ["Aetherblade Hideout", "defeat the Echo", "ferrous bomb"],
           "Ankka": ["Xunlai Jade Junkyard", "defeat Ankka"],
           "Minister Li": ["Kaineng Overlook", "defeat Minister Li"],
           "The Dragonvoid": ["Harvest Temple"],
           "Dagda": ["Cosmic Observatory", "Dagda"],
           "Cerus": ["Temple of Febe", "Cerus"],
           "Kela, Seneschal of Waves": ["Guardian's Glade", "Kela"],
           "Vloxx": ["Nexus of Eternity", "Vloxx"],
           "Watchknight Triumvirate": ["Old Lion's Court"],
           "Freezie": ["Freezie", "Secret Lair of the Snowmen"],
           "Deimos": ["the demon"], "Statues of Grenth": ["Statue of", "statue events"]}
SUCCES_GENERAUX = re.compile(r"Raid Mentor|Down and Out|Undefeated|raid wing|all other achievements|every encounter")
# Noms officiels des fractales (catégories de succès de l'API) et résistance à l'agonie qui réduit ses dégâts
# au minimum, par niveau (wiki, page « Agony », lue le 24 décembre 2026 ; à un point près selon le personnage).
NOMS_GROUPE = {"trone-solitaire": "Fractale du trône solitaire", "deuil-du-foyer": "Fractale du deuil du foyer",
               "cauchemars": "Fractale des Cauchemars", "observatoire-detruit": "Fractale de l'observatoire détruit",
               "pic-de-sunqua": "Fractale du Pic de Sunqua", "ressac-silencieux": "Fractale du Ressac silencieux",
               "tour-solitaire": "Fractale de la Tour solitaire"}
AGONIE = {94: 139, 95: 141, 96: 143, 97: 145, 98: 147, 99: 148, 100: 150}
REGIONS = {"Maguuma": "Heart of Thorns", "Desert": "Path of Fire", "Wild": "Janthir Wilds"}
JARGON = (("Tank", "joueur que le boss suit", "jargon courant"),
          ("Heal, soigneur", "joueur chargé des soins", "« healer »"),
          ("DPS", "dégâts par seconde, ou joueur chargé des dégâts", "jargon courant"),
          ("Enrage", "limite de temps après laquelle le boss devient bien plus dangereux", "jargon courant"),
          ("Aile", "partie d'un raid", "Chemin de raid"))
JARGON_FRACTALE = JARGON[1:4] + (
    ("CM", "« challenge mode », la version difficile de la fractale", "Mode défi"),)


class Erreur(Exception):
    pass


def marque(genre, texte):
    return f"[À {genre} : {texte}]"


def cellule(texte):
    return re.sub(r"\s*\n\s*", " ", texte).replace("|", "\\|").strip()


def slug(texte):
    """Comme l'outil 2, mais l'apostrophe devient un tiret : « Cairn l'Indomptable » -> cairn-l-indomptable."""
    return icones.slug(re.sub("['’]", "-", texte))


def date_fr(jour):
    return f"{'1er' if jour.day == 1 else jour.day} {MOIS[jour.month - 1]} {jour.year}"


# ---------------------------------------------------------------- nombres

def abreger(n):
    """22021440 -> 22,02M ; 722579 -> 723k ; 2500 -> 2,5k."""
    if n < 1000:
        return str(n)
    if n < 999_500:
        valeur, unite = n / 1000, "k"
        texte = f"{valeur:.0f}" if n >= 100_000 else f"{valeur:.1f}"
    else:
        texte, unite = f"{n / 1e6:.2f}", "M"
    if "." in texte:
        texte = texte.rstrip("0").rstrip(".")
    return texte.replace(".", ",") + unite


def entier(texte):
    return int(re.sub(r"\D", "", texte))


def abreger_cellule(texte):
    """« 15,000 / 2,500 » -> « 15k / 2,5k » ; None si la cellule contient autre chose que des nombres."""
    if not re.fullmatch(r"\d[\d,]*(?:\s*/\s*\d[\d,]*)*", texte.strip()):
        return None
    return " / ".join(abreger(entier(n)) for n in texte.split("/"))


# ---------------------------------------------------------------- lecture de l'extrait

def sections(texte, niveau=2):
    """{titre: corps} pour les titres du niveau donné."""
    morceaux = re.split(rf"(?m)^{'#' * niveau} (.+)$", texte)
    return {morceaux[i].strip(): morceaux[i + 1].strip() for i in range(1, len(morceaux), 2)}


def lire_tableau(texte):
    """Tableau des ennemis : [(nom, PV, barre de défiance)], cellules brutes."""
    lignes = [[c.strip() for c in l.strip()[1:].rstrip("|").split("|")]
              for l in texte.splitlines() if l.startswith("|")]
    lignes = [l for l in lignes if any(l) and not all(re.fullmatch(r"-+|", c) for c in l)]
    if not lignes:
        return []
    if lignes[0][0].lower() == "scale":  # fractales : la case du niveau couvre plusieurs lignes du tableau
        lignes = [l[1:] if not l[0] or l[0].isdigit() or l[0].lower() == "scale" else l for l in lignes]
    titres = [t.lower() for t in lignes[0]]
    pv = next((i for i, t in enumerate(titres) if t.startswith("health")), None)
    defiance = next((i for i, t in enumerate(titres) if "defiance" in t), None)
    res = []
    for l in lignes[1:]:
        valeur = l[defiance] if defiance is not None and defiance < len(l) else ""
        if defiance is not None and not valeur:  # tableau du wiki décalé d'une colonne
            valeur = next((c for c in l[defiance + 1:] if c), "")
        res.append((l[0].replace("**", ""), l[pv] if pv is not None and pv < len(l) else "", valeur))
    return res


EFFETS = " (effets)"
NOM_SKILL = re.compile(r"^(\s*)- \*\*(.+?)\*\*(.*)$")


def lire_skills(corps):
    """[(groupe, nom, icône)] pour les skills, puis les effets ; sans doublon dans un groupe."""
    skills, effets, page, bloc, dernier = [], [], "", "", None
    for l in corps.splitlines():
        if l.startswith("### "):
            page, bloc = re.sub(r"\s*\([^)]*\)", "", l[4:]).strip(), ""
            page = "" if page.startswith(("Raid:", "Bastion of")) else page
        elif m := re.fullmatch(r"\*\*([^*]+)\*\*", l.strip()):
            bloc = m.group(1)
        elif bloc.lower().endswith("skills"):
            groupe = page if bloc == "Skills" else bloc[:-len("skills")].strip()
            if m := NOM_SKILL.match(l):
                # Sans texte à la suite, c'est une étiquette (« Ice phase »), pas un skill.
                if not m.group(3).strip() or m.group(2).lower().startswith("unnamed"):
                    dernier = None
                    continue
                dernier = [groupe, m.group(2).strip(), None]
                deja = next((s for s in skills if s[:2] == dernier[:2]), None)
                if deja:
                    dernier = deja
                else:
                    skills.append(dernier)
            elif dernier and dernier[2] is None and (m := re.match(r"\s*- Données :.*\bicône : (.+)$", l)):
                dernier[2] = m.group(1).strip()
        elif bloc == "Effects":
            m = re.match(r"- ([^—:.]{3,45}?)(?: \([^)]*\))? [-—] ", l)
            if m and not re.match(r"Defiance|Enraged|\d", m.group(1)):
                effets.append([(page + EFFETS).strip(), m.group(1).replace("*", "").strip(), None])
    vus = {n for _, n, _ in skills}
    return [tuple(s) for s in skills] + [tuple(e) for e in effets if e[1] not in vus]


def lire_phases(corps):
    titres = re.findall(r"(?m)^(?:#{3,5} |\*\*)([^*\n]+?)(?:\*\*)?$", corps)
    return list(dict.fromkeys(t.strip() for t in titres
                              if re.search(r"\bphase\b", t, re.I) and not re.search("mechanics", t, re.I)))


def titre_phase(titre):
    """« Phase 1 (100% - 66% health) » -> « Phase 1 : de 100 % à 66 % »."""
    m = re.fullmatch(r"Phase (\d+)(?:\s*\((\d+)%?\s*[-–]\s*(\d+)%[^)]*\))?", titre)
    if not m:
        return f"{titre} " + marque("RÉDIGER", "nom français")
    return f"Phase {m[1]}" + (f" : de {m[2]} % à {m[3]} %" if m[2] else "")


class Extrait:
    def __init__(self, texte, nom):
        if not texte.startswith(f"# {nom}\n"):
            raise Erreur(f"cet extrait ne concerne pas « {nom} »")
        parties = sections(texte)
        for titre in ("PV et enrage", "Skills et effets", "Déroulé et phases", "Sources"):
            if not parties.get(titre):
                raise Erreur(f"extrait incomplet : section « {titre} » absente ; relancer l'outil 1")
        entete = texte.split("\n## ", 1)[0]
        fr = re.search(r"(?m)^- Nom français : (.+)$", entete)[1]
        self.nom_wiki = None if "pas de lien" in fr or "," in fr else fr
        self.champs = re.findall(r"(?m)^- \*\*(.+?)\*\* : (.+)$", parties["PV et enrage"])
        self.ennemis = lire_tableau(parties["PV et enrage"])
        self.defiance = "- Barre de défi : signalée" in entete
        self.defi = "- Mode défi : section dédiée" in entete
        self.skills = lire_skills(parties["Skills et effets"])
        self.phases = lire_phases(parties["Déroulé et phases"])
        self.prelim = "Préliminaires" in parties
        self.etapes = list(sections(parties.get("Préliminaires", ""), 3))
        self.images = re.findall(r"(?m)^- ([^:\n]+?\.(?:jpe?g|png|gif))(?: : (.*))?$",
                                 parties.get("Images disponibles sur le wiki", ""), re.I)
        self.sources = [(lien, re.sub(r"(\d{4}-\d\d-\d\d)", lambda m: date_fr(date.fromisoformat(m[1])), info))
                        for lien, info in re.findall(r"(?m)^- (\[.+?\]\(https?://.+?\)(?=,)), (.+)$", parties["Sources"])]
        self.alertes = [a[2:] for a in parties.get("Alertes de l'extracteur", "").splitlines() if a.startswith("- ")
                        and not re.match(r"- (variante hors raid|aucun préliminaire)", a)]

    def champ(self, nom):
        """[(précision, valeur)] : un champ peut exister en plusieurs exemplaires (Largos jumeaux)."""
        return [(lib[len(nom):].strip(" ()[]"), v) for lib, v in self.champs if lib.startswith(nom)]


# ---------------------------------------------------------------- vocabulaire

class Vocabulaire:
    """Noms français ; retient ce qui doit figurer dans la page de statut."""

    def __init__(self):
        self.g = glossaire.Glossaire()
        self.sans_nom, self.ambigus, self.non_officiels = {}, {}, {}

    def chercher(self, nom, genres):
        """(nom français ou None, statut)."""
        termes, noms = self.g.chercher(nom)
        if termes:
            t = termes[0]
            return (t["fr"], t["statut"]) if t["fr"] else (None, "inconnu")
        noms = [n for n in noms if n[2] in genres]
        if not noms:
            return None, "inconnu"
        formes = list(dict.fromkeys(n[1] for n in noms))
        if len(formes) > 1:
            self.ambigus[nom] = formes
        return formes[0], "officiel" if len(formes) == 1 else "ambigu"

    def nom(self, nom, genres):
        """Nom à écrire dans la fiche, suivi d'un astérisque s'il n'est pas officiel."""
        fr, statut = self.chercher(nom, genres)
        if not fr:
            self.sans_nom[nom] = None
            return nom
        if statut in ("officiel", "ambigu"):
            return fr
        self.non_officiels[fr] = nom
        return fr + "\\*"

    def skill(self, nom):
        return self.nom(nom, ("skill", "effet", "trait"))

    def ennemi(self, nom):
        base, precision = re.fullmatch(r"(.+?)((?:\s*\([^)]*\))*)", nom).groups()
        precision = precision.replace("(CM)", "(mode défi)").replace("(NM)", "").replace("(LM)", "(mode légendaire)")
        if " / " in base or not self.chercher(base, ("boss", "miniature"))[0]:
            self.sans_nom[base] = None
            return base + precision.rstrip()
        return self.nom(base, ("boss", "miniature")) + precision.rstrip()


def nom_court(nom):
    return re.sub(r"^Cardinal ", "", re.split(r",| the ", nom)[0])


# Boss de fractale que l'API ne nomme pas à part : (nom, remarque pour la page de statut ou None).
NOMS_FRACTALE = {
    "MAMA": ("MAMA", None),
    "Siax the Corrupted": ("Siax le Corrompu", "Traduction du projet ; l'API nomme « Siax l'Impur » la version "
                                               "normale, Siax the Unclean (succès 3218)"),
    "Ensolyss of the Endless Torment": ("Ensolyss", "Nom court de l'API (succès 6747) ; titre complet non trouvé"),
    "Skorvald the Shattered": ("Skorvald le brisé", None),  # succès 3540
    "Artsariiv": ("Artsariiv", None),
    "Arkk": ("Arkk", None),
    "Ai, Keeper of the Peak": ("Ai", "Titre complet « Keeper of the Peak » : nom français non trouvé"),
    "Kanaxai, Scythe of House Aurkus": ("Kanaxai", None),  # miniature 890
    "Eparch": ("Eparch", None),  # miniature 922
    "Legendary Whispering Shadow": ("Ombre murmurante", None),  # succès 8711
    "The Eternal Tyrant": ("Tyran éternel", "Traduction du projet, aucun nom officiel trouvé"),
}


def nom_boss(boss, extrait, voc):
    """(nom français, remarque pour la page de statut ou None)."""
    nom = boss[1]
    if boss[0] in extracteur.STRIKES:  # la fiche porte le nom du strike, celui de sa carte
        page = extracteur.AILES[boss[0]]
        # Forge de l'acier a deux cartes, publique et escouade : leur nom porte cette précision, qu'on retire.
        fr = voc.chercher(page, ("carte",))[0] or voc.chercher(f"{page} (Public)", ("carte",))[0]
        fr = fr and re.sub(r"\s*\([^)]*\)$", "", fr)
        return (fr, None) if fr else (page, "Aucun nom français trouvé")
    if boss[0] in extracteur.FRACTALES:
        connu = NOMS_FRACTALE.get(nom)
        if connu:
            return connu
    for variante in (nom, *boss[5]):  # aile 8 : le nom complet n'existe que dans un succès « Raid : ... »
        succes = voc.g.noms_api(f"Raid: {variante}")
        if succes:
            return re.sub(r"^Raid\s*:\s*", "", succes[0][1]), None
    fr, statut = voc.chercher(nom, ("boss", "miniature", "succès"))
    if fr and statut == "officiel":
        return fr, None
    if extrait.nom_wiki and extrait.nom_wiki != nom:
        return extrait.nom_wiki, "Nom du wiki français, absent des noms de l'API"
    if len(boss[2]) > 1 and boss[5]:
        return boss[5][0], "Traduction du projet, aucun nom officiel trouvé"
    court = re.split(r",| the ", nom)[0]
    fr, statut = voc.chercher(court, ("boss", "miniature", "succès"))
    if fr and statut == "officiel":
        return fr, None if court == nom else f"Nom court officiel ; pas de nom français trouvé pour « {nom} »"
    return nom, "Aucun nom français trouvé"


# ---------------------------------------------------------------- fiche rapide

def pv_boss(extrait, nom):
    """[(précision, texte, valeur en mode normal ou None)]."""
    res = []
    for precision, brut in extrait.champ("PV"):
        m = re.fullmatch(r"([\d,]+)(?: \((.+)\))?", brut)
        if not m:
            res.append((precision, marque("RÉDIGER", f"traduire « {brut} »"), None))
            continue
        texte, reste = abreger(entier(m[1])), m[2] or ""
        if d := re.fullmatch(r"([\d,]+) if the Challenge Mo[td]e is active", reste, re.I):
            texte += f" ({abreger(entier(d[1]))} en mode défi)"
        elif re.match("unchanged", reste, re.I):
            texte += " (identiques en mode défi)"
        elif reste:
            texte += " " + marque("RÉDIGER", f"traduire « {reste} »")
        res.append((precision, texte, entier(m[1])))
    if not res:  # aile 8 : les PV ne sont que dans le tableau des ennemis
        for ennemi, pv, _ in extrait.ennemis:
            if ennemi.startswith(nom) and re.fullmatch(r"[\d,]+", pv):
                return [("", abreger(entier(pv)), entier(pv))]
        res = [("", marque("VÉRIFIER", "PV absents de l'extrait"), None)]
    return res


def secondes(texte):
    m = re.fullmatch(r"(\d+) minutes?(?: (\d+) seconds?)?", texte)
    return int(m[1]) * 60 + int(m[2] or 0) if m else None


def enrage(extrait):
    effets = dict(extrait.champ("Effet de l'enrage"))
    res = []
    for precision, brut in extrait.champ("Enrage"):
        duree = secondes(brut)
        texte = (brut.replace("seconds", "secondes") if duree else marque("RÉDIGER", f"traduire « {brut} »"))
        effet = effets.get(precision, "")
        if m := re.fullmatch(r"(?:Enraged\s*[-—–]\s*)?Increases (?:damage dealt|outgoing damage) by (\d+)%\.?", effet):
            texte += f", puis dégâts du boss augmentés de {m[1]} %"
        elif re.fullmatch(r"Defeats all players\.?", effet):
            texte += ", puis mort de toute l'escouade"
        elif effet:
            texte += ", puis " + marque("RÉDIGER", f"traduire « {effet} »")
        res.append((precision, texte, duree))
    return res or [("", marque("VÉRIFIER", "enrage absent de l'extrait"), None)]


def tank(extrait):
    connus = {"highest toughness": "le joueur qui a le plus de Robustesse", "none": "aucun",
              "random": "aucun, cible au hasard", "closest player": "le joueur le plus proche",
              "furthest player": "le joueur le plus éloigné"}
    valeurs = [v for _, v in extrait.champ("Fixation (tank)")]
    return " ; ".join(connus.get(v.lower().rstrip("."), marque("RÉDIGER", f"traduire « {v} »")) for v in valeurs) \
        or marque("VÉRIFIER", "aucune fixation indiquée par le wiki")


def joindre(valeurs, voc):
    return "<br>".join((f"{voc.ennemi(p)} : " if p and len(valeurs) > 1 else "")
                       + texte + (f" ({p})" if p and len(valeurs) == 1 else "") for p, texte, _ in valeurs)


def barre(extrait, voc, a_verifier):
    connues = []
    for ennemi, _, brut in extrait.ennemis:
        if not brut or brut == "-":
            continue
        valeur = abreger_cellule(brut)
        if valeur:
            connues.append(f"{valeur} ({voc.ennemi(ennemi)})")
        else:
            a_verifier.append((f"Barre de défiance : {ennemi}", f"Le wiki indique « {brut} »", "Journal de combat"))
    if connues:
        return " ; ".join(connues)
    if extrait.defiance:
        return marque("VÉRIFIER", "signalée par le wiki, valeur non donnée")
    return marque("VÉRIFIER", "non signalée par le wiki")


# ---------------------------------------------------------------- succès

def lire_succes(boss):
    """(succès de la rencontre, autres succès de l'aile, adresse de l'icône)."""
    strike = boss[0] in extracteur.STRIKES
    aile = extracteur.STRIKES[boss[0]][3] if strike else extracteur.AILES[boss[0]]
    with ThreadPoolExecutor(2) as equipe:
        categories = next((c for c in equipe.submit(icones.api_liste, "achievements/categories", "en").result()
                           if c["name"] == aile), None)
        if not categories:
            raise icones.Injoignable(f"catégorie de succès « {aile} » introuvable dans l'API")
        ids = ",".join(str(s["id"] if isinstance(s, dict) else s) for s in categories["achievements"])
        en, fr = equipe.map(lambda l: json.loads(icones.telecharger(f"{icones.API}achievements?lang={l}&ids={ids}")
                                                 or b"[]"), ("en", "fr"))
    francais = {s["id"]: s for s in fr}
    motifs = {b[1]: re.compile(r"\b(?:" + "|".join(map(re.escape, [nom_court(b[1]), *INDICES.get(b[1], [])]))
                               + r")\b", re.I) for b in extracteur.BOSS if b[0] == boss[0]}
    siens, autres = [], []
    for s in sorted(en, key=lambda s: s["id"]):
        texte = s["name"] + " " + s.get("requirement", "")
        if SUCCES_GENERAUX.search(texte):
            continue
        t = francais.get(s["id"], s)
        fiche = {"id": s["id"], "nom": t["name"],
                 # L'API laisse un blanc double à la place du nombre demandé.
                 "condition": re.sub(r"(?<=\S)  (?=\S)", f" {s['tiers'][-1]['count']} ", t.get("requirement", "")),
                 "points": sum(p["points"] for p in s["tiers"]),
                 "maitrise": next((r["region"] for r in s.get("rewards", []) if r["type"] == "Mastery"), None)}
        if motifs[boss[1]].search(texte):
            siens.append(fiche)
        elif not strike and not any(m.search(texte) for m in motifs.values()):  # catégorie d'un strike : tout un épisode
            autres.append(fiche)
    return siens, autres, categories["icon"]


# ---------------------------------------------------------------- images

def place_normale(dossier):
    """Place du dossier d'un boss : fiches/raids/aileN/<boss>, strikes/<extension>/<strike> ou fractales/<fractale>/<boss>."""
    extensions = {s[1] for s in extracteur.STRIKES.values()}
    famille = ("raids" if re.fullmatch(r"aile\d+", dossier.parent.name)
               else "strikes" if dossier.parent.name in extensions else "fractales")
    return FICHES / famille / dossier.parent.name / dossier.name


class Images:
    """Prépare les images sans rien écrire dans le dossier de la fiche avant la fin."""

    def __init__(self, dossier, actif):
        self.dossier, self.actif = dossier, actif
        self.fichiers, self.credits, self.alertes = {}, [], []
        self.recup = icones.Recuperateur()

    def balise(self, chemin, alt, largeur):
        # Hors du dépôt (--sortie ailleurs), le lien part de la place normale du dossier (voir place_normale),
        # pour rester relatif et valable une fois le dossier déplacé.
        depart = self.dossier if RACINE in self.dossier.parents else place_normale(self.dossier)
        lien = Path(os.path.relpath(icones.ICONES / chemin, depart)).as_posix()
        return f'<img src="{lien}" alt="{alt.replace(chr(34), "&quot;")}" width="{largeur}">'

    def locale(self, nom, alt, largeur):
        return f'<img src="images/{nom}" alt="{alt.replace(chr(34), "&quot;")}" width="{largeur}">'

    def icones(self, noms):
        """{fichier du wiki: chemin dans icones/} ; None si l'icône n'a pas pu être prise."""
        if not self.actif:
            return {}
        noms = list(dict.fromkeys(noms))

        def une(nom):
            try:
                return self.recup.obtenir(f"fichier:{nom}")[0]
            except icones.Erreur as e:
                self.alertes.append(f"icône « {nom} » : {e}")
                return None
        with ThreadPoolExecutor(4) as equipe:  # quatre à la fois, pour ménager le wiki
            return dict(zip(noms, equipe.map(une, noms)))

    def wiki(self, demandes):
        """Télécharge des images officielles du wiki. demandes : {fichier du wiki: nom local sans extension}."""
        if not self.actif or not demandes:
            return {}
        noms, pages = list(demandes), {}
        for i in range(0, len(noms), 40):
            q = icones.wiki(prop="revisions|imageinfo", rvprop="content", rvslots="main", iiprop="url|size",
                            iiurlwidth=str(LARGEUR), titles="|".join("File:" + n for n in noms[i:i + 40]))
            pages.update({p["title"][5:]: p for p in q.get("pages", []) if p.get("imageinfo")})

        def une(nom):
            page = pages.get(nom[:1].upper() + nom[1:])
            if not page:
                return None
            if not re.search(r"\{\{\s*ArenaNet image", icones.texte_page(page), re.I):
                self.alertes.append(f"image « {nom} » écartée : pas signalée comme officielle par le wiki")
                return None
            info = page["imageinfo"][0]
            try:
                contenu = icones.telecharger(info["thumburl"] if info["width"] > LARGEUR else info["url"])
                local = demandes[nom] + icones.extension(contenu or b"")
            except icones.Erreur as e:
                self.alertes.append(f"image « {nom} » : {e}")
                return None
            return local, contenu, info["descriptionurl"]
        with ThreadPoolExecutor(4) as equipe:
            resultats = dict(zip(noms, equipe.map(une, noms)))
        pris = {}
        for nom, r in resultats.items():
            if r:
                pris[nom], self.fichiers[r[0]] = r[0], r[1]
                self.credits.append(f"[{re.sub(r'[.][^.]+$', '', nom)}]({r[2]})")
        return pris

    def adresse(self, url, nom):
        if not self.actif:
            return None
        contenu = icones.telecharger(url)
        local = nom + icones.extension(contenu or b"")
        self.fichiers[local] = contenu
        return local


# ---------------------------------------------------------------- rédaction

def titre_groupe(groupe, voc):
    if groupe == EFFETS.strip():
        return "Effets"
    if groupe.endswith(EFFETS):
        return cellule(voc.ennemi(groupe[:-len(EFFETS)])) + EFFETS
    return cellule(voc.ennemi(groupe))


def lignes_skills(extrait, voc, images):
    """(lignes du tableau, skills sans capture)."""
    noms = list(dict.fromkeys(n for _, n, _ in extrait.skills))
    captures = images.wiki({f"{n}.jpg": "capture-" + slug(n) for n in noms})
    prises = images.icones([i for _, _, i in extrait.skills if i and i != SANS_INTERET])
    lignes, sans_capture, groupe_courant = [], [], ""
    for groupe, nom, icone in extrait.skills:
        if groupe != groupe_courant:
            groupe_courant = groupe
            lignes.append(f"| | **{titre_groupe(groupe, voc)}** | | | |")
        chemin = prises.get(icone) if icone else None
        balise = images.balise(chemin or GENERIQUE, nom if chemin else "icône générique des skills de monstre", 32)
        fr = voc.skill(nom)
        titre = f"**{fr}**" + (f" ({nom})" if fr != nom else "")
        capture = captures.get(f"{nom}.jpg")
        if capture:
            signal = images.locale(capture, fr.replace("\\*", ""), 170)
        else:
            signal = marque("RÉDIGER", "signal visuel")
            sans_capture.append(fr.replace("\\*", ""))
        lignes.append(f"| {balise} | {titre} | {marque('RÉDIGER', 'effet')} | {signal} | {marque('RÉDIGER', 'réaction')} |")
    return lignes, list(dict.fromkeys(sans_capture))


def lignes_succes(siens, icone, images):
    if not siens:
        return [marque("RÉDIGER", "aucun succès attribué automatiquement ; voir la page de statut")]
    regions = {REGIONS[s["maitrise"]] for s in siens if s["maitrise"] in REGIONS}
    maitrises = images.icones([f"Mastery point ({r}).png" for r in sorted(regions)])
    points = images.icones(["AP.png"]).get("AP.png")
    ap = " " + images.balise(points, "Points de succès", 20) if points else ""
    lignes = ["| | Succès | Condition | Points | Point de maîtrise |", "|---|---|---|---|---|"]
    for s in siens:
        region = REGIONS.get(s["maitrise"], s["maitrise"] or "")
        chemin = maitrises.get(f"Mastery point ({region}).png")
        maitrise = (images.balise(chemin, f"Point de maîtrise {region}", 28) + " " if chemin else "") + region
        lignes.append(f"| {images.locale(icone, 'Succès de l’aile', 32) if icone else ''} | **{cellule(s['nom'])}** "
                      f"| {cellule(s['condition']) or marque('RÉDIGER', 'condition')} | {s['points']}{ap} | {maitrise} |")
    return lignes


def lignes_sources(extrait, images, jour):
    guide = [s for s in extrait.sources if "guildjen.com" in s[0]]
    wiki = [s for s in extrait.sources if s not in guide]
    o = ["**Sources**", "", "- Guild Wars 2 Wiki : " + ", ".join(f"{lien} ({info})" for lien, info in wiki)]
    o += [f"- GuildJen : {lien}, {info.split(', ')[-1]} (reformulé, aucune image reprise)" for lien, info in guide]
    o += ["- API officielle de Guild Wars 2 : noms français des skills et succès", "",
          "**Images** : Guild Wars 2, © ArenaNet, LLC. Tous droits réservés. Icônes issues de "
          f"l'{icones.LIENS['api']} et du {icones.LIENS['wiki']}."
          + (" Images issues du wiki : " + ", ".join(images.credits) + "." if images.credits else ""), "",
          f"**Dernière mise à jour** : {date_fr(jour)}. Suivi de la fiche : [page de statut](statut.md).", ""]
    return o


def generer(boss, extrait, dossier, avec_images, jour):
    """{nom de fichier: contenu}, objet Images et bilan."""
    if boss[0] in extracteur.FRACTALES:
        return generer_fractale(boss, extrait, dossier, avec_images, jour)
    aile, nom, pages, _, _, _ = boss
    strike = aile in extracteur.STRIKES
    voc, images = Vocabulaire(), Images(dossier, avec_images)
    a_verifier, autres_succes = [], []
    fr, remarque = nom_boss(boss, extrait, voc)
    if remarque:
        a_verifier.append((f"Nom français : {fr}", remarque, "Client du jeu en français"))
    de_aile = [b[1] for b in extracteur.BOSS if b[0] == aile]
    nom_aile = voc.chercher(extracteur.AILES[aile], ("carte",))[0] or extracteur.AILES[aile]
    pv, fin = pv_boss(extrait, nom), enrage(extrait)
    dps = None
    if len(pages) > 1 and len(pv) == 1 and pv[0][0]:  # Statues de Grenth : l'en-tête n'en décrit qu'une
        a_verifier.append(("PV et enrage", f"Le wiki ne les donne en tête que pour « {pv[0][0]} »",
                           "Lire « Déroulé et phases » dans l'extrait"))
        complement = " " + marque("RÉDIGER", "autres parties de la rencontre")
        pv, fin = [(p, t + f" ({p})" + complement, None) for p, t, _ in pv], [(p, t + f" ({p})" + complement, None)
                                                                             for p, t, _ in fin]
        pv, fin = [("", t, n) for _, t, n in pv], [("", t, n) for _, t, n in fin]
    if len(pv) == len(fin) == 1 and pv[0][2] and fin[0][2]:
        dps = pv[0][2] / fin[0][2]
    barres = barre(extrait, voc, a_verifier)
    if not extrait.defi:
        a_verifier.append(("Mode défi", "Le wiki n'en signale pas ; confirmation à trouver",
                           "Regarder l'entrée de l'aile en jeu"))

    portraits = images.wiki({f: "portrait-" + slug(re.sub(r"\.\w+$", "", f))
                             for f, legende in extrait.images if legende.startswith("image d'infobox")})
    tableau, sans_capture = lignes_skills(extrait, voc, images)
    try:
        siens, autres_succes, url = lire_succes(boss) if avec_images else ([], [], None)
        icone_succes = images.adresse(url, "succes-" + slug(nom_aile)) if url else None
    except icones.Erreur as e:
        siens, icone_succes = [], None
        images.alertes.append(f"succès non lus : {e}")
    succes = lignes_succes(siens, icone_succes, images)

    r, v, f = (lambda t: marque("RÉDIGER", t)), (lambda t: marque("VÉRIFIER", t)), (lambda t: marque("FOURNIR", t))
    portrait = " ".join(images.locale(p, fr, 180) for p in portraits.values()) or f("portrait du boss")
    titre_en = extracteur.AILES[aile] if strike else nom
    lieu = (f"Strike contre {voc.ennemi(nom)} ({nom})" if strike
            else f"Aile {aile}, {nom_aile} ({extracteur.AILES[aile]})")
    position = (f"| **Combat** | Strike, {r('extension')} |" if strike else
                f"| **Aile et position** | Aile {aile}, {nom_aile}, boss {de_aile.index(nom) + 1} sur {len(de_aile)} (ordre du wiki) |")
    o = [f"# {fr}" + (f" ({titre_en})" if fr != titre_en else ""), "",
         f"{lieu}. Fiche en mode normal"
         + (" et en mode défi" if extrait.defi else "") + f", à jour au {date_fr(jour)}. Les mots suivis d'un astérisque "
         "(\\*) sont des traductions non officielles.", "",
         "# Présentation", "", "## Fiche rapide", "", portrait, "", "| | |", "|---|---|",
         position,
         f"| **Points de vie** | {cellule(joindre(pv, voc))} |",
         f"| **Enrage** | {cellule(joindre(fin, voc))} |",
         "| **DPS d'escouade minimal** | " + (f"environ {abreger(round(dps))}, boss seul (calcul : PV divisés par "
                                              f"{fin[0][2]} s, sans temps mort) " + v("ajouter les ennemis obligatoires")
                                              if dps else r("calcul à faire, PV ou enrage multiples")) + " |",
         f"| **Barre de défiance** | {cellule(barres)} |",
         f"| **Tank** | {cellule(tank(extrait))} |",
         f"| **Phases** | {r('nombre et seuils de PV')} |",
         f"| **Mode défi** | {'oui' if extrait.defi else 'non signalé par le wiki'} |", ""]
    if extrait.prelim:
        o += ["## Résumé des trash / préliminaires", "", r("deux ou trois phrases"), ""]
    o += ["## Mécaniques clés à retenir", ""] + [f"{i}. {r('mécanique et réaction, une phrase')}" for i in (1, 2, 3)]
    o += ["", "## Composition du groupe", "", "### Rôles de base", "",
          f"**{r('par exemple « 2 heals (dont 1 tank), 8 DPS »')}**", "", "### Rôles spécifiques", "",
          "| Rôle | Nombre | Tâche |", "|---|---|---|", f"| {r('rôle')} | {r('nombre')} | {r('tâche')} |", "",
          "Skills utiles :", "", f"- {r('rôle, puis icône et nom de chaque skill')}", ""]
    if extrait.prelim:
        o += ["# Trash / préliminaires", "", "## Description", "", r("lieu et but"), ""]
        for e in extrait.etapes:
            o += [f"- **{e}** : {r('résumé et nom français')}"]
        o += [""] * bool(extrait.etapes)
        o += ["## Skills", "", "| Ennemi | Mécanique | Réaction |", "|---|---|---|",
              f"| {r('ennemi')} | {r('mécanique')} | {r('réaction')} |", "",
              "## Stratégie", "", f"1. {r('étapes')}", ""]
    o += ["# Boss", "", "## Description", "", f("schéma de l'arène : placement, marqueurs, zones dangereuses"), "",
          r("forme de l'arène, début du combat, orientation"), "", f"**Marqueurs conseillés** : {r('positions')}", "",
          "## Skills", "", "| Icône | Skill | Effet | Signal visuel | Réaction |", "|---|---|---|---|---|", *tableau, "",
          "## Déroulé par phase", ""]
    for p in [titre_phase(t) for t in extrait.phases] or ["Phase 1 " + v("découpage en phases absent de l'extrait")]:
        o += [f"### {p}", "", f("schéma de placement, si le groupe bouge"), "", f"- {r('déroulé')}", ""]
    o += ["## Stratégie", "", "### Consignes communes", "", f"- {r('consignes')}", "", "### Consignes par rôle", "",
          "| Rôle | Consignes |", "|---|---|"]
    sans_tank = tank(extrait).startswith("aucun")
    o += [f"| **{n}** | {r('consignes')} |" for n in ("Tank", "Soigneurs", "DPS")[sans_tank:]]
    o += ["", "## Erreurs fréquentes", "", f"- {r('erreur et conséquence')}", ""]
    if extrait.defi:
        o += ["# Mode défi", "", "## Différences avec le mode normal", "", f"- {r('différences')}", "",
              "## Adaptations de la stratégie", "", f"- {r('adaptations')}", ""]
    o += ["# Annexes", "", "## Sous-groupes et builds conseillés", "",
          "| Sous-groupe | Rôle | Build | Mis à jour le |", "|---|---|---|---|",
          f"| {r('1 ou 2')} | {r('rôle')} | {r('spécialisation et lien')} | {r('date affichée par le site')} |", "",
          "## Récompenses et succès", "", "| | Récompense |", "|---|---|",
          f"| {f('icône')} | {r('récompense et quantité')} |", "", *succes, "",
          "## Sources, crédits des images et date de mise à jour", "", *lignes_sources(extrait, images, jour)]
    fiche = "\n".join(o)

    return finir(fr, fiche, extrait, voc, images, a_verifier, autres_succes, portraits, sans_capture, siens, jour, JARGON)


def finir(fr, fiche, extrait, voc, images, a_verifier, autres_succes, portraits, sans_capture, siens, jour, jargon):
    """Page de statut, puis ({nom de fichier: contenu}, images, bilan)."""
    r = lambda t: marque("RÉDIGER", t)  # noqa: E731
    a_verifier += [("Alerte de l'extracteur", a, "Lire l'extrait et la page du wiki") for a in extrait.alertes]
    a_verifier += [("Image ou donnée non récupérée", a, "Relancer l'outil 2 ou chercher sur le wiki")
                   for a in dict.fromkeys(images.alertes)]
    a_verifier += [(f"Traduction de « {n} »", "Plusieurs noms officiels : " + ", ".join(formes[:5]),
                    "Choisir d'après le skill en jeu") for n, formes in voc.ambigus.items() if n in fiche]
    a_verifier += [(f"Succès « {s['nom']} »", "Non attribué à une rencontre", s["condition"] or "Voir l'API")
                   for s in autres_succes]
    manquantes = [("Schéma de l'arène", "Placement, zones dangereuses" if jargon is JARGON_FRACTALE
                   else "Placement, marqueurs, zones dangereuses", "Boss > Description")]
    manquantes += [] if portraits else [("Portrait", fr, "Fiche rapide")]
    if sans_capture:
        manquantes.append(("Captures", "Attaques à repérer visuellement, parmi : " + ", ".join(sans_capture),
                           "Boss > Skills"))
    manquantes += [("Schéma de phase", "Placement, si le groupe bouge", "Boss > Déroulé par phase"),
                   ("Icônes", "Récompenses", "Annexes > Récompenses")]
    vocabulaire = [(a, "à expliquer", b) for a, b in voc.non_officiels.items()]
    vocabulaire += [(n, "à traduire ou à expliquer", "aucun nom français connu") for n in voc.sans_nom]
    vocabulaire += jargon + ((("Trash", "ennemis à vaincre avant le boss", "jargon courant"),) if extrait.prelim else ())
    candidates = [f"{n}" + (f" : {l}" if l else "") for n, l in extrait.images if n not in portraits]

    def table(titres, rangs):
        return ["| " + " | ".join(titres) + " |", "|" + "---|" * len(titres),
                *("| " + " | ".join(cellule(c) for c in rang) + " |" for rang in rangs)] if rangs else ["Aucune."]
    marques = len(re.findall(r"\[À (?:RÉDIGER|VÉRIFIER|FOURNIR) :", fiche))
    s = [f"# Statut de la fiche {fr}", "",
         f"Suivi de la fiche [{fr}]({slug(fr)}.md), au {date_fr(jour)}.", "", "| | État |", "|---|---|",
         "| **Fiche** | Générée, à rédiger |", f"| **Marques à traiter dans la fiche** | {marques} |",
         f"| **Images manquantes** | {len(manquantes)} |",
         f"| **Références manquantes ou à vérifier** | {len(a_verifier)} |",
         "| **Points où les sources divergent** | à relever pendant la rédaction |", "",
         "## Images manquantes", "", *table(("Image", "À montrer", "Section de la fiche"), manquantes), ""]
    if candidates:
        s += ["Images du wiki à examiner (vérifier qu'elles sont officielles) :", "", *(f"- {c}" for c in candidates), ""]
    s += ["## Références manquantes ou à vérifier", "",
          *table(("Sujet", "Ce qui manque", "Comment vérifier"), a_verifier), "",
          "## Points où les sources divergent", "", "| Sujet | Valeurs | Choix de la fiche |", "|---|---|---|",
          f"| {r('sujet')} | {r('valeurs et sources')} | {r('choix')} |", "", "## Vocabulaire non officiel", "",
          *table(("Terme de la fiche", "Sens", "Nom officiel ou anglais"), vocabulaire), ""]
    bilan = f"{len(extrait.skills)} skills et effets, {len(extrait.phases)} phases, {len(siens)} succès, " \
            f"{len(images.fichiers)} images, {marques} marques à traiter"
    return {f"{slug(fr)}.md": fiche, "statut.md": "\n".join(s)}, images, bilan


def generer_fractale(boss, extrait, dossier, avec_images, jour):
    """Comme generer(), avec le modèle des fractales : fiche écrite pour le mode défi, groupe de 5."""
    cle, nom, *_ = boss
    voc, images = Vocabulaire(), Images(dossier, avec_images)
    a_verifier, autres_succes = [], []
    page_en, niveau, _ = extracteur.FRACTALES[cle]
    fr, remarque = nom_boss(boss, extrait, voc)
    if remarque:
        a_verifier.append((f"Nom français : {fr}", remarque, "Client du jeu en français"))
    freres = [b[1] for b in extracteur.BOSS if b[0] == cle]
    fractale = NOMS_GROUPE[cle]
    en_cm = [(e.replace(" (CM)", ""), p) for e, p, _ in extrait.ennemis if "(CM)" in e and abreger_cellule(p)]
    if not en_cm:
        a_verifier.append(("PV en mode défi", "Le wiki ne les donne pas", "Journal de combat en CM"))
    barres = barre(extrait, voc, a_verifier)
    portraits = images.wiki({f: "portrait-" + slug(re.sub(r"\.\w+$", "", f)) for f, legende in extrait.images
                             if re.search(rf"infobox de {re.escape(boss[2][0])}$", legende)})
    tableau, sans_capture = lignes_skills(extrait, voc, images)
    try:
        siens, autres_succes, url = lire_succes(boss) if avec_images else ([], [], None)
        icone_succes = images.adresse(url, "succes-" + cle) if url else None
    except icones.Erreur as e:
        siens, icone_succes = [], None
        images.alertes.append(f"succès non lus : {e}")
    succes = lignes_succes(siens, icone_succes, images)

    r, v, f = (lambda t: marque("RÉDIGER", t)), (lambda t: marque("VÉRIFIER", t)), (lambda t: marque("FOURNIR", t))
    portrait = " ".join(images.locale(p, fr, 180) for p in portraits.values()) or f("portrait du boss")
    etoile = "\\*" if remarque and "Traduction du projet" in remarque else ""
    if etoile:
        voc.non_officiels[fr] = nom
    o = [f"# {fr}{etoile}" + (f" ({nom})" if fr != nom else ""), "",
         f"{fractale} ({page_en}), niveau {niveau}. Fiche écrite pour le mode défi (CM), à jour au {date_fr(jour)}. "
         "Les mots suivis d'un astérisque (\\*) sont des traductions non officielles.", "",
         "# Présentation", "", "## Fiche rapide", "", portrait, "", "| | |", "|---|---|",
         f"| **Fractale et position** | {fractale}, niveau {niveau}, boss {freres.index(nom) + 1} sur {len(freres)} |",
         "| **Points de vie** | " + cellule(" ; ".join(f"{abreger_cellule(p)} ({voc.ennemi(e)})" for e, p in en_cm)
                                          or v("PV en mode défi")) + " |",
         f"| **Limite de temps** | {v('enrage ou limite de temps')} |",
         f"| **Barre de défiance** | {cellule(barres)} |",
         f"| **Cible du boss** | {v('qui le boss suit')} |",
         f"| **Phases** | {r('nombre et seuils de PV')} |",
         f"| **Résistance à l'agonie conseillée** | {AGONIE[niveau]} |", ""]
    if extrait.prelim:
        o += ["## Résumé des trash / préliminaires", "", r("deux ou trois phrases"), ""]
    o += ["## Mécaniques clés à retenir", ""] + [f"{i}. {r('mécanique et réaction, une phrase')}" for i in (1, 2, 3)]
    o += ["", "## Composition du groupe", "", "### Rôles de base", "",
          f"**{r('par exemple « 1 heal, 4 DPS »')}**", "", "### Rôles spécifiques", "",
          "| Rôle | Nombre | Tâche |", "|---|---|---|", f"| {r('rôle')} | {r('nombre')} | {r('tâche')} |", "",
          "Skills utiles :", "", f"- {r('rôle, puis icône et nom de chaque skill')}", "",
          "## Préparation", "", f"- **Consommables** : {r('potions de fractale, potion contre ce type d’ennemi')}",
          f"- **[Instabilités](../../instabilites.md)** : {r('seulement celles qui changent ce combat, et la réponse')}",
          f"- **Avant le combat** : {r('singularité, avantages à préparer, point de départ')}", ""]
    if extrait.prelim:
        o += ["# Trash / préliminaires", "", "## Description", "", r("lieu et but"), ""]
        o += [f"- **{e}** : {r('résumé et nom français')}" for e in extrait.etapes]
        o += [""] * bool(extrait.etapes)
        o += ["## Skills", "", "| Ennemi | Mécanique | Réaction |", "|---|---|---|",
              f"| {r('ennemi')} | {r('mécanique')} | {r('réaction')} |", "",
              "## Stratégie", "", f"1. {r('étapes')}", ""]
    o += ["# Boss", "", "## Description", "", f("schéma de l'arène : placement, zones dangereuses"), "",
          r("forme de l'arène, début du combat, orientation"), "",
          "## Skills", "", "| Icône | Skill | Effet | Signal visuel | Réaction |", "|---|---|---|---|---|", *tableau, "",
          "## Déroulé par phase", "",
          "### Phase 1 " + v("découpage en phases du mode défi"), "",
          f("schéma de placement, si le groupe bouge"), "", f"- {r('déroulé')}", "",
          "## Stratégie", "", "### Consignes communes", "", f"- {r('consignes')}", "", "### Consignes par rôle", "",
          "| Rôle | Consignes |", "|---|---|", f"| **Soigneur** | {r('consignes')} |", f"| **DPS** | {r('consignes')} |", "",
          "## Erreurs fréquentes", "", f"- {r('erreur et conséquence')}", "",
          "## Ce qui change par rapport au mode normal", "", f"- {r('différences, pour qui connaît le palier 4')}", "",
          "# Annexes", "", "## Builds conseillés", "", "| Rôle | Build | Mis à jour le |", "|---|---|---|",
          f"| {r('rôle')} | {r('spécialisation et lien')} | {r('date affichée par le site')} |", "",
          "## Récompenses et succès", "", "| | Récompense |", "|---|---|",
          f"| {f('icône')} | {r('récompense et quantité')} |", "", *succes, "",
          "## Sources, crédits des images et date de mise à jour", "", *lignes_sources(extrait, images, jour)]
    return finir(fr, "\n".join(o), extrait, voc, images, a_verifier, autres_succes, portraits, sans_capture, siens, jour,
                 JARGON_FRACTALE)


def dossier_de(boss, extrait, base):
    """base : dossier fiches/ du dépôt par défaut, ou celui de --sortie (aileN/<boss> ou <fractale>/<boss> dedans)."""
    base = base or FICHES / extracteur.famille(boss[0])
    return base.resolve() / extracteur.groupe(boss[0]) / slug(nom_boss(boss, extrait, Vocabulaire())[0])


def lire_extrait(boss, chemin):
    """Extrait fourni, ou nouvel extrait complet (préliminaires compris), gardé pour la rédaction."""
    if chemin:
        return Extrait(chemin.read_text(encoding="utf-8"), boss[1]), chemin
    texte = extracteur.extraire(boss, extracteur.SECTIONS)[0]
    chemin = extracteur.SORTIE / f"{extracteur.nom_extrait(boss)}-complet.md"
    icones.ecrire(chemin, texte.encode())
    return Extrait(texte, boss[1]), chemin


def main():
    p = argparse.ArgumentParser(description="Crée la fiche préremplie et la page de statut d'un boss de raid, de strike ou de fractale CM.")
    p.add_argument("boss", help="nom français ou anglais, même partiel (voir extraire_boss.py --liste)")
    p.add_argument("--extrait", type=Path, metavar="FICHIER", help="extrait de l'outil 1 à réutiliser")
    p.add_argument("--sortie", type=Path, 
                   help="dossier où créer aileN/<boss>/ ou <fractale>/<boss>/ (défaut : fiches/raids, fiches/strikes ou fiches/fractales)")
    p.add_argument("--sans-images", action="store_true", help="sans images, icônes ni succès : aucun accès à l'API")
    p.add_argument("--essai", action="store_true", help="affiche le bilan sans créer la fiche ; implique --sans-images")
    a = p.parse_args()
    boss = extracteur.trouver(a.boss)
    extrait, source = lire_extrait(boss, a.extrait)
    dossier = dossier_de(boss, extrait, a.sortie)
    if dossier.exists() and not a.essai:
        raise Erreur(f"{dossier} existe déjà : rien n'a été modifié")
    fichiers, images, bilan = generer(boss, extrait, dossier, not (a.sans_images or a.essai), date.today())
    if not a.essai:
        for nom, contenu in images.fichiers.items():
            icones.ecrire(dossier / "images" / nom, contenu)
        for nom, contenu in fichiers.items():
            icones.ecrire(dossier / nom, contenu.encode())
        images.recup.enregistrer()
    print(f"{'Essai, rien de créé' if a.essai else 'Créé'} : {dossier}\n  {bilan}\n  extrait à lire : {source}")
    if RACINE not in dossier.parents:
        print(f"  liens vers icones/ écrits pour {place_normale(dossier).relative_to(RACINE).as_posix()} : "
              "y placer le dossier pour qu'ils marchent")
    for alerte in dict.fromkeys([*extrait.alertes, *images.alertes]):
        print(f"  ! {alerte}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Erreur, extracteur.Erreur, icones.Erreur, OSError) as e:
        sys.exit(f"Erreur : {e}")
