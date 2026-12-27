#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Vérifie les fichiers donnees.json des fiches et des pages d'aile ou de fractale. N'affiche que les erreurs.

    python3 outils/verificateur-donnees/verifier_donnees.py                 # tout
    python3 outils/verificateur-donnees/verifier_donnees.py --hors-ligne    # sans contrôler les identifiants en ligne

Code de retour : 0 si tout est bon, 1 s'il y a des erreurs, 2 si une source en ligne ne répond pas.
Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
FICHES = RACINE / "fiches"
API = "https://api.guildwars2.com/v2/"
BOSS_IDS = "https://dps.report/docs/bossIds.txt"
# Second avis, lu seulement si dps.report ne connaît pas un identifiant (boss récent).
ELITE_INSIGHTS = ("https://raw.githubusercontent.com/baaron4/GW2-Elite-Insights-Parser/master/GW2EI.Library/"
                  "GW2EI.Services/GW2EIEvtcParser/ParserHelpers/IDs/SpeciesIDs.cs")
AGENT = "Mozilla/5.0 (verificateur-donnees)"
# Succès présents en jeu, mais que l'API ne renvoie pas (25 décembre 2026). Noms : gw2treasures.
HORS_API = {
    9133: "Mentor de raid : Horreur sans âme",
    9151: "Mentor de raid : Paressor",
    9165: "Mentor de raid : Sabir",
    9167: "Mentor de raid : Dhuum",
}
LOT = 200  # nombre d'identifiants par requête, maximum de l'API

COMMUNS = {"nom_en", "succes", "verifie_le"}
BOSS = COMMUNS | {"boss_ids", "modes"}


class SourceMuette(Exception):
    pass


def plat(texte):
    """Texte comparable : l'API met des espaces insécables, les fiches des espaces simples."""
    return re.sub(r"\s+", " ", texte.replace("’", "'")).strip()


def entier(v):
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


# ---------------------------------------------------------------- contrôles sans réseau

def noms_du_tableau(texte):
    """Noms en gras de la colonne « Succès ». Les tableaux qui renvoient aux fiches n'ont pas de gras."""
    noms, colonne, dans = [], None, False
    for ligne in texte.splitlines():
        if not ligne.startswith("|"):
            dans = False
            continue
        cellules = [c.strip() for c in ligne.strip()[1:-1].split("|")]
        if not dans:
            dans, colonne = True, cellules.index("Succès") if "Succès" in cellules else None
        elif colonne is not None and colonne < len(cellules):
            m = re.search(r"\*\*(.+?)\*\*", cellules[colonne])
            if m:
                noms.append(plat(m.group(1).replace("\\*", "")))
    return noms


def pages():
    """(page Markdown, est-ce un boss ?) pour chaque document qui doit ou peut avoir un donnees.json."""
    for f in sorted(FICHES.glob("*/*/index.md")):
        yield f, False
    for f in sorted(FICHES.glob("*/*/*/*.md")):
        if f.name != "statut.md":
            yield f, True


def lire(chemin, dire):
    try:
        d = json.loads(chemin.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        dire(f"JSON illisible : {e}")
        return None
    if not isinstance(d, dict):
        dire("le fichier doit contenir un objet JSON")
        return None
    return d


def controler_forme(d, boss, raid, dire):
    attendus = (BOSS | ({"raid_id"} if raid else set())) if boss else COMMUNS
    for c in sorted(attendus - d.keys()):
        dire(f"champ obligatoire absent : {c}")
    for c in sorted(d.keys() - attendus - ({"killproof_items"} if boss else set())):
        dire(f"champ inattendu : {c}")
    for c in ("nom_en", "raid_id"):
        if d.get(c) is not None and not (isinstance(d[c], str) and d[c].strip()):
            dire(f"{c} : texte attendu")
    for c in ("succes", "killproof_items"):
        if d.get(c) is None:
            continue
        if not isinstance(d[c], list):
            dire(f"{c} : liste attendue")
            d[c] = None
            continue
        bons = [e for e in d[c] if isinstance(e, dict) and e.keys() == {"id", "nom"}
                and (e["id"] is None or entier(e["id"])) and isinstance(e["nom"], str) and e["nom"].strip()]
        if len(bons) != len(d[c]):
            dire(f"{c} : chaque élément doit être {{\"id\": nombre ou null, \"nom\": texte}}")
        d[c] = bons
    b = d.get("boss_ids")
    if b is not None and not (isinstance(b, list) and b and all(map(entier, b)) and len(set(b)) == len(b)):
        dire("boss_ids : liste non vide de nombres, sans doublon, attendue")
        d["boss_ids"] = None
    if d.get("modes") is not None and d["modes"] not in (["normal"], ["cm"], ["normal", "cm"]):
        dire('modes : ["normal"], ["cm"] ou ["normal", "cm"] attendu')
    v = d.get("verifie_le")
    if v is not None:
        try:
            if date.fromisoformat(v).isoformat() != v:
                raise ValueError
        except (TypeError, ValueError):
            dire("verifie_le : date AAAA-MM-JJ attendue")


def controler_null(d, dossier, dire):
    vides = [c for c, v in d.items() if v is None]
    vides += [f"{c} « {e['nom']} »" for c in ("succes", "killproof_items") for e in d.get(c) or [] if e["id"] is None]
    statut = dossier / "statut.md"
    note = statut.is_file() and "donnees.json" in statut.read_text(encoding="utf-8")
    if vides and not note:
        dire(f"valeur null sans note sur donnees.json dans statut.md : {', '.join(vides)}")


def controler_page(page, d, parent, dire):
    texte = plat(page.read_text(encoding="utf-8"))
    siens = {plat(e["nom"]) for e in d.get("succes") or []}
    du_parent = {plat(e["nom"]) for e in (parent or {}).get("succes") or []}
    for n in noms_du_tableau(page.read_text(encoding="utf-8")):
        if n not in siens | du_parent:
            dire(f"succès du tableau absent de donnees.json : {n}")
    for n in sorted(siens):
        if n not in texte:
            dire(f"succès absent de {page.name} : {n}")


# ---------------------------------------------------------------- contrôles en ligne

def telecharger(url):
    for essai in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=30) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 404:  # l'API répond 404 si aucun identifiant du lot n'existe
                return "[]"
            erreur = e
        except OSError as e:
            erreur = e
        time.sleep(2 * essai + 1)
    raise SourceMuette(f"{url.split('?')[0]} : {erreur}")


def noms_api(genre, ids):
    ids = sorted(ids)
    urls = [f"{API}{genre}?lang=fr&ids=" + ",".join(map(str, ids[i:i + LOT])) for i in range(0, len(ids), LOT)]
    return {e["id"]: plat(e["name"]) for u in urls for e in json.loads(telecharger(u))}


def controler_en_ligne(tout):
    """tout : [(dossier, données, dire)]"""
    def ids(champ):
        return {e["id"] for _, d, _ in tout for e in d.get(champ) or [] if e["id"] is not None}

    with ThreadPoolExecutor(5) as p:
        succes, objets = p.submit(noms_api, "achievements", ids("succes")), p.submit(noms_api, "items", ids("killproof_items"))
        raids = p.submit(telecharger, API + "raids?ids=all")
        cats = p.submit(telecharger, API + "achievements/categories?ids=all&lang=fr")
        boss = p.submit(telecharger, BOSS_IDS)
        succes, objets, boss = {**HORS_API, **succes.result()}, objets.result(), boss.result()
        raids, cats = json.loads(raids.result()), json.loads(cats.result())
    combats = {e["id"] for r in raids for w in r["wings"] for e in w["events"]}
    connus = {int(n) for n in re.findall(r"^(\d+)\s*-", boss, re.M)}
    if {b for _, d, _ in tout for b in d.get("boss_ids") or []} - connus:
        connus |= {int(n) for n in re.findall(r"^\s*\w+ = (\d+),", telecharger(ELITE_INSIGHTS), re.M)}
    categorie = {}
    for c in cats:
        for a in c["achievements"]:
            categorie[a if isinstance(a, int) else a["id"]] = c["name"]

    groupes = {}  # catégorie -> aile, fractale ou extension
    for dossier, d, dire in tout:
        chemin = dossier.relative_to(FICHES).parts
        for champ, noms in (("succes", succes), ("killproof_items", objets)):
            for e in d.get(champ) or []:
                if e["id"] is None:
                    continue
                if e["id"] not in noms:
                    dire(f"{champ} : {e['id']} ({e['nom']}) n'existe pas dans l'API")
                elif noms[e["id"]].casefold() != plat(e["nom"]).casefold():
                    dire(f"{champ} : {e['id']} s'appelle « {noms[e['id']]} », pas « {e['nom']} »")
                elif champ == "succes" and e["id"] in categorie:
                    groupes.setdefault(chemin[:2], {}).setdefault(categorie[e["id"]], []).append((e, dire))
        if d.get("raid_id") is not None and d["raid_id"] not in combats:
            dire(f"raid_id inconnu de l'API : {d['raid_id']}")
        for b in d.get("boss_ids") or []:
            if b not in connus:
                dire(f"boss_ids : {b} inconnu de dps.report et d'Elite Insights")
    controler_categories(groupes)


def controler_categories(groupes):
    """Repère un homonyme : son succès est dans la catégorie d'une autre aile ou fractale (« Brise-glace »)."""
    principale = {g: max(c, key=lambda n: len(c[n])) for g, c in groupes.items()}
    for g, c in groupes.items():
        for nom, liste in c.items():
            if g[0] == "strikes":
                # Two strike folders may share a main category: Old Lion's Court is filed under End of Dragons.
                suspect = nom != principale[g] and nom in principale.values()
            else:
                suspect = nom != principale[g] or any(p == nom for autre, p in principale.items() if autre != g)
            if suspect:
                for e, dire in liste:
                    dire(f"succes : {e['id']} ({e['nom']}) est dans la catégorie « {nom} » : homonyme ?")


def main():
    p = argparse.ArgumentParser(description="Vérifie les donnees.json des fiches ; n'affiche que les erreurs.")
    p.add_argument("--hors-ligne", action="store_true", help="contrôle la forme et les tableaux, pas les identifiants")
    a = p.parse_args()
    erreurs, tout, lus, places = [], [], {}, {}
    for page, boss in pages():
        chemin = page.parent / "donnees.json"

        def dire(message, ou=chemin.relative_to(RACINE).as_posix()):
            erreurs.append(f"{ou} : {message}")

        if not chemin.is_file():
            if boss or noms_du_tableau(page.read_text(encoding="utf-8")):
                dire("fichier absent")
            continue
        d = lire(chemin, dire)
        if d is None:
            continue
        controler_forme(d, boss, page.relative_to(FICHES).parts[0] == "raids", dire)
        controler_null(d, page.parent, dire)
        controler_page(page, d, lus.get(page.parent.parent), dire)
        for e in d.get("succes") or []:
            if e["id"] is not None and e["id"] in places:
                dire(f"succès {e['id']} ({e['nom']}) déjà dans {places[e['id']]}")
            places.setdefault(e["id"], chemin.relative_to(RACINE).as_posix())
        lus[page.parent] = d
        tout.append((page.parent, d, dire))
    code = 0
    if not a.hors_ligne:
        try:
            controler_en_ligne(tout)
        except SourceMuette as e:
            print(f"Identifiants non vérifiés, source injoignable : {e}", file=sys.stderr)
            code = 2
    for e in erreurs:
        print(e)
    return 1 if erreurs else code


if __name__ == "__main__":
    sys.exit(main())
