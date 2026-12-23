"""Primary synthesis for the balance-thesis review. The paper generators (paper/npj-Digital-Medicine/emit_*.py) read its outputs and the reconciled tables.

Run:  python3 analysis/main_analysis.py [--arm EA|EB|both]

The analysis dataset is the reconciled table once extraction and reconciliation are complete. Until
then this runs PER ARM and says so, because averaging two independent extractions is not the same as
reconciling them and must never be presented as the primary estimate.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.dataset import (ROOT, load_rows, load_reconciled,        # noqa: E402
                         check_arithmetic, check_proportion_scale)
from lib.estimators import MID, cost_efficiency, robustness, summarise  # noqa: E402
from lib import selection                                           # noqa: E402

OUT = ROOT / "analysis" / "outputs"
SUBGROUPS = [("模型规模带", "scale_band"), ("代理数档", "agent_bin"),
             ("难度档", "difficulty_level")]


def fmt(s: dict) -> str:
    if s.get("empty"):
        return f"  {s['label']:<34} 无可用行"
    ci = (f"[{s['ci_lo']:+.2f}, {s['ci_hi']:+.2f}]"
          if s["ci_lo"] == s["ci_lo"] else "[研究数不足]")
    return (f"  {s['label']:<34} n={s['n']:>4} k={s['k']:>3}  "
            f"行级中位 {s['median']:+6.2f}  研究级中位 {s['study_median']:+6.2f}  "
            f"为负 {100 * s['n_negative'] / s['n']:>3.0f}%  CI {ci}")


def integrity(rows, problems) -> dict:
    """Checks that must pass before any estimate is quoted."""
    bad_arith = check_arithmetic(rows)
    deleted_level = [r for r in rows if r.baseline_selection_level == "5"]
    missing_polarity = [r for r in rows
                        if r.eg_tier in ("primary", "secondary") and not r.outcome_polarity]
    report = {
        "rows": len(rows),
        "join_problems": len(problems),
        "delta_acc_arithmetic_mismatches": len(bad_arith),
        # level 5 was REMOVED in schema v1.6: it resolved ties by lowest cond_id, which made a third of
        # the estimand depend on how arms happened to be named. Any surviving row predates the freeze.
        "rows_at_deleted_selection_level_5": len(deleted_level),
        "primary_rows_at_deleted_level_5": sum(1 for r in deleted_level if r.primary),
        "level_5_files": sorted({f"{r.arm}/{r.batch}" for r in deleted_level}),
        "synthesis_rows_missing_outcome_polarity": len(missing_polarity),
        "cells_recorded_as_0to1_proportion": len(check_proportion_scale(rows)),
    }
    print("=== 数据完整性 ===")
    for k, v in report.items():
        mark = "" if (isinstance(v, (list, str)) or v == 0 or k == "rows") else "   <-- 须处理"
        print(f"  {k}: {v}{mark}")
    return report


def run_arm(rows, arm_label: str, study_of_record: dict) -> dict:
    print(f"\n{'=' * 78}\n=== {arm_label} ===")
    main_rows = [r for r in rows if selection.primary_spec(r)]
    all_pub_rows = rows  # S8 needs the arm's rows before the IN7 gate
    if not main_rows:
        print("  无符合主分析口径的行")
        return {}
    main = summarise(main_rows, "主分析")
    print(f"\n主分析（primary tier × 同行评审 × Type A × 归因可采信 × 检索权限对等）")
    print(fmt(main))
    print(f"  研究级：{main['studies_negative']}/{main['k']} 项研究的中位 ΔAcc 为负；"
          f"达到 MID({MID}pp) 的比较 {main['n_at_least_mid']}/{main['n']} "
          f"({100 * main['n_at_least_mid'] / main['n']:.0f}%)")
    if main["ci_lo"] == main["ci_lo"]:
        print(f"  **聚类稳健 95% CI {'含 0 -> 无可靠增益' if main['ci_lo'] < 0 < main['ci_hi'] else '不含 0'}**")

    print(f"\n--- 敏感性分析（7 项，plan §9.4）---")
    sens_out = []
    for label, spec, pending in selection.build_specs(main_rows, study_of_record):
        if pending:
            print(f"  {label:<34} 待做：{pending}")
            sens_out.append({"label": label, "pending": pending})
            continue
        if spec == "one_per_study":
            sub = selection.one_per_study(main_rows)
            note = ""
        elif spec == "all_tiers":
            sub = [r for r in rows if selection.primary_spec_all_tiers(r)]
            k0, k1 = len({r.study for r in main_rows}), len({r.study for r in sub})
            note = f"  <- 研究数 {k0} -> {k1}；这是 eg_tier 门的全部影响"
        elif spec == "with_preprints":
            sub = [r for r in rows if selection.primary_spec_ignoring_pubstatus(r)]
            # Describe what actually changed rather than asserting a fixed figure: the IN7 gate's
            # effect depends entirely on which studies are in scope, and on the full two-arm data it
            # doubles the study count while on a partial reconciled subset it may change nothing.
            k_before = len({r.study for r in main_rows})
            k_after = len({r.study for r in sub})
            note = ("  <- IN7 门无影响（该集内无预印本行通过其余口径）" if k_after == k_before
                    else f"  <- 研究数 {k_before} -> {k_after}；这是 IN7 门的全部影响")
        elif spec == "highest_baseline":
            sub, dropped = selection.highest_baseline(main_rows)
            note = f"（{dropped} 行因缺 acc_strongest_single_agent 被剔除，未混用两套基线规则）"
        else:
            sub, note = [r for r in main_rows if spec(r)], ""
            # S1/S3 gate on the risk-of-bias table. While that assessment is incomplete the gate is
            # applied to only part of the analysis, and a spec that silently passes the unassessed
            # studies would read as a clean robustness result. State the coverage.
            if label.startswith(("S1", "S3")):
                rated = selection.rob_rated_studies()
                k_all = {r.study for r in main_rows}
                covered = len(k_all & rated)
                if covered < len(k_all):
                    note = (f"  <- **偏倚评价仅覆盖 {covered}/{len(k_all)} 项主分析研究，"
                            f"其余 {len(k_all) - covered} 项未被该门筛过 —— 本行为过程性结果**")
        s = summarise(sub, label)
        print(fmt(s) + note)
        rb = robustness(main, s)
        if rb["robust"] is False:
            print(f"       -> robust=FALSE：{rb['why']}")
        sens_out.append({**{k: s.get(k) for k in ("label", "n", "k", "median", "study_median",
                                                  "ci_lo", "ci_hi")}, **rb})

    print(f"\n--- 亚组（4 个预设，k≥5 才做交互检验）---")
    sub_out = []
    for name, attr in SUBGROUPS:
        buckets = defaultdict(list)
        for r in main_rows:
            key = (getattr(r, attr) or "未报告").strip() or "未报告"
            buckets[key].append(r)
        shown = 0
        for key, group in sorted(buckets.items(), key=lambda kv: -len(kv[1])):
            s = summarise(group, f"{name}={key[:26]}")
            if s.get("empty"):
                continue
            tag = "" if s["k"] >= 5 else "  [k<5，仅描述]"
            print(fmt(s) + tag)
            sub_out.append({"subgroup": name, "level": key, **{k: s.get(k) for k in
                            ("n", "k", "median", "study_median", "ci_lo", "ci_hi")}})
            shown += 1
            if shown >= 6:
                break

    # The mechanism subgroup is keyed on the per-flag columns, and a row can carry several flags, so
    # the levels overlap by construction -- these are "rows whose arm has this mechanism", not a
    # partition. Any comparison BETWEEN mechanisms needs Type B evidence (plan section 4.2 rule 1).
    print("  -- 机制主因子（各行可带多个机制，层级相互重叠，非划分）--")
    mech_counts = Counter(m for r in main_rows for m in r.mechanisms)
    for mech, _ in mech_counts.most_common(8):
        s_m = summarise([r for r in main_rows if mech in r.mechanisms], f"机制 {mech}")
        if not s_m.get("empty"):
            print(fmt(s_m) + ("" if s_m["k"] >= 5 else "  [k<5，仅描述]"))
            sub_out.append({"subgroup": "机制主因子", "level": mech,
                            **{k: s_m.get(k) for k in ("n", "k", "median", "study_median",
                                                       "ci_lo", "ci_hi")}})

    print(f"\n--- Type B（唯一可支撑调节性陈述的证据，plan §4.2 规则 1）---")
    tb = [r for r in rows if r.comparison_type == "B" and r.delta_acc is not None and r.study]
    usable = [r for r in tb if r.ablated_factor
              and r.ablated_factor.lower() not in {"multiple-or-unclear", "na", "nr", ""}]
    print(f"  Type B 行 {len(tb)}，其中单因子可用 {len(usable)}，"
          f"涉及研究 {len({r.study for r in usable})}")
    for factor, c in Counter(r.ablated_factor for r in usable).most_common(10):
        group = [r for r in usable if r.ablated_factor == factor]
        s = summarise(group, f"消融 {factor[:26]}")
        if not s.get("empty"):
            print(fmt(s) + ("" if s["k"] >= 5 else "  [k<5，仅描述]"))

    print(f"\n--- 成本与平衡（R、CEI、ICAR）---")
    with_cost = [r for r in main_rows if r.R is not None]
    print(f"  主分析行中报告了成本比 R 的：{len(with_cost)}/{main['n']}"
          f"（{100 * len(with_cost) / max(main['n'], 1):.0f}%）")
    cei = [cost_efficiency(r.delta_acc, r.R) for r in with_cost]
    icar = sorted(c["ICAR"] for c in cei if c["ICAR"] is not None)
    if icar:
        import statistics as st
        print(f"  ICAR（每提高 1 pp 需多付的成本倍数）中位 {st.median(icar):.2f}，"
              f"四分位 [{icar[len(icar)//4]:.2f}, {icar[3*len(icar)//4]:.2f}]，n={len(icar)}")
    nonpos = sum(1 for r in with_cost if r.delta_acc is not None and r.delta_acc <= 0)
    print(f"  成本更高而准确率未提升（ΔAcc ≤ 0 且 R > 1）：{nonpos}/{len(with_cost)}")
    return {"main": main, "sensitivity": sens_out, "subgroups": sub_out}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="both", choices=["EA", "EB", "both"])
    ap.add_argument("--source", default="arms", choices=["arms", "reconciled"],
                    help="`arms` reports each extraction arm separately (no primary estimate exists "
                         "until reconciliation); `reconciled` uses the settled single dataset")
    args = ap.parse_args()

    if args.source == "reconciled":
        rows, problems = load_reconciled()
        if not rows:
            raise SystemExit("extraction/v2/reconciled/ 尚无 ST*.csv —— 先完成核对")
    else:
        rows, problems = load_rows()
    report = integrity(rows, problems)

    smap = {}
    with (ROOT / "screening" / "S3" / "study_groups.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            smap[r["record_id"]] = r["study_id"]

    covered = {rec for r in rows for rec in r.records}
    print(f"\n覆盖：已提取 report {len(covered & set(smap))}/{len(smap)}；"
          f"研究 {len({r.study for r in rows if r.study})}/{len(set(smap.values()))}")
    if len(covered & set(smap)) < len(smap):
        print("  ** 提取未完成 —— 以下全部为过程性结果，不得作为最终估计引用 **")

    results = {}
    if args.source == "reconciled":
        done = sorted({r.study for r in rows if r.study})
        label = (f"核对后分析表（{len(done)}/{len(set(smap.values()))} 项研究已核对"
                 + ("" if len(done) == len(set(smap.values())) else "，**尚未全部完成，过程性结果**") + "）")
        results["reconciled"] = run_arm(rows, label, smap)
    else:
        arms = ["EA", "EB"] if args.arm == "both" else [args.arm]
        for arm in arms:
            results[arm] = run_arm([r for r in rows if r.arm == arm],
                                   f"提取臂 {arm}（单臂，未核对）", smap)

    print(f"\n{'=' * 78}")
    print("注：两臂的数字不可平均。核对（reconciliation）是把两份独立提取逐字段比对、")
    print("    计算差异率、对分歧裁定，产出单一分析表；在那之前没有「主估计」。")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "analysis_provisional.json").write_text(
        json.dumps({"integrity": report, "arms": results}, ensure_ascii=False,
                   indent=2, default=str), encoding="utf-8")
    print(f"-> {(OUT / 'analysis_provisional.json').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
