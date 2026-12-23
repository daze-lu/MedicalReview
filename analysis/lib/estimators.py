"""Cluster-robust estimation with the STUDY as the unit of analysis.

Why the study and not the row: one paper contributes many comparisons (arms x backbones x evaluation
groups), and those are not independent observations. Treating rows as independent would narrow the
confidence interval by roughly the square root of the rows-per-study factor and hand the largest
papers proportional control of the estimate. So the bootstrap resamples STUDIES with replacement and
every study enters once however many rows it has.

Ties are collapsed before anything is aggregated. Where plan section 7.3 levels 1-4 leave several
equally eligible baselines, the extraction marks them all primary with a shared tie_group_id rather
than picking one -- picking would have made the estimand depend on arm-id spelling. The arm then
contributes the MEDIAN over its tie set, which is what the extractor brief promises.
"""
from __future__ import annotations

import random
import statistics as st
from collections import defaultdict

SEED = 20260923          # fixed in code before the protocol freeze (not in the protocol text); do not change to "see if it moves"
ITERATIONS = 4000
MID = 2.0                # minimally important difference in accuracy points (plan section 9.4)


def collapse_ties(rows) -> list:
    """One value per (study, arm, backbone, EG, tie group). Tied sets contribute their median."""
    ties, loose = defaultdict(list), []
    for r in rows:
        if r.tie_group_id and r.tie_group_id.strip().upper() not in {"NA", "NR", ""}:
            ties[(r.study, r.tie_group_id)].append(r)
        else:
            loose.append(r)
    out = [(r.study, r.delta_acc, r) for r in loose if r.delta_acc is not None]
    for (study, _), group in sorted(ties.items()):
        vals = [g.delta_acc for g in group if g.delta_acc is not None]
        if vals:
            out.append((study, st.median(vals), group[0]))
    return out


def cluster_bootstrap(by_study: dict, iterations=ITERATIONS, seed=SEED) -> tuple:
    """Percentile CI for the median, resampling studies (not rows) with replacement."""
    keys = sorted(by_study)
    if len(keys) < 2:
        return (float("nan"), float("nan"))
    rng = random.Random(seed)
    boots = []
    for _ in range(iterations):
        pooled = []
        for _ in keys:
            pooled.extend(by_study[rng.choice(keys)])
        if pooled:
            boots.append(st.median(pooled))
    if not boots:
        return (float("nan"), float("nan"))
    boots.sort()
    return boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots))]


def summarise(rows, label: str) -> dict:
    """Row-level and study-level summaries plus the cluster-robust CI."""
    collapsed = collapse_ties(rows)
    if not collapsed:
        return {"label": label, "n": 0, "k": 0, "empty": True}
    by_study = defaultdict(list)
    for study, val, _ in collapsed:
        by_study[study].append(val)
    vals = [v for _, v, _ in collapsed]
    study_meds = [st.median(v) for v in by_study.values()]
    lo, hi = cluster_bootstrap(by_study)
    q = st.quantiles(vals, n=4) if len(vals) >= 4 else [min(vals), st.median(vals), max(vals)]
    return {
        "label": label, "empty": False,
        "n": len(vals), "k": len(by_study),
        "median": st.median(vals), "q1": q[0], "q3": q[2],
        "n_negative": sum(1 for v in vals if v < 0),
        "n_at_least_mid": sum(1 for v in vals if v >= MID),
        "study_median": st.median(study_meds),
        "studies_negative": sum(1 for v in study_meds if v < 0),
        "ci_lo": lo, "ci_hi": hi,
        "ci_excludes_zero": (lo > 0 or hi < 0) if lo == lo else False,
    }


def robustness(main: dict, sens: dict) -> dict:
    """Plan section 9.4: a sensitivity spec breaks robustness on any of three criteria."""
    if main.get("empty") or sens.get("empty"):
        return {"robust": None, "why": "one side empty"}
    shift = sens["study_median"] - main["study_median"]
    flipped = (main["study_median"] >= 0) != (sens["study_median"] >= 0)
    lost = main["n"] and (main["n"] - sens["n"]) / main["n"] > 0.50
    reasons = []
    if abs(shift) >= MID:
        reasons.append(f"合并 ΔAcc 变动 {shift:+.2f} pp ≥ MID {MID}")
    if flipped:
        reasons.append("方向反转")
    if lost:
        reasons.append(f"比较数减少 {100 * (main['n'] - sens['n']) / main['n']:.0f}% > 50%")
    return {"robust": not reasons, "shift": shift, "why": "；".join(reasons) or "三项判据均未命中"}


def cost_efficiency(delta_acc: float | None, R: float | None) -> dict:
    """Derived balance-thesis metrics. Each returns None where it is not defined, never a fudge."""
    import math
    out = {"CEI": None, "ICAR": None, "RRB": None}
    if delta_acc is None or R is None or R <= 0:
        return out
    out["RRB"] = R
    if R > 1:
        out["CEI"] = delta_acc / math.log2(R)
        if delta_acc > 0:
            # extra cost per accuracy point gained; undefined when the MAS does not gain
            out["ICAR"] = (R - 1) / delta_acc
    return out
