"""S2 report: agreement statistics, ARB spot-check sample, review list for citation chasing, S2b work list.

Reads the merged S2 decisions (screen_tools.py merge), both reviewers' CSVs (reason codes, notes), the batch files
and the S2 pool. Writes:
  S2/S2_stats.json                 kappa overall, per batch, batches 03-04 (independence incident, failures.md),
                                   by abstract presence; RA x RB yes/maybe/no table; reason-code agreement
  S2/arb_spotcheck_S2.csv          random 10% of records both reviewers excluded (seed below), for the ARB
  S2/reviews_for_citation_chasing.csv   records either reviewer flagged `review_for_citation_chasing`
  S2/s2b_worklist.csv              advancing records that were judged without an abstract (S2b, E-023)

Usage: python3 screening/tools/s2_report.py
"""
from __future__ import annotations

import csv
import json
import math
import random
from collections import Counter
from pathlib import Path

from screen_tools import INCLUDE, cohen_kappa, read_decisions

S2 = Path(__file__).resolve().parents[1] / "S2"
SEED = 20260925
SPOTCHECK_FRACTION = 0.10
INCIDENT_BATCHES = {3, 4}  # shared-scratchpad incident, failures.md
REVIEW_FLAG = "review_for_citation_chasing"


def batch_index() -> dict[str, int]:
    out = {}
    for f in sorted((S2 / "batches").glob("S2_batch_*.jsonl")):
        b = int(f.stem.rsplit("_", 1)[1])
        for line in f.open(encoding="utf-8"):
            out[json.loads(line)["record_id"]] = b
    return out


def kappa_for(ids: list[str], ra: dict, rb: dict) -> dict:
    if not ids:
        return {"n": 0}
    return cohen_kappa([ra[i]["decision"] in INCLUDE for i in ids], [rb[i]["decision"] in INCLUDE for i in ids])


def write_csv(path: Path, header: list[str], rows: list[list]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def main() -> None:
    ra, rb = read_decisions(S2 / "RA"), read_decisions(S2 / "RB")
    pool = {r["record_id"]: r for r in map(json.loads, (S2 / "pool.jsonl").open(encoding="utf-8"))}
    batch = batch_index()
    ids = sorted(ra)
    has_abs = {i: bool((pool[i].get("abstract") or "").strip(" .,;")) for i in ids}
    advance = [i for i in ids if ra[i]["decision"] in INCLUDE or rb[i]["decision"] in INCLUDE]
    excluded = [i for i in ids if i not in set(advance)]

    per_batch = {f"{b:02d}": kappa_for([i for i in ids if batch[i] == b], ra, rb) for b in sorted(set(batch.values()))}
    both_no = [i for i in excluded]
    reason_pairs = Counter((ra[i].get("reason_code", ""), rb[i].get("reason_code", "")) for i in both_no)
    stats = {
        "records": len(ids), "advance": len(advance), "excluded_both_no": len(excluded),
        "kappa_overall": kappa_for(ids, ra, rb),
        "kappa_batches_03_04": kappa_for([i for i in ids if batch[i] in INCIDENT_BATCHES], ra, rb),
        "kappa_other_batches": kappa_for([i for i in ids if batch[i] not in INCIDENT_BATCHES], ra, rb),
        "kappa_with_abstract": kappa_for([i for i in ids if has_abs[i]], ra, rb),
        "kappa_title_only": kappa_for([i for i in ids if not has_abs[i]], ra, rb),
        "kappa_per_batch": {b: v["kappa"] for b, v in per_batch.items()},
        "min_batch_kappa": min(per_batch.items(), key=lambda kv: kv[1]["kappa"])[0],
        "decision_table_RA_x_RB": {f"{a}|{b}": n for (a, b), n in
                                   sorted(Counter((ra[i]["decision"], rb[i]["decision"]) for i in ids).items())},
        "both_no_same_reason_code": sum(n for (a, b), n in reason_pairs.items() if a == b),
        "both_no_reason_pairs_top": {f"{a}|{b}": n for (a, b), n in reason_pairs.most_common(12)},
        "advance_title_only": sum(not has_abs[i] for i in advance),
    }

    k = math.ceil(SPOTCHECK_FRACTION * len(excluded))
    sample = sorted(random.Random(SEED).sample(sorted(excluded), k))
    stats["arb_spotcheck"] = {"seed": SEED, "fraction": SPOTCHECK_FRACTION, "k": k,
                              "method": "random.Random(seed).sample(sorted(both-no ids), ceil(0.1 * n))"}
    write_csv(S2 / "arb_spotcheck_S2.csv",
              ["record_id", "title", "year", "venue", "RA_reason", "RA_note", "RB_reason", "RB_note", "abstract",
               "arb_decision (keep_excluded / should_advance)", "arb_note"],
              [[i, pool[i].get("title", ""), pool[i].get("year", ""), pool[i].get("venue", ""),
                ra[i].get("reason_code", ""), ra[i].get("note", ""), rb[i].get("reason_code", ""), rb[i].get("note", ""),
                pool[i].get("abstract", ""), "", ""] for i in sample])

    flagged = [i for i in ids if REVIEW_FLAG in (ra[i].get("note", "") + rb[i].get("note", ""))]
    stats["reviews_flagged"] = len(flagged)
    write_csv(S2 / "reviews_for_citation_chasing.csv",
              ["record_id", "title", "year", "venue", "dois", "flagged_by", "RA", "RB"],
              [[i, pool[i].get("title", ""), pool[i].get("year", ""), pool[i].get("venue", ""),
                ";".join(pool[i].get("dois", [])),
                "+".join(n for n, d in (("RA", ra), ("RB", rb)) if REVIEW_FLAG in d[i].get("note", "")),
                ra[i]["decision"], rb[i]["decision"]] for i in flagged])

    work = [i for i in advance if not has_abs[i]]
    write_csv(S2 / "s2b_worklist.csv", ["record_id", "title", "sources", "dois", "RA", "RB", "batch"],
              [[i, pool[i].get("title", ""), "+".join(pool[i].get("sources", [])), ";".join(pool[i].get("dois", [])),
                ra[i]["decision"], rb[i]["decision"], batch[i]] for i in work])
    (S2 / "S2_stats.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "kappa_per_batch"}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
