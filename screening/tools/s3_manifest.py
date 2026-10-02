"""Build the S3 full-text retrieval manifest (plan §6.1 S3; PRISMA 'reports sought for retrieval').

For every record that advances past S2/S2b, list the open routes to its full text, best first:
  arxiv     https://arxiv.org/pdf/<id>                       (latest version; version history kept by arXiv)
  pmc       Europe PMC full-text XML for PMC open-access articles
  acl       https://aclanthology.org/<anthology id>.pdf       (10.18653/v1/... DOIs)
  s2_oa     Semantic Scholar `openAccessPdf` URL (batch API; paperId, DOI, arXiv or PMID as key)
  none      no open route found -> publisher access needed (ARB) or 'not retrieved' (X10)
Nothing is downloaded here; the manifest is what the user approves before any download.

Usage: python3 screening/tools/s3_manifest.py <ids.txt> <out.csv>
  ids.txt: one record_id per line (the S3 set).
"""
from __future__ import annotations

import csv
import json
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POOL = ROOT / "screening" / "S2" / "pool.jsonl"
SOURCE_RECORDS = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "all_records.jsonl"
S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=externalIds,openAccessPdf,isOpenAccess"
USER_AGENT = "MedicalReview-SR/1.0 (systematic review; full-text manifest)"
EST_MB = {"arxiv": 2.0, "pmc": 0.3, "acl": 0.6, "s2_oa": 1.5, "none": 0.0}  # typical sizes for the approval summary
S2_CHUNK = 400


def identifiers() -> dict[str, dict]:
    ids: dict[str, dict] = {}
    for r in map(json.loads, POOL.open(encoding="utf-8")):
        ids[r["record_id"]] = {"title": r.get("title", ""), "year": r.get("year", ""), "arxiv": r.get("arxivs", []),
                               "pmcid": r.get("pmcids", []), "doi": r.get("dois", []), "pmid": r.get("pmids", []),
                               "s2": []}
    for r in map(json.loads, SOURCE_RECORDS.open(encoding="utf-8")):
        if r["record_id"] in ids and r["source"] in ("s2", "s2_citations") and r.get("source_id"):
            ids[r["record_id"]]["s2"].append(r["source_id"])
    return ids


def s2_key(rec: dict) -> str | None:
    if rec["s2"]:
        return rec["s2"][0]
    if rec["doi"]:
        return f"DOI:{rec['doi'][0]}"
    if rec["arxiv"]:
        return f"ARXIV:{rec['arxiv'][0].split('v')[0]}"
    if rec["pmid"]:
        return f"PMID:{rec['pmid'][0]}"
    return None


def s2_open_access(keys: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for k in range(0, len(keys), S2_CHUNK):
        chunk = keys[k:k + S2_CHUNK]
        body = json.dumps({"ids": chunk}).encode()
        for attempt in range(6):
            req = urllib.request.Request(S2_BATCH, data=body, headers={"Content-Type": "application/json",
                                                                      "User-Agent": USER_AGENT})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    res = json.loads(r.read())
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 5:
                    raise
                time.sleep(5 * (attempt + 1))
        for key, paper in zip(chunk, res):
            url = ((paper or {}).get("openAccessPdf") or {}).get("url") or ""
            if url:
                out[key] = url
        time.sleep(1.2)
    return out


def routes(rec: dict, s2_url: str) -> list[tuple[str, str]]:
    out = [("arxiv", f"https://arxiv.org/pdf/{a.split('v')[0]}") for a in rec["arxiv"][:1]]
    out += [("pmc", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{p}/fullTextXML") for p in rec["pmcid"][:1]]
    out += [("acl", f"https://aclanthology.org/{d.split('/v1/')[1]}.pdf") for d in rec["doi"]
            if d.startswith("10.18653/v1/")][:1]
    if s2_url and not any(s2_url.startswith(u.split("/pdf/")[0]) for _, u in out):
        out.append(("s2_oa", s2_url))
    return out or [("none", "")]


def main() -> None:
    wanted = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    out = Path(sys.argv[2])
    ids = identifiers()
    missing = [i for i in wanted if i not in ids]
    if missing:
        raise SystemExit(f"record IDs not in the S2 pool: {missing[:10]}")
    keys = {i: s2_key(ids[i]) for i in wanted}
    oa = s2_open_access(sorted({k for k in keys.values() if k}))
    rows = []
    for i in wanted:
        r = routes(ids[i], oa.get(keys[i] or "", ""))
        rows.append([i, ids[i]["title"], ids[i]["year"], r[0][0], r[0][1], " | ".join(f"{a}:{u}" for a, u in r[1:]),
                     ";".join(ids[i]["doi"]), EST_MB[r[0][0]]])
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "title", "year", "route", "url", "alt_routes", "dois", "est_mb"])
        w.writerows(rows)
    by_route = Counter(r[3] for r in rows)
    print(json.dumps({"records": len(rows), "by_route": by_route,
                      "est_total_mb": round(sum(r[7] for r in rows), 1), "file": str(out)}))


if __name__ == "__main__":
    main()
