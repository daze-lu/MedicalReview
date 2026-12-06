"""Deduplicate the UNLV supplementary database exports (2026-12-06) and compare them with the screened pool.

Input  : raw/*.ris in this folder (Embase articles + trials, Scopus, Web of Science in two ranges).
Compare: search/dedup/dev_v3_no_openalex/all_records.jsonl  (the pool that went through S1-S3; record_id R#####)
         search/raw/openalex/openalex_dev_20261001T155202.json (OpenAlex v3 dev run, reported separately because it is
         not part of the screened pool; see protocol/failures.md / D-011)
Output : results/
  - supplement_all_records.jsonl   every exported record, normalised, with supplement cluster id
  - supplement_unique.jsonl        one merged record per supplement cluster, with pool status and matched record_ids
  - new_records.csv                clusters with no identifier/title match in the screened pool -> dual screening
  - near_matches.csv               new clusters whose title is >= 0.92 similar to a pool title (manual check)
  - sentinel_recall.csv            whether each sentinel was retrieved by each supplementary export
  - summary.json                   counts per source, overlap between sources, pool status
Matching follows search/formal/dedup.py: shared normalised DOI, PMID, arXiv ID, or normalised title (>=20 chars) with
years within 1. Records are never dropped for year or type here; year counts are reported.

Usage: python3 search/supplement/unlv_2026-10-17/dedup_supplement.py
"""
from __future__ import annotations

import csv
import difflib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "search" / "formal"))
from common import arxiv_from_doi, norm_doi, norm_title  # noqa: E402
from dedup import UnionFind, _years_close  # noqa: E402

RAW = HERE / "raw"
OUT = HERE / "results"
POOL = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "all_records.jsonl"
OPENALEX = ROOT / "search" / "raw" / "openalex" / "openalex_dev_20261001T155202.json"
SENTINELS = json.loads((ROOT / "search" / "sentinel.json").read_text(encoding="utf-8"))

FILES = {
    "embase": ["embase_union_articles_20261206.ris"],
    "embase_trials": ["embase_union_trials_20261206.ris"],
    "scopus": ["scopus_union_20261206.ris"],
    "wos": ["wos_union_0001-1000_20261206.ris", "wos_union_1001-1676_20261206.ris"],
}
TAG = re.compile(r"^([A-Z][A-Z0-9])  - ?(.*)$")


def parse_ris(path: Path) -> list[dict[str, list[str]]]:
    """RIS -> list of {tag: [values]}; untagged lines continue the previous value."""
    recs, cur, last = [], None, None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = TAG.match(line)
        if m:
            tag, val = m.groups()
            if tag == "TY":
                cur, last = defaultdict(list), None
            if cur is None:
                continue
            if tag == "ER":
                recs.append(dict(cur))
                cur, last = None, None
                continue
            cur[tag].append(val.strip())
            last = tag
        elif cur is not None and last and line.strip():
            cur[last][-1] += " " + line.strip()
    return recs


def first(r: dict, *tags: str) -> str:
    for t in tags:
        if r.get(t) and r[t][0]:
            return r[t][0]
    return ""


def year_of(s: str) -> str:
    m = re.search(r"(19|20)\d{2}", s or "")
    return m.group(0) if m else ""


def normalise(db: str, r: dict) -> dict:
    blob = " ".join(v for vals in r.values() for v in vals)
    doi = norm_doi(first(r, "DO"))
    pmid = ""
    if db == "embase":
        pmid = first(r, "C5")
        sid = first(r, "U2")
        title, abstract, year = first(r, "T1", "TI"), first(r, "N2", "AB"), year_of(first(r, "Y1", "PY"))
    elif db == "embase_trials":
        sid = first(r, "AN")
        title, abstract, year = first(r, "TI"), first(r, "AB", "N2"), year_of(first(r, "Y1", "Y2"))
    elif db == "scopus":
        pmid = first(r, "C2")
        m = re.search(r"EID:\s*(2-s2\.0-\d+)", blob)
        sid = m.group(1) if m else doi
        title, abstract, year = first(r, "TI"), first(r, "AB"), year_of(first(r, "PY"))
    else:  # wos: AN shares a line with WE in this export, so take the accession number from anywhere
        m = re.search(r"WOS:\d+", blob)
        sid = m.group(0) if m else doi
        title, abstract, year = first(r, "TI"), first(r, "AB"), year_of(first(r, "PY"))
    pmid = pmid if re.fullmatch(r"\d{4,9}", pmid or "") else ""
    arxiv = arxiv_from_doi(doi)
    return {"source": db, "source_id": sid, "title": title.strip(), "abstract": abstract.strip(), "year": year,
            "doi": "" if doi.startswith("10.48550/arxiv.") else doi, "pmid": pmid, "arxiv": arxiv,
            "type": first(r, "M3", "TY"), "venue": first(r, "JF", "T2", "JO")}


def keys_of(r: dict) -> list[str]:
    ks = []
    if r.get("doi"):
        ks.append("doi:" + r["doi"])
    if r.get("pmid"):
        ks.append("pmid:" + str(r["pmid"]))
    if r.get("arxiv"):
        ks.append("arxiv:" + r["arxiv"].split("v")[0])
    t = norm_title(r.get("title"))
    if len(t) >= 20:
        ks.append("title:" + t)
    return ks


def cluster(records: list[dict]) -> list[int]:
    uf = UnionFind(len(records))
    seen: dict[str, int] = {}
    for i, r in enumerate(records):
        for k in keys_of(r):
            if k in seen:
                j = seen[k]
                if not k.startswith("title:") or _years_close(r["year"], records[j]["year"]):
                    uf.union(i, j)
            else:
                seen[k] = i
    return [uf.find(i) for i in range(len(records))]


def build_index(records: list[dict], id_field: str) -> dict[str, list[tuple[str, str]]]:
    """key -> [(id, year)]"""
    idx: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for r in records:
        for k in keys_of(r):
            idx[k].append((r[id_field], str(r.get("year") or "")[:4]))
    return idx


def lookup(members: list[dict], idx: dict) -> set[str]:
    hits = set()
    for m in members:
        for k in keys_of(m):
            for rid, yr in idx.get(k, []):
                if not k.startswith("title:") or _years_close(m["year"], yr):
                    hits.add(rid)
    return hits


def sentinel_hit(s: dict, r: dict) -> bool:
    dois = {norm_doi(d) for d in [s.get("doi")] + s.get("doi_versions", []) if d}
    if r["doi"] and r["doi"] in dois:
        return True
    if s.get("pmid") and r["pmid"] == str(s["pmid"]):
        return True
    if s.get("arxiv") and r["arxiv"] == s["arxiv"]:
        return True
    return norm_title(r["title"]) == norm_title(s["title"])


def main() -> None:
    OUT.mkdir(exist_ok=True)
    records: list[dict] = []
    per_file = {}
    for db, files in FILES.items():
        for f in files:
            rs = [normalise(db, r) for r in parse_ris(RAW / f)]
            per_file[f] = len(rs)
            records += rs
    roots = cluster(records)
    for r, c in zip(records, roots):
        r["cluster"] = c

    pool = [json.loads(line) for line in POOL.open(encoding="utf-8")]
    pool_idx = build_index(pool, "record_id")
    oa = json.loads(OPENALEX.read_text(encoding="utf-8"))["records"]
    for r in oa:
        r["doi"] = norm_doi(r.get("doi"))
        r["arxiv"] = r.get("arxiv") or arxiv_from_doi(r["doi"])
        r["pmid"] = str(r.get("pmid") or "")
    oa_idx = build_index(oa, "openalex_id")
    pool_titles = {}
    for p in pool:
        t = norm_title(p["title"])
        if len(t) >= 20:
            pool_titles.setdefault(t, p["record_id"])
    by_prefix = defaultdict(list)
    for t, rid in pool_titles.items():
        by_prefix[t[:12]].append((t, rid))

    groups: dict[int, list[dict]] = defaultdict(list)
    for r in records:
        groups[r["cluster"]].append(r)
    unique, new_rows, near_rows = [], [], []
    for n, (c, members) in enumerate(sorted(groups.items()), start=1):
        best = max(members, key=lambda m: (len(m["abstract"]), len(m["title"])))
        pool_ids = sorted(lookup(members, pool_idx))
        oa_ids = sorted(lookup(members, oa_idx))
        status = "in_pool" if pool_ids else ("openalex_v3_only" if oa_ids else "new")
        u = {"supp_id": f"U{n:05d}", "status": status, "pool_record_ids": pool_ids, "openalex_ids": oa_ids,
             "title": best["title"], "abstract": best["abstract"], "year": best["year"],
             "years": sorted({m["year"] for m in members if m["year"]}),
             "dois": sorted({m["doi"] for m in members if m["doi"]}),
             "pmids": sorted({m["pmid"] for m in members if m["pmid"]}),
             "sources": sorted({m["source"] for m in members}),
             "source_ids": sorted({f"{m['source']}:{m['source_id']}" for m in members}),
             "types": sorted({m["type"] for m in members if m["type"]}),
             "venue": best["venue"], "n_source_records": len(members)}
        unique.append(u)
        if status != "in_pool":
            new_rows.append(u)
            t = norm_title(u["title"])
            if len(t) >= 20:
                for pt, rid in by_prefix.get(t[:12], []):
                    ratio = difflib.SequenceMatcher(None, t, pt).ratio()
                    if ratio >= 0.92:
                        near_rows.append((u["supp_id"], rid, round(ratio, 3), u["title"]))
        for m in members:
            m["supp_id"] = u["supp_id"]

    with (OUT / "supplement_all_records.jsonl").open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps({k: v for k, v in r.items() if k != "cluster"}, ensure_ascii=False) + "\n")
    with (OUT / "supplement_unique.jsonl").open("w", encoding="utf-8") as f:
        for u in unique:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    with (OUT / "new_records.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["supp_id", "status", "openalex_ids", "year", "sources", "dois", "pmids", "types", "title"])
        for u in new_rows:
            w.writerow([u["supp_id"], u["status"], ";".join(u["openalex_ids"]), u["year"], ";".join(u["sources"]),
                        ";".join(u["dois"]), ";".join(u["pmids"]), ";".join(u["types"]), u["title"]])
    with (OUT / "near_matches.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["supp_id", "pool_record_id", "title_similarity", "supp_title"])
        w.writerows(near_rows)

    # sentinel recall per export
    srcs = list(FILES)
    with (OUT / "sentinel_recall.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sentinel", "title"] + srcs + ["retrieved_any_supplement"])
        sent_summary = {}
        for s in SENTINELS:
            row = []
            for db in srcs:
                row.append("Y" if any(sentinel_hit(s, r) for r in records if r["source"] == db) else "N")
            w.writerow([s["id"], s["title"][:80]] + row + ["Y" if "Y" in row else "N"])
            sent_summary[s["id"]] = dict(zip(srcs, row))

    by_src = Counter(r["source"] for r in records)
    within_src_clusters = {db: len({r["cluster"] for r in records if r["source"] == db}) for db in srcs}
    combos = Counter("+".join(u["sources"]) for u in unique)
    status = Counter(u["status"] for u in unique)
    new_by_src = Counter(s for u in new_rows if u["status"] == "new" for s in u["sources"])
    only_src_new = Counter(u["sources"][0] for u in new_rows if u["status"] == "new" and len(u["sources"]) == 1)
    summary = {
        "inputs": per_file,
        "records_total": len(records),
        "records_per_source": dict(by_src),
        "clusters_within_each_source": within_src_clusters,
        "records_without_title": sum(1 for r in records if not r["title"]),
        "year_counts": dict(sorted(Counter(r["year"] or "none" for r in records).items())),
        "unique_clusters": len(unique),
        "source_combinations": dict(combos.most_common()),
        "pool": {"file": str(POOL.relative_to(ROOT)), "records": len(pool),
                 "unique_record_ids": len({p["record_id"] for p in pool})},
        "status_counts": dict(status),
        "pool_record_ids_matched": len({rid for u in unique for rid in u["pool_record_ids"]}),
        "new_clusters_by_source_any": dict(new_by_src),
        "new_clusters_single_source": dict(only_src_new),
        "near_match_pairs_for_manual_check": len(near_rows),
        "sentinel_retrieved": sent_summary,
        "matching": "DOI / PMID / arXiv ID / normalised title (>=20 chars, years within 1); same rule as dedup.py",
    }
    # Pre-existing gap (reported, not fixed here): OpenAlex v3 records that match nothing in the screened pool.
    oa_unscreened = [r for r in oa if not lookup([{**r, "year": str(r.get("year") or "")[:4]}], pool_idx)]
    oa_ids_in_supp = {i for u in unique for i in u["openalex_ids"]}
    summary["openalex_v3_gap"] = {
        "openalex_v3_records": len(oa),
        "match_nothing_in_screened_pool": len(oa_unscreened),
        "of_which_also_in_this_supplement": sum(1 for r in oa_unscreened if r["openalex_id"] in oa_ids_in_supp),
        "screening_backlog_supplement_new_plus_openalex_gap_records":
            status["new"] + len(oa_unscreened),
        "note": "OpenAlex v3 (2026-10-01) was never merged into the screened pool (D-011 carry-over not run). "
                "Backlog is a record count before deduplicating the OpenAlex gap records among themselves.",
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("records_per_source", "unique_clusters", "status_counts",
                                              "pool_record_ids_matched", "new_clusters_single_source",
                                              "near_match_pairs_for_manual_check", "year_counts")}, indent=1))


if __name__ == "__main__":
    main()
