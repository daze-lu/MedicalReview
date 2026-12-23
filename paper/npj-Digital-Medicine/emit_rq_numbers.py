#!/usr/bin/env python3
"""Numbers for the four research questions (RQ1-RQ4) that the other generators do not emit.

Run after emit_manuscript_numbers.py and emit_derived_numbers.py:

    python3 paper/npj-Digital-Medicine/emit_rq_numbers.py

Writes numbers_rq.tex (macros \\Rq...), numbers_rq_manifest.json (source of each macro) and two
tables for the Supplementary Information: tables/si_rq_baselines.csv (RQ1, single-agent baselines of
the same model and benchmark across studies) and tables/si_rq_ablations.csv (RQ2 and RQ4, within-study
ablations). Everything is read from the reconciled extraction (extraction/v2/reconciled) through
analysis/lib, the same loader the primary analysis uses.

Mapping of the manuscript's questions to the protocol (design/plan.md section 1.3):
  RQ1 (gain, comparator, self-consistency, baseline variation) = protocol main question + protocol RQ1, H2 and H4
  RQ2 (number of agents, marginal gain, cost) = protocol RQ2 and H1
  RQ3 (item difficulty) = protocol RQ4 and H3
  RQ4 (collaboration mechanism) = protocol RQ3
The rules below follow plan sections 4.2 and 9.1-9.3: a moderator claim needs a within-study (Type B)
contrast; between-study differences are descriptive only.

The asserts at the end guard sentences in the manuscript that compare these values; the build stops
if new data make one of them false.
"""
from __future__ import annotations

import csv
import json
import math
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from dataclasses import replace
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from lib.dataset import load_reconciled, num  # noqa: E402
from lib import selection as S  # noqa: E402
from lib.estimators import MID, summarise  # noqa: E402

SRC = "extraction/v2/reconciled via lib.dataset.load_reconciled"
macros: dict[str, str] = {}
manifest: dict[str, str] = {}


def check_design(macros: dict) -> None:
    """Stops the build when a comparison stated in the effective-design section no longer holds."""
    m_ = lambda k: float(macros[k].replace(r"\ensuremath{-}", "-"))  # noqa: E731
    assert m_("RqCondAgentsFewMedian") > m_("RqCondAgentsMoreMedian") and m_("RqCondHeteroMedian") > m_("RqCondOneModelMedian") \
        and m_("RqCondHeteroOwnMedian") > m_("RqCondOneModelOwnMedian"), "design by condition: team size or model mix"
    assert m_("RqCondAgentsFewRerunMedian") == m_("RqCondAgentsFewMedian"), "design by condition: 'the gain was the same when re-run'"
    assert m_("RqAdaptiveCalls") < m_("RqFixedCalls") / 2 and m_("RqMechPairsNeg") == 0, "design by condition: calls or ablations"


def put(name: str, value, source: str) -> None:
    if not re.fullmatch(r"Rq[A-Za-z]+", name):
        raise ValueError(f"bad macro name {name}")
    v = str(value)
    if v.startswith("-"):
        v = r"\ensuremath{-}" + v[1:]
    macros[name] = v
    manifest[name] = source


def r1(x: float) -> Decimal:
    return Decimal(repr(round(float(x), 10))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def sgn(x: float) -> str:
    d = r1(x)
    return "0.0" if d == 0 else f"{d:+.1f}"


def ppu(x: float) -> str:
    return f"{r1(x):.1f}"


def sign_test_two_sided(pos: int, neg: int) -> float:
    """Exact two-sided binomial sign test (ties dropped before calling)."""
    n = pos + neg
    if n == 0:
        return float("nan")
    k = min(pos, neg)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


# ---------------------------------------------------------------------------------------------
# Shared eligibility for secondary contrasts. Same gates as the primary analysis (peer-reviewed,
# primary benchmark tier, matched on model and items, nothing that breaks attribution, no retrieval
# advantage), except that the row need not carry the accuracy-blind matched baseline.
# ---------------------------------------------------------------------------------------------
def study_median_ci(rows_, iterations: int = 4000, seed: int = 20260923) -> tuple:
    """Percentile 95% CI of the median of study-level medians, resampling studies (tie-collapsed rows)."""
    import random
    from lib.estimators import collapse_ties
    by = defaultdict(list)
    for study, val, _ in collapse_ties(rows_):
        by[study].append(val)
    meds = [st.median(v) for v in by.values()]
    rng = random.Random(seed)
    boots = sorted(st.median([rng.choice(meds) for _ in meds]) for _ in range(iterations))
    return boots[int(0.025 * iterations)], boots[int(0.975 * iterations) - 1]


def secondary_gate(r) -> bool:
    if not (r.study and r.peer_reviewed and r.eg_tier == "primary" and r.delta_acc is not None
            and r.match_level in {"core3", "strict"}):
        return False
    if r.disqualifying_flags or r.baseline_selected_on_outcome:
        return False
    if retrieval_advantage(r):
        return False
    return True


def yes(cell: str) -> bool:
    """The extraction writes TRUE/FALSE in some tables and Y/N in others; accept both."""
    return (cell or "").strip().upper() in {"Y", "YES", "TRUE", "1"}


def retrieval_advantage(r) -> bool:
    """Retrieval or tools in the multi-agent arm without equal access for the comparator. Written to
    read both codings; selection.primary_spec reads only Y/N, the mismatch reported in Methods."""
    return (yes(r.rag_used) or yes(r.tool_used)) and not yes(r.baseline_same_access)


def is_hard_subset(r) -> bool:
    e = (r.eg_id or "").lower()
    return "hard" in e or "difficulty" in e


def bench_family(r) -> str:
    s = ((r.eg_id or "").lower().split("|")[0]) or (r.raw.get("benchmark") or "").lower()
    for key in ("pubmedqa", "medmcqa", "medqa", "mmlu_pro", "mmlu", "medbullets", "medxpertqa"):
        if key in s:
            return key
    return s


def model_name(r) -> str:
    """Backbone id with date suffixes removed and the two spellings of GPT-3.5 Turbo merged."""
    x = (r.raw.get("backbone_id") or "").lower().strip()
    x = re.sub(r"[-_ ](\d{4}-?\d{2}-?\d{2}|\d{4})$", "", x)
    return {"gpt-3.5": "gpt-3.5-turbo", "gpt35": "gpt-3.5-turbo"}.get(x, x)


# Agent counts on each side of the within-study agent-number ablations. The extraction records the
# multi-agent arm's n_agents but not the ablated variant's; the variant's count is read from its
# baseline_arm_id, which names it. Values checked against the rows' acc_note on 2026-12-17.
#   (study, substring of baseline_arm_id): (agents in the reported system, agents in the variant)
AGENT_LEVELS = {
    ("ST002", "topk6"): (3, 6),             # GoA selects 3 of its pool of 6; variant uses all 6 (corrected 2026-12-21, was 4)
    ("ST008", "mcc4"): (3, 4),              # MCC with three models; variant adds a fourth
    ("ST048", "mad2"): (3, 2),              # MAD-3 versus MAD-2
    ("ST074", "3_initial_experts"): (1, 3),  # KAMAC starts from one expert; variants start from 3 or 5
    ("ST074", "5_initial_experts"): (1, 5),
    # ST129 Society of Mind PubMedQA sweep (Appendix A.2 Table 3): 4 configurations (2/3 rounds x
    # summarization on/off) x 3 pairwise contrasts; levels identical across configurations, so the
    # baseline_arm_id tag carries the contrast and condition_id carries the configuration.
    # Added 2026-12-19 from the reviewable comparison table + independent re-transcription (24/24).
    ("ST129", "a3vs2"): (3, 2),
    ("ST129", "a4vs2"): (4, 2),
    ("ST129", "a4vs3"): (4, 3),
}
# Rounds ablations: variants known to run fewer rounds than the reported system (checked 2026-12-17 against
# the rows' acc_note: ST062 runs Tmax = 2 exploration rounds; "tmax1" runs one, and "w/o E-Agent" was
# coded by reconciliation as a single retrieval round).
ROUND_FEWER = {("ST062", "tmax1")}
# Rows coded n_rounds that also remove an agent, so they change more than one factor (round 1 fact-check):
# ST062 "w/o E-Agent" removes the exploration agent together with its retrieval rounds.
ROUND_NOT_SINGLE = {("ST062", "wo_e_agent")}
MECH_FACTORS_EXCLUDED = {"backbone", "prompt_strategy", "cot_used", "n_agents", "n_rounds", "batch_size",
                         "multiple-or-unclear", ""}
# ctl_adaptive (adaptive routing) is codebook factor F6 and stays in RQ4 (round-3 methods review: excluding a
# pre-specified factor was an undisclosed deviation).


def compute() -> None:
    rows, _ = load_reconciled()
    prim = [r for r in rows if S.primary_spec(r)]
    main = summarise(prim, "main")
    base_acc = sorted(r.acc_baseline for r in prim if r.acc_baseline is not None)
    q = st.quantiles(base_acc, n=4)
    def nr(cell) -> bool:
        return (cell or "").strip().upper().startswith("NR") or not (cell or "").strip()
    by_st = defaultdict(list)
    for r in prim:
        by_st[r.study].append(r)
    # A cell counts as stating how unparseable answers were scored only if it is about parsing; tie or
    # consensus rules (ST008, ST022) are recorded in the same field but are not (round-3 fact-check).
    def parse_stated(cell) -> bool:
        c = (cell or "").lower()
        return not nr(cell) and any(w in c for w in ("pars", "invalid", "unanswer", "format", "extract", "refus"))
    put("RqParseNRStudies", sum(1 for v in by_st.values() if not any(parse_stated(r.raw.get("parse_failure_handling")) for r in v)),
        SRC + " (primary studies stating no handling of unparseable answers in any row; tie rules do not count)")
    put("RqParseNRRows", sum(1 for r in prim if not parse_stated(r.raw.get("parse_failure_handling"))), SRC + " (primary rows, same)")
    put("RqExtractNRStudies", sum(1 for v in by_st.values() if all(nr(r.raw.get("answer_extraction")) for r in v)),
        SRC + " (primary studies stating no answer-extraction rule in any row)")
    put("RqContamStudies", sum(1 for v in by_st.values() if any(not nr(r.raw.get("contamination_check")) for r in v)),
        SRC + " (primary studies reporting any contamination or memorization check)")
    put("RqCostReportedStudies", len({r.study for r in prim if (r.raw.get("cost_source") or "") == "reported"}),
        SRC + " (primary studies that reported any inference cost themselves; derived-from-architecture excluded)")
    put("RqBaseAccRows", len(base_acc), SRC + " (primary rows with a matched-baseline accuracy)")
    put("RqBaseAccMedian", f"{r1(st.median(base_acc))}", SRC + " (median matched-baseline accuracy, %)")
    put("RqBaseAccQOne", f"{r1(q[0])}", SRC + " (first quartile of matched-baseline accuracy, %)")
    put("RqBaseAccQThree", f"{r1(q[2])}", SRC + " (third quartile, %)")
    put("RqBaseAccMin", f"{r1(base_acc[0])}", SRC + " (lowest matched-baseline accuracy, %)")
    put("RqBaseAccMax", f"{r1(base_acc[-1])}", SRC + " (highest matched-baseline accuracy, %)")

    # ======================= RQ1a: how much of the gain depends on the comparator ===================
    # Within each primary row, the strongest single-agent result the study reported for the same model
    # and benchmark minus the matched baseline. Non-negative by construction (the strongest is at
    # least the matched baseline); 0 where the matched baseline was itself the strongest.
    gap_rows = [replace(r, delta_acc=r.acc_strongest - r.acc_baseline) for r in prim
                if r.acc_strongest is not None and r.acc_baseline is not None]
    gap = summarise(gap_rows, "gap")
    put("RqGapK", gap["k"], SRC + " + primary_spec rows with acc_strongest_single_agent (studies)")
    put("RqGapN", gap["n"], SRC + " (tie-collapsed comparisons)")
    put("RqGapMedian", ppu(gap["median"]), SRC + " (median of acc_strongest - acc_baseline, pp)")
    put("RqGapQOne", ppu(gap["q1"]), SRC + " (first quartile of the gap)")
    put("RqGapQThree", ppu(gap["q3"]), SRC + " (third quartile of the gap)")
    put("RqGapCIlo", ppu(gap["ci_lo"]), SRC + " (study-cluster bootstrap 95% CI, lower)")
    put("RqGapCIhi", ppu(gap["ci_hi"]), SRC + " (study-cluster bootstrap 95% CI, upper)")
    put("RqGapAtLeastMID", gap["n_at_least_mid"], SRC + " (comparisons whose gap >= MID 2.0 pp)")
    by_study_gap = defaultdict(list)
    for r in gap_rows:
        by_study_gap[r.study].append(r.delta_acc)
    gap_study_meds = {s: st.median(v) for s, v in by_study_gap.items()}
    put("RqGapStudiesZero", sum(1 for v in gap_study_meds.values() if v == 0),
        SRC + " (studies whose median gap is 0: the matched baseline was the strongest)")
    # Chance excess of the strongest single agent (post hoc; round-3 methods review). For each comparison with a
    # positive gap, k = distinct single-agent results the study reported on the same evaluation group and model
    # (Type A arms, excluding multi-model votes and human comparators); expected excess of the best of k
    # independent results over their mean = E[max of k standard normals] x SE of one accuracy (row n_items and
    # baseline accuracy; the median SE where n_items is missing). Correlation on shared items lowers it.
    def e_max(k: int) -> float:
        if k <= 1:
            return 0.0
        # E[max] = integral of x * k * phi(x) * Phi(x)^(k-1) dx, trapezoid on [-8, 8]
        h, tot = 0.001, 0.0
        x = -8.0
        while x <= 8.0:
            phi = math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
            Phi = 0.5 * (1 + math.erf(x / math.sqrt(2)))
            tot += x * k * phi * Phi ** (k - 1) * h
            x += h
        return tot
    arms: dict[tuple, set] = defaultdict(set)
    for r in rows:
        cfg = (r.raw.get("baseline_config") or "").lower()
        if r.comparison_type == "A" and r.study and not cfg.startswith(("multi-model-vote", "human")):
            arms[(r.study, r.eg_id, r.raw.get("backbone_id"))].add(r.raw.get("baseline_arm_id") or cfg)
    ses_all = []
    for r in prim:
        n_i = num((r.raw.get("n_items") or "").split(" ")[0])
        if n_i and r.acc_baseline is not None and 0 < r.acc_baseline < 100:
            p_ = r.acc_baseline / 100
            ses_all.append(100 * math.sqrt(p_ * (1 - p_) / n_i))
    se_med = st.median(ses_all)
    # One value per comparison: a tie set enters once, with the median gap and median excess of its rows
    # (2026-12-21; before that, extraction rows were counted and called comparisons).
    ex_sets: dict[tuple, list] = defaultdict(list)
    for r in gap_rows:
        k = max(2, len(arms[(r.study, r.eg_id, r.raw.get("backbone_id"))]))
        n_i = num((r.raw.get("n_items") or "").split(" ")[0])
        p_ = (r.acc_baseline or 50) / 100
        se = 100 * math.sqrt(p_ * (1 - p_) / n_i) if n_i and 0 < p_ < 1 else se_med
        t_ = (r.tie_group_id or "").strip()
        ex_sets[(r.study, t_) if t_.upper() not in {"NA", "NR", ""} else (r.study, id(r))].append((r.delta_acc, e_max(k) * se, k))
    assert len(ex_sets) == gap["n"]
    pos = [tuple(st.median(x[i] for x in v) for i in range(3)) for v in ex_sets.values()]
    pos = [x for x in pos if x[0] > 0]
    excess, ks = [x[1] for x in pos], [x[2] for x in pos]
    put("RqChanceK", len(excess), SRC + " (comparisons with a positive gap used for the chance excess)")
    put("RqChanceKMedian", f"{st.median(ks):g}", SRC + " (median number of single-agent results per comparison)")
    put("RqChanceKMax", f"{max(ks):g}", SRC + " (largest number of single-agent results per comparison)")
    put("RqChanceExcessMedian", ppu(st.median(excess)), SRC + " (median expected chance excess of the best single agent, pp, under independence)")
    put("RqChanceExcessOverGap", sum(1 for g_, e, _k in pos if e >= g_),
        SRC + " (comparisons whose own gap is no larger than their expected chance excess)")
    pos_gaps = [x[0] for x in pos]
    put("RqGapPosMedian", ppu(st.median(pos_gaps)), SRC + " (median gap among comparisons with a positive gap, pp)")
    put("RqChanceBelowGap", len(excess) - int(macros["RqChanceExcessOverGap"]),
        SRC + " (positive-gap comparisons whose gap exceeds their expected chance excess)")
    put("RqGapStudiesMID", sum(1 for v in gap_study_meds.values() if v >= MID),
        SRC + " (studies whose median gap >= MID)")

    # What the strongest single agent was, where it differed from the matched baseline.
    def strongest_kind(cfg: str) -> str:
        c = cfg.lower()
        if "self-consistency" in c or "+sc" in c or "sc," in c or "x5" in c:
            return "sampling"
        if "rag" in c:
            return "retrieval"
        if "self-refine" in c or "reflexion" in c:
            return "refine"
        if "cot" in c or "few-shot" in c or "medprompt" in c:
            return "prompting"
        return "other"
    kinds: dict[str, set] = defaultdict(set)
    for r in prim:
        if r.acc_strongest is None or r.acc_baseline is None or r.acc_strongest - r.acc_baseline <= 0:
            continue
        kinds[strongest_kind(r.raw.get("strongest_single_agent_config") or "")].add(r.study)
    differing = set().union(*kinds.values()) if kinds else set()
    put("RqStrongPromptOrSampling", len(kinds.get("prompting", set()) | kinds.get("sampling", set())),
        SRC + " (studies whose strongest single agent used prompting or sampling, either kind)")
    put("RqStrongDiffStudies", len(differing), SRC + " (studies with a strongest single agent above the matched baseline)")
    for kind, tag in (("sampling", "Sampling"), ("prompting", "Prompting"), ("retrieval", "Retrieval"),
                      ("refine", "Refine"), ("other", "Other")):
        put(f"RqStrong{tag}", len(kinds.get(kind, set())),
            SRC + f" (studies whose strongest single agent was of kind '{kind}'; a study can count in several)")

    # ======================= RQ1b: single-agent baselines across studies (delta_base) ===============
    # Protocol RQ1 / plan 9.1: range of baseline accuracy for the same benchmark and model across
    # studies, estimable with at least three studies. The protocol's cell (same evaluation group and
    # model) never reached three studies, so cells are coarsened to benchmark family x model; each
    # study contributes the median of its own-run matched baselines (rows marked primary, baseline run
    # by the study, not cited); hard subsets excluded (they are RQ3), subsamples and topical subsets kept.
    cell: dict[tuple, dict] = defaultdict(lambda: defaultdict(list))
    detail: dict[tuple, dict] = defaultdict(dict)
    for r in rows:
        if not (r.study and r.peer_reviewed and r.eg_tier == "primary" and r.primary
                and r.comparison_type == "A" and r.acc_baseline is not None):
            continue
        if (r.raw.get("baseline_numbers") or "").strip().lower() != "run" or is_hard_subset(r):
            continue
        key = (bench_family(r), model_name(r))
        cell[key][r.study].append(r.acc_baseline)
        detail[key][r.study] = {
            "n_items": (r.raw.get("n_items") or "").split(" ")[0],
            "n_options": (r.raw.get("n_options") or "").split(" ")[0],
            "subset": (r.eg_id or "").split("|")[-1],
            "prompt": (r.raw.get("baseline_config") or ""),
        }
    estimable_all = {k: v for k, v in cell.items() if len(v) >= 3}
    # Like-for-like version used in the text: baselines without tools or retrieval, and an identical value
    # that studies of one shared-baseline group (screening/S3/shared_baseline_sources.csv) report on the same
    # benchmark and model counted once (the lowest study ID kept), since such values are not independent runs.
    groups = []
    with (ROOT / "screening" / "S3" / "shared_baseline_sources.csv").open(encoding="utf-8") as fh:
        for g in csv.DictReader(fh):
            groups.append(set((g.get("study_ids") or "").split(";")))
    def tool_or_rag(cfg: str) -> bool:
        c = cfg.lower()
        return "tool" in c or "rag" in c or "retriev" in c
    lfl: dict[tuple, dict] = {}
    dropped_shared = set()
    for k, v in cell.items():
        kept = {s_: vals for s_, vals in v.items() if not tool_or_rag(detail[k][s_]["prompt"])}
        meds = {s_: st.median(vals) for s_, vals in kept.items()}
        for s_ in sorted(meds):
            for t in sorted(meds):
                if t > s_ and t in kept and s_ in kept and abs(meds[s_] - meds[t]) < 1e-9 \
                        and any({s_, t} <= g for g in groups):
                    kept.pop(t); dropped_shared.add((k, t))
        lfl[k] = kept
    estimable = {k: v for k, v in lfl.items() if len(v) >= 3}
    put("RqBaseSharedDropped", len(dropped_shared), SRC + " (benchmark x model cells in which a shared-source identical baseline was counted once)")
    # Primary analysis with comparisons that repeat, value for value, another study of the same shared-baseline
    # group counted once (planned for group SB03 in screening/S3/shared_baseline_sources.csv).
    seen, dup = {}, []
    for r in sorted(prim, key=lambda r: r.study):
        key = (bench_family(r), model_name(r), r.acc_baseline, r.acc_mas)
        if key in seen and any({seen[key], r.study} <= g for g in groups) and seen[key] != r.study:
            dup.append(r)
        else:
            seen.setdefault(key, r.study)
    dedup = summarise([r for r in prim if r not in dup], "dedup")
    put("RqSharedDupRows", len(dup), SRC + " (primary rows that repeat another study's values in a shared-baseline group)")
    put("RqSharedDupStudies", len({r.study for r in dup}) + len({seen[(bench_family(r), model_name(r), r.acc_baseline, r.acc_mas)] for r in dup}),
        SRC + " (studies involved in those repeated values)")
    put("RqSharedDedupMedian", sgn(dedup["median"]),
        SRC + " (primary median with repeated shared-source comparisons counted once, pp)")
    shared_studies = {r.study for r in dup} | {seen[(bench_family(r), model_name(r), r.acc_baseline, r.acc_mas)] for r in dup}
    without = summarise([r for r in prim if r.study not in shared_studies], "without_shared")
    put("RqSharedDropMedian", sgn(without["median"]), SRC + " (primary median without both shared-source studies, pp)")
    put("RqSharedDropCIlo", sgn(without["ci_lo"]), SRC + " (its 95% CI lower)")
    put("RqSharedDropCIhi", sgn(without["ci_hi"]), SRC + " (its 95% CI upper)")
    put("RqSharedDropK", without["k"], SRC + " (studies)")
    put("RqSharedDedupCIlo", sgn(dedup["ci_lo"]), SRC + " (its 95% CI lower)")
    put("RqSharedDedupCIhi", sgn(dedup["ci_hi"]), SRC + " (its 95% CI upper)")
    # The protocol's cell is the evaluation group (benchmark, version, split, sampling) x model.
    proto: dict[tuple, set] = defaultdict(set)
    for r in rows:
        if (r.study and r.peer_reviewed and r.eg_tier == "primary" and r.primary and r.comparison_type == "A"
                and r.acc_baseline is not None and (r.raw.get("baseline_numbers") or "").strip().lower() == "run"
                and not is_hard_subset(r)):
            proto[(r.eg_id, r.raw.get("backbone_id"))].add(r.study)
    put("RqBaseProtoCellMax", max(len(v) for v in proto.values()),
        SRC + " (most studies in any protocol cell, evaluation group x model)")
    ranges = {}
    for k in sorted(estimable):
        meds = {s: st.median(v) for s, v in estimable[k].items()}
        ranges[k] = max(meds.values()) - min(meds.values())
    ranges_all = {}
    table = []
    for k in sorted(estimable_all):
        meds = {s: st.median(v) for s, v in estimable_all[k].items()}
        ranges_all[k] = max(meds.values()) - min(meds.values())
        for s, m in sorted(meds.items(), key=lambda kv: kv[1]):
            d = detail[k][s]
            table.append({"benchmark": k[0], "model": k[1], "study": s, "baseline_acc": f"{m:.1f}",
                          "n_items": d["n_items"], "n_options": d["n_options"], "item_set": d["subset"],
                          "baseline_config": d["prompt"],
                          "like_for_like": "yes" if (k in estimable and s in estimable[k]) else
                          ("shared value" if (k, s) in dropped_shared else "no")})
    with (HERE / "tables" / "si_rq_baselines.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]) if table else ["benchmark"])
        w.writeheader()
        w.writerows(table)
    put("RqBaseCellsTwo", sum(1 for v in cell.values() if len(v) >= 2),
        SRC + " (benchmark x model cells with own-run matched baselines from >= 2 studies)")
    put("RqBaseCells", len(estimable), SRC + " (cells with >= 3 studies: delta_base estimable)")
    put("RqBaseCellStudies", len({s for v in estimable.values() for s in v}), SRC + " (studies in those cells)")
    if ranges:
        put("RqBaseRangeMin", ppu(min(ranges.values())), SRC + " (smallest delta_base, pp)")
        put("RqBaseRangeMax", ppu(max(ranges.values())), SRC + " (largest delta_base, pp)")
        put("RqBaseRangeMedian", ppu(st.median(ranges.values())), SRC + " (median delta_base, pp)")
        put("RqBaseCellsAboveGain", sum(1 for v in ranges.values() if r1(v) > r1(main["median"])),
            SRC + " (cells whose delta_base exceeds the primary median gain)")
    put("RqBaseAllCells", len(estimable_all), SRC + " (cells with >= 3 studies when tool/retrieval baselines and shared values are kept)")
    put("RqBaseAllRangeMax", ppu(max(ranges_all.values())), SRC + " (largest range with all baseline types kept, pp)")
    put("RqBaseAllRangeMin", ppu(min(ranges_all.values())), SRC + " (smallest range with all baseline types kept, pp)")

    # ======================= RQ2: number of agents, rounds, self-consistency =======================
    agent_rows = [r for r in rows if r.comparison_type == "B" and r.ablated_factor == "n_agents"
                  and secondary_gate(r)]
    more_minus_fewer: dict[str, list] = defaultdict(list)
    ablation_table = []
    for r in agent_rows:
        barm = (r.raw.get("baseline_arm_id") or "")
        hit = [v for (s, sub), v in AGENT_LEVELS.items() if s == r.study and sub in barm]
        if not hit:
            raise SystemExit(f"agent-number ablation without recorded levels: {r.study} {barm}")
        mas_n, var_n = hit[0]
        diff = r.delta_acc if mas_n > var_n else -r.delta_acc
        # R is reported system / variant; orient it like diff (more agents / fewer agents)
        r_more = None if r.R is None else (r.R if mas_n > var_n else 1 / r.R)
        more_minus_fewer[r.study].append(diff)
        ablation_table.append({"rq": "RQ2", "study": r.study, "factor": "n_agents",
                               "contrast": f"{max(mas_n, var_n)} vs {min(mas_n, var_n)} agents",
                               "delta_pp": f"{diff:+.1f}", "benchmark": r.eg_id, "model": r.raw.get("backbone_id"),
                               "R": "" if r_more is None else f"{r_more:.2f}",
                               "cost_metric": "" if r.R is None else (r.raw.get("cost_metric_used") or "")})
    agent_meds = {s: st.median(v) for s, v in more_minus_fewer.items()}
    rep_minus_var: dict[str, list] = defaultdict(list)
    for r in agent_rows:
        rep_minus_var[r.study].append(r.delta_acc)
    put("RqAgentReportedBetter", sum(1 for v in rep_minus_var.values() if st.median(v) > 0),
        SRC + " (agent-number studies in which the reported configuration was the more accurate)")
    put("RqAgentStudies", len(agent_meds), SRC + " (studies with a within-study agent-number ablation)")
    put("RqAgentRows", len(agent_rows), SRC + " (rows)")
    put("RqAgentMoreBetter", sum(1 for v in agent_meds.values() if v > 0), SRC + " (studies: more agents more accurate)")
    put("RqAgentMoreWorse", sum(1 for v in agent_meds.values() if v < 0), SRC + " (studies: more agents less accurate)")
    diffs = [d for v in more_minus_fewer.values() for d in v]
    put("RqAgentDiffMin", sgn(min(diffs)), SRC + " (smallest more-minus-fewer difference, pp)")
    put("RqAgentDiffMax", sgn(max(diffs)), SRC + " (largest more-minus-fewer difference, pp)")
    put("RqAgentWithR", sum(1 for r in agent_rows if r.R is not None), SRC + " (agent-number rows with a cost ratio)")
    # Ladders: the same system at three or more agent counts within one study (needed for H1).
    ladder: dict[tuple, set] = defaultdict(set)
    for r in rows:
        if not (r.study and r.peer_reviewed and r.eg_tier == "primary" and r.acc_mas is not None):
            continue
        n = num(r.raw.get("n_agents"))
        if n is not None:
            ladder[(r.study, r.raw.get("arm_id"), r.eg_id, r.raw.get("backbone_id"))].add(n)
    for r in agent_rows:   # add both sides of each ablation, since the variant's count is not on its own row
        barm = (r.raw.get("baseline_arm_id") or "")
        a, b = [v for (s, sub), v in AGENT_LEVELS.items() if s == r.study and sub in barm][0]
        ladder[(r.study, r.raw.get("arm_id"), r.eg_id, r.raw.get("backbone_id"))] |= {a, b}
    ladder_studies = {k[0] for k, v in ladder.items() if len(v) >= 3}
    put("RqLadderThree", len(ladder_studies),
        SRC + " (studies with one system evaluated at >= 3 agent counts on one benchmark and model)")
    round_rows = [r for r in rows if r.comparison_type == "B" and r.ablated_factor == "n_rounds" and secondary_gate(r)
                  and not any(s_ == r.study and sub in (r.raw.get("baseline_arm_id") or "")
                              for (s_, sub) in ROUND_NOT_SINGLE)]
    for r in round_rows:   # the stored delta is "more rounds minus fewer" only if the variant has fewer rounds
        barm = r.raw.get("baseline_arm_id") or ""
        if not any(s == r.study and sub in barm for (s, sub) in ROUND_FEWER):
            raise SystemExit(f"rounds ablation without a recorded direction: {r.study} {barm}")
    put("RqRoundStudies", len({r.study for r in round_rows}), SRC + " (studies with a rounds ablation)")
    put("RqRoundRows", len(round_rows), SRC + " (rows of rounds ablations, one factor changed)")
    if round_rows:
        put("RqRoundDiffMin", sgn(min(r.delta_acc for r in round_rows)), SRC + " (rounds ablation, more minus fewer)")
        put("RqRoundDiffMax", sgn(max(r.delta_acc for r in round_rows)), SRC + " (rounds ablation, more minus fewer)")
    for r in round_rows:
        ablation_table.append({"rq": "RQ2", "study": r.study, "factor": "n_rounds",
                               "contrast": "more vs fewer rounds", "delta_pp": f"{r.delta_acc:+.1f}",
                               "benchmark": r.eg_id, "model": r.raw.get("backbone_id"),
                               "R": "" if r.R is None else f"{r.R:.2f}",
                               "cost_metric": "" if r.R is None else (r.raw.get("cost_metric_used") or "")})

    # Against self-consistency (the same model sampled several times, majority answer), at any cost.
    sc_rows = [r for r in rows if r.comparison_type == "A" and secondary_gate(r)
               and "self-consistency" in (r.raw.get("baseline_config") or "").lower()]
    sc = summarise(sc_rows, "sc")
    put("RqSCK", sc["k"], SRC + " (studies comparing with a self-consistency baseline, secondary gate)")
    put("RqSCN", sc["n"], SRC + " (tie-collapsed comparisons)")
    put("RqSCMedian", sgn(sc["median"]), SRC + " (median gain over self-consistency, pp)")
    put("RqSCCIlo", sgn(sc["ci_lo"]), SRC + " (study-cluster bootstrap 95% CI, lower)")
    put("RqSCCIhi", sgn(sc["ci_hi"]), SRC + " (study-cluster bootstrap 95% CI, upper)")
    put("RqSCStudyMedian", sgn(sc["study_median"]), SRC + " (median of study-level medians of the gain over self-consistency, pp)")
    sc_slo, sc_shi = study_median_ci(sc_rows)
    put("RqSCStudyCIlo", sgn(sc_slo), SRC + " (bootstrap over studies of the median of study medians, 95% CI lower)")
    put("RqSCStudyCIhi", sgn(sc_shi), SRC + " (bootstrap over studies of the median of study medians, 95% CI upper)")
    sc_counts = Counter(r.study for r in sc_rows)
    top_s, top_n = sc_counts.most_common(1)[0]
    put("RqSCTopStudyRows", top_n, SRC + f" (rows contributed by the study with most self-consistency rows: {top_s})")
    put("RqSCRowsAll", len(sc_rows), SRC + " (self-consistency rows before tie collapsing)")
    put("RqSCWithR", len({r.study for r in sc_rows if r.R is not None}),
        SRC + " (of those studies, with a cost ratio on any self-consistency row)")
    sc_by_study = defaultdict(list)
    for r in sc_rows:
        sc_by_study[r.study].append(r.delta_acc)
    put("RqSCStudiesNeg", sum(1 for v in sc_by_study.values() if st.median(v) < 0),
        SRC + " (studies whose median gain over self-consistency is negative)")
    near_sc = [r for r in sc_rows if r.R is not None and 0.8 <= r.R <= 1.25]
    put("RqSCNearStudies", len({r.study for r in near_sc}), SRC + " (self-consistency rows at 0.8 <= R <= 1.25: studies)")
    put("RqSCNearRows", len(near_sc), SRC + " (rows)")
    if near_sc:
        put("RqSCNearMin", sgn(min(r.delta_acc for r in near_sc)), SRC + " (near-budget gains over self-consistency)")
        put("RqSCNearMax", sgn(max(r.delta_acc for r in near_sc)), SRC + " (near-budget gains over self-consistency)")

    # ======================= RQ3: item difficulty =================================================
    # A within-study test of H3 needs the same study to report the gain on hard and on easier items.
    hard_studies = {r.study for r in prim if is_hard_subset(r)}
    other_studies = {r.study for r in prim if not is_hard_subset(r)}
    put("RqDiffBothStudies", len(hard_studies & other_studies),
        SRC + " (primary studies reporting gains on a hard subset and on other items)")
    put("RqDiffHardStudies", len(hard_studies), SRC + " (primary studies evaluated on a hard subset)")
    hard = summarise([r for r in prim if is_hard_subset(r)], "hard")
    put("RqDiffHardRows", hard["n"], SRC + " (tie-collapsed comparisons on hard subsets)")
    put("RqDiffHardMedian", sgn(hard["median"]), SRC + " (median gain on hard subsets, between-study)")
    rest = summarise([r for r in prim if not is_hard_subset(r)], "rest")
    put("RqDiffRestMedian", sgn(rest["median"]), SRC + " (median gain on other item sets)")
    put("RqDiffRestK", rest["k"], SRC + " (studies contributing other item sets)")
    put("RqDiffRestN", rest["n"], SRC + " (tie-collapsed comparisons on other item sets)")

    # ======================= RQ4: collaboration mechanism ==========================================
    mech_rows = [r for r in rows if r.comparison_type == "B" and secondary_gate(r)
                 and r.ablated_factor not in MECH_FACTORS_EXCLUDED]
    pair: dict[tuple, list] = defaultdict(list)
    for r in mech_rows:
        pair[(r.study, r.ablated_factor)].append(r.delta_acc)
        ablation_table.append({"rq": "RQ4", "study": r.study, "factor": r.ablated_factor,
                               "contrast": "reported system vs same system with the factor removed or changed",
                               "delta_pp": f"{r.delta_acc:+.1f}", "benchmark": r.eg_id,
                               "model": r.raw.get("backbone_id"), "R": "" if r.R is None else f"{r.R:.2f}",
                               "cost_metric": "" if r.R is None else (r.raw.get("cost_metric_used") or "")})
    pair_meds = {k: st.median(v) for k, v in pair.items()}
    per_factor = Counter(f for (_, f) in pair)
    mech_R_rows = [r for r in mech_rows if r.R is not None]
    put("RqMechRDerived", sum(1 for r in mech_R_rows if (r.raw.get("cost_source") or "").startswith("derived")),
        SRC + " (mechanism rows whose cost ratio we derived from the described architecture)")
    put("RqMechRReported", sum(1 for r in mech_R_rows if (r.raw.get("cost_source") or "") == "reported"),
        SRC + " (mechanism rows whose cost ratio the study reported)")
    put("RqMechStudies", len({s for s, _ in pair}), SRC + " (studies with a single-mechanism ablation)")
    put("RqMechRows", len(mech_rows), SRC + " (rows)")
    put("RqMechFactors", len(per_factor), SRC + " (distinct mechanism factors ablated)")
    put("RqMechMaxK", max(per_factor.values()), SRC + " (most studies ablating any one factor)")
    # The frozen codebook (protocol/codebook_v1.0.md section 2, decision 2) fixed six main Type B factors F1-F6.
    prespec = ("m_debate", "m_role", "m_hetero", "m_verify", "m_early_stop", "ctl_adaptive")
    adaptive_rows = [r for r in rows if r.comparison_type == "B" and secondary_gate(r) and r.ablated_factor == "ctl_adaptive"]
    put("RqPrespecFactors", len(prespec), "protocol/codebook_v1.0.md section 2 (main Type B factors fixed before extraction)")
    put("RqPrespecAblated", sum(1 for f in prespec if f in per_factor),
        SRC + " (of the six codebook factors, those ablated in any admitted row)")
    if {f for f in prespec if f in per_factor} != {"m_debate", "m_role", "m_verify", "ctl_adaptive"}:
        raise SystemExit("Results/Discussion name the ablated codebook factors (debate, role division, verification, "
                         f"adaptive routing); now {sorted(f for f in prespec if f in per_factor)}")
    put("RqPrespecAnalyzed", sum(1 for f in prespec if f in per_factor),
        SRC + " (of the six codebook factors, those in the RQ4 ablation analysis)")
    put("RqMechFactorsAtMax", sum(1 for v in per_factor.values() if v == max(per_factor.values())),
        SRC + " (factors ablated in that many studies)")
    top5 = sorted(mech_rows, key=lambda r: -r.delta_acc)[:5]
    named_at_max = {"m_agg", "m_context", "m_debate", "m_recruit", "m_hier", "m_topology", "m_verify"}
    at_max = {f for f, v in per_factor.items() if v == max(per_factor.values())}
    if at_max != named_at_max:
        raise SystemExit(f"Results names the factors ablated in the most studies; now {sorted(at_max)}")
    mech_top5_context = all(r.ablated_factor == "m_context" for r in top5)
    put("RqMechPairs", len(pair_meds), SRC + " (study x factor contrasts)")
    pos = sum(1 for v in pair_meds.values() if v > 0)
    neg = sum(1 for v in pair_meds.values() if v < 0)
    put("RqMechPairsPos", pos, SRC + " (contrasts in which the reported system was more accurate)")
    put("RqMechPairsNeg", neg, SRC + " (contrasts in which removing the factor was more accurate)")
    put("RqMechPairMedian", sgn(st.median(pair_meds.values())), SRC + " (median of study x factor medians, pp)")
    put("RqMechWithR", sum(1 for r in mech_rows if r.R is not None), SRC + " (mechanism rows with a cost ratio)")
    put("RqMechWithRStudies", len({r.study for r in mech_rows if r.R is not None}), SRC + " (studies)")
    for factor, tag in (("m_debate", "Debate"), ("m_topology", "Topology"), ("m_verify", "Verify"),
                        ("m_context", "Context")):
        put(f"RqMech{tag}K", per_factor.get(factor, 0), SRC + f" (studies ablating {factor})")

    with (HERE / "tables" / "si_rq_ablations.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(ablation_table[0]))
        w.writeheader()
        w.writerows(sorted(ablation_table, key=lambda d: (d["rq"], d["factor"], d["study"])))

    # How many studies in the within-study contrasts are outside the primary analysis (they can enter
    # these contrasts without a matched-baseline row that meets every primary criterion).
    prim_studies = {r.study for r in prim}
    put("RqSCInPrimary", len({r.study for r in sc_rows} & prim_studies), SRC + " (self-consistency studies among the primary studies)")
    put("RqAgentInPrimary", len(set(agent_meds) & prim_studies), SRC + " (agent-number studies among the primary studies)")
    put("RqMechInPrimary", len({s for s, _ in pair} & prim_studies), SRC + " (mechanism-ablation studies among the primary studies)")
    put("RqWithinStudies", len({r.study for r in sc_rows} | set(agent_meds) | {r.study for r in round_rows}
                                 | {s for s, _ in pair}),
        SRC + " (studies contributing any within-study contrast for RQ2 or RQ4)")

    # ======================= model scale (protocol H2), within study ================================
    scale: dict[tuple, dict] = defaultdict(lambda: defaultdict(list))
    for r in prim:
        a = num(r.raw.get("active_params_b"))
        if a is not None:
            scale[(r.study, r.raw.get("arm_id"), r.eg_id)][a].append(r.delta_acc)
    h2: dict[str, list] = defaultdict(list)
    for k, v in scale.items():
        if len(v) >= 2:
            h2[k[0]].append(st.median(v[min(v)]) - st.median(v[max(v)]))
    put("RqScaleStudies", len(h2), SRC + " (primary studies with the same system on two or more model sizes)")
    put("RqScaleSmallerBetter", sum(1 for v in h2.values() if st.median(v) > 0),
        SRC + " (of those, the gain was larger with the smaller model)")

    # ======================= guards for sentences in the manuscript ================================
    m = lambda k: float(macros[k].replace(r"\ensuremath{-}", "-"))  # noqa: E731
    assert m("RqGapMedian") > 0, "RQ1: 'the strongest single agent exceeded the matched baseline' no longer true"
    assert int(macros["RqBaseCells"]) < 10, "RQ1: 'only a few benchmark-model cells' no longer true"
    assert min(r.delta_acc for r in gap_rows) >= 0, "RQ1: 'this gap cannot be negative' no longer true"
    st074 = [d for d in more_minus_fewer.get("ST074", [])]
    assert st074 and all(d < 0 for d in st074), \
        "RQ2: 'KAMAC's accuracy fell as initial experts grew from one to five' no longer true"
    # 2026-12-19: ST129 Society-of-Mind sweep (2/3/4 agents x four round/summarization configs) joined
    # the ladder; directions are mixed across configurations (two configs peak at three agents, one
    # peaks at two, one keeps rising to four), so the median pairwise difference is 0 pp and the study
    # counts as neither more-better nor more-worse.
    st129 = [d for d in more_minus_fewer.get("ST129", [])]
    assert st129 and min(st129) < 0 < max(st129) and macros["RqLadderThree"] == "2", \
        "RQ2: 'the SoM sweep was mixed across configurations (gains and losses); two studies spanned three agent counts' no longer true"
    mech_R = [r.R for r in mech_rows if r.R is not None]
    assert all(x > 1 for x in mech_R), "RQ4: 'each costed reported system used more inference than its ablation' no longer true"
    assert not any(0.8 <= x <= 1.25 for x in mech_R), "RQ4: 'none compared mechanisms at equal cost' no longer true"
    assert macros["RqSCInPrimary"] == macros["RqSCK"], "Table 5: 'self-consistency in \\RqSCK of \\MainK' needs \\RqSCInPrimary"
    # Guards for Discussion sentences that compare these values with macros of numbers_extra.tex.
    extra = (HERE / "numbers_extra.tex").read_text(encoding="utf-8")
    def xval(name: str) -> float:
        v = re.search(r"\\newcommand\{\\%s\}\{(.*?)\\xspace\}" % name, extra).group(1)
        return float(v.replace(r"\ensuremath{-}", "-"))
    sub_meds = [xval(f"SubgMech{t}Median") for t in
                ("Debate", "EarlyStop", "Hetero", "Hier", "Parallel", "Role", "Selfrefine", "Verify")]
    assert max(sub_meds) - min(sub_meds) < m("RqBaseRangeMin") and \
        abs(m("RqDiffHardMedian") - m("RqDiffRestMedian")) < m("RqBaseRangeMin"), \
        "Discussion: 'differences between mechanisms and between hard and other items are smaller than the spread' no longer true"
    assert xval("BaseZeroShotDirectPct") + xval("BaseZeroShotCotPct") > 50, \
        "Discussion: 'the matched baseline was usually a single zero-shot prompt' no longer true"
    ctx = [v for (s_, f), v in pair.items() if f == "m_context"]
    assert ctx and all(max(v) >= 20 for v in ctx), \
        "Discussion: 'very large losses on removing context sharing' (>= 20 pp in each study) no longer true"
    assert abs(m("RqSharedDropMedian") - main["median"]) < MID, "RQ1: 'dropping both shared-source studies barely changes the estimate' no longer true"
    assert abs(m("RqSharedDedupMedian") - main["median"]) < MID, "RQ1: 'counting shared values once barely changes the estimate' no longer true"
    derived = (HERE / "numbers_derived.tex").read_text(encoding="utf-8")
    win_hi = float(re.search(r"\\newcommand\{\\DvWinnerHi\}\{([0-9.]+)", derived).group(1))
    assert abs(m("RqChanceExcessMedian") - m("RqGapMedian")) < 1.0, \
        "Results/Discussion: 'chance could produce an excess about as large as the median paired gap' no longer true"
    assert m("RqChanceExcessMedian") < m("RqGapPosMedian") and int(macros["RqChanceBelowGap"]) * 2 > int(macros["RqChanceK"]), \
        "Results/Discussion: 'most positive gaps exceed their chance excess' no longer true"
    for nm in ("Medagentboard", "Medicalagentsbench"):
        m6, m0 = xval(f"Study{nm}SSixMedian"), xval(f"Study{nm}Median")
        assert m6 < 0 or m6 < m0, f"Discussion: '{nm}: smaller or negative gain against the strongest single agent' no longer true"
    assert int(macros["RqParseNRStudies"]) == main["k"], "Results/Discussion: 'no primary study stated how unparseable answers were scored' no longer true"
    assert xval("StudPredPublic") * 5 <= main["k"], "Discussion: 'per-item predictions were rarely released' no longer true"
    assert m("RqSCStudyCIhi") >= m("RqSCCIhi"), "Discussion quotes the study-level upper limit as the larger one"
    assert "ST065" in hard_studies, "Discussion: 'one of the hard-subset studies (ST065) kept items most models failed' no longer applies"
    assert mech_top5_context, "Results: 'the largest ablation losses came from context sharing' no longer true"
    assert set(h2) == {"ST104", "ST115"}, "Results/Discussion: 'the two H2 studies are the two shared-source studies' no longer true"
    assert int(macros["RqAgentReportedBetter"]) * 2 > int(macros["RqAgentStudies"]), \
        "Results: 'a study tends to report its more accurate configuration' no longer true"
    assert int(macros["RqMechRReported"]) == 0, "RQ4: 'none of the analyzed ablation rows carried a reported cost ratio' no longer true"
    assert m("RqSCStudyCIlo") < 0 < m("RqSCStudyCIhi"), "RQ2: 'both self-consistency summaries have intervals that include zero' no longer true"
    assert int(macros["RqBaseAllRangeMax"].split(".")[0]) > int(macros["RqBaseRangeMax"].split(".")[0]), "RQ1 wording on tool baselines"
    assert macros["RqBaseProtoCellMax"] and int(macros["RqBaseProtoCellMax"]) < 3, "Methods: 'the protocol cell never reached three studies' no longer true"
    contrast_rows = sc_rows + agent_rows + round_rows + mech_rows
    assert not any(retrieval_advantage(r) for r in contrast_rows), \
        "Methods: 'no row in these contrasts had retrieval or tools without equal access' no longer true"
    # Methods: "with five or fewer studies the smallest attainable two-sided P of a sign test, 2^(1-k),
    # exceeds 0.05, so the protocol's sign tests of H1-H4 were not run". Each hypothesis must still be
    # in that situation for the sentence to hold.
    for key, h in (("RqLadderThree", "H1"), ("RqScaleStudies", "H2"), ("RqDiffBothStudies", "H3"),
                   ("RqSCNearStudies", "H4")):
        k = int(macros[key])
        assert k <= 4 and (k == 0 or 2 ** (1 - k) > 0.05), f"{h}: Methods says k <= 4 (one-sided 2^-k > 0.05 too); now k={k}"
    assert int(macros["RqAgentMoreBetter"]) > 0 and int(macros["RqAgentMoreWorse"]) > 0, \
        "RQ2: 'adding agents helped in some studies and hurt in others' no longer true"
    # 2026-12-19: ST129's sweep printed USD cost per configuration point; within-table ratios are
    # unit-independent (the paper does not assert a per-question vs per-run basis).
    agent_R = [r.R for r in agent_rows if r.R is not None]
    assert agent_R and all(x > 1 for x in agent_R) and max(agent_R) < 2.1, \
        "RQ2: 'the costed agent sweep rose with agent count, at most roughly doubling cost from 2 to 4 agents' no longer true"
    assert int(macros["RqDiffBothStudies"]) == 0, "RQ3: 'no study reported both hard and other items' no longer true"
    assert int(macros["RqMechMaxK"]) <= 2, "RQ4: 'no mechanism was ablated in more than two studies' no longer true"
    assert int(macros["RqMechPairsNeg"]) == 0, "RQ4: 'every ablation favoured the reported system' no longer true"
    assert int(macros["RqBaseCellsAboveGain"]) == int(macros["RqBaseCells"]), \
        "RQ1: 'in every estimable cell the spread exceeded the median gain' no longer true"
    assert m("RqSCCIlo") < 0 < m("RqSCCIhi"), "RQ2: 'the interval for the gain over self-consistency includes zero' no longer true"


def compute_rq3_rq4_sources() -> None:
    """2026-12-21 (RQ2--RQ4 revision): difficulty strata (RQ3) and reported mechanism cost (RQ4).

    Inputs in tables/ (repository root): rq3_detailed_results.csv, rq3_st063_uncertainty.csv,
    dataset_difficulty_reassessment.csv, rq4_cost_evidence.csv; plus the reconciled table for ST009.
    Exploratory: feeds no primary estimate. Writes tables/tab_rq3_difficulty.tex."""
    T = ROOT / "tables"
    read = lambda n: list(csv.DictReader((T / n).open(encoding="utf-8")))  # noqa: E731
    det, unc = read("rq3_detailed_results.csv"), read("rq3_st063_uncertainty.csv")
    U = {(r["baseline"], r["contrast"]): r for r in unc}
    S63, S65, S41 = ("tables/rq3_st063_uncertainty.csv", "tables/rq3_detailed_results.csv (ST065)",
                     "tables/rq3_detailed_results.csv (ST041)")
    BASES = (("zero_shot", "Zs", "Zero-shot"), ("few_shot", "Few", "Few-shot"), ("sc", "Samp", "Sampling without CoT"),
             ("cot", "Cot", "CoT, one call"), ("cot_sc", "Sc", "CoT with self-consistency"))
    for b, B, _ in BASES:
        put(f"RqIrtBase{B}Hard", f"{r1(float(U[(b, 'hard')]['baseline_acc']))}", S63 + f" ({b}, accuracy of the single agent on hard items, %)")
        for c, C in (("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard"), ("hard_minus_easy", "HardEasy")):
            r = U[(b, c)]
            put(f"RqIrt{B}{C}", sgn(round(float(r["mean_gain_pp"]), 6)), S63 + f" ({b}, {c}, mean of three frameworks, pp)")
            put(f"RqIrt{B}{C}Lo", sgn(float(r["ci_lo"])), S63 + " (item bootstrap 95% CI, lower)")
            put(f"RqIrt{B}{C}Hi", sgn(float(r["ci_hi"])), S63 + " (item bootstrap 95% CI, upper)")
    for c, C in (("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard")):
        put(f"RqIrtN{C}", U[("zero_shot", c)]["items"], S63 + f" (items, {c} tercile)")
    # cost of the three systems relative to each single-agent baseline on MedQA (whole benchmark, US$)
    cfg63 = {"zero-shot-direct": "Zs", "zero-shot-cot": "Cot", "cot-self-consistency": "Sc"}
    R63 = defaultdict(list)
    for r in load_reconciled()[0]:
        if r.study == "ST063" and r.comparison_type == "A" and r.eg_id.startswith("medqa") and r.R is not None \
                and r.raw["arm_id"] in ("colacare", "mdagents", "medagents") and r.raw["backbone_id"].startswith("deepseek-v3"):
            c_ = (r.raw["baseline_config"] or "").strip().lower()
            if c_ in cfg63:
                R63[cfg63[c_]].append(r.R)
    assert {k: len(v) for k, v in R63.items()} == {"Zs": 3, "Cot": 3, "Sc": 3}, R63
    for k, v in R63.items():
        d2 = 2 if max(v) < 1 else 1
        put(f"RqIrtR{k}Lo", f"{min(v):.{d2}f}", SRC + f" (ST063, MedQA, cost of the systems over baseline {k}, smallest)")
        put(f"RqIrtR{k}Hi", f"{max(v):.{d2}f}", SRC + f" (ST063, MedQA, cost of the systems over baseline {k}, largest)")
    assert max(R63["Sc"]) < 0.35 and min(R63["Sc"]) > 0.25, "RQ3: 'self-consistency cost about three to four times as much' no longer true"
    AG = {r["samples"]: r for r in read("rq3_st063_sample_agreement.csv")}
    S63a = "tables/rq3_st063_sample_agreement.csv"
    put("RqSampAgreeN", AG["agree"]["items"], S63a + " (items on which five chain-of-thought samples agree)")
    put("RqSampSplitN", AG["split"]["items"], S63a + " (items on which they split)")
    put("RqSampAgreeAcc", f"{float(AG['agree']['cot_sc_acc']):.0f}", S63a + " (accuracy of the vote when they agree, %)")
    put("RqSampSplitAcc", f"{float(AG['split']['cot_sc_acc']):.0f}", S63a + " (accuracy of the vote when they split, %)")
    put("RqSampSplitMas", f"{float(AG['split']['mean_of_three_systems_acc']):.0f}", S63a + " (mean accuracy of the three systems on the split items, %)")
    assert float(AG["split"]["cot_sc_acc"]) > float(AG["split"]["mean_of_three_systems_acc"]), "design check (ST063) no longer true"
    f = lambda r: float(r["gain_pp"])  # noqa: E731
    r63 = [r for r in det if r["work_id"] == "ST063" and r["framework"] != "ReConcile"]
    easy_zs = {round(float(r["single_model_baseline_acc_percent"]), 1) for r in r63
               if r["difficulty_level"] == "easy" and r["baseline_prompt"].startswith("zero")}
    assert len(easy_zs) == 1
    put("RqIrtEasyBase", easy_zs.pop(), S65.replace("ST065", "ST063") + " (zero-shot baseline accuracy on easy items, %)")
    r65 = [r for r in det if r["work_id"] == "ST065" and r["gain_pp"]]
    hard65 = [r for r in r65 if r["difficulty_level"] == "hard"]
    med65 = [r for r in r65 if r["difficulty_level"] == "medium"]
    put("RqIrtBenchHardMin", sgn(min(map(f, hard65))), S65)
    put("RqIrtBenchHardMax", sgn(max(map(f, hard65))), S65)
    put("RqIrtBenchNMedium", med65[0]["paired_items"], S65)
    put("RqIrtBenchNHard", hard65[0]["paired_items"], S65)
    # --- ST041: nine datasets, one system, two models ---
    r41 = [r for r in det if r["work_id"] == "ST041"]
    ref = {r["dataset"]: r for r in read("dataset_difficulty_reassessment.csv")}
    put("RqDsetN", len(ref), "tables/dataset_difficulty_reassessment.csv (datasets)")
    rank = lambda x: [sorted(x).index(v) + (x.count(v) - 1) / 2 for v in x]  # noqa: E731
    rhos = {}
    for model, held in (("GPT-3.5", "gpt4_baseline_acc_percent"), ("GPT-4", "gpt35_baseline_acc_percent")):
        rr = [r for r in r41 if r["model_name"] == model]
        rhos[model] = st.correlation(rank([-float(ref[r["dataset"]][held]) for r in rr]), rank([f(r) for r in rr]))
        put("RqDsetRho" + {"GPT-3.5": "Older", "GPT-4": "Newer"}[model], f"{rhos[model]:+.2f}",
            S41 + f" (Spearman correlation of challenge, defined by the other model, with the gain of {model})")
    # --- ST009: gains as reported, Llama 3.3-70B, against the single agent with retrieval ---
    rows9 = [r for r in load_reconciled()[0] if r.study == "ST009" and r.comparison_type == "A"
             and r.raw["backbone_id"] == "llama-3.3-70b" and r.raw["baseline_arm_id"] == "sa_rag"
             and r.raw["eg_id"].startswith("israeli_neuro_board")]
    l3 = [r.delta_acc for r in rows9 if "L3" in r.raw["difficulty_level"]]
    allq = [r.delta_acc for r in rows9 if "L3" not in r.raw["difficulty_level"]]
    assert len(l3) == 3 and len(allq) == 1 and min(l3) > allq[0], "RQ3: ST009 sentence no longer true"
    src9 = "extraction/v2/reconciled/ST009.csv (board questions, against the single agent with retrieval)"
    put("RqNeuroAll", sgn(allq[0]), src9); put("RqNeuroHardMin", sgn(min(l3)), src9); put("RqNeuroHardMax", sgn(max(l3)), src9)
    # --- RQ4: cost of a mechanism as reported ---
    C = {(r["study"], r["comparison"]): r for r in read("rq4_cost_evidence.csv")}
    def cost(study, start, tag):
        r = [v for (s, c), v in C.items() if s == study and c.startswith(start)]
        assert len(r) == 1, (study, start)
        r = r[0]; src = f"tables/rq4_cost_evidence.csv ({study}: {r['comparison']}; {r['source_location']})"
        d, ratio = float(r["acc_with"]) - float(r["acc_without"]), float(r["cost_with"]) / float(r["cost_without"])
        put(f"RqCost{tag}Gain", sgn(d), src); put(f"RqCost{tag}Ratio", f"{ratio:.2f}", src)
        return d, ratio
    deb = cost("ST008", "Debate vs", "Debate"); sel = cost("ST121", "Debate only", "Selective")
    gate = cost("ST042", "With vs without Verify gate, fixed", "Gate")
    mix = cost("ST117", "Mixed model", "Mixed"); conf = cost("ST117", "With vs without conf", "Conf")
    put("RqIrtCotHardAbs", ppu(abs(float(U[("cot", "hard")]["mean_gain_pp"]))), S63 + " (absolute value)")
    put("RqIrtScHardAbs", ppu(abs(float(U[("cot_sc", "hard")]["mean_gain_pp"]))), S63 + " (absolute value)")
    put("RqIrtScHardEasyAbs", ppu(abs(float(U[("cot_sc", "hard_minus_easy")]["mean_gain_pp"]))), S63 + " (absolute value)")
    # --- guards ---
    m = lambda k: float(macros[k].replace(r"\ensuremath{-}", "-"))  # noqa: E731
    assert min(m("RqIrtZsHard"), m("RqIrtFewHard"), m("RqIrtSampHard")) > 0 and m("RqIrtCotHardHi") < 0 \
        and max(m("RqIrtZsHardLo"), m("RqIrtFewHardLo"), m("RqIrtSampHardLo")) < 0, "RQ3: 'the sign depended on chain-of-thought' no longer true"
    assert float(U[("cot_sc", "hard")]["baseline_acc"]) - float(U[("cot", "hard")]["baseline_acc"]) < 5 \
        and float(U[("sc", "hard")]["baseline_acc"]) < float(U[("zero_shot", "hard")]["baseline_acc"]), "RQ3: 'repeated sampling added little' no longer true"
    assert m("RqIrtZsHard") > 0 > m("RqIrtScHard") and m("RqIrtScHardHi") < 0, "RQ3: 'the sign on hard items depended on the baseline' no longer true"
    assert m("RqIrtZsHardLo") < 0 and m("RqIrtZsHardEasyLo") < 0 < m("RqIrtZsHardEasyHi"), "RQ3: zero-shot hard gain interval no longer includes zero"
    assert m("RqIrtScHardEasyHi") < 0 and m("RqIrtZsMediumLo") > 0 and m("RqIrtScMediumLo") < 0 < m("RqIrtScMediumHi"), "RQ3 interval wording"
    assert max(map(abs, rhos.values())) < 0.3, "RQ3: 'no clear association across datasets' no longer true"
    assert m("RqIrtBenchHardMin") < 0 < m("RqIrtBenchHardMax")
    assert deb[0] > 0 and deb[1] > 1 and abs(sel[0]) < 0.5 and sel[1] < 0.5, "RQ4 reported-cost sentence (ST008, ST121)"
    assert gate[0] > 0 and gate[1] < 1 and mix[0] < 0 and mix[1] < 1 and conf[0] > 0 and conf[1] > 1, "RQ4 reported-cost sentence (preprints)"
    # --- table rows ---
    s1 = lambda x: sgn(x).replace("-", r"\ensuremath{-}", 1) if sgn(x).startswith("-") else sgn(x)  # noqa: E731
    lines = ["% GENERATED by emit_rq_numbers.py -- do not edit by hand."]
    for b, B, lab in BASES:
        cells = [f"{s1(round(float(U[(b, c)]['mean_gain_pp']), 6))} ({s1(float(U[(b, c)]['ci_lo']))} to {s1(float(U[(b, c)]['ci_hi']))})"
                 for c in ("easy", "medium", "hard")]
        d2 = 2 if B in R63 and max(R63[B]) < 1 else 1
        cost_ = f"{min(R63[B]):.{d2}f} to {max(R63[B]):.{d2}f}" if B in R63 else "NR"
        lines.append(f"{'ST063' if b == 'zero_shot' else ''} & {lab} & {cost_} & {r1(float(U[(b, 'hard')]['baseline_acc']))} & " + " & ".join(cells) + r" \\")
    lines.append(r"\midrule")
    r65 = read("rq3_st065_uncertainty.csv")
    assert [r["model"] for r in r65 if float(r["ci_lo"]) > 0.05 or float(r["ci_hi"]) < -0.05] == ["DeepSeek-V3"], \
        "RQ3: 'an interval that excluded zero for one of the five models' no longer true"
    for i_, r in enumerate(r65):
        lines.append(f"{'ST065' if not i_ else ''} & Zero-shot; {r['model'].replace('gpt-4o', 'GPT-4o')} & NR & {r1(float(r['baseline_acc']))} & NA & -- & "
                     f"{s1(round(float(r['mean_gain_pp']), 6))} ({s1(float(r['ci_lo']))} to {s1(float(r['ci_hi']))})" + r" \\")
        assert r["items"] == hard65[0]["paired_items"]
    lines[-1] = lines[-1].rstrip("\\").rstrip()
    (HERE / "tables" / "tab_rq3_difficulty.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def compute_outline_tables() -> None:
    """2026-12-21 (outline revision): Tables for RQ1 (comparator and baseline accuracy), RQ2 (accuracy at each
    agent count) and RQ4 (ablations by component). Post hoc, descriptive; feeds no primary estimate."""
    from lib.estimators import collapse_ties, cluster_bootstrap
    rows, _ = load_reconciled()
    prim = [r for r in rows if S.primary_spec(r)]
    out = lambda n, ls: (HERE / "tables" / n).write_text(  # noqa: E731
        "\n".join(["% GENERATED by emit_rq_numbers.py -- do not edit by hand."] + ls[:-1] + [ls[-1].rstrip("\\").rstrip()])
        + "\n", encoding="utf-8")
    neg = lambda t: t.replace("-", r"\ensuremath{-}") if t.startswith("-") else t  # noqa: E731
    g = lambda x: neg(sgn(round(x, 6)).replace(r"\ensuremath{-}", "-"))  # noqa: E731

    # --- RQ1: gain by accuracy of the matched baseline. A tie set keeps its median gain, its median baseline
    # accuracy and its median relative error reduction, so every comparison falls in exactly one band.
    def key(r):
        t = (r.tie_group_id or "").strip()
        return (r.study, t) if t.upper() not in {"NA", "NR", ""} else (r.study, id(r))
    sets = defaultdict(list)
    for r in prim:
        sets[key(r)].append(r)
    comp = [{"study": k[0], "base": st.median(r.acc_baseline for r in v), "gain": st.median(r.delta_acc for r in v),
             "s6": st.median(float(r.raw["acc_mas"]) - r.acc_strongest for r in v),
             "rer": st.median(100 * r.delta_acc / (100 - r.acc_baseline) for r in v)} for k, v in sets.items()]
    def summ(cs, f):
        by = defaultdict(list)
        for c in cs:
            by[c["study"]].append(c[f])
        lo, hi = cluster_bootstrap(by)
        return st.median(c[f] for c in cs), lo, hi, len(by), len(cs)
    chk, ref = summ(comp, "gain"), summarise(prim, "main")
    assert abs(chk[0] - ref["median"]) < 1e-9 and abs(chk[1] - ref["ci_lo"]) < 1e-9 and chk[4] == ref["n"], "RQ1 bands"
    src = SRC + " (primary comparisons by accuracy of the matched baseline, tie sets at their medians)"
    a = summ(comp, "rer")
    put("RqRerMedian", f"{r1(a[0])}", src + " relative error reduction, %")
    put("RqRerCIlo", f"{r1(a[1])}", src); put("RqRerCIhi", f"{r1(a[2])}", src)
    lines, band = [], {}
    for tag, lab, lo, hi in (("Low", "Below 50\\%", 0, 50), ("Mid", "50 to below 70\\%", 50, 70),
                             ("High", "70 to below 85\\%", 70, 85), ("Top", "85\\% or above", 85, 101)):
        cs = [c for c in comp if lo <= c["base"] < hi]
        G, S6, E = summ(cs, "gain"), summ(cs, "s6"), summ(cs, "rer")
        band[tag] = (G, S6, E)
        put(f"RqBand{tag}K", G[3], src + " studies"); put(f"RqBand{tag}N", G[4], src + " comparisons")
        for q, v in (("", G), ("Six", S6)):
            put(f"RqBand{tag}{q}Median", sgn(round(v[0], 6)), src + " pp"); put(f"RqBand{tag}{q}CIlo", sgn(v[1]), src); put(f"RqBand{tag}{q}CIhi", sgn(v[2]), src)
        put(f"RqBand{tag}Rer", f"{r1(E[0])}", src + " relative error reduction, %")
        by_ = defaultdict(list)
        for c in cs:
            by_[c["study"]].append(c)
        sm = {f_: st.median(st.median(c[f_] for c in v) for v in by_.values()) for f_ in ("gain", "s6")}
        put(f"RqBand{tag}SixStudyMedian", sgn(round(sm["s6"], 6)), src + " median of study medians, pp")
        iv = lambda v: f" ({g(v[1])} to {g(v[2])})" if G[3] >= 10 else ""  # noqa: E731
        lines.append(f"\\quad {lab} & {G[3]} & {G[4]} & {g(G[0])}{iv(G)} & {g(sm['gain'])} & {g(S6[0])}{iv(S6)} & {g(sm['s6'])} & {r1(E[0])} \\\\")
    assert sum(b[0][4] for b in band.values()) == ref["n"]
    out("tab_rq1_strength.tex", lines)
    top = band["Top"][0]
    assert min(band[t][0][0] for t in ("Low", "Mid", "High")) >= 4.5 and top[0] < MID and top[2] < band["Low"][0][1], \
        "RQ1: 'about 5 to 6 pp below 85% baseline accuracy, below the MID above it; intervals of the extreme bands do not overlap' no longer true"
    assert band["Top"][2][0] > band["Low"][2][0], "RQ1: 'relative error reduction was not smaller in the top band than in the lowest' no longer true"
    sc = summarise([r for r in rows if r.comparison_type == "A" and secondary_gate(r)
                    and "self-consistency" in (r.raw.get("baseline_config") or "").lower()], "sc")
    put("RqSCPctAtMID", f"{100 * sc['n_at_least_mid'] / sc['n']:.0f}", SRC + " (self-consistency comparisons at or above the MID, %)")

    # --- RQ2: accuracy at each agent count
    ag = [r for r in rows if r.comparison_type == "B" and r.ablated_factor == "n_agents" and secondary_gate(r)]
    tier2 = [r for r in ag if bench_family(r) == "pubmedqa"]
    assert {r.study for r in tier2} == {"ST129"}, "RQ2: 'only ST129 used PubMedQA' no longer true"
    put("RqAgentSecondaryRows", len(tier2), SRC + " (agent-number rows on PubMedQA, a secondary-tier benchmark)")
    put("RqAgentPrimaryTierRows", len(ag) - len(tier2), SRC + " (agent-number rows on primary-tier benchmarks)")
    A = defaultdict(lambda: defaultdict(dict)); C = defaultdict(dict)
    for r in ag:
        b = r.raw.get("baseline_arm_id") or ""
        m, v = [x for (s_, sub), x in AGENT_LEVELS.items() if s_ == r.study and sub in b][0]
        cfg = "_".join(b.split("_")[2:]) if r.study == "ST129" else r.raw["backbone_id"]
        for n, acc in ((m, float(r.raw["acc_mas"])), (v, r.acc_baseline)):
            assert abs(A[r.study][cfg].get(n, acc) - acc) < 0.02, (r.study, cfg, n)
            A[r.study][cfg][n] = acc
        if r.R is not None and v == 2:
            C[cfg][m] = r.R
    def path(d):
        ns = sorted(d)
        return ("/".join(map(str, ns)), " / ".join(f"{r1(d[n])}" for n in ns),
                " / ".join(g(d[b_] - d[a_]) for a_, b_ in zip(ns, ns[1:])))
    lines = []
    items = {}
    for r in ag:
        v_ = (r.raw["n_items"] or "").split(" ")[0]
        assert items.setdefault(r.study, v_) == v_, (r.study, v_)
    def add(study, sett, cfgs, cost="NR", n_items=None):
        n, acc, step = path(cfgs)
        lines.append(f"{study} & {sett} & {n_items or items.get(study, '')} & {n} & {acc} & {step} & {cost} \\\\")
    add("ST002", "MedMCQA; GPT-4o", A["ST002"]["gpt-4o"])
    add("ST008", "MedQA; three or four different models", next(iter(A["ST008"].values())))
    names48 = {"claude-3-haiku": "Claude 3 Haiku", "claude-3.5-haiku": "Claude 3.5 Haiku", "claude-sonnet-3": "Claude 3 Sonnet",
               "claude-sonnet-3.5-v2": "Claude 3.5 Sonnet v2", "claude-sonnet-3.7": "Claude 3.7 Sonnet"}
    for i, (c, d) in enumerate(sorted(A["ST048"].items())):
        add("ST048" if not i else "", ("MedQA hard items; " if not i else "\\quad ") + names48[c], d)
    add("ST074", "MedQA; GPT-4.1-mini, initial experts", A["ST074"]["gpt-4.1-mini"])
    for i, c in enumerate(sorted(A["ST129"])):
        rd, sm = c.split("_")
        lab = f"{rd[0]} rounds, {'with' if sm == 'summary' else 'no'} summary"
        add("ST129" if not i else "", ("PubMedQA$^{a}$; GPT-3.5 Turbo, " if not i else "\\quad ") + lab, A["ST129"][c],
            " / ".join(f"{C[c][n]:.2f}" for n in (3, 4)))
    # ST041, Table 7 of the paper (Findings of ACL 2024, p. 607): experts of one specialty, GPT-3.5, 300 sampled
    # items per benchmark. Read from the source table on 2026-12-21; not in the reconciled rows, so it feeds no count of
    # admitted contrasts. Order of the printed columns checked in the PDF: 6, 5 and 4 agents.
    MA = {"MedQA": {4: 55.9, 5: 57.5, 6: 59.2}, "MedMCQA": {4: 57.0, 5: 57.3, 6: 58.1}}
    lines.append(r"\midrule")
    for i, (b_, d_) in enumerate(MA.items()):
        add("ST041$^{d}$" if not i else "", f"{b_}; GPT-3.5, experts of one specialty", d_, n_items="300")
    ma_steps = [d_[y] - d_[x] for d_ in MA.values() for x, y in ((4, 5), (5, 6))]
    put("RqStepMedAgentsMin", sgn(round(min(ma_steps), 6)), "ST041, Table 7 (smallest step gain, pp)")
    put("RqStepMedAgentsMax", sgn(round(max(ma_steps), 6)), "ST041, Table 7 (largest step gain, pp)")
    assert min(ma_steps) > 0 and all(d_[6] - d_[5] >= d_[5] - d_[4] for d_ in MA.values()), "RQ2: ST041 'rose without diminishing'"
    out("tab_rq2_agents.tex", lines)
    one = {s_: abs(st.median(r.delta_acc for r in ag if r.study == s_)) * float(items[s_]) / 100 for s_ in ("ST002", "ST048")}
    assert all(abs(v - 1) < 0.05 for v in one.values()), f"RQ2: 'one question in the two studies where more was better': {one}"
    put("RqAgentItemsMin", min(int(x) for x in items.values()), SRC + " (agent-number rows, fewest items)")
    d = A["ST074"]["gpt-4.1-mini"]
    put("RqStepKamacFirst", sgn(d[3] - d[1]), SRC + " (ST074, 1 to 3 initial experts, pp)")
    put("RqStepKamacSecond", sgn(d[5] - d[3]), SRC + " (ST074, 3 to 5 initial experts, pp; both against the 1-expert row)")
    steps = [(v[3] - v[2], v[4] - v[3]) for v in A["ST129"].values()]
    put("RqStepSomCfg", len(steps), SRC + " (ST129 configurations)")
    put("RqStepSomSmaller", sum(1 for a_, b_ in steps if b_ < a_), SRC + " (ST129 configurations whose second step was below the first)")
    # one preprint-only study outside the analysis (ST069), three counts
    L = defaultdict(dict)
    for r in rows:
        if r.study == "ST069" and r.comparison_type == "B" and r.ablated_factor == "n_agents":
            b = r.raw["baseline_arm_id"]; m_, v_ = map(int, re.search(r"a(\d+)vs(\d+)", b).groups())
            L[(r.eg_id, r.raw["backbone_id"], b.split("_")[-1])][(v_, m_)] = r.delta_acc
    f1, f2 = [v[(6, 10)] for v in L.values()], [v[(10, 15)] for v in L.values()]
    assert all(b_ < a_ and b_ > 0 for a_, b_ in zip(f1, f2)), "RQ2: 'the second step gained less than the first in every setting (ST069)' no longer true"
    for t, v in (("First", f1), ("Second", f2)):
        put(f"RqStepPre{t}Min", sgn(min(v)), SRC + " (ST069, preprint; smallest step gain, pp)"); put(f"RqStepPre{t}Max", sgn(max(v)), SRC + " (ST069, preprint; largest step gain, pp)")
    put("RqStepPreSettings", len(L), SRC + " (ST069 settings: benchmark x model pool x training)")

    # --- RQ4: ablations by component
    mech = [r for r in rows if r.comparison_type == "B" and secondary_gate(r) and r.ablated_factor not in MECH_FACTORS_EXCLUDED]
    name = {"m_debate": "Debate$^{a}$", "m_role": "Role division$^{a}$", "m_verify": "Verification$^{a}$", "ctl_adaptive": "Adaptive routing$^{a}$",
            "m_agg": "Answer aggregation", "m_context": "Context sharing", "m_recruit": "Expert recruitment", "m_hier": "Hierarchy",
            "m_topology": "Topology", "m_confidence": "Confidence weighting", "m_memory": "Memory",
            "m_selfrefine": "Self-refinement", "recruitment_scoring": "Recruitment scoring"}
    assert set(name) == {r.ablated_factor for r in mech}
    lines = []
    for f, lab in name.items():
        by = defaultdict(list)
        for r in mech:
            if r.ablated_factor == f:
                by[r.study].append(r)
        cells = "; ".join(f"{s_} {g(st.median(r.delta_acc for r in v))}" + (f" ({len(v)})" if len(v) > 1 else "") for s_, v in sorted(by.items()))
        Rs = sorted(r.R for v in by.values() for r in v if r.R is not None)
        cost = "NR" if not Rs else (f"{Rs[0]:g}" if Rs[0] == Rs[-1] else f"{Rs[0]:g} to {Rs[-1]:g}") + f" ({len(Rs)} rows)"
        lines.append(f"{lab} & {len(by)} & {sum(map(len, by.values()))} & {cells} & {cost} \\\\")
    lines.append(r"\midrule")
    lines.append(r"Heterogeneous models$^{a}$, early stopping$^{a}$, retrieval & 0 & 0 & No admitted ablation & -- \\")
    assert not any(r.ablated_factor in ("m_hetero", "m_early_stop", "m_rag") for r in mech)
    out("tab_rq4_components.tex", lines)
    coi = [r for r in mech if r.study == "ST022"]
    put("RqMechCoiRows", len(coi), SRC + " (component-ablation rows of ST022, co-authored by a review-team member)")
    p = defaultdict(list)
    for r in mech:
        if r.study != "ST022":
            p[(r.study, r.ablated_factor)].append(r.delta_acc)
    deb = {s_: st.median(r.delta_acc for r in mech if r.study == s_ and r.ablated_factor == "m_debate") for s_ in ("ST022", "ST080")}
    put("RqMechCoiDebate", sgn(deb["ST022"]), SRC + " (debate ablation, ST022, median pp)")
    put("RqMechOtherDebate", sgn(deb["ST080"]), SRC + " (debate ablation, ST080, pp)")
    put("RqMechNoCoiPairs", len(p), SRC + " (study x component contrasts without ST022)")
    put("RqMechNoCoiMedian", sgn(st.median(st.median(v) for v in p.values())), SRC + " (their median, pp)")

    # --- RQ4: component ablations outside the admission rules, by reason and sign (added after review, 2026-12-21)
    skip = MECH_FACTORS_EXCLUDED | {"m_finetuned", "training_objective"}
    nadm = defaultdict(list)
    for r in rows:
        if r.comparison_type == "B" and r.ablated_factor and r.ablated_factor not in skip and r.delta_acc is not None and not secondary_gate(r):
            why = "Preprint only" if not r.peer_reviewed else "Other benchmark" if r.eg_tier != "primary" else "Arms not comparable"
            nadm[(why, r.study, r.ablated_factor)].append(r.delta_acc)
    lab4 = {k: v.replace("$^{a}$", "") for k, v in name.items()} | {"m_hetero": "Heterogeneous models", "m_rag": "Retrieval"}
    med4 = {k: st.median(v) for k, v in nadm.items()}
    put("RqMechOutPairs", len(med4), SRC + " (study-by-component contrasts not admitted)")
    put("RqMechOutStudies", len({k[1] for k in med4}), SRC + " (their studies)")
    put("RqMechOutNeg", sum(v < 0 for v in med4.values()), SRC + " (of them, negative median)")
    put("RqMechOutZero", sum(v == 0 for v in med4.values()), SRC + " (of them, zero median)")
    lines = []
    for why in ("Other benchmark", "Arms not comparable", "Preprint only"):
        for i, (k, v) in enumerate(sorted((k, v) for k, v in nadm.items() if k[0] == why)):
            rng_ = f"{g(min(v))} to {g(max(v))}" if len(v) > 1 else "--"
            lines.append(f"{why if not i else ''} & {k[1]} & {lab4[k[2]]} & {len(v)} & {g(med4[k])} & {rng_} \\\\")
    (HERE / "tables" / "si_excluded_ablations.tex").write_text("\n".join(["% GENERATED by emit_rq_numbers.py -- do not edit by hand."] + lines) + "\n", encoding="utf-8")

    # --- guards for sentences of the outline revision that carry no macro
    extra = (HERE / "numbers_extra.tex").read_text(encoding="utf-8")
    val = lambda k: re.search(r"\\newcommand\{\\%s\}\{([^}\\]*)" % k, extra).group(1)  # noqa: E731
    assert val("RobPrimaryLow") == "0", "Results: 'no primary study was at low overall risk of bias' no longer true"
    assert all(abs(c[3] - 1.5) < 0.05 and abs(c[4] - 2) < 0.05 for c in C.values()), \
        "RQ2: 'three agents cost 1.5 times and four about twice as much' no longer true"
    m = lambda k: float(macros[k].replace(r"\ensuremath{-}", "-"))  # noqa: E731
    assert max(m("RqIrtScEasy"), m("RqIrtScMedium"), m("RqIrtScHard")) < 0 and m("RqIrtZsMedium") > max(m("RqIrtZsHard"), m("RqIrtZsEasy")), \
        "RQ3: 'no gain over self-consistency at any level; largest zero-shot gain on medium items' no longer true"
    assert m("RqStepKamacFirst") < 0 and m("RqStepKamacSecond") < 0, "RQ2: 'the marginal gain was negative (ST074)' no longer true"


def compute_conditions() -> None:
    """2026-12-21, exploratory and post hoc: gains by condition and design feature, against the matched baseline and the
    strongest single agent; whether weaker models gained more within a study. Feeds no primary estimate.
    Writes tables/si_conditions.tex (every split examined) and tables/si_weaker_models.tex."""
    from lib.estimators import cluster_bootstrap
    rows, _ = load_reconciled()
    prim = [r for r in rows if S.primary_spec(r)]
    sets = defaultdict(list)
    for r in prim:
        t = (r.tie_group_id or "").strip()
        sets[(r.study, t) if t.upper() not in {"NA", "NR", ""} else (r.study, id(r))].append(r)
    comp = [{"study": k[0], "r": v[0], "sys": r_sys(v[0]), "base": st.median(r.acc_baseline for r in v),
             "gain": st.median(r.delta_acc for r in v),
             "s6": st.median(float(r.raw["acc_mas"]) - r.acc_strongest for r in v),
             "R": next((r.R for r in v if r.R is not None), None)} for k, v in sets.items()]
    src = SRC + " (exploratory comparison of conditions, tie sets at their medians)"
    shared = {"ST104", "ST115"}
    g = lambda x: sgn(round(x, 6)).replace(r"\ensuremath{-}", "-").replace("-", r"\ensuremath{-}")  # noqa: E731
    med = lambda cs, f: st.median(c[f] for c in cs)  # noqa: E731
    K = lambda cs: len({c["study"] for c in cs})  # noqa: E731

    def ci(cs, f):
        by = defaultdict(list)
        for c in cs:
            by[c["study"]].append(c[f])
        return cluster_bootstrap(by)
    rerun = [c for c in comp if c["r"].raw["arm_class"] == "mas_comparator_run"]
    own = [c for c in comp if c["r"].raw["arm_class"] == "mas_proposed"]
    assert len(rerun) + len(own) == len(comp)
    # Values added after review (2026-12-21): study-level medians, the paired contrast, independent benchmarking
    # studies apart from studies that re-ran rivals of their own system, and leave-one-study-out results.
    def smeds(cs, f):
        by = defaultdict(list)
        for c in cs:
            by[c["study"]].append(c[f])
        return {s_: st.median(v) for s_, v in by.items()}
    def slevel(cs, f="s6"):
        d_ = smeds(cs, f); lo_, hi_ = cluster_bootstrap({k_: [v_] for k_, v_ in d_.items()})
        return st.median(d_.values()), lo_, hi_
    BENCH = {"ST063", "ST065", "ST129"}  # benchmarking studies: they propose no system of their own
    assert not BENCH & {c["study"] for c in own}
    for tag, cs in (("RerunBench", [c for c in rerun if c["study"] in BENCH]), ("RerunRival", [c for c in rerun if c["study"] not in BENCH])):
        put(f"RqCond{tag}K", K(cs), src); put(f"RqCond{tag}N", len(cs), src)
        put(f"RqCond{tag}Median", sgn(round(med(cs, "s6"), 6)), src + " pp over the strongest single agent")
    o_, r__ = smeds(own, "s6"), smeds(rerun, "s6")
    diff = {s_: o_[s_] - r__[s_] for s_ in o_.keys() & r__.keys()}
    lo, hi = cluster_bootstrap({k_: [diff[k_]] for k_ in sorted(diff)})
    put("RqCondPairK", len(diff), src + " (studies with their own and a re-run system)")
    put("RqCondPairPos", sum(v > 0 for v in diff.values()), src + " (of them, own system ahead)")
    put("RqCondPairMedian", sgn(round(st.median(diff.values()), 6)), src + " (own minus re-run, median of within-study differences, pp)")
    put("RqCondPairCIlo", sgn(lo), src); put("RqCondPairCIhi", sgn(hi), src)
    assert lo > 0
    loo = {s_: med([c for c in comp if c["study"] != s_], "s6") for s_ in {c["study"] for c in comp}}
    put("RqSixLooMin", sgn(round(min(loo.values()), 6)), src + " (S6 median leaving one study out, smallest)")
    put("RqSixLooMax", sgn(round(max(loo.values()), 6)), src + " (S6 median leaving one study out, largest)")
    noh = [c for c in comp if c["study"] != "ST065"]
    lo, hi = ci(noh, "s6")
    put("RqSixNoHardMedian", sgn(round(med(noh, "s6"), 6)), src + " (S6 without ST065, whose items were selected on model failure)")
    put("RqSixNoHardCIlo", sgn(lo), src); put("RqSixNoHardCIhi", sgn(hi), src)
    put("RqHardSelN", len(comp) - len(noh), src + " (comparisons of ST065)")
    lo, hi = ci(noh, "gain")
    put("RqMainNoHardMedian", sgn(round(med(noh, "gain"), 6)), src + " (matched baseline, without ST065)")
    put("RqMainNoHardCIlo", sgn(lo), src); put("RqMainNoHardCIhi", sgn(hi), src)
    mainm = smeds(comp, "gain").values()  # actual P value of the pre-specified test (npj: not merely "P < 0.05")
    p_main = sign_test_two_sided(sum(v > 0 for v in mainm), sum(v < 0 for v in mainm))
    assert 0.00005 < p_main < 0.001, p_main
    put("RqMainSignP", f"{p_main:.4f}", src + " (exact two-sided sign test, pre-specified; study medians, matched baseline)")
    sixm = smeds(comp, "s6").values()
    put("RqSixPos", sum(v > 0 for v in sixm), src + " (study medians above zero, strongest single agent)")
    put("RqSixNeg", sum(v < 0 for v in sixm), src + " (study medians below zero)")
    put("RqSixSignP", f"{sign_test_two_sided(sum(v > 0 for v in sixm), sum(v < 0 for v in sixm)):.2f}", src + " (exact two-sided sign test, post hoc)")
    same = [c for c in comp if abs(c["gain"] - c["s6"]) < 1e-9]
    put("RqSixSameN", len(same), src + " (comparisons without a stronger single agent than the matched baseline)")
    plain = [c for c in same if (c["r"].raw["baseline_config"] or "").strip().lower() == "zero-shot-direct"]
    put("RqSixPlainN", len(plain), src + " (of them, matched baseline a direct zero-shot prompt)")
    vote = [c for c in comp if (c["r"].raw["baseline_config"] or "").lower().startswith("multi-model-vote")]
    nov = [c for c in comp if c not in vote]; lo, hi = ci(nov, "gain")
    put("RqVoteN", len(vote), src + " (comparisons whose matched baseline combines several models without interaction)")
    put("RqVoteK", K(vote), src); put("RqNoVoteMedian", sgn(round(med(nov, "gain"), 6)), src + " (matched baseline, without them)")
    put("RqNoVoteCIlo", sgn(lo), src); put("RqNoVoteCIhi", sgn(hi), src)
    # certainty of the S6 result under the thresholds of the matched-baseline rating (post hoc)
    v_ = sorted(c["s6"] for c in comp); q_ = st.quantiles(v_, n=4, method="inclusive"); lo, hi = ci(comp, "s6")
    put("RqSixIqr", f"{r1(q_[2] - q_[0])}", src + " (interquartile range of S6, pp)")
    import grade  # analysis/grade.py: the same rules as for the matched baseline
    six_sum = {"k": K(comp), "studies_negative": sum(v < 0 for v in sixm), "q1": q_[0], "q3": q_[2], "ci_lo": lo, "ci_hi": hi}
    d_inc, d_imp = grade.dim_inconsistency(six_sum)["down"], grade.dim_imprecision(six_sum)["down"]
    put("RqSixNegPct", f"{100 * six_sum['studies_negative'] / six_sum['k']:.0f}", src + " (studies with a negative median, %)")
    put("RqSixGradeInc", d_inc, "analysis/grade.py applied to S6 (levels down, inconsistency)")
    put("RqSixGradeImp", d_imp, "analysis/grade.py applied to S6 (levels down, imprecision)")
    assert d_inc == 1 and d_imp == 1 and lo < 0 < hi, f"certainty of S6: 'one level each for inconsistency and imprecision' no longer true ({d_inc}, {d_imp})"
    # S6 with preprint-only studies admitted
    p8 = defaultdict(list)
    for r in rows:
        if S.primary_spec_ignoring_pubstatus(r) and r.acc_strongest is not None:
            t = (r.tie_group_id or "").strip()
            p8[(r.study, t) if t.upper() not in {"NA", "NR", ""} else (r.study, id(r))].append(float(r.raw["acc_mas"]) - r.acc_strongest)
    c8 = [{"study": k_[0], "s6": st.median(v)} for k_, v in p8.items()]; lo, hi = ci(c8, "s6")
    put("RqPreSixK", K(c8), src + " (S6 with preprint-only studies)"); put("RqPreSixN", len(c8), src)
    put("RqPreSixStudyMedian", sgn(round(st.median(smeds(c8, "s6").values()), 6)), src)
    put("RqPreSixPctAtMID", f"{100 * sum(c['s6'] >= MID for c in c8) / len(c8):.0f}", src)
    m8 = defaultdict(list)
    for r in rows:
        if S.primary_spec_ignoring_pubstatus(r) and r.delta_acc is not None:
            t = (r.tie_group_id or "").strip()
            m8[(r.study, t) if t.upper() not in {"NA", "NR", ""} else (r.study, id(r))].append(r.delta_acc)
    v8 = [st.median(v) for v in m8.values()]
    put("RqPreMainPctAtMID", f"{100 * sum(x >= MID for x in v8) / len(v8):.0f}", src + " (S8, share at or above the MID)")
    put("RqPreMainN", len(v8), src + " (S8 comparisons, to check against the main pipeline)")
    put("RqPreSixMedian", sgn(round(med(c8, "s6"), 6)), src); put("RqPreSixCIlo", sgn(lo), src); put("RqPreSixCIhi", sgn(hi), src)
    for tag, cs in (("Own", own), ("Rerun", rerun)):
        v3 = slevel(cs)
        put(f"RqCond{tag}StudyMedian", sgn(round(v3[0], 6)), src + " median of study medians"); put(f"RqCond{tag}StudyCIlo", sgn(v3[1]), src); put(f"RqCond{tag}StudyCIhi", sgn(v3[2]), src)
        for t2, c2 in (("", cs), ("Drop", [c for c in cs if c["study"] not in shared])):
            lo, hi = ci(c2, "s6")
            put(f"RqCond{tag}{t2}K", K(c2), src); put(f"RqCond{tag}{t2}N", len(c2), src)
            put(f"RqCond{tag}{t2}Median", sgn(round(med(c2, "s6"), 6)), src + " pp over the strongest single agent")
            put(f"RqCond{tag}{t2}CIlo", sgn(lo), src); put(f"RqCond{tag}{t2}CIhi", sgn(hi), src)
    m = lambda k: float(macros[k].replace(r"\ensuremath{-}", "-"))  # noqa: E731
    assert m("RqCondOwnCIlo") > 0 and m("RqCondRerunCIlo") < 0 < m("RqCondRerunCIhi"), \
        "'own systems beat the strongest single agent; re-run systems did not clearly do so' no longer true"

    # --- every split examined
    flag = lambda f: (lambda c: {"TRUE": "Yes", "FALSE": "No"}.get((c["r"].raw.get(f) or "").strip().upper()))  # noqa: E731
    code = lambda f, d: (lambda c: d.get((c["r"].raw.get(f) or "").strip()))  # noqa: E731
    def reasoning(c):
        v = (c["r"].raw.get("is_reasoning_model") or "").strip().upper()
        return "Yes" if v == "TRUE" else "No" if v == "FALSE" else None
    splits = [
        ("Who ran the system", lambda c: {"mas_proposed": "Its authors", "mas_comparator_run": "Others, as a competitor"}[c["r"].raw["arm_class"]]),
        ("Accuracy of the matched baseline", lambda c: "Below 70\\%" if c["base"] < 70 else "70 to below 85\\%" if c["base"] < 85 else "85\\% or above"),
        ("Number of agents", code("agent_bin", {"A1": "2", "A2": "3 or 4", "A3": "5 to 7", "A4": "8 or more", "A5": "Chosen per question"})),
        ("Different models combined", flag("m_hetero")), ("Debate", flag("m_debate")), ("Parallel generation", flag("m_parallel")),
        ("Hierarchy", flag("m_hier")), ("Verification", flag("m_verify")), ("Role division", flag("m_role")),
        ("Expert recruitment", flag("m_recruit")), ("Confidence weighting", flag("m_confidence")),
        ("Self-refinement", flag("m_selfrefine")), ("Retrieval", flag("m_rag")), ("Memory", flag("m_memory")),
        ("Early stopping", flag("m_early_stop")), ("Adaptive routing", flag("ctl_adaptive")),
        ("Topology", code("m_topology", {"chain": "Chain", "star": "Star", "full": "Fully connected", "tree": "Tree", "dynamic": "Dynamic"})),
        ("Context passed between agents", code("m_context", {"full": "Full", "summary": "Summary", "answer_only": "Answer only"})),
        ("Aggregation of answers", code("m_agg", {"vote": "Vote", "consensus": "Consensus", "judge": "Judge", "synthesis": "Synthesis", "rank": "Ranking"})),
        ("Reasoning model", reasoning), ("Medical fine-tuning", flag("medical_ft")),
        ("Size of the model", code("scale_band", {"S1": "Band S1 (smallest)", "S2": "Band S2", "S3": "Band S3", "S4": "Band S4", "S5": "Band S5", "S6": "Closed, undisclosed or mixed"})),
        ("Cost ratio to the baseline", lambda c: None if c["R"] is None else "Up to 1.6" if c["R"] <= 1.6 else "Above 1.6"),
        ("Benchmark", lambda c: {"medqa": "MedQA", "medmcqa": "MedMCQA"}.get(bench_family(c["r"]), "MMLU, medical subsets")),
    ]
    LAST = {"Below 70\\%": -1, "85\\% or above": 1, "Above 1.6": 1, "8 or more": 1, "Chosen per question": 2,
            "Closed, undisclosed or mixed": 1}
    lines, cells, res = [], 0, {}
    for lab, f in splits:
        by = defaultdict(list)
        for c in comp:
            by[f(c)].append(c)
        lines.append(f"\\multicolumn{{7}}{{@{{}}l}}{{\\textbf{{{lab}}}}} \\\\")
        for lev in sorted((x for x in by if x), key=lambda x: (LAST.get(x, 0), x)) + ([None] if None in by else []):
            cs = by[lev]; res[(lab, lev)] = cs
            cells += lev is not None
            iv = f" ({g(ci(cs, 's6')[0])} to {g(ci(cs, 's6')[1])})" if K(cs) >= 10 else ""
            d_ = [c for c in cs if c["study"] not in shared]; o_ = [c for c in cs if c["r"].raw["arm_class"] == "mas_comparator_run"]
            lines.append(f"\\quad {lev or 'Not reported or unclear'} & {K(cs)} / {len(cs)} & {g(med(cs, 'gain'))} & {g(med(cs, 's6'))}{iv} & {g(st.median(smeds(cs, 's6').values()))} & "
                         f"{g(med(d_, 's6')) if d_ else '--'} & {g(med(o_, 's6')) + f' ({K(o_)})' if o_ else '--'} \\\\")
    put("RqCondSplits", len(splits), src + " (conditions and design features examined)")
    put("RqCondCells", cells, src + " (groups examined)")
    for tag, key in (("Hetero", ("Different models combined", "Yes")), ("OneModel", ("Different models combined", "No")),
                     ("AgentsFew", ("Number of agents", "3 or 4")), ("AgentsMore", ("Number of agents", "5 to 7"))):
        cs = res[key]
        put(f"RqCond{tag}K", K(cs), src); put(f"RqCond{tag}Median", sgn(round(med(cs, "s6"), 6)), src + " pp over the strongest single agent")
    weak = res[("Accuracy of the matched baseline", "Below 70\\%")]
    strong = res[("Accuracy of the matched baseline", "85\\% or above")]
    wd = [c for c in weak if c["study"] not in shared]
    mid = res[("Accuracy of the matched baseline", "70 to below 85\\%")]; lo, hi = ci(mid, "s6")
    midr = [c for c in mid if c["r"].raw["arm_class"] == "mas_comparator_run"]
    put("RqCondMidK", K(mid), src); put("RqCondMidMedian", sgn(round(med(mid, "s6"), 6)), src + " pp over the strongest single agent, baseline 70 to below 85%")
    put("RqCondMidCIlo", sgn(lo), src); put("RqCondMidCIhi", sgn(hi), src)
    put("RqCondMidRerunK", K(midr), src); put("RqCondMidRerunMedian", sgn(round(med(midr, "s6"), 6)), src + " same, systems re-run by others")
    fewr = [c for c in res[("Number of agents", "3 or 4")] if c["r"].raw["arm_class"] == "mas_comparator_run"]
    put("RqCondAgentsFewRerunK", K(fewr), src); put("RqCondAgentsFewRerunMedian", sgn(round(med(fewr, "s6"), 6)), src + " same, systems re-run by others")
    # A-014 moved the lower limit from +0.1 to 0.0; the Results and Table 10 say that the interval reaches zero.
    assert round(lo, 1) == 0 and med(mid, "s6") > 0, "design by condition: 'an interval that reaches zero' no longer true"
    assert med(fewr, "s6") > 0, "design by condition: small teams no longer favorable"
    put("RqCondStrongK", K(strong), src + " (studies, baseline 85% or above)")
    combo = []
    for b_ in ("Below 70\\%", "70 to below 85\\%", "85\\% or above"):
        for n_ in ("2", "3 or 4", "5 to 7"):
            ids = {id(c) for c in res[("Number of agents", n_)]}
            cs = [c for c in res[("Accuracy of the matched baseline", b_)] if id(c) in ids]
            if not cs:
                combo.append(f"{b_} & {n_} & 0 / 0 & -- & -- & -- & -- \\\\"); continue
            iv = f" ({g(ci(cs, 's6')[0])} to {g(ci(cs, 's6')[1])})" if K(cs) >= 10 else ""
            d_ = [c for c in cs if c["study"] not in shared]; o_ = [c for c in cs if c["r"].raw["arm_class"] == "mas_comparator_run"]
            combo.append(f"{b_} & {n_} & {K(cs)} / {len(cs)} & {g(med(cs, 's6'))}{iv} & {g(st.median(smeds(cs, 's6').values()))} & "
                         f"{g(med(d_, 's6')) if d_ else '--'} & {g(med(o_, 's6')) + f' ({K(o_)})' if o_ else '--'} \\\\")
    assert len(combo) == 9, "Methods/Table 10: 'nine combinations'"
    few_ = {id(c) for c in res[("Number of agents", "3 or 4")]}
    mf = [c for c in mid if id(c) in few_]; mfr = [c for c in mf if c["r"].raw["arm_class"] == "mas_comparator_run"]
    s_ = " pp over the strongest single agent, baseline 70 to below 85% and three or four agents"
    lo, hi = ci(mf, "s6"); v_ = smeds(mf, "s6").values()
    put("RqCondMidFewK", K(mf), src + s_); put("RqCondMidFewMedian", sgn(round(med(mf, "s6"), 6)), src + s_)
    put("RqCondMidFewCIlo", sgn(lo), src + s_); put("RqCondMidFewCIhi", sgn(hi), src + s_)
    put("RqCondMidFewPos", sum(x > 0 for x in v_), src + s_ + ", studies with a positive median")
    put("RqCondMidFewRerunK", K(mfr), src + s_); put("RqCondMidFewRerunMedian", sgn(round(med(mfr, "s6"), 6)), src + s_ + ", re-run by others")
    assert lo > 0 and min(v_) >= 0, "Abstract/2.10: 'teams of three or four agents suited moderately accurate models' no longer true"
    put("RqCondWeakMedian", sgn(round(med(weak, "s6"), 6)), src + " pp over the strongest single agent, baseline below 70%")
    put("RqCondWeakDropMedian", sgn(round(med(wd, "s6"), 6)), src + " same, without ST104 and ST115")
    lo, hi = ci(wd, "s6"); put("RqCondWeakDropCIlo", sgn(lo), src); put("RqCondWeakDropCIhi", sgn(hi), src)
    put("RqCondWeakStudyMedian", sgn(round(st.median(smeds(weak, "s6").values()), 6)), src + " same, median of study medians")
    wh = [c for c in wd if c["study"] != "ST065"]
    put("RqCondWeakDropHardMedian", sgn(round(med(wh, "s6"), 6)), src + " same, without ST104, ST115 and ST065")
    for tag, key in (("DebateYes", ("Debate", "Yes")), ("DebateNo", ("Debate", "No")), ("AdaptYes", ("Adaptive routing", "Yes")),
                     ("AdaptNo", ("Adaptive routing", "No"))):
        cs = res[key]; rr = [c for c in cs if c["r"].raw["arm_class"] == "mas_comparator_run"]
        put(f"RqCond{tag}K", K(cs), src); put(f"RqCond{tag}Median", sgn(round(med(cs, "s6"), 6)), src + " pp over the strongest single agent")
        put(f"RqCond{tag}RerunMedian", sgn(round(med(rr, "s6"), 6)), src + " same, systems re-run by others"); put(f"RqCond{tag}RerunK", K(rr), src)
    for tag, lev in (("Hetero", "Yes"), ("OneModel", "No")):
        cs = [c for c in res[("Different models combined", lev)] if c["r"].raw["arm_class"] == "mas_proposed"]
        put(f"RqCond{tag}OwnMedian", sgn(round(med(cs, "s6"), 6)), src + " same, systems run by their authors"); put(f"RqCond{tag}OwnK", K(cs), src)
    put("RqCondStrongMedian", sgn(round(med(strong, "s6"), 6)), src + " pp over the strongest single agent, baseline 85% or above")
    r_ = [c for c in res[("Different models combined", "Yes")] if c["r"].raw["arm_class"] == "mas_comparator_run"]
    put("RqCondHeteroRerunMedian", sgn(round(med(r_, "s6"), 6)), src); put("RqCondHeteroRerunK", K(r_), src)
    head = "% GENERATED by emit_rq_numbers.py -- do not edit by hand."
    write = lambda n, ls: (HERE / "tables" / n).write_text("\n".join([head] + ls) + "\n", encoding="utf-8")  # noqa: E731
    write("si_conditions.tex", lines)
    write("si_combinations.tex", combo)

    # --- within a study: did the model with the weaker baseline gain more over the strongest single agent?
    ser = defaultdict(list)
    for c in comp:
        ser[(c["study"], c["sys"], c["r"].eg_id)].append(c)
    out_ = defaultdict(list)
    for (s_, sy, eg), cs in ser.items():
        # A system built from several models has no single "weaker model": its baselines differ by team, not by model
        # (ST005, ST087, one system of ST115; restriction added after review, 2026-12-21).
        if any((c["r"].raw["m_hetero"] or "").strip().upper() == "TRUE" for c in cs):
            continue
        a, b = min(cs, key=lambda c: c["base"]), max(cs, key=lambda c: c["base"])
        if b["base"] - a["base"] >= 3:
            d_ = round(a["s6"] - b["s6"], 6)
            out_[s_].append((sy, a, b, d_ > 0, d_ < 0))
    lines, verdict = [], {}
    for s_, v in sorted(out_.items()):
        w = sum(x[3] for x in v)
        verdict[s_] = "weaker" if w == len(v) else "stronger" if all(x[4] for x in v) else "mixed"
        a = st.median(x[1]["base"] for x in v), st.median(x[2]["base"] for x in v), st.median(x[1]["s6"] for x in v), st.median(x[2]["s6"] for x in v)
        lines.append(f"{s_} & {len(v)} & {w} & {r1(a[0])} & {g(a[2])} & {r1(a[1])} & {g(a[3])} & "
                     f"{ {'weaker': 'Weaker', 'stronger': 'Stronger', 'mixed': 'Mixed'}[verdict[s_]] } \\\\")
    write("si_weaker_models.tex", lines)
    cnt = Counter(verdict.values()); dropped = Counter(x for s_, x in verdict.items() if s_ not in shared)
    put("RqWeakK", len(verdict), src + " (studies with one system on one benchmark and baselines at least 3 pp apart)")
    put("RqWeakYes", cnt["weaker"], src); put("RqWeakNo", cnt["stronger"], src); put("RqWeakMixed", cnt["mixed"], src)
    put("RqWeakDropK", sum(dropped.values()), src + " without ST104 and ST115"); put("RqWeakDropYes", dropped["weaker"], src + " without ST104 and ST115")
    put("RqWeakSingle", sum(len(v) == 1 for v in out_.values()), src + " (studies with one series only)")
    put("RqWeakSignP", f"{sign_test_two_sided(cnt['weaker'], cnt['stronger']):.2f}", src + " (exact two-sided sign test, mixed studies left out)")

    # --- guards for the design table: adaptive against fixed collaboration in ST057 on MedQA
    arms = defaultdict(set); ratio = defaultdict(set)
    for c in comp:
        if c["study"] == "ST057" and bench_family(c["r"]) == "medqa":
            arms[(c["r"].eg_id, c["r"].raw["baseline_arm_id"].split("~")[0], model_name(c["r"]))].add((c["sys"], round(c["s6"], 2)))
            ratio[c["sys"]].add(c["R"])
    pairs = [dict(v) for v in arms.values() if len(v) == 2]
    assert len(pairs) == 4 and all(p["mdagents"] > p["medagents"] for p in pairs), "ST057: adaptive ahead of fixed on all four models"
    assert all(len(v) == 1 for v in ratio.values())
    # Calls per question printed in the report (section 4.4): 5-shot CoT-SC 6.0, MDAgents 9.3, MedAgents with five agents 20.3
    calls = {"RqSoloCalls": 6.0, "RqAdaptiveCalls": 9.3, "RqFixedCalls": 20.3}
    assert calls["RqAdaptiveCalls"] < 0.5 * calls["RqFixedCalls"], "abstract: under half the cost (ST057)"
    assert abs(9.3 / 6.0 - next(iter(ratio["mdagents"]))) < 0.01 and abs(20.3 / 6.0 - next(iter(ratio["medagents"]))) < 0.01
    for k_, v_ in calls.items():
        put(k_, f"{v_:.1f}", "ST057, section 4.4 of the report (calls per question)")
    put("RqAdaptiveRatio", f"{next(iter(ratio['mdagents'])):.2f}", src + " (ST057, adaptive system, calls)")
    put("RqFixedRatio", f"{next(iter(ratio['medagents'])):.2f}", src + " (ST057, fixed five-agent system, calls)")


def compute_corpus() -> None:
    """Description of every included study with extraction tables (added after review, 2026-12-21): risk of bias and
    benchmark, and how full-text disagreements of the main search ended. Feeds no estimate. Benchmarks come from the
    reconciled table where there is one and otherwise from the table of the first extraction agent."""
    def rd_(path):
        with (ROOT / path).open(newline="", encoding="utf-8-sig") as fh:
            return list(csv.DictReader(fh))
    ids = {r["study_id"] for r in rd_("analysis/outputs/exclusion_decomposition.csv")}
    rob = {r["study_id"]: r["overall"].strip() for b in ("01", "02", "03") for r in rd_(f"protocol/rob_final_batch{b}.csv")}
    assert set(rob) == ids, "every extracted study has a risk-of-bias rating"
    c = Counter(rob.values())
    src = "protocol/rob_final_batch01-03.csv (every included study with extraction tables)"
    put("RqAllRobHigh", c["high"], src); put("RqAllRobSome", c["some concerns"], src); put("RqAllRobLow", c["low"], src)
    cov = {r["studies"]: float(r["coverage_pct"]) for r in rd_("analysis/outputs/bootstrap_coverage.csv")}
    put("RqCoverFive", f"{cov['5']:.0f}", "analysis/outputs/bootstrap_coverage.csv (coverage of the 95% interval, 5 studies, %)")
    put("RqCoverTen", f"{cov['10']:.0f}", "analysis/outputs/bootstrap_coverage.csv (10 studies, %)")
    fam = study_benchmarks()
    src = "extraction/v2/reconciled, else extraction/v2/EA (benchmark families by study)"
    for tag, lab in (("MedQA", "MedQA"), ("PubMedQA", "PubMedQA"), ("MedMCQA", "MedMCQA"), ("MMLU", "MMLU-med")):
        put(f"RqAll{tag}", sum(lab in fam[s_] for s_ in ids), src)
    dis = [r for r in rd_("screening/S3/S3_final.csv") if "defaulted to exclude" in r["settled_by"]]
    assert all(r["include"] == "False" for r in dis)
    merged = int(re.search(r"DisagreementsSThree\}\{(\d+)", (HERE / "numbers_extra.tex").read_text(encoding="utf-8")).group(1))
    put("RqDisagreeSettled", merged - len(dis), "screening/S3/S3_final.csv (full-text disagreements settled by the written rules)")
    g_ = Counter(r["binding_gate"] for r in rd_("analysis/outputs/exclusion_decomposition.csv") if r["status"] != "in_primary_analysis")
    put("RqGateOther", sum(v for k, v in g_.items() if "preprint" not in k and k != "eg_tier not primary"),
        "analysis/outputs/exclusion_decomposition.csv (extracted studies outside the primary analysis for other reasons)")
    put("RqDisagreeDefaulted", len(dis), "screening/S3/S3_final.csv (full-text disagreements excluded by default, awaiting the review lead)")


def study_benchmarks() -> dict:
    """study -> set of benchmark labels, for the overview of all included studies."""
    out = defaultdict(set)
    done = {p.stem for p in (ROOT / "extraction/v2/reconciled").glob("ST*.csv")}
    files = [*(ROOT / "extraction/v2/reconciled").glob("ST*.csv"), *(ROOT / "extraction/v2/EA").glob("*.csv")]
    for p in files:
        with p.open(newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                if p.stem not in done and r["study_id"] in done:
                    continue
                f = r["eg_id"].split("|")[0].strip().lower()
                gen = f in {"mmlu", "mmlu_general", "mmlu_pro_general"} or f.startswith(("mmlupro", "mmlu_pro_"))
                out[r["study_id"]].add({"medqa": "MedQA", "medmcqa": "MedMCQA", "pubmedqa": "PubMedQA"}.get(f)
                                       or ("MMLU-med" if f.startswith("mmlu") and not gen else "other"))
    return out


def r_sys(r) -> str:
    """System name: second part of the condition identifier."""
    return r.raw["cond_id"].split("~")[1]


def main() -> None:
    compute()
    compute_rq3_rq4_sources()
    compute_outline_tables()
    compute_conditions()
    compute_corpus()
    check_design(macros)
    lines = ["% GENERATED by emit_rq_numbers.py -- do not edit by hand. Sources: numbers_rq_manifest.json."]
    for k in sorted(macros):
        lines.append(f"\\newcommand{{\\{k}}}{{{macros[k]}\\xspace}}")
    (HERE / "numbers_rq.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "numbers_rq_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"{len(macros)} RQ macros -> numbers_rq.tex")


if __name__ == "__main__":
    main()
