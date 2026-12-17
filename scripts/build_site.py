#!/usr/bin/env python3
"""Prépare le site MkDocs à partir des notes et des digests.

Les sources ne bougent pas (docs/output/<date>_<thème>.md, digests/jorf/<date>.md) :
ce script fabrique dans build/ une arborescence par thème, année et mois, une page
d'accueil, une page par thème, un flux RSS et le fichier mkdocs.yml avec sa navigation.

    python scripts/build_site.py && mkdocs build -f build/mkdocs.yml -d ../site
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import shutil
from email.utils import format_datetime
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
NOTES = RACINE / "docs" / "output"
JORF = RACINE / "digests" / "jorf"
BUILD = RACINE / "build"
DOCS = BUILD / "docs"
URL_SITE = "https://partage-immobilier.github.io/veille/"
URL_DEPOT = "https://github.com/partage-immobilier/veille"

THEMES = {
    "cyber": ("Cyber", "Vulnérabilités, alertes CERT-FR et ANSSI, menaces, régulation.", "material-shield-lock-outline", "quotidienne"),
    "immo": ("Immobilier", "Fiscalité, réglementation, marché, urbanisme, outre-mer.", "material-home-city-outline", "quotidienne"),
    "societes": ("Sociétés", "Droit et fiscalité des sociétés, formalités, conformité.", "material-domain", "quotidienne"),
    "immo-hebdo": ("Immobilier, synthèse", "Synthèse hebdomadaire de l'immobilier.", "material-calendar-week", "hebdomadaire"),
    "ia-hebdo": ("IA", "IA appliquée, outils, modèles, sécurité des agents.", "material-robot-outline", "hebdomadaire"),
}
MOIS = ["", "janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
PAT_NOTE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})_([a-z-]+)\.md$")
PAT_JORF = re.compile(r"^(\d{4})-(\d{2})-(\d{2})\.md$")


def date_longue(d: dt.date) -> str:
    return f"{JOURS[d.weekday()]} {d.day}{'er' if d.day == 1 else ''} {MOIS[d.month]} {d.year}"


def brut(texte: str) -> str:
    """Retire le balisage Markdown d'une ligne pour en faire un extrait."""
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", texte)
    t = re.sub(r"[*_`]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def resume(texte: str, n: int = 3) -> list[str]:
    """Puces de la section « Résumé exécutif » d'une note."""
    m = re.search(r"^##\s+R[ée]sum[ée][^\n]*\n(.*?)(?=^##\s|\Z)", texte, re.S | re.M)
    if not m:
        return []
    puces = [brut(l[2:]) for l in m.group(1).splitlines() if l.startswith(("- ", "* "))]
    return [p for p in puces if p][:n]


def coupe(t: str, n: int) -> str:
    return t if len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"


def confiance(texte: str) -> str:
    m = re.search(r"confiance global[^:\n]*:\s*\**\s*([A-Za-zéÉ]+)", texte, re.I)
    return m.group(1).lower() if m else ""


def yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def ecrire(chemin: Path, contenu: str) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(contenu, encoding="utf-8")


def main() -> None:
    if BUILD.exists():
        shutil.rmtree(BUILD)
    DOCS.mkdir(parents=True)

    # ---------- notes
    notes: dict[str, list[dict]] = {t: [] for t in THEMES}
    chemins: dict[str, str] = {}                     # nom de fichier source -> chemin dans le site
    for f in sorted(NOTES.glob("*.md")):
        m = PAT_NOTE.match(f.name)
        if not m or m.group(4) not in THEMES:
            continue
        a, mo, j, theme = m.groups()
        d = dt.date(int(a), int(mo), int(j))
        texte = f.read_text(encoding="utf-8")
        rel = f"{theme}/{a}/{mo}/{a}-{mo}-{j}.md"
        chemins[f.name] = rel
        notes[theme].append({"date": d, "texte": texte, "rel": rel, "resume": resume(texte),
                             "confiance": confiance(texte), "src": f.name})
    for theme in notes:
        notes[theme].sort(key=lambda n: n["date"], reverse=True)

    def relier(texte: str, depuis: str) -> str:
        """Réécrit les liens entre notes vers leur nouvel emplacement."""
        prof = depuis.count("/")

        def sub(m: re.Match) -> str:
            cible = chemins.get(m.group(2))
            return f"]({'../' * prof}{cible}{m.group(3) or ''})" if cible else m.group(0)

        return re.sub(r"\]\((?:\.\./|\./|output/|docs/output/)*((\d{4}-\d{2}-\d{2}_[a-z-]+\.md)(#[^)]*)?)\)",
                      lambda m: sub(re.match(r"(.*?)(\d{4}-\d{2}-\d{2}_[a-z-]+\.md)(#[^)]*)?$", m.group(1))), texte)

    for theme, liste in notes.items():
        nom = THEMES[theme][0]
        for i, n in enumerate(liste):
            corps = relier(n["texte"], n["rel"])
            corps = re.sub(r"\A\s*#\s+[^\n]*\n", "", corps, count=1)      # le titre vient de l'en-tête
            titre = f"{nom} : {date_longue(n['date'])}"
            prec = liste[i + 1]["rel"] if i + 1 < len(liste) else None
            suiv = liste[i - 1]["rel"] if i > 0 else None
            prof = n["rel"].count("/")
            nav = []
            if prec:
                nav.append(f"[← veille précédente]({'../' * prof}{prec})")
            nav.append(f"[toutes les veilles {nom}]({'../' * prof}{theme}/index.md)")
            if suiv:
                nav.append(f"[veille suivante →]({'../' * prof}{suiv})")
            desc = coupe(n["resume"][0], 155) if n["resume"] else titre
            entete = (f"---\ntitle: {yaml_str(titre)}\ndescription: {yaml_str(desc)}\n---\n\n"
                      f"# {titre}\n\n<p class=\"fil\">{' · '.join(nav)}</p>\n\n")
            ecrire(DOCS / n["rel"], entete + corps)

    # ---------- pages de thème
    for theme, liste in notes.items():
        nom, desc, icone, rythme = THEMES[theme]
        L = [f"---\ntitle: {yaml_str(nom)}\n---\n", f"# {nom}\n",
             f"{desc} Veille {rythme}, {len(liste)} notes"
             + (f" depuis le {liste[-1]['date'].day} {MOIS[liste[-1]['date'].month]} {liste[-1]['date'].year}.\n" if liste else ".\n")]
        courant = None
        for n in liste:
            cle = (n["date"].year, n["date"].month)
            if cle != courant:
                courant = cle
                L.append(f"\n## {MOIS[cle[1]].capitalize()} {cle[0]}\n")
            extrait = f" : {coupe(n['resume'][0], 190)}" if n["resume"] else ""
            L.append(f"- **[{n['date'].day:02d}/{n['date'].month:02d}]({n['rel'][len(theme) + 1:]})**{extrait}")
        ecrire(DOCS / theme / "index.md", "\n".join(L) + "\n")

    # ---------- Journal officiel
    digests = []
    for f in sorted(JORF.glob("*.md"), reverse=True):
        m = PAT_JORF.match(f.name)
        if not m:
            continue
        a, mo, j = m.groups()
        d = dt.date(int(a), int(mo), int(j))
        texte = f.read_text(encoding="utf-8")
        nb = re.search(r"Textes recens[ée]s\s*:\s*(\d+)", texte)
        rel = f"jorf/{a}/{mo}/{a}-{mo}-{j}.md"
        titre = f"Journal officiel : {date_longue(d)}"
        corps = re.sub(r"\A\s*#\s+[^\n]*\n", "", texte, count=1)
        ecrire(DOCS / rel, f"---\ntitle: {yaml_str(titre)}\nsearch:\n  exclude: true\n---\n\n# {titre}\n\n{corps}")
        digests.append({"date": d, "rel": rel, "nb": int(nb.group(1)) if nb else None})
    L = ["---\ntitle: Journal officiel\n---\n", "# Journal officiel\n",
         "Sommaire quotidien du Journal officiel, généré deux fois par jour à partir des données ouvertes de la DILA. "
         "Il sert de source primaire aux veilles.\n"]
    courant = None
    for g in digests:
        cle = (g["date"].year, g["date"].month)
        if cle != courant:
            courant = cle
            L.append(f"\n## {MOIS[cle[1]].capitalize()} {cle[0]}\n")
        L.append(f"- [{g['date'].day:02d}/{g['date'].month:02d}]({g['rel'][5:]})" + (f" : {g['nb']} textes" if g["nb"] is not None else ""))
    ecrire(DOCS / "jorf" / "index.md", "\n".join(L) + "\n")

    # ---------- accueil
    toutes = sorted((n | {"theme": t} for t, l in notes.items() for n in l), key=lambda n: (n["date"], n["theme"]), reverse=True)
    maj = toutes[0]["date"] if toutes else dt.date.today()
    A = ["---\ntitle: Accueil\nhide:\n  - navigation\n  - toc\n---\n",
         "# Veille cyber, immobilier, sociétés et IA\n",
         f"<p class=\"chapeau\">Notes de veille rédigées chaque jour à partir de sources officielles, avec les liens, les dates "
         f"et un niveau de confiance. {len(toutes)} notes, dernière mise à jour le {date_longue(maj)}.</p>\n",
         '<div class="grid cards" markdown>\n']
    for theme, liste in notes.items():
        if not liste:
            continue
        nom, desc, icone, rythme = THEMES[theme]
        n = liste[0]
        puces = "\n".join(f"    - {coupe(p, 210)}" for p in n["resume"][:3]) or f"    - {desc}"
        A.append(f"-   :{icone}:{{ .lg .middle }} **{nom}**\n\n    ---\n\n"
                 f"    <span class=\"date\">{date_longue(n['date']).capitalize()}</span>\n\n{puces}\n\n"
                 f"    [:octicons-arrow-right-24: Lire la note]({n['rel']}) · [Toutes les notes]({theme}/index.md)\n")
    A.append("</div>\n")
    A.append("## Dernières notes\n")
    A.append("| Date | Thème | À retenir |\n|---|---|---|")
    for n in toutes[:14]:
        r = coupe(n["resume"][0], 150).replace("|", "/") if n["resume"] else ""
        A.append(f"| [{n['date'].day:02d}/{n['date'].month:02d}]({n['rel']}) | {THEMES[n['theme']][0]} | {r} |")
    A.append("\n## Comment lire ces notes\n")
    A.append("- **Sources** : organismes officiels et éditeurs en priorité (CERT-FR, ANSSI, CISA, Légifrance, BOFiP, Banque de France), presse spécialisée ensuite.\n"
             "- **Confiance** : chaque note sépare les faits, les interprétations et les hypothèses, et affiche un niveau de confiance.\n"
             "- **Rédaction** : les notes sont produites par un assistant IA selon des consignes publiées dans le dépôt, sans relecture humaine systématique. "
             "Vérifiez la source avant toute décision.\n"
             f"- **Suivre** : [flux RSS](feed.xml) · [dépôt GitHub]({URL_DEPOT})\n")
    ecrire(DOCS / "index.md", "\n".join(A) + "\n")

    # ---------- flux RSS
    items = []
    for n in toutes[:40]:
        lien = URL_SITE + n["rel"][:-3] + "/"
        quand = dt.datetime.combine(n["date"], dt.time(7, 0), tzinfo=dt.timezone.utc)
        items.append(f"<item><title>{html.escape(THEMES[n['theme']][0] + ' : ' + date_longue(n['date']))}</title>"
                     f"<link>{lien}</link><guid>{lien}</guid><pubDate>{format_datetime(quand)}</pubDate>"
                     f"<description>{html.escape(' '.join(n['resume']) or THEMES[n['theme']][1])}</description></item>")
    ecrire(DOCS / "feed.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
           f"<title>Veille cyber, immobilier, sociétés et IA</title><link>{URL_SITE}</link>"
           "<description>Notes de veille quotidiennes à partir de sources officielles</description><language>fr</language>\n"
           + "\n".join(items) + "\n</channel></rss>\n")

    # ---------- style
    ecrire(DOCS / "assets" / "veille.css", """
:root { --md-primary-fg-color: #16324f; --md-primary-fg-color--dark: #0f2338; --md-accent-fg-color: #c2410c; }
[data-md-color-scheme="slate"] { --md-primary-fg-color: #16324f; --md-accent-fg-color: #fb923c; --md-default-bg-color: #101820; --md-typeset-a-color: #7cb7ff; }
[data-md-color-scheme="default"] { --md-typeset-a-color: #1d5fa8; }
.md-typeset h1 { font-weight: 700; letter-spacing: -.01em; }
.md-typeset h2 { border-bottom: 1px solid var(--md-default-fg-color--lightest); padding-bottom: .25em; }
.md-typeset .chapeau { font-size: 1.05em; color: var(--md-default-fg-color--light); max-width: 46rem; }
.md-typeset .fil { font-size: .78em; color: var(--md-default-fg-color--light); margin-top: -.6em; }
.md-typeset .date { font-size: .8em; text-transform: none; color: var(--md-accent-fg-color); font-weight: 600; }
.md-typeset .grid.cards > ul > li { border-radius: .6rem; }
.md-typeset .grid.cards li li { font-size: .82em; line-height: 1.45; }
.md-typeset table:not([class]) { font-size: .78em; }
.md-typeset table:not([class]) th { background: var(--md-default-fg-color--lightest); }
""")

    # ---------- mkdocs.yml (navigation générée)
    def nav_notes(theme: str) -> list:
        arbre: dict = {}
        for n in notes[theme]:
            arbre.setdefault(n["date"].year, {}).setdefault(n["date"].month, []).append(n)
        out = [f"{theme}/index.md"]
        for an in sorted(arbre, reverse=True):
            mois = []
            for mo in sorted(arbre[an], reverse=True):
                mois.append({MOIS[mo].capitalize(): [{f"{n['date'].day:02d} {MOIS[mo]}": n["rel"]} for n in arbre[an][mo]]})
            out.append({str(an): mois})
        return out

    nav: list = [{"Accueil": "index.md"}]
    for theme in THEMES:
        if notes[theme]:
            nav.append({THEMES[theme][0]: nav_notes(theme)})
    arbre: dict = {}
    for g in digests:
        arbre.setdefault(g["date"].year, {}).setdefault(g["date"].month, []).append(g)
    nj: list = ["jorf/index.md"]
    for an in sorted(arbre, reverse=True):
        nj.append({str(an): [{MOIS[mo].capitalize(): [{f"{g['date'].day:02d} {MOIS[mo]}": g["rel"]} for g in arbre[an][mo]]}
                              for mo in sorted(arbre[an], reverse=True)]})
    nav.append({"Journal officiel": nj})

    def yml(x, ind=0) -> str:
        p = "  " * ind
        if isinstance(x, list):
            return "".join(f"{p}- {yml(e, ind + 1).lstrip()}" for e in x)
        if isinstance(x, dict):
            (k, v), = x.items()
            if isinstance(v, str):
                return f"{p}{yaml_str(k)}: {v}\n"
            return f"{p}{yaml_str(k)}:\n{yml(v, ind + 1)}"
        return f"{p}{x}\n"

    base = (RACINE / "mkdocs.base.yml").read_text(encoding="utf-8")
    ecrire(BUILD / "mkdocs.yml", base.rstrip("\n") + "\n\nnav:\n" + yml(nav, 1))
    print(f"{len(toutes)} notes, {len(digests)} digests -> {BUILD}")


if __name__ == "__main__":
    main()
