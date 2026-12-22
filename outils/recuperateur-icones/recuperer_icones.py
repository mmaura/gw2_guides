#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Télécharge des icônes officielles de Guild Wars 2 et donne la ligne Markdown à coller.

    python3 outils/recuperateur-icones/recuperer_icones.py "Célérité" Firebrand "skill:Feedback"
    python3 outils/recuperateur-icones/recuperer_icones.py --lot boons
    python3 outils/recuperateur-icones/recuperer_icones.py --etat

Source : API officielle, puis wiki anglais pour ce qu'elle ne contient pas.
Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import difflib
import gzip
import json
import os
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
ICONES = RACINE / "icones"
SOURCES = ICONES / "sources.json"
INDEX = ICI / "index-api.json"
API = "https://api.guildwars2.com/v2/"
WIKI = "https://wiki.guildwars2.com/api.php"
AGENT = "gw2-doc-icones/1.0"
CREDIT = ("Icônes : Guild Wars 2, © ArenaNet, LLC. Tous droits réservés. "
          "Source : {}.")
LIENS = {"api": "[API officielle](https://wiki.guildwars2.com/wiki/API:Main)",
         "wiki": "[Guild Wars 2 Wiki](https://wiki.guildwars2.com)"}
GENERIQUE = "Monster Skill.png"    # icône commune à la plupart des skills de monstres, sur le wiki
GENERIQUE_API = "/62248.png"       # la même dans l'API
VIGNETTE = 128  # largeur maximale des images prises sur le wiki

BOONS = ("Aegis Alacrity Fury Might Protection Quickness Regeneration Resistance "
         "Resolution Stability Swiftness Vigor").split()
CONDITIONS = ("Bleeding Blinded Burning Chilled Confusion Crippled Fear Immobile "
              "Poisoned Slow Taunt Torment Vulnerability Weakness").split()
PROFESSIONS = ("Guardian Revenant Warrior Engineer Ranger Thief "
               "Elementalist Mesmer Necromancer").split()
LOTS = {"boons": [f"effet:{n}" for n in BOONS],
        "conditions": [f"effet:{n}" for n in CONDITIONS],
        "professions": [f"profession:{n}" for n in PROFESSIONS],
        "specialisations": None}  # liste lue en ligne : elle change à chaque extension

# Ordre de préférence quand un même nom désigne plusieurs choses.
TYPES = ("effet", "profession", "specialisation", "skill", "trait")
ALIAS = {"boon": "effet", "condition": "effet", "effect": "effet", "spe": "specialisation",
         "spec": "specialisation", "specialization": "specialisation", "spécialisation": "specialisation",
         "competence": "skill", "compétence": "skill", "aptitude": "trait", "file": "fichier"}
DOSSIERS = {"effet": "effets", "profession": "professions", "specialisation": "specialisations",
            "skill": "skills", "trait": "traits", "fichier": "divers", "divers": "divers"}
SUFFIXES_EN = {"effet": ["effect", "boon", "condition"], "profession": ["profession"],
               "specialisation": ["specialization", "elite specialization"], "skill": ["skill"], "trait": ["trait"]}
SUFFIXES_FR = {"effet": ["avantage", "altération", "effet"], "profession": ["profession"],
               "specialisation": ["spécialisation", "spécialisation d'élite"],
               "skill": ["compétence"], "trait": ["aptitude"]}


class Erreur(Exception):
    pass


class Injoignable(Erreur):
    pass


# ---------------------------------------------------------------- outils communs

def norme(texte):
    texte = texte.replace("’", "'").replace("œ", "oe").replace("Œ", "oe")
    texte = unicodedata.normalize("NFKD", texte)
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", texte).strip().strip('"').lower()


def slug(texte):
    return re.sub(r"[^a-z0-9]+", "-", norme(texte).replace("'", "")).strip("-") or "icone"


def telecharger(url):
    """Renvoie le contenu, ou None si la page n'existe pas."""
    hote = urllib.parse.urlsplit(url).netloc
    for essai in range(3):
        try:
            requete = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(requete, timeout=30) as reponse:
                contenu = reponse.read()
                return gzip.decompress(contenu) if reponse.headers.get("Content-Encoding") == "gzip" else contenu
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code != 429 and e.code < 500:
                raise Injoignable(f"{hote} refuse la demande (HTTP {e.code})")
            cause = f"HTTP {e.code}"
        except OSError as e:
            cause = str(getattr(e, "reason", e))
            if "403" in cause:  # hôte bloqué par le réseau : inutile d'insister
                break
        if essai < 2:
            time.sleep(2 ** essai)
    raise Injoignable(f"{hote} injoignable ({cause})")


def ecrire(chemin, contenu):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    provisoire = chemin.with_name(chemin.name + f".{os.getpid()}-{threading.get_ident()}.tmp")
    provisoire.write_bytes(contenu)
    provisoire.replace(chemin)


def lire_json(chemin, defaut):
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return defaut


def extension(contenu):
    if contenu[:8] == b"\x89PNG\r\n\x1a\n":
        return ".png"
    if contenu[:3] == b"\xff\xd8\xff":
        return ".jpg"
    raise Erreur("le fichier reçu n'est pas une image PNG ou JPEG")


# ---------------------------------------------------------------- API officielle

def api_liste(chemin, langue):
    """Toutes les entrées d'une ressource ; pages de 200 lues en parallèle (limite de l'API : 600 par minute)."""
    total = len(json.loads(telecharger(API + chemin) or b"[]"))
    adresses = [f"{API}{chemin}?page={i}&page_size=200&lang={langue}" for i in range((total + 199) // 200)]
    with ThreadPoolExecutor(6) as equipe:
        return [entree for brut in equipe.map(telecharger, adresses) for entree in json.loads(brut or b"[]")]


def construire_index():
    """Noms FR et EN, identifiants et icônes de toute l'API, en un seul fichier."""
    entrees, effets = [], {}
    for ressource, genre in (("professions", "profession"), ("specializations", "specialisation"),
                             ("skills", "skill"), ("traits", "trait")):
        francais = {e["id"]: e for e in api_liste(ressource, "fr")}
        for en in api_liste(ressource, "en"):
            fr = francais.get(en["id"], {})
            icone = (en.get("profession_icon_big") or en.get("icon_big") or en.get("icon"))
            if en.get("name") and icone:
                entrees.append({"type": genre, "id": en["id"], "en": en["name"], "fr": fr.get("name", ""),
                                "icone": icone, "elite": bool(en.get("elite")),
                                "joueur": bool(en.get("professions")) and bool(en.get("slot"))})
            # L'API n'a pas de liste des boons : ils figurent dans les effets des skills et des traits.
            for cle in ("facts", "traited_facts"):
                faits_en, faits_fr = en.get(cle) or [], fr.get(cle) or []
                alignes = len(faits_en) == len(faits_fr)
                for i, fait in enumerate(faits_en):
                    if fait.get("type") not in ("Buff", "PrefixedBuff") or not fait.get("status") or not fait.get("icon"):
                        continue
                    nom_fr = faits_fr[i].get("status", "") if alignes else ""
                    fiche = effets.setdefault(fait["status"], {"icones": {}, "noms": {}})
                    fiche["icones"][fait["icon"]] = fiche["icones"].get(fait["icon"], 0) + 1
                    if nom_fr:
                        fiche["noms"][nom_fr] = fiche["noms"].get(nom_fr, 0) + 1
    for nom, fiche in effets.items():
        entrees.append({"type": "effet", "id": None, "en": nom,
                        "fr": max(fiche["noms"], key=fiche["noms"].get, default=""),
                        "icone": max(fiche["icones"], key=fiche["icones"].get)})
    if not entrees:
        raise Injoignable("api.guildwars2.com a répondu sans données")
    index = {"date": date.today().isoformat(), "entrees": entrees}
    ecrire(INDEX, json.dumps(index, ensure_ascii=False, separators=(",", ":")).encode())
    return index


def chercher_api(index, genre, nom):
    """Renvoie (entrée, homonymes à l'icône différente) ou None."""
    cle = norme(nom)
    trouves = [e for e in index["entrees"]
               if (not genre or e["type"] == genre)
               and (cle in (norme(e["en"]), norme(e["fr"])) or (genre and str(e["id"]) == nom))]
    if not trouves:
        return None
    trouves.sort(key=lambda e: (TYPES.index(e["type"]), not e.get("elite"), not e.get("joueur"), str(e["id"])))
    choix = trouves[0]
    autres = {e["icone"]: f"{e['type']}:{e['id']}" for e in reversed(trouves)
              if e["type"] == choix["type"] and e["icone"] != choix["icone"]}
    return choix, sorted(autres.values())


# ---------------------------------------------------------------- wiki

def wiki(**parametres):
    parametres = {"action": "query", "format": "json", "formatversion": "2", **parametres}
    brut = telecharger(WIKI + "?" + urllib.parse.urlencode(parametres))
    return json.loads(brut or b"{}").get("query", {})


def texte_page(page):
    return page.get("revisions", [{}])[0].get("slots", {}).get("main", {}).get("content", "")


def lire_pages(titres):
    """Pages existantes parmi les titres, dans l'ordre demandé, redirections suivies."""
    resultat = wiki(prop="revisions|langlinks", rvprop="content", rvslots="main", lllang="fr",
                    lllimit="max", redirects="1", titles="|".join(titres))
    suivi = {r["from"]: r["to"] for cle in ("normalized", "redirects") for r in resultat.get(cle, [])}
    pages = {p["title"]: p for p in resultat.get("pages", []) if not p.get("missing") and not p.get("invalid")}
    trouvees = []
    for titre in titres:
        for _ in range(3):
            titre = suivi.get(titre, titre)
        if titre in pages and pages[titre] not in trouvees:
            trouvees.append(pages[titre])
    return trouvees


def genre_page(page):
    if page["title"] in PROFESSIONS:
        return "profession"
    m = re.search(r"\{\{\s*(effect|skill|specialization|trait) infobox", texte_page(page), re.I)
    return {"effect": "effet", "skill": "skill", "specialization": "specialisation",
            "trait": "trait"}[m[1].lower()] if m else None


def fichiers_possibles(page, genre):
    titre = page["title"]
    base = re.sub(r" \((effect|boon|condition|skill|trait|(elite )?specialization)\)$", "", titre)
    noms = []
    if genre in ("profession", "specialisation"):
        noms.append(f"{base} icon (highres).png")
    m = re.search(r"\|\s*icon\s*=\s*([^|\n{}<]+\.(?:png|jpg))", texte_page(page), re.I)
    if m:
        noms.append(m[1].strip())
    noms += [f"{titre}.png", f"{base}.png", f"{titre} portrait.png"]
    return list(dict.fromkeys(noms))


def lire_fichier(noms):
    """Premier fichier officiel parmi les noms : (nom, url de l'image, page du fichier)."""
    ecartes = []
    resultat = wiki(prop="revisions|imageinfo", rvprop="content", rvslots="main", iiprop="url|size",
                    iiurlwidth=str(VIGNETTE), redirects="1", titles="|".join("File:" + n for n in noms))
    suivi = {r["from"]: r["to"] for cle in ("normalized", "redirects") for r in resultat.get(cle, [])}
    pages = {p["title"]: p for p in resultat.get("pages", []) if p.get("imageinfo")}
    for nom in noms:
        titre = "File:" + nom
        for _ in range(3):
            titre = suivi.get(titre, titre)
        page = pages.get(titre)
        if not page:
            continue
        info = page["imageinfo"][0]
        if "unofficial" in titre.lower() or not re.search(r"\{\{\s*ArenaNet image", texte_page(page), re.I):
            ecartes.append(titre[5:])
            continue
        url = info["thumburl"] if info["width"] > VIGNETTE and info.get("thumburl") else info["url"]
        return titre[5:], url, info["descriptionurl"]
    if ecartes:
        raise Erreur(f"image non officielle écartée ({', '.join(ecartes)})")
    return None


def chercher_wiki(genre, nom):
    if genre == "fichier":
        fichier = lire_fichier([nom if re.search(r"\.(png|jpe?g)$", nom, re.I) else nom + ".png"])
        if not fichier:
            return None
        return {"type": "fichier", "en": re.sub(r"\.\w+$", "", fichier[0]), "fr": "", "fichier": fichier}
    genres = [genre] if genre else TYPES
    titre = nom[:1].upper() + nom[1:]
    pages = lire_pages([titre] + [f"{titre} ({s})" for g in genres for s in SUFFIXES_EN[g]])
    if not any(genre_page(p) in genres for p in pages):
        # Nom français : le wiki anglais connaît le titre de la page française correspondante.
        for variante in [titre] + [f"{titre} ({s})" for g in genres for s in SUFFIXES_FR[g]]:
            liens = wiki(list="langbacklinks", lbllang="fr", lbltitle=variante).get("langbacklinks", [])
            if liens:
                pages = lire_pages([lien["title"] for lien in liens]) + pages
                if any(genre_page(p) in genres for p in pages):
                    break
    pages.sort(key=lambda p: genre_page(p) not in genres)  # tri stable : les pages du bon type d'abord
    for page in pages:
        trouve = genre_page(page)
        if genre and trouve != genre:
            continue
        fichier = lire_fichier(fichiers_possibles(page, trouve))
        if fichier:
            liens = page.get("langlinks") or [{}]
            fr = re.sub(r" \([^)]*\)$", "", liens[0].get("title", ""))
            return {"type": trouve or "divers", "en": page["title"], "fr": fr, "fichier": fichier}
    if not pages and genre in (None, "skill"):  # skills de boss sans page à eux
        fichier = lire_fichier([titre + ".png"])
        if fichier:
            return {"type": genre or "divers", "en": titre, "fr": "", "fichier": fichier}
    return None


# ---------------------------------------------------------------- récupération

class Recuperateur:
    def __init__(self, actualiser=False, source="auto"):
        self.actualiser, self.source = actualiser, source
        self.sources = lire_json(SOURCES, {})
        self.nouveaux, self.alertes, self.index = {}, [], None
        if source != "wiki":
            self.index = lire_json(INDEX, None)

    def ouvrir_index(self):
        """Index de l'API ; s'en passe si elle ne répond pas."""
        if self.index is None and self.source != "wiki":
            try:
                self.index = construire_index()
            except Injoignable as e:
                if self.source == "api":
                    raise
                self.alertes.append(f"{e} : icônes prises sur le wiki")
                self.source = "wiki"
        return self.index

    def noms_du_lot(self, lot):
        if LOTS[lot]:
            return LOTS[lot]
        index = self.ouvrir_index()
        if index:
            noms = [e["en"] for e in index["entrees"] if e["type"] == "specialisation" and e["elite"]]
        else:
            noms = [p["title"] for p in wiki(list="categorymembers", cmtitle="Category:Elite specializations",
                                             cmlimit="max", cmnamespace="0").get("categorymembers", [])]
        return [f"specialisation:{n}" for n in sorted(noms)]

    def obtenir(self, demande):
        """Renvoie le chemin relatif de l'icône et sa fiche dans sources.json."""
        genre, nom = None, demande.strip()
        prefixe, separateur, reste = nom.partition(":")
        prefixe = prefixe.strip().lower()
        if separateur and ALIAS.get(prefixe, prefixe) in (*TYPES, "fichier"):
            genre, nom = ALIAS.get(prefixe, prefixe), reste.strip()
        if not nom:
            raise Erreur("nom vide")
        cle = f"{genre or '*'}:{norme(nom)}"
        if not self.actualiser:
            for chemin, fiche in list(self.sources.items()):
                if (cle in fiche["demandes"] and (ICONES / chemin).is_file()
                        and self.source in ("auto", fiche["source"])
                        and not (fiche["nom"] == "wiki" and self.index and genre != "fichier"
                                 and chercher_api(self.index, genre, nom))):
                    return chemin, fiche
        fiche = contenu = None
        if genre != "fichier" and self.ouvrir_index():
            trouve = chercher_api(self.index, genre, nom)
            if trouve:
                entree, autres = trouve
                try:
                    if entree["type"] in ("profession", "specialisation") and self.source == "auto":
                        # L'API n'en a qu'une version beige, de taille variable ; le wiki a celle en couleur.
                        couleur = lire_fichier([f"{entree['en']} icon (highres).png"])
                        if couleur:
                            contenu = telecharger(couleur[1])
                            fiche = {"source": "wiki", "url": couleur[2]}
                    contenu = contenu or telecharger(entree["icone"])
                except Injoignable as e:
                    if self.source == "api":
                        raise
                    self.alertes.append(f"{e} : icône de « {nom} » cherchée sur le wiki")
                if contenu:
                    fiche = {"type": entree["type"], "en": entree["en"], "fr": entree["fr"], "id": entree["id"],
                             "nom": "api", **(fiche or {"source": "api", "url": entree["icone"]})}
                    if entree["icone"].endswith(GENERIQUE_API):
                        fiche["generique"] = True
                    if autres:
                        self.alertes.append(f"« {nom} » : pris {entree['type']}:{entree['id']} ; même nom, "
                                            f"autre icône : {', '.join(autres[:5])}")
        if not contenu and self.source != "api":
            trouve = chercher_wiki(genre, nom)
            # Nom propre au wiki d'une chose que l'API connaît : reprendre son nom officiel.
            if (trouve and self.index and trouve["type"] in TYPES and norme(trouve["en"]) != norme(nom)
                    and chercher_api(self.index, trouve["type"], trouve["en"])):
                return self.obtenir(f"{trouve['type']}:{trouve['en']}")
            if trouve:
                fichier, url, page = trouve.pop("fichier")
                contenu = telecharger(url)
                fiche = {**trouve, "id": None, "nom": "wiki", "source": "wiki", "url": page}
                if fichier == GENERIQUE:
                    fiche["generique"] = True
        if not contenu:
            raise Erreur("introuvable" + self.proches(nom))
        ext = extension(contenu)
        if fiche.get("generique"):
            relatif = "skills/monster-skill" + ext
        else:
            numero = f"-{fiche['id']}" if nom.isdigit() and str(fiche["id"]) == nom else ""
            relatif = f"{DOSSIERS[fiche['type']]}/{slug(fiche['en'])}{numero}{ext}"
        ecrire(ICONES / relatif, contenu)
        ancienne = self.nouveaux.get(relatif) or self.sources.get(relatif) or {}
        anciennes = ancienne.get("demandes", []) if ancienne.get("source") == fiche["source"] else []
        fiche["demandes"] = sorted({cle, *anciennes})
        fiche["date"] = date.today().isoformat()
        if fiche.get("generique"):  # une seule image pour tous ces skills : pas de nom propre, pas de cache
            fiche_commune = {**fiche, "id": None, "en": "Monster Skill", "fr": "", "demandes": []}
            self.sources[relatif] = self.nouveaux[relatif] = fiche_commune
        else:
            self.sources[relatif] = self.nouveaux[relatif] = fiche
        return relatif, fiche

    def proches(self, nom):
        if not self.index:
            return ""
        noms = {norme(n): n for e in self.index["entrees"] for n in (e["en"], e["fr"]) if n}
        idees = difflib.get_close_matches(norme(nom), noms, 3, 0.75)
        return " ; noms proches : " + ", ".join(noms[i] for i in idees) if idees else ""

    def enregistrer(self):
        if self.nouveaux:  # relit le fichier : un autre thread a pu le compléter
            tout = {**lire_json(SOURCES, {}), **self.nouveaux}
            ecrire(SOURCES, json.dumps(dict(sorted(tout.items())), ensure_ascii=False, indent=1).encode())


def ligne_markdown(relatif, fiche, dossier, langue, taille):
    nom = (fiche["fr"] if langue == "fr" else "") or fiche["en"]
    lien = Path(os.path.relpath(ICONES / relatif, dossier)).as_posix()
    if taille:
        return f'<img src="{lien}" alt="{nom.replace(chr(34), "&quot;")}" width="{taille}">'
    return f"![{nom}]({lien})"


def main():
    p = argparse.ArgumentParser(description="Icônes officielles de Guild Wars 2, prêtes à coller en Markdown.")
    p.add_argument("noms", nargs="*", help="nom FR ou EN, éventuellement précédé de son type "
                   "(effet:, profession:, specialisation:, skill:, trait:, fichier:)")
    p.add_argument("--lot", choices=LOTS, action="append", default=[], help="série complète d'icônes")
    p.add_argument("--fiche", type=Path, default=RACINE / "fiches" / "fiche.md",
                   help="fiche où coller les lignes, pour calculer les liens (défaut : dossier fiches/)")
    p.add_argument("--langue", choices=("fr", "en"), default="fr", help="langue du nom affiché (défaut : fr)")
    p.add_argument("--taille", type=int, help="largeur en pixels ; produit une balise <img>")
    p.add_argument("--source", choices=("auto", "api", "wiki"), default="auto")
    p.add_argument("--actualiser", action="store_true", help="retélécharge, et reconstruit l'index de l'API")
    p.add_argument("--chercher", metavar="TEXTE", help="liste les noms de l'API qui contiennent ce texte")
    p.add_argument("--etat", action="store_true", help="indique si l'API, ses images et le wiki répondent")
    a = p.parse_args()
    if a.etat:
        for nom, url in (("API", API + "build"), ("Images de l'API", "https://render.guildwars2.com/file/"
                         "2FA9DF9D6BC17839BBEA14723F1C53D645DDB5E1/102852.png"), ("Wiki", WIKI + "?action=query&format=json")):
            try:
                print(f"{nom} : {'accessible' if telecharger(url) else 'page absente'}")
            except Injoignable as e:
                print(f"{nom} : {e}")
        return 0
    if not (a.noms or a.lot or a.chercher):
        p.error("indiquer au moins un nom, --lot, --chercher ou --etat")
    r = Recuperateur(a.actualiser, a.source)
    if a.actualiser:
        r.index = None
    if a.chercher:
        if not r.ouvrir_index():
            print("\n".join(r.alertes), file=sys.stderr)
            return 1
        cle = norme(a.chercher)
        trouves = [e for e in r.index["entrees"] if cle in norme(e["en"]) or cle in norme(e["fr"])]
        for e in trouves[:30]:
            print(f"{e['type']}:{e['id'] if e['id'] is not None else e['en']} | {e['en']} | {e['fr']}")
        print(f"{len(trouves)} résultat(s)" + (", 30 affichés" if len(trouves) > 30 else ""))
        return 0
    echecs, utilisees = 0, set()
    dossier = a.fiche.resolve().parent
    try:
        r.ouvrir_index()
        demandes = [n for lot in a.lot for n in r.noms_du_lot(lot)] + a.noms
        with ThreadPoolExecutor(4) as equipe:  # quatre à la fois, pour ménager le wiki
            resultats = [equipe.submit(r.obtenir, d) for d in demandes]
        for demande, resultat in zip(demandes, resultats):
            try:
                relatif, fiche = resultat.result()
            except Erreur as e:
                echecs += 1
                r.alertes.append(f"« {demande} » : {e}")
                continue
            utilisees.add(fiche["source"])
            if fiche.get("generique"):
                r.alertes.append(f"« {demande} » : le jeu n'a que l'icône générique des monstres")
            if fiche["nom"] == "wiki" and fiche["fr"] and a.langue == "fr":
                r.alertes.append(f"« {fiche['fr']} » : traduction du wiki, à vérifier en jeu")
            print(ligne_markdown(relatif, fiche, dossier, a.langue, a.taille))
    finally:
        r.enregistrer()
    if utilisees:
        print("\nCrédit : " + CREDIT.format(" et ".join(LIENS[s] for s in sorted(utilisees))))
    for alerte in dict.fromkeys(r.alertes):
        print("Alerte : " + alerte, file=sys.stderr)
    return 1 if echecs else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Erreur as e:
        sys.exit(f"Erreur : {e}")
