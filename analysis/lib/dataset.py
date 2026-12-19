"""Load the extraction tables into analysis rows, with the clustering unit derived, not trusted.

Two things here are deliberate and must not be "simplified" later:

1. **The clustering unit comes from `study_groups.csv`, joined through `report_ids`.** The extraction
   tables carry their own `study_id` column, but that column is what each extractor copied from the
   batch manifest, and it has already been measured to lag the grouping: 86 of 91 extracted reports
   disagreed with `study_groups.csv` at one point, and one regenerated numbering collided outright
   (two different studies both called ST074). The partitions happened to agree that time, so nothing
   was corrupted, but relying on that again would be relying on luck. See protocol/failures.md.

2. **Nothing is selected on an outcome value.** Baseline choice is already fixed in the extraction by
   `baseline_selection_level` (plan §7.3); this module only reads it. A function here that picked the
   highest-accuracy baseline would change the estimand and import winner's curse — the one exception
   is sensitivity spec S6, which exists precisely to quantify that, and it says so at its definition.
"""
from __future__ import annotations

import csv
import glob
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GROUPS = ROOT / "screening" / "S3" / "study_groups.csv"
BATCH_GLOB = str(ROOT / "extraction" / "v2" / "E*" / "batch_*.csv")
RECONCILED_DIR = ROOT / "extraction" / "v2" / "reconciled"
RECORD_RE = re.compile(r"R\d{5}")

# eg_tier values admitted to quantitative synthesis. 'background' rows are documentation only --
# including the deliberate one-row stubs written for records that were later excluded (ST086).
SYNTHESIS_TIERS = ("primary", "secondary")
MISSING = {"", "NA", "NR", "na", "nr", "None", "null", "-"}

# Mechanism flags live in one boolean column each (codebook section 1). The schema also lists a `flags`
# list column, but both extractors left it empty and used the per-flag columns, so that is the truth.
MECHANISM_COLS = ("m_debate", "m_parallel", "m_early_stop", "m_hier", "m_verify", "m_role",
                  "m_hetero", "m_recruit", "m_rag", "m_confidence", "m_selfrefine", "m_context",
                  "m_agg", "m_tool", "m_memory", "m_finetuned", "m_abstain")


def num(x) -> float | None:
    """Parse a numeric cell, treating every missing-value convention as absent rather than zero."""
    if x is None or str(x).strip() in MISSING:
        return None
    try:
        return float(str(x).strip().replace("%", ""))
    except ValueError:
        return None


# A baseline whose very NAME is an outcome ranking was selected by accuracy, which plan section 7.3
# forbids for the primary estimate: it changes the estimand and imports winner's curse. Such a row is
# not wrong, it is simply S6's rule already applied during extraction, so it belongs to S6 and must be
# kept out of the primary estimate. Found on 115 rows (49 primary) during the batch-01 migration audit;
# `acc_strongest_single_agent` is the field that exists to carry this value for S6.
OUTCOME_SELECTED_BASELINE = ("best-single-agent", "strongest-single-agent", "best single agent",
                             "strongest single agent", "best-performing-single", "best baseline")


def truthy(x) -> bool:
    return str(x).strip().lower() in {"true", "y", "yes", "1"}


# Flags that break attributing the measured gain to collaboration itself. Each has a reason:
#   rag/tools-not-in-baseline            plan section 4.2 rule 3, stated explicitly
#   baseline-cited-from-other-paper      no in-paper comparator, so it is not a Type A contrast
#   contamination-suspected              the benchmark may be in training data
#   gold-labels-feed-...-at-inference    label leakage into routing or memory
#   finetuned-on-benchmark-train-split   the arm is trained on the evaluation distribution
#   items-differ-across-arms             the two sides were not scored on the same questions
#   mas-contains-medically-finetuned-member-baseline-does-not   the gain may be the member, not the MAS
DISQUALIFYING = (
    "rag-not-in-baseline", "tools-not-in-baseline", "baseline-cited-from-other-paper",
    "contamination-suspected", "gold-labels-feed-routing-or-memory-at-inference",
    "finetuned-on-benchmark-train-split", "items-differ-across-arms",
    "mas-contains-medically-finetuned-member-baseline-does-not",
)


def parse_attribution(raw) -> tuple:
    """Disqualifying flags present in the cell.

    Substring matching, because extractors wrote prose into this field as well as tokens -- for
    example 'NA (matched protocol: same backbone, no retrieval or tools on either side)'. Splitting on
    the delimiter alone shredded those into fragments. An explicit 'X is NOT applicable' is honoured as
    a negation, since both extractors used that form to say a flag was considered and rejected.
    """
    text = str(raw or "").lower()
    if not text.strip() or text.strip() in {"na", "nr", "none", "-"}:
        return ()
    found = []
    for flag in DISQUALIFYING:
        i = text.find(flag)
        if i < 0:
            continue
        tail = text[i + len(flag): i + len(flag) + 24]
        if "not applicable" in tail or "n/a" in tail:
            continue
        found.append(flag)
    return tuple(found)


@dataclass
class Row:
    """One extracted comparison, with the fields the analysis actually reads."""
    arm: str                 # EA / EB -- which extractor produced it
    batch: str
    cond_id: str
    study_extracted: str     # as written by the extractor (advisory only)
    study: str               # canonical cluster id, joined via report_ids
    records: tuple
    primary: bool
    eg_id: str
    eg_tier: str
    pub_status: str
    delta_acc: float | None
    acc_mas: float | None
    acc_baseline: float | None
    acc_strongest: float | None   # for sensitivity spec S6 only
    R: float | None
    comparison_type: str
    ablated_factor: str
    baseline_selection_level: str
    tie_group_id: str
    match_level: str
    attribution_flag: str
    rag_used: str
    tool_used: str
    baseline_same_access: str
    scale_band: str
    agent_bin: str
    budget_bin: str
    difficulty_level: str
    flags: str
    outcome_polarity: str
    raw: dict = field(repr=False, default_factory=dict)

    @property
    def baseline_selected_on_outcome(self) -> bool:
        cfg = (self.raw.get("baseline_config") or "").lower()
        return any(tok in cfg for tok in OUTCOME_SELECTED_BASELINE)

    @property
    def mechanisms(self) -> tuple:
        """Mechanism flags set on this row, read from the per-flag columns."""
        return tuple(c for c in MECHANISM_COLS if truthy(self.raw.get(c)))

    @property
    def disqualifying_flags(self) -> tuple:
        return parse_attribution(self.attribution_flag)

    @property
    def clean_attribution(self) -> bool:
        """True when nothing in `attribution_flag` breaks attributing the gain to collaboration.

        NOT the same as "the field is empty". Two corrections are built in:

        * `budget-mismatch` does NOT disqualify. Plan section 4.1 records budget and prompt/decoding
          parity "as variables, not as admission gates" -- that was the main relaxation over v1.1.
          Treating it as a gate cost 1,661 rows, and because the two extractors apply it at very
          different rates (one flagged it on 139 of 165 eligible rows, the other on 25 of 202) it
          would also have turned an inter-extractor style difference into a fake effect on the estimate.
        * Flags that run the other way -- the baseline has the stronger model, or retrieval/tools sit
          only in the baseline -- make the comparison CONSERVATIVE. They cannot inflate a MAS gain, so
          excluding them would discard exactly the evidence least likely to be biased in our favour.
        """
        return not self.disqualifying_flags

    @property
    def peer_reviewed(self) -> bool:
        """IN7: preprints enter the main analysis only where published evidence cannot replace them,
        and that determination is per record. The schema records `peer_reviewed` / `preprint`, so this
        is the literal status, not an IN7 ruling. Anything that needs the ruling must read it from the
        IN7 determination file rather than inferring it here."""
        return str(self.pub_status).strip().lower() == "peer_reviewed"


def load_study_map() -> dict:
    if not GROUPS.exists():
        raise SystemExit(f"{GROUPS} missing -- run screening/tools/study_groups.py first")
    with GROUPS.open(encoding="utf-8") as fh:
        return {r["record_id"]: r["study_id"] for r in csv.DictReader(fh) if r.get("study_id")}


def canonical_study(report_ids: str, smap: dict, labelled: str = "") -> tuple[str, tuple, str | None]:
    """Resolve a row's cluster id from its report ids. Returns (study, records, problem).

    `labelled` is the row's own `study_id` cell, used ONLY to break the tie when `report_ids` spans
    several studies. That happens for a real reason: a merge this project made and then reversed.
    An extractor had written `report_ids = "R02761; R02924"` on 31 rows after a merge of SeM-Agents
    and MDTeamGPT that later proved wrong -- author checks showed two studies from one lab, not one
    study (see protocol/failures.md). Reversing the merge left those rows pointing at two studies.
    Preferring the row's own label resolves each row to the paper it was actually read from, without
    rewriting extractor output.
    """
    recs = tuple(sorted(set(RECORD_RE.findall(report_ids or ""))))
    if not recs:
        return "", recs, "no record id in report_ids"
    mapped = {smap[r] for r in recs if r in smap}
    unknown = [r for r in recs if r not in smap]
    if not mapped:
        return "", recs, f"records not in study_groups: {','.join(unknown)}"
    if len(mapped) > 1:
        # Two reports the grouping says are different studies must never share one extracted row.
        if labelled and labelled.strip() in mapped:
            return labelled.strip(), recs, None
        return sorted(mapped)[0], recs, f"row spans {len(mapped)} studies: {','.join(sorted(mapped))}"
    return mapped.pop(), recs, (f"unmapped records: {','.join(unknown)}" if unknown else None)


def load_reconciled() -> tuple[list, list]:
    """Read the reconciled per-study tables -- the single analysis dataset.

    Reconciled studies are NOT mixed with un-reconciled single-arm rows. Falling back to one arm for a
    study that has not been reconciled would silently blend a settled estimate with an unsettled one,
    and the two differ materially: on the first reconciled batch the arms' study medians were +6.30 and
    +7.15 while the reconciled value was +5.61. The caller is told which studies are absent instead.
    """
    smap = load_study_map()
    rows, problems = [], []
    files = sorted(RECONCILED_DIR.glob("ST*.csv")) if RECONCILED_DIR.exists() else []
    for path in files:
        with path.open(newline="", encoding="utf-8") as fh:
            for i, r in enumerate(csv.DictReader(fh), start=2):
                study, recs, problem = canonical_study(r.get("report_ids", ""), smap,
                                                       r.get("study_id", ""))
                if problem:
                    problems.append({"file": f"reconciled/{path.name}", "line": i,
                                     "cond_id": (r.get("cond_id") or "")[:80], "problem": problem})
                rows.append(_row_from(r, arm="RECON", batch=path.stem, study=study, records=recs))
    present = {p.stem for p in files}
    expected = set(smap.values())
    if expected - present:
        problems.append({"file": "reconciled/", "line": 0, "cond_id": "",
                         "problem": f"{len(expected - present)} studies not yet reconciled: "
                                    f"{','.join(sorted(expected - present)[:12])}"
                                    f"{' …' if len(expected - present) > 12 else ''}"})
    return rows, problems


def load_rows(arms=("EA", "EB")) -> tuple[list, list]:
    """Read every batch file. Returns (rows, problems); problems are never silently dropped."""
    smap = load_study_map()
    rows, problems = [], []
    for path in sorted(glob.glob(BATCH_GLOB)):
        p = Path(path)
        arm = p.parent.name
        if arm not in arms:
            continue
        with p.open(newline="", encoding="utf-8") as fh:
            for i, r in enumerate(csv.DictReader(fh), start=2):
                study, recs, problem = canonical_study(r.get("report_ids", ""), smap,
                                                       r.get("study_id", ""))
                if problem:
                    problems.append({"file": f"{arm}/{p.name}", "line": i,
                                     "cond_id": (r.get("cond_id") or "")[:80], "problem": problem})
                rows.append(_row_from(r, arm=arm, batch=p.stem, study=study, records=recs))
    return rows, problems


def _row_from(r: dict, arm: str, batch: str, study: str, records: tuple) -> "Row":
    """Build a Row from one CSV record. Shared by the per-arm and reconciled loaders."""
    if True:
        if True:
            if True:
                return Row(
                    arm=arm, batch=batch, cond_id=r.get("cond_id", ""),
                    study_extracted=r.get("study_id", ""), study=study, records=records,
                    primary=truthy(r.get("primary")), eg_id=r.get("eg_id", ""),
                    eg_tier=(r.get("eg_tier") or "").strip().lower(),
                    pub_status=r.get("pub_status", ""),
                    delta_acc=num(r.get("delta_acc")), acc_mas=num(r.get("acc_mas")),
                    acc_baseline=num(r.get("acc_baseline")),
                    acc_strongest=num(r.get("acc_strongest_single_agent")),
                    R=num(r.get("R")),
                    comparison_type=(r.get("comparison_type") or "").strip().upper(),
                    ablated_factor=(r.get("ablated_factor") or "").strip(),
                    baseline_selection_level=(r.get("baseline_selection_level") or "").strip(),
                    tie_group_id=(r.get("tie_group_id") or "").strip(),
                    match_level=(r.get("match_level") or "").strip().lower(),
                    attribution_flag=r.get("attribution_flag", ""),
                    rag_used=(r.get("rag_used") or "").strip(),
                    tool_used=(r.get("tool_used") or "").strip(),
                    baseline_same_access=(r.get("baseline_same_access") or "").strip(),
                    scale_band=(r.get("scale_band") or "").strip(),
                    agent_bin=(r.get("agent_bin") or "").strip(),
                    budget_bin=(r.get("budget_bin") or "").strip(),
                    difficulty_level=(r.get("difficulty_level") or "").strip(),
                    flags=r.get("flags", ""),
                    outcome_polarity=(r.get("outcome_polarity") or "").strip(),
                    raw=r)


def check_proportion_scale(rows) -> list:
    """Accuracies recorded as 0-1 proportions where the schema requires percent.

    Found on 154 cells across two studies. A proportion-scale `delta_acc` of -0.02 reads as -0.02 pp
    when it means -2.00 pp, so every such row collapses toward zero and lands in the "no important
    difference" band of the MID classification. A real accuracy at or below 1% is not possible in this
    corpus, so the test is unambiguous.
    A single accuracy at or below 1.0 is NOT sufficient evidence of a unit error: genuine sub-chance
    values occur in this corpus when answer extraction fails (one study reported 0.045 with 1052 of
    1273 generations unparseable, and a reconciled row pairs acc_mas 14.41 with acc_baseline 0.95 on a
    10-option benchmark). The discriminator is the ROW's own scale: if `delta_acc` is itself below 1 in
    absolute value while both accuracies are, the row is on the proportion scale; if `delta_acc` is on
    the percent scale, a small accuracy is simply a small percentage.
    """
    out = []
    for r in rows:
        small = [(n, v) for n, v in (("acc_mas", r.acc_mas), ("acc_baseline", r.acc_baseline))
                 if v is not None and 0 < v <= 1.0]
        if not small:
            continue
        both_small = len(small) == 2
        delta_small = r.delta_acc is not None and abs(r.delta_acc) <= 1.0
        if not (both_small and (delta_small or r.delta_acc is None)):
            continue        # percent-scale row with a genuinely tiny accuracy
        for name, v in small:
            out.append({"arm": r.arm, "study": r.study, "field": name, "value": v,
                        "cond_id": r.cond_id[:70]})
    return out


def check_arithmetic(rows, tol=0.15) -> list:
    """delta_acc must equal acc_mas - acc_baseline. A mismatch means one of the three was misread."""
    bad = []
    for r in rows:
        if None in (r.delta_acc, r.acc_mas, r.acc_baseline):
            continue
        if abs((r.acc_mas - r.acc_baseline) - r.delta_acc) > tol:
            bad.append({"arm": r.arm, "cond_id": r.cond_id[:80], "acc_mas": r.acc_mas,
                        "acc_baseline": r.acc_baseline, "delta_acc": r.delta_acc,
                        "implied": round(r.acc_mas - r.acc_baseline, 2)})
    return bad
