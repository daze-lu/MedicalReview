"""Group the included reports into studies, deterministically, rather than from reviewers' free text.

A study can appear as several reports: preprint, conference paper, extended journal version. Those must
count as ONE study or the study-level statistics (and the cluster-robust inference that depends on them)
are wrong. Reviewers were asked to assign a study_group, but the versions often carry different titles —
R00798 "Large Language Model Synergy for Ensemble Learning..." (JMIR 2025) and R01072 "One LLM is not
Enough..." (medRxiv 2023) are the same work — so free-text slugs cannot be relied on to agree.

This clusters on evidence instead: a shared identifier, a near-identical title, or a near-identical
abstract. Abstract overlap is the signal that catches a retitled preprint. Every pair that is merged on
similarity alone (no shared identifier) is written out for inspection, so no merge is silent.

Output  screening/S3/study_groups.csv     record_id -> study_id, with how it was grouped
        screening/S3/study_merges.csv     the similarity-only merges, for checking

Usage: python3 screening/tools/study_groups.py [--threshold 0.82]
"""
from __future__ import annotations

import argparse
import csv
import difflib
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
POOL_SRC = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "unique_records.jsonl"
# the settled set, not the pre-adjudication merge
MERGED = S3 / "S3_final.csv"
OUT, MERGES = S3 / "study_groups.csv", S3 / "study_merges.csv"

STOP = re.compile(r"\b(a|an|the|of|for|and|or|in|on|to|with|via|using|towards?|through)\b")
PREPRINT_PREFIX = ("10.1101/", "10.48550/", "10.21203/", "10.31234/", "10.2139/")


def norm(s: str) -> str:
    s = STOP.sub(" ", (s or "").lower())
    return re.sub(r"[^a-z0-9]+", "", s)


def words(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]{4,}", (s or "").lower()) if not STOP.fullmatch(w)}


class UF:
    def __init__(self, keys): self.p = {k: k for k in keys}
    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]; x = self.p[x]
        return x
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb: self.p[max(ra, rb)] = min(ra, rb)


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if (a or b) else 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=float, default=0.82)
    args = ap.parse_args()

    if not MERGED.exists():
        raise SystemExit(f"{MERGED} not found — run s3_finalize.py first")
    included = [r["record_id"] for r in csv.DictReader(MERGED.open(encoding="utf-8"))
                if r.get("include") == "True"]
    src = {}
    for line in POOL_SRC.open(encoding="utf-8"):
        if line.strip():
            d = json.loads(line)
            if d["record_id"] in included:
                src[d["record_id"]] = d
    ids = sorted(src)
    uf = UF(ids)
    reasons: dict[tuple[str, str], str] = {}

    # 1. a shared DOI / PMID / arXiv id is conclusive
    byid = defaultdict(list)
    for rid, r in src.items():
        for key in [("doi", d) for d in r.get("dois") or []] + \
                   [("pmid", str(p)) for p in r.get("pmids") or []] + \
                   [("arxiv", a.split("v")[0]) for a in r.get("arxivs") or []]:
            byid[f"{key[0]}:{key[1]}"].append(rid)
    for k, group in byid.items():
        for other in group[1:]:
            uf.union(group[0], other)
            reasons[tuple(sorted((group[0], other)))] = f"shared {k}"

    # 2. near-identical title, or near-identical abstract (catches a retitled preprint)
    sim_merges = []
    for i, a in enumerate(ids):
        ta, aa = norm(src[a]["title"]), words(src[a].get("abstract", ""))
        for b in ids[i + 1:]:
            if uf.find(a) == uf.find(b):
                continue
            tb, ab = norm(src[b]["title"]), words(src[b].get("abstract", ""))
            t_sim = difflib.SequenceMatcher(None, ta, tb).ratio() if min(len(ta), len(tb)) > 15 else 0.0
            a_sim = jaccard(aa, ab) if min(len(aa), len(ab)) >= 25 else 0.0
            if t_sim >= args.threshold or a_sim >= args.threshold:
                uf.union(a, b)
                why = f"title {t_sim:.2f}" if t_sim >= args.threshold else f"abstract {a_sim:.2f}"
                reasons[tuple(sorted((a, b)))] = why
                pre = [x for x in (a, b)
                       if any(str(d).startswith(PREPRINT_PREFIX) for d in src[x].get("dois") or [])]
                sim_merges.append({"record_a": a, "record_b": b, "basis": why,
                                   "title_a": src[a]["title"][:90], "title_b": src[b]["title"][:90],
                                   "preprint_side": ",".join(pre)})

    groups = defaultdict(list)
    for rid in ids:
        groups[uf.find(rid)].append(rid)
    study_of, n = {}, 0
    for root in sorted(groups):
        n += 1
        for rid in sorted(groups[root]):
            study_of[rid] = f"ST{n:03d}"

    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_id", "study_id", "n_reports_in_study",
                                           "grouped_by", "title", "year", "dois"])
        w.writeheader()
        for rid in ids:
            sid = study_of[rid]
            mates = [k for k, v in study_of.items() if v == sid and k != rid]
            how = "singleton" if not mates else "; ".join(
                sorted({reasons.get(tuple(sorted((rid, m))), "transitive") for m in mates}))
            w.writerow({"record_id": rid, "study_id": sid,
                        "n_reports_in_study": len(mates) + 1, "grouped_by": how,
                        "title": src[rid]["title"][:120], "year": src[rid].get("year", ""),
                        "dois": ";".join(src[rid].get("dois") or [])})
    with MERGES.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_a", "record_b", "basis", "title_a", "title_b",
                                           "preprint_side"])
        w.writeheader(); w.writerows(sim_merges)

    multi = sum(1 for g in groups.values() if len(g) > 1)
    print(f"纳入 report {len(ids)} 份  ->  study {n} 项")
    print(f"  含多份 report 的 study: {multi}")
    print(f"  按相似度（非共享标识符）合并的对: {len(sim_merges)}  -> {MERGES.name} 待核")
    for m in sim_merges[:10]:
        print(f"    {m['record_a']} + {m['record_b']}  [{m['basis']}]  {m['title_a'][:58]}")


if __name__ == "__main__":
    main()
