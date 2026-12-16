#!/usr/bin/env python3
"""Prepare and build the IEEE Transactions on Artificial Intelligence (TAI) version of the review.

Run from anywhere:  python3 paper/ieee-tai/build_tai.py [--no-pdf]

The numbers have one source. paper/npj-Digital-Medicine/emit_manuscript_numbers.py (run it first after
any pipeline change) writes numbers.tex, numbers_extra.tex, the per-study table and the figure data.
This script
  1. copies those generated files and the two bibliographies into shared/ (never edited here);
  2. computes the few figures the TAI text needs that the npj emitter does not emit
     -> tai_numbers.tex (+ tai_numbers_manifest.json), same rule: no literal result in the text;
  3. writes tables/tab_studies.tex (Table I body, two-column layout) and
     figures/per_study_tikz.tex (Fig. 2, sized for one column);
  4. runs latexmk (pdflatex + BibTeX) unless --no-pdf is given.

Nothing outside paper/ieee-tai/ is written.
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import statistics
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NPJ = ROOT / "paper" / "npj-Digital-Medicine"
SHARED = HERE / "shared"
TEX_BIN = Path("/Volumes/samsung/texlive/2026/bin/universal-darwin")

sys.path.insert(0, str(ROOT / "analysis"))
from lib.dataset import load_reconciled, load_rows  # noqa: E402
from lib import selection as S  # noqa: E402

COPY = ["numbers.tex", "numbers_extra.tex", "refs.bib", "refs_included.bib",
        "figures/per_study_data.csv", "tables/tab_primary_studies.tex"]

macros: dict[str, str] = {}
manifest: dict[str, str] = {}


def put(name: str, value, source: str) -> None:
    if not re.fullmatch(r"[A-Za-z]+", name):
        raise ValueError(f"bad macro name {name}")
    v = str(value)
    if v.startswith("-"):
        v = r"\ensuremath{-}" + v[1:]
    macros[name] = v
    manifest[name] = source


def fmt(x: float) -> str:
    return f"{x:.2f}"


def sgn(x: float) -> str:
    """Signed, two decimals, as the shared macros print gains ("+4.70", "-1.00")."""
    return f"{x:+.2f}"


PRE_D042 = "a26bcb8"  # last commit before decision D-042 changed the S6 comparator values


def copy_shared() -> None:
    SHARED.mkdir(exist_ok=True)
    for rel in COPY:
        src = NPJ / rel
        if not src.exists():
            raise SystemExit(f"missing {src}: run paper/npj-Digital-Medicine/emit_manuscript_numbers.py first")
        shutil.copy2(src, SHARED / Path(rel).name)
    fix_bib()


# Corrections to the copied bibliographies (TAI round-1 citation review), applied here so that the npj
# draft's own files are left as they are. Each (file, old, new) must match exactly once.
BIB_FIXES = [
    ("refs_included.bib", "SU, Yihang", "Su, Yihang"),
    ("refs_included.bib",
     "booktitle={Poster Volume 0007 The 2026 Twenty-Second International Conference on Intelligent Computing July 23-26, 2026 Toronto, Canada}",
     "booktitle={Proceedings of the 22nd International Conference on Intelligent Computing (ICIC 2026), Poster Volume 7}"),
    ("refs_included.bib",
     "booktitle={Proceedings of the 41st International Conference on Machine Learning (PMLR 235)},\n  year={2024},\n  note={pp. 45883--45905; arXiv:2311.17371}",
     "booktitle={Proceedings of the 41st International Conference on Machine Learning},\n  series={Proceedings of Machine Learning Research},\n  volume={235},\n  pages={45883--45905},\n  year={2024}"),
    ("refs_included.bib",
     "booktitle={International Conference on Machine Learning (ICML)},\n  year={2026},\n  note={accepted; arXiv:2503.05641}",
     "booktitle={Proceedings of the 43rd International Conference on Machine Learning (ICML)},\n  year={2026},\n  note={to appear; arXiv:2503.05641}"),
    ("refs.bib", "howpublished={Research Square, posted 12 August 2026},\n  note={Preprint; PROSPERO CRD420261370231}",
     "howpublished={Research Square preprint},\n  month=aug,\n  note={{PROSPERO} CRD420261370231}"),
    ("refs.bib", "  number={5},\n  year={2024},\n  doi={10.1056/aidbp2300192}",
     "  number={5},\n  pages={AIdbp2300192},\n  year={2024},\n  doi={10.1056/aidbp2300192}"),
]


def fix_bib() -> None:
    for name, old, new in BIB_FIXES:
        p = SHARED / name
        text = p.read_text(encoding="utf-8")
        if text.count(old) != 1:
            raise SystemExit(f"BIB_FIXES: expected one match in {name} for: {old[:60]}")
        p.write_text(text.replace(old, new), encoding="utf-8")
    # ST115: arXiv only (venue unverified); print as "arXiv:2602.03695" rather than a note after "arXiv".
    p = SHARED / "refs_included.bib"
    text = p.read_text(encoding="utf-8")
    m = re.search(r"@misc\{st115,.*?\n\}", text, re.S)
    if m:
        entry = re.sub(r"\n  note=\{arXiv:(\d+\.\d+)\}", r"\n  howpublished={arXiv:\1}", m.group(0))
        entry = re.sub(r"\n  howpublished=\{arXiv(?:\.org)?\},?", "", entry) if entry.count("howpublished") > 1 else entry
        p.write_text(text.replace(m.group(0), entry), encoding="utf-8")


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
        put(f"TaiR{tag}StudyMin", fmt(meds[0]), src_rec + f" + primary_spec (study medians of R, {unit})")
        put(f"TaiR{tag}StudyMax", fmt(meds[-1]), src_rec + f" + primary_spec (study medians of R, {unit})")
        put(f"TaiR{tag}StudyMedian", fmt(statistics.median(meds)), src_rec + f" (median of study medians, {unit})")
    other = sorted(statistics.median(v) for u in ("tokens", "usd") for v in by_unit[u].values())
    put("TaiROtherStudyMin", fmt(other[0]), src_rec + " (study medians of R, tokens or US$)")
    put("TaiROtherStudyMax", fmt(other[-1]), src_rec + " (study medians of R, tokens or US$)")
    put("TaiROtherStudies", len(other), src_rec + " (studies with R in tokens or US$)")
    put("TaiRDerivedStudies", len(derived_studies), src_rec + " (studies with R derived from the architecture)")
    put("TaiRDerivedStudyMedian", fmt(statistics.median(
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
    put("TaiArmPrimaryUnion", len(arm_primary), src_arm + " (studies either extraction agent placed in the primary analysis)")
    put("TaiArmPrimaryUnionUnrec", len(arm_primary - rec_studies), src_arm + " (of those, not reconciled)")
    put("TaiArmPrimaryUnionKept", len(arm_primary & prim), src_arm + " x reconciled primary set")
    put("TaiSEightUnrecLo", min(s8_unrec), src_arm + " (studies meeting S8 in one arm but not reconciled; smaller arm)")
    put("TaiSEightUnrecHi", max(s8_unrec), src_arm + " (same; larger arm)")
    put("TaiSNineUnrecLo", min(s9_unrec), src_arm + " (studies meeting S9 in one arm but not reconciled; smaller arm)")
    put("TaiSNineUnrecHi", max(s9_unrec), src_arm + " (same; larger arm)")

    # --- sentinel recall by the main search only (OpenAlex belongs to the supplementary search) ---
    sn = list(csv.DictReader((ROOT / "search" / "sentinel-recall_v3.csv").open(encoding="utf-8")))
    cols = [c for c in sn[0] if c.endswith("_retrieved") and not c.startswith("openalex")]
    main_hit = sum(1 for r in sn if any((r[c] or "").strip().upper().startswith("Y") for c in cols))
    put("TaiSentinelN", len(sn), "search/sentinel-recall_v3.csv (rows)")
    put("TaiSentinelMain", main_hit, "search/sentinel-recall_v3.csv (retrieved by a main-search source)")
    put("TaiSentinelAny", sum(1 for r in sn if (r["retrieved_any"] or "").upper().startswith("Y")),
        "search/sentinel-recall_v3.csv (retrieved_any)")

    # --- reported (not derived) call ratios, for statements that must not rest on our own derivation ---
    rep_calls = sorted(statistics.median(v) for s, v in by_unit["calls"].items() if s not in derived_studies)
    put("TaiRCallsRepStudyMin", fmt(rep_calls[0]), src_rec + " (study medians of call ratios, reported only)")
    put("TaiRCallsRepStudyMax", fmt(rep_calls[-1]), src_rec + " (study medians of call ratios, reported only)")
    put("TaiRCallsRepStudies", len(rep_calls), src_rec + " (studies with reported call ratios)")

    # --- comparisons at a similar inference cost (0.8 <= R <= 1.25, any unit) ---
    near = [r for r in prim_rows if r.R is not None and 0.8 <= r.R <= 1.25]
    put("TaiNearBudgetRows", len(near), src_rec + " + primary_spec (rows with 0.8 <= R <= 1.25)")
    put("TaiNearBudgetStudies", len({r.study for r in near}), src_rec + " (studies with such rows)")
    near_sc = [r for r in near if (r.raw.get("baseline_config") or "") == "CoT-self-consistency"]
    put("TaiNearBudgetSCRows", len(near_sc), src_rec + " (of those, with a self-consistency baseline)")
    put("TaiNearBudgetSCStudies", len({r.study for r in near_sc}), src_rec + " (studies)")

    for unit, tag in (("calls", "Calls"), ("tokens", "Tokens"), ("usd", "Usd")):
        put(f"TaiNearBudget{tag}Rows", sum(1 for r in near if r.raw.get("cost_metric_used") == unit),
            src_rec + f" (near-budget rows whose ratio is in {unit})")

    # --- absolute LLM calls per question of the multi-agent arm, where the study reported them ---
    calls: dict[str, list] = defaultdict(list)
    for r in prim_rows:
        try:
            calls[r.study].append(float(r.raw.get("n_calls_per_q") or ""))
        except ValueError:
            pass
    calls_med = sorted(statistics.median(v) for s, v in calls.items() if v and s not in derived_studies)
    put("TaiCallsAbsStudies", len(calls_med), src_rec + " (studies reporting n_calls_per_q; derived excluded)")
    put("TaiCallsAbsStudyMin", f"{calls_med[0]:.1f}", src_rec + " (study medians of n_calls_per_q)")
    put("TaiCallsAbsStudyMax", f"{calls_med[-1]:.1f}", src_rec + " (study medians of n_calls_per_q)")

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
    put("TaiTieSetsEnsemble", len(ens), src_rec + " (tie sets whose baselines are different models)")
    put("TaiTieSetsStudies", len({k[0] for k in ties}), src_rec + " (studies contributing tie sets)")
    put("TaiTieSetsEnsembleStudies", len({k[0] for k in ens}), src_rec + " (studies with ensemble tie sets)")

    # --- post hoc: proposed systems versus competitor systems re-run by the study authors ---
    collapsed = collapse_ties(prim_rows)
    for cls, tag in (("mas_proposed", "Proposed"), ("mas_comparator_run", "Competitor")):
        sub = [(s, v) for s, v, r in collapsed if (r.raw.get("arm_class") or "") == cls]
        by = defaultdict(list)
        for s, v in sub:
            by[s].append(v)
        lo, hi = cluster_bootstrap(by)
        put(f"TaiArm{tag}N", len(sub), src_rec + f" (collapsed comparisons, arm_class ~ {cls})")
        put(f"TaiArm{tag}K", len(by), src_rec + f" (studies, arm_class ~ {cls})")
        put(f"TaiArm{tag}Median", sgn(statistics.median(v for _, v in sub)), src_rec + " (median)")
        put(f"TaiArm{tag}CIlo", sgn(lo), src_rec + " (study bootstrap, seed and iterations of lib.estimators)")
        put(f"TaiArm{tag}CIhi", sgn(hi), src_rec + " (study bootstrap)")
        globals()[f"_arm_{tag}"] = statistics.median(v for _, v in sub)

    assert _arm_Proposed > _arm_Competitor, "IV-D: 'proposed systems gained more' no longer true"
    # Within-study contrast: studies with both kinds of arm, difference of the two study medians.
    both = defaultdict(lambda: defaultdict(list))
    for s, v, r in collapsed:
        both[s][r.raw.get("arm_class") or ""].append(v)
    diffs = {s: [statistics.median(d["mas_proposed"]) - statistics.median(d["mas_comparator_run"])]
             for s, d in both.items() if d["mas_proposed"] and d["mas_comparator_run"]}
    lo, hi = cluster_bootstrap(diffs)
    put("TaiArmPairK", len(diffs), src_rec + " (studies with proposed and re-run competitor arms)")
    put("TaiArmPairMedian", sgn(statistics.median(v[0] for v in diffs.values())),
        src_rec + " (median over those studies of median(proposed) - median(competitor))")
    put("TaiArmPairCIlo", sgn(lo), src_rec + " (study bootstrap)")
    put("TaiArmPairCIhi", sgn(hi), src_rec + " (study bootstrap)")

    # --- post hoc: systems built from several different models (m_hetero) ---
    het = [r for r in prim_rows if (r.raw.get("m_hetero") or "").upper() == "TRUE"]
    put("TaiHeteroRows", len(het), src_rec + " (primary rows with m_hetero TRUE)")
    put("TaiHeteroStudies", len({r.study for r in het}), src_rec + " (studies)")
    s_nohet = summarise([r for r in prim_rows if r not in het], "no hetero")
    put("TaiNoHeteroMedian", sgn(s_nohet["median"]), "lib.estimators.summarise, primary rows without m_hetero TRUE")
    put("TaiNoHeteroCIlo", sgn(s_nohet["ci_lo"]), "same (study bootstrap)")
    put("TaiNoHeteroCIhi", sgn(s_nohet["ci_hi"]), "same (study bootstrap)")
    put("TaiNoHeteroK", s_nohet["k"], "same (studies)")
    # Tie sets reduced to their least favourable member (best single model) instead of their median.
    best = [(s, min(g.delta_acc for g in grp if g.delta_acc is not None))
            for (s, _), grp in ties.items()]
    loose = [(r.study, r.delta_acc) for r in prim_rows
             if not (r.tie_group_id and r.tie_group_id.strip().upper() not in {"NA", "NR", ""})
             and r.delta_acc is not None]
    put("TaiTieMinMedian", sgn(statistics.median(v for _, v in best + loose)),
        src_rec + " (primary median with each tie set reduced to its minimum gain)")
    main_now = summarise(prim_rows, "main")["median"]
    tie_min = statistics.median(v for _, v in best + loose)
    assert tie_min < main_now and s_nohet["median"] < main_now, "IV-D: 'lower' no longer true"
    put("TaiTieMinShiftAbs", fmt(main_now - tie_min), "primary median - TaiTieMinMedian")
    put("TaiNoHeteroShiftAbs", fmt(main_now - s_nohet["median"]), "primary median - TaiNoHeteroMedian")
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
    put("TaiSEDiffMedian", f"{statistics.median(ses):.1f}",
        src_rec + " (median over rows with n_items of sqrt(2p(1-p)/n), pp; p = baseline accuracy)")
    put("TaiSEDiffRows", len(ses), src_rec + " (rows with a stated number of items)")
    # SE of one accuracy, and the expected excess of the best of k = 2..5 independent results over their
    # mean (expected maximum of k standard normals: 0.564 for k = 2, 1.163 for k = 5), in pp.
    se1 = statistics.median(x / 2 ** 0.5 for x in ses)
    put("TaiSESingleMedian", f"{se1:.1f}", "TaiSEDiffMedian / sqrt(2): median SE of one accuracy, pp")
    put("TaiWinnerLo", f"{0.564 * se1:.1f}", "0.564 x TaiSESingleMedian (best of 2), pp")
    put("TaiWinnerHi", f"{1.163 * se1:.1f}", "1.163 x TaiSESingleMedian (best of 5), pp")

    # --- reasoning-model backbones in the primary rows (is_reasoning_model TRUE or mixed) ---
    reas = [r for r in prim_rows if (r.raw.get("is_reasoning_model") or "").upper().startswith(("TRUE", "MIXED"))]
    put("TaiReasoningRows", len(reas), src_rec + " (primary rows, is_reasoning_model TRUE or mixed)")
    put("TaiReasoningStudies", len({r.study for r in reas}), src_rec + " (studies)")

    # --- preprint-only studies behind the publication-bias contrast that may have a peer-reviewed version
    # (OpenAlex title matches in preprint_published_check.csv, not yet verified; E-039) ---
    pre = {r.study for r in rec if S.primary_spec_ignoring_pubstatus(r)} - prim
    study_of_record = {r["record_id"]: r["study_id"] for r in
                       csv.DictReader((ROOT / "screening" / "S3" / "study_groups.csv").open(encoding="utf-8"))}
    cand = {study_of_record[r["record_id"]] for r in
            csv.DictReader((ROOT / "screening" / "S3" / "preprint_published_check.csv").open(encoding="utf-8"))
            if (r.get("hit") or "none") != "none" and r["record_id"] in study_of_record
            and "10.48550" not in (r.get("doi") or "")}  # an arXiv DOI is not a peer-reviewed version
    put("TaiPreprintContrastK", len(pre), src_rec + " (reconciled preprint-only studies meeting the other criteria)")
    put("TaiPreprintContrastCand", len(pre & cand),
        "screening/S3/preprint_published_check.csv (hit != none) x those studies")
    # all candidate studies not yet in the primary analysis, and those that would meet the other
    # admission criteria (reconciled table, or either unreconciled extraction table)
    elig = {r.study for r in rec if S.primary_spec_ignoring_pubstatus(r)}
    for arm in ("EA", "EB"):
        rows, _ = load_rows((arm,))
        elig |= {r.study for r in rows if S.primary_spec_ignoring_pubstatus(r)}
    put("TaiPreprintCandStudies", len(cand - prim), "preprint_published_check.csv candidates, studies not in the primary analysis")
    put("TaiPreprintCandEligible", len((cand - prim) & elig),
        "of those, studies meeting every other admission criterion in the reconciled or either extraction table")

    # --- anonymity of S7 (studies with author overlap removed): the review version prints only its
    # median and verdict; these must be produced by dropping more than one primary study, or the
    # median would point to the study (and so to an author). n and CI are withheld (Table III).
    # (Uses the S7 median the analysis printed, so the overlap study itself is never named here.)
    s7_med = float(re.search(r"\\newcommand\{\\SensSevenMedian\}\{\+?([-0-9.]+)",
                             (SHARED / "numbers_extra.tex").read_text(encoding="utf-8")).group(1))
    same = [s for s in prim
            if round(summarise([r for r in prim_rows if r.study != s], "loo")["median"], 2) == s7_med]
    assert len(same) >= 2, "Table III: S7 median identifies a single study; withhold it in the review version"

    # --- S6 as first computed, before decision D-042 corrected its comparator values ---
    old = json.loads(subprocess.run(["git", "show", f"{PRE_D042}:analysis/outputs/analysis_provisional.json"],
                                    capture_output=True, text=True, cwd=ROOT, check=True).stdout)
    s6 = next(v for v in old["arms"]["reconciled"]["sensitivity"] if str(v.get("label", "")).startswith("S6"))
    src_old = f"git show {PRE_D042}:analysis/outputs/analysis_provisional.json (arms.reconciled.sensitivity S6)"
    put("TaiSSixPreMedian", sgn(s6["median"]), src_old)
    put("TaiSSixPreCIlo", sgn(s6["ci_lo"]), src_old)
    put("TaiSSixPreCIhi", sgn(s6["ci_hi"]), src_old)
    put("TaiSSixPreK", s6["k"], src_old)
    put("TaiSSixPreMainK", old["arms"]["reconciled"]["main"]["k"], src_old.replace("sensitivity S6", "main k"))

    # --- robustness (plan section 9.4): the analysis code judges the shift of the median of study-level
    # medians; the text also shows the shift of the median over comparisons. Both are computed here from
    # the shared macros, and the build stops if the two levels would give different verdicts.
    shared_txt = (SHARED / "numbers.tex").read_text(encoding="utf-8") + \
        (SHARED / "numbers_extra.tex").read_text(encoding="utf-8")

    def mval(name: str) -> float | None:
        m = re.search(r"\\newcommand\{\\" + name + r"\}\{(.*?)\\xspace\}", shared_txt)
        if not m or m.group(1) in ("--", "n/a", ""):
            return None
        return float(m.group(1).replace(r"\ensuremath{-}", "-").replace("+", ""))
    main_med = mval("MainMedian")
    for tag in ("One", "Three", "FourCorr", "Five", "Six", "Seven", "Eight", "Nine"):
        v = mval(f"Sens{tag}Median")
        if v is not None:
            d = round(v - main_med, 2)
            put(f"TaiShift{tag}", "0.00" if d == 0 else sgn(d),
                f"shared numbers: Sens{tag}Median - MainMedian (median over comparisons)")
            put(f"TaiShift{tag}Abs", fmt(abs(d)), f"shared numbers: |Sens{tag}Median - MainMedian|")

    main_st = mval("MainStudyMedian")
    for tag in ("One", "Three", "FourCorr", "Five", "Six", "Seven", "Eight", "Nine"):
        v, vs = mval(f"Sens{tag}Median"), mval(f"Sens{tag}StudyMedian")
        if v is not None and vs is not None:
            assert (abs(v - main_med) >= 2.0) == (abs(vs - main_st) >= 2.0), \
                f"S{tag}: comparison-level and study-level shifts give different robustness verdicts"

    # Claims in the text that compare macro values; fail loudly if new data make them false.
    grouped = [abs(mval(f"Sens{t}Median") - main_med) for t in ("One", "Three", "FourCorr", "Seven", "Nine")]
    assert round(max(grouped), 2) == round(abs(mval("SensNineMedian") - main_med), 2), \
        "04_results: 'moved it by at most \\TaiShiftNineAbs' no longer true"
    assert mval("MainCIlo") > 0, "04_results IV-J: 'the interval excludes zero' no longer true"
    assert mval("SensSixCIlo") < 0 < mval("SensSixCIhi") and mval("SensSixCIhi") > 2.0, \
        "04_results: 'S6 interval includes both zero and the MID' no longer true"
    assert mval("SensSixMedian") < 2.0, "abstract: 'below the MID' no longer true"
    for t in ("Five", "Eight", "Nine"):
        assert mval(f"Sens{t}Median") < main_med, f"04_results: 'lowered it' (S{t}) no longer true"
    assert mval("SensSixCIlo") < 0, "05_discussion: 'neither establishes nor excludes' no longer true"
    assert mval("SensSixCIhi") < main_med, "IV-E: 'upper limit below the primary median' no longer true"
    for t in ("One", "Three", "FourCorr", "Five", "Seven", "Eight", "Nine"):
        assert abs(mval(f"Sens{t}Median") - main_med) < 2.0, "IV-F: 'Apart from S6, no ... by the MID' no longer true"
    assert mval("GradePubPreprintMedian") < mval("GradePubPublishedMedian"), "V-C: 'smaller gains' no longer true"
    mech = {t: mval(f"SubgMech{t}Median") for t in
            ("Debate", "Verify", "Role", "Hier", "Parallel", "Selfrefine", "Hetero", "EarlyStop")}
    assert min(mech, key=mech.get) == "Debate" and max(mech, key=mech.get) == "Hetero", \
        "04_results IV-H: 'from debate to heterogeneous models' no longer the lowest and highest"

    # --- main-search full texts screened after the analysis data were fixed (E-042: batches 17-20):
    # dual decisions are in S3_merged.csv but not yet carried into S3_final.csv, which the flow counts use.
    s3 = ROOT / "screening" / "S3"
    final_ids = {r["record_id"] for r in csv.DictReader((s3 / "S3_final.csv").open(encoding="utf-8"))}
    late = [r for r in csv.DictReader((s3 / "S3_merged.csv").open(encoding="utf-8"))
            if r["record_id"] not in final_ids]
    src_late = "screening/S3/S3_merged.csv minus S3_final.csv"
    put("TaiLateScreened", len(late), src_late + " (dual-screened, not finalised)")
    put("TaiLateExcluded", sum(1 for r in late if r["agree"] == "True" and r["include"] == "False"),
        src_late + " (both reviewers exclude)")
    put("TaiLateIncluded", sum(1 for r in late if r["agree"] == "True" and r["include"] == "True"),
        src_late + " (both reviewers include)")
    put("TaiLatePending", sum(1 for r in late if r["agree"] != "True"), src_late + " (reviewers disagree)")

    lines = ["% GENERATED by build_tai.py -- do not edit by hand. Sources: tai_numbers_manifest.json."]
    for k in sorted(macros):
        lines.append(f"\\newcommand{{\\{k}}}{{{macros[k]}\\xspace}}")
    (HERE / "tai_numbers.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "tai_numbers_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def table() -> None:
    """Table I body: the npj per-study table, with the citation as the only report identifier."""
    out = ["% GENERATED by build_tai.py from shared/tab_primary_studies.tex -- do not edit by hand."]
    for line in (SHARED / "tab_primary_studies.tex").read_text(encoding="utf-8").splitlines():
        if not line.startswith("ST"):
            continue
        cells = [c.strip() for c in line.rstrip("\\ ").split("&")]
        # cells: study | report | benchmarks | scale | agents | n | dAcc | S6 | RoB | R
        m = re.search(r"\\cite\{([^}]+)\}(\$\^\{a\}\$)?", cells[1])
        ref = f"\\cite{{{m.group(1)}}}" + ("$^{a}$" if m.group(2) else "") if m else "--"
        rob = {"High": "H", "Some concerns": "SC", "Low": "L"}.get(cells[8], cells[8])
        r_cell = cells[9]
        if cells[0] == "ST005" and r_cell not in ("NR", "--"):
            r_cell += "$^{b}$"
        out.append(" & ".join([cells[0], ref, cells[2], cells[3], cells[4], cells[5], cells[6], cells[7],
                               rob, r_cell]) + " \\\\")
    (HERE / "tables").mkdir(exist_ok=True)
    (HERE / "tables" / "tab_studies.tex").write_text("\n".join(out) + "\n", encoding="utf-8")


def figure() -> None:
    """Fig. 2: per-study medians against the two comparators, one column wide (8.8 cm)."""
    rows = list(csv.DictReader((SHARED / "per_study_data.csv").open(encoding="utf-8")))
    lo, hi = -12.0, 20.0
    x0, w = 1.25, 7.0              # plot starts after the label column; width of the -12..20 range
    sx = w / (hi - lo)
    pitch, top = 0.33, 0.33 * len(rows) + 0.2
    X = lambda v: x0 + (min(max(v, lo), hi) - lo) * sx  # noqa: E731
    out = ["% GENERATED by build_tai.py from shared/per_study_data.csv -- do not edit by hand.",
           f"% x(d) = {x0} + (d - ({lo})) * {sx:.4f} cm; rows {pitch} cm apart."]
    y_bot, y_top = 0.05, top + 0.2
    for t in range(-10, 21, 5):
        out.append(f"\\draw[psgrid] ({X(t):.3f},{y_bot}) -- ({X(t):.3f},{y_top:.2f});")
        out.append(f"\\node[psaxis, anchor=north] at ({X(t):.3f},{y_bot - 0.02}) {{{t:+d}}};".replace("{+0}", "{0}"))
    out.append(f"\\draw[pszero] ({X(0):.3f},{y_bot}) -- ({X(0):.3f},{y_top:.2f});")
    out.append(f"\\draw[psmid] ({X(2.0):.3f},{y_bot}) -- ({X(2.0):.3f},{y_top:.2f});")
    for i, r in enumerate(rows):
        y = top - i * pitch
        p, s = float(r["median_primary_pp"]), float(r["median_s6_pp"]) if r["median_s6_pp"] else None
        out.append(f"\\node[psrow] at ({x0 - 0.1:.2f},{y:.3f}) {{{r['study']}}};")
        if s is not None:
            out.append(f"\\draw[psconn] ({X(p):.3f},{y:.3f}) -- ({X(s):.3f},{y:.3f});")
        for v in (p, s):
            if v is not None and not lo <= v <= hi:
                out.append(f"\\node[psoff, anchor={'west' if v > hi else 'east'}] at "
                           f"({X(v) + (0.08 if v > hi else -0.08):.3f},{y:.3f}) {{{v:+.1f}}};")
        if s is not None:
            out.append(f"\\node[psdotS] at ({X(s):.3f},{y:.3f}) {{}};")
        out.append(f"\\node[psdotP] at ({X(p):.3f},{y:.3f}) {{}};")
    xm = 0.5 * (X(lo) + X(hi))
    out.append(f"\\node[psaxis, anchor=north] at ({xm:.3f},{y_bot - 0.32}) "
               "{Median gain over the comparator (pp)};")
    (HERE / "figures").mkdir(exist_ok=True)
    (HERE / "figures" / "per_study_tikz.tex").write_text("\n".join(out) + "\n", encoding="utf-8")


def check_word_limits() -> None:
    """TAI: abstract <= 250 words; Impact Statement 100-150 words (a macro counts as one word)."""
    text = (HERE / "sections" / "00_abstract.tex").read_text(encoding="utf-8")
    for env, lo, hi in (("abstract", 1, 250), ("IEEEImpStatement", 100, 150)):
        body = re.search(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (env, env), text, re.S).group(1)
        n = len(re.sub(r"\\[A-Za-z]+", "X", body).split())
        print(f"{env}: {n} words")
        if not lo <= n <= hi:
            raise SystemExit(f"{env} has {n} words; TAI allows {lo}-{hi}")


def build() -> None:
    # TZ=UTC keeps the PDF's creation date from revealing the authors' time zone (anonymous review).
    env = {"PATH": f"{TEX_BIN}:/usr/bin:/bin", "TZ": "UTC"}
    subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                   cwd=HERE, env=env, check=False)


if __name__ == "__main__":
    copy_shared()
    compute()
    table()
    figure()
    print(f"{len(macros)} TAI macros -> tai_numbers.tex")
    check_word_limits()
    if "--no-pdf" not in sys.argv:
        build()
