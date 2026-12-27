#!/usr/bin/env python3
"""Digest quotidien des flux publics lus par script, par thème.

Thèmes (option --theme) :
  - cyber  : CERT-FR (alertes, avis, menaces et incidents), CERT-EU, CNIL, CEPD,
             Cybermalveillance, CISA KEV et scores EPSS, base européenne EUVD,
             scores CVSS de la base NVD pour les CVE du digest,
             bulletins d'éditeurs, presse spécialisée
  - fiscal : BOFiP (actualités), ministère de l'économie, Sénat, Assemblée
             nationale, Banque centrale européenne
  - ia     : versions des outils, annonces des éditeurs de modèles, sécurité de l'IA
Sortie : digests/<thème>/AAAA-MM-JJ.md

Chaque section porte un niveau :
  1 = organisme officiel ou éditeur parlant de son produit : l'élément est
      confirmé en source primaire sans autre lecture ;
  2 = analyse reconnue : fiable, à citer comme telle ;
  3 = presse : signal seulement, à recouper avant de l'écrire comme un fait.
Une source en échec est signalée dans le digest, les autres restent exploitées.

Stdlib uniquement.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
RACINE = Path(__file__).resolve().parent.parent
# (nom, adresse, fenêtre en jours, niveau, nombre maximal d'éléments, filtre de mots ou None)
MOTS_FISCAL = (r"fiscal|imp[oô]t|finances|budget|tax|tva|logement|immobili|loyer|bail|locati|copropri|urbanisme|"
               r"habitat|foncier|plus-value|meubl|soci[ée]t|entreprise|commerc|cr[ée]dit|bancaire|succession|"
               r"donation|notari|construction|r[ée]novation|[ée]nerg|patrimoine|[ée]pargne|investissement")
MOTS_BCE = r"monetary policy|interest rate|key ecb|taux|financial stability|lending|housing|mortgage"
THEMES = {
    "cyber": [
        ("CERT-FR, alertes", "https://www.cert.ssi.gouv.fr/alerte/feed/", 15, 1, 40, None),
        ("CERT-FR, avis", "https://www.cert.ssi.gouv.fr/avis/feed/", 7, 1, 80, None),
        ("CERT-FR, menaces et incidents", "https://www.cert.ssi.gouv.fr/cti/feed/", 30, 1, 10, None),
        ("CERT-EU, avis de sécurité", "https://cert.europa.eu/publications/security-advisories-rss", 10, 1, 30, None),
        ("CNIL, actualités", "https://www.cnil.fr/fr/rss.xml", 7, 1, 15, None),
        ("Comité européen de la protection des données, actualités", "https://www.edpb.europa.eu/feed/news_en", 7, 1, 10, None),
        ("Cybermalveillance.gouv.fr, actualités", "https://www.cybermalveillance.gouv.fr/feed/atom-flux-actualites", 7, 1, 10, None),
        ("Fortinet, bulletins de sécurité", "https://filestore.fortinet.com/fortiguard/rss/ir.xml", 4, 1, 15, None),
        ("Palo Alto Networks, bulletins de sécurité", "https://security.paloaltonetworks.com/rss.xml", 4, 1, 15, None),
        ("Cisco, bulletins de sécurité", "https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml", 4, 1, 15, None),
        ("Ivanti, bulletins de sécurité", "https://www.ivanti.com/blog/topics/security-advisory/rss", 7, 1, 10, None),
        ("The Record", "https://therecord.media/feed", 2, 3, 10, None),
        ("LeMagIT", "https://www.lemagit.fr/rss/ContentSyndication.xml", 2, 3, 10, None),
        ("Krebs on Security", "https://krebsonsecurity.com/feed/", 4, 3, 5, None),
    ],
    "fiscal": [
        ("BOFiP-Impôts, actualités", "https://bofip.impots.gouv.fr/bofip/ext/rss.xml?actualites=1&maxR=40&maxJ=14", 14, 1, 40, None),
        ("Ministère de l'économie, actualités", "https://www.economie.gouv.fr/rss/toutesactualites", 7, 1, 15, MOTS_FISCAL),
        ("Sénat, textes déposés ou adoptés", "https://www.senat.fr/rss/textes.rss", 7, 1, 20, MOTS_FISCAL),
        ("Sénat, rapports", "https://www.senat.fr/rss/rapports.rss", 7, 1, 15, MOTS_FISCAL),
        ("Assemblée nationale, documents parlementaires", "https://www2.assemblee-nationale.fr/feeds/detail/documents-parlementaires", 7, 1, 15, MOTS_FISCAL),
        ("Banque centrale européenne, communiqués", "https://www.ecb.europa.eu/rss/press.html", 10, 1, 8, MOTS_BCE),
    ],
    "ia": [
        ("Claude Code, versions", "https://github.com/anthropics/claude-code/releases.atom", 7, 1, 8, None),
        ("llama.cpp, versions", "https://github.com/ggml-org/llama.cpp/releases.atom", 7, 1, 3, None),
        ("Ollama, versions", "https://github.com/ollama/ollama/releases.atom", 7, 1, 5, None),
        ("Open WebUI, versions", "https://github.com/open-webui/open-webui/releases.atom", 7, 1, 5, None),
        ("OpenAI, annonces", "https://openai.com/news/rss.xml", 7, 1, 10, None),
        ("Google DeepMind, blog", "https://deepmind.google/blog/rss.xml", 7, 1, 8, None),
        ("Mistral AI, annonces", "https://mistral.ai/rss.xml", 7, 1, 8, None),
        ("Hugging Face, blog", "https://huggingface.co/blog/feed.xml", 7, 2, 10, None),
        ("Simon Willison", "https://simonwillison.net/atom/everything/", 7, 2, 12, None),
        ("Trail of Bits, blog", "https://blog.trailofbits.com/index.xml", 14, 2, 6, None),
        ("Embrace The Red (sécurité des agents)", "https://embracethered.com/blog/index.xml", 14, 2, 6, None),
        ("OWASP, sécurité de l'IA générative", "https://genai.owasp.org/feed/", 14, 2, 6, None),
    ],
}
TITRES = {"cyber": "Flux officiels cyber", "fiscal": "Flux officiels fiscalité, droit et financement",
          "ia": "Flux IA : outils, éditeurs, sécurité"}
NIVEAUX = {1: "niveau 1, source primaire", 2: "niveau 2, analyse reconnue", 3: "niveau 3, presse : signal à recouper"}
EUVD = "https://euvdservices.enisa.europa.eu/api/exploitedvulnerabilities"
EPSS = "https://api.first.org/data/v1/epss?cve="
KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
KEV_JOURS = 7
NVD = "https://services.nvd.nist.gov/rest/json/cves/2.0"
NVD_MAXI = 25     # CVE interrogées par digest
NVD_PAUSE = 6.5   # secondes entre deux requêtes : l'API publique admet 5 requêtes par 30 secondes sans clé
PAT_CVE = re.compile(r"CVE-\d{4}-\d{4,7}")
PAT_REF = re.compile(r"CERTFR-\d{4}-(?:ALE|AVI)-\d+")


def lire(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()


def propre(s: str, n: int = 0) -> str:
    s = html.unescape(html.unescape(s or ""))
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s).strip().replace("|", "/")
    return s if not n or len(s) <= n else s[: n - 1].rstrip() + "…"


def champ(bloc: str, nom: str) -> str:
    m = re.search(rf"<{nom}[^>]*>(.*?)</{nom}>", bloc, re.S)
    if not m:
        return ""
    v = m.group(1).strip()
    c = re.match(r"<!\[CDATA\[(.*)\]\]>$", v, re.S)
    return (c.group(1) if c else v).strip()


def jour_de(bloc: str) -> dt.date | None:
    """Date d'un élément, quel que soit le format du flux. None si le flux n'en donne pas."""
    for nom in ("pubDate", "updated", "published", "dc:date"):
        v = champ(bloc, nom)
        if not v:
            continue
        try:
            return email.utils.parsedate_to_datetime(v).date()
        except (TypeError, ValueError):
            m = re.search(r"(\d{4})-(\d\d)-(\d\d)", v)
            if m:
                return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r"publié le (\d\d)/(\d\d)/(\d{4})", bloc)  # BOFiP : la date est dans la description
    if m:
        return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    return None


def lien_de(bloc: str) -> str:
    v = propre(champ(bloc, "link"))
    if v:
        return v
    m = re.search(r"<link[^>]*href=[\"']([^\"']+)", bloc)
    return html.unescape(m.group(1)) if m else ""


def rss(url: str, depuis: dt.date, maxi: int = 0, mots: str | None = None) -> tuple[list[dict], int]:
    """Éléments du flux (RSS ou Atom) depuis la date donnée, et nombre d'éléments écartés par le plafond."""
    texte = lire(url).decode("utf-8", "replace")
    items = []
    for _, bloc in re.findall(r"<(item|entry)\b[^>]*>(.*?)</\1>", texte, re.S):
        jour = jour_de(bloc)
        if jour is not None and jour < depuis:
            continue
        titre = propre(champ(bloc, "title"), 160)
        desc = propre(champ(bloc, "description") or champ(bloc, "summary") or champ(bloc, "content"))
        if mots and not re.search(mots, titre + " " + desc, re.I):
            continue
        lien = lien_de(bloc)
        ref = PAT_REF.search(lien)
        items.append({
            "date": jour.isoformat() if jour else "date non fournie", "titre": titre, "url": lien,
            "ref": ref.group(0) if ref else "", "cve": sorted(set(PAT_CVE.findall(desc + " " + titre))),
            "resume": "" if desc == titre else propre(desc, 300),
        })
    items.sort(key=lambda x: (x["date"], x["titre"]), reverse=True)
    coupes = max(0, len(items) - maxi) if maxi else 0
    return (items[:maxi] if maxi else items), coupes


def kev(depuis: dt.date) -> tuple[list[dict], str]:
    j = json.loads(lire(KEV))
    L = [v for v in j.get("vulnerabilities", []) if v.get("dateAdded", "") >= depuis.isoformat()]
    L.sort(key=lambda v: (v["dateAdded"], v["cveID"]), reverse=True)
    return L, str(j.get("catalogVersion", ""))


def euvd() -> list[dict]:
    """Vulnérabilités exploitées listées par la base européenne (ENISA)."""
    L = json.loads(lire(EUVD))
    return L if isinstance(L, list) else []


def epss(cves: list[str]) -> dict[str, tuple[str, str]]:
    """Probabilité d'exploitation (FIRST) : CVE -> (score, centile)."""
    if not cves:
        return {}
    j = json.loads(lire(EPSS + ",".join(cves[:90])))
    return {d["cve"]: (d.get("epss", ""), d.get("percentile", "")) for d in j.get("data", [])}


def cvss(cve: str) -> dict | None:
    """Score CVSS d'une CVE dans la base NVD : le score attribué par la NVD s'il existe, sinon celui d'un tiers
    (éditeur, CISA) ; à origine égale, la version CVSS la plus récente. None si la CVE est inconnue de la base."""
    j = json.loads(lire(f"{NVD}?cveId={cve}"))
    if not j.get("vulnerabilities"):
        return None
    c = j["vulnerabilities"][0]["cve"]
    notes = []
    for cle, L in (c.get("metrics") or {}).items():
        if not cle.startswith("cvssMetricV"):
            continue
        for m in L:
            d = m.get("cvssData") or {}
            if d.get("baseScore") is None:
                continue
            # vecteur 4.0 : les composantes laissées à « non défini » (:X) alourdissent sans rien dire
            vecteur = "/".join(p for p in str(d.get("vectorString", "")).split("/") if not p.endswith(":X"))
            notes.append((m.get("source") == "nvd@nist.gov", str(d.get("version", "")), d["baseScore"],
                          d.get("baseSeverity") or m.get("baseSeverity") or "", vecteur))
    statut = c.get("vulnStatus", "")
    if not notes:
        return {"statut": statut}
    primaire, version, score, severite, vecteur = max(notes, key=lambda n: (n[0], n[1]))
    return {"statut": statut, "version": version, "score": score, "severite": severite, "vecteur": vecteur,
            "origine": "NVD" if primaire else "tiers (éditeur ou CISA), non revu par la NVD"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", choices=sorted(THEMES), default="cyber")
    ap.add_argument("--date", help="AAAA-MM-JJ (défaut : aujourd'hui)")
    ap.add_argument("--sortie", help="dossier de sortie (défaut : digests/<thème>)")
    a = ap.parse_args()
    jour = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    S = [f"# {TITRES[a.theme]} — {jour.isoformat()}", "",
         "Digest généré automatiquement à partir des flux publics. Chaque section indique son niveau : "
         "un élément de niveau 1 est confirmé en source primaire ; un élément de niveau 3 est un signal "
         "de presse à recouper avant d'être écrit comme un fait.", ""]
    echecs, total = [], 0

    for nom, url, jours, niveau, maxi, mots in THEMES[a.theme]:
        S += [f"## {nom}", "", f"Flux : {url} (fenêtre : {jours} jours ; {NIVEAUX[niveau]})", ""]
        try:
            items, coupes = rss(url, jour - dt.timedelta(days=jours), maxi, mots)
        except Exception as e:  # une source en panne ne doit pas bloquer les autres
            echecs.append(nom)
            suite = ("À couvrir par recherche, confiance à dégrader." if niveau == 1
                     else "Source d'appoint : sans effet sur la confiance.")
            S += [f"**Flux indisponible** : {type(e).__name__}. {suite}", ""]
            continue
        if not items:
            S += ["Aucune publication sur la fenêtre.", ""]
            continue
        total += len(items)
        for x in items:
            ident = f"{x['ref']} — " if x["ref"] else ""
            cves = f" CVE citées : {', '.join(x['cve'])}." if x["cve"] else ""
            S.append(f"- **{x['date']}** — {ident}[{x['titre']}]({x['url']})  \n  {x['resume']}{cves}")
        if coupes:
            S.append(f"- … {coupes} autre(s) élément(s) plus ancien(s) non repris (plafond de {maxi}).")
        S.append("")

    if a.theme == "cyber":
        S += ["## CISA, catalogue des vulnérabilités exploitées (KEV)", "", f"Flux : {KEV} (fenêtre : {KEV_JOURS} jours)", ""]
        L = []
        try:
            L, version = kev(jour - dt.timedelta(days=KEV_JOURS))
            if version:
                S += [f"Version du catalogue : {version}", ""]
            if L:
                total += len(L)
                S += ["| Ajout | CVE | Éditeur | Produit | Rançongiciel | Échéance CISA | Description |", "|---|---|---|---|---|---|---|"]
                for v in L:
                    S.append("| {} | [{}](https://nvd.nist.gov/vuln/detail/{}) | {} | {} | {} | {} | {} |".format(
                        v.get("dateAdded", ""), v["cveID"], v["cveID"], propre(v.get("vendorProject", "")),
                        propre(v.get("product", ""), 60), propre(v.get("knownRansomwareCampaignUse", "")),
                        v.get("dueDate", ""), propre(v.get("shortDescription", ""), 220)))
            else:
                S.append("Aucun ajout sur la fenêtre.")
            S.append("")
        except Exception as e:
            echecs.append("CISA KEV")
            S += [f"**Flux indisponible** : {type(e).__name__}. À couvrir par recherche, confiance à dégrader.", ""]


        # Probabilité d'exploitation des ajouts KEV (tableau séparé : celui du KEV garde sa forme)
        try:
            scores = epss([v["cveID"] for v in L]) if L else {}
            if scores:
                S += ["## Scores EPSS des ajouts KEV (FIRST)", "", f"Source : {EPSS.split('?')[0]} (niveau 1)", "",
                      "| CVE | Probabilité d'exploitation à 30 jours | Centile |", "|---|---|---|"]
                S += [f"| {c} | {float(e):.1%} | {float(pc):.1%} |" for c, (e, pc) in sorted(scores.items())] + [""]
        except Exception as e:
            echecs.append("EPSS")
            S += ["## Scores EPSS des ajouts KEV (FIRST)", "", f"**Flux indisponible** : {type(e).__name__}.", ""]

        S += ["## ENISA, vulnérabilités exploitées (base européenne EUVD)", "", f"Flux : {EUVD} (niveau 1)", ""]
        try:
            E = euvd()
            total += len(E)
            for v in E[:15]:
                alias = ", ".join(PAT_CVE.findall(str(v.get("aliases", "")))) or "sans CVE"
                S.append(f"- **{propre(str(v.get('exploitedSince') or v.get('datePublished') or ''), 30)}** — "
                         f"[{v.get('id', '')}](https://euvd.enisa.europa.eu/vulnerability/{v.get('id', '')}) ({alias})  \n"
                         f"  {propre(v.get('description', ''), 260)}")
            if not E:
                S.append("Aucun élément.")
            S.append("")
        except Exception as e:
            echecs.append("ENISA EUVD")
            S += [f"**Flux indisponible** : {type(e).__name__}. À couvrir par recherche.", ""]

    if a.theme == "cyber":
        # Scores CVSS : ajouts KEV d'abord, puis les CVE citées par les flux, dans l'ordre du digest.
        # La page web de la NVD ne se lit pas par script (elle renvoie l'accueil) : l'API, elle, répond.
        cves = list(dict.fromkeys([v["cveID"] for v in L] + PAT_CVE.findall("\n".join(S))))
        S += ["## Scores CVSS (base NVD)", "",
              f"Source : {NVD} (niveau 1). CVE couvertes : ajouts KEV puis CVE citées plus haut, {NVD_MAXI} au plus.", ""]
        lignes, pannes = [], 0
        for i, c in enumerate(cves[:NVD_MAXI]):
            if i:
                time.sleep(NVD_PAUSE)
            try:
                n = cvss(c)
            except Exception:
                pannes += 1
                if pannes >= 3:   # API indisponible : inutile d'insister
                    break
                continue
            lien = f"[{c}](https://nvd.nist.gov/vuln/detail/{c})"
            if n is None:
                lignes.append(f"| {lien} | absente de la base | | | | |")
            elif "score" not in n:
                lignes.append(f"| {lien} | non noté | | | | {n['statut']} |")
            else:
                lignes.append(f"| {lien} | {n['score']} ({n['severite']}) | {n['version']} | `{n['vecteur']}` | "
                              f"{n['origine']} | {n['statut']} |")
        if lignes:
            S += ["| CVE | Score CVSS | Version | Vecteur | Origine du score | Statut NVD |", "|---|---|---|---|---|---|"] + lignes
            if len(cves) > NVD_MAXI:
                S.append(f"\n{len(cves) - NVD_MAXI} autre(s) CVE du digest non interrogée(s) (plafond de {NVD_MAXI}).")
        elif cves:
            S.append("**Flux indisponible**. Scores à relever autrement, ou à signaler comme non relevés.")
        else:
            S.append("Aucune CVE dans le digest.")
        if pannes:
            echecs.append(f"NVD ({pannes} requête(s))")
        S.append("")

    S += ["## État de la collecte", "", f"- Éléments collectés : {total}",
          f"- Flux en échec : {', '.join(echecs) if echecs else 'aucun'}", ""]
    sortie = Path(a.sortie) if a.sortie else RACINE / "digests" / a.theme
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / f"{jour.isoformat()}.md").write_text("\n".join(S), encoding="utf-8")
    print(f"digest {a.theme} {jour} : {total} éléments, échecs : {echecs or 'aucun'}")
    if total == 0 and echecs:
        sys.exit(1)


if __name__ == "__main__":
    main()
