"""Prepare S2b: re-screen, on title + abstract, every S2 record that was judged on its title alone and whose abstract
was retrieved afterwards (screening/S2/abstract_retrieval/*.jsonl, usable rows only). Scope per D-012: both the
records that advanced on the title and those both reviewers excluded on the title, so the correction is symmetric.

The S2b decision replaces the title-only S2 decision for these records; the merge rule is unchanged (advance if either
reviewer says yes or maybe). Reviewers see only record_id, title, year, venue and the retrieved abstract, never the
earlier S2 decisions.

Usage: python3 screening/tools/s2b_prep.py [batch_size]
Writes screening/S2b/pool.jsonl (with abstract provenance), screening/S2b/batches/S2b_batch_NN.jsonl, and prints counts.
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S2 = ROOT / "screening" / "S2"
OUT = ROOT / "screening" / "S2b"
SEED = 20260925
BATCH_FIELDS = ["record_id", "title", "year", "venue", "abstract"]


def title_only_ids(pool: dict[str, dict]) -> set[str]:
    return {i for i, r in pool.items() if not (r.get("abstract") or "").strip(" .,;")}


def retrieved() -> dict[str, dict]:
    """First usable retrieval per record, in file-name order (acl, acm, arxiv, cnki, ieee, openalex ...)."""
    out: dict[str, dict] = {}
    for f in sorted((S2 / "abstract_retrieval").glob("*.jsonl")):
        for line in f.open(encoding="utf-8"):
            r = json.loads(line)
            if r["usable"] and r["record_id"] not in out:
                out[r["record_id"]] = r
    return out


def main() -> None:
    size = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    pool = {r["record_id"]: r for r in map(json.loads, (S2 / "pool.jsonl").open(encoding="utf-8"))}
    got = retrieved()
    ids = sorted(title_only_ids(pool) & set(got))
    random.Random(SEED).shuffle(ids)
    OUT.mkdir(exist_ok=True)
    (OUT / "batches").mkdir(exist_ok=True)
    recs = []
    for i in ids:
        g = got[i]
        recs.append({**{k: pool[i].get(k, "") for k in ("record_id", "title", "year", "venue")},
                     "abstract": g["abstract"], "abstract_source": g["source"], "abstract_url": g["url"],
                     "abstract_run": g["run"], "page_title": g["page_title"]})
    with (OUT / "pool.jsonl").open("w", encoding="utf-8") as fh:
        for r in recs:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    for k in range(0, len(recs), size):
        with (OUT / "batches" / f"S2b_batch_{k // size + 1:02d}.jsonl").open("w", encoding="utf-8") as fh:
            for r in recs[k:k + size]:
                fh.write(json.dumps({f: r[f] for f in BATCH_FIELDS}, ensure_ascii=False) + "\n")
    print(json.dumps({"title_only_in_S2": len(title_only_ids(pool)), "with_retrieved_abstract": len(ids),
                      "batches": (len(ids) + size - 1) // size, "seed": SEED}))


if __name__ == "__main__":
    main()
