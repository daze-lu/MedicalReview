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
# Channel 3: merges that prose similarity cannot see, each justified by extracted VALUES.
MANUAL = S3 / "study_merges_manual.csv"
MANIFEST = ROOT / "extraction" / "v2" / "included_reports.csv"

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


# Words that look like a system name but are shared by unrelated papers; matching on these would
# flag most of the corpus against itself.
GENERIC_NAME = {"abstract", "introduction", "llm", "llms", "gpt", "ai", "mas", "rag", "qa", "medqa",
                "pubmedqa", "medmcqa", "mmlu", "usmle", "medical", "multi", "agent", "agents",
                "framework", "benchmark", "survey", "study", "towards", "evaluating", "rethinking"}


def system_names(title: str) -> set:
    """Distinctive system names in a title: the part before a colon, plus CamelCase/caps-digit tokens.

    A paper names its system in the title far more reliably than two versions of it share wording, so
    this is the signal that survives a full abstract and subtitle rewrite between preprint and
    publication.
    """
    out = set()
    head = (title or "").split(":", 1)[0] if ":" in (title or "") else ""
    for tok in re.split(r"[^A-Za-z0-9+\-]+", f"{head} {title or ''}"):
        if len(tok) < 4 or tok.lower() in GENERIC_NAME:
            continue
        # CamelCase, an internal digit, or ALLCAPS -- the shapes system names actually take
        if (re.search(r"[a-z][A-Z]", tok) or re.search(r"[A-Za-z]\d|\d[A-Za-z]", tok)
                or (tok.isupper() and len(tok) >= 4)):
            out.add(tok.lower())
    return out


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

    # 3. manual merges: two reports of one experiment whose titles and abstracts differ too much for
    #    channel 2 to catch. Admissible only with evidence from extracted values, recorded in the file.
    if MANUAL.exists():
        for m in csv.DictReader(MANUAL.open(encoding="utf-8")):
            a, b = m["record_a"].strip(), m["record_b"].strip()
            if a in uf.p and b in uf.p:
                uf.union(a, b)
                reasons[tuple(sorted((a, b)))] = f"manual: {m['basis']}"
                sim_merges.append({"record_a": a, "record_b": b, "basis": f"manual: {m['basis']}",
                                   "title_a": src[a]["title"][:90], "title_b": src[b]["title"][:90],
                                   "preprint_side": ""})

    # 4. CANDIDATE flag (never an automatic merge): two titles sharing a distinctive system name.
    #    This is what channels 1-2 structurally cannot see. Measured on the real case: R02924
    #    "MDTeamGPT: A Self-Evolving LLM-based Multi-Agent Framework..." and R04866 "MDTeamGPT:
    #    Mitigating Context Collapse..." are the arXiv and ACL versions of ONE study, yet score
    #    title similarity 0.450 and abstract Jaccard 0.000 -- the ACL abstract was rewritten, and
    #    title normalisation dilutes the one shared signal ("MDTeamGPT") to a single token among
    #    fifteen. Flagged for human/ARB verification rather than merged, because a shared system name
    #    can also mean a later paper evaluating an earlier system.
    sysname_candidates = []
    for i, a in enumerate(ids):
        na = system_names(src[a]["title"])
        if not na:
            continue
        for b in ids[i + 1:]:
            if uf.find(a) == uf.find(b):
                continue
            shared_name = na & system_names(src[b]["title"])
            if shared_name:
                sysname_candidates.append({"record_a": a, "record_b": b,
                                           "shared_system_name": ";".join(sorted(shared_name)),
                                           "title_a": src[a]["title"][:90],
                                           "title_b": src[b]["title"][:90]})
    if sysname_candidates:
        with (S3 / "study_sysname_candidates.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(sysname_candidates[0]))
            w.writeheader(); w.writerows(sysname_candidates)

    groups = defaultdict(list)
    for rid in ids:
        groups[uf.find(rid)].append(rid)

    # study_id must be STABLE across runs: 4,739 extraction rows already carry it, and a sequential
    # recount would shift every id above a newly merged group and silently break that join. So a group
    # keeps the lowest id its members already had; merging leaves a GAP where the absorbed id was,
    # which is a visible record of the merge rather than a renumbering.
    # The authoritative prior numbering is the EXTRACTION MANIFEST, not this script's own last output:
    # every extracted row carries the manifest's study_id, so the manifest is what must stay joinable.
    # Reversing this once produced a real collision — a regenerated study_groups.csv gave the merged
    # study ST074 while the manifest's ST074 was a different study (R02744, KAMAC).
    prior: dict[str, str] = {}
    for src_file in (MANIFEST, OUT):
        if src_file.exists():
            for r in csv.DictReader(src_file.open(encoding="utf-8")):
                if r.get("study_id"):
                    prior.setdefault(r["record_id"], r["study_id"])
    used = set(prior.values())
    study_of: dict[str, str] = {}
    fresh = max((int(v[2:]) for v in used if v.startswith("ST") and v[2:].isdigit()), default=0)
    for root in sorted(groups, key=lambda r: sorted(groups[r])):
        have = sorted({prior[rid] for rid in groups[root] if rid in prior})
        if have:
            sid = have[0]
        else:
            fresh += 1
            while f"ST{fresh:03d}" in used:
                fresh += 1
            sid = f"ST{fresh:03d}"
            used.add(sid)
        for rid in sorted(groups[root]):
            study_of[rid] = sid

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
    print(f"纳入 report {len(ids)} 份  ->  study {len(set(study_of.values()))} 项")
    print(f"  含多份 report 的 study: {multi}")
    print(f"  按相似度（非共享标识符）合并的对: {len(sim_merges)}  -> {MERGES.name} 待核")
    for m in sim_merges[:10]:
        print(f"    {m['record_a']} + {m['record_b']}  [{m['basis']}]  {m['title_a'][:58]}")


if __name__ == "__main__":
    main()
