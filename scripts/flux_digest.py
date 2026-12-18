#!/usr/bin/env python3
"""Digest quotidien des flux officiels de cybersécurité.

Sources (flux publics, sans authentification) :
  - CERT-FR : alertes et avis (RSS)
  - CISA : catalogue des vulnérabilités exploitées, KEV (JSON)
  - CERT-EU : avis de sécurité (RSS)
  - CNIL : actualités (RSS)
Sortie : digests/cyber/AAAA-MM-JJ.md

Le digest est la source primaire de la veille cyber : un élément qui y figure a
été lu dans le flux de l'organisme, il est donc confirmé sans autre lecture.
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
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
RACINE = Path(__file__).resolve().parent.parent
FLUX = {
    "certfr-alertes": ("CERT-FR, alertes", "https://www.cert.ssi.gouv.fr/alerte/feed/", 15),
    "certfr-avis": ("CERT-FR, avis", "https://www.cert.ssi.gouv.fr/avis/feed/", 7),
    "certeu": ("CERT-EU, avis de sécurité", "https://cert.europa.eu/publications/security-advisories-rss", 10),
    "cnil": ("CNIL, actualités", "https://www.cnil.fr/fr/rss.xml", 7),
}
KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
KEV_JOURS = 7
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


def rss(url: str, depuis: dt.date) -> list[dict]:
    texte = lire(url).decode("utf-8", "replace")
    items = []
    for bloc in re.findall(r"<item>(.*?)</item>", texte, re.S):
        try:
            jour = email.utils.parsedate_to_datetime(champ(bloc, "pubDate")).date()
        except (TypeError, ValueError):
            continue
        if jour < depuis:
            continue
        lien = propre(champ(bloc, "link"))
        desc = propre(champ(bloc, "description"))
        ref = PAT_REF.search(lien)
        items.append({
            "date": jour.isoformat(), "titre": propre(champ(bloc, "title"), 160), "url": lien,
            "ref": ref.group(0) if ref else "", "cve": sorted(set(PAT_CVE.findall(desc + " " + champ(bloc, "title")))),
            "resume": propre(desc, 300),
        })
    items.sort(key=lambda x: (x["date"], x["titre"]), reverse=True)
    return items


def kev(depuis: dt.date) -> tuple[list[dict], str]:
    j = json.loads(lire(KEV))
    L = [v for v in j.get("vulnerabilities", []) if v.get("dateAdded", "") >= depuis.isoformat()]
    L.sort(key=lambda v: (v["dateAdded"], v["cveID"]), reverse=True)
    return L, str(j.get("catalogVersion", ""))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="AAAA-MM-JJ (défaut : aujourd'hui)")
    ap.add_argument("--sortie", default=str(RACINE / "digests" / "cyber"))
    a = ap.parse_args()
    jour = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    S = [f"# Flux officiels cyber — {jour.isoformat()}", "",
         "Digest généré automatiquement à partir des flux publics des organismes. "
         "Un élément listé ici est confirmé en source primaire.", ""]
    echecs, total = [], 0

    for cle, (nom, url, jours) in FLUX.items():
        S += [f"## {nom}", "", f"Flux : {url} (fenêtre : {jours} jours)", ""]
        try:
            items = rss(url, jour - dt.timedelta(days=jours))
        except Exception as e:  # une source en panne ne doit pas bloquer les autres
            echecs.append(nom)
            S += [f"**Flux indisponible** : {type(e).__name__}. À couvrir par recherche, confiance à dégrader.", ""]
            continue
        if not items:
            S += ["Aucune publication sur la fenêtre.", ""]
            continue
        total += len(items)
        for x in items:
            ident = f"{x['ref']} — " if x["ref"] else ""
            cves = f" CVE citées : {', '.join(x['cve'])}." if x["cve"] else ""
            S.append(f"- **{x['date']}** — {ident}[{x['titre']}]({x['url']})  \n  {x['resume']}{cves}")
        S.append("")

    S += ["## CISA, catalogue des vulnérabilités exploitées (KEV)", "", f"Flux : {KEV} (fenêtre : {KEV_JOURS} jours)", ""]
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

    S += ["## État de la collecte", "", f"- Éléments collectés : {total}",
          f"- Flux en échec : {', '.join(echecs) if echecs else 'aucun'}", ""]
    sortie = Path(a.sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / f"{jour.isoformat()}.md").write_text("\n".join(S), encoding="utf-8")
    print(f"digest cyber {jour} : {total} éléments, échecs : {echecs or 'aucun'}")
    if total == 0 and echecs:
        sys.exit(1)


if __name__ == "__main__":
    main()
