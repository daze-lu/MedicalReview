"""Build the screening backlog pool (D-038 / D-039): records never screened.

Sources
  1. UNLV supplement clusters not matched in the screened pool
     (search/supplement/unlv_2026-10-17/results/supplement_unique.jsonl, status new or openalex_v3_only)
  2. OpenAlex v3 dev run records that match nothing in the screened pool
     (search/raw/openalex/openalex_dev_20261001T155202.json vs search/dedup/dev_v3_no_openalex/all_records.jsonl)
Both are clustered together with the dedup.py rule (DOI / PMID / arXiv / normalised title >=20 chars, years within 1).
Record ids continue the screened pool's numbering (R05024 ...), so S1-S3 tools work unchanged.

Outputs (this folder)
  pool.jsonl             one merged record per cluster: record_id, title, abstract, year, venue, origin, identifiers
  near_matches_pool.csv  backlog titles >= 0.92 similar to a screened-pool title (checked by hand before screening)
  pool_summary.json
Usage: python3 screening/backlog_2026-12-06/build_pool.py
"""
from __future__ import annotations

import csv
import difflib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "search" / "supplement" / "unlv_2026-10-17"))
sys.path.insert(0, str(ROOT / "search" / "formal"))
import dedup_supplement as ds  # noqa: E402
from common import arxiv_from_doi, norm_doi, norm_title  # noqa: E402

SUPP = ROOT / "search" / "supplement" / "unlv_2026-10-17" / "results" / "supplement_unique.jsonl"
FIRST_ID = 5024


def main() -> None:
    pool = [json.loads(line) for line in ds.POOL.open(encoding="utf-8")]
    pool_idx = ds.build_index(pool, "record_id")

    items: list[dict] = []
    for line in SUPP.open(encoding="utf-8"):
        u = json.loads(line)
        if u["status"] == "in_pool":
            continue
        items.append({"kind": "supplement", "id": u["supp_id"], "title": u["title"], "abstract": u["abstract"],
                      "year": u["year"], "venue": u["venue"], "dois": u["dois"], "pmids": u["pmids"], "arxivs": [],
                      "supp_sources": u["sources"], "supp_source_ids": u["source_ids"], "types": u["types"],
                      "openalex_ids": list(u["openalex_ids"])})
    for r in json.loads(ds.OPENALEX.read_text(encoding="utf-8"))["records"]:
        doi = norm_doi(r.get("doi"))
        rec = {"doi": "" if doi.startswith("10.48550/arxiv.") else doi, "pmid": str(r.get("pmid") or ""),
               "arxiv": r.get("arxiv") or arxiv_from_doi(doi), "title": r.get("title") or "",
               "year": str(r.get("year") or "")[:4]}
        if ds.lookup([rec], pool_idx):
            continue
        items.append({"kind": "openalex", "id": r["openalex_id"], "title": rec["title"],
                      "abstract": r.get("abstract") or "", "year": rec["year"], "venue": r.get("venue") or "",
                      "dois": [rec["doi"]] if rec["doi"] else [], "pmids": [rec["pmid"]] if rec["pmid"] else [],
                      "arxivs": [rec["arxiv"]] if rec["arxiv"] else [], "supp_sources": [], "supp_source_ids": [],
                      "types": [r.get("type") or ""], "openalex_ids": [r["openalex_id"]],
                      "first_pub_date": r.get("first_pub_date") or ""})

    # cluster: explicit OpenAlex-id links plus the shared-identifier rule
    uf = ds.UnionFind(len(items))
    seen: dict[str, int] = {}
    for i, it in enumerate(items):
        keys = [f"oa:{o}" for o in it["openalex_ids"]] + [f"doi:{d}" for d in it["dois"]] \
            + [f"pmid:{p}" for p in it["pmids"]] + [f"arxiv:{a.split('v')[0]}" for a in it["arxivs"]]
        t = norm_title(it["title"])
        if len(t) >= 20:
            keys.append("title:" + t)
        for k in keys:
            if k in seen:
                j = seen[k]
                if not k.startswith("title:") or ds._years_close(it["year"], items[j]["year"]):
                    uf.union(i, j)
            else:
                seen[k] = i
    groups: dict[int, list[dict]] = defaultdict(list)
    for i, it in enumerate(items):
        groups[uf.find(i)].append(it)

    pool_titles = defaultdict(list)
    for p in pool:
        t = norm_title(p["title"])
        if len(t) >= 20:
            pool_titles[t[:12]].append((t, p["record_id"], p["title"], str(p.get("year") or "")))

    out, near = [], []
    for n, members in enumerate(sorted(groups.values(), key=lambda g: min(m["id"] for m in g))):
        best = max(members, key=lambda m: (len(m["abstract"]), len(m["title"])))
        kinds = sorted({m["kind"] for m in members})
        rid = f"R{FIRST_ID + n:05d}"
        rec = {"record_id": rid, "title": best["title"], "abstract": best["abstract"], "year": best["year"],
               "venue": best["venue"], "origin": "+".join(kinds),
               "first_pub_date": next((m.get("first_pub_date") for m in members if m.get("first_pub_date")), ""),
               "dois": sorted({d for m in members for d in m["dois"]}),
               "pmids": sorted({p for m in members for p in m["pmids"]}),
               "arxivs": sorted({a for m in members for a in m["arxivs"]}),
               "openalex_ids": sorted({o for m in members for o in m["openalex_ids"]}),
               "supp_ids": sorted({m["id"] for m in members if m["kind"] == "supplement"}),
               "supp_sources": sorted({s for m in members for s in m["supp_sources"]}),
               "supp_source_ids": sorted({s for m in members for s in m["supp_source_ids"]}),
               "types": sorted({t for m in members for t in m["types"] if t}),
               "n_source_records": len(members)}
        out.append(rec)
        t = norm_title(rec["title"])
        if len(t) >= 20:
            for pt, prid, ptitle, pyear in pool_titles.get(t[:12], []):
                ratio = difflib.SequenceMatcher(None, t, pt).ratio()
                if ratio >= 0.92:
                    near.append([rid, prid, round(ratio, 3), rec["year"], pyear, rec["title"], ptitle])

    with (HERE / "pool.jsonl").open("w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (HERE / "near_matches_pool.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["record_id", "pool_record_id", "title_similarity", "year", "pool_year", "title", "pool_title"])
        w.writerows(near)
    summary = {"items_in": dict(Counter(it["kind"] for it in items)), "clusters": len(out),
               "by_origin": dict(Counter(r["origin"] for r in out)),
               "with_abstract": sum(1 for r in out if len(r["abstract"]) >= 80),
               "without_title": sum(1 for r in out if not r["title"].strip()),
               "year_counts": dict(sorted(Counter(r["year"] or "none" for r in out).items())),
               "record_ids": f"{out[0]['record_id']}..{out[-1]['record_id']}", "near_match_pairs": len(near)}
    (HERE / "pool_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
