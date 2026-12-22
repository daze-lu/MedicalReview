#!/usr/bin/env python3
"""Second correction of the S6 comparator (acc_strongest_single_agent), 2026-12-21, ST008 and ST056.

Found by the review of the manuscript of 21 December 2026 (paper/npj-Digital-Medicine/reviews/v5). The rule of
decision D-042 is unchanged: the most accurate single-agent result the study ran on the model or models of the
multi-agent arm. s6_comparator_fix_D042.py took the maximum over every baseline row of the evaluation group, so
it also took
  ST008  results cited from other papers (Med-Gemini, Medprompt, Med-PaLM 2)
  ST056  Qwen2.5-72B, a model outside the pool of the multi-agent arms
This script takes the maximum over the eligible rows only. The filter was added to the first script too, so
re-running it cannot bring the values back. Awaits the review lead's confirmation. Idempotent.
"""
from __future__ import annotations

import csv
from pathlib import Path

REC = Path(__file__).resolve().parent / "reconciled"
TAG = "[S6 comparator, second correction 2026-12-21]"
NOT_ELIGIBLE = ("cited-from-other-paper", "stronger-model-than-any-mas-member")


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def main() -> None:
    for study, backbone in (("ST008", "mcc"), ("ST056", "expert_llm_pool")):
        path = REC / f"{study}.csv"
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            fields, rows = reader.fieldnames, list(reader)
        best: dict[tuple, float] = {}
        for r in rows:
            b = fnum(r["acc_baseline"])
            if r["comparison_type"] == "A" and b is not None and r["baseline_config"].strip().lower() not in NOT_ELIGIBLE:
                k = (r["backbone_id"], r["eg_id"])
                best[k] = max(best.get(k, b), b)
        n = 0
        for r in rows:
            new, old = best.get((r["backbone_id"], r["eg_id"])), fnum(r["acc_strongest_single_agent"])
            if not r["backbone_id"].startswith(backbone) or new is None or old is None or abs(new - old) < 1e-9:
                continue
            assert new < old, (study, r["cond_id"], old, new)  # the correction can only remove ineligible maxima
            val = f"{new:g}" if new != int(new) else f"{new:.1f}"
            r["recon_note"] = f"{r.get('recon_note', '')} {TAG} was {r['acc_strongest_single_agent']}; set to {val} (eligible rows only).".strip()
            r["acc_strongest_single_agent"] = val
            n += 1
            print(study, r["eg_id"][:60], old, "->", val)
        with path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print(f"{study}: {n} rows changed")


if __name__ == "__main__":
    main()
