"""S3 full-text retrieval manifest for the backlog records (E-031: 307 records advanced from S2).

Same routes and order as screening/tools/s3_manifest.py + resolve_more_routes.py (E-026/E-027),
adapted to the backlog pool, whose records carry OpenAlex IDs instead of Semantic Scholar IDs:
  arxiv        https://arxiv.org/pdf/<id>   (arXiv ID, or a 10.48550/arXiv.<id> DOI)
  pmc          Europe PMC full-text XML (open-access PMC copy found by DOI / PMID)
  acl          https://aclanthology.org/<id>.pdf   (10.18653/v1/... DOIs)
  openalex_oa  OpenAlex best_oa_location / locations[].pdf_url
  s2_oa        Semantic Scholar openAccessPdf
  none         no open route found -> library access (ARB) or 'not retrieved' (X10)
Records with no identifier at all are looked up in OpenAlex by title; a hit is used only if the
normalised title matches exactly (the DOI found is recorded in found_doi for audit).

Also flags records whose full text is already on disk under another record (same DOI / arXiv ID /
normalised title in screening/S3/fulltext_index.csv) so it is not downloaded twice.

Nothing is downloaded here: this is the list the researcher approves before any download.
Only metadata APIs are called, with an honest User-Agent.

Usage: python3 screening/backlog_2026-12-06/s3_manifest_backlog.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "search" / "formal"))
from common import norm_doi, norm_title  # noqa: E402

B = Path(__file__).resolve().parent
IDS, POOL = B / "S3_ids.txt", B / "S2_pool.jsonl"
RA_DIR, RB_DIR = B / "S2" / "RA", B / "S2" / "RB"
OUT, CACHE = B / "S3" / "fulltext_manifest.csv", B / "S3" / "route_lookup_cache.json"
OLD_INDEX = ROOT / "screening" / "S3" / "fulltext_index.csv"
OLD_POOL = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "unique_records.jsonl"

UA = "MedicalReview-SR/1.0 (systematic review; full-text manifest)"
S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=externalIds,openAccessPdf"
OPENALEX = "https://api.openalex.org/works"
EUROPEPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
EST_MB = {"arxiv": 2.0, "pmc": 0.3, "acl": 0.6, "openalex_oa": 1.5, "s2_oa": 1.5, "zenodo": 1.0, "figshare": 1.0, "osf": 1.0, "have": 0.0, "none": 0.0}
PAUSE = 1.1


def get_json(url: str, data: bytes | None = None) -> dict | list | None:
    for attempt in range(5):
        req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < 4:
                time.sleep(5 * (attempt + 1))
                continue
            print(f"  HTTP {e.code} {url[:90]}", file=sys.stderr)
            return None
        except Exception as e:  # URLError, timeout, bad JSON
            print(f"  {type(e).__name__} {url[:90]}", file=sys.stderr)
            time.sleep(3)
    return None


def arxiv_id(rec: dict) -> str:
    if rec.get("arxivs"):
        return re.sub(r"v\d+$", "", rec["arxivs"][0])
    for d in rec.get("dois", []):
        m = re.match(r"10\.48550/arxiv\.(.+)", d, re.I)
        if m:
            return re.sub(r"v\d+$", "", m.group(1))
    return ""


def openalex_work(rec: dict) -> dict | None:
    if rec.get("openalex_ids"):
        wid = rec["openalex_ids"][0].rsplit("/", 1)[-1]
        return get_json(f"{OPENALEX}/{wid}")
    filt = (f"doi:{rec['dois'][0]}" if rec.get("dois") else f"pmid:{rec['pmids'][0]}" if rec.get("pmids") else "")
    if filt:
        res = get_json(f"{OPENALEX}?filter={urllib.parse.quote(filt, safe=':/.')}&per-page=1") or {}
        return (res.get("results") or [None])[0]
    if rec.get("title"):
        q = urllib.parse.quote(re.sub(r"[,:|]", " ", rec["title"])[:250])
        res = get_json(f"{OPENALEX}?filter=title.search:{q}&per-page=5") or {}
        for w in res.get("results", []):
            if norm_title(w.get("title") or "") == norm_title(rec["title"]):
                return w
    return None


def openalex_pdf(work: dict | None) -> str:
    if not work:
        return ""
    for loc in filter(None, [work.get("best_oa_location")] + list(work.get("locations") or [])):
        if loc.get("pdf_url"):
            return loc["pdf_url"]
    return ""


def europepmc_pmcid(doi: str, pmid: str) -> str:
    q = f'DOI:"{doi}"' if doi else (f"EXT_ID:{pmid} AND SRC:MED" if pmid else "")
    if not q:
        return ""
    data = get_json(f"{EUROPEPMC}?query={urllib.parse.quote(q)}&format=json&resultType=core&pageSize=1") or {}
    for res in data.get("resultList", {}).get("result", []):
        if res.get("pmcid") and res.get("isOpenAccess") == "Y":
            return res["pmcid"]
    return ""


def repository_pdf(doi: str) -> tuple[str, str]:
    """(route, url) for open repositories that expose files through a public API."""
    d = doi.lower()
    m = re.match(r"10\.5281/zenodo\.(\d+)", d)
    if m:
        files = (get_json(f"https://zenodo.org/api/records/{m.group(1)}") or {}).get("files") or []
        pdfs = [f["links"]["self"] for f in files if f.get("key", "").lower().endswith(".pdf")]
        return ("zenodo", pdfs[0]) if pdfs else ("", "")
    m = re.match(r"10\.6084/m9\.figshare\.(\d+)", d)
    if m:
        files = (get_json(f"https://api.figshare.com/v2/articles/{m.group(1)}") or {}).get("files") or []
        pdfs = [f["download_url"] for f in files if f.get("name", "").lower().endswith(".pdf")]
        return ("figshare", pdfs[0]) if pdfs else ("", "")
    m = re.match(r"10\.17605/osf\.io/([a-z0-9]+)", d)
    if m:
        return "osf", f"https://osf.io/{m.group(1)}/download"
    return "", ""


def s2_open_access(keys: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for k in range(0, len(keys), 400):
        chunk = keys[k:k + 400]
        res = get_json(S2_BATCH, json.dumps({"ids": chunk}).encode()) or []
        for key, paper in zip(chunk, res):
            url = ((paper or {}).get("openAccessPdf") or {}).get("url") or ""
            if url:
                out[key] = url
        time.sleep(PAUSE)
    return out


def already_on_disk() -> dict[str, tuple[str, str]]:
    """identifier key -> (old record_id, file) for full texts already retrieved in the main S3."""
    if not OLD_INDEX.exists():
        return {}
    idx = {r["record_id"]: r for r in csv.DictReader(OLD_INDEX.open(encoding="utf-8")) if r.get("file")}
    keys: dict[str, tuple[str, str]] = {}
    for line in OLD_POOL.open(encoding="utf-8"):
        r = json.loads(line)
        if r["record_id"] not in idx:
            continue
        hit = (r["record_id"], idx[r["record_id"]]["file"])
        for d in r.get("dois") or []:
            keys[f"doi:{norm_doi(d)}"] = hit
        for a in r.get("arxivs") or []:
            keys[f"arxiv:{re.sub(r'v[0-9]+$', '', a)}"] = hit
        t = norm_title(r.get("title", ""))
        if len(t) >= 20:
            keys[f"title:{t}"] = hit
    return keys


def decisions() -> dict[str, tuple[str, str]]:
    out: dict[str, list[str]] = {}
    for d in (RA_DIR, RB_DIR):
        for f in sorted(d.glob("*.csv")):
            for r in csv.DictReader(f.open(encoding="utf-8")):
                out.setdefault(r["record_id"], []).append(r["decision"])
    return {k: tuple(v) for k, v in out.items()}


def main() -> None:
    wanted = [l.strip() for l in IDS.open(encoding="utf-8") if l.strip()]
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in POOL.open(encoding="utf-8")}
    recs = [pool[i] for i in wanted]
    dec = decisions()
    disk = already_on_disk()
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}

    s2keys = {}
    for r in recs:
        a = arxiv_id(r)
        s2keys[r["record_id"]] = (f"DOI:{r['dois'][0]}" if r.get("dois") else f"ARXIV:{a}" if a
                                  else f"PMID:{r['pmids'][0]}" if r.get("pmids") else None)
    if "s2" not in cache:
        cache["s2"] = s2_open_access(sorted({k for k in s2keys.values() if k}))
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_text(json.dumps(cache, indent=1))

    rows = []
    for n, r in enumerate(recs, 1):
        rid = r["record_id"]
        c = cache.setdefault(rid, {})
        if "openalex" not in c:
            w = openalex_work(r)
            c["openalex"] = {"pdf": openalex_pdf(w), "doi": norm_doi((w or {}).get("doi") or ""),
                             "oa_status": ((w or {}).get("open_access") or {}).get("oa_status", ""),
                             "host": (((w or {}).get("primary_location") or {}).get("source") or {}).get("display_name", "")}
            time.sleep(PAUSE)
        doi = r["dois"][0] if r.get("dois") else c["openalex"]["doi"]
        if "pmcid" not in c:
            c["pmcid"] = europepmc_pmcid(doi, r["pmids"][0] if r.get("pmids") else "")
            time.sleep(PAUSE)
        if "repo" not in c:
            c["repo"] = list(next((repository_pdf(d) for d in r.get("dois", []) if re.match(r"10\.(5281|6084|17605)/", d)), ("", "")))
            time.sleep(PAUSE if c["repo"][0] else 0)
        if n % 25 == 0:
            CACHE.write_text(json.dumps(cache, indent=1))
            print(f"{n}/{len(recs)}", flush=True)

        a = arxiv_id(r)
        routes: list[tuple[str, str]] = []
        if a:
            routes.append(("arxiv", f"https://arxiv.org/pdf/{a}"))
        if c["pmcid"]:
            routes.append(("pmc", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{c['pmcid']}/fullTextXML"))
        routes += [("acl", f"https://aclanthology.org/{d.split('/v1/')[1]}.pdf")
                   for d in r.get("dois", []) if d.lower().startswith("10.18653/v1/")][:1]
        if c["repo"][0]:
            routes.append(tuple(c["repo"]))
        for name, url in (("openalex_oa", c["openalex"]["pdf"]), ("s2_oa", cache["s2"].get(s2keys[rid] or "", ""))):
            dup = any(url == u for _, u in routes) or (a and "arxiv.org" in url)
            if url and not dup:
                routes.append((name, url))
        keys = [f"doi:{norm_doi(d)}" for d in r.get("dois", [])] + ([f"arxiv:{a}"] if a else [])
        t = norm_title(r.get("title", ""))
        keys += [f"title:{t}"] if len(t) >= 20 else []
        have = next((disk[k] for k in keys if k in disk), None)
        if have:
            routes.insert(0, ("have", have[1]))
        routes = routes or [("none", "")]

        ds = dec.get(rid, ())
        rows.append({
            "record_id": rid, "priority": "★★" if ds.count("yes") == 2 else "★" if "yes" in ds else "",
            "RA": ds[0] if ds else "", "RB": ds[1] if len(ds) > 1 else "",
            "title": r.get("title", ""), "year": r.get("year", ""), "venue": r.get("venue", "") or c["openalex"]["host"],
            "has_abstract": "y" if len(r.get("abstract") or "") >= 80 else "n",
            "route": routes[0][0], "url": routes[0][1],
            "alt_routes": " | ".join(f"{k}:{u}" for k, u in routes[1:]),
            "dois": ";".join(r.get("dois", [])), "found_doi": "" if r.get("dois") else c["openalex"]["doi"],
            "pmids": ";".join(r.get("pmids", [])), "arxiv": a, "oa_status": c["openalex"]["oa_status"],
            "already_have_as": have[0] if have else "", "est_mb": EST_MB[routes[0][0]],
        })
    CACHE.write_text(json.dumps(cache, indent=1))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    def prefix(row: dict) -> str:
        d = (row["dois"] or row["found_doi"]).split(";")[0]
        return d.split("/")[0] if d else ("title-only" if not row["pmids"] else "pmid-only")
    none = [x for x in rows if x["route"] == "none"]
    print(json.dumps({
        "records": len(rows), "by_route": Counter(x["route"] for x in rows),
        "est_total_mb": round(sum(x["est_mb"] for x in rows), 1),
        "priority": Counter(x["priority"] or "-" for x in rows),
        "priority_without_open_route": Counter(x["priority"] or "-" for x in none),
        "none_by_doi_prefix": Counter(prefix(x) for x in none).most_common(15),
        "file": str(OUT.relative_to(ROOT))}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
