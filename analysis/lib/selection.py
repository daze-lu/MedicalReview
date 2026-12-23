"""Row-selection specifications: the pre-registered primary analysis and the seven sensitivity specs.

Every spec is a pure predicate over rows. Nothing here reads an outcome value to decide inclusion,
with one deliberate exception: S6 re-selects the baseline by highest accuracy, which is the thing
plan section 7.3 forbids for the primary estimate. S6 exists to measure how much that forbidden rule
would have changed the answer, so it must be computed exactly once, labelled, and never reused.

Specs whose inputs do not exist yet (the risk-of-bias domains) report themselves as PENDING instead
of quietly passing every row, which would otherwise look like a clean robustness result.
"""
from __future__ import annotations

from dataclasses import replace
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[2]
COI = ROOT / "protocol" / "coi_records.csv"
ROB = ROOT / "protocol" / "risk_of_bias.csv"
# The settled per-batch tables produced by adjudication. Preferred over ROB, which is the single-file
# layout the instrument describes but which the batched workflow never produced.
ROB_FINAL = sorted((ROOT / "protocol").glob("rob_final_batch*.csv"))


def coi_studies(study_of_record: dict) -> set:
    """Studies flagged for conflict of interest (plan S7 / A-007 / D-014)."""
    if not COI.exists():
        return set()
    out = set()
    with COI.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            for key in ("record_id", "report_id", "id"):
                rid = (r.get(key) or "").strip()
                if rid and rid in study_of_record:
                    out.add(study_of_record[rid])
    return out


def rob_high(domain: str) -> dict | None:
    """study -> scope string, for studies rated `high` on a bias domain.

    None means the assessment has not been done, which the caller must report as PENDING rather than
    treat as "nothing excluded" -- a spec that silently passes every row looks like a clean robustness
    result and is the opposite of one.

    The scope matters because plan section 9.3 grades the STUDY while section 9.4 excludes ROWS. A
    defect that holds for half a study's rows would, applied study-wide, discard the sound half too.
    So the assessor records where the defect reaches, and `excluded_by_rob` applies it per row.
    """
    files = ROB_FINAL or ([ROB] if ROB.exists() else [])
    if not files:
        return None
    out = {}
    for p in files:
        with p.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if (r.get(domain) or "").strip().lower() != "high":
                    continue
                sid = (r.get("study_id") or "").strip()
                if not sid:
                    continue
                scope = (r.get(f"{domain}_scope") or "study").strip() or "study"
                # Ruling D-035: where two sources give different scopes for the same (study, domain),
                # take the BROADER one. 40 agreed-`high` cells have divergent scopes, and a sensitivity
                # spec exists to test robustness by REMOVING suspect rows -- so when the extent of a
                # defect is contested, excluding more is the honest default. Taking the narrower scope
                # would make S1/S3 look cleaner by retaining rows whose status is disputed.
                prev = out.get(sid)
                if prev is None:
                    out[sid] = scope
                elif prev != scope:
                    out[sid] = "study" if "study" in (prev, scope) else f"{prev};{scope}"
    return out


def rob_rated_studies() -> set:
    """Studies that have a settled risk-of-bias rating. Used to report S1/S3 coverage honestly."""
    out = set()
    for p in ROB_FINAL or ([ROB] if ROB.exists() else []):
        with p.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                sid = (r.get("study_id") or "").strip()
                if sid:
                    out.add(sid)
    return out


def in_scope(r, scope: str) -> bool:
    """Does this row fall inside a recorded defect scope? `study` means all of the study's rows."""
    scope = (scope or "study").strip()
    if scope in ("", "study", "all"):
        return True
    for part in scope.split(";"):
        part = part.strip()
        if not part or ":" not in part:
            continue
        kind, value = part.split(":", 1)
        value = value.strip().lower()
        got = {"arm": (r.raw.get("arm_id") or ""), "eg": r.eg_id,
               "cond": (r.raw.get("condition_id") or "")}.get(kind.strip(), "")
        if value and value in got.strip().lower():
            return True
    return False


def excluded_by_rob(r, high: dict) -> bool:
    scope = high.get(r.study)
    return scope is not None and in_scope(r, scope)


def base_eligible(r) -> bool:
    """Common floor for every quantitative spec, primary included."""
    return (bool(r.study)                       # resolvable cluster unit
            and r.eg_tier == "primary"
            and r.primary
            and r.peer_reviewed
            and r.delta_acc is not None
            and r.comparison_type == "A"         # Type A is the effect-size contrast; B is moderation
            # plan section 4.1: an `unmatched` row fails one of the three core dimensions and goes to
            # the evidence map only -- it must never contribute a delta to a pooled estimate.
            and r.match_level in {"core3", "strict"})


def primary_spec_ignoring_pubstatus(r) -> bool:
    """The primary criteria with the IN7 publication-status gate removed.

    Used by sensitivity spec S8 and by the GRADE publication-bias dimension. Preprints are 68 of the
    134 included studies, so the gate controls half the evidence base: dropping it takes one arm from
    k=28 to k=56 and moves its estimate from +6.15 to +3.37 pp. Two consequences, both reportable:
    published studies show systematically LARGER effects (a direct measurement of publication bias,
    not a proxy), and the two extraction arms CONVERGE once the study count doubles (+3.37 vs +3.85,
    inside the MID), which shows part of the arm divergence was a small-sample artefact of the gate.
    """
    if not (bool(r.study) and r.eg_tier == "primary" and r.primary and r.delta_acc is not None
            and r.comparison_type == "A" and r.match_level in {"core3", "strict"}):
        return False
    if not r.clean_attribution or r.baseline_selected_on_outcome:
        return False
    if r.rag_used.upper().startswith("Y") and not r.baseline_same_access.upper().startswith("Y"):
        return False
    return True


def primary_spec_all_tiers(r) -> bool:
    """The primary criteria with the `eg_tier` gate opened to secondary and evidence-map.

    Spec S9. It exists because the tier rule structurally excludes some of the best-reported evidence
    in the corpus: GuidelineGuard (ST038) is the lowest-risk-of-bias study in its batch, reports four
    matched single-agent arms, and shows the multi-agent arm LOSING -- and it cannot enter the primary
    estimate because its benchmark is author-built, which A-R16 sends to evidence-map. The tier rule is
    right (an in-house instrument without validity evidence cannot carry a quantitative claim), but a
    reader is entitled to see what it costs. Measured: the estimate barely moves, because the
    evidence-map tier holds only 44 rows across 4 studies.
    """
    if not (bool(r.study) and r.eg_tier in {"primary", "secondary", "evidence-map"}
            and r.primary and r.delta_acc is not None and r.comparison_type == "A"
            and r.match_level in {"core3", "strict"} and r.peer_reviewed):
        return False
    if not r.clean_attribution or r.baseline_selected_on_outcome:
        return False
    if r.rag_used.upper().startswith("Y") and not r.baseline_same_access.upper().startswith("Y"):
        return False
    return True


def primary_spec(r) -> bool:
    """Pre-registered primary analysis: published, primary tier, attribution clean, matched."""
    if not base_eligible(r):
        return False
    if not r.clean_attribution:
        return False
    # plan section 7.3: never select the comparator on the outcome. A row whose baseline is named
    # "best single agent" has already done so, so it is S6 evidence, not primary evidence.
    if r.baseline_selected_on_outcome:
        return False
    # plan section 4.2 rule 3: a retrieval-advantaged arm cannot speak to collaboration gain
    if r.rag_used.upper().startswith("Y") and not r.baseline_same_access.upper().startswith("Y"):
        return False
    return True


def build_specs(rows, study_of_record: dict) -> list:
    """The seven sensitivity specs of plan section 9.4, in order."""
    coi = coi_studies(study_of_record)
    d1, d5 = rob_high("D1"), rob_high("D5")
    specs = []

    specs.append(("S1 排除 D1=high（基线可比性）",
                  None if d1 is None else (lambda r: primary_spec(r) and not excluded_by_rob(r, d1)),
                  "偏倚评价未完成" if d1 is None else ""))
    specs.append(("S2 仅严格匹配行（§4.1）",
                  lambda r: primary_spec(r) and r.match_level in {"strict", "严格匹配", "strict-match"},
                  ""))
    specs.append(("S3 排除 D5=high（选择性报告）",
                  None if d5 is None else (lambda r: primary_spec(r) and not excluded_by_rob(r, d5)),
                  "偏倚评价未完成" if d5 is None else ""))
    specs.append(("S4 排除使用 RAG/工具的行",
                  lambda r: primary_spec(r)
                  and not r.rag_used.upper().startswith("Y")
                  and not r.tool_used.upper().startswith("Y"),
                  ""))
    specs.append(("S5 每个 study 只保留一个主要比较", "one_per_study", ""))
    specs.append(("S6 基线改取准确率最高者", "highest_baseline", ""))
    specs.append(("S8 纳入预印本（IN7 门放开）", "with_preprints", ""))
    specs.append(("S9 放开 eg_tier 门（含 secondary 与 evidence-map）", "all_tiers", ""))
    specs.append((f"S7 排除利益冲突研究（{len(coi)} 项）",
                  (lambda r: primary_spec(r) and r.study not in coi) if coi else None,
                  "" if coi else "coi_records.csv 为空或未登记"))
    return specs


def one_per_study(rows) -> list:
    """S5: non-independence. Keep the lowest baseline_selection_level per study, ties broken by
    cond_id so the choice is deterministic and, crucially, independent of any outcome value."""
    best = {}
    for r in rows:
        try:
            lvl = int(r.baseline_selection_level)
        except (TypeError, ValueError):
            lvl = 9           # 'tied' and blanks sort after the explicit levels
        key = r.study
        cand = (lvl, r.cond_id)
        if key not in best or cand < best[key][0]:
            best[key] = (cand, r)
    return [v[1] for v in best.values()]


def highest_baseline(rows) -> tuple[list, int]:
    """S6 ONLY -- a VALUE transform, not a filter.

    Recomputes each row's effect against `acc_strongest_single_agent`, i.e. the rule plan section 7.3
    forbids for the primary estimate because selecting a comparator on the outcome changes the
    estimand and imports winner's curse. Quantifying that is this spec's whole purpose; never call it
    from anywhere else. Returns (rows_with_delta_replaced, n_rows_dropped_for_missing_strongest).

    A row without `acc_strongest_single_agent` is DROPPED, not silently left at its original delta --
    mixing the two baseline rules in one estimate would make the spec uninterpretable.
    """
    out, dropped = [], 0
    for r in rows:
        if r.acc_mas is None or r.acc_strongest is None:
            dropped += 1
            continue
        out.append(replace(r, delta_acc=r.acc_mas - r.acc_strongest))
    return out, dropped
