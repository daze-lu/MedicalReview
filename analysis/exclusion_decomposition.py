"""Why each included study does or does not reach the primary analysis (the review's central table).

Run:  python3 analysis/exclusion_decomposition.py

This exists because the question was answered wrongly twice. The first figure said 101 of 134 studies
"contain no comparison that can answer whether multi-agent helps"; the second said 17; the verified
answer is 3, of which only 1 genuinely lacks a comparator. Both wrong figures came from conflating
"no comparator exists" with "no comparator reaches the primary analysis tier", and both erred in the
direction that favoured the review's hypothesis. So the decomposition is computed, not asserted, and
it names the single binding gate per study rather than reporting one aggregate.
"""
from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.dataset import ROOT, load_reconciled, load_rows   # noqa: E402
from lib.selection import primary_spec                     # noqa: E402

# Order matters: the first gate a study fails is reported as its binding reason, and the gates are
# listed from "most informative about the literature" to "most technical".
GATES = [
    ("IN7 publication-status gate (preprint)", lambda rs: not any(r.peer_reviewed for r in rs)),
    ("eg_tier not primary", lambda rs: not any(r.eg_tier == "primary" for r in rs)),
    ("no Type A comparison", lambda rs: not any(r.comparison_type == "A" for r in rs)),
    ("match_level not core3/strict", lambda rs: not any(r.match_level in ("core3", "strict") for r in rs)),
    ("every row carries a disqualifying attribution flag", lambda rs: not any(r.clean_attribution for r in rs)),
    ("baseline selected on the outcome", lambda rs: not any(not r.baseline_selected_on_outcome for r in rs)),
    ("no row marked primary", lambda rs: not any(r.primary for r in rs)),
]


def main() -> None:
    rec, _ = load_reconciled()
    arms, _ = load_rows()
    done = {r.study for r in rec}
    rows = rec + [r for r in arms if r.study not in done]      # reconciled wins where it exists
    studies = sorted({r.study for r in rows if r.study})

    out, counts = [], Counter()
    for s in studies:
        rs = [r for r in rows if r.study == s]
        if any(primary_spec(r) for r in rs):
            out.append({"study_id": s, "status": "in_primary_analysis", "binding_gate": ""})
            counts["in_primary_analysis"] += 1
            continue
        paired = [r for r in rs if r.acc_mas is not None and r.acc_baseline is not None]
        if not paired:
            out.append({"study_id": s, "status": "no_paired_comparator_value", "binding_gate": ""})
            counts["no_paired_comparator_value"] += 1
            continue
        failed = [name for name, f in GATES if f(paired)]
        gate = failed[0] if failed else "row-level combination unmet"
        out.append({"study_id": s, "status": "excluded_with_comparator", "binding_gate": gate})
        counts["excluded_with_comparator"] += 1
        counts[f"gate: {gate}"] += 1

    print(f"included studies: {len(studies)}")
    for k in ("in_primary_analysis", "excluded_with_comparator", "no_paired_comparator_value"):
        print(f"  {k:<28} {counts[k]}")
    print("\nbinding gate among the excluded-with-comparator studies:")
    for k, v in counts.most_common():
        if k.startswith("gate: "):
            print(f"  {v:>4}  {k[6:]}")
    p = ROOT / "analysis" / "outputs" / "exclusion_decomposition.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["study_id", "status", "binding_gate"])
        w.writeheader()
        w.writerows(out)
    print(f"\n-> {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
