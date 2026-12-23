"""GRADE certainty rating, computed from the data against thresholds fixed in advance.

Run:  python3 analysis/grade.py [--arm EA|EB]

The thresholds live in `protocol/grade_framework_v1.md` and were written before this script first ran,
so a rating here is a calculation rather than an impression. Every downgrade prints the threshold it
tripped AND the measured value, because plan section 9.6 requires each downgrade to state its reason
and forbids collapsing the five dimensions into one arithmetic score.

A dimension whose input does not exist yet reports PENDING. It must never silently contribute 0 --
"no downgrade" and "not yet assessed" produce the same final level but mean opposite things.
"""
from __future__ import annotations

import argparse
import json
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.dataset import ROOT, load_reconciled, load_rows     # noqa: E402
from lib.estimators import MID, summarise, collapse_ties     # noqa: E402
from lib.selection import primary_spec, rob_high             # noqa: E402

LEVELS = ["Very Low", "Low", "Moderate", "High"]
START = "Moderate"


def level_after(start: str, total_down: int) -> str:
    i = max(0, LEVELS.index(start) - max(0, total_down))
    return LEVELS[i]


def dim_risk_of_bias(rows) -> dict:
    high = rob_high("overall")
    if high is None:
        return {"down": None, "why": "PENDING — protocol/risk_of_bias.csv 尚不存在"}
    n = len(rows)
    if not n:
        return {"down": 0, "why": "无行"}
    hits = sum(1 for r in rows if r.study in high)
    frac = hits / n
    down = 2 if frac > 0.75 else 1 if frac > 0.50 else 0
    return {"down": down, "why": f"总体 high 的研究贡献 {hits}/{n} = {frac:.0%} 的主分析行"
                                f"（阈值 >50% → −1，>75% → −2）"}


def dim_inconsistency(s: dict) -> dict:
    neg_frac = s["studies_negative"] / s["k"] if s["k"] else 0
    iqr = s["q3"] - s["q1"]
    wide = iqr > 3 * MID
    if neg_frac >= 0.40 and wide:
        down = 2
    elif neg_frac >= 0.25 or wide:
        down = 1
    else:
        down = 0
    return {"down": down,
            "why": f"研究级中位为负 {s['studies_negative']}/{s['k']} = {neg_frac:.0%}"
                   f"（阈值 ≥25% → −1，≥40% 且 IQR 宽 → −2）；"
                   f"行级 IQR {iqr:.2f} pp（阈值 >3×MID = {3 * MID:.1f} pp）"}


def dim_indirectness(rows, all_rows) -> dict:
    # Fixed -1: the outcome is exam multiple-choice accuracy, a surrogate for clinical reasoning that
    # no included study validates. plan section 9.6 names this the review's most important downgrade.
    down, parts = 1, ["固定 −1：结局为考试选择题准确率，是临床推理能力的替代结局，"
                      "且替代关系未被任何纳入研究验证"]
    rewritten = [r for r in all_rows if r.eg_tier == "evidence-map"]
    scope = [r for r in all_rows if r.eg_tier in ("primary", "secondary", "evidence-map")]
    frac = len(rewritten) / len(scope) if scope else 0
    if frac > 0.25:
        down += 1
        parts.append(f"额外 −1：evidence-map 层（含被改写为非原生考试形式者）占 {frac:.0%} > 25%")
    else:
        parts.append(f"evidence-map 占 {frac:.0%}，未达 25% 的额外降级线")
    return {"down": down, "why": "；".join(parts)}


def dim_imprecision(s: dict) -> dict:
    lo, hi = s["ci_lo"], s["ci_hi"]
    if lo != lo:
        return {"down": 2, "why": "研究数不足以给出聚类稳健 CI"}
    includes_zero = lo < 0 < hi
    width = hi - lo
    wide = width > 4 * MID
    down = 2 if (includes_zero and wide) else 1 if (includes_zero or wide) else 0
    parts = [f"CI [{lo:+.2f}, {hi:+.2f}]，{'含 0' if includes_zero else '不含 0'}，"
             f"宽度 {width:.2f} pp（阈值 >4×MID = {4 * MID:.1f} pp）"]
    if s["k"] < 10:
        down += 1
        parts.append(f"额外 −1：研究数 k = {s['k']} < 10")
    return {"down": down, "why": "；".join(parts)}


ALL_ROWS: list = []


def dim_publication_bias(rows) -> dict:
    """The measured proxies, not a funnel plot (no standard errors exist)."""
    parts, down = [], 0
    mv = ROOT / "analysis" / "outputs" / "benchmark_mention_vs_use.json"
    rate = None
    if mv.exists():
        try:
            d = json.loads(mv.read_text(encoding="utf-8"))
            rate = d.get("rate") or d.get("fraction")
        except Exception:
            rate = None
    if rate is None:
        rate = 52 / 298     # measured by analysis/benchmark_mention_vs_use.py
        src = "（取 benchmark_mention_vs_use.py 已报告的 52/298）"
    else:
        src = "（读自 benchmark_mention_vs_use.json）"
    if rate >= 0.10:
        down = 1
        parts.append(f"−1：命名了范围内基准却从未在其上评分的记录占 {rate:.1%} ≥ 10% {src}"
                     f" —— 这是直接观察到的选择性结局报告，不是推测")
    else:
        parts.append(f"命名未评分比例 {rate:.1%} < 10%")
    # Published vs preprint effect difference. This must be computed on rows BEFORE the IN7 gate:
    # `rows` here is the primary set, which excludes preprints by construction, so comparing within it
    # would always return "not computable" and silently skip a downgrade the data supports.
    from lib.selection import primary_spec_ignoring_pubstatus
    wide = [r for r in ALL_ROWS if primary_spec_ignoring_pubstatus(r)]
    pub = [r for r in wide if r.peer_reviewed]
    pre = [r for r in wide if not r.peer_reviewed]
    if pre and pub:
        a = st.median([v for _, v, _ in collapse_ties(pub)])
        b = st.median([v for _, v, _ in collapse_ties(pre)])
        if abs(a - b) >= MID:
            down += 1
            parts.append(f"额外 −1：已发表 {a:+.2f} pp 与预印本 {b:+.2f} pp 相差 {abs(a - b):.2f} ≥ MID")
        else:
            parts.append(f"已发表 {a:+.2f} vs 预印本 {b:+.2f}，差 {abs(a - b):.2f} < MID")
    else:
        parts.append("预印本/已发表对比不可算（主分析口径只含已发表行）")
    return {"down": down, "why": "；".join(parts)}


def rate(label: str, rows, all_rows) -> dict:
    s = summarise(rows, label)
    if s.get("empty"):
        print(f"\n=== {label} ===\n  无可用行")
        return {}
    dims = {
        "偏倚风险": dim_risk_of_bias(rows),
        "不一致性": dim_inconsistency(s),
        "间接性": dim_indirectness(rows, all_rows),
        "不精确性": dim_imprecision(s),
        "发表偏倚": dim_publication_bias(rows),
    }
    known = [d["down"] for d in dims.values() if d["down"] is not None]
    pending = [k for k, d in dims.items() if d["down"] is None]
    total = sum(known)
    print(f"\n=== {label} ===")
    print(f"  起始等级 {START}（配对设计强于观察性，但无盲法、无预注册）")
    print(f"  n = {s['n']} 比较行，k = {s['k']} 项研究，研究级中位 {s['study_median']:+.2f} pp")
    for name, d in dims.items():
        mark = "待做" if d["down"] is None else (f"−{d['down']}" if d["down"] else " 0 ")
        print(f"    {name:<6} {mark}   {d['why']}")
    print(f"  已知降级合计 −{total}"
          f"{f'（另有 {len(pending)} 维待做：{"、".join(pending)}）' if pending else ''}")
    print(f"  **最终等级 = {level_after(START, total)}**"
          f"{'（下限；待做维度只会使之更低或不变）' if pending else ''}")
    return {"label": label, "start": START, "dims": dims, "total_down": total,
            "level": level_after(START, total), "pending": pending,
            "n": s["n"], "k": s["k"], "study_median": s["study_median"],
            "ci": [s["ci_lo"], s["ci_hi"]]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="EA", choices=["EA", "EB"])
    ap.add_argument("--source", default="reconciled", choices=["reconciled", "arms"],
                    help="`reconciled` is the settled analysis table and the default; `arms` reports "
                         "one extraction arm and exists only for comparison before reconciliation")
    args = ap.parse_args()
    if args.source == "reconciled":
        rows, _ = load_reconciled()
        if not rows:
            raise SystemExit("extraction/v2/reconciled/ 尚无 ST*.csv")
        arm_rows = rows
    else:
        rows, _ = load_rows()
        arm_rows = [r for r in rows if r.arm == args.arm]
    global ALL_ROWS
    ALL_ROWS = arm_rows
    main_rows = [r for r in arm_rows if primary_spec(r)]

    label = ("核对后分析表" if args.source == "reconciled" else f"提取臂 {args.arm}（单臂未核对）")
    print(f"GRADE 改编评级（{label}；阈值见 protocol/grade_framework_v1.md）")
    out = {"source": args.source, "arm": (None if args.source == "reconciled" else args.arm)}
    out["delta_acc"] = rate("结局 1 · ΔAcc（准确率增益）", main_rows, arm_rows)

    cost_rows = [r for r in main_rows if r.R is not None]
    print(f"\n=== 结局 2 · R（成本倍数）===")
    if cost_rows:
        derived = sum(1 for r in cost_rows
                      if "derived" in (r.raw.get("cost_source") or "").lower())
        frac = derived / len(cost_rows)
        # Two different units, so both are named: raw rows, and the tie-collapsed comparisons that
        # the accuracy estimate is computed over. Printing one against the other reads as a mismatch.
        print(f"  报告了 R 的主分析行 {len(cost_rows)}/{len(main_rows)} 条原始行"
              f"（折叠平局后准确率一侧为 {out['delta_acc'].get('n')} 个比较）"
              f"；其中 {frac:.0%} 的 R 为架构推算而非论文报告")
        print(f"    成本侧特定降级：derived 占比 {frac:.0%}"
              f"{'（>50% → 偏倚风险额外 −1）' if frac > 0.5 else '（未达 50%）'}")
        rs = sorted(r.R for r in cost_rows)
        print(f"    R 中位 {st.median(rs):.2f}，四分位 [{rs[len(rs)//4]:.2f}, {rs[3*len(rs)//4]:.2f}]")
        print(f"  **R 与 ΔAcc 分别评级，不合并**（plan §9.6）；派生量 CEI/ICAR 的确信度"
              f"不高于二者中较低者")
    else:
        print("  无可用成本行")

    tag = "reconciled" if args.source == "reconciled" else args.arm
    p = ROOT / "analysis" / "outputs" / f"grade_{tag}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(f"\n-> {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
