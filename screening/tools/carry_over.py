"""Carry screening decisions from one deduplicated pool to another (e.g. dev pool -> formal pool).

Screening can start on the pre-freeze pool; when the formal pool is built, each formal record is linked to earlier
records through shared identifiers (DOI, PMID, arXiv ID, normalised title). A formal record inherits the earlier
merged decision only when every linked earlier record carries the same stage outcome; records with no link, or with
conflicting links, are listed for (re)screening. Nothing is inferred from outcomes of other records.

Usage: python3 screening/tools/carry_over.py <old_unique.jsonl> <old_merged.csv> <new_unique.jsonl> <out_dir>
  old_merged.csv: output of `screen_tools.py merge` (columns record_id, advance, ...)
Writes <out_dir>/carried.csv (new record_id, old record_ids, advance) and <out_dir>/to_screen.jsonl.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


def norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9一-鿿]+", "", (t or "").lower())


def keys(rec: dict) -> set[str]:
    out = {f"doi:{d}" for d in rec.get("dois", [])} | {f"pmid:{p}" for p in rec.get("pmids", [])} | \
          {f"arxiv:{a.split('v')[0]}" for a in rec.get("arxivs", [])}
    t = norm_title(rec.get("title", ""))
    if len(t) >= 20:
        out.add(f"title:{t}")
    return out


def main() -> None:
    old_unique, old_merged, new_unique, out_dir = map(Path, sys.argv[1:5])
    advance = {r["record_id"]: r["advance"] for r in csv.DictReader(old_merged.open(encoding="utf-8"))}
    index: dict[str, set[str]] = defaultdict(set)
    for line in old_unique.open(encoding="utf-8"):
        rec = json.loads(line)
        if rec["record_id"] in advance:
            for k in keys(rec):
                index[k].add(rec["record_id"])
    out_dir.mkdir(parents=True, exist_ok=True)
    carried, to_screen = [], []
    for line in new_unique.open(encoding="utf-8"):
        rec = json.loads(line)
        linked = set().union(*(index.get(k, set()) for k in keys(rec)))
        outcomes = {advance[r] for r in linked}
        if linked and len(outcomes) == 1:
            carried.append({"record_id": rec["record_id"], "old_record_ids": "|".join(sorted(linked)),
                            "advance": outcomes.pop()})
        else:
            to_screen.append({**rec, "carry_status": "conflict" if linked else "new"})
    with (out_dir / "carried.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_id", "old_record_ids", "advance"])
        w.writeheader()
        w.writerows(carried)
    with (out_dir / "to_screen.jsonl").open("w", encoding="utf-8") as fh:
        for rec in to_screen:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps({"carried": len(carried), "to_screen_new": sum(r["carry_status"] == "new" for r in to_screen),
                      "to_screen_conflict": sum(r["carry_status"] == "conflict" for r in to_screen)}))


if __name__ == "__main__":
    main()
