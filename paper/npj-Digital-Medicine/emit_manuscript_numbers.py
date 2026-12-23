#!/usr/bin/env python3
"""Emit every number the npj Digital Medicine draft quotes as a LaTeX macro.

Run from anywhere:  python3 paper/npj-Digital-Medicine/emit_manuscript_numbers.py
(emit_included_refs.py should have been run first: it writes refs_included_meta.json, read here.)

Outputs (all in this folder; generated, never edited by hand)
  numbers.tex                     the project's own generator, analysis/emit_numbers.py, with its output
                                  redirected here so that paper/latex/ is left untouched; \\xspace is then
                                  appended to every numeric macro
  numbers_manifest.json           macro -> source, for numbers.tex
  numbers_extra.tex               macros that emit_numbers.py does not emit (\\xspace already included)
  numbers_extra_manifest.json     macro -> source, for numbers_extra.tex
  tables/tab_primary_studies.tex  table body, one row per primary-analysis study
  tables/si_primary_comparisons.csv  every primary row, for Supplementary Table 5 (build_supplementary.py)
  figures/per_study_data.csv      per-study medians for the primary analysis and for S6 (figure data)

Why numbers_extra.tex exists. emit_numbers.py emits the two extraction arms separately
(\\ArmA*, \\ArmB*: extractor EA and extractor EB before reconciliation) but not the reconciled
primary analysis, the sensitivity analyses S1-S9, the unfinalised screening decisions, the
supplementary-search arm of the PRISMA flow, or the cost and reporting-practice summaries. Typing
those figures into prose is the failure mode emit_numbers.py was written to prevent, so they are
emitted here by the same rule: no literal figure in the manuscript.

Conventions that matter for reading the macros
  * R (cost ratio) is extracted on the first metric available for both arms (US dollars, then tokens,
    then calls), so its values are expressed in different units and are summarised per metric only.
    \\RCostMedian mixes the units and must not be quoted.
  * Study-level reporting-practice counts (\\Stud*) count a study when ANY of its primary rows has the
    attribute; row-level counts (\\Rows*) are given beside them.
  * A cell that starts with a missing-value token ("NR", "NA", "not reported", ...) counts as not
    reported however it continues.
  * The GRADE rationales are prose; the figures quoted from them are read out by pattern.

Nothing under analysis/, screening/, search/, protocol/ or paper/latex/ is written or modified.
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import statistics
import subprocess
import sys
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

BACKLOG = ROOT / "screening" / "backlog_2026-12-06"
SUPP = ROOT / "search" / "supplement" / "unlv_2026-10-17" / "results" / "summary.json"
HELD = {"downloaded", "already_present", "manual"}       # full text in hand (same rule as flow_counts.py)
NO_XSPACE = {"ProvisionalBanner"}

WORDS = {"X1": "XOne", "X2": "XTwo", "X3": "XThree", "X4": "XFour", "X5": "XFive", "X6": "XSix",
         "X7": "XSeven", "X8": "XEight", "X9": "XNine", "X10": "XTen", "X11": "XEleven"}
SENS = {f"S{i}": w for i, w in enumerate(
    ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"], start=1)}
NUMWORD = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}
# binding gates of analysis/outputs/exclusion_decomposition.csv -> macro suffix
GATES = {
    "IN7 publication-status gate (preprint)": "Preprint",
    "eg_tier not primary": "TierNotPrimary",
    "no Type A comparison": "NoTypeA",
    "every row carries a disqualifying attribution flag": "Attribution",
    "row-level combination unmet": "RowCombination",
    "match_level not core3/strict": "MatchLevel",
    "baseline selected on the outcome": "BaselineOnOutcome",
}
BENCHMARKS = {"medqa": "MedQA", "medmcqa": "MedMCQA", "mmlu_med": "MMLU-med", "pubmedqa": "PubMedQA",
              "medbullets": "MedBullets", "mmlu_pro": "MMLU-Pro", "cmexam": "CMExam", "cmb": "CMB",
              "mmlu_med6": "MMLU-med"}
# subgroup / level labels of analysis_provisional.json -> macro infix
SUBGROUPS = {
    "模型规模带": {"S1": "ScaleOne", "S2": "ScaleTwo", "S3": "ScaleThree", "S4": "ScaleFour",
                 "S5": "ScaleFive", "S6": "ScaleSix"},
    "代理数档": {"A1": "AgentsOne", "A2": "AgentsTwo", "A3": "AgentsThree", "A4": "AgentsFour",
               "A5": "AgentsFive", "NR": "AgentsNr"},
    "机制主因子": {"m_parallel": "MechParallel", "m_debate": "MechDebate", "m_verify": "MechVerify",
                 "m_role": "MechRole", "m_hier": "MechHier", "m_selfrefine": "MechSelfrefine",
                 "m_hetero": "MechHetero", "m_early_stop": "MechEarlyStop"},
    "难度档": {"NA": "DiffNotStratified",
             "Hard subset (five-level clinician rubric, levels 4-5)": "DiffHardSubset",
             "50 sampled hard questions, hardness criterion not stated": "DiffSampledHard"},
}
# Studies named in the text (letters only in macro names)
STUDY_NAMES = {"ST057": "Mdagents", "ST063": "Medagentboard", "ST065": "Medicalagentsbench"}
# baseline configuration vocabulary (extraction field baseline_config) -> macro infix
BASE_TYPES = {"zero-shot-direct": "ZeroShotDirect", "zero-shot-CoT": "ZeroShotCot",
              "CoT-self-consistency": "CotSelfConsistency", "multi-model-vote-no-exchange": "MultiModelVote",
              "self-refine": "SelfRefine", "single-agent-RAG": "SingleAgentRag",
              "single-agent-tools": "SingleAgentTools", "few-shot-direct": "FewShotDirect"}
MISSING_LOWER = {"na", "nr", "n/a", "none", "null", "nan", "-", "?"}
MISSING_PREFIX = re.compile(r"^(n/?a|nr|none|null|no\b|not\b|unknown|unclear|unreported|-)", re.I)

macros: dict[str, str] = {}
sources: dict[str, str] = {}


def put(name: str, value, source: str) -> None:
    """Register one macro. Letters only, as in emit_numbers.py (TeX forbids digits in macro names)."""
    if not re.fullmatch(r"[A-Za-z]+", name):
        raise ValueError(f"macro name must be letters only: {name}")
    if name in macros:
        raise ValueError(f"macro defined twice: {name}")
    macros[name] = thousands(value)
    sources[name] = source


def need(condition, message: str) -> None:
    """A missing source must stop the build, not silently leave a macro undefined."""
    if not condition:
        raise SystemExit(f"emit_manuscript_numbers: {message}")


def pp_dec(v) -> Decimal:
    """Percentage points rounded half-up to one decimal (the precision printed everywhere).

    Values in analysis_provisional.json carry binary-float tails (3.5149999999999997 for 3.515), so
    they are rounded to 10 decimals before the 1-decimal half-up rounding.
    """
    return Decimal(repr(round(float(v), 10))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def pp(v, signed: bool = True) -> str:
    """Percentage points to one decimal with a math-mode minus; '--' when undefined; zero is '0.0'.

    The minus is written as \\ensuremath{-}: the sn-jnl class does not set up U+2212, and this form
    renders a true minus in text and in tables under pdflatex whatever the input encoding.
    """
    if v is None or v != v:
        return "--"
    d = pp_dec(v)
    if d == 0:
        return "0.0"
    return (f"{d:+.1f}" if signed else f"{d:.1f}").replace("-", "\\ensuremath{-}")


def thousands(v) -> str:
    """Integer counts of 1,000 or more get a thousands separator written {,} (safe in text and math)."""
    s = str(v)
    if re.fullmatch(r"\d{4,}", s):
        return f"{int(s):,}".replace(",", "{,}")
    return s


def read_csv(path: Path) -> list[dict]:
    return list(csv.DictReader(path.open(encoding="utf-8"))) if path.exists() else []


def filled(row, key: str) -> bool:
    """True when an extraction cell carries information (a leading NR/NA/'not reported' means it does not)."""
    v = str(row.raw.get(key, "")).strip()
    return v != "" and v.lower() not in MISSING_LOWER and not MISSING_PREFIX.match(v)


def truthy_cell(row, key: str) -> bool:
    return str(row.raw.get(key, "")).strip().upper() in {"TRUE", "YES", "Y", "1"}


def n_runs(row) -> int | None:
    m = re.match(r"\s*(\d+)", str(row.raw.get("n_runs", "")))
    return int(m.group(1)) if m else None


def yesno(v) -> str:
    return "n/a" if v is None else ("yes" if v else "no")


def write_tex(path: Path, manifest: Path, header: str) -> None:
    with path.open("w", encoding="utf-8") as fh:
        fh.write(header)
        for k in sorted(macros):
            tail = "" if k in NO_XSPACE else "\\xspace"
            fh.write(f"\\newcommand{{\\{k}}}{{{macros[k]}{tail}}}%  <- {sources[k]}\n")
    manifest.write_text(json.dumps({k: {"value": macros[k], "source": sources[k]}
                                    for k in sorted(macros)}, ensure_ascii=False, indent=2),
                        encoding="utf-8")


def add_xspace_to_numbers_tex(path: Path) -> None:
    """Append \\xspace to every macro the project's generator wrote, so that `\\Macro word` keeps its space."""
    out = []
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^(\\newcommand\{\\(\w+)\}\{)(.*)(\}%  <- .*)$", line)
        if m and m.group(2) not in NO_XSPACE:
            line = f"{m.group(1)}{m.group(3)}\\xspace{m.group(4)}"
        out.append(line)
    path.write_text("\n".join(out), encoding="utf-8")


def flow_boxes() -> dict:
    r = subprocess.run([sys.executable, str(ROOT / "analysis" / "flow_counts.py"), "--json"],
                       capture_output=True, text=True, cwd=ROOT, timeout=180)
    need(r.returncode == 0 and r.stdout.strip(), "analysis/flow_counts.py --json produced no output")
    return json.loads(r.stdout)["boxes"]


def main() -> None:
    # ---- 1. the project's own macros, regenerated here (paper/latex/ untouched) ----------------
    spec = importlib.util.spec_from_file_location("emit_numbers", ROOT / "analysis" / "emit_numbers.py")
    en = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(en)
    en.OUT_TEX = HERE / "numbers.tex"
    en.MANIFEST = HERE / "numbers_manifest.json"
    # Same precision rules as the macros below, applied when emit_numbers.py registers a value (its file
    # is not modified): signed two-decimal percentage points ("+.2f") become one decimal, and integer
    # counts of 1,000 or more get the {,} separator.
    en_put = en.put

    def en_put_precision(name, value, source, fmt=None):
        if fmt == "+.2f" and isinstance(value, (int, float)):
            value, fmt = pp(value), None
        en_put(name, value, source, fmt)
        en.macros[name] = thousands(en.macros[name])
    en.put = en_put_precision
    en.main()
    add_xspace_to_numbers_tex(en.OUT_TEX)
    existing = set(json.loads(en.MANIFEST.read_text(encoding="utf-8")))

    sys.path.insert(0, str(ROOT / "analysis"))
    sys.path.insert(0, str(ROOT / "screening" / "tools"))
    from lib.dataset import load_reconciled                                 # noqa: E402
    from lib.estimators import collapse_ties                                 # noqa: E402
    from lib.selection import coi_studies, highest_baseline, primary_spec    # noqa: E402
    from screen_tools import cohen_kappa                                     # noqa: E402
    from lib.estimators import MID as MID_VALUE                                # noqa: E402
    MID_V = MID_VALUE

    s3_final = read_csv(ROOT / "screening" / "S3" / "S3_final.csv")
    s3_merged = read_csv(ROOT / "screening" / "S3" / "S3_merged.csv")
    groups = read_csv(ROOT / "screening" / "S3" / "study_groups.csv")
    need(s3_final and s3_merged and groups, "screening/S3 tables are missing")
    sg_include = {r["record_id"] for r in s3_final if r.get("include") == "True"}
    settled_ids = {r["record_id"] for r in s3_final}
    study_of_record = {g["record_id"]: g["study_id"] for g in groups}
    all_studies = set(study_of_record.values())
    status = {r["record_id"]: (r.get("pub_status") or "").strip() for r in s3_final}

    # ---- 2. main arm: settled and unsettled decisions, exclusion codes, publication status ------
    b = flow_boxes()
    decided, assessed = b.get("s3_assessed_decided"), b.get("reports_assessed")
    need(decided is not None and assessed is not None, "flow counts for the full-text stage are missing")
    put("FlowDecided", decided, "analysis/flow_counts.py (rows of S3_final.csv: decisions settled)")
    put("FlowExcludedReports", b["s3_excluded_reports"], "analysis/flow_counts.py")
    put("FlowSTwoScreened", b["s2_abstract_screened"], "analysis/flow_counts.py (records screened by title and abstract)")
    put("FlowSOneAdvanced", b["s1_advanced"], "analysis/flow_counts.py")
    put("FlowPendingDecisions", max(assessed - decided, 0),
        "derived: flow_counts reports_assessed minus s3_assessed_decided (dual-reviewed, decision not settled)")
    codes = b.get("s3_exclusion_reasons") or {}
    for code in WORDS.values():
        put(f"FlowExcl{code}", next((n for c, n in codes.items() if WORDS[c] == code), 0),
            "analysis/flow_counts.py (S3_final.csv, settled reports only)")
    pub = Counter(status.get(r["record_id"], "") for r in s3_final if r.get("include") == "True")
    put("IncPublished", pub["published"], "screening/S3/S3_final.csv (pub_status of included reports)")
    put("IncPreprint", pub["preprint"], "screening/S3/S3_final.csv (pub_status of included reports)")
    put("IncPubUnknown", pub[""], "screening/S3/S3_final.csv (included reports with blank pub_status)")

    # Reviewer disagreements in the main arm: which are settled (appear in S3_final.csv) and which wait.
    dis = [r for r in s3_merged if r["RA"] != r["RB"]]
    cod = [r for r in s3_merged if r["RA"] == r["RB"] and (r.get("RA_code") or "") != (r.get("RB_code") or "")]
    put("DisagreementsSThree", len(dis), "screening/S3/S3_merged.csv (reviewers' decisions differ)")
    put("DisagreementsSettled", sum(r["record_id"] in settled_ids for r in dis),
        "screening/S3/S3_merged.csv x S3_final.csv (settled)")
    put("DisagreementsPending", sum(r["record_id"] not in settled_ids for r in dis),
        "screening/S3/S3_merged.csv x S3_final.csv (not settled)")
    put("CodeConflictsSThree", len(cod), "screening/S3/S3_merged.csv (same decision, different reason code)")
    put("CodeConflictsSettled", sum(r["record_id"] in settled_ids for r in cod),
        "screening/S3/S3_merged.csv x S3_final.csv (settled)")
    put("CodeConflictsPending", sum(r["record_id"] not in settled_ids for r in cod),
        "screening/S3/S3_merged.csv x S3_final.csv (not settled)")

    # ARB spot-check samples drawn at each stage (seed 20260925); judgements pending.
    for tag, rel in (("SpotSOneMain", "screening/S1/arb_spotcheck_S1.csv"),
                     ("SpotSTwoMain", "screening/S2/arb_spotcheck_S2.csv"),
                     ("SpotSTwoBMain", "screening/S2b/arb_spotcheck_S2b.csv"),
                     ("SpotSOneBacklog", "screening/backlog_2026-12-06/S1/arb_spotcheck_S1.csv"),
                     ("SpotSTwoBacklog", "screening/backlog_2026-12-06/S2/arb_spotcheck_S2.csv")):
        drawn = read_csv(ROOT / rel)
        if drawn:
            put(tag, len(drawn), rel + " (sample drawn)")
            put(tag + "Judged", sum(1 for r in drawn if (r.get("arb_decision") or "").strip()), rel + " (arb_decision filled)")

    # OpenAlex title search for peer-reviewed versions of the non-published included records (E-039),
    # counted separately for the two screening arms.
    ppc = read_csv(ROOT / "screening" / "S3" / "preprint_published_check.csv")
    for pool, tag in (("main", "Main"), ("backlog", "Backlog")):
        rows_p = [r for r in ppc if r.get("pool") == pool]
        hit = Counter(r.get("hit", "").strip() for r in rows_p)
        put(f"NonPublished{tag}", len(rows_p), f"screening/S3/preprint_published_check.csv (pool = {pool})")
        put(f"PreprintPubCandidates{tag}", hit["PUBLISHED?"],
            f"screening/S3/preprint_published_check.csv (pool = {pool}; candidate peer-reviewed version found, unverified)")
        put(f"PreprintNoVersion{tag}", hit["none"],
            f"screening/S3/preprint_published_check.csv (pool = {pool}; no version found)")

    # ---- 3. inter-reviewer agreement -----------------------------------------------------------
    for tag, rel in (("KappaSOneMain", "screening/S1/S1_merged.csv"),
                     ("KappaSTwoBMain", "screening/S2b/S2b_merged.csv"),
                     ("KappaSOneBacklog", "screening/backlog_2026-12-06/S1/S1_merged.csv"),
                     ("KappaSTwoBacklog", "screening/backlog_2026-12-06/S2/S2_merged.csv")):
        merged = read_csv(ROOT / rel)
        if merged:
            adv = lambda v: str(v).strip().lower() in {"yes", "maybe", "true"}      # noqa: E731
            k = cohen_kappa([adv(r["RA"]) for r in merged], [adv(r["RB"]) for r in merged])
            put(tag, f"{k['kappa']:.2f}", rel + " (cohen_kappa on the advance decision)")
            put(tag + "N", k["n"], rel)
            put(tag + "Po", f"{k['po']:.2f}", rel + " (observed agreement)")
    agree = ROOT / "screening" / "S3" / "S3_agreement.json"
    need(agree.exists(), "screening/S3/S3_agreement.json is missing")
    a = json.loads(agree.read_text(encoding="utf-8"))
    put("KappaSThreeMain", f"{a['overall']['kappa']:.2f}", "screening/S3/S3_agreement.json (overall)")
    put("KappaSThreeMainN", a["overall"]["n"], "screening/S3/S3_agreement.json (reports judged by both reviewers)")
    put("KappaSThreeMainPo", f"{a['overall']['po']:.2f}", "screening/S3/S3_agreement.json (observed agreement)")
    kb = [v["kappa"] for v in a.get("per_batch", {}).values()]
    put("KappaSThreeBatchMin", f"{min(kb):.2f}", "screening/S3/S3_agreement.json (per_batch)")
    put("KappaSThreeBatchMax", f"{max(kb):.2f}", "screening/S3/S3_agreement.json (per_batch)")
    # Calibration sets judged by both reviewers before full screening.
    for tag, fa, fb in (("CalibSOne", "screening/calibration/RA_S1.csv", "screening/calibration/RB_S1.csv"),
                        ("CalibSTwo", "screening/calibration/RA_S2.csv", "screening/calibration/RB_S2.csv"),
                        ("CalibSThree", "screening/S3/calibration/RA.csv", "screening/S3/calibration/RB.csv")):
        da, db = read_csv(ROOT / fa), read_csv(ROOT / fb)
        if da and db:
            pos = lambda v: str(v).strip().lower() in {"yes", "maybe", "include"}      # noqa: E731
            ka = {r["record_id"]: pos(r["decision"]) for r in da}
            kb_ = {r["record_id"]: pos(r["decision"]) for r in db}
            common = sorted(set(ka) & set(kb_))
            k = cohen_kappa([ka[x] for x in common], [kb_[x] for x in common])
            put(f"{tag}Kappa", f"{k['kappa']:.2f}", f"{fa} + {fb} (cohen_kappa)")
            put(f"{tag}N", k["n"], f"{fa} + {fb}")
    k2 = json.loads((ROOT / "screening" / "S2" / "S2_stats.json").read_text(encoding="utf-8"))["kappa_overall"]
    put("KappaSTwo", f"{k2['kappa']:.2f}", "screening/S2/S2_stats.json")
    put("KappaSTwoN", k2["n"], "screening/S2/S2_stats.json")
    put("KappaSTwoPo", f"{k2['po']:.2f}", "screening/S2/S2_stats.json (observed agreement)")

    # ---- 4. amendment log and conflicts of interest ---------------------------------------------
    am = read_csv(ROOT / "protocol" / "amendments.csv")
    need(am, "protocol/amendments.csv is missing")
    put("AmendmentsTotal", len(am), "protocol/amendments.csv")
    put("AmendmentsSeriesA", sum(1 for r in am if r["amendment_id"].startswith("A-")),
        "protocol/amendments.csv (identifiers starting with A-)")
    put("AmendmentsSeriesAm", sum(1 for r in am if r["amendment_id"].startswith("AM-")),
        "protocol/amendments.csv (identifiers starting with AM-)")
    inc_coi = read_csv(ROOT / "protocol" / "included_study_coi.csv")
    put("IncludedStudyCoi", len({r.get("study_id") for r in inc_coi}), "protocol/included_study_coi.csv (distinct studies)")

    # ---- 5. risk of bias -----------------------------------------------------------------------
    rob = {}
    for f in sorted((ROOT / "protocol").glob("rob_final_batch*.csv")):
        for r in read_csv(f):
            if r.get("study_id"):
                rob[r["study_id"]] = r
    need(rob, "protocol/rob_final_batch*.csv are missing")
    rated_all = {s: r for s, r in rob.items() if s in all_studies}
    put("RoBUnratedStudies", len(all_studies - set(rated_all)), "derived: included studies without a settled rating")
    rob_levels = (("high", "High"), ("some concerns", "Some"), ("low", "Low"))

    # ---- 6. supplementary search and OpenAlex: the second arm of the flow -----------------------
    need(SUPP.exists(), f"{SUPP} is missing")
    s = json.loads(SUPP.read_text(encoding="utf-8"))
    per = s["records_per_source"]
    put("SuppEmbaseExported", per["embase"] + per["embase_trials"], "search/supplement/.../results/summary.json")
    put("SuppScopusExported", per["scopus"], "search/supplement/.../results/summary.json")
    put("SuppWosExported", per["wos"], "search/supplement/.../results/summary.json")
    put("SuppExportedTotal", s["records_total"], "search/supplement/.../results/summary.json")
    put("SuppUniqueClusters", s["unique_clusters"], "search/supplement/.../results/summary.json")
    st = s["status_counts"]
    put("SuppAlreadyInPool", st["in_pool"], "search/supplement/.../results/summary.json (status in_pool)")
    put("SuppNewClusters", st.get("new", 0) + st.get("openalex_v3_only", 0),
        "search/supplement/.../results/summary.json (status new + openalex_v3_only)")
    gap = s.get("openalex_v3_gap", {})
    put("OpenAlexVThreeRecords", gap.get("openalex_v3_records"), "search/supplement/.../results/summary.json (openalex_v3_gap)")
    put("OpenAlexVThreeNew", gap.get("match_nothing_in_screened_pool"), "search/supplement/.../results/summary.json (openalex_v3_gap)")
    sent = s.get("sentinel_retrieved") or {}
    put("SentinelN", len(sent), "search/supplement/.../results/summary.json (sentinel_retrieved)")
    put("SentinelSuppRetrieved", sum(1 for d in sent.values() if any(v == "Y" for v in d.values())),
        "search/supplement/.../results/summary.json (sentinel found in at least one supplementary database)")
    main_sent = read_csv(ROOT / "search" / "sentinel-recall_v3.csv")
    put("SentinelMainRetrieved", sum(1 for r in main_sent if r.get("retrieved_any", "").strip().upper().startswith("Y")),
        "search/sentinel-recall_v3.csv (retrieved_any)")
    log = read_csv(ROOT / "search" / "search-log.csv")
    need(log, "search/search-log.csv is missing")
    hits = {r["db"]: r for r in log if r["run_type"] == "supplement"}
    put("SuppScopusReported", hits["scopus"]["hits_reported"], "search/search-log.csv (scopus_supplement_20261206T1215)")
    put("SuppCochraneHits", hits["cochrane"]["hits_reported"], "search/search-log.csv (cochrane_supplement_20261206T1230; not exported)")

    # Records retrieved per source (table of information sources) and per-benchmark citation counts.
    dev = [r for r in log if r["run_type"] == "dev" and r["db"] != "s2_citations"]
    per_source = {}
    for macro, db in (("SrcPubMed", "pubmed"), ("SrcEuropePmc", "europepmc"), ("SrcArxiv", "arxiv"),
                      ("SrcSemanticScholar", "s2"), ("SrcIeee", "ieee"), ("SrcAcm", "acm"),
                      ("SrcCnki", "cnki"), ("SrcOpenAlex", "openalex")):
        runs = sorted((r for r in dev if r["db"] == db), key=lambda r: r["query_date"] + r["strategy_file"])
        if runs:
            per_source[macro] = int(runs[-1]["records_saved"] or 0)
            put(macro, per_source[macro], f"search/search-log.csv ({runs[-1]['run_id']}, {runs[-1]['strategy_file']})")
    put("SrcMainDatabases", sum(v for k, v in per_source.items() if k != "SrcOpenAlex"),
        "derived: the seven sources searched on 2026-09-25 (OpenAlex excluded; it entered the supplementary arm)")
    cit = [r for r in log if r["db"] == "s2_citations"]
    put("SrcCitations", cit[-1]["records_saved"], f"search/search-log.csv ({cit[-1]['run_id']})")
    per_c = json.loads(cit[-1]["notes"])
    for name, macro in (("MedQA", "CitMedQA"), ("PubMedQA", "CitPubMedQA"), ("MedMCQA", "CitMedMCQA"),
                        ("MedXpertQA", "CitMedXpertQA"),
                        ("MedBullets/JAMA Clinical Challenge", "CitMedBullets"), ("CMB", "CitCMB"),
                        ("CMExam", "CitCMExam"), ("MedExQA", "CitMedExQA"), ("HEAD-QA", "CitHeadQA")):
        if name in per_c:
            put(macro, per_c[name], f"search/search-log.csv ({cit[-1]['run_id']} notes: citing records of {name})")
    put("CitBenchmarks", len(per_c), f"search/search-log.csv ({cit[-1]['run_id']} notes: benchmark papers chased)")
    put("SuppEmbaseExportedLog", hits["embase"]["records_saved"], "search/search-log.csv (embase_supplement_20261206T1155)")
    put("SuppWosExportedLog", hits["wos"]["records_saved"], "search/search-log.csv (wos_supplement_20261206T1220)")
    for macro, rel in (("ReviewsFlaggedMain", "screening/S2/reviews_for_citation_chasing.csv"),
                       ("ReviewsFlaggedBacklog", "screening/backlog_2026-12-06/S2/reviews_for_citation_chasing.csv")):
        f = read_csv(ROOT / rel)
        if f:
            put(macro, len(f), rel)

    pool_summary = BACKLOG / "pool_summary.json"
    need(pool_summary.exists(), "screening/backlog_2026-12-06/pool_summary.json is missing")
    ps = json.loads(pool_summary.read_text(encoding="utf-8"))
    src = "screening/backlog_2026-12-06/"
    put("BacklogItemsIn", sum(ps["items_in"].values()), src + "pool_summary.json (items_in)")
    put("BacklogRecords", ps["clusters"], src + "pool_summary.json (clusters)")
    supp_route = int(gap.get("openalex_v3_records") or 0) + int(s["records_total"])
    put("SuppRouteIdentified", supp_route, "derived: OpenAlex v3 records + exported supplementary-search records")
    put("SuppRouteRemoved", supp_route - int(ps["clusters"]),
        "derived: identified records of the supplementary arm minus the backlog clusters")
    s1 = read_csv(BACKLOG / "S1" / "S1_merged.csv")
    adv1 = [r for r in s1 if r["advance"] == "True"]
    put("BacklogCarriedOver", ps["clusters"] - len(s1), "derived: pool clusters minus S1 rows")
    # The carried-over records keep the decision of the main-search record they duplicate (Fig. 1).
    carry = [r for r in read_csv(BACKLOG / "near_matches_decisions.csv") if r.get("decision") == "same_report_carry_over"]
    need(len(carry) == ps["clusters"] - len(s1), "near_matches_decisions.csv carry-overs do not match clusters minus S1 rows")
    main_included = {r["record_id"] for r in s3_merged if r.get("include") == "True"} | sg_include
    put("BacklogCarriedOverIncluded", sum(1 for r in carry if r["pool_record_id"] in main_included),
        src + "near_matches_decisions.csv (carried-over records whose main-search record was included)")
    put("BacklogScreened", len(s1), src + "S1/S1_merged.csv")
    put("BacklogSOneExcluded", len(s1) - len(adv1), src + "S1/S1_merged.csv")
    s2 = read_csv(BACKLOG / "S2" / "S2_merged.csv")
    adv2 = [r for r in s2 if r["advance"] == "True"]
    put("BacklogSTwoScreened", len(s2), src + "S2/S2_merged.csv")
    put("BacklogSTwoExcluded", len(s2) - len(adv2), src + "S2/S2_merged.csv")
    idx = read_csv(BACKLOG / "S3" / "fulltext_index.csv")
    put("BacklogSought", len(idx), src + "S3/fulltext_index.csv")
    put("BacklogNotRetrieved", sum(1 for r in idx if r["status"] not in HELD), src + "S3/fulltext_index.csv")
    with_text = sum(1 for r in idx if r["status"] in HELD)
    put("BacklogAssessed", with_text, src + "S3/fulltext_index.csv")
    s3 = read_csv(BACKLOG / "S3" / "S3_merged.csv")
    inc = [r for r in s3 if r.get("include") == "True"]
    put("BacklogDecided", len(s3), src + "S3/S3_merged.csv (dual-reviewed)")
    put("BacklogIncludedReports", len(inc), src + "S3/S3_merged.csv")
    put("BacklogExcludedReports", len(s3) - len(inc), src + "S3/S3_merged.csv")
    put("BacklogPendingDecisions", max(with_text - len(s3), 0),
        "derived: full texts in hand minus reports dual-reviewed (not yet dual-reviewed)")
    bcodes = Counter(r.get("reason_code", "") for r in s3 if r.get("include") != "True")
    for code in WORDS.values():
        put(f"BacklogExcl{code}", next((n for c, n in bcodes.items() if WORDS.get(c) == code), 0), src + "S3/S3_merged.csv")
    put("BacklogExclUncoded", bcodes[""], src + "S3/S3_merged.csv (excluded reports whose agreed code was still blank)")
    bpub = Counter(r.get("pub_status", "").strip() for r in inc)
    put("BacklogIncPublished", bpub["published"], src + "S3/S3_merged.csv (pub_status of included reports)")
    put("BacklogIncPreprint", bpub["preprint"], src + "S3/S3_merged.csv (pub_status of included reports)")
    ba = json.loads((BACKLOG / "S3" / "S3_agreement.json").read_text(encoding="utf-8"))
    put("KappaSThreeBacklog", f"{ba['overall']['kappa']:.2f}", src + "S3/S3_agreement.json (overall)")

    # ---- 7. reconciled primary analysis and sensitivity analyses S1-S9 --------------------------
    prov = ROOT / "analysis" / "outputs" / "analysis_provisional.json"
    need(prov.exists(), "analysis/outputs/analysis_provisional.json is missing")
    rec = json.loads(prov.read_text(encoding="utf-8"))["arms"]["reconciled"]
    src = "analysis/outputs/analysis_provisional.json (arms.reconciled.main)"
    m = rec["main"]
    put("MainK", m["k"], src)
    put("MainN", m["n"], src)
    put("MainMedian", pp(m["median"]), src)
    put("MainQOne", pp(m["q1"]), src)
    put("MainQThree", pp(m["q3"]), src)
    put("MainStudyMedian", pp(m["study_median"]), src)
    put("MainCIlo", pp(m["ci_lo"]), src)
    put("MainCIhi", pp(m["ci_hi"]), src)
    put("MainNegRows", m["n_negative"], src)
    put("MainNegStudies", m["studies_negative"], src)
    put("MainAtMID", m["n_at_least_mid"], src)
    put("MainPctAtMID", round(100 * m["n_at_least_mid"] / m["n"]), src)
    put("MainCIWidth", pp(pp_dec(m["ci_hi"]) - pp_dec(m["ci_lo"]), signed=False),
        "derived: MainCIhi minus MainCIlo (difference of the printed bounds)")
    robust_n = not_robust_n = 0
    for s_ in rec.get("sensitivity", []):
        tag = SENS.get(s_["label"].split()[0])
        if not tag:
            continue
        src_s = f"analysis/outputs/analysis_provisional.json (arms.reconciled.sensitivity: {s_['label']})"
        name = f"Sens{tag}"
        put(f"{name}K", s_["k"], src_s)
        put(f"{name}N", s_["n"], src_s)
        put(f"{name}Median", pp(s_.get("median")), src_s)
        put(f"{name}StudyMedian", pp(s_.get("study_median")), src_s)
        put(f"{name}CIlo", pp(s_.get("ci_lo")), src_s)
        put(f"{name}CIhi", pp(s_.get("ci_hi")), src_s)
        put(f"{name}Shift", pp(s_.get("shift")), src_s)
        put(f"{name}ShiftAbs", pp(abs(s_["shift"]) if s_.get("shift") is not None else None, signed=False), src_s)
        put(f"{name}Robust", yesno(s_.get("robust")), src_s)
        robust_n += s_.get("robust") is True
        not_robust_n += s_.get("robust") is False
    put("SensRobustCount", robust_n, "analysis/outputs/analysis_provisional.json (sensitivity analyses judged robust)")
    put("SensNotRobustCount", not_robust_n, "analysis/outputs/analysis_provisional.json (sensitivity analyses judged not robust)")
    put("SensComputableCount", robust_n + not_robust_n, "analysis/outputs/analysis_provisional.json (computable sensitivity analyses)")

    # ---- 8. studies gated out of the primary synthesis (PRISMA item 16b) ------------------------
    exd = read_csv(ROOT / "analysis" / "outputs" / "exclusion_decomposition.csv")
    need(exd, "analysis/outputs/exclusion_decomposition.csv is missing")
    src = "analysis/outputs/exclusion_decomposition.csv"
    st_c = Counter(r["status"] for r in exd)
    put("ExdecStudies", len(exd), src)
    put("ExdecInPrimary", st_c["in_primary_analysis"], src)
    put("ExdecExcludedWithComparator", st_c["excluded_with_comparator"], src)
    put("ExdecNoPairedValue", st_c["no_paired_comparator_value"], src)
    g = Counter(r["binding_gate"] for r in exd if r["binding_gate"])
    for gate, name in GATES.items():
        put(f"Gate{name}", g[gate], src + " (binding_gate)")
    put("ExdecPending", len(all_studies - {r["study_id"] for r in exd}),
        "derived: included studies (study_groups.csv) without a decomposition row; they await extraction")
    put("RobRatedTotal", len(rated_all),
        "derived: included studies with a settled risk-of-bias rating (protocol/rob_final_batch*.csv)")

    # ---- 9. descriptive subgroups; a level with no comparisons is emitted as zero -------------
    seen = set()
    for s_ in rec.get("subgroups", []):
        name = SUBGROUPS.get(s_["subgroup"], {}).get(s_["level"])
        if not name:
            continue
        seen.add(name)
        src_s = f"analysis/outputs/analysis_provisional.json (arms.reconciled.subgroups: {s_['subgroup']} / {s_['level']})"
        for field, suffix in (("k", "K"), ("n", "N"), ("median", "Median"), ("study_median", "StudyMedian"),
                              ("ci_lo", "CIlo"), ("ci_hi", "CIhi")):
            put(f"Subg{name}{suffix}", s_[field] if field in ("k", "n") else pp(s_[field]), src_s)
    for levels in SUBGROUPS.values():
        for name in levels.values():
            if name not in seen:
                put(f"Subg{name}K", 0, "analysis/outputs/analysis_provisional.json (level absent from the primary comparisons)")
                put(f"Subg{name}N", 0, "analysis/outputs/analysis_provisional.json (level absent from the primary comparisons)")

    # ---- 10. figures quoted inside the GRADE rationales -----------------------------------------
    gp = ROOT / "analysis" / "outputs" / "grade_reconciled.json"
    need(gp.exists(), "analysis/outputs/grade_reconciled.json is missing")
    da = json.loads(gp.read_text(encoding="utf-8")).get("delta_acc") or {}
    need(da, "grade_reconciled.json has no delta_acc block")
    src_g = "analysis/outputs/grade_reconciled.json"
    put("GradeStart", da["start"], src_g)
    dims = da["dims"]
    for zh, en in (("偏倚风险", "Risk"), ("不一致性", "Inconsistency"), ("间接性", "Indirectness"),
                   ("不精确性", "Imprecision"), ("发表偏倚", "Publication")):
        put(f"GradeDown{en}", dims[zh]["down"], src_g + f" (dims.{zh}.down)")
        put(f"GradeDown{en}Label", "0" if dims[zh]["down"] == 0 else f"$-${dims[zh]['down']}",
            src_g + f" (dims.{zh}.down, as printed in the table)")
    why = {zh: dims[zh]["why"] for zh in dims}
    m_ = re.search(r"(\d+)/(\d+) = (\d+)%", why["偏倚风险"])
    need(m_, "risk-of-bias rationale did not match its pattern")
    put("GradeRiskHighRows", m_.group(1), src_g)
    put("GradeRiskAllRows", m_.group(2), src_g)
    put("GradeRiskHighPct", m_.group(3), src_g)
    m_ = re.search(r"负 (\d+)/(\d+) = (\d+)%", why["不一致性"])
    n2 = re.search(r"IQR ([\d.]+) pp", why["不一致性"])
    need(m_ and n2, "inconsistency rationale did not match its pattern")
    put("GradeIncNegStudies", m_.group(1), src_g)
    put("GradeIncStudies", m_.group(2), src_g)
    put("GradeIncNegPct", m_.group(3), src_g)
    # Printed as the difference of the printed quartiles (MainQThree - MainQOne), so that a reader who
    # subtracts gets the same figure; the rationale's unrounded width must agree within rounding.
    iqr_printed = pp_dec(m["q3"]) - pp_dec(m["q1"])
    need(abs(float(iqr_printed) - float(n2.group(1))) <= 0.1,
         "GRADE inconsistency IQR differs from MainQThree - MainQOne beyond rounding")
    put("GradeIncIqr", pp(iqr_printed, signed=False), src_g + " (as MainQThree minus MainQOne, one decimal)")
    m_ = re.search(r"evidence-map 占 (\d+)%", why["间接性"])
    if m_:
        put("GradeEvidenceMapPct", m_.group(1), src_g)
    m_ = re.search(r"占 (\d+(?:\.\d+)%)", why["发表偏倚"])
    n2 = re.search(r"(\d+)/(\d+)", why["发表偏倚"])
    need(m_ and n2, "publication-bias rationale did not match its pattern")
    put("GradePubNamedPct", m_.group(1).rstrip("%"), src_g + " (as entered in the rationale; measured 2026-10-02)")
    put("GradePubNamedN", n2.group(1), src_g + " (as entered in the rationale; measured 2026-10-02)")
    put("GradePubNamedD", n2.group(2), src_g + " (as entered in the rationale; measured 2026-10-02)")
    m_ = re.search(r"已发表 ([+\-−]?[\d.]+) pp 与预印本 ([+\-−]?[\d.]+) pp 相差 ([\d.]+)", why["发表偏倚"])
    need(m_, "published-vs-preprint rationale did not match its pattern")

    def signed(v: str) -> str:  # same sign style and precision as the other pp macros
        return pp(float(v.replace("−", "-")))
    put("GradePubPublishedMedian", signed(m_.group(1)), src_g)
    put("GradePubPreprintMedian", signed(m_.group(2)), src_g)
    put("GradePubGap", pp(float(m_.group(3)), signed=False), src_g)

    # The same benchmark-naming gap, measured on the current corpus by the project's own script
    # (read-only: it prints and writes nothing). analysis/grade.py falls back to a hard-coded earlier
    # value because the JSON output does not exist, so both figures are kept and labelled.
    r_ = subprocess.run([sys.executable, "-I", str(ROOT / "analysis" / "benchmark_mention_vs_use.py")],
                        capture_output=True, text=True, cwd=ROOT, timeout=180)
    m_a = re.search(r"范围内基准名的:\s*(\d+)", r_.stdout)
    m_b = re.search(r"X2[^\n:]*:\s*(\d+)", r_.stdout)
    need(m_a and m_b, "could not read the output of analysis/benchmark_mention_vs_use.py")
    put("BenchNamedMention", int(m_a.group(1)), "analysis/benchmark_mention_vs_use.py (screened reports with full text that name an in-scope benchmark)")
    put("BenchNamedXTwo", int(m_b.group(1)), "analysis/benchmark_mention_vs_use.py (of those, excluded with code X2)")
    put("BenchNamedXTwoPct", f"{100 * int(m_b.group(1)) / int(m_a.group(1)):.1f}",
        "analysis/benchmark_mention_vs_use.py (X2 share of reports naming an in-scope benchmark)")

    # ---- 11. primary rows: cost, reporting practice, evaluation groups, per-study table ----------
    rec_rows, _ = load_reconciled()
    p_rows = [r for r in rec_rows if primary_spec(r)]
    need(p_rows, "no primary rows in the reconciled table")
    src_c = "extraction/v2/reconciled/ST*.csv via lib.dataset.load_reconciled + primary_spec"
    studies = {r.study for r in p_rows}
    bys: dict[str, list] = {}
    for r in p_rows:
        bys.setdefault(r.study, []).append(r)
    put("RowsPrimary", len(p_rows), src_c + " (rows before tied comparisons are collapsed)")
    put("RowsStudies", len(studies), src_c)
    r_rows = [r for r in p_rows if r.R is not None]
    put("RowsR", len(r_rows), src_c + " (R not None)")
    put("RowsRPct", round(100 * len(r_rows) / len(p_rows)), src_c)
    put("StudR", len({r.study for r in r_rows}), src_c + " (any cost metric)")
    derived = [r for r in r_rows if "derived" in (r.raw.get("cost_source") or "").lower()]
    put("RowsRDerived", len(derived), src_c + " (cost_source derived-from-architecture)")
    put("StudRDerived", len({r.study for r in derived}), src_c + " (studies with any derived R row)")
    # R is computed on the first metric available to both arms (schema: USD, then tokens, then calls), so
    # its values are expressed in different units. They are summarised per metric only.
    for metric, tag_m in (("usd", "Usd"), ("tokens", "Tokens"), ("calls", "Calls")):
        m_rows = [r for r in r_rows if (r.raw.get("cost_metric_used") or "") == metric]
        put(f"RowsR{tag_m}", len(m_rows), src_c + f" (cost_metric_used = {metric})")
        put(f"StudR{tag_m}", len({r.study for r in m_rows}), src_c + f" (studies with cost_metric_used = {metric})")
        if m_rows:
            put(f"R{tag_m}Median", f"{statistics.median(r.R for r in m_rows):.2f}", src_c + f" (median R, {metric} metric only)")
    put("RowsRDerivedCalls", sum(1 for r in derived if (r.raw.get("cost_metric_used") or "") == "calls"),
        src_c + " (derived rows on the calls metric)")
    put("RowsCostAny", sum(1 for r in p_rows if filled(r, "cost_source")), src_c)
    put("StudCostAny", len({r.study for r in p_rows if filled(r, "cost_source")}), src_c)

    multi = [r for r in p_rows if (n_runs(r) or 0) >= 2]
    put("RowsMultiRun", len(multi), src_c + " (n_runs >= 2)")
    put("RowsSingleRun", sum(1 for r in p_rows if n_runs(r) == 1), src_c + " (n_runs = 1)")
    put("RowsRunsNR", sum(1 for r in p_rows if n_runs(r) is None), src_c + " (n_runs not reported)")
    put("StudMultiRun", len({r.study for r in multi}), src_c + " (studies with any n_runs >= 2 row)")
    seeded = [r for r in p_rows if filled(r, "seed")]
    put("StudSeedStated", len({r.study for r in seeded}), src_c + " (studies with any row stating a seed)")
    unc = [r for r in p_rows if filled(r, "sd_or_ci")]
    put("RowsUncertainty", len(unc), src_c + " (sd_or_ci filled)")
    put("StudUncertainty", len({r.study for r in unc}), src_c + " (studies with any sd_or_ci row)")
    pred = [r for r in p_rows if truthy_cell(r, "predictions_available")]
    put("RowsPredPublic", len(pred), src_c + " (predictions_available TRUE)")
    put("StudPredPublic", len({r.study for r in pred}), src_c + " (studies with any TRUE row)")
    code = [r for r in p_rows if filled(r, "code_url")]
    put("StudCodeUrl", len({r.study for r in code}), src_c + " (studies with any code_url row)")
    strat = [r for r in p_rows if str(r.difficulty_level).strip().upper() not in {"", "NA", "NR", "NONE"}]
    put("StudDiffStratified", len({r.study for r in strat}), src_c + " (studies with any difficulty-stratified primary row)")
    put("RowsDiffStratified", len(strat), src_c + " (difficulty_level filled)")
    # Availability of what a variance for the paired difference would need (plan section 9.5, condition 3).
    items = [r for r in p_rows if truthy_cell(r, "per_item_available")]
    repsd = [r for r in p_rows if (n_runs(r) or 0) >= 3 and filled(r, "sd_or_ci")]
    var_any = {id(r) for r in items} | {id(r) for r in repsd}
    put("VarRowsItems", len(items), src_c + " (per_item_available TRUE)")
    put("VarRowsRepSD", len(repsd), src_c + " (n_runs >= 3 and sd_or_ci filled)")
    put("VarRowsAny", len(var_any), src_c + " (per-item results, or >= 3 runs with dispersion)")
    var_eg: dict[str, set] = {}
    var_eg_rows: dict[str, int] = {}
    for r in p_rows:
        if id(r) in var_any:
            var_eg.setdefault(r.eg_id, set()).add(r.study)
            var_eg_rows[r.eg_id] = var_eg_rows.get(r.eg_id, 0) + 1
    put("VarEgsEligible", sum(1 for e, st_ in var_eg.items() if var_eg_rows[e] >= 5 and len(st_) >= 3),
        src_c + " (evaluation groups with >= 5 such comparisons from >= 3 studies)")

    own = read_csv(ROOT / "protocol" / "coi_records.csv")
    put("CoiOwnReports", len(own), "protocol/coi_records.csv")
    put("CoiOwnIncluded", len({r["record_id"] for r in own if r["record_id"] in sg_include}),
        "protocol/coi_records.csv joined to screening/S3/S3_final.csv (include = True)")
    put("CoiOwnInPrimary", len(coi_studies(study_of_record) & studies),
        "protocol/coi_records.csv via lib.selection.coi_studies, restricted to primary-analysis studies")

    collapsed = collapse_ties(p_rows)
    n_comp = Counter(study for study, _, _ in collapsed)
    med = {st_: statistics.median(v for s_, v, _ in collapsed if s_ == st_) for st_ in n_comp}
    # Same comparison set with the most accurate single agent as comparator (S6): per-study medians.
    s6_rows, dropped = highest_baseline(p_rows)
    s6_col = collapse_ties(s6_rows)
    s6_n = Counter(study for study, _, _ in s6_col)
    s6_med = {st_: statistics.median(v for s_, v, _ in s6_col if s_ == st_) for st_ in s6_n}
    # Supplementary Table 5: every primary row (before tie sets are reduced), for the SI generator.
    import csv as _csv
    (HERE / "tables").mkdir(exist_ok=True)
    with open(HERE / "tables" / "si_primary_comparisons.csv", "w", newline="", encoding="utf-8") as fh_:
        w_ = _csv.writer(fh_)
        w_.writerow(["study", "evaluation_group", "condition", "acc_mas", "acc_baseline", "delta_acc",
                     "baseline_config", "tie_group", "match_level", "R", "cost_metric", "acc_strongest"])
        for r in sorted(p_rows, key=lambda x: (x.study, x.eg_id, x.cond_id)):
            w_.writerow([r.study, r.eg_id, r.cond_id, r.acc_mas, r.acc_baseline, r.delta_acc,
                         r.raw.get("baseline_config") or "", r.tie_group_id, r.match_level,
                         "" if r.R is None else r.R, r.raw.get("cost_metric_used") or "",
                         "" if r.acc_strongest is None else r.acc_strongest])
    put("SensSixDropN", dropped, "lib.selection.highest_baseline (primary rows without a reported most accurate single agent)")
    put("SensSixDropStudies", len(studies - set(s6_n)), "derived: primary studies absent from the S6 comparison set")
    for sid, name in STUDY_NAMES.items():
        if sid in n_comp:
            put(f"Study{name}N", n_comp[sid], src_c + f" ({sid})")
            put(f"Study{name}Median", pp(med[sid]), src_c + f" ({sid})")
            put(f"Study{name}InSSix", "yes" if sid in s6_n else "no", src_c + f" ({sid} in the S6 comparison set)")
            if sid in s6_n:
                put(f"Study{name}SSixN", s6_n[sid], src_c + f" ({sid}, S6 comparison set)")
                put(f"Study{name}SSixMedian", pp(s6_med[sid]), src_c + f" ({sid}, S6 comparison set)")
    # ---- checks computed here for the manuscript after the round-2 reviews -----------------------
    # Not part of analysis_provisional.json. The project's own estimators are used (same seed and number
    # of bootstrap resamples), so that the figures are comparable with the pipeline's; each macro says so.
    import random                                                            # noqa: E402
    from collections import defaultdict                                      # noqa: E402
    from lib.estimators import ITERATIONS, SEED, cluster_bootstrap, robustness, summarise    # noqa: E402
    from lib.selection import primary_spec_ignoring_pubstatus                # noqa: E402
    src_k = src_c + " (generator check; not in analysis_provisional.json)"

    def flag(row, key: str) -> bool:
        """Extraction codes are TRUE/FALSE in any case, sometimes followed by a note."""
        v = str(row.raw.get(key, "")).strip().upper()
        return v.startswith("TRUE") or v.startswith("YES")

    def pack(tag: str, sm: dict, src: str) -> None:
        put(f"{tag}K", sm["k"], src)
        put(f"{tag}N", sm["n"], src)
        put(f"{tag}Median", pp(sm["median"]), src)
        put(f"{tag}StudyMedian", pp(sm["study_median"]), src)
        put(f"{tag}CIlo", pp(sm["ci_lo"]), src)
        put(f"{tag}CIhi", pp(sm["ci_hi"]), src)

    main_s = summarise(p_rows, "main")
    s6_s = summarise(s6_rows, "S6")
    j6 = next(x_ for x_ in rec["sensitivity"] if x_["label"].startswith("S6"))
    need(main_s["n"] == m["n"] and main_s["median"] == m["median"] and main_s["ci_lo"] == m["ci_lo"]
         and s6_s["n"] == j6["n"] and s6_s["median"] == j6["median"] and s6_s["ci_lo"] == j6["ci_lo"],
         "the recomputed main or S6 summary differs from analysis_provisional.json")

    # Tie sets: several equally eligible baselines for the same multi-agent arm, each set reduced to its median.
    ties, loose = {}, 0
    for r in p_rows:
        tg = (r.tie_group_id or "").strip().upper()
        if tg and tg not in {"NA", "NR"}:
            ties.setdefault((r.study, r.tie_group_id), []).append(r)
        else:
            loose += 1
    tie_sizes = [len(g_) for g_ in ties.values()]
    tie_ranges = [max(g_.delta_acc for g_ in g) - min(g_.delta_acc for g_ in g) for g in ties.values()]
    need(loose + sum(tie_sizes) == len(p_rows), "tie-set accounting does not add up to the primary rows")
    put("RowsLoose", loose, src_k + " (primary rows outside tie sets)")
    put("TieSets", len(ties), src_k + " (tie sets among the primary rows)")
    put("TieRows", sum(tie_sizes), src_k + " (primary rows inside tie sets)")
    put("TieMinSize", min(tie_sizes), src_k)
    put("TieMaxSize", max(tie_sizes), src_k)
    put("TieRangeMedian", pp(statistics.median(tie_ranges), signed=False), src_k + " (range of dAcc within a tie set)")
    put("TieRangeMax", pp(max(tie_ranges), signed=False), src_k + " (range of dAcc within a tie set)")

    # Sign counts and the interval of the median of study-level medians.
    vals = [v for _, v, _ in collapsed]
    put("MainPosRows", sum(1 for v in vals if v > 0), src_k)
    put("MainZeroRows", sum(1 for v in vals if v == 0), src_k)
    put("MainPosStudies", m["k"] - m["studies_negative"], src_k + " (studies with a positive study-level median)")

    def median_of_medians_ci(vals_by_study: dict) -> tuple:
        keys = sorted(vals_by_study)
        rng = random.Random(SEED)
        boots = []
        for _ in range(ITERATIONS):
            pick = [rng.choice(keys) for _ in keys]
            boots.append(statistics.median(vals_by_study[k] for k in pick))
        boots.sort()
        return boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots))]

    lo_, hi_ = median_of_medians_ci(med)
    put("MainStudyCIlo", pp(lo_), src_k + " (cluster bootstrap of the median of study-level medians)")
    put("MainStudyCIhi", pp(hi_), src_k + " (cluster bootstrap of the median of study-level medians)")
    lo_, hi_ = median_of_medians_ci(s6_med)
    put("SensSixStudyCIlo", pp(lo_), src_k + " (cluster bootstrap of the median of study-level medians)")
    put("SensSixStudyCIhi", pp(hi_), src_k + " (cluster bootstrap of the median of study-level medians)")
    by_study_vals = defaultdict(list)
    for s_, v, _ in collapsed:
        by_study_vals[s_].append(v)
    spread = 0.0
    for seed in range(SEED + 1, SEED + 11):
        lo_, hi_ = cluster_bootstrap(by_study_vals, seed=seed)
        spread = max(spread, abs(lo_ - m["ci_lo"]), abs(hi_ - m["ci_hi"]))
    put("SeedBoundSpread", pp(spread, signed=False), src_k + " (largest movement of either bound over 10 alternative seeds)")

    # S6 in detail.
    put("SensSixPctAtMID", round(100 * s6_s["n_at_least_mid"] / s6_s["n"]), src_k)
    put("SensSixNegRows", s6_s["n_negative"], src_k)
    put("SensSixNegStudies", s6_s["studies_negative"], src_k)
    put("SensSixQOne", pp(s6_s["q1"]), src_k)
    put("SensSixQThree", pp(s6_s["q3"]), src_k)
    common = sorted(set(n_comp) & set(s6_n))
    put("SSixLowerStudies", sum(1 for s_ in common if s6_med[s_] < med[s_] - 1e-9), src_k + " (studies whose S6 median is below the primary median)")
    put("SSixEqualStudies", sum(1 for s_ in common if abs(s6_med[s_] - med[s_]) <= 1e-9), src_k + " (studies whose S6 median equals the primary median)")
    put("SSixHigherStudies", sum(1 for s_ in common if s6_med[s_] > med[s_] + 1e-9), src_k + " (studies whose S6 median is above the primary median)")
    pack("MainCommon", summarise([r for r in p_rows if r.acc_strongest is not None], "primary rule, S6 comparison set"),
         src_k + " (protocol-matched rule on the comparisons that enter S6)")
    strongest_vals = {s_: {r.acc_strongest for r in bys[s_] if r.acc_strongest is not None} for s_ in bys}
    with_strongest = [s_ for s_ in strongest_vals if strongest_vals[s_]]
    put("StudStrongest", len(with_strongest), src_k + " (primary studies with any strongest-single-agent value)")
    put("StudStrongestSingle", sum(1 for s_ in with_strongest if len(strongest_vals[s_]) == 1),
        src_k + " (one value recorded for every comparison of the study)")
    below = [r for r in p_rows if r.acc_strongest is not None and r.acc_baseline is not None
             and r.acc_strongest < r.acc_baseline]
    put("RowsStrongestBelow", len(below),
        src_k + " (rows whose recorded most accurate single agent is less accurate than the matched baseline)")
    put("StudStrongestBelow", len({r.study for r in below}), src_k + " (studies with any such row)")
    copied = sorted(s_ for s_ in with_strongest
                    if len(strongest_vals[s_]) == 1 and s_ in {r.study for r in below})
    put("StudStrongestCopied", len(copied),
        src_k + " (studies whose single recorded value is below the matched baseline in at least one comparison)")
    put("RowsStrongestCopiedBelow", sum(1 for r in below if r.study in copied), src_k + " (rows of those studies)")
    pack("SensSixKept", summarise(s6_rows + [r for r in p_rows if r.acc_strongest is None], "S6, dropped rows kept"),
         src_k + " (S6 with the rows lacking a strongest single agent kept at their primary baseline)")
    s6_x, _ = highest_baseline([r for r in p_rows if r.study not in copied])
    pack("SensSixExcl", summarise(s6_x, "S6 without copied"), src_k + " (S6 without the studies of StudStrongestCopied)")

    # S4 as implemented in analysis/lib/selection.py tests `.startswith("Y")` against codes that are TRUE/FALSE
    # and therefore removes no row; the same test makes the retrieval-access condition of the primary spec
    # inert. The filter below matches the codes.
    rag = [r for r in p_rows if flag(r, "rag_used") or flag(r, "tool_used")]
    put("RowsRagTool", len(rag), src_k + " (primary rows that use retrieval or tools)")
    put("StudRagTool", len({r.study for r in rag}), src_k)
    no_access = [r for r in rag if not flag(r, "baseline_same_access")]
    put("RowsRagToolNoAccess", len(no_access), src_k + " (of those: baseline without the same access)")
    put("StudRagToolNoAccess", len({r.study for r in no_access}), src_k)
    rag_ids = {id(r) for r in rag}
    s4_c = summarise([r for r in p_rows if id(r) not in rag_ids], "S4 with a matching filter")
    rb4 = robustness(main_s, s4_c)
    pack("SensFourCorr", s4_c, src_k + " (S4 with a filter that matches the extraction codes)")
    put("SensFourCorrShift", pp(rb4["shift"]), src_k)
    put("SensFourCorrShiftAbs", pp(abs(rb4["shift"]), signed=False), src_k)
    put("SensFourCorrRobust", yesno(rb4["robust"]), src_k)
    put("SensFourRemovedN", m["n"] - s4_c["n"], src_k + " (MainN minus SensFourCorrN: comparisons removed by S4)")
    # The primary analysis with its equal-retrieval condition applied (M-09): primary rows minus the rows
    # that use retrieval or tools while the baseline lacks the same access (RowsRagToolNoAccess).
    no_access_ids = {id(r) for r in no_access}
    pack("MainRetr", summarise([r for r in p_rows if id(r) not in no_access_ids], "primary, retrieval condition applied"),
         src_k + " (primary rows minus RowsRagToolNoAccess)")

    # Pre-specified SWiM sign test (analysis plan section 9.5) on the study-level medians of the primary
    # analysis: exact two-sided binomial test with p = 1/2, studies whose median is exactly 0 dropped.
    pos = sum(1 for v in med.values() if v > 0)
    neg = sum(1 for v in med.values() if v < 0)
    put("SignPos", pos, src_k + " (study-level primary medians above 0)")
    put("SignNeg", neg, src_k + " (study-level primary medians below 0)")
    put("SignZero", sum(1 for v in med.values() if v == 0), src_k + " (study-level primary medians equal to 0; dropped)")
    from fractions import Fraction                                           # noqa: E402
    from math import comb                                                    # noqa: E402
    n_s = pos + neg
    p_exact = min(Fraction(1), 2 * Fraction(sum(comb(n_s, i) for i in range(min(pos, neg) + 1)), 2 ** n_s))
    if p_exact < Fraction(1, 1000):
        p_txt = "$P<0.001$"
    else:  # two significant digits, never in exponent form
        pf = float(p_exact)
        digits = max(1, 2 - 1 - int(f"{pf:e}".split("e")[1]))
        p_txt = f"$P={pf:.{digits}f}$"
    put("SignP", p_txt, src_k + f" (exact two-sided binomial sign test, n = {n_s}, P = {float(p_exact):.3g})")

    # Preprint-only studies admitted by S8, and the matching levels in the whole reconciled table.
    wide = [r for r in rec_rows if primary_spec_ignoring_pubstatus(r)]
    pre_s = summarise([r for r in wide if not r.peer_reviewed], "preprint-only")
    put("PreprintSSixK", pre_s["k"], src_k)
    put("PreprintSSixN", pre_s["n"], src_k)
    put("PreprintSSixMedian", pp(pre_s["median"]), src_k)
    ml = Counter(r.match_level for r in rec_rows)
    put("RowsReconciled", len(rec_rows), src_k + " (rows of the reconciled table)")
    put("RowsStrict", ml["strict"], src_k + " (match_level = strict)")
    put("RowsCore", ml["core3"], src_k + " (match_level = core3)")
    put("RowsUnmatched", ml["unmatched"], src_k + " (match_level = unmatched)")

    # Comparator type of the primary comparisons (extraction field baseline_config).
    base_types = Counter()
    for _, _, row in collapsed:
        base_types[BASE_TYPES.get(str(row.raw.get("baseline_config", "")).strip(), "Other")] += 1
    for name in sorted(set(BASE_TYPES.values()) | {"Other"}):
        put(f"Base{name}N", base_types[name], src_k + " (primary comparisons by baseline configuration)")
    for name in ("ZeroShotDirect", "ZeroShotCot", "CotSelfConsistency"):
        put(f"Base{name}Pct", round(100 * base_types[name] / len(collapsed)), src_k + " (share of primary comparisons)")

    put("EgDistinctPrimary", len({r.eg_id for r in p_rows}), src_c + " (distinct eg_id)")
    nr_tok = {"nr", "split_nr", "sampling_nr"}
    eg_nr = [r for r in p_rows if any(seg.strip().lower() in nr_tok for seg in r.eg_id.split("|")[2:4])]
    put("RowsEgSplitOrSamplingNR", len(eg_nr), src_c + " (split or sampling segment of eg_id is NR)")
    put("RowsEgSplitOrSamplingNRPct", round(100 * len(eg_nr) / len(p_rows)), src_c)
    high_all = {s_ for s_, r in rated_all.items() if (r.get("overall") or "").strip() == "high"}
    risk_rows = [r for r in p_rows if r.study in high_all]
    put("GradeRiskHighComp", sum(1 for s_, _, _ in collapsed if s_ in high_all),
        src_c + " x protocol/rob_final_batch*.csv (tie-collapsed comparisons from studies rated high overall)")
    put("GradeRiskHighCompPct", round(100 * sum(1 for s_, _, _ in collapsed if s_ in high_all) / len(collapsed)),
        src_c + " x protocol/rob_final_batch*.csv (share of tie-collapsed comparisons from studies rated high overall)")
    rob_pct = Counter((rob.get(s_, {}).get("overall") or "unrated").strip() for s_ in studies)
    for lvl, name in rob_levels:
        put(f"RobPrimary{name}", rob_pct[lvl], "protocol/rob_final_batch*.csv (overall, primary-analysis studies)")
    put("RobPrimaryRated", sum(rob_pct[l] for l, _ in rob_levels), "protocol/rob_final_batch*.csv (rated primary-analysis studies)")
    for lvl, name in rob_levels:
        put(f"RobPrimary{name}Pct", round(100 * rob_pct[lvl] / sum(rob_pct[l_] for l_, _ in rob_levels)),
            f"protocol/rob_final_batch*.csv (share of rated primary studies, overall {lvl})")
    for d in range(1, 7):
        for lvl, name in rob_levels:
            put(f"RobPrimD{NUMWORD[d]}{name}",
                sum(1 for s_ in studies if (rob.get(s_, {}).get(f"D{d}") or "").strip() == lvl),
                f"protocol/rob_final_batch*.csv (domain D{d}, primary-analysis studies)")
    all_pct = Counter((rated_all[s_].get("overall") or "").strip() for s_ in rated_all)
    for lvl, name in rob_levels:
        put(f"RobAll{name}", all_pct[lvl], "protocol/rob_final_batch*.csv (overall; included studies only)")
        put(f"RoB{name}Pct", f"{100 * all_pct[lvl] / len(rated_all):.1f}", "protocol/rob_final_batch*.csv (share of rated studies)")
    for d in range(1, 7):
        for lvl, name in rob_levels:
            put(f"RobAllD{NUMWORD[d]}{name}",
                sum(1 for s_ in rated_all if (rated_all[s_].get(f"D{d}") or "").strip() == lvl),
                f"protocol/rob_final_batch*.csv (domain D{d}, all rated studies)")
    put("RoBRetiredIds", len(set(rob) - all_studies),
        "protocol/rob_final_batch*.csv (rated identifiers that no longer belong to an included study)")

    # Benchmark families among the tie-collapsed primary comparisons (each comparison has one EG).
    fam_rows, fam_studies = Counter(), {}
    for _, _, row in collapsed:
        name = BENCHMARKS.get(row.eg_id.split("|")[0], row.eg_id.split("|")[0])
        fam_rows[name] += 1
        fam_studies.setdefault(name, set()).add(row.study)
    for name, macro in (("MedQA", "BenchMedQA"), ("MedMCQA", "BenchMedMCQA"), ("MMLU-med", "BenchMMLUMed")):
        put(f"{macro}N", fam_rows[name], src_c + " (tie-collapsed comparisons by benchmark family)")
        put(f"{macro}Studies", len(fam_studies.get(name, ())), src_c + " (studies by benchmark family)")

    # ---- 12. G1 feasibility gate (plan section 10.2), read from its summary ---------------------
    g1 = (ROOT / "gate" / "G1_summary.md").read_text(encoding="utf-8") if (ROOT / "gate" / "G1_summary.md").exists() else ""
    for i in range(1, 6):
        # rows look like "| P1 | ... | 19/25 = **0.76** |" or "| P4 | ... | ~~4/25 = 0.16~~ -> **6/25 = 0.24** |"
        m_ = (re.search(r"\|\s*P%d\s*\|[^|\n]*\|[^|\n]*?\*\*(\d+)/(\d+) = ([\d.]+)\*\*" % i, g1)
              or re.search(r"\|\s*P%d\s*\|[^|\n]*\|[^|\n]*?(\d+)/(\d+) = \*\*([\d.]+)\*\*" % i, g1))
        if m_:
            put(f"GateP{NUMWORD[i]}", m_.group(3), f"gate/G1_summary.md (P{i}: {m_.group(1)} of {m_.group(2)} papers)")
            if i == 1:
                put("GatePapers", m_.group(2), "gate/G1_summary.md (papers coded for the gates)")

    # ---- 13. references of the primary studies: how many have a confirmed peer-reviewed venue --
    meta_p = HERE / "refs_included_meta.json"
    if meta_p.exists():
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        put("StudRefResolved", sum(1 for k, v in meta.items() if k != "unresolved"), "refs_included_meta.json (studies with a reference entry)")
        put("StudPubUnverified", sum(1 for k, v in meta.items() if k != "unresolved" and not v.get("pub_verified", True)),
            "refs_included_meta.json (peer-reviewed venue not confirmed; see emit_included_refs.py)")
        records_of: dict[str, list] = {}
    for rec_id, sid in study_of_record.items():
        records_of.setdefault(sid, []).append(rec_id)
    # Table 1 note a: present only while a primary study's peer-reviewed venue is unconfirmed, so that it
    # disappears with the marker once the metadata confirm the venue (no \xspace: it ends a footnote).
    n_unver = int(macros.get("StudPubUnverified", "0"))
    put("TabStudiesNoteA", "" if n_unver == 0 else
        r"$^{a}$Peer-reviewed venue awaiting confirmation; the preprint is cited.",
        "refs_included_meta.json (Table 1 note a, empty when StudPubUnverified = 0)")
    NO_XSPACE.add("TabStudiesNoteA")

    # Data lock: the last commit that changed the reconciled extraction tables.
    r_ = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=short", "--", "extraction/v2/reconciled"],
                        capture_output=True, text=True, cwd=ROOT)
    need(r_.returncode == 0 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", r_.stdout.strip()),
         "git log gave no date for extraction/v2/reconciled")
    import datetime                                                          # noqa: E402
    d_ = datetime.date.fromisoformat(r_.stdout.strip())
    put("DataLockDate", f"{d_.day} {d_:%B} {d_.year}",
        "git log -1 --format=%ad --date=short -- extraction/v2/reconciled (last change to the reconciled tables)")
    # Within-study ablations (comparison type B) in the reconciled tables: extracted, not yet analysed.
    type_b = [r for r in rec_rows if r.comparison_type == "B"]
    put("TypeBRows", len(type_b), "extraction/v2/reconciled/ST*.csv (comparison_type == B)")
    put("TypeBStudies", len({r.study for r in type_b}), "extraction/v2/reconciled/ST*.csv (studies with Type B rows)")
    put("StudStatusBlank", sum(1 for k in studies if all(status.get(rec, "") == "" for rec in records_of.get(k, []))),
        "screening/S3/S3_final.csv (primary studies all of whose reports have a blank publication status)")

    # ---- 14. table body and figure data ---------------------------------------------------------
    label: dict[str, dict] = {}
    for g_ in groups:
        label.setdefault(g_["study_id"], g_)
    refs = {}
    if meta_p.exists():
        refs = {k: v for k, v in json.loads(meta_p.read_text(encoding="utf-8")).items() if k != "unresolved"}

    def tex(text: str) -> str:
        for a_, b_ in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"),
                       ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"),
                       ("^", r"\textasciicircum{}")):
            text = text.replace(a_, b_)
        return text

    lines = ["% GENERATED by emit_manuscript_numbers.py -- do not edit by hand.",
             "% One row per study contributing to the primary analysis (reconciled table, current state),",
             "% in descending order of the median against the protocol-matched baseline. Columns: study |",
             "% report of record | benchmark families | scale bands | agent bins | comparisons | median dAcc |",
             "% median dAcc against the most accurate single agent (S6) | overall risk of bias | R (calls).", ""]
    fig = ["study,ref_key,n_primary,median_primary_pp,n_s6,median_s6_pp,s6_copied"]
    for st_ in sorted(n_comp, key=lambda s_: (-med[s_], s_)):
        rs = bys[st_]
        eg = sorted({BENCHMARKS.get(x, x) for x in {r.eg_id.split("|")[0] for r in rs}})
        # scale bands are shown as SB1-SB6 in the manuscript (coded S1-S6 in the extraction table), so
        # that they are not confused with sensitivity analyses S1-S9
        bands = ", ".join(sorted({"SB" + r.scale_band[1:] for r in rs if r.scale_band}))
        agents = ", ".join(sorted({r.agent_bin for r in rs if r.agent_bin}))
        by_metric = {mt: sorted(r.R for r in rs if r.R is not None and (r.raw.get("cost_metric_used") or "") == mt)
                     for mt in ("calls", "usd", "tokens")}
        if by_metric["calls"]:
            r_cell = f"{statistics.median(by_metric['calls']):.2f}"
        elif by_metric["usd"]:
            r_cell = f"{statistics.median(by_metric['usd']):.2f} (US\\$)"
        elif by_metric["tokens"]:
            r_cell = f"{statistics.median(by_metric['tokens']):.2f} (tok)"
        else:
            r_cell = "NR"
        ref = refs.get(st_, {})
        names = [tex(x_) for x_ in (ref.get("surnames") or ([ref["first"]] if ref.get("first") else []))]
        if len(names) == 1:
            who = names[0]
        elif len(names) == 2:
            who = f"{names[0]} and {names[1]}"
        elif names:
            who = f"{names[0]} et al."
        if names:
            report = f"{who} ({ref['year']})~\\cite{{{ref['key']}}}" + ("" if ref.get("pub_verified", True) else "$^{a}$")
        else:
            report = "[reference pending]"
        if st_ in s6_n:
            s6_cell = pp(s6_med[st_]) + ("$^{b}$" if st_ in copied else "")
        else:
            s6_cell = "--"
        overall = (rob.get(st_, {}).get("overall") or "not rated").strip()
        overall = {"some concerns": "Some concerns"}.get(overall, overall[:1].upper() + overall[1:] if overall else "not rated")
        lines.append(f"{st_} & {report} & {', '.join(eg)} & {bands} & {agents} & {n_comp[st_]} & {pp(med[st_])} & "
                     f"{s6_cell} & {overall} & {r_cell}")
        s6_part = f"{s6_n[st_]},{s6_med[st_]:.4g},{int(st_ in copied)}" if st_ in s6_n else "0,,0"
        fig.append(f"{st_},{ref.get('key', '')},{n_comp[st_]},{med[st_]:.4g},{s6_part}")
    (HERE / "tables").mkdir(exist_ok=True)
    # Rows are separated by \\ but the last row carries no terminator: the wrapper adds it, because a
    # row terminator at the end of an \input file leaves \bottomrule misplaced.
    body = [l for l in lines if l and not l.startswith("%")]
    (HERE / "tables" / "tab_primary_studies.tex").write_text(
        "\n".join(l for l in lines if l.startswith("%")) + "\n\n" + " \\\\\n".join(body) + "\n", encoding="utf-8")
    (HERE / "figures").mkdir(exist_ok=True)
    (HERE / "figures" / "per_study_data.csv").write_text("\n".join(fig) + "\n", encoding="utf-8")

    # Figure data as TikZ commands (no plotting library is needed to rebuild the manuscript). Dumbbell
    # display, one hue in two shades: per study the median against the protocol-matched baseline (dark
    # circle) and, where the study reports one, against its most accurate single agent (S6, light
    # diamond). Rows run from the top in descending order of the primary median. A study whose estimate
    # lies beyond the axis is drawn as an arrow carrying its values, so that one outlying study does not
    # compress the rest. Geometry in cm.
    LO, HI = -12.0, 20.0                               # axis range in percentage points
    PPM = 0.265                                      # cm per percentage point
    xc = lambda v: 3.30 + (v - LO) * PPM             # noqa: E731   x of a value; the row labels end at 3.15
    order = sorted(n_comp, key=lambda st_: (-med[st_], st_))
    pitch, y0 = 0.42, 0.70
    yc = {st_: y0 + (len(order) - 1 - i) * pitch for i, st_ in enumerate(order)}
    top = yc[order[0]] + 0.34
    def fmt(v: float) -> str:  # same rounding as the macros; signed, one decimal
        return pp(v)

    tk = ["% GENERATED by emit_manuscript_numbers.py -- do not edit by hand.",
          "% Dumbbell display of the per-study medians (data: per_study_data.csv).",
          f"% Geometry: x(dAcc) = 3.30 + (dAcc - ({LO})) * {PPM:.3f} cm; rows {pitch} cm apart, top row y = {yc[order[0]]:.3f}.",
          ""]
    n_ticks = 0
    for tick in (-10, -5, 0, 5, 10, 15, 20):
        tk.append(f"\\draw[psgrid] ({xc(tick):.3f},0.34) -- ({xc(tick):.3f},{top:.3f});")
    tk.append(f"\\draw[pszero] ({xc(0):.3f},0.34) -- ({xc(0):.3f},{top:.3f});")
    tk.append(f"\\draw[psmid] ({xc(float(MID_VALUE)):.3f},0.34) -- ({xc(float(MID_VALUE)):.3f},{top:.3f});")
    for st_ in order:
        y = yc[st_]
        ref = refs.get(st_, {})
        name = f"{st_} {tex(ref['first'])} {ref['year']}" if ref.get("first") else st_
        tk.append(f"\\node[psrow] at (3.15,{y:.3f}) {{{name}}};")
        # Every comparison of the study against the matched baseline (tie sets reduced to their median,
        # as in the primary analysis): a light-grey tick drawn first, so that the markers lie on top.
        # Comparisons beyond the axis are counted at its end ("3 >" right of +20) instead of drawn.
        beyond = {"lo": 0, "hi": 0}
        for v_ in sorted(by_study_vals[st_]):
            if v_ > HI:
                beyond["hi"] += 1
            elif v_ < LO:
                beyond["lo"] += 1
            else:
                tk.append(f"\\draw[pstick] ({xc(v_):.3f},{y - 0.12:.3f}) -- ({xc(v_):.3f},{y + 0.12:.3f});")
        n_ticks += len(by_study_vals[st_])
        if beyond["hi"]:
            tk.append(f"\\node[psbeyond, anchor=west] at ({xc(HI) + 0.10:.3f},{y:.3f}) {{{beyond['hi']}$\\rightarrow$}};")
        if beyond["lo"]:
            tk.append(f"\\node[psbeyond, anchor=east] at ({xc(LO) - 0.10:.3f},{y:.3f}) {{$\\leftarrow${beyond['lo']}}};")
        xa = med[st_]
        xb = s6_med.get(st_)
        s6style = "psdotX" if st_ in copied else "psdotS"
        if xb is not None and not (LO <= min(xa, xb) and max(xa, xb) <= HI):
            # One estimate lies beyond the axis: draw the estimate that is on the axis, and an arrow from
            # it towards the other, carrying the other's value, so that outliers do not compress the rest.
            on, off = (xb, xa) if LO <= xb <= HI else (xa, xb)
            right = off > HI
            tip = xc(HI) - 0.50 if right else xc(LO) + 0.50
            tk.append(f"\\draw[psconn, -{{Stealth[length=1.6mm]}}] ({xc(on):.3f},{y:.3f}) -- ({tip:.3f},{y:.3f});")
            anchor = "south east" if right else "south west"
            lx_ = xc(HI) - 0.50 if right else xc(LO) + 0.50
            tk.append(f"\\node[psoff, anchor={anchor}, inner sep=0.5pt] at ({lx_:.3f},{y + 0.05:.3f}) {{{fmt(off)}}};")
            tk.append(f"\\node[{s6style if on == xb else 'psdotP'}] at ({xc(on):.3f},{y:.3f}) {{}};")
            continue
        if xb is not None:
            tk.append(f"\\draw[psconn] ({xc(xa):.3f},{y:.3f}) -- ({xc(xb):.3f},{y:.3f});")
            tk.append(f"\\node[{s6style}] at ({xc(xb):.3f},{y:.3f}) {{}};")
        else:
            tk.append(f"\\node[psnossix] at ({xc(HI) + 0.32:.3f},{y:.3f}) {{}};")
        tk.append(f"\\node[psdotP] at ({xc(xa):.3f},{y:.3f}) {{}};")
    # Ticks above the panel: the median of the plotted study-level medians (the points are study-level medians).
    m_main, m_s6 = float(m["study_median"]), float(j6["study_median"])
    for style, val in (("psmedP", m_main), ("psmedS", m_s6)):
        tk.append(f"\\draw[{style}] ({xc(val):.3f},{top:.3f}) -- ({xc(val):.3f},{top + 0.22:.3f});")
    need(n_ticks == m["n"], "Fig. 2: the comparison ticks do not add up to MainN")
    tk.append(f"\\node[psmedlabP, anchor=south] at ({xc(m_main):.3f},{top + 0.24:.3f}) {{{pp(m_main)}}};")
    tk.append(f"\\node[psmedlabS, anchor=south east] at ({xc(m_s6) - 0.04:.3f},{top + 0.24:.3f}) {{{pp(m_s6)}}};")
    # "MID" at the top of the dashed line, set to the right of it so that it clears the S6 median label.
    tk.append(f"\\node[psmidlab, anchor=south west] at ({xc(float(MID_VALUE)) - 0.02:.3f},{top - 0.02:.3f}) {{MID}};")
    for tick in (-10, -5, 0, 5, 10, 15, 20):
        lab = f"${tick}$" if tick < 0 else str(tick)
        tk.append(f"\\node[psaxis, anchor=north] at ({xc(tick):.3f},0.26) {{{lab}}};")
    tk.append(f"\\node[psaxis, anchor=north] at ({(xc(LO) + xc(HI)) / 2:.3f},{-0.20:.3f}) {{Accuracy gain over the baseline (percentage points)}};")
    ly, lx = top + 1.90, xc(LO)
    # Legend: only marker types that occur in the plot (a style name appears in a drawn node).
    drawn = "\n".join(tk)
    entries = [(st, tx) for st, tx in (("psdotP", "Matched baseline (primary analysis)"),
                                       ("psdotS", "Strongest reported single agent (S6)"),
                                       ("psdotX", "S6 point from an inconsistently recorded comparator"),
                                       ("psnossix", "No strongest single agent reported (not in S6)"))
               if f"[{st}]" in drawn]
    entries.append(("pstick", "Single comparison against the matched baseline"))
    for k, (style, text) in enumerate(entries):
        if style == "pstick":
            tk.append(f"\\draw[pstick] ({lx + 0.12:.3f},{ly - 0.40 * k - 0.12:.3f}) -- ({lx + 0.12:.3f},{ly - 0.40 * k + 0.12:.3f});")
        else:
            tk.append(f"\\node[{style}] at ({lx + 0.12:.3f},{ly - 0.40 * k:.3f}) {{}};")
        tk.append(f"\\node[psleg, anchor=west] at ({lx + 0.40:.3f},{ly - 0.40 * k:.3f}) {{{text}}};")
    (HERE / "figures" / "per_study_tikz.tex").write_text("\n".join(tk) + "\n", encoding="utf-8")

    clash = sorted(existing & set(macros))
    if clash:
        raise SystemExit(f"macro names already defined by emit_numbers.py: {clash}")
    write_tex(HERE / "numbers_extra.tex", HERE / "numbers_extra_manifest.json",
              "% GENERATED by paper/npj-Digital-Medicine/emit_manuscript_numbers.py -- do not edit by hand.\n"
              "% Traced in numbers_extra_manifest.json. Regenerate after any pipeline change.\n"
              "% Every macro ends in \\xspace, so `\\Macro word` keeps its space (main.tex loads xspace).\n\n")
    print(f"写出 {len(macros)} 个补充宏 -> numbers_extra.tex")
    for k in ("MainK", "MainN", "MainMedian", "MainCIlo", "MainCIhi", "SensSixMedian", "SensSixCIlo", "SensSixCIhi",
              "SensSixK", "SensSixN", "SensSixDropN", "SensSixDropStudies", "SensRobustCount", "SensNotRobustCount",
              "FlowPendingDecisions", "BacklogPendingDecisions", "DisagreementsPending", "CodeConflictsPending",
              "NonPublishedMain", "PreprintPubCandidatesMain", "BenchNamedMention", "BenchNamedXTwo", "BenchNamedXTwoPct",
              "StudR", "StudRCalls", "StudUncertainty", "StudSeedStated", "StudMultiRun", "StudPredPublic", "StudCodeUrl",
              "VarRowsAny", "VarEgsEligible", "RobPrimaryHigh", "RobPrimarySome", "RobPrimaryLow",
              "StudPubUnverified", "StudStatusBlank", "SrcMainDatabases", "SuppRouteIdentified", "SuppRouteRemoved"):
        print(f"  {k:<26} {macros.get(k, '(not emitted)')}")


if __name__ == "__main__":
    main()
