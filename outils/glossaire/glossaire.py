#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Glossaire français-anglais de Guild Wars 2, interrogé terme par terme.

    python3 outils/glossaire/glossaire.py "Magic Storm" Célérité toughness
    python3 outils/glossaire/glossaire.py --extrait outils/extracteur-wiki/extraits/aile1-vale-guardian.md
    python3 outils/glossaire/glossaire.py --ajouter "Seeker" "Fureteur" --statut officiel --preuve skill:31886

Noms de l'API officielle, puis termes choisis pour le projet (termes.json).
Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import difflib
import json
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ICI = Path(__file__).resolve().parent
ICONES = ICI.parent / "recuperateur-icones"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ICONES))
import recuperer_icones as api  # noqa: E402  (outil 2 : accès à l'API et index des noms)

COMPLEMENTS = ICI / "complements.json"
TERMES = ICI / "termes.json"

STATUTS = {"officiel": "OFFICIEL", "wiki": "NON OFFICIEL, wiki français",
           "usage": "NON OFFICIEL, usage des joueurs", "proposition": "NON OFFICIEL, traduction du projet"}
# Ordre d'affichage quand un même nom désigne plusieurs choses.
ORDRE = ("effet", "skill", "trait", "profession", "specialisation", "libellé", "carte", "boss",
         "miniature", "monnaie", "maîtrise", "catégorie de succès", "succès", "titre")
MAX_PHRASES = 2


# ---------------------------------------------------------------- données

def sans_balises(texte):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", texte or "")).strip()


def cle(texte):
    texte = re.sub(r"\s*:\s*", ": ", api.norme(texte))
    return texte.strip(' "«».,;')


def construire_complements():
    """Ce que l'index de l'outil 2 ne contient pas : autres noms, libellés et phrases bilingues de l'API."""
    noms, phrases, libelles = [], [], defaultdict(Counter)
    for ressource, genre in (("skills", "skill"), ("traits", "trait"), ("maps", "carte"), ("minis", "miniature"),
                             ("currencies", "monnaie"), ("masteries", "maîtrise"),
                             ("achievements/categories", "catégorie de succès"),
                             ("achievements", "succès"), ("titles", "titre")):
        with ThreadPoolExecutor(2) as equipe:
            liste_en, liste_fr = equipe.map(lambda langue: api.api_liste(ressource, langue), ("en", "fr"))
        francais = {e["id"]: e for e in liste_fr}
        for en in liste_en:
            fr = francais.get(en["id"], {})
            source = f"{genre}:{en['id']}"
            nom_en, nom_fr = en.get("name") or "", fr.get("name") or ""
            if nom_en and nom_fr:
                if genre not in ("skill", "trait") or not en.get("icon"):  # les autres sont déjà dans l'index
                    noms.append([genre, en["id"], nom_en, nom_fr])
                # Noms d'ennemis : l'API ne les donne qu'à travers les primes de raid et les miniatures.
                for genre_derive, motif_en, motif_fr in (
                        ("boss", r"Raid (?:Bounty|Mentor): (.+)", r"(?:Prime|Mentor) de raid\s*: (.+)"),
                        ("miniature", r"Mini (.+)", r"Mini-(.+)")):
                    a, b = re.fullmatch(motif_en, nom_en), re.fullmatch(motif_fr, nom_fr)
                    if a and b:
                        noms.append([genre_derive, source, a[1], b[1][:1].upper() + b[1][1:]])
            for champ in ("description", "requirement"):
                a, b = sans_balises(en.get(champ)), sans_balises(fr.get(champ))
                if a and b and a != b:
                    phrases.append([source, a, b])
            for champ in ("facts", "traited_facts"):
                a, b = en.get(champ) or [], fr.get(champ) or []
                if len(a) == len(b):
                    for x, y in zip(a, b):
                        if x.get("text") and y.get("text") and x.get("type") == y.get("type"):
                            libelles[x["text"]][y["text"]] += 1
    for en, formes in libelles.items():
        # L'API laisse des libellés en anglais : la forme traduite l'emporte dès qu'elle existe.
        traduites = {f: n for f, n in formes.items() if f != en}
        if traduites:
            noms.append(["libellé", None, en, max(traduites, key=traduites.get)])
    if not noms or not phrases:
        raise api.Injoignable("api.guildwars2.com a répondu sans données")
    donnees = {"date": date.today().isoformat(), "noms": noms, "phrases": phrases}
    api.ecrire(COMPLEMENTS, json.dumps(donnees, ensure_ascii=False, separators=(",", ":")).encode())
    return donnees


class Glossaire:
    def __init__(self, actualiser=False):
        index = None if actualiser else api.lire_json(api.INDEX, None)
        self.index = index or api.construire_index()
        complements = None if actualiser else api.lire_json(COMPLEMENTS, None)
        self.complements = complements or construire_complements()
        self.termes = api.lire_json(TERMES, [])
        self.phrases = self.complements["phrases"]
        self.noms = defaultdict(list)   # clé -> [(genre, source, en, fr)]
        for e in self.index["entrees"]:
            self.noter(e["type"], e["id"], e["en"], e["fr"])
        for genre, numero, en, fr in self.complements["noms"]:
            self.noter(genre, numero, en, fr)
        self.choix = defaultdict(list)  # clé -> termes du projet
        for t in self.termes:
            for nom in {cle(n) for n in (t["en"], t["fr"], *t.get("alias", [])) if n}:
                self.choix[nom].append(t)

    def noter(self, genre, numero, en, fr):
        source = numero if isinstance(numero, str) and ":" in numero else (
            f"{genre}:{numero}" if numero is not None else f"{genre}:{en}")
        for nom in {cle(en), cle(fr)} - {""}:
            self.noms[nom].append((genre, source, en, fr))

    # ------------------------------------------------------------ recherche

    def noms_api(self, nom):
        """Traductions officielles : [(en, fr, genre, sources)], une ligne par traduction."""
        groupes = {}
        for genre, source, en, fr in self.noms.get(cle(nom), []):
            groupe = groupes.setdefault((cle(en), cle(fr)), [en, fr, genre, []])
            groupe[3].append(source)
            if ORDRE.index(genre) < ORDRE.index(groupe[2]):
                groupe[:3] = en, fr, genre
        for groupe in groupes.values():
            groupe[3].sort(key=lambda s: ORDRE.index(s.split(":")[0]) if s.split(":")[0] in ORDRE else 99)
        return sorted(groupes.values(), key=lambda g: ORDRE.index(g[2]))

    def dans_phrases(self, nom):
        """Phrases de l'API contenant le terme, dans l'une des deux langues ; les plus courtes d'abord."""
        nom = nom.strip()
        if len(nom) < 3:
            return []
        motif = re.compile(r"(?<!\w)" + re.escape(nom) + r"(?!\w)", re.I)
        trouvees = {}
        for source, en, fr in self.phrases:
            texte = en if motif.search(en) else fr if motif.search(fr) else None
            if texte:
                exact = nom in texte  # « Seeker » le monstre avant « seeker » le nom commun
                trouvees.setdefault((en, fr), (not exact, len(en), source, en, fr))
        return [t[2:] for t in sorted(trouvees.values())]

    def chercher(self, nom, singulier=True):
        """Renvoie (termes du projet, noms de l'API) ; essaie le singulier si le pluriel est inconnu."""
        termes, noms = self.choix.get(cle(nom), []), self.noms_api(nom)
        if not termes and not noms and singulier and re.search(r"[^s]s$", nom):
            return self.chercher(nom[:-1], False)
        return termes, noms

    def preuve_valable(self, terme):
        """Vrai si le nom ou la phrase cités contiennent bien le terme dans les deux langues."""
        preuve = terme.get("preuve", "")
        anglais = [cle(n) for n in (terme["en"], *terme.get("alias", []))]
        textes = [(en, fr) for source, en, fr in self.phrases if source == preuve]
        textes += [(en, fr) for groupe in self.noms.values() for _, source, en, fr in groupe if source == preuve]
        return any(contient(fr, cle(terme["fr"])) and any(contient(en, a) for a in anglais) for en, fr in textes)

    def proches(self, nom):
        connus = {**{c: v[0][2] if cle(v[0][2]) == c else v[0][3] for c, v in self.noms.items()},
                  **{c: v[0]["en"] for c, v in self.choix.items()}}
        return [connus[c] for c in difflib.get_close_matches(cle(nom), connus, 3, 0.8)]


def contient(texte, mot):
    return re.search(r"(?<!\w)" + re.escape(mot) + r"(?!\w)", cle(texte)) is not None


# ---------------------------------------------------------------- affichage

def ligne_terme(t):
    if not t["fr"]:
        ligne = f"{t['en']} | (garder l'anglais) | NON OFFICIEL, sans nom français connu"
    else:
        ligne = f"{t['en']} | {t['fr']} | {STATUTS[t['statut']]}"
    if t.get("preuve"):
        ligne += f" ({t['preuve']})"
    return ligne + (f" | {t['note']}" if t.get("note") else "")


def ligne_nom(groupe):
    en, fr, _, sources = groupe
    autres = f" et {len(sources) - 1} autre(s)" if len(sources) > 1 else ""
    ligne = f"{en} | {fr} | OFFICIEL ({sources[0]}{autres})"
    return ligne + (" | identique à l'anglais : nom propre, ou non traduit dans l'API" if en == fr else "")


def repondre(g, nom, phrases, limite=5):
    """Affiche la réponse pour un terme ; renvoie False s'il est introuvable."""
    termes, noms = g.chercher(nom)
    for t in termes:
        print(ligne_terme(t))
    vus = {(cle(t["en"]), cle(t["fr"])) for t in termes}
    noms = [n for n in noms if (cle(n[0]), cle(n[1])) not in vus]
    for groupe in noms[:limite]:
        print(ligne_nom(groupe))
    if len(noms) > limite:
        print(f"  … et {len(noms) - limite} autre(s) traduction(s), voir --tout")
    connu = bool(termes or noms)
    if phrases or not connu:
        trouvees = g.dans_phrases(nom)
        if not connu:
            print(f"{nom} | ? | " + ("PAS DE NOM OFFICIEL, mais des phrases officielles l'emploient" if trouvees
                                     else "INTROUVABLE dans l'API : ne pas traduire sans le signaler"))
        for source, en, fr in trouvees[:MAX_PHRASES]:
            print(f"  {source}\n    EN : {raccourcir(en, nom)}\n    FR : {raccourcir(fr, nom)}")
        if not connu and not trouvees:
            proches = g.proches(nom)
            if proches:
                print("  noms proches : " + ", ".join(proches))
    return connu


def raccourcir(texte, nom, taille=240):
    if len(texte) <= taille:
        return texte
    m = re.search(re.escape(nom), texte, re.I)
    debut = max(0, m.start() - taille // 2) if m else 0
    return ("…" if debut else "") + texte[debut:debut + taille] + ("…" if debut + taille < len(texte) else "")


def termes_extrait(texte):
    """Noms mis en évidence dans un extrait de l'outil 1 : gras, titres et [skills] de GuildJen."""
    texte = re.split(r"^## (?:Images|Sources)", texte, maxsplit=1, flags=re.M)[0]
    trouves = re.findall(r"\*\*(.+?)\*\*", texte) + re.findall(r"^#+ (.+)$", texte, re.M)
    trouves += re.findall(r"\[([^\]\n*]+)\](?!\()", texte)
    noms = {}
    for brut in trouves:
        for nom in re.split(r"\s+[–—-]\s+|\s*/\s*", brut):
            nom = re.sub(r"\s*\([^)]*\)|\s+Skills$", "", nom).strip(" .:,–—-")
            nom = re.sub(r"^Special Mechanic ", "", nom)
            if 2 < len(nom) and len(nom.split()) <= 4 and not re.search(r"\d|%", nom):
                noms.setdefault(cle(nom), nom)
    return texte, list(noms.values())


def traiter_extrait(g, chemin):
    texte, noms = termes_extrait(chemin.read_text(encoding="utf-8"))
    # Les termes du projet comptent aussi quand ils sont cités dans le texte, sans mise en évidence.
    corps = cle(texte)
    noms += [t["en"] for t in g.termes if re.search(r"(?<!\w)" + re.escape(cle(t["en"])) + r"s?(?!\w)", corps)]
    officiels, autres, inconnus = {}, {}, []
    for nom in noms:
        termes, trouves = g.chercher(nom)
        if termes:
            for t in termes:
                (officiels if t["statut"] == "officiel" else autres)[ligne_terme(t)] = None
        elif trouves:
            for groupe in trouves[:3]:
                officiels[ligne_nom(groupe)] = None
        else:
            phrases = g.dans_phrases(nom)
            inconnus.append(nom + (f" (employé dans {phrases[0][0]})" if phrases else ""))
    for titre, lignes in (("Officiels", officiels), ("Non officiels, à signaler dans la fiche", autres)):
        print(f"## {titre} ({len(lignes)})")
        print("\n".join(sorted(lignes, key=api.norme)) or "aucun")
        print()
    print(f"## Sans entrée ({len(inconnus)}) : simple texte en gras, ou terme à ajouter")
    print(" ; ".join(inconnus) or "aucun")


# ---------------------------------------------------------------- termes du projet

def ajouter(g, a):
    en, fr = (x.strip() for x in a.ajouter)
    terme = {"en": en, "fr": fr, "statut": a.statut}
    if a.alias:
        terme["alias"] = a.alias
    if a.preuve:
        terme["preuve"] = a.preuve
    if a.note:
        terme["note"] = a.note
    if not en:
        raise api.Erreur("nom anglais vide")
    if a.statut == "officiel" and not g.preuve_valable(terme):
        raise api.Erreur("un terme officiel demande une --preuve (ex. skill:31886) dont le nom ou la phrase "
                         "contient le terme dans les deux langues")
    liste = api.lire_json(TERMES, [])  # relu ici : un autre thread a pu le compléter
    existant = [t for t in liste if cle(t["en"]) == cle(en)]
    if existant and not a.remplacer:
        raise api.Erreur(f"déjà présent : {ligne_terme(existant[0])} ; ajouter --remplacer pour le changer")
    liste = [t for t in liste if cle(t["en"]) != cle(en)] + [terme]
    enregistrer(liste)
    print("Enregistré : " + ligne_terme(terme))


def enregistrer(liste):
    liste.sort(key=lambda t: cle(t["en"]))
    api.ecrire(TERMES, ("[\n" + ",\n".join(json.dumps(t, ensure_ascii=False) for t in liste) + "\n]\n").encode())


def controler(g):
    """Vérifie termes.json : statuts, doublons et preuves."""
    fautes = []
    for nom, n in Counter(cle(t["en"]) for t in g.termes).items():
        if n > 1:
            fautes.append(f"{nom} : en double")
    for t in g.termes:
        if t["statut"] not in STATUTS:
            fautes.append(f"{t['en']} : statut inconnu « {t['statut']} »")
        elif t["statut"] == "officiel" and not g.preuve_valable(t):
            fautes.append(f"{t['en']} : la preuve {t.get('preuve', '(absente)')} ne contient pas « {t['fr']} »")
    officiels = sum(t["statut"] == "officiel" for t in g.termes)
    print(f"API : {len(g.index['entrees']) + len(g.complements['noms'])} noms et {len(g.phrases)} phrases "
          f"(index du {g.index['date']}, compléments du {g.complements['date']})")
    print(f"Termes du projet : {len(g.termes)}, dont {officiels} officiels avec preuve")
    print("\n".join("Faute : " + f for f in fautes) or "Aucune faute")
    return 1 if fautes else 0


def main():
    p = argparse.ArgumentParser(description="Noms officiels de Guild Wars 2 en français et en anglais.")
    p.add_argument("noms", nargs="*", help="terme français ou anglais, sans tenir compte des accents ni des majuscules")
    p.add_argument("--phrases", action="store_true", help="montre aussi le terme dans des phrases officielles")
    p.add_argument("--tout", action="store_true", help="toutes les traductions d'un nom, sans limite")
    p.add_argument("--chercher", metavar="TEXTE", help="liste les noms qui contiennent ce texte (30 au plus)")
    p.add_argument("--extrait", type=Path, metavar="FICHIER", help="passe en revue les termes d'un extrait de l'outil 1")
    p.add_argument("--ajouter", nargs=2, metavar=("EN", "FR"), help="enregistre un terme du projet (FR vide : \"\")")
    p.add_argument("--statut", choices=STATUTS, default="proposition", help="avec --ajouter (défaut : proposition)")
    p.add_argument("--preuve", metavar="SOURCE", help="avec --ajouter : source dans l'API, ex. skill:31886")
    p.add_argument("--note", help="avec --ajouter : précision affichée avec le terme")
    p.add_argument("--alias", action="append", help="avec --ajouter : autre forme reconnue ; répétable")
    p.add_argument("--remplacer", action="store_true", help="avec --ajouter : change un terme existant")
    p.add_argument("--controler", action="store_true", help="vérifie termes.json et ses preuves")
    p.add_argument("--actualiser", action="store_true", help="relit toute l'API, à faire après une mise à jour du jeu")
    a = p.parse_args()
    if not (a.noms or a.chercher or a.extrait or a.ajouter or a.controler or a.actualiser):
        p.error("indiquer un terme, --chercher, --extrait, --ajouter, --controler ou --actualiser")
    g = Glossaire(a.actualiser)
    code = 0
    if a.ajouter:
        ajouter(g, a)
    if a.controler or a.actualiser:
        code = controler(g)
    if a.chercher:
        mot = cle(a.chercher)
        lignes = {ligne_terme(t): None for c, ts in g.choix.items() if mot in c for t in ts}
        for nom in g.noms:
            if mot in nom:
                lignes.update((ligne_nom(n), None) for n in g.noms_api(nom))
        print("\n".join(list(lignes)[:30]))
        print(f"{len(lignes)} résultat(s)" + (", 30 affichés" if len(lignes) > 30 else ""))
    if a.extrait:
        traiter_extrait(g, a.extrait)
    introuvables = [n for n in a.noms if not repondre(g, n, a.phrases, 1000 if a.tout else 5)]
    return 1 if introuvables else code


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (api.Erreur, OSError) as e:
        sys.exit(f"Erreur : {e}")
