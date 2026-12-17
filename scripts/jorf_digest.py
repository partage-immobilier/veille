#!/usr/bin/env python3
"""Digest quotidien du JORF depuis l'open data DILA (JORFSIMPLE).

Source : https://echanges.dila.gouv.fr/OPENDATA/JORFSIMPLE/
Sortie : digests/jorf/AAAA-MM-JJ.md (un fichier par date de publication)

Principe :
1. Liste les tarballs incrémentaux JORFSIMPLE_AAAAMMJJ-HHMMSS.tar.gz
   dont la date de fichier couvre les N derniers jours.
2. Télécharge et parcourt chaque tarball ; parse les XML de textes.
3. Retient les textes dont DATE_PUBLI correspond aux dates ciblées.
4. Écrit/réécrit un digest markdown par date (dédupliqué par JORFTEXT,
   le tarball le plus récent gagne).

Parsing volontairement générique (recherche des balises ID/JORFTEXT,
TITRE/TITREFULL, DATE_PUBLI, NOR où qu'elles soient dans l'arbre) pour
être robuste aux variations de DTD. À valider sur un tarball réel au
premier run.

Stdlib uniquement — aucune dépendance pip dans la GitHub Action.
"""

from __future__ import annotations

import argparse
import io
import re
import sys
import tarfile
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET

try:
    from zoneinfo import ZoneInfo
    TZ_PARIS = ZoneInfo("Europe/Paris")
except Exception:  # pragma: no cover
    TZ_PARIS = None

BASE_URL = "https://echanges.dila.gouv.fr/OPENDATA/JORFSIMPLE/"
TARBALL_RE = re.compile(r"(JORFSIMPLE_(\d{8})-(\d{6})\.tar\.gz)")
UA = "veille-jorf-digest/1.0 (contact via le depot GitHub)"


def http_get(url: str, timeout: int = 120) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def list_tarballs() -> list[tuple[str, datetime]]:
    """Retourne [(nom_fichier, horodatage)] triés chronologiquement."""
    html = http_get(BASE_URL).decode("utf-8", errors="replace")
    seen: dict[str, datetime] = {}
    for name, d, t in TARBALL_RE.findall(html):
        try:
            ts = datetime.strptime(d + t, "%Y%m%d%H%M%S")
        except ValueError:
            continue
        seen[name] = ts
    return sorted(seen.items(), key=lambda kv: kv[1])


def find_text(root: ET.Element, tags: tuple[str, ...]) -> str | None:
    """Premier texte non vide trouvé pour l'une des balises, où qu'elle soit."""
    for tag in tags:
        for el in root.iter(tag):
            if el.text and el.text.strip():
                return el.text.strip()
    return None


def find_jorftext_id(root: ET.Element) -> str | None:
    for el in root.iter("ID"):
        if el.text and el.text.strip().startswith("JORFTEXT"):
            return el.text.strip()
    # Fallback : n'importe quelle balise contenant un identifiant JORFTEXT
    for el in root.iter():
        if el.text and el.text.strip().startswith("JORFTEXT"):
            return el.text.strip()
    return None


def parse_member(data: bytes) -> dict | None:
    """Extrait (id, titre, nor, date_publi, num_jo) d'un XML de texte JORF."""
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return None
    jid = find_jorftext_id(root)
    if not jid:
        return None
    date_publi = find_text(root, ("DATE_PUBLI",))
    titre = find_text(root, ("TITREFULL", "TITRE"))
    nor = find_text(root, ("NOR",))
    num_jo = find_text(root, ("NUM_PARUTION", "NUM_JO"))
    if not date_publi or not titre:
        return None
    # Normalisation date AAAA-MM-JJ
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", date_publi)
    if not m:
        return None
    return {
        "id": jid,
        "titre": " ".join(titre.split()),
        "nor": nor or "",
        "date": m.group(0),
        "num_jo": num_jo or "",
    }


def harvest(tarballs: list[tuple[str, datetime]], wanted: set[str]) -> dict[str, dict]:
    """Parcourt les tarballs ; retourne {JORFTEXT_id: record} pour les dates voulues.

    Les tarballs sont traités du plus ancien au plus récent : en cas de
    doublon, la version la plus récente écrase la précédente.
    """
    records: dict[str, dict] = {}
    for name, _ts in tarballs:
        url = BASE_URL + name
        print(f"[jorf] téléchargement {name}", file=sys.stderr)
        try:
            blob = http_get(url)
        except Exception as exc:
            print(f"[jorf] ÉCHEC téléchargement {name}: {exc}", file=sys.stderr)
            continue
        try:
            with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
                for member in tar:
                    if not member.isfile() or not member.name.endswith(".xml"):
                        continue
                    f = tar.extractfile(member)
                    if f is None:
                        continue
                    rec = parse_member(f.read())
                    if rec and rec["date"] in wanted:
                        records[rec["id"]] = rec
        except tarfile.TarError as exc:
            print(f"[jorf] tarball illisible {name}: {exc}", file=sys.stderr)
    return records


def write_digest(day: str, recs: list[dict], outdir: Path) -> bool:
    """Écrit le digest du jour. Retourne True si le contenu a changé."""
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"{day}.md"
    lines = [
        f"# JORF — {day}",
        "",
        f"Source : open data DILA (JORFSIMPLE), génération automatique.",
        f"Textes recensés : {len(recs)}",
        "",
    ]
    if not recs:
        lines.append(
            "_Aucun texte trouvé pour cette date dans les tarballs traités "
            "(JO non paru, ou tarball pas encore publié par la DILA)._"
        )
    else:
        for r in sorted(recs, key=lambda r: (r["nor"], r["id"])):
            url = f"https://www.legifrance.gouv.fr/jorf/id/{r['id']}"
            nor = f" — NOR {r['nor']}" if r["nor"] else ""
            lines.append(f"- {r['titre']}{nor} — [{r['id']}]({url})")
    content = "\n".join(lines) + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--days-back", type=int, default=1,
                    help="régénère aussi les N jours précédents (défaut 1)")
    ap.add_argument("--date", help="date cible AAAA-MM-JJ (défaut : aujourd'hui Europe/Paris)")
    ap.add_argument("--outdir", default="digests/jorf")
    args = ap.parse_args()

    if args.date:
        target = date.fromisoformat(args.date)
    else:
        now = datetime.now(TZ_PARIS) if TZ_PARIS else datetime.now()
        target = now.date()

    days = [target - timedelta(days=i) for i in range(args.days_back + 1)]
    wanted = {d.isoformat() for d in days}

    # Marge : tarballs datés de J-1 avant la plus ancienne date cible
    # (le JO du jour J arrive dans le tarball de la nuit de J).
    cutoff = min(days) - timedelta(days=1)
    tarballs = [
        (n, ts) for n, ts in list_tarballs() if ts.date() >= cutoff
    ]
    if not tarballs:
        print("[jorf] aucun tarball dans la fenêtre — abandon", file=sys.stderr)
        return 1

    records = harvest(tarballs, wanted)
    outdir = Path(args.outdir)
    changed = False
    for d in sorted(wanted):
        day_recs = [r for r in records.values() if r["date"] == d]
        if write_digest(d, day_recs, outdir):
            changed = True
            print(f"[jorf] digest {d} : {len(day_recs)} texte(s) — mis à jour")
        else:
            print(f"[jorf] digest {d} : inchangé")
    return 0


if __name__ == "__main__":
    sys.exit(main())
