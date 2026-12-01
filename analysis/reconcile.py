"""Reconcile the two independent extractions and measure the discrepancy rate.

Run:  python3 analysis/reconcile.py [--tier primary] [--tol 0.15]

**Why rows are not matched on `cond_id`.** The schema defines `cond_id` deterministically from
`{study_id}|{arm_id}|{backbone_id}|{eg_id}|{condition_id}`, which would be an exact key if the two
extractors spelled those components identically. They do not, and they were never asked to: for one
record E-A wrote the evaluation group as `rxqa|us_uk_4opt|custom|full` and E-B as
`RxQA|in-house EN 4-option pharmacist-validated`. Keying on `cond_id` would report near-total
disagreement that is purely orthographic, and would hide the disagreements that matter.

So matching goes through the quantity both extractors read off the same printed table: the MAS
accuracy, within a study and a normalised benchmark name. Two arms that read the same cell agree on
that number to one decimal. What is then compared is what the analysis actually consumes --
`acc_baseline` (which baseline the row was set against), `delta_acc`, the tier, and the Type A/B/C
classification. A disagreement on `acc_baseline` at the same `acc_mas` is the consequential kind: it
means the two extractors chose DIFFERENT COMPARATORS for the same MAS result, which changes the
effect size without changing any accuracy value.

Three rates are reported, because they mean different things:
  coverage   -- did both arms extract this study at all
  value      -- do the accuracy numbers agree (a reading error if not)
  comparator -- do the two arms set the same MAS result against the same baseline

Plan threshold: a discrepancy rate above 10% triggers recalibration of both extractors rather than
simple adjudication of the individual disagreements.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.dataset import ROOT, load_rows   # noqa: E402

OUT = ROOT / "analysis" / "outputs"
THRESHOLD = 0.10


def norm_benchmark(s: str) -> str:
    """Collapse the spelling variants of one benchmark name without merging distinct benchmarks.

    Deliberately conservative: it lowercases, strips punctuation and the words that both extractors
    used as decoration ('dataset', 'benchmark', 'us en', option counts), but it does NOT strip
    qualifiers that identify a genuinely different evaluation set -- 'hard', 'text', 'reasoning',
    'understanding', 'med', 'pro' all survive, because MedXpertQA-R and MedXpertQA-U, or MMLU-Med and
    MMLU-Pro-Health, are not the same thing and must not be matched to each other.
    """
    t = (s or "").lower()
    t = re.sub(r"\(.*?\)", " ", t)
    t = re.sub(r"\b\d+\s*-?\s*option\b|\byes\s*/?\s*no\s*/?\s*maybe\b|\bus\s*en\b", " ", t)
    t = re.sub(r"\b(dataset|benchmark|subset|split|set|questions?|items?|the|official|style)\b", " ", t)
    t = re.sub(r"[^a-z0-9]+", "", t)
    return t


def fingerprints(rows, tier: str) -> dict:
    """study -> {(benchmark, acc_mas) -> [rows]}  for the rows the analysis would consume."""
    out = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if not r.study or r.acc_mas is None:
            continue
        if tier != "all" and r.eg_tier != tier:
            continue
        out[r.study][(norm_benchmark(r.raw.get("benchmark", "")), round(r.acc_mas, 1))].append(r)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", default="primary", choices=["primary", "secondary", "all"])
    ap.add_argument("--tol", type=float, default=0.15,
                    help="tolerance in accuracy points for calling two numbers the same")
    args = ap.parse_args()

    rows, _ = load_rows()
    A = fingerprints([r for r in rows if r.arm == "EA"], args.tier)
    B = fingerprints([r for r in rows if r.arm == "EB"], args.tier)

    both = sorted(set(A) & set(B))
    only_a, only_b = sorted(set(A) - set(B)), sorted(set(B) - set(A))

    print(f"=== 核对（tier={args.tier}）===")
    print(f"研究：两臂都提取 {len(both)}；仅 E-A {len(only_a)}；仅 E-B {len(only_b)}")
    if only_a:
        print(f"  仅 E-A：{' '.join(only_a)}")
    if only_b:
        print(f"  仅 E-B：{' '.join(only_b)}")
    if not both:
        raise SystemExit("两臂没有共同提取的研究，无法核对")

    matched = unmatched_a = unmatched_b = 0
    comparator_agree = comparator_disagree = 0
    disagreements = []

    for study in both:
        keys_a, keys_b = set(A[study]), set(B[study])
        shared = keys_a & keys_b
        matched += len(shared)
        unmatched_a += len(keys_a - keys_b)
        unmatched_b += len(keys_b - keys_a)
        for key in sorted(shared):
            ba = {round(r.acc_baseline, 1) for r in A[study][key] if r.acc_baseline is not None}
            bb = {round(r.acc_baseline, 1) for r in B[study][key] if r.acc_baseline is not None}
            if not ba or not bb:
                continue
            if min(abs(x - y) for x in ba for y in bb) <= args.tol:
                comparator_agree += 1
            else:
                comparator_disagree += 1
                ra, rb = A[study][key][0], B[study][key][0]
                disagreements.append({
                    "study": study, "benchmark": key[0], "acc_mas": key[1],
                    "EA_acc_baseline": sorted(ba), "EB_acc_baseline": sorted(bb),
                    "EA_baseline_config": ra.raw.get("baseline_config", "")[:70],
                    "EB_baseline_config": rb.raw.get("baseline_config", "")[:70],
                    "EA_level": ra.baseline_selection_level, "EB_level": rb.baseline_selection_level,
                    "EA_delta": ra.delta_acc, "EB_delta": rb.delta_acc,
                    "delta_gap": (None if None in (ra.delta_acc, rb.delta_acc)
                                  else round(ra.delta_acc - rb.delta_acc, 2)),
                })

    total_vals = matched + unmatched_a + unmatched_b
    value_rate = (unmatched_a + unmatched_b) / total_vals if total_vals else 0
    comp_total = comparator_agree + comparator_disagree
    comp_rate = comparator_disagree / comp_total if comp_total else 0
    cov_rate = (len(only_a) + len(only_b)) / (len(both) + len(only_a) + len(only_b))

    print(f"\n(1) 覆盖差异率 {cov_rate:.1%}"
          f"（{len(only_a) + len(only_b)}/{len(both) + len(only_a) + len(only_b)} 项研究只有一臂提取）")
    print(f"(2) 数值差异率 {value_rate:.1%}"
          f"（{unmatched_a + unmatched_b}/{total_vals} 个（基准, acc_mas）只出现在一臂）")
    print(f"    其中仅 E-A {unmatched_a}，仅 E-B {unmatched_b}")
    print(f"(3) 对照选择差异率 {comp_rate:.1%}"
          f"（{comparator_disagree}/{comp_total} 处 acc_mas 相同但基线不同）")

    worst = max(cov_rate, value_rate, comp_rate)
    print(f"\n最高差异率 {worst:.1%}  阈值 {THRESHOLD:.0%}  ->  "
          f"{'**超阈值：须重新校准两位提取者，而非逐条裁定**' if worst > THRESHOLD else '未超阈值：逐条裁定即可'}")

    if disagreements:
        print(f"\n--- 对照选择分歧（最多列 12 条，按 ΔAcc 差距排序）---")
        for d in sorted(disagreements,
                        key=lambda x: -abs(x["delta_gap"] or 0))[:12]:
            print(f"  {d['study']} {d['benchmark'][:20]:<20} acc_mas={d['acc_mas']:<6} "
                  f"ΔAcc 差 {d['delta_gap']}")
            print(f"      E-A 基线 {d['EA_acc_baseline']} lvl{d['EA_level']} {d['EA_baseline_config'][:52]}")
            print(f"      E-B 基线 {d['EB_acc_baseline']} lvl{d['EB_level']} {d['EB_baseline_config'][:52]}")

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"reconcile_{args.tier}.csv"
    with path.open("w", newline="", encoding="utf-8") as fh:
        if disagreements:
            w = csv.DictWriter(fh, fieldnames=list(disagreements[0]))
            w.writeheader()
            w.writerows(disagreements)
    print(f"\n-> {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
