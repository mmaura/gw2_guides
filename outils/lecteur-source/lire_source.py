#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Lit une page des wikis de Guild Wars 2 ou d'un guide, garde le texte complet hors du dépôt et n'affiche que l'utile.

    python3 outils/lecteur-source/lire_source.py MAMA                              # wiki anglais
    python3 outils/lecteur-source/lire_source.py "fr:Singularité de Gardebrume"    # wiki fr, de ou es
    python3 outils/lecteur-source/lire_source.py https://… --section MAMA
    python3 outils/lecteur-source/lire_source.py MAMA https://… --chercher miasma --chercher "defiance|breakbar"

Ce qui n'est pas affiché est toujours annoncé. Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import hashlib
import json
import re
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

AGENT = "Mozilla/5.0 (compatible; gw2-doc-lecteur/1.0)"
DOSSIER = Path(tempfile.gettempdir()) / "gw2-sources"
WIKIS = {"en": "wiki", "fr": "wiki-fr", "de": "wiki-de", "es": "wiki-es"}
DUREE_CACHE = 24 * 3600
PEU_DE_TEXTE = 600  # en dessous, la page web est sans doute construite par du JavaScript


class Erreur(Exception):
    pass


def cle(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", s).strip()


def telecharger(url):
    """Renvoie (texte, adresse finale)."""
    demande = urllib.request.Request(url, headers={"User-Agent": AGENT})
    for essai in range(2):
        try:
            with urllib.request.urlopen(demande, timeout=25) as r:
                return r.read().decode(r.headers.get_content_charset() or "utf-8", "replace"), r.geturl()
        except urllib.error.HTTPError as e:
            if e.code < 500 or essai:
                raise Erreur(f"le site répond {e.code}")
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if essai:
                raise Erreur(f"page inaccessible ({e})")
        time.sleep(1)


class Page(HTMLParser):
    """Texte d'une page web : titres en « ## », une ligne par paragraphe, nom des icônes entre crochets."""
    IGNORES = {"script", "style", "svg", "noscript", "template"}
    BLOCS = {"p", "div", "li", "tr", "br", "section", "article", "table", "ul", "ol", "blockquote", "figure"}

    def __init__(self):
        super().__init__()
        self.lignes, self.tampon, self.ignore, self.titre, self.perdues = [], [], 0, 0, 0

    def vider(self):
        t = re.sub(r"\s+", " ", "".join(self.tampon)).strip()
        self.tampon = []
        if self.titre:
            t = re.sub(r"\s*\[icône non lue\]", "", t)
        if t:
            self.lignes.append("#" * self.titre + " " + t if self.titre else t)

    def icone(self, a):
        """Nom d'une icône que le site remplit en JavaScript : sans cela, le mot disparaîtrait de la phrase."""
        if a.get("objid"):  # Hardstuck
            return a["objid"]
        if a.get("data-armory-ids"):  # Snow Crows
            return f"{a.get('data-armory-embed', 'icône')} {a['data-armory-ids']}"
        if "Spinner-module_root" in (a.get("class") or ""):  # Discretize : nom absent de la page
            self.perdues += 1
            return "icône non lue"
        return a.get("data-label")  # légende d'image

    def handle_starttag(self, nom, attrs):
        if nom not in self.IGNORES and not self.ignore:
            t = self.icone(dict(attrs))
            if t:
                self.tampon.append(f" [{t}] ")
        if nom in self.IGNORES:
            self.ignore += 1
        elif not self.ignore:
            if re.fullmatch(r"h[1-6]", nom):
                self.vider()
                self.titre = int(nom[1])
            elif nom in self.BLOCS and not self.titre:
                self.vider()
                if nom == "li":
                    self.tampon.append("- ")
            elif nom in ("td", "th"):
                self.tampon.append(" | ")
            elif nom == "img":
                a = dict(attrs)
                t = (a.get("alt") or a.get("title") or "").strip()
                if t:
                    self.tampon.append(f" [{t}] ")

    def handle_endtag(self, nom):
        if nom in self.IGNORES:
            self.ignore = max(0, self.ignore - 1)
        elif not self.ignore:
            if re.fullmatch(r"h[1-6]", nom):
                self.vider()
                self.titre = 0
            elif nom in self.BLOCS and not self.titre:
                self.vider()

    def handle_data(self, texte):
        if not self.ignore:
            self.tampon.append(texte)


def lire_wiki(langue, titre):
    base = f"https://{WIKIS[langue]}.guildwars2.com"
    options = {"action": "query", "format": "json", "prop": "revisions", "rvprop": "content|ids|timestamp",
               "redirects": 1, "titles": titre}
    d = json.loads(telecharger(f"{base}/api.php?" + urllib.parse.urlencode(options))[0])
    page = next(iter(d.get("query", {}).get("pages", {}).values()), {})
    if not page.get("revisions"):
        q = {"action": "query", "format": "json", "list": "search", "srlimit": 5, "srsearch": titre}
        r = json.loads(telecharger(f"{base}/api.php?" + urllib.parse.urlencode(q))[0])
        proches = [x["title"] for x in r.get("query", {}).get("search", [])]
        raise Erreur(f"page absente du wiki {langue}" + (" ; pages proches : " + ", ".join(proches) if proches else ""))
    rev, notes = page["revisions"][0], []
    if page["title"] != titre:
        notes.append(f"titre réel : {page['title']}")
    texte = re.sub(r"(?s)<!--.*?-->", "", rev["*"])
    texte = re.sub(r"(?m)^#+(?=[^#])", "1.", texte)  # listes numérotées, à ne pas confondre avec nos titres
    texte = re.sub(r"(?m)^(={2,6})\s*(.*?)\s*\1\s*$", lambda m: "#" * len(m[1]) + " " + m[2], texte)
    return texte, f"wiki {langue}, révision {rev['revid']} du {rev['timestamp'][:10]}", notes


def lire_web(url):
    contenu, finale = telecharger(url)
    p = Page()
    p.feed(contenu)
    p.vider()
    texte, notes = "\n".join(p.lignes), []
    a, b = urllib.parse.urlparse(url), urllib.parse.urlparse(finale)
    if (a.netloc, a.path.rstrip("/")) != (b.netloc, b.path.rstrip("/")):
        notes.append(f"ATTENTION, redirigé vers {finale} : vérifier que c'est la bonne page")
    if len(texte) < PEU_DE_TEXTE:
        notes.append("ATTENTION, presque pas de texte : page sans doute construite en JavaScript")
    if p.perdues:
        notes.append(f"{p.perdues} « [icône non lue] » : la page ne donne pas leur nom, le lire en ligne si la phrase compte")
    dates = re.findall(r'"(?:dateModified|article:modified_time)"\s*(?::|content=)\s*"(\d{4}-\d\d-\d\d)', contenu)
    return texte, "page web" + (f", modifiée le {dates[0]}" if dates else ""), notes


def lire(source, actualiser):
    """Renvoie (texte, provenance, remarques, fichier du texte complet)."""
    m = re.match(r"https?://(wiki(?:-fr|-de|-es)?)\.guildwars2\.com/wiki/([^?#]+)", source)
    if m:
        langue, titre = m[1][5:] or "en", urllib.parse.unquote(m[2]).replace("_", " ")
    elif re.match(r"https?://", source):
        langue = titre = None
    else:
        m = re.match(r"(en|fr|de|es):(.+)", source)
        langue, titre = (m[1], m[2].strip()) if m else ("en", source)
    ident = f"{langue}:{titre}" if langue else source
    nom = re.sub(r"[^a-z0-9]+", "-", cle(ident)).strip("-")[-60:] + "-" + hashlib.sha1(ident.encode()).hexdigest()[:8]
    fichier, infos = DOSSIER / f"{nom}.txt", DOSSIER / f"{nom}.json"
    if not actualiser and fichier.exists() and infos.exists() and time.time() - infos.stat().st_mtime < DUREE_CACHE:
        i = json.loads(infos.read_text(encoding="utf-8"))
        return fichier.read_text(encoding="utf-8"), i["provenance"], i["notes"], fichier
    texte, provenance, notes = lire_wiki(langue, titre) if langue else lire_web(source)
    texte = re.sub(r"\n\s*\n+", "\n\n", texte).strip()
    DOSSIER.mkdir(parents=True, exist_ok=True)
    fichier.write_text(texte, encoding="utf-8")
    infos.write_text(json.dumps({"provenance": provenance, "notes": notes}, ensure_ascii=False), encoding="utf-8")
    return texte, provenance, notes, fichier


def decouper(lignes):
    """Liste de (niveau, titre, première ligne, ligne après la fin sans les sous-sections)."""
    secs = [[0, "(début)", 0, 0]]
    for n, l in enumerate(lignes):
        m = re.match(r"(#{1,6}) (.+)", l)
        if m:
            secs.append([len(m[1]), m[2], n, 0])
    for i, s in enumerate(secs):
        s[3] = secs[i + 1][2] if i + 1 < len(secs) else len(lignes)
    return [tuple(s) for s in secs if s[3] > s[2]]


def branche(secs, i):
    """Indices de la section i et de ses sous-sections."""
    j = i + 1
    while j < len(secs) and secs[i][0] and secs[j][0] > secs[i][0]:
        j += 1
    return range(i, j)


def poids(lignes, s):
    return sum(len(l) + 1 for l in lignes[s[2]:s[3]])


def sommaire(lignes, secs):
    return [f"{'  ' * max(0, s[0] - 1)}{s[1]} (ligne {s[2] + 1}, {poids(lignes, s)} car.)" for s in secs]


def choisir(lignes, secs, demandes):
    """Numéros des lignes des sections demandées, et demandes sans résultat."""
    gardees, absentes = set(), []
    for d in demandes:
        exact = [i for i, s in enumerate(secs) if cle(s[1]) == cle(d)]
        trouves = exact or [i for i, s in enumerate(secs) if cle(d) in cle(s[1])]
        if not trouves:
            absentes.append(d)
        for i in trouves:
            for j in branche(secs, i):
                gardees.update(range(secs[j][2], secs[j][3]))
    return gardees, absentes


def chercher(lignes, permises, termes, contexte):
    gardees, comptes = set(), {}
    for t in termes:
        try:
            motif = re.compile(cle(t))
        except re.error as e:
            raise Erreur(f"recherche « {t} » invalide : {e}")
        touches = [n for n in sorted(permises) if motif.search(cle(lignes[n]))]
        comptes[t] = len(touches)
        for n in touches:
            gardees.update(x for x in range(n - contexte, n + contexte + 1) if x in permises)
    return gardees, comptes


def afficher(source, resultat, a):
    texte, provenance, notes, fichier = resultat
    lignes = texte.split("\n")
    secs = decouper(lignes)
    print(f"=== {source}\n{provenance} ; {len(texte)} caractères, {len(lignes)} lignes\ntexte complet : {fichier}")
    for n in notes:
        print(f"! {n}")
    permises, echec = set(range(len(lignes))), False
    if a.section:
        permises, absentes = choisir(lignes, secs, a.section)
        for d in absentes:
            print(f"! section « {d} » introuvable")
            echec = True
    if a.chercher:
        permises, comptes = chercher(lignes, permises, a.chercher, a.contexte)
        for t, n in comptes.items():
            print(f"« {t} » : {n} ligne(s)" + (" ; essayer un synonyme ou lire le sommaire" if not n else ""))
            echec = echec or not n
    demande = bool(a.section or a.chercher)
    if a.sommaire or (not demande and len(texte) > a.max) or (demande and echec):
        print("Sommaire :")
        print("\n".join("  " + s for s in sommaire(lignes, secs)))
    if a.sommaire:
        print("(sommaire seul : aucun texte affiché)")
        return echec
    utiles = [n for n in sorted(permises) if lignes[n].strip()]
    reste, montrees, precedente, partielle = a.max, set(), None, 0
    section_de = {n: s[1] for s in secs for n in range(s[2], s[3])}
    derniere_section = None
    print("---")
    for n in utiles:
        if reste <= 0:
            break
        if section_de[n] != derniere_section and not lignes[n].startswith("#"):
            print(f"[{section_de[n]}]")
        elif precedente is not None and any(lignes[x].strip() for x in range(precedente + 1, n)):
            print("[…]")
        derniere_section, precedente = section_de[n], n
        l = lignes[n]
        if len(l) > reste:
            partielle = len(l) - reste
            l = l[:reste] + " […]"
        print(l)
        reste -= len(l) + 1
        montrees.add(n)
    print("---")
    oubli = [n for n in utiles if n not in montrees]
    if oubli or partielle:
        noms = list(dict.fromkeys(section_de[n] for n in oubli))
        print(f"COUPÉ par --max {a.max} : {sum(len(lignes[n]) for n in oubli) + partielle} caractères demandés non affichés"
              + (f", dans : {' ; '.join(noms)}" if noms else ""))
    if demande:
        hors = [s for s in secs if any(lignes[n].strip() for n in range(s[2] + (s[0] > 0), s[3]))
                and not any(n in permises for n in range(s[2] + (s[0] > 0), s[3]))]
        total = sum(poids(lignes, s) for s in hors)
        if hors:
            print(f"Non lu, car hors de la demande : {len(hors)} section(s), {total} caractères : " + " ; ".join(s[1] for s in hors))
        if a.chercher:
            print("Une recherche ne montre que les lignes trouvées : une mécanique nommée autrement peut manquer.")
    return echec


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("sources", nargs="+", help="titre du wiki anglais, « fr:Titre » (ou de:, es:), ou adresse complète")
    p.add_argument("--section", action="append", metavar="TITRE", help="seulement cette section et ses sous-sections ; répétable")
    p.add_argument("--chercher", action="append", metavar="TERME", help="seulement les lignes qui contiennent ce terme (« a|b » accepté) ; répétable")
    p.add_argument("--contexte", type=int, default=0, help="lignes à montrer autour de chaque ligne trouvée (0)")
    p.add_argument("--max", type=int, default=6000, help="caractères affichés au plus par source (6000)")
    p.add_argument("--sommaire", action="store_true", help="titres et tailles seulement")
    p.add_argument("--actualiser", action="store_true", help="ignorer la copie locale, gardée 24 h")
    a = p.parse_args()

    def essai(s):
        try:
            return lire(s, a.actualiser)
        except (Erreur, ValueError) as e:
            return e
    code = 0
    with ThreadPoolExecutor(4) as pool:
        for s, r in zip(a.sources, pool.map(essai, a.sources)):
            try:
                if isinstance(r, Exception):
                    raise r
                code = afficher(s, r, a) or code
            except (Erreur, ValueError) as e:
                print(f"=== {s}\nERREUR : {e}")
                code = 1
    return int(code)


if __name__ == "__main__":
    sys.exit(main())
