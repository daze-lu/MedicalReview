"""Deduplicate formal search results across sources (plan §6.4; protocol §11a).

Input : the latest run of the requested run_type for each source in search/raw/<db>/ (records kept un-deduplicated there).
Output: search/dedup/<run_tag>/
  - all_records.jsonl        every retrieved record, normalised, with its cluster id
  - unique_records.jsonl     one merged record per cluster (all identifiers kept)
  - dedup_summary.json       counts per source, per stage, and cluster statistics
  - near_duplicates.csv      title pairs with high similarity that were NOT merged (for manual check)
Clustering: union-find over shared normalised DOI, PMID, arXiv ID, or normalised title (same title, years within 1).
Preprint / proceedings / journal versions with the same title fall into one cluster; they stay listed as separate
reports inside the cluster so that record, report and study counts can be derived later (plan §2.4, §6.4).

Usage: python3 search/formal/dedup.py <run_type: dev|formal> <run_tag> <strategy_version>
  Database runs are taken only from the given strategy version; citation-search runs (no strategy file)
  are taken as the latest run of the run type.
"""
from __future__ import annotations

import csv
import difflib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from common import RAW_DIR, ROOT, arxiv_from_doi, norm_doi, norm_title

SOURCES = ["pubmed", "europepmc", "openalex", "s2", "arxiv", "ieee", "acm", "cnki"]
CITATION_SOURCES = ["s2_citations", "openalex_citations"]  # PRESS R7, PRISMA-S item 5


def latest_run(db: str, run_type: str, version: int | None = None) -> dict | None:
    folder = RAW_DIR / db
    if not folder.exists():
        return None
    runs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(folder.glob(f"{db}_{run_type}_*.json"))]
    if version is not None:
        runs = [r for r in runs if r.get("strategy_file") == f"{db}_v{version}.txt"]
    return runs[-1] if runs else None


def normalise(db: str, rec: dict) -> dict:
    doi = norm_doi(rec.get("doi"))
    arxiv = rec.get("arxiv") or arxiv_from_doi(doi)
    return {
        "source": db,
        "source_id": str(rec.get("pmid") if db == "pubmed" else rec.get("epmc_id") or rec.get("openalex_id")
                         or rec.get("s2_id") or rec.get("arxiv") or rec.get("ieee_id") or rec.get("acm_id")
                         or rec.get("cnki_id") or doi or ""),
        "title": (rec.get("title") or "").strip(),
        "abstract": (rec.get("abstract") or "").strip(),
        "year": str(rec.get("year") or "")[:4],
        "first_pub_date": rec.get("first_pub_date") or "",
        "venue": rec.get("journal") or rec.get("venue") or "",
        "doi": "" if doi.startswith("10.48550/arxiv.") else doi,
        "pmid": str(rec.get("pmid") or ""),
        "pmcid": rec.get("pmcid") or "",
        "arxiv": arxiv,
        "pub_types": rec.get("pub_types") or ([rec["type"]] if rec.get("type") else []),
        "language": rec.get("language") or "",
    }


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def find(self, i: int) -> int:
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[max(ra, rb)] = min(ra, rb)


def cluster(records: list[dict]) -> list[int]:
    uf = UnionFind(len(records))
    first_seen: dict[str, int] = {}
    for i, r in enumerate(records):
        keys = []
        if r["doi"]:
            keys.append("doi:" + r["doi"])
        if r["pmid"]:
            keys.append("pmid:" + r["pmid"])
        if r["arxiv"]:
            keys.append("arxiv:" + r["arxiv"].split("v")[0])
        t = norm_title(r["title"])
        if len(t) >= 20:
            keys.append("title:" + t)
        for k in keys:
            if k in first_seen:
                j = first_seen[k]
                if not k.startswith("title:") or _years_close(records[i]["year"], records[j]["year"]):
                    uf.union(i, j)
            else:
                first_seen[k] = i
    return [uf.find(i) for i in range(len(records))]


def _years_close(a: str, b: str) -> bool:
    if not a or not b:
        return True
    return abs(int(a) - int(b)) <= 1


def merge(members: list[dict]) -> dict:
    """Merged view of one cluster: longest abstract, all identifiers, all sources and reports."""
    best = max(members, key=lambda r: (len(r["abstract"]), len(r["title"])))
    merged = {k: best[k] for k in ("title", "abstract", "year", "first_pub_date", "venue", "language")}
    for key in ("doi", "pmid", "pmcid", "arxiv"):
        merged[key + "s"] = sorted({m[key] for m in members if m[key]})
    merged["sources"] = sorted({m["source"] for m in members})
    merged["years"] = sorted({m["year"] for m in members if m["year"]})
    merged["venues"] = sorted({m["venue"] for m in members if m["venue"]})
    merged["n_source_records"] = len(members)
    return merged


def near_duplicates(unique: list[dict], threshold: float = 0.92) -> list[tuple]:
    by_prefix: dict[str, list[int]] = defaultdict(list)
    keys = [norm_title(u["title"]) for u in unique]
    for i, k in enumerate(keys):
        if len(k) >= 20:
            by_prefix[k[:12]].append(i)
    pairs = []
    for idxs in by_prefix.values():
        for a_pos, a in enumerate(idxs):
            for b in idxs[a_pos + 1:]:
                ratio = difflib.SequenceMatcher(None, keys[a], keys[b]).ratio()
                if threshold <= ratio < 1.0:
                    pairs.append((unique[a]["record_id"], unique[b]["record_id"], round(ratio, 3),
                                  unique[a]["title"], unique[b]["title"]))
    return pairs


def main() -> None:
    run_type, run_tag, version = sys.argv[1], sys.argv[2], int(sys.argv[3])
    out_dir = ROOT / "search" / "dedup" / run_tag
    out_dir.mkdir(parents=True, exist_ok=True)
    records, per_source, run_ids = [], Counter(), {}
    for db in SOURCES + CITATION_SOURCES:
        run = latest_run(db, run_type, version if db in SOURCES else None)
        if run is None:
            continue
        run_ids[db] = run["run_id"]
        for rec in run["records"]:
            records.append(normalise(db, rec))
            per_source[db] += 1
    roots = cluster(records)
    groups: dict[int, list[int]] = defaultdict(list)
    for i, root in enumerate(roots):
        groups[root].append(i)
    unique = []
    for n, (root, idxs) in enumerate(sorted(groups.items())):
        rid = f"R{n + 1:05d}"
        for i in idxs:
            records[i]["record_id"] = rid
        u = merge([records[i] for i in idxs])
        u["record_id"] = rid
        unique.append(u)
    with (out_dir / "all_records.jsonl").open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (out_dir / "unique_records.jsonl").open("w", encoding="utf-8") as f:
        for u in unique:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    pairs = near_duplicates(unique)
    with (out_dir / "near_duplicates.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["record_a", "record_b", "title_similarity", "title_a", "title_b"])
        w.writerows(pairs)
    size_dist = Counter(len(v) for v in groups.values())
    summary = {"run_type": run_type, "run_tag": run_tag, "source_runs": run_ids, "records_per_source": per_source,
               "records_total": len(records), "unique_records": len(unique),
               "duplicates_removed": len(records) - len(unique),
               "cluster_size_distribution": dict(sorted(size_dist.items())),
               "near_duplicate_pairs_for_manual_check": len(pairs)}
    (out_dir / "dedup_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
