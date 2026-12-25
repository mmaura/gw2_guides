#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Vérifie une fiche de boss de raid, de strike ou de fractale CM et sa page de statut, sans rien modifier (sauf --maj).

    python3 outils/verificateur-fiche/verifier_fiche.py                      # toutes les fiches
    python3 outils/verificateur-fiche/verifier_fiche.py fiches/raids/aile1/gardien-de-la-vallee
    python3 outils/verificateur-fiche/verifier_fiche.py <fiche.md> --detail --maj

Contrôle les marques laissées par l'outil 4, les liens et les images, le plan du modèle, les images
obligatoires, le crédit ArenaNet, le vocabulaire, les nombres, les données personnelles et la page de statut.
Python 3.9+, sans dépendance. Voir LISEZMOI.md.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

RACINE = Path(__file__).resolve().parents[2]
FICHES = RACINE / "fiches"

ERREUR, ALERTE = "ERREUR", "ALERTE"
MARQUE = re.compile(r"\[À (RÉDIGER|VÉRIFIER|FOURNIR)\b[^\]]*\]")

# Plan du modèle (memoire/fiches-boss-de-raid.md). Chemin de titres -> obligatoire ?
# Les sections facultatives peuvent manquer ; leur absence n'est pas signalée.
PLAN = [
    (("Présentation",), True),
    (("Présentation", "Fiche rapide"), True),
    (("Présentation", "Résumé des trash / préliminaires"), False),
    (("Présentation", "Mécaniques clés à retenir"), True),
    (("Présentation", "Composition du groupe"), True),
    (("Présentation", "Composition du groupe", "Rôles de base"), True),
    (("Présentation", "Composition du groupe", "Rôles spécifiques"), True),
    (("Trash / préliminaires",), False),
    (("Trash / préliminaires", "Description"), False),
    (("Trash / préliminaires", "Skills"), False),
    (("Trash / préliminaires", "Stratégie"), False),
    (("Boss",), True),
    (("Boss", "Description"), True),
    (("Boss", "Skills"), True),
    (("Boss", "Déroulé par phase"), True),
    (("Boss", "Stratégie"), True),
    (("Boss", "Stratégie", "Consignes communes"), True),
    (("Boss", "Stratégie", "Consignes par rôle"), True),
    (("Boss", "Erreurs fréquentes"), True),
    (("Mode défi",), False),
    (("Mode défi", "Différences avec le mode normal"), False),
    (("Mode défi", "Adaptations de la stratégie"), False),
    (("Annexes",), True),
    (("Annexes", "Sous-groupes et builds conseillés"), True),
    (("Annexes", "Récompenses et succès"), True),
    (("Annexes", "Sources, crédits des images et date de mise à jour"), True),
]
# Sections qui doivent contenir au moins une image : (chemin, ce qui est attendu).
IMAGES_OBLIGATOIRES = [
    (("Présentation", "Fiche rapide"), "portrait du boss"),
    (("Présentation", "Composition du groupe"), "icônes des skills utiles"),
    (("Boss", "Description"), "vue de l'arène annotée"),
    (("Boss", "Skills"), "icône de chaque skill"),
    (("Boss", "Déroulé par phase"), "schéma de placement"),
    (("Annexes", "Sous-groupes et builds conseillés"), "icônes des spécialisations"),
    (("Annexes", "Récompenses et succès"), "icônes des récompenses et du succès"),
]
# Fractales (memoire/fiches-boss-de-fractale.md) : fiche écrite pour le mode défi, donc sans partie « Mode défi ».
_BUILDS = ("Annexes", "Sous-groupes et builds conseillés")
PLAN_FRACTALE = []
for _chemin, _obligatoire in PLAN:
    if _chemin[0] == "Mode défi":
        continue
    if _chemin == ("Trash / préliminaires",):
        PLAN_FRACTALE.append((("Présentation", "Préparation"), True))
    PLAN_FRACTALE.append((("Annexes", "Builds conseillés") if _chemin == _BUILDS else _chemin, _obligatoire))
    if _chemin == ("Boss", "Erreurs fréquentes"):
        PLAN_FRACTALE.append((("Boss", "Ce qui change par rapport au mode normal"), True))
IMAGES_FRACTALE = [(("Annexes", "Builds conseillés") if c == _BUILDS else c, a) for c, a in IMAGES_OBLIGATOIRES]
SECTIONS_STATUT = ["Images manquantes", "Références manquantes ou à vérifier",
                   "Points où les sources divergent", "Vocabulaire non officiel"]
# Termes à ne pas employer : (motif, correction). Voir memoire/outils.md et le glossaire.
INTERDITS = [
    (r"\bbarres? de défi\b(?!ance)", "« barre de défiance »"),
    (r"\bEuphorie\b", "« Alacrité » (nom de l'API, le wiki dit Euphorie)"),
]
PERSONNEL = [
    (r"(?:/home/|/Users/|[A-Za-z]:\\\\?Users\\)", "chemin propre à un ordinateur"),
    (r"file://", "lien file://"),
    (r"[\w.+-]+@[\w-]+\.[\w.]+", "adresse électronique"),
]
CREDIT = "Guild Wars 2, © ArenaNet, LLC"


def plat(texte):
    """Sans accents ni majuscules : « Dalles » -> « dalles »."""
    return "".join(c for c in unicodedata.normalize("NFD", texte) if unicodedata.category(c) != "Mn").lower()


class Rapport:
    def __init__(self, nom):
        self.nom = nom
        self.lignes = []  # (niveau, numéro de ligne ou None, fichier, message)

    def ajouter(self, niveau, message, ligne=None, fichier=None):
        self.lignes.append((niveau, ligne, fichier, message))

    def compte(self, niveau):
        return sum(1 for n, *_ in self.lignes if n == niveau)


# ---------------------------------------------------------------- lecture

def sans_code(lignes):
    """Remplace par des lignes vides le contenu des blocs ```…``` (exemples à ne pas contrôler)."""
    res, dans = [], False
    for l in lignes:
        if l.lstrip().startswith("```"):
            dans = not dans
            res.append("")
        else:
            res.append("" if dans else l)
    return res


def titres(lignes):
    """[(numéro, niveau, chemin)] ; le chemin est le tuple des titres de niveau 1 à n, hors titre de la fiche."""
    res, pile, premier = [], [], True
    for i, l in enumerate(lignes, 1):
        m = re.match(r"(#{1,6})\s+(.*?)\s*#*\s*$", l)
        if not m:
            continue
        niveau, texte = len(m.group(1)), m.group(2).strip()
        if niveau == 1 and premier:  # « # Nom (English name) » : titre de la fiche
            premier = False
            continue
        pile = pile[:niveau - 1] + [""] * max(0, niveau - 1 - len(pile)) + [texte]
        res.append((i, niveau, tuple(pile)))
    return res


def bloc(lignes, heads, chemin):
    """Lignes (numéro, texte) de la section `chemin`, sous-sections comprises."""
    for k, (i, niveau, c) in enumerate(heads):
        if c == chemin:
            fin = next((j for j, n, _ in heads[k + 1:] if n <= niveau), len(lignes) + 1)
            return [(n, lignes[n - 1]) for n in range(i + 1, fin)]
    return None


IMG = re.compile(r"<img\b[^>]*>|!\[[^\]]*\]\([^)]*\)", re.I)
LIEN = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def images(texte):
    """[(cible, alt)] des images d'une ligne : balises <img> et ![alt](cible)."""
    res = []
    for m in IMG.finditer(texte):
        t = m.group(0)
        if t.startswith("!"):
            alt, cible = re.match(r"!\[([^\]]*)\]\(([^)\s]+)", t).groups()
        else:
            src = re.search(r"\bsrc\s*=\s*[\"']([^\"']*)[\"']", t)
            a = re.search(r"\balt\s*=\s*[\"']([^\"']*)[\"']", t)
            cible, alt = (src.group(1) if src else ""), (a.group(1) if a else None)
        res.append((cible, alt))
    return res


def distant(cible):
    return re.match(r"[a-z][a-z0-9+.-]*:", cible, re.I) is not None


# ---------------------------------------------------------------- contrôles

def controler_cibles(r, lignes, dossier, fichier):
    """Liens et images : cibles locales existantes, images dans le dépôt, alt présent."""
    for n, l in enumerate(lignes, 1):
        for cible, alt in images(l):
            if not cible:
                r.ajouter(ERREUR, "image sans src", n, fichier)
                continue
            if distant(cible):
                r.ajouter(ERREUR, f"image hors du dépôt : {cible}", n, fichier)
                if "guildjen" in cible.lower():
                    r.ajouter(ERREUR, "capture GuildJen : tous droits réservés, ne pas la reprendre", n, fichier)
                continue
            verifier_local(r, cible, dossier, n, fichier, "image", "e")
            if alt is None or not alt.strip():
                r.ajouter(ALERTE, f"image sans texte alt : {cible}", n, fichier)
            nom = Path(cible).name.lower()
            if nom.startswith("schema") and "schéma" not in plat(alt or "").replace("schema", "schéma"):
                r.ajouter(ALERTE, f"le texte alt du schéma {nom} ne dit pas « schéma »", n, fichier)
        for m in LIEN.finditer(l):
            cible = m.group(1)
            if distant(cible):
                if cible.lower().startswith("file:"):
                    r.ajouter(ERREUR, f"lien local absolu : {cible}", n, fichier)
                continue
            if cible.startswith("#"):
                continue
            verifier_local(r, cible, dossier, n, fichier, "lien", "")


def verifier_local(r, cible, dossier, n, fichier, genre, e):
    chemin = unquote(cible.split("#")[0].split("?")[0])
    if not chemin:
        return
    if chemin.startswith("/") or re.match(r"[A-Za-z]:[\\/]", chemin):
        r.ajouter(ERREUR, f"{genre} absolu{e}, à rendre relati{'ve' if e else 'f'} : {cible}", n, fichier)
        return
    cible_abs = (dossier / chemin).resolve()
    if not cible_abs.exists():
        r.ajouter(ERREUR, f"{genre} cassé{e} : {cible}", n, fichier)
    elif RACINE not in cible_abs.parents and cible_abs != RACINE:
        r.ajouter(ERREUR, f"{genre} qui sort du dépôt : {cible}", n, fichier)


def controler_texte(r, lignes, fichier):
    """Vocabulaire interdit et données personnelles, hors adresses web."""
    for n, l in enumerate(lignes, 1):
        texte = re.sub(r"\]\([^)]*\)|\b(?:src|href)\s*=\s*[\"'][^\"']*[\"']|https?://\S+", " ", l)
        for motif, correction in INTERDITS:
            for m in re.finditer(motif, texte, re.I):
                r.ajouter(ERREUR, f"« {m.group(0)} » : écrire {correction}", n, fichier)
        for motif, sens in PERSONNEL:
            if re.search(motif, l):
                r.ajouter(ERREUR, f"donnée à ne pas publier : {sens}", n, fichier)


def controler_nombres(r, lignes, fichier):
    """Nombres de 4 chiffres ou plus non abrégés (1000 -> 1k), hors années, dates, liens, identifiants,
    révisions et points d'assistance (« 1000 points d'assistance » s'écrit en entier)."""
    for n, l in enumerate(lignes, 1):
        texte = re.sub(r"\]\([^)]*\)|<[^>]*>|https?://\S+|`[^`]*`|\b\w+:\d+\b|\d{1,2}/\d{1,2}/\d{4}"
                       r"|\b(?:révision|identifiant|id|n°)\s*\d+", " ", l, flags=re.I)
        for m in re.finditer(r"(?<![\w,.])\d{1,3}(?:[  ]\d{3})+(?![\w,])|(?<![\w,./-])\d{4,}(?![\w,])", texte):
            brut = m.group(0)
            if re.match(r"\s+points d['’]assistance\b", texte[m.end():]):  # succès « Mentor de raid »
                continue
            valeur = int(re.sub(r"\D", "", brut))
            if re.fullmatch(r"(19|20)\d\d", brut):  # année
                continue
            r.ajouter(ALERTE, f"nombre non abrégé : {brut} (écrire par exemple {abreger(valeur)})", n, fichier)


def abreger(n):
    """Comme l'outil 4 : 22021440 -> 22,02M ; 722579 -> 723k ; 2500 -> 2,5k."""
    if n < 999_500:
        texte, unite = (f"{n / 1000:.0f}" if n >= 100_000 else f"{n / 1000:.1f}"), "k"
    else:
        texte, unite = f"{n / 1e6:.2f}", "M"
    if "." in texte:
        texte = texte.rstrip("0").rstrip(".")
    return texte.replace(".", ",") + unite


def controler_plan(r, lignes, heads, fichier, plan):
    if not lignes or not lignes[0].startswith("# "):
        r.ajouter(ERREUR, "la fiche doit commencer par « # Nom français (nom anglais) »", 1, fichier)
    presents = {c: i for i, _, c in heads}
    attendus = [c for c, _ in plan]
    for chemin, obligatoire in plan:
        if chemin not in presents and obligatoire:
            r.ajouter(ERREUR, "section absente : " + " > ".join(chemin), None, fichier)
    # Ordre des sections connues.
    ordre = [(presents[c], c) for c in attendus if c in presents]
    precedent = None
    for i, c in sorted(ordre):
        rang = attendus.index(c)
        if precedent is not None and rang < precedent[0]:
            r.ajouter(ALERTE, f"section hors de l'ordre du modèle : {' > '.join(c)} "
                              f"(après {' > '.join(precedent[1])})", i, fichier)
        else:
            precedent = (rang, c)
    # Sections inconnues jusqu'au niveau 2 (le niveau 3 est libre : phases, sous-parties).
    for i, niveau, c in heads:
        if niveau <= 2 and c not in attendus:
            r.ajouter(ALERTE, f"section hors du modèle : {' > '.join(c)}", i, fichier)
    vus = {}
    for i, _, c in heads:
        if c in vus:
            r.ajouter(ALERTE, f"section en double : {' > '.join(c)} (déjà ligne {vus[c]})", i, fichier)
        vus.setdefault(c, i)


def controler_contenu(r, lignes, heads, fichier, obligatoires):
    for chemin, attendu in obligatoires:
        b = bloc(lignes, heads, chemin)
        if b is not None and not any(images(t) or MARQUE.search(t) for _, t in b):
            r.ajouter(ALERTE, f"aucune image dans {' > '.join(chemin)} : {attendu}", heads_ligne(heads, chemin), fichier)
    b = bloc(lignes, heads, ("Présentation", "Composition du groupe", "Rôles spécifiques"))
    if b is not None and not any(re.match(r"\s*\**Skills utiles", t) for _, t in b):
        r.ajouter(ERREUR, "Rôles spécifiques : la partie « Skills utiles » est indispensable",
                  heads_ligne(heads, ("Présentation", "Composition du groupe", "Rôles spécifiques")), fichier)
    b = bloc(lignes, heads, ("Annexes", "Sources, crédits des images et date de mise à jour"))
    texte = "\n".join(lignes)
    if CREDIT not in texte:
        r.ajouter(ERREUR, f"ligne de crédit absente : « {CREDIT} »", None, fichier)
    if b is not None and not any("Dernière mise à jour" in t for _, t in b):
        r.ajouter(ALERTE, "date de « Dernière mise à jour » absente des annexes", None, fichier)
    entete = "\n".join(lignes[:6])
    if not re.search(r"à jour au \S+ \S+ \d{4}", entete):
        r.ajouter(ALERTE, "en-tête sans date de mise à jour (« à jour au … »)", 1, fichier)
    if "statut.md" in entete:
        r.ajouter(ALERTE, "en-tête qui renvoie à la page de statut, absente du site : garder ce lien pour les annexes", 1, fichier)
    if "statut.md" not in texte:
        r.ajouter(ALERTE, "aucun lien vers la page de statut (dernière ligne des annexes)", None, fichier)


def section(lignes, nom):
    """Lignes (numéro, texte) de la première section dont le titre est `nom`, quel que soit son niveau."""
    heads = titres(lignes)
    chemin = next((c for _, _, c in heads if c[-1] == nom), None)
    return bloc(lignes, heads, chemin) if chemin else None


def heads_ligne(heads, chemin):
    return next((i for i, _, c in heads if c == chemin), None)


def termes_etoiles(lignes):
    """[(numéro, terme)] des mots suivis de \\* dans la fiche, hors « (\\*) » de l'en-tête."""
    res = []
    for n, l in enumerate(lignes, 1):
        texte = re.sub(r"<[^>]*>", " ", l).replace("**", "")
        for m in re.finditer(r"([\w’'-]+(?: [\w’'-]+)?)\\\*", texte):
            res.append((n, m.group(1)))
    return res


def controler_statut(r, fiche, lignes_fiche, marques, maj):
    statut = fiche.parent / "statut.md"
    if not statut.exists():
        r.ajouter(ERREUR, "page de statut absente : statut.md", None, statut.name)
        return
    texte = statut.read_text(encoding="utf-8")
    lignes = sans_code(texte.splitlines())
    controler_cibles(r, lignes, statut.parent, statut.name)
    controler_texte(r, lignes, statut.name)
    heads = {c[-1] for _, n, c in titres(lignes) if n == 2}
    for s in SECTIONS_STATUT:
        if s not in heads:
            r.ajouter(ERREUR, f"section absente de la page de statut : {s}", None, statut.name)
    if f"]({fiche.name})" not in texte:
        r.ajouter(ALERTE, f"la page de statut ne renvoie pas à {fiche.name}", None, statut.name)
    # Vocabulaire : chaque terme marqué d'un astérisque doit être expliqué.
    vocab = section(lignes, "Vocabulaire non officiel")
    if vocab is None:
        return controler_compteur(r, statut, texte, marques, maj)
    expliques = plat(" ".join(t.split("|")[1] for _, t in vocab if t.count("|") >= 3))
    deja = set()
    for n, terme in termes_etoiles(lignes_fiche):
        mots = plat(terme).split()
        if not any(singulier(m) in expliques for m in mots[-1:]) and terme not in deja:
            deja.add(terme)
            r.ajouter(ALERTE, f"« {terme}\\* » n'est pas dans le vocabulaire non officiel de statut.md", n, fiche.name)
    controler_compteur(r, statut, texte, marques, maj)


def controler_compteur(r, statut, texte, marques, maj):
    """Compteur de marques écrit par l'outil 4 dans la page de statut."""
    m = re.search(r"(\| \*\*Marques à traiter dans la fiche\*\* \| )(\d+)( \|)", texte)
    total = sum(marques.values())
    if m and int(m.group(2)) != total:
        if maj:
            statut.write_text(texte[:m.start(2)] + str(total) + texte[m.end(2):], encoding="utf-8")
            r.ajouter(ALERTE, f"compteur de marques mis à jour : {m.group(2)} -> {total}", None, statut.name)
        else:
            r.ajouter(ALERTE, f"compteur de marques périmé : {m.group(2)} écrit, {total} dans la fiche "
                              "(--maj pour le corriger)", None, statut.name)


def singulier(mot):
    return mot[:-1] if len(mot) > 3 and mot.endswith(("s", "x")) else mot


def verifier(fiche, maj=False):
    r = Rapport(fiche)
    brut = fiche.read_text(encoding="utf-8").splitlines()
    lignes = sans_code(brut)
    heads = titres(lignes)
    marques = {"RÉDIGER": [], "VÉRIFIER": [], "FOURNIR": []}
    for n, l in enumerate(lignes, 1):
        for m in MARQUE.finditer(l):
            marques[m.group(1)].append((n, m.group(0)))
    a_fournir = [(n, c) for n, l in enumerate(lignes, 1) for c, _ in images(l) if Path(c).name.startswith("a-fournir")]
    fractale = est_fractale(fiche.resolve().parent)
    controler_plan(r, lignes, heads, fiche.name, PLAN_FRACTALE if fractale else PLAN)
    controler_contenu(r, lignes, heads, fiche.name, IMAGES_FRACTALE if fractale else IMAGES_OBLIGATOIRES)
    controler_cibles(r, lignes, fiche.parent, fiche.name)
    controler_texte(r, lignes, fiche.name)
    controler_nombres(r, lignes, fiche.name)
    controler_statut(r, fiche, lignes, {k: len(v) for k, v in marques.items()}, maj)
    return r, marques, a_fournir


# ---------------------------------------------------------------- entrée

def est_fractale(dossier):
    """Dossier d'un boss de fractale : …/fractales/<fractale>/<boss>."""
    return dossier.parent.parent.name == "fractales"


def est_strike(dossier):
    """Dossier d'un strike : …/strikes/<extension>/<strike>. Même plan qu'un boss de raid."""
    return dossier.parent.parent.name == "strikes"


def est_boss(dossier):
    return re.fullmatch(r"aile\d+", dossier.parent.name) is not None or est_fractale(dossier) or est_strike(dossier)


def fiches_de(chemin):
    """Fiche(s) désignée(s) par un fichier .md ou un dossier : celui d'un boss, d'une aile, d'une fractale ou un parent."""
    if chemin.is_file():
        return [chemin]
    if not chemin.is_dir():
        raise SystemExit(f"Erreur : {chemin} n'existe pas")
    absolu = chemin.resolve()
    dossiers = [absolu] if est_boss(absolu) else [d for d in sorted(absolu.rglob("*")) if d.is_dir() and est_boss(d)]
    return [f for d in dossiers for f in sorted(d.glob("*.md")) if f.name != "statut.md"]


def afficher(r, marques, a_fournir, detail):
    total = {k: len(v) for k, v in marques.items()}
    erreurs, alertes = r.compte(ERREUR), r.compte(ALERTE)
    try:
        nom = r.nom.resolve().relative_to(Path.cwd())
    except ValueError:
        nom = r.nom
    etat = "à corriger" if erreurs else ("à revoir" if alertes or sum(total.values()) or a_fournir else "prête")
    print(f"{nom} : {etat}")
    print(f"  marques : {total['RÉDIGER']} à rédiger, {total['VÉRIFIER']} à vérifier, {total['FOURNIR']} à fournir ; "
          f"{len(a_fournir)} image(s) a-fournir-* ; {erreurs} erreur(s), {alertes} alerte(s)")
    for niveau, ligne, fichier, message in sorted(r.lignes, key=lambda x: (x[0] != ERREUR, x[2] or "", x[1] or 0)):
        ou = f"{fichier}:{ligne}" if ligne else fichier
        print(f"  {'!' if niveau == ERREUR else '-'} {ou} : {message}")
    if detail:
        for genre, liste in marques.items():
            for n, texte in liste:
                print(f"  · {r.nom.name}:{n} : {texte}")
        for n, cible in a_fournir:
            print(f"  · {r.nom.name}:{n} : image à fournir : {cible}")


def main():
    p = argparse.ArgumentParser(description="Vérifie des fiches de boss de raid, de strike ou de fractale CM et leur page de statut.")
    p.add_argument("chemins", nargs="*", type=Path, help="fiche .md ou dossier (défaut : toutes les fiches)")
    p.add_argument("--detail", action="store_true", help="liste aussi chaque marque et chaque image à fournir")
    p.add_argument("--maj", action="store_true", help="corrige le compteur de marques de la page de statut")
    a = p.parse_args()
    liste = [f for c in (a.chemins or [FICHES]) for f in fiches_de(c)]
    if not liste:
        raise SystemExit("Erreur : aucune fiche trouvée")
    code = 0
    for i, fiche in enumerate(liste):
        if i:
            print()
        r, marques, a_fournir = verifier(fiche, a.maj)
        afficher(r, marques, a_fournir, a.detail)
        code = max(code, 1 if r.compte(ERREUR) else 0)
    return code


if __name__ == "__main__":
    sys.exit(main())
