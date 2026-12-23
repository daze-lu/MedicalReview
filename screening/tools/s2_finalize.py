"""Finalise S2: combine the S2 decisions with the S2b re-screen (D-012) into one decision per record.

For records re-screened in S2b, the S2b decisions (title + retrieved abstract) replace the title-only S2 decisions;
all other records keep their S2 decisions. Advance rule: either reviewer yes/maybe (plan §6.1 "maybe 上浮").

Writes
  screening/S2b/S2b_merged.csv   S2b decisions merged (same layout as screen_tools.py merge)
  screening/S2/S2_final.csv      record_id, basis (abstract | title_only | s2b_abstract), RA, RA_reason, RB,
                                 RB_reason, advance, changed_by_s2b
  screening/S3/ids.txt           the records that go on to full-text retrieval (S3 input)
and prints counts, kappa for S2b, and how S2b changed the S2 outcome.

Usage: python3 screening/tools/s2_finalize.py
"""
from __future__ import annotations

import csv
import json
import math
import random
from pathlib import Path

from screen_tools import INCLUDE, cohen_kappa, read_decisions

SCREENING = Path(__file__).resolve().parents[1]
S2, S2B, S3 = SCREENING / "S2", SCREENING / "S2b", SCREENING / "S3"
SEED = 20260925
SPOTCHECK_FRACTION = 0.10


def adv(a: dict, b: dict) -> bool:
    return a["decision"] in INCLUDE or b["decision"] in INCLUDE


def main() -> None:
    ra2, rb2 = read_decisions(S2 / "RA"), read_decisions(S2 / "RB")
    rab, rbb = read_decisions(S2B / "RA"), read_decisions(S2B / "RB")
    s2b_pool = [json.loads(l)["record_id"] for l in (S2B / "pool.jsonl").open(encoding="utf-8")]
    if set(rab) != set(s2b_pool) or set(rbb) != set(s2b_pool):
        raise SystemExit(f"S2b coverage incomplete: RA {len(rab)}, RB {len(rbb)}, pool {len(s2b_pool)}")
    pool = {r["record_id"]: r for r in map(json.loads, (S2 / "pool.jsonl").open(encoding="utf-8"))}

    ids_b = sorted(s2b_pool)
    with (S2B / "S2b_merged.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "stage", "RA", "RA_reason", "RB", "RB_reason", "agree", "advance"])
        for i in ids_b:
            a, b = rab[i], rbb[i]
            w.writerow([i, "S2b", a["decision"], a.get("reason_code", ""), b["decision"], b.get("reason_code", ""),
                        (a["decision"] in INCLUDE) == (b["decision"] in INCLUDE), adv(a, b)])
    kappa_b = cohen_kappa([rab[i]["decision"] in INCLUDE for i in ids_b], [rbb[i]["decision"] in INCLUDE for i in ids_b])

    rows, s3 = [], []
    changed = {"exclude_to_advance": 0, "advance_to_exclude": 0}
    for i in sorted(ra2):
        has_abs = bool((pool[i].get("abstract") or "").strip(" .,;"))
        if i in rab:
            a, b, basis = rab[i], rbb[i], "s2b_abstract"
            before, after = adv(ra2[i], rb2[i]), adv(a, b)
            if before != after:
                changed["exclude_to_advance" if after else "advance_to_exclude"] += 1
        else:
            a, b, basis = ra2[i], rb2[i], "abstract" if has_abs else "title_only"
            before = after = adv(a, b)
        rows.append([i, basis, a["decision"], a.get("reason_code", ""), b["decision"], b.get("reason_code", ""),
                     after, before != after])
        if after:
            s3.append(i)
    with (S2 / "S2_final.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "basis", "RA", "RA_reason", "RB", "RB_reason", "advance", "changed_by_s2b"])
        w.writerows(rows)
    S3.mkdir(exist_ok=True)
    (S3 / "ids.txt").write_text("\n".join(s3) + "\n", encoding="utf-8")

    # ARB spot check of the exclusions S2b added (records that had advanced on the title alone): 10%, same seed as
    # the S2 sample, which already covers the records excluded on the title in S2.
    new_excl = sorted(r[0] for r in rows if r[7] and not r[6])
    sample = sorted(random.Random(SEED).sample(new_excl, math.ceil(SPOTCHECK_FRACTION * len(new_excl))))
    with (S2B / "arb_spotcheck_S2b.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "RA_reason", "RB_reason", "arb_decision (keep_excluded / should_advance)", "arb_note"])
        w.writerows([[i, rab[i].get("reason_code", ""), rbb[i].get("reason_code", ""), "", ""] for i in sample])
    basis_counts = {k: sum(r[1] == k for r in rows) for k in ("abstract", "title_only", "s2b_abstract")}
    print(json.dumps({"S2b": {"records": len(ids_b), "advance": sum(adv(rab[i], rbb[i]) for i in ids_b), **kappa_b},
                      "changed_by_s2b": changed, "basis": basis_counts,
                      "S2_final": {"records": len(rows), "advance_to_S3": len(s3), "excluded": len(rows) - len(s3)},
                      "advance_title_only": sum(r[1] == "title_only" and r[6] for r in rows),
                      "arb_spotcheck_S2b": {"frame": len(new_excl), "k": len(sample), "seed": SEED}}, indent=1))


if __name__ == "__main__":
    main()
