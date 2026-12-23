#!/usr/bin/env python3
"""Derived numbers that the manuscripts quote but emit_manuscript_numbers.py does not emit.

Run after emit_manuscript_numbers.py (it reads numbers.tex and numbers_extra.tex from this folder):

    python3 paper/npj-Digital-Medicine/emit_derived_numbers.py

Writes numbers_derived.tex (macros \\Dv...) and numbers_derived_manifest.json (source of each value).
Both drafts use these files: the npj draft directly, the IEEE TAI draft through its shared/ copy.
The asserts at the end of compute() guard statements in the text that compare macro values; the build
stops if new data make one of them false. Comparisons are made on the printed (one-decimal) values, so that a
tie created by rounding is caught; where the round-1 plan asks for a report rather than a stop, the
check prints a WARNING line instead (see warn()). The macro parser accepts "+4.8", "\\ensuremath{-}1.0"
and "8{,}654". (Moved from paper/ieee-tai/build_tai.py on 2026-12-16, where
the same macros were named \\Tai....)
"""
from __future__ import annotations

import csv
import json
import re
import statistics
import subprocess
from decimal import ROUND_HALF_UP, Decimal
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

sys.path.insert(0, str(ROOT / "analysis"))
from lib.dataset import load_reconciled, load_rows  # noqa: E402
from lib import selection as S  # noqa: E402

macros: dict[str, str] = {}
manifest: dict[str, str] = {}
warnings: list[str] = []


def warn(message: str) -> None:
    """A comparison that the data no longer support exactly, reported instead of stopping the build."""
    warnings.append(message)


def put(name: str, value, source: str) -> None:
    if not re.fullmatch(r"[A-Za-z]+", name):
        raise ValueError(f"bad macro name {name}")
    v = str(value)
    if v.startswith("-"):
        v = r"\ensuremath{-}" + v[1:]
    if re.fullmatch(r"\d{4,}", v):           # counts of 1,000 or more: thousands separator, as elsewhere
        v = f"{int(v):,}".replace(",", "{,}")
    macros[name] = v
    manifest[name] = source


def fmt(x: float) -> str:
    """Ratios (cost ratio R and the like): two decimals."""
    return f"{x:.2f}"


def r1(x: float) -> Decimal:
    """Percentage points rounded half-up to one decimal, as emit_manuscript_numbers.pp() rounds them."""
    return Decimal(repr(round(float(x), 10))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def ppu(x: float) -> str:
    """Unsigned percentage points, one decimal."""
    return f"{r1(x):.1f}"


def sgn(x: float) -> str:
    """Signed percentage points, one decimal, as the shared macros print gains ("+4.7", "-1.0", "0.0")."""
    d = r1(x)
    return "0.0" if d == 0 else f"{d:+.1f}"


PRE_D042 = "2029bd9"  # last commit before decision D-042 changed the S6 comparator values (hash after the
                      # 2026-12-16 history rewrite that removed full texts; was a26bcb8)


def compute() -> None:
    rec, _ = load_reconciled()
    rec_studies = {r.study for r in rec}
    prim_rows = [r for r in rec if S.primary_spec(r)]
    prim = {r.study for r in prim_rows}
    src_rec = "extraction/v2/reconciled via lib.dataset.load_reconciled"

    # --- cost ratio: study-level medians within each unit (R is never pooled across units) ---
    by_unit: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    derived_studies = set()
    for r in prim_rows:
        if r.R is None:
            continue
        by_unit[r.raw.get("cost_metric_used") or ""][r.study].append(r.R)
        if "derived" in (r.raw.get("cost_source") or "").lower():
            derived_studies.add(r.study)
    for unit, tag in (("calls", "Calls"), ("tokens", "Tokens"), ("usd", "Usd")):
        meds = sorted(statistics.median(v) for v in by_unit[unit].values())
        if not meds:
            continue
        put(f"DvR{tag}StudyMin", fmt(meds[0]), src_rec + f" + primary_spec (study medians of R, {unit})")
        put(f"DvR{tag}StudyMax", fmt(meds[-1]), src_rec + f" + primary_spec (study medians of R, {unit})")
        put(f"DvR{tag}StudyMedian", fmt(statistics.median(meds)), src_rec + f" (median of study medians, {unit})")
    other = sorted(statistics.median(v) for u in ("tokens", "usd") for v in by_unit[u].values())
    put("DvROtherStudyMin", fmt(other[0]), src_rec + " (study medians of R, tokens or US$)")
    put("DvROtherStudyMax", fmt(other[-1]), src_rec + " (study medians of R, tokens or US$)")
    put("DvROtherStudies", len(other), src_rec + " (studies with R in tokens or US$)")
    put("DvRDerivedStudies", len(derived_studies), src_rec + " (studies with R derived from the architecture)")
    put("DvRDerivedStudyMedian", fmt(statistics.median(
        x for s in derived_studies for u in by_unit for x in by_unit[u].get(s, []))),
        src_rec + " (median R of the study whose R was derived)")

    # --- coverage of reconciliation and the unreconciled part of S8 and S9 ---
    arm_primary, s8_unrec, s9_unrec = set(), [], []
    for arm in ("EA", "EB"):
        rows, _ = load_rows((arm,))
        arm_primary |= {r.study for r in rows if S.primary_spec(r)}
        s8_unrec.append(len({r.study for r in rows if S.primary_spec_ignoring_pubstatus(r)} - rec_studies))
        s9_unrec.append(len({r.study for r in rows if S.primary_spec_all_tiers(r)} - rec_studies))
    src_arm = "extraction/v2/EA, EB via lib.dataset.load_rows"
    put("DvArmPrimaryUnion", len(arm_primary), src_arm + " (studies either extraction agent placed in the primary analysis)")
    put("DvArmPrimaryUnionUnrec", len(arm_primary - rec_studies), src_arm + " (of those, not reconciled)")
    put("DvArmPrimaryUnionKept", len(arm_primary & prim), src_arm + " x reconciled primary set")
    put("DvSEightUnrecLo", min(s8_unrec), src_arm + " (studies meeting S8 in one arm but not reconciled; smaller arm)")
    put("DvSEightUnrecHi", max(s8_unrec), src_arm + " (same; larger arm)")
    put("DvSNineUnrecLo", min(s9_unrec), src_arm + " (studies meeting S9 in one arm but not reconciled; smaller arm)")
    put("DvSNineUnrecHi", max(s9_unrec), src_arm + " (same; larger arm)")

    # --- sentinel recall by the main search only (OpenAlex belongs to the supplementary search) ---
    sn = list(csv.DictReader((ROOT / "search" / "sentinel-recall_v3.csv").open(encoding="utf-8")))
    cols = [c for c in sn[0] if c.endswith("_retrieved") and not c.startswith("openalex")]
    main_hit = sum(1 for r in sn if any((r[c] or "").strip().upper().startswith("Y") for c in cols))
    put("DvSentinelN", len(sn), "search/sentinel-recall_v3.csv (rows)")
    put("DvSentinelMain", main_hit, "search/sentinel-recall_v3.csv (retrieved by a main-search source)")
    put("DvSentinelAny", sum(1 for r in sn if (r["retrieved_any"] or "").upper().startswith("Y")),
        "search/sentinel-recall_v3.csv (retrieved_any)")

    # --- reported (not derived) call ratios, for statements that must not rest on our own derivation ---
    rep_calls = sorted(statistics.median(v) for s, v in by_unit["calls"].items() if s not in derived_studies)
    put("DvRCallsRepStudyMin", fmt(rep_calls[0]), src_rec + " (study medians of call ratios, reported only)")
    put("DvRCallsRepStudyMax", fmt(rep_calls[-1]), src_rec + " (study medians of call ratios, reported only)")
    put("DvRCallsRepStudies", len(rep_calls), src_rec + " (studies with reported call ratios)")

    # --- comparisons at a similar inference cost (0.8 <= R <= 1.25, any unit) ---
    near = [r for r in prim_rows if r.R is not None and 0.8 <= r.R <= 1.25]
    put("DvNearBudgetRows", len(near), src_rec + " + primary_spec (rows with 0.8 <= R <= 1.25)")
    put("DvNearBudgetStudies", len({r.study for r in near}), src_rec + " (studies with such rows)")
    near_sc = [r for r in near if (r.raw.get("baseline_config") or "") == "CoT-self-consistency"]
    put("DvNearBudgetSCRows", len(near_sc), src_rec + " (of those, with a self-consistency baseline)")
    put("DvNearBudgetSCStudies", len({r.study for r in near_sc}), src_rec + " (studies)")

    for unit, tag in (("calls", "Calls"), ("tokens", "Tokens"), ("usd", "Usd")):
        put(f"DvNearBudget{tag}Rows", sum(1 for r in near if r.raw.get("cost_metric_used") == unit),
            src_rec + f" (near-budget rows whose ratio is in {unit})")

    # --- absolute LLM calls per question of the multi-agent arm, where the study reported them ---
    calls: dict[str, list] = defaultdict(list)
    for r in prim_rows:
        try:
            calls[r.study].append(float(r.raw.get("n_calls_per_q") or ""))
        except ValueError:
            pass
    calls_med = sorted(statistics.median(v) for s, v in calls.items() if v and s not in derived_studies)
    put("DvCallsAbsStudies", len(calls_med), src_rec + " (studies reporting n_calls_per_q; derived excluded)")
    put("DvCallsAbsStudyMin", f"{calls_med[0]:.1f}", src_rec + " (study medians of n_calls_per_q)")
    put("DvCallsAbsStudyMax", f"{calls_med[-1]:.1f}", src_rec + " (study medians of n_calls_per_q)")

    # --- tie sets: how many consist of the member models of a heterogeneous ensemble ---
    from lib.estimators import cluster_bootstrap, collapse_ties, summarise  # noqa: E402
    ties: dict[tuple, list] = defaultdict(list)
    for r in prim_rows:
        if r.tie_group_id and r.tie_group_id.strip().upper() not in {"NA", "NR", ""}:
            ties[(r.study, r.tie_group_id)].append(r)
    # A tie set of ensemble members: plain single-model prompting baselines with different arm ids (the
    # members of a heterogeneous multi-agent system). Retrieval variants on one model (single-agent-RAG)
    # and multi-model voting pools are tie sets of another kind.
    plain = {"zero-shot-direct", "zero-shot-CoT", "few-shot-direct", "CoT-self-consistency"}
    ens = [k for k, g in ties.items()
           if all((r.raw.get("baseline_config") or "") in plain for r in g)
           and len({r.raw.get("baseline_arm_id") for r in g}) > 1]
    put("DvTieSetsEnsemble", len(ens), src_rec + " (tie sets whose baselines are different models)")
    put("DvTieSetsStudies", len({k[0] for k in ties}), src_rec + " (studies contributing tie sets)")
    put("DvTieSetsEnsembleStudies", len({k[0] for k in ens}), src_rec + " (studies with ensemble tie sets)")

    # --- post hoc: proposed systems versus competitor systems re-run by the study authors ---
    collapsed = collapse_ties(prim_rows)
    for cls, tag in (("mas_proposed", "Proposed"), ("mas_comparator_run", "Competitor")):
        sub = [(s, v) for s, v, r in collapsed if (r.raw.get("arm_class") or "") == cls]
        by = defaultdict(list)
        for s, v in sub:
            by[s].append(v)
        lo, hi = cluster_bootstrap(by)
        put(f"DvArm{tag}N", len(sub), src_rec + f" (collapsed comparisons, arm_class ~ {cls})")
        put(f"DvArm{tag}K", len(by), src_rec + f" (studies, arm_class ~ {cls})")
        put(f"DvArm{tag}Median", sgn(statistics.median(v for _, v in sub)), src_rec + " (median)")
        put(f"DvArm{tag}CIlo", sgn(lo), src_rec + " (study bootstrap, seed and iterations of lib.estimators)")
        put(f"DvArm{tag}CIhi", sgn(hi), src_rec + " (study bootstrap)")
        globals()[f"_arm_{tag}"] = statistics.median(v for _, v in sub)

    assert _arm_Proposed > _arm_Competitor, "proposed vs competitor: 'proposed systems gained more' no longer true"
    # Within-study contrast: studies with both kinds of arm, difference of the two study medians.
    both = defaultdict(lambda: defaultdict(list))
    for s, v, r in collapsed:
        both[s][r.raw.get("arm_class") or ""].append(v)
    diffs = {s: [statistics.median(d["mas_proposed"]) - statistics.median(d["mas_comparator_run"])]
             for s, d in both.items() if d["mas_proposed"] and d["mas_comparator_run"]}
    lo, hi = cluster_bootstrap(diffs)
    put("DvArmPairK", len(diffs), src_rec + " (studies with proposed and re-run competitor arms)")
    put("DvArmPairMedian", sgn(statistics.median(v[0] for v in diffs.values())),
        src_rec + " (median over those studies of median(proposed) - median(competitor))")
    put("DvArmPairCIlo", sgn(lo), src_rec + " (study bootstrap)")
    put("DvArmPairCIhi", sgn(hi), src_rec + " (study bootstrap)")

    # --- post hoc: systems built from several different models (m_hetero) ---
    het = [r for r in prim_rows if (r.raw.get("m_hetero") or "").upper() == "TRUE"]
    put("DvHeteroRows", len(het), src_rec + " (primary rows with m_hetero TRUE)")
    put("DvHeteroStudies", len({r.study for r in het}), src_rec + " (studies)")
    s_nohet = summarise([r for r in prim_rows if r not in het], "no hetero")
    put("DvNoHeteroMedian", sgn(s_nohet["median"]), "lib.estimators.summarise, primary rows without m_hetero TRUE")
    put("DvNoHeteroCIlo", sgn(s_nohet["ci_lo"]), "same (study bootstrap)")
    put("DvNoHeteroCIhi", sgn(s_nohet["ci_hi"]), "same (study bootstrap)")
    put("DvNoHeteroK", s_nohet["k"], "same (studies)")
    # Tie sets reduced to their least favourable member (best single model) instead of their median.
    best = [(s, min(g.delta_acc for g in grp if g.delta_acc is not None))
            for (s, _), grp in ties.items()]
    loose = [(r.study, r.delta_acc) for r in prim_rows
             if not (r.tie_group_id and r.tie_group_id.strip().upper() not in {"NA", "NR", ""})
             and r.delta_acc is not None]
    put("DvTieMinMedian", sgn(statistics.median(v for _, v in best + loose)),
        src_rec + " (primary median with each tie set reduced to its minimum gain)")
    main_now = summarise(prim_rows, "main")["median"]
    tie_min = statistics.median(v for _, v in best + loose)
    assert tie_min < main_now and s_nohet["median"] < main_now, "proposed vs competitor: 'lower' no longer true"
    # Shifts as the difference of the printed values, so that a reader who subtracts gets the same figure.
    put("DvTieMinShiftAbs", ppu(r1(main_now) - r1(tie_min)), "printed primary median - printed DvTieMinMedian")
    put("DvNoHeteroShiftAbs", ppu(r1(main_now) - r1(s_nohet["median"])), "printed primary median - printed DvNoHeteroMedian")
    assert max(main_now - tie_min, main_now - s_nohet["median"]) < 2.0, "V-A: 'below the MID' no longer true"

    # --- winner's curse: size of one standard error of an accuracy difference in the S6 comparisons ---
    ses = []
    for r in prim_rows:
        try:
            n = float(r.raw.get("n_items") or "")
            p = float(r.raw.get("acc_baseline") or "")
        except ValueError:
            continue
        p = p / 100 if p > 1 else p
        if n > 0 and 0 < p < 1:
            ses.append(100 * (2 * p * (1 - p) / n) ** 0.5)
    put("DvSEDiffMedian", f"{statistics.median(ses):.1f}",
        src_rec + " (median over rows with n_items of sqrt(2p(1-p)/n), pp; p = baseline accuracy)")
    put("DvSEDiffRows", len(ses), src_rec + " (rows with a stated number of items)")
    # SE of one accuracy, and the expected excess of the best of k = 2..5 independent results over their
    # mean (expected maximum of k standard normals: 0.564 for k = 2, 1.163 for k = 5), in pp.
    se1 = statistics.median(x / 2 ** 0.5 for x in ses)
    put("DvSESingleMedian", f"{se1:.1f}", "DvSEDiffMedian / sqrt(2): median SE of one accuracy, pp")
    put("DvWinnerLo", f"{0.564 * se1:.1f}", "0.564 x DvSESingleMedian (best of 2), pp")
    put("DvWinnerHi", f"{1.163 * se1:.1f}", "1.163 x DvSESingleMedian (best of 5), pp")

    # --- reasoning-model backbones in the primary rows (is_reasoning_model TRUE or mixed) ---
    reas = [r for r in prim_rows if (r.raw.get("is_reasoning_model") or "").upper().startswith(("TRUE", "MIXED"))]
    put("DvReasoningRows", len(reas), src_rec + " (primary rows, is_reasoning_model TRUE or mixed)")
    put("DvReasoningStudies", len({r.study for r in reas}), src_rec + " (studies)")

    # --- preprint-only studies behind the publication-bias contrast that may have a peer-reviewed version
    # (OpenAlex title matches in preprint_published_check.csv, not yet verified; E-039) ---
    pre = {r.study for r in rec if S.primary_spec_ignoring_pubstatus(r)} - prim
    study_of_record = {r["record_id"]: r["study_id"] for r in
                       csv.DictReader((ROOT / "screening" / "S3" / "study_groups.csv").open(encoding="utf-8"))}
    cand = {study_of_record[r["record_id"]] for r in
            csv.DictReader((ROOT / "screening" / "S3" / "preprint_published_check.csv").open(encoding="utf-8"))
            if (r.get("hit") or "none") != "none" and r["record_id"] in study_of_record
            and "10.48550" not in (r.get("doi") or "")}  # an arXiv DOI is not a peer-reviewed version
    put("DvPreprintContrastK", len(pre), src_rec + " (reconciled preprint-only studies meeting the other criteria)")
    put("DvPreprintContrastCand", len(pre & cand),
        "screening/S3/preprint_published_check.csv (hit != none) x those studies")
    # all candidate studies not yet in the primary analysis, and those that would meet the other
    # admission criteria (reconciled table, or either unreconciled extraction table)
    elig = {r.study for r in rec if S.primary_spec_ignoring_pubstatus(r)}
    for arm in ("EA", "EB"):
        rows, _ = load_rows((arm,))
        elig |= {r.study for r in rows if S.primary_spec_ignoring_pubstatus(r)}
    put("DvPreprintCandStudies", len(cand - prim), "preprint_published_check.csv candidates, studies not in the primary analysis")
    put("DvPreprintCandEligible", len((cand - prim) & elig),
        "of those, studies meeting every other admission criterion in the reconciled or either extraction table")

    # --- S6 as first computed, before decision D-042 corrected its comparator values ---
    old = json.loads(subprocess.run(["git", "show", f"{PRE_D042}:analysis/outputs/analysis_provisional.json"],
                                    capture_output=True, text=True, cwd=ROOT, check=True).stdout)
    s6 = next(v for v in old["arms"]["reconciled"]["sensitivity"] if str(v.get("label", "")).startswith("S6"))
    src_old = f"git show {PRE_D042}:analysis/outputs/analysis_provisional.json (arms.reconciled.sensitivity S6)"
    put("DvSSixPreMedian", sgn(s6["median"]), src_old)
    put("DvSSixPreCIlo", sgn(s6["ci_lo"]), src_old)
    put("DvSSixPreCIhi", sgn(s6["ci_hi"]), src_old)
    put("DvSSixPreK", s6["k"], src_old)
    put("DvSSixPreMainK", old["arms"]["reconciled"]["main"]["k"], src_old.replace("sensitivity S6", "main k"))

    # --- S6 before the second correction of its comparator (ST008 and ST056, 2026-12-21)
    old2 = json.loads(subprocess.run(["git", "show", "b27d64d:analysis/outputs/analysis_provisional.json"],
                                     capture_output=True, text=True, cwd=ROOT, check=True, encoding="utf-8").stdout)
    s6b = next(v for v in old2["arms"]["reconciled"]["sensitivity"] if str(v.get("label", "")).startswith("S6"))
    src_b = "git show b27d64d:analysis/outputs/analysis_provisional.json (arms.reconciled.sensitivity S6)"
    put("DvSSixMidMedian", sgn(s6b["median"]), src_b)
    put("DvSSixMidCIlo", sgn(s6b["ci_lo"]), src_b)
    put("DvSSixMidCIhi", sgn(s6b["ci_hi"]), src_b)

    # --- robustness (plan section 9.4): the analysis code judges the shift of the median of study-level
    # medians; the text also shows the shift of the median over comparisons. Both are computed here from
    # the shared macros, and the build stops if the two levels would give different verdicts.
    shared_txt = (HERE / "numbers.tex").read_text(encoding="utf-8") + \
        (HERE / "numbers_extra.tex").read_text(encoding="utf-8")

    def mval(name: str) -> float | None:
        """Numeric value of a shared macro; accepts "+4.8", "\\ensuremath{-}1.0", "$-$1.0" and "8{,}654"."""
        m = re.search(r"\\newcommand\{\\" + name + r"\}\{(.*?)\\xspace\}", shared_txt)
        if not m:
            raise KeyError(f"macro \\{name} not found in numbers.tex or numbers_extra.tex")
        v = m.group(1).strip()
        if v in ("--", "n/a", ""):
            return None
        for a, b in ((r"\ensuremath{-}", "-"), ("$-$", "-"), ("{,}", ""), (",", ""), ("+", "")):
            v = v.replace(a, b)
        return float(v)
    main_med = mval("MainMedian")
    for tag in ("One", "Three", "FourCorr", "Five", "Six", "Seven", "Eight", "Nine"):
        v = mval(f"Sens{tag}Median")
        if v is not None:
            d = round(v - main_med, 1)
            put(f"DvShift{tag}", sgn(d),
                f"shared numbers: Sens{tag}Median - MainMedian (median over comparisons, printed values)")
            put(f"DvShift{tag}Abs", ppu(abs(d)), f"shared numbers: |Sens{tag}Median - MainMedian|")

    main_st = mval("MainStudyMedian")
    MIDV = mval("MID")

    def ge_mid(x: float) -> bool:
        """|x| reaches the MID, judged on the printed one-decimal value (no binary-float tails)."""
        return round(abs(x), 1) >= MIDV

    for tag in ("One", "Three", "FourCorr", "Five", "Six", "Seven", "Eight", "Nine"):
        v, vs = mval(f"Sens{tag}Median"), mval(f"Sens{tag}StudyMedian")
        if v is not None and vs is not None:
            assert ge_mid(v - main_med) == ge_mid(vs - main_st), \
                f"S{tag}: comparison-level and study-level shifts give different robustness verdicts"

    # Claims in the text that compare macro values; fail loudly if new data make them false. All values
    # are the printed (one-decimal) ones, so a comparison that rounding turns into a tie is caught here.
    grouped = [round(abs(mval(f"Sens{t}Median") - main_med), 1) for t in ("One", "Three", "FourCorr", "Seven", "Nine")]
    # Not a claim of the npj text (which gives the shifts in a table only); reported for the TAI draft.
    if max(grouped) != round(abs(mval("SensNineMedian") - main_med), 1):
        warn("TAI 04_results: 'moved it by at most \\DvShiftNineAbs' no longer true")
    assert mval("MainCIlo") > 0, "04_results IV-J: 'the interval excludes zero' no longer true"
    assert mval("SensSixCIlo") < 0 < mval("SensSixCIhi") and mval("SensSixCIhi") > MIDV, \
        "04_results: 'S6 interval includes both zero and the MID' no longer true"
    assert mval("SensSixMedian") < MIDV, "abstract: 'below the MID' no longer true"
    for t in ("Five", "Eight", "Nine"):  # as above: a sentence of the TAI draft only
        if not mval(f"Sens{t}Median") < main_med:
            warn(f"TAI 04_results: 'lowered it' (S{t}) no longer true")
    assert mval("SensSixCIlo") < 0, "05_discussion: 'neither establishes nor excludes' no longer true"
    assert mval("SensSixCIhi") < main_med, "IV-E: 'upper limit below the primary median' no longer true"
    for t in ("One", "Three", "FourCorr", "Five", "Seven", "Eight", "Nine"):
        assert not ge_mid(mval(f"Sens{t}Median") - main_med), "IV-F: 'Apart from S6, no ... by the MID' no longer true"
    assert mval("GradePubPreprintMedian") < mval("GradePubPublishedMedian"), "V-C: 'smaller gains' no longer true"
    assert sum(mval(f"SubgScale{t}N") for t in ("One", "Two", "Three", "Four", "Five")) == \
        mval("MainN") - mval("SubgScaleSixN"), "Results: 'models of disclosed size supplied the rest' no longer true"
    assert round(1.163 * se1, 1) < round(abs(mval("SensSixMedian") - main_med), 1), \
        "Discussion: 'part, but probably not all, of the S6 fall' (winner's-curse bound below the S6 shift) no longer true"
    mech = {t: mval(f"SubgMech{t}Median") for t in
            ("Debate", "Verify", "Role", "Hier", "Parallel", "Selfrefine", "Hetero", "EarlyStop")}
    assert mech["Debate"] == min(mech.values()) and mech["Hetero"] == max(mech.values()), \
        "04_results IV-H: 'from debate to heterogeneous models' no longer the lowest and highest"
    tied = sorted(t for t in mech if t != "Debate" and mech[t] == mech["Debate"])
    # 03_results names the three mechanisms that share the lowest printed median.
    assert tied == ["Hier", "Selfrefine"], \
        "03_results: 'debate, a hierarchy, or self-refinement' no longer the mechanisms with the lowest median"
    assert mval("SubgMechDebateCIhi") > mval("SubgMechHeteroCIlo"), \
        "04_results: 'their intervals overlap' (debate CI upper above heterogeneous-models CI lower) no longer true"
    if sum(1 for t in mech if mech[t] == mech["Hetero"]) > 1:
        warn("04_results: SubgMechHeteroMedian ties with another mechanism at one decimal")

    # Comparative statements listed in the round-1 fact check (F4). A hard assert where the text states
    # the comparison as fact; a reported warning where the plan asks for a report instead of a text change.
    shift6 = round(mval("SensSixMedian") - main_med, 1)
    assert abs(shift6) > MIDV, "04_results: 'fell by \\DvShiftSixAbs pp, more than the MID' no longer true"
    s6_pre_robust = s6.get("robust")
    s6_now_robust = re.search(r"\\newcommand\{\\SensSixRobust\}\{(\w+)\\xspace\}", shared_txt).group(1) == "yes"
    assert s6_pre_robust is not None and bool(s6_pre_robust) == s6_now_robust, \
        "04_results: S6 values before correction 'with the same verdict' no longer true"
    levels = ["Very Low", "Low", "Moderate", "High"]
    start = re.search(r"\\newcommand\{\\GradeStart\}\{([A-Za-z ]+?)\\xspace\}", shared_txt).group(1).strip().title()
    level_wo_pub = max(0, levels.index(start) - int(mval("GradeDown") - mval("GradeDownPublication")))
    assert levels[level_wo_pub] == "Very Low", \
        "04_results: 'it would remain very low without the publication-bias downgrade' no longer true"
    assert mval("BenchNamedXTwoPct") >= 10, "Table 5 note: '\\BenchNamedXTwoPct% also exceeds the threshold' no longer true"
    arm_gap = round(abs(mval("ArmAMedian") - mval("ArmBMedian")), 1)
    if abs(arm_gap - MIDV) > 0.5 * MIDV:
        warn(f"04_discussion 'differed by about the MID (\\ArmAMedian versus \\ArmBMedian)': gap {arm_gap:.1f} pp "
             f"is more than 0.5 x MID from the MID ({MIDV:.1f})")
    assert mval("SubgScaleSixN") > mval("MainN") / 2, "03_results: 'Most comparisons (\\SubgScaleSixN of \\MainN)' no longer true"
    excl = {t: mval(f"FlowExclX{t}") for t in
            ("One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven")}
    top2 = sorted(excl.values(), reverse=True)[:2]
    assert sorted([excl["One"], excl["Two"]], reverse=True) == top2 and top2[1] > max(
        v for t, v in excl.items() if t not in ("One", "Two")), \
        "03_results: 'most exclusions were X1 ... or X2' (the two largest reasons) no longer true"
    assert mval("StudDiffStratified") < 3, "03_results: 'fewer than the three the protocol required' no longer true"
    if (mval("MainRetrMedian") >= MIDV) != (main_med >= MIDV):
        warn(f"MainRetrMedian ({mval('MainRetrMedian'):+.1f}) and MainMedian ({main_med:+.1f}) lie on different "
             "sides of the MID (ARB item M-09)")

    # --- main-search full texts screened after the analysis data were fixed (E-042: batches 17-20):
    # dual decisions are in S3_merged.csv but not yet carried into S3_final.csv, which the flow counts use.
    s3 = ROOT / "screening" / "S3"
    final_ids = {r["record_id"] for r in csv.DictReader((s3 / "S3_final.csv").open(encoding="utf-8"))}
    late = [r for r in csv.DictReader((s3 / "S3_merged.csv").open(encoding="utf-8"))
            if r["record_id"] not in final_ids]
    src_late = "screening/S3/S3_merged.csv minus S3_final.csv"
    put("DvLateScreened", len(late), src_late + " (dual-screened, not finalised)")
    put("DvLateExcluded", sum(1 for r in late if r["agree"] == "True" and r["include"] == "False"),
        src_late + " (both reviewers exclude)")
    put("DvLateIncluded", sum(1 for r in late if r["agree"] == "True" and r["include"] == "True"),
        src_late + " (both reviewers include)")
    put("DvLatePending", sum(1 for r in late if r["agree"] != "True"), src_late + " (reviewers disagree)")
    # Reports added to S3_final by the re-screening of excluded records (2026-12-19, batch 21): they never had a
    # row in the main full-text index, so Fig. 1 shows them apart from the reports assessed in the main flow.
    import csv as _csv
    from pathlib import Path as _P
    _s3 = _P(__file__).resolve().parents[2] / "screening" / "S3"
    _rows = lambda n: list(_csv.DictReader((_s3 / n).open(encoding="utf-8-sig")))  # noqa: E731
    _idx = {r["record_id"]: r["status"] for r in _rows("fulltext_index.csv")}
    _held = {k for k, v in _idx.items() if v in ("downloaded", "already_present", "manual")}
    _final = _rows("S3_final.csv")
    _added = [r for r in _final if r["record_id"] not in _idx]
    _main = [r for r in _final if r["record_id"] in _idx]
    if {r["record_id"] for r in _main} != _held or any(r["include"] != "True" for r in _added):
        raise SystemExit("Fig. 1: main-flow decisions do not match the full texts held, or a re-screened report is excluded")
    _study = {r["record_id"]: r["study_id"] for r in _rows("study_groups.csv")}
    _st_added = {_study[r["record_id"]] for r in _added}
    _inc_main = [r["record_id"] for r in _main if r["include"] == "True"]
    _ungrouped = [k for k in _inc_main if k not in _study]  # included, not yet assigned to a study or extracted
    _st_main = {_study[k] for k in _inc_main if k in _study}
    if _st_added & _st_main:
        raise SystemExit("Fig. 1: a re-screened report belongs to a study already included")
    _src = "screening/S3/S3_final.csv, fulltext_index.csv, study_groups.csv"
    put("DvRescreenReports", len(_added), _src + " (added by re-screening)")
    put("DvRescreenStudies", len(_st_added), _src)
    put("DvMainFlowIncReports", len(_inc_main), _src)
    put("DvUngroupedReports", len(_ungrouped), _src + " (included reports without a study assignment)")
    put("DvGroupedReports", len(_inc_main) + len(_added) - len(_ungrouped), _src)
    put("DvMainFlowIncStudies", len(_st_main), _src)

    lines = ["% GENERATED by emit_derived_numbers.py -- do not edit by hand. Sources: numbers_derived_manifest.json."]
    for k in sorted(macros):
        lines.append(f"\\newcommand{{\\{k}}}{{{macros[k]}\\xspace}}")
    (HERE / "numbers_derived.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "numbers_derived_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


if __name__ == "__main__":
    compute()
    print(f"{len(macros)} derived macros -> numbers_derived.tex")
    for w in warnings:
        print(f"WARNING: {w}")
