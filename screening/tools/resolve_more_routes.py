"""Find open-access routes that the original manifest could not: OpenAlex was quota-blocked when
screening/S3/fulltext_manifest.csv was built, so its open-access locations were never consulted.

For every record that currently has route 'none' (or whose download failed), this queries
  1. OpenAlex  /works?filter=doi:<doi> | pmid:<pmid>   -> best_oa_location / locations[].pdf_url
  2. Europe PMC /search?query=DOI:"<doi>"              -> an open-access PMCID the dedup record lacked
and writes any new route it finds. Nothing is downloaded here.

Output  screening/S3/extra_routes.csv            record_id, route, url, found_via  (audit trail)
        screening/S3/fulltext_manifest_v2.csv    the manifest with those routes filled in
No row of the original manifest is ever weakened: an existing route is kept and the new one is
appended to alt_routes, so the approved manifest stays a subset of the amended one.

Usage: python3 screening/tools/resolve_more_routes.py [--limit N]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
MANIFEST, INDEX = S3 / "fulltext_manifest.csv", S3 / "fulltext_index.csv"
EXTRA, OUT_MANIFEST = S3 / "extra_routes.csv", S3 / "fulltext_manifest_v2.csv"
POOL = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "unique_records.jsonl"

USER_AGENT = "MedicalReview-SR/1.0 (systematic review; open-access route resolution)"
OPENALEX = "https://api.openalex.org/works"
EUROPEPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
PAUSE_S = 1.1
TIMEOUT_S = 60
EXTRA_FIELDS = ["record_id", "route", "url", "found_via", "note"]


def get_json(url: str) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        print(f"    HTTP {e.code} {url[:80]}", file=sys.stderr)
    except Exception as e:                                   # URLError, timeout, bad JSON
        print(f"    {type(e).__name__} {url[:80]}", file=sys.stderr)
    return None


def openalex_pdf(doi: str, pmid: str) -> tuple[str, str] | None:
    """(pdf_url, note) from any open location OpenAlex knows about."""
    filt = f"doi:{doi}" if doi else (f"pmid:{pmid}" if pmid else "")
    if not filt:
        return None
    data = get_json(f"{OPENALEX}?filter={urllib.parse.quote(filt, safe=':/.')}&per-page=1")
    if not data or not data.get("results"):
        return None
    work = data["results"][0]
    locs = [work.get("best_oa_location")] + list(work.get("locations") or [])
    for loc in filter(None, locs):
        url = loc.get("pdf_url")
        if url:
            return url, f"oa_status={work.get('open_access', {}).get('oa_status')}"
    return None


def europepmc_pmcid(doi: str) -> tuple[str, str] | None:
    """(pmcid, note) when Europe PMC has an open-access PMC copy the dedup record missed."""
    if not doi:
        return None
    q = urllib.parse.quote(f'DOI:"{doi}"')
    data = get_json(f"{EUROPEPMC}?query={q}&format=json&resultType=core&pageSize=1")
    for res in (data or {}).get("resultList", {}).get("result", []):
        pmcid = res.get("pmcid")
        if pmcid and res.get("isOpenAccess") == "Y":
            return pmcid, f"inEPMC={res.get('inEPMC')}"
    return None


def needs_work(row: dict, idx: dict[str, dict]) -> bool:
    status = (idx.get(row["record_id"]) or {}).get("status", "")
    return row["route"] == "none" or status in ("no_open_route", "failed")


def append_alt(row: dict, route: str, url: str) -> dict:
    """A new row with the route appended; the original row object is left untouched."""
    new = dict(row)
    if new["route"] == "none" or not new["url"]:
        new["route"], new["url"] = route, url
    else:
        parts = [p for p in new.get("alt_routes", "").split(" | ") if p.strip()]
        new["alt_routes"] = " | ".join(parts + [f"{route}:{url}"])
    return new


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    args = ap.parse_args()

    rows = list(csv.DictReader(MANIFEST.open(encoding="utf-8")))
    idx = {r["record_id"]: r for r in csv.DictReader(INDEX.open(encoding="utf-8"))} if INDEX.exists() else {}
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in POOL.open(encoding="utf-8") if l.strip()}

    todo = [r for r in rows if needs_work(r, idx)]
    todo = todo[:args.limit] if args.limit else todo
    print(f"{len(todo)} records to resolve")

    found: dict[str, tuple[str, str, str, str]] = {}
    for n, row in enumerate(todo, start=1):
        rec = pool.get(row["record_id"], {})
        doi = next((d for d in (rec.get("dois") or []) if d), "") or next(
            (d for d in row["dois"].split(";") if d), "")
        pmid = next((p for p in (rec.get("pmids") or []) if p), "")

        hit = openalex_pdf(doi, pmid)
        if hit:
            found[row["record_id"]] = ("openalex_oa", hit[0], "openalex", hit[1])
        else:
            time.sleep(PAUSE_S)
            pmc = europepmc_pmcid(doi)
            if pmc:
                url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc[0]}/fullTextXML"
                found[row["record_id"]] = ("pmc", url, "europepmc", pmc[1])
        print(f"{n}/{len(todo)} {row['record_id']} "
              f"{'-> ' + found[row['record_id']][0] if row['record_id'] in found else 'no new route'}", flush=True)
        time.sleep(PAUSE_S)

    with EXTRA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=EXTRA_FIELDS)
        w.writeheader()
        for rid, (route, url, via, note) in sorted(found.items()):
            w.writerow({"record_id": rid, "route": route, "url": url, "found_via": via, "note": note})

    amended = [append_alt(r, *found[r["record_id"]][:2]) if r["record_id"] in found else dict(r) for r in rows]
    with OUT_MANIFEST.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(amended)
    print(f"new routes for {len(found)} / {len(todo)} records -> {EXTRA.relative_to(ROOT)}")
    print(f"amended manifest -> {OUT_MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
