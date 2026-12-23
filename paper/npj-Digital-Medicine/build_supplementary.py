#!/usr/bin/env python3
"""Build supplementary.tex (Supplementary Information) from repository files.

Every table is generated from a project file; nothing is typed by hand except the English summaries
of the amendment log (si_amendments_en.csv, translated from protocol/amendments.csv), the deviation
rows (DEVIATIONS, CSV_ROWS; sources in the comments), the location columns of the PRISMA 2020,
PRISMA-S and SWiM checklists, which point to section titles of main.tex, and the plain-language names of
codes in Supplementary Tables 6 and 7 (BENCHMARK, ITEM_SET, BASELINE_CONFIG, FACTOR). Supplementary Table
numbers in this docstring and in the comments are npj numbers unless called historical (NPJ_NUMBER).

Run after emit_manuscript_numbers.py and emit_rq_numbers.py (they write tables/si_primary_comparisons.csv,
tables/si_rq_baselines.csv, tables/si_rq_ablations.csv and the number macros, numbers_rq.tex included)
and after the main text has been built with its PDF (Supplementary Tables 1, 6 and 7 take the reference
numbers of the studies from main.bbl; build_npj.py --no-pdf leaves a stale main.bbl), then compile with
XeLaTeX (the CNKI strategy contains Chinese text). Full order (README.md):

    python3 analysis/main_analysis.py --source reconciled   # repository root
    python3 analysis/grade.py --source reconciled
    python3 analysis/exclusion_decomposition.py
    python3 emit_manuscript_numbers.py
    python3 build_npj.py        # runs emit_derived_numbers.py, emit_rq_numbers.py, emit_included_refs.py
    python3 build_supplementary.py
    TZ=UTC latexmk -xelatex -interaction=nonstopmode supplementary.tex

The deviation rows of si_amendments_en.csv cite Supplementary Tables by npj number; table_amendments()
shields them from renumber_npj().
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

STRATEGIES = [  # (label, path, date)
    ("PubMed", "search/strategies/pubmed_v3.txt", "25 September 2026"),
    ("Europe PMC", "search/strategies/europepmc_v3.txt", "25 September 2026"),
    ("arXiv", "search/strategies/arxiv_v3.txt", "25 September 2026"),
    ("Semantic Scholar", "search/strategies/s2_v3.txt", "25 September 2026"),
    ("IEEE Xplore", "search/strategies/ieee_v3.txt", "25 September 2026"),
    ("ACM Digital Library", "search/strategies/acm_v3.txt", "25 September 2026"),
    ("CNKI", "search/strategies/cnki_v3.txt", "25 September 2026"),
    ("OpenAlex", "search/strategies/openalex_v3.txt", "1 October 2026"),
    ("Embase", "search/supplement/unlv_2026-10-17/strategies/embase_candidate_v3.txt", "6 December 2026"),
    ("Scopus", "search/supplement/unlv_2026-10-17/strategies/scopus_candidate_v3.txt", "6 December 2026"),
    ("Web of Science Core Collection", "search/supplement/unlv_2026-10-17/strategies/wos_candidate_v3.txt", "6 December 2026"),
    ("Cochrane CENTRAL", "search/supplement/unlv_2026-10-17/strategies/cochrane_candidate_v3.txt", "6 December 2026"),
]

GATES = {
    "IN7 publication-status gate (preprint)": "Preprint only (not admitted)",
    "eg_tier not primary": "No primary-tier benchmark",
    "no Type A comparison": "No within-study single-agent comparison",
    "match_level not core3/strict": "No matched comparison",
    "every row carries a disqualifying attribution flag": "Attribution flag on every comparison",
    "baseline selected on the outcome": "Baseline chosen on accuracy",
    "row-level combination unmet": "No comparison meets all criteria",
}

PRISMA = [  # (item, topic, location in main.tex or the SI; section and subsection titles of main.tex)
    # Supplementary Tables are cited here by the builders' historical numbers, which renumber_npj() maps to
    # npj numbers (NPJ_NUMBER: historical 1 -> npj 5, 2 -> 1, 3 -> 4, 4 -> 3, 5 -> 2, 6 -> 8, 7 -> 6, 8 -> 7).
    # Main-text tables (2026-12-21): 1 studies, 2 risk of bias, 3 RQ1, 4 RQ2, 5 RQ3 difficulty, 6 RQ4,
    # 7 GRADE, 8 evaluation standard, 9 RQ summary; Fig. 1 PRISMA flow, Fig. 2 per study, Fig. 3 agents (RQ2), Fig. 4 difficulty (RQ3).
    ("1", "Title", "Title"),
    ("2", "Abstract", "Abstract"),
    ("3", "Rationale", "Introduction, paragraphs 1 to 5"),
    ("4", "Objectives", "Introduction, last paragraph (research questions RQ1--RQ4)"),
    ("5", "Eligibility criteria", "Methods: Eligibility criteria"),
    ("6", "Information sources", "Methods: Information sources and search"),
    ("7", "Search strategy", "Methods: Information sources and search; Supplementary Note 1"),
    ("8", "Selection process", "Methods: Selection process; Blinded AI re-check"),
    ("9", "Data collection process", "Methods: Data collection and data items; Blinded AI re-check; Use of AI agents and large language models"),
    ("10a", "Data items: outcomes", "Methods: Data collection and data items"),
    ("10b", "Data items: other variables", "Methods: Data collection and data items; Definition of item difficulty"),
    ("11", "Study risk of bias assessment", "Methods: Risk of bias"),
    ("12", "Effect measures", "Methods: Data collection and data items; Synthesis"),
    ("13a", "Synthesis: eligibility for each synthesis", "Methods: Synthesis"),
    ("13b", "Synthesis: data preparation", "Methods: Data collection and data items (matched baseline, tie sets); Synthesis"),
    ("13c", "Synthesis: tabulation and display", "Results: Tables 1 and 3 to 6, Figs. 2 to 4; Supplementary Note 2; Supplementary Tables 5, 7 and 8"),
    ("13d", "Synthesis: methods", "Methods: Synthesis; Analysis for each research question; Statistics and reproducibility"),
    ("13e", "Synthesis: heterogeneity", "Methods: Analysis for each research question"),
    ("13f", "Synthesis: sensitivity analyses", "Methods: Analysis for each research question (RQ1)"),
    ("14", "Reporting bias assessment", "Methods: Reporting bias and certainty of evidence"),
    ("15", "Certainty assessment", "Methods: Reporting bias and certainty of evidence"),
    ("16a", "Study selection", "Results: Study selection; Fig. 1"),
    ("16b", "Excluded studies that might appear to meet the criteria", "Not compiled separately (deviation, Supplementary Table 1); included studies not admitted to synthesis, with reasons: Results: Study selection; Supplementary Table 2; reason codes of every full-text exclusion: screening records (Data availability)"),
    ("17", "Study characteristics", "Results: Characteristics of the primary studies; Table 1; Supplementary Table 2 (all included studies)"),
    ("18", "Risk of bias in studies", "Results: Risk of bias; Table 2; Supplementary Table 3"),
    ("19", "Results of individual studies", "Table 1; Figs. 2 to 4; Supplementary Tables 5, 7 and 8"),
    ("20a", "Results of syntheses: characteristics", "Results: Characteristics of the primary studies; Risk of bias; Certainty of evidence and reporting practice; Tables 2 and 8"),
    ("20b", "Results of syntheses: statistical results", "Results: RQ1: Accuracy gain over single-agent baselines (median, CI, sign test); RQ2: Effect of the number of agents on accuracy and cost; RQ3: Accuracy gain on hard and easy questions; RQ4: Accuracy and cost of collaboration mechanisms; Conditions under which collaboration helped; Tables 3 to 6 and 9; Supplementary Note 2"),
    ("20c", "Results of syntheses: heterogeneity", "Results: RQ1: Accuracy gain over single-agent baselines; RQ2: Effect of the number of agents on accuracy and cost; RQ3: Accuracy gain on hard and easy questions; RQ4: Accuracy and cost of collaboration mechanisms; Supplementary Tables 4, 7 and 8"),
    ("20d", "Results of syntheses: sensitivity analyses", "Results: RQ1: Accuracy gain over single-agent baselines; Table 3; Supplementary Note 2.1 (S1 to S9; S2 could not be estimated and S5 failed the retention criterion)"),
    ("21", "Reporting biases", "Results: Certainty of evidence and reporting practice"),
    ("22", "Certainty of evidence", "Results: Certainty of evidence and reporting practice; Table 7"),
    ("23a", "Discussion: interpretation", "Discussion, paragraphs 1 to 4"),
    ("23b", "Discussion: limitations of the evidence", "Discussion, paragraph on limitations"),
    ("23c", "Discussion: limitations of the review process", "Discussion, paragraph on limitations"),
    ("23d", "Discussion: implications", "Discussion (effective design; closing paragraph); Results: What RQ1--RQ4 show about effective design; Tables 8 and 10"),
    ("24a", "Registration", "Methods: Protocol, registration, and deviations"),
    ("24b", "Protocol", "Methods: Protocol, registration, and deviations (protocol, analysis plan and amendment log in the repository; Data availability)"),
    ("24c", "Amendments", "Methods: Protocol, registration, and deviations; Supplementary Table 1"),
    ("25", "Support", "Acknowledgements"),
    ("26", "Competing interests", "Competing interests"),
    ("27", "Availability of data, code and other materials", "Data availability; Code availability"),
]


PRISMA_S = [  # (item, topic, location in main.tex or the SI)
    ("1", "Database name", "Methods: Information sources and search; Supplementary Note 1"),
    ("2", "Multi-database searching", "Methods: Information sources and search; Supplementary Note 1 (platform of each strategy; each database searched on its own platform)"),
    ("3", "Study registries", "Methods: Information sources and search (none searched)"),
    ("4", "Online resources and browsing", "Methods: Information sources and search (DBLP and Google Scholar named in the protocol, not searched)"),
    ("5", "Citation searching", "Methods: Information sources and search; Supplementary Note 1 (citation search of benchmark papers); forward and backward citation tracking of included studies not done (Supplementary Table 1)"),
    ("6", "Contacts", "Methods: Information sources and search; Selection process; Data collection and data items (authors and experts not contacted)"),
    ("7", "Other methods", "Methods: Information sources and search (sentinel papers used to test the strategies)"),
    ("8", "Full search strategies", "Supplementary Note 1; Supplementary Data 1 (queries exactly as run)"),
    ("9", "Limits and restrictions", "Methods: Information sources and search (date limits; no language or document-type limits)"),
    ("10", "Search filters", "Supplementary Note 1 (no published filter used)"),
    ("11", "Prior work", "Methods: Information sources and search (strategies written for this review)"),
    ("12", "Updates", "Methods: Information sources and search (the main search was not updated; supplementary searches of further sources on 1 October and 6 December 2026)"),
    ("13", "Dates of searches", "Methods: Information sources and search; Supplementary Note 1"),
    ("14", "Peer review", "Methods: Information sources and search (PRESS check by an AI agent)"),
    ("15", "Total records", "Methods: Information sources and search (records per source); Fig. 1"),
    ("16", "Deduplication", "Methods: Information sources and search (script of the review; pairs with similar titles listed but not merged; no manual check recorded, Supplementary Table 1)"),
]

_NPJ_PRISMA, _NPJ_PRISMA_S = PRISMA, PRISMA_S

SWIM = [  # (item, topic, location); SWiM reporting guideline (Campbell et al., BMJ 2020), items 1a-9
    ("1a", "Grouping studies for synthesis: groups and rationale", "Methods: Eligibility criteria (benchmark tiers; evaluation groups by version, split and sampling); Synthesis (admission to the primary analysis); Analysis for each research question"),
    ("1b", "Grouping studies for synthesis: changes after the protocol", "Methods: Protocol, registration, and deviations; Synthesis; Supplementary Table 1"),
    ("2", "Standardized metric and transformation methods", "Methods: Data collection and data items (accuracy gain in percentage points; cost ratio per metric, never pooled)"),
    ("3", "Synthesis methods", "Methods: Synthesis (no meta-analysis, with reasons; medians); Statistics and reproducibility (cluster bootstrap intervals; sign test)"),
    ("4", "Criteria used to prioritize results for summary and synthesis", "Methods: Data collection and data items (matched-baseline hierarchy; tie sets); Synthesis (admission criteria; headline summary)"),
    ("5", "Investigation of heterogeneity in reported effects", "Methods: Analysis for each research question (conditions; sensitivity analyses; within-study ablations); Results: RQ1: Accuracy gain over single-agent baselines (sensitivity analyses; baseline variation across studies); RQ2: Effect of the number of agents on accuracy and cost; RQ3: Accuracy gain on hard and easy questions; RQ4: Accuracy and cost of collaboration mechanisms; Supplementary Tables 4, 7 and 8"),
    ("6", "Certainty of evidence", "Methods: Reporting bias and certainty of evidence; Results: Certainty of evidence and reporting practice; Table 7"),
    ("7", "Data presentation methods", "Methods: Statistics and reproducibility; Tables 1 and 3 to 6; Figs. 2 to 4; Supplementary Tables 5, 7 and 8"),
    ("8", "Reporting results", "Results: RQ1: Accuracy gain over single-agent baselines; RQ2: Effect of the number of agents on accuracy and cost; RQ3: Accuracy gain on hard and easy questions; RQ4: Accuracy and cost of collaboration mechanisms; Conditions under which collaboration helped; Tables 3 to 6 and 9; Supplementary Note 2"),
    ("9", "Limitations of the synthesis", "Discussion, paragraph on limitations"),
]
_NPJ_SWIM = SWIM


def npj_locations() -> bool:
    """True unless a wrapper (the TAI build) replaced the npj checklists; npj-only content is gated on it."""
    return PRISMA is _NPJ_PRISMA

# Macro prefix of the derived numbers (numbers_derived.tex) used in generated text.
DV = "Dv"

# US spelling for the prose of the supplement (not applied to Note S1, whose strategies are quoted as run).
SUF = r"(e|ed|es|er|ers|ing|ation|ations)\b"  # verb forms only: never "characteristic(s)", "specialist"
US = [(r"\b([Aa])nonymis" + SUF, r"\1nonymiz\2"), (r"\b([Oo])rganis" + SUF, r"\1rganiz\2"),
      (r"\b([Nn])ormalis" + SUF, r"\1ormaliz\2"), (r"\b([Ss])ummaris" + SUF, r"\1ummariz\2"),
      (r"\b([Rr])andomis" + SUF, r"\1andomiz\2"), (r"\b([Aa])uthoris" + SUF, r"\1uthoriz\2"),
      (r"\b([Ss])pecialis" + SUF, r"\1pecializ\2"), (r"\b([Ff])inalis" + SUF, r"\1inaliz\2"),
      (r"\b([Hh])armonis" + SUF, r"\1armoniz\2"), (r"\b([Pp])rioritis" + SUF, r"\1rioritiz\2"),
      (r"\b([Rr])ecognis" + SUF, r"\1ecogniz\2"), (r"\b([Cc])haracteris" + SUF, r"\1haracteriz\2"),
      (r"\b([Ss])tandardis" + SUF, r"\1tandardiz\2"), (r"\b([Cc])ategoris" + SUF, r"\1ategoriz\2"),
      (r"\b([Ee])mphasis(e|ed|es)\b", r"\1mphasiz\2"),
      (r"\b([Jj])udgement", r"\1udgment"), (r"\b([Aa])nalys(ed|ing)\b", r"\1nalyz\2"), (r"\b([Ff])avour", r"\1avor"),
      (r"\b([Bb])ehaviour", r"\1ehavior"), (r"\b([Ll])abelled", r"\1abeled"), (r"\b([Mm])odelling", r"\1odeling")]


def american(lines: list[str]) -> list[str]:
    out = []
    for x in lines:
        for a, b in US:
            x = re.sub(a, b, x)
        out.append(x)
    return out

# Deviations disclosed in the main text but not rows of si_amendments_en.csv. Cells are LaTeX (macros allowed).
# Dates are ISO dates where the records give one, otherwise the stage (sorted by STAGES). Source records
# (not printed): decision log D-042/D-043 (2026-12-16, both "awaiting the review lead's confirmation");
# grade_framework_v1.md header; extraction/extractor_brief.md (tie set: batch 01, 34/100 rows at level 5);
# design/plan.md §1.2, §6.3, §6.4, §9.1, §9.5 and protocol_v1.0.md §5 table and line 90 versus the analysis
# outputs; rob_instrument_v3_2..v3_4.md and decision log D-024 to D-037 (2026-10-02); execution log E-011
# (near-duplicate pairs listed for manual checking; no check recorded); spot-check entries; analysis code.
DEVIATIONS = [
    ("Deviation", "2026-12-16",
     "S6 comparator rule made explicit (most accurate single-agent result for the same evaluation group on "
     "the model or models of the multi-agent arm; otherwise the best matched-baseline candidate) and values "
     "corrected against the source tables in seven studies (copied across benchmarks, missing, or from a "
     "model outside the system) after S6 had first been computed; one risk-of-bias record re-keyed to the "
     "study it had been merged into. Awaiting the review lead's confirmation.", "Yes"),
    ("Deviation", "2026-12-16",
     "Publication status of one study corrected from preprint to peer-reviewed: its reconciled values were "
     "already taken from the peer-reviewed report (Findings of ACL 2026), but the status field still read "
     "preprint, so the study had been kept out of the primary analysis. Awaiting the review lead's "
     "confirmation.", "Yes"),
    ("Deviation", "2026-10-02",
     "Final tie-break of the baseline hierarchy (lowest condition identifier) replaced by the median of the "
     "tied baselines (tie set), after the first extraction batch showed that the identifier decided 34 of "
     "100 primary rows.", "Extraction data (first batch)"),
    ("Deviation", "2026-10-02",
     "Risk-of-bias instrument revised during rating (versions 3.2 to 3.4), after ratings had been seen: D1 "
     "rated high when the arms or items compared had been chosen on test-set accuracy, with further rules "
     "for D2, D4, D5 and D6; applied to all studies, including those already rated.", "Ratings seen"),
    ("Deviation", "2026-12-13 onwards",
     "Preprint-only studies reported as included studies not admitted to the syntheses, rather than as "
     "exclusions under the new exclusion code for preprint-only studies that A-012 introduced, because the "
     "search for their peer-reviewed versions was not complete.", "Yes"),
    ("Deviation", "search",
     "DBLP, the first 200 Google Scholar results, forward and backward citation tracking of included studies "
     "and searches for other work by their authors, all named in the protocol, not carried out.", "--"),
    ("Deviation", "search",
     "Manual check of at least 5\\% of the automated deduplication, required by the protocol, not recorded; "
     "pairs with similar titles were listed for checking but not merged.", "--"),
    ("Deviation", "screening",
     "Spot check of about 10\\% of each stage's exclusions by the review lead sampled but not completed.",
     "--"),
    ("Deviation", "screening",
     "Full-text calibration set of 12 records instead of at least 60; supplementary search screened without "
     "a new calibration; OpenAlex records screened with the supplementary search instead of being merged "
     "into the main pool.", "--"),
    ("Deviation", "screening",
     "Three of the 16 full-text adjudication rules written after the list of disagreements had been seen "
     "(applied to every record). Disagreements about the study with author overlap not adjudicated "
     "independently of the team member concerned.", "No (outcome values never consulted)"),
    ("Deviation", "screening",
     "Studies that appeared to meet the criteria but were excluded at full text not compiled and cited "
     "individually, as the analysis plan requires (PRISMA item 16b); the reason for every full-text "
     "exclusion is coded in the screening records.", "--"),
    ("Deviation", "extraction",
     "Recalibration rule (extraction disagreement above 10\\%) replaced by a written row rule and "
     "reconciliation of every difference against the source text; authors not contacted for missing data "
     "(protocol: 21-day window).", "Yes (extraction data)"),
    ("Deviation", "extraction",
     "Strict match level (equal prompting and call budget) not coded during extraction, so sensitivity "
     "analysis S2 (strictly matched comparisons only) could not be estimated.", "--"),
    ("Deviation", "analysis",
     "Registered accuracy--cost outputs (cost-efficiency measures, Pareto fronts per evaluation group, "
     "recommendation matrix) not computed because cost ratios were available for too few rows.", "Yes"),
    ("Deviation", "analysis",
     "Cost outcome not graded separately as the protocol requires; cost metric taken in the order of the "
     "extraction schema (monetary cost first), whereas one protocol section names calls per question as "
     "the main metric.", "Yes"),
    ("Deviation", "analysis",
     "S8, S9 and the peer-reviewed versus preprint-only comparison computed from reconciled studies only; "
     "further eligible studies in the unreconciled extraction tables not included.", "Yes"),
    ("Deviation", "analysis",
     "Post hoc analyses added after the data had been seen: proposed versus re-run competitor systems; the "
     "primary analysis without systems built from different models; tie sets reduced to their least "
     "favorable baseline; count of comparisons at near-equal cost ($R$ 0.8 to 1.25, any unit); expected excess of "
     "the best of $k$ single-agent results over their mean.", "Yes"),
    ("Deviation", "grading",
     "GRADE domain thresholds written into a framework document before grading, after the extraction "
     "agents' provisional estimates had been seen.", "Yes (extraction-arm estimates)"),
    ("Deviation", "write-up",
     "Headline summary (median over comparisons) chosen when the results were written up; the protocol "
     "required a study-level summary or an interval allowing for clustering but named no headline. The "
     "median of study-level medians is reported beside it.", "Yes"),
]
STAGES = ["search", "screening", "extraction", "analysis", "grading", "write-up"]

# Two deviation rows that the research-question restructuring of the npj manuscript (2026-12-17) changed.
# The npj build shows NPJ_RQ_DEVIATIONS together with the rows of si_amendments_en.csv dated 2026-12-17
# (RQ_ROW_PREFIXES; delta_base now computed on coarsened cells and restricted to baselines without tools or retrieval, the
# shared-source sensitivity analysis, the H1-H4 sign tests not run because too few studies supplied each
# contrast, ablations analyzed descriptively). The TAI wrapper, whose manuscript
# predates the restructuring, keeps PRE_RQ_DEVIATIONS and omits those CSV rows.
PRE_RQ_DEVIATIONS = [
    ("Deviation", "analysis",
     "Relative error reduction ($\\Delta$Acc$/(100-$baseline accuracy$)$) and the spread of baseline "
     "accuracy across studies on the same evaluation group and backbone ($\\delta_{\\mathrm{base}}$), "
     "pre-specified outputs that need no cost data, not yet computed.", "--"),
    ("Deviation", "analysis",
     "Within-study sign tests of H1--H4 (Holm-corrected) and subgroup interaction tests not run in this "
     "interim analysis; within-study ablation rows extracted but not yet analyzed. The sign test that the "
     "analysis plan lists for the SWiM summary was run, on study-level medians (Methods).", "Yes"),
]
NPJ_RQ_DEVIATIONS = [
    ("Deviation", "analysis",
     "Relative error reduction ($\\Delta$Acc$/(100-$baseline accuracy$)$), a pre-specified output, computed "
     "only on 21 December 2026, after the gains were known, and reported by accuracy of the matched "
     "baseline (bands set post hoc).", "Yes"),
    ("Deviation", "analysis",
     "Subgroup interaction tests not run in this interim analysis; subgroup medians reported descriptively. "
     "The sign test that the analysis plan lists for the SWiM summary was run, on study-level medians "
     "(Methods).", "Yes"),
]
RQ_ROW_PREFIXES = ("Research questions regrouped", "Cells for the spread of single-agent baseline",
                   "Post hoc analyses added when the research", "Exact sign tests of H1--H4",
                   "Within-study ablations that change", "Spread of single-agent baseline accuracy",
                   "Collaboration-component ablations (RQ4)", "Expected chance excess of the strongest",
                   "Research questions reworded", "Agent-number contrasts of ST129",
                   "Exploratory comparison of conditions", "Re-analysis of ST063 by item difficulty",
                   "Agent-number results printed in ST041", "Post hoc checks added after a review",
                   "Second correction of the S6 comparator", "The protocol would have admitted a preprint")
# Ablated components among the codebook's six main contrast factors, as the 2026-12-18 RQ4 row of
# si_amendments_en.csv names them; table_amendments() checks them against tables/si_rq_ablations.csv.
PRESPEC_NAMED = {"m_debate", "m_role", "m_verify", "ctl_adaptive"}
PRESPEC = ("m_debate", "m_role", "m_hetero", "m_verify", "m_early_stop", "ctl_adaptive")  # codebook section 2

# Rows of si_amendments_en.csv rewritten here (after tex() escaping; LaTeX allowed in the new text):
# reviewer-facing terms ("review lead"), log identifiers replaced by their meaning, F10 date of the
# delegation (decision log D-016, 2026-10-02; agent decisions D-010 to D-013 logged as awaiting
# confirmation), M-09 value with the equal-retrieval condition applied.
CSV_TERMS = [("authored by the review lead or the review lead's group",
              "co-authored by a member of the review team or that member's research group"),
             ("excluded (code X11)", "excluded (under a new exclusion code for preprint-only studies)"),
             (" (decision D-041)", ""), ("batches 17--20 of the main arm", "batches 17--20 of the main search"),
             ("delta\\_base", "$\\delta_{\\mathrm{base}}$")]
CSV_ROWS = {
    "Arbitration that the protocol": (
        "2026-10-02",
        "Arbitration and calibration decisions that the protocol assigns to the review lead taken by an AI "
        "execution agent under the review lead's written delegation of 2 October 2026, which also covered "
        "decisions the agent had taken from 1 October; agent decisions of 25 September were logged as "
        "awaiting the review lead's confirmation. Each decision logged."),
    "Retrieval-access condition": (
        "analysis",
        "Equal-retrieval condition of the primary analysis coded but not applied by the analysis code "
        "(\\RowsRagToolNoAccess\\ rows); with it applied, the median gain is \\MainRetrMedian\\ pp "
        "(\\MainRetrCIlo\\ to \\MainRetrCIhi; \\MainRetrN\\ comparisons, \\MainRetrK\\ studies). Filter of S4 "
        "did not match the extraction codes (reported with a corrected filter); bootstrap seed fixed in the "
        "code but not pre-registered."),
}


def tex(s: str) -> str:
    s = str(s)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\^{}")):
        s = s.replace(a, b)
    return s.replace(r"\textbackslash\{\}", r"\textbackslash{}")


def read(path: str) -> list[dict]:
    with open(ROOT / path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def fmt(x: str, nd: int = 1) -> str:
    try:
        return f"{float(x):.{nd}f}"
    except (TypeError, ValueError):
        return "NR"


def signed(x: str, nd: int = 1) -> str:
    """Gain in pp with an explicit sign (+1.5, \u22121.5), as in the main-text tables."""
    try:
        v = round(float(x), nd)
    except (TypeError, ValueError):
        return "NR"
    return (f"{v:+.{nd}f}" if v else f"{0:.{nd}f}").replace("-", r"\ensuremath{-}")


# Comment lines (#) of the strategy files: internal references replaced by their meaning and the way each
# web-interface search was run stated plainly; query lines are never changed.
HEADER_FIX = [
    (r" \(plan §5\.1\)", ""), (r"\(A-006\)", "(amendment A-006)"), (r"PRESS R\d+", "PRESS check"),
    (r"\(/action/doSearch, expand=all, in the user's Chrome via Claude in Chrome\)",
     "web interface (/action/doSearch, expand=all), run by an AI agent operating a web browser"),
    (r", in the built-in browser", ", run by an AI agent operating a web browser"),
]
CANDIDATE = "# Status: candidate, NOT executed"
EXECUTED = "# [Executed unchanged on 6 December 2026; header written before execution]"


def strategy_text(text: str) -> str:
    out = []
    for line in text.splitlines():
        if line.startswith("#"):
            for a, b in HEADER_FIX:
                line = re.sub(a, b, line)
        out.append(line)
        if line.strip() == CANDIDATE:
            out.append(EXECUTED)
    return "\n".join(out)


def note_strategies() -> list[str]:
    out = [r"\section*{Supplementary Note 1. Search strategies}",
           "The strategies are given in the order they were run: the seven main-search databases "
           "(25 September 2026), the OpenAlex supplementary search (1 October 2026), the four further "
           "sources (6 December 2026), and, at the end, the citation search of the benchmark papers. "
           "Each entry states the platform, the run date, and the repository path of the strategy file.",
           "",
           "The strategy files are reproduced from the project repository (path given for each). Query "
           "lines are verbatim; in comment lines (beginning with \\#), references to internal planning "
           "documents and to numbered PRESS recommendations are replaced by their meaning, and the platform "
           "line states how each web-interface search was run. The headers of the four files of 6 December "
           "2026 were written before execution and still read ``candidate''; their main and supplementary "
           "lines were typed verbatim and checked against the file by SHA-256 before each query was "
           "submitted (execution log), as the bracketed line under each header notes.", ""]
    for label, path, date in STRATEGIES:
        text = strategy_text((ROOT / path).read_text(encoding="utf-8").rstrip())
        out += [rf"\subsection*{{{tex(label)} (run {date})}}", rf"\texttt{{{tex(path)}}}",
                r"\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\scriptsize]", text,
                r"\end{Verbatim}", ""]
    return out


def note_citation_search() -> list[str]:
    """Citation search of 25 September 2026 (search/formal/citation_search.py): seeds, filter, terms."""
    import sys
    sys.path.insert(0, str(ROOT / "search" / "formal"))
    import build_strategies as bs  # noqa: E402  (defines the facets; no side effects at import)
    import citation_search as cs  # noqa: E402
    seeds = "; ".join(f"{tex(name)} ({tex(key.replace('ARXIV:', 'arXiv:'))})"
                      for name, key in cs.DATASET_PAPERS.items())
    terms = "; ".join(tex(t) for _, t in bs.FACETS["A_multiagent"])
    return [r"\subsection*{Citation search (run 25 September 2026)}",
            r"\begin{sloppypar}\texttt{search/formal/citation\_search.py}. Platform: Semantic Scholar Graph API, endpoint "
            r"\texttt{paper/\{id\}/citations}. Seeds (source papers of nine benchmarks; MMLU was not a seed): "
            + seeds + ". Filter: citing works with a publication year of 2022 or later, or no year, whose "
            r"title or abstract matches the multi-agent concept of the main strategies (case-insensitive; "
            r"\texttt{*} marks truncation): " + terms + r". Records kept: \SrcCitations.\end{sloppypar}", ""]


# Analysis-to-research-question correspondence panel of Supplementary Table 5 (2026-12-20, amendment
# A-013, decision D-044): each analysis family of the review, the re-expressed research question it
# answers (Introduction), and whether it is pre-specified, post hoc, or exploratory. Hypothesis mapping
# (Methods, Protocol paragraph): H1 to RQ2, H2 and H4 to RQ1, H3 to RQ3.
RQ_CORRESPONDENCE = [
    ("Matched-baseline gain (primary analysis)", "RQ1",
     "Pre-specified primary analysis"),
    ("Strongest reported single agent (S6); single-agent baseline variation across studies", "RQ1",
     "Pre-specified S6; the earlier post hoc adjustments (coarsened baseline cells; restriction to "
     "baselines without tools or retrieval) are retained and listed above"),
    ("Gain and relative error reduction by accuracy of the matched baseline", "RQ1",
     "Relative error reduction pre-specified; the grouping by baseline accuracy is post hoc"),
    ("Number of agents, accuracy at each agent count, rounds, inference cost", "RQ2 (H1)",
     "Pre-specified contrasts; the agent-count curve rules (more-minus-fewer orientation, ladder "
     "detection at three or more counts) were fixed later and are labeled post hoc clarification"),
    ("Chain-of-thought with self-consistency (any cost; near-equal cost)", "RQ1 (H4)",
     "Pre-specified; the near-equal-cost window (R between 0.8 and 1.25, any unit) is a previous post "
     "hoc extension, fixed at these bounds and not widened afterwards"),
    ("Difficulty stratification as reported by each study", "RQ3 (H3)",
     "Pre-specified"),
    ("External item-response-theory + per-item re-analysis", "RQ3",
     "Exploratory and post hoc; candidate scores joined to two studies' released per-item results by exact "
     "item match (main text, Table 5); validation not complete; feeds no primary estimate"),
    ("Collaboration-mechanism ablations", "RQ4",
     "Pre-specified taxonomy (six codebook factors) and the post hoc extension to every "
     "single-component ablation, labeled apart"),
]


def table_amendments() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/si_amendments_en.csv")
    out = [r"\section*{Supplementary Table 1. Amendments and deviations}",
           r"\emergencystretch=3em \textbf{What this table lists.} Three groups of rows: the amendments to the "
           "protocol and to the review instrument; the deviations from the protocol that the main text discloses "
           "but the amendment log does not contain; and, after the table, the analyses of the review mapped to "
           "the four research questions.\n",  # trailing newline: paragraph break before the inserted note
           r"\textbf{Series.} A-series, amendments to protocol sections, each with an entry in the decision log; "
           "AM-series, amendments to the risk-of-bias instrument, the extraction schema and the sensitivity "
           "analyses, raised in the assessment and extraction agents' reports and logged without a decision-log "
           "entry; Deviation rows, changes not entered in the amendment log when they occurred, recorded in the "
           "decision log, the execution log or the analysis code, listed by date, then by stage.",
           "",
           r"\textbf{Outcome data seen.} States whether any outcome data had been seen when the change was made; "
           "for the A-series of 25 September 2026 these were pilot data.",
           "",
           r"\textbf{Source.} Amendment log, deposited; file \texttt{protocol/}\allowbreak\texttt{amendments.csv}, "
           r"summarized in English in \texttt{si\_amendments\_en.csv}; the deviation rows are transcribed from the "
           r"decision log, the execution log, the protocol, and the analysis code (comments in "
           r"\texttt{build\_supplementary.py} name the records).",
           "",
           r"\begin{longtable}{@{}p{1.5cm}p{1.8cm}p{9.4cm}p{2.2cm}@{}}", r"\toprule",
           r"ID & Date & Change & Outcome data seen \\", r"\midrule", r"\endhead"]
    # out[2] is the header note (the TAI wrapper edits it in place)
    out.insert(2, "A-001 to A-005 were incorporated in protocol version 1.0 when it was frozen on 25 September "
                  "2026; A-006 (search strategies v3, after the PRESS check) followed the same day, after the "
                  "freeze and before the searches reported here; the identifier A-008 was not assigned. "
                  "Combined effect of the S6 corrections and the publication-status correction (both 16 "
                  "December 2026, below) on S6: median "
                  f"\\{DV}SSixPreMedian\\ pp (\\{DV}SSixPreK\\ studies with a value; before the "
                  f"publication-status correction, \\{DV}SSixPreMainK\\ primary studies) before, "
                  f"\\SensSixMedian\\ pp (\\SensSixK\\ studies) after; effect of the publication-status "
                  f"correction on the primary analysis: \\{DV}SSixPreMainK\\ to \\MainK\\ studies.")
    out.insert(3, "")  # paragraph break after the note (the note stays at index 2 for the TAI wrapper)

    def csv_cell(text: str) -> str:
        t = tex(text).replace("the investigator's", "the review lead's").replace("the investigator", "the review lead")
        for a, b in CSV_TERMS:
            t = t.replace(a, b)
        # The CSV cites Supplementary Tables by npj number (R-09): "Table{} 6" is left alone by renumber_npj().
        t = re.sub(r"(Supplementary Tables?) (?=\d)", r"\1{} ", t)
        # [[RqName]] in the CSV stands for a number macro of numbers_rq.tex (\xspace handles the spacing).
        for name in re.findall(r"\[\[(\w+)\]\]", t):
            if name not in rq_macros():
                raise SystemExit(f"si_amendments_en.csv: no macro \\{name} in numbers_rq.tex")
        return re.sub(r"\[\[(\w+)\]\]", r"\\\1", t)

    if npj_locations():
        ablated = {r["factor"] for r in read("paper/npj-Digital-Medicine/tables/si_rq_ablations.csv")
                   if r["rq"] == "RQ4"} & set(PRESPEC)
        if ablated != PRESPEC_NAMED or str(len(ablated)) != rq_macros().get("RqPrespecAnalyzed"):
            raise SystemExit(f"Supplementary Table 5: codebook factors ablated {sorted(ablated)}, the RQ4 deviation row "
                             f"names {sorted(PRESPEC_NAMED)}, \\RqPrespecAnalyzed = {rq_macros().get('RqPrespecAnalyzed')}")

    amend, devs = [], []
    for r in rows:
        date, change = tex(r["date"]), csv_cell(r["change"])
        for prefix, (d, c) in CSV_ROWS.items():
            if r["change"].startswith(prefix):
                date, change = d, c
        if r["id"] == "A-006":
            change += " Made after the protocol was frozen, before the searches reported here."
        if r["change"].startswith(RQ_ROW_PREFIXES) and not npj_locations():
            continue  # research-question restructuring of the npj manuscript only
        row = (tex(r["id"]), date, change, csv_cell(r["seen"]))
        (devs if r["id"] == "Deviation" else amend).append(row)
    k = next(i for i, d in enumerate(DEVIATIONS) if d[2].startswith("Cost outcome not graded"))  # original position
    devs += DEVIATIONS[:k] + (NPJ_RQ_DEVIATIONS if npj_locations() else PRE_RQ_DEVIATIONS) + DEVIATIONS[k:]

    def order(row: tuple) -> tuple:
        d = row[1]
        return (0, d, "") if d[:4].isdigit() else (1, f"{STAGES.index(d) if d in STAGES else 99:02d}", d)

    for i, d, c, sn in amend + sorted(devs, key=order):
        out.append(f"{i} & {d} & {c} & {sn} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", "",
            "Analyses and the research questions they answer (the research questions of the "
            "Introduction; hypotheses map as H1 to RQ2, H2 and H4 to RQ1, and H3 to RQ3):",
            r"\begin{longtable}{@{}p{5.6cm}p{2.3cm}p{6.7cm}@{}}", r"\toprule",
            r"Analysis & Research question & Provenance \\", r"\midrule", r"\endhead"]
    for analysis, rq, prov in RQ_CORRESPONDENCE:
        out.append(f"{tex(analysis)} & {tex(rq)} & {tex(prov)} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


def full_titles() -> dict[str, str]:
    """Full titles from screening/S3/pool.jsonl (study_groups.csv truncates titles at 120 characters)."""
    return {k: v.get("title") or "" for k, v in pool_records().items()}


def pool_records() -> dict[str, dict]:
    import json
    out = {}
    with open(ROOT / "screening" / "S3" / "pool.jsonl", encoding="utf-8") as fh:
        for line in fh:
            d = json.loads(line)
            out[d["record_id"]] = d
    return out


# Identifiers missing from the screening pool but recorded elsewhere in the review's records.
EXTRA_IDS = {"R04215": "10.19678/j.issn.1000-3428.0260213"}  # execution log: DOI taken from the journal page

MAIN_BBL = HERE / "main.bbl"
_NPJ_BBL = MAIN_BBL


def reference_numbers() -> dict[str, int]:
    """Reference number of each cited key in the main text (numbered in citation order, as in main.bbl).
    Only for the npj build, or when a wrapper points MAIN_BBL at its own bibliography."""
    if not (npj_locations() or MAIN_BBL is not _NPJ_BBL) or not MAIN_BBL.exists():
        return {}
    keys = re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", MAIN_BBL.read_text(encoding="utf-8"))
    return {k: i + 1 for i, k in enumerate(keys)}


def study_identifier(reports: list[dict], pool: dict[str, dict]) -> str:
    """DOI or arXiv identifier of the first report of a study, else of any of its reports."""
    for r in reports:
        rec = pool.get(r.get("record_id", ""), {})
        dois = [d.strip() for d in (r.get("dois") or "").split(";") if d.strip()] + list(rec.get("dois") or [])
        if dois:
            return dois[0]
        if rec.get("arxivs"):
            return "arXiv:" + rec["arxivs"][0]
        if r.get("record_id") in EXTRA_IDS:
            return EXTRA_IDS[r["record_id"]]
    return ""


def table_included() -> list[str]:
    sg = read("screening/S3/study_groups.csv")
    pool = pool_records()
    for r in sg:  # study_groups.csv truncates titles at 120 characters
        t = (pool.get(r.get("record_id", "")) or {}).get("title")
        if t and t.startswith(r["title"][:60]):
            r["title"] = t
    reports: dict[str, list[dict]] = {}
    for r in sg:
        reports.setdefault(r["study_id"], []).append(r)
    refs = reference_numbers()
    exd = read("analysis/outputs/exclusion_decomposition.csv")
    out = [r"\section*{Supplementary Table 2. Included main-search studies and their status in the primary analysis}",
           "",
           r"\emergencystretch=3em \textbf{What this table lists.} Every study included from the main search at "
           r"the time of writing, with its first report and the status of the study in the primary analysis. The "
           r"status is the first admission criterion of the primary analysis that the study fails, or ``Awaiting "
           r"extraction'' for the studies included after the first extraction rounds whose comparison tables are "
           r"not yet built.",
           "",
           (r"\textbf{Columns.} Study, the identifier used throughout this document, with the reference number "
            r"of the main text in brackets for the studies in the primary analysis, whose report of record is "
            r"the reference cited there and whose title and year can differ from the first report below."
            if refs else
            r"\textbf{Columns.} Study, the identifier used throughout this document. Studies in the primary "
            r"analysis are cited in the main text (Table 1), with their reference number in brackets; for these "
            r"studies the report of record is the reference cited there, whose title and year can differ from "
            r"the first report below.")
           + r" First report, the title as recorded in the study grouping, with the DOI or arXiv identifier "
           r"from the screening records. Year, publication year of the earliest report of the study.",
           "",
           r"\textbf{Source.} Deposited data; files \texttt{screening/}\allowbreak\texttt{S3/}\allowbreak"
           r"\texttt{study\_groups.csv} and \texttt{analysis/}\allowbreak\texttt{outputs/}\allowbreak"
           r"\texttt{exclusion\_}\allowbreak\texttt{decomposition.csv}.",
           "",
           r"\begin{longtable}{@{}p{1.3cm}p{8.4cm}p{0.8cm}p{4.3cm}@{}}", r"\toprule",
           r"Study & First report (identifier) & Year & Status \\", r"\midrule", r"\endhead"]
    exd_by_id = {r["study_id"]: r for r in exd}
    overview = npj_locations()  # benchmarks and overall risk of bias of every study (added after review, 2026-12-21)
    if overview:
        import emit_rq_numbers as erq
        fam = erq.study_benchmarks()
        rob = {r["study_id"]: r["overall"].strip() for b in ("01", "02", "03")
               for r in read(f"protocol/rob_final_batch{b}.csv")}
        done = {p.stem for p in (ROOT / "extraction/v2/reconciled").glob("ST*.csv")}
        order = ["MedQA", "MedMCQA", "MMLU-med", "PubMedQA", "other"]
        i = out.index(r"\begin{longtable}{@{}p{1.3cm}p{8.4cm}p{0.8cm}p{4.3cm}@{}}")
        out[i] = r"\begin{longtable}{@{}p{1.3cm}p{6.1cm}p{0.8cm}>{\raggedright\arraybackslash}p{2.6cm}p{1.0cm}>{\raggedright\arraybackslash}p{2.6cm}@{}}"
        out[out.index(r"Study & First report (identifier) & Year & Status \\")] = \
            r"Study & First report (identifier) & Year & Benchmarks & Risk of bias & Status \\"
        k = next(j for j, x in enumerate(out) if x.startswith(r"\textbf{Source.}"))
        out[k:k] = [r"Benchmarks, those with extracted rows (MMLU-med, medical subsets of MMLU; other, any other set). Risk of bias, "
                    r"overall judgment. $^{*}$Values read by two AI agents but not reconciled; the benchmarks are those of the first agent. "
                    r"--, not extracted yet.", ""]
    # 2026-12-20 (A-013 cascade): every included study is listed, including the late inclusions
    # without extraction tables yet, which get the status "Awaiting extraction".
    for sid in sorted(set(reports) | set(exd_by_id)):
        r = exd_by_id.get(sid)
        g = (reports.get(sid) or [{}])[0]
        ident = study_identifier(reports.get(sid, []), pool)
        title = tex(g.get("title", "")) + (f" (\\texttt{{{tex(ident)}}})" if ident else "")
        if r is None:
            status = "Awaiting extraction"
        elif r["status"] == "in_primary_analysis":
            status = "Primary analysis"
        elif r["status"] == "no_paired_comparator_value":
            status = "No paired comparison"
        else:
            status = GATES.get(r["binding_gate"], r["binding_gate"])
        n = refs.get(sid.lower()) if r is not None and r["status"] == "in_primary_analysis" else None
        tag = f"{sid} [{n}]" if n else sid
        if overview:
            bm = ", ".join(x for x in order if x in fam.get(sid, ())) if r is not None else "--"
            star = "" if r is None or sid in done else "$^{*}$"
            rb = {"low": "Low", "some concerns": "Some", "high": "High"}.get(rob.get(sid, ""), "--")
            out.append(f"{tag}{star} & {title} & {tex(g.get('year', ''))} & {bm} & {rb} & {status} \\\\")
            continue
        out.append(f"{tag} & {title} & {tex(g.get('year', ''))} & {status} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


def table_rob(primary: list[str]) -> list[str]:
    rob: dict[str, dict] = {}
    for b in ("01", "02", "03"):
        for r in read(f"protocol/rob_final_batch{b}.csv"):
            rob[r["study_id"]] = r
    cap = {"low": "Low", "some concerns": "Some", "high": "High"}
    out = [r"\section*{Supplementary Table 3. Risk of bias of the primary studies by domain}",
           "",
           r"\textbf{What this table shows.} The final risk-of-bias judgment of every primary study, by domain, "
           "in the order of Table 1 of the main text (descending median gain).",
           "",
           r"\textbf{Domains.} D1, baseline comparability; D2, evaluation set and sampling; D3, model-version "
           "traceability; D4, randomness and uncertainty; D5, selective reporting; D6, separability of "
           "attribution. Judgment levels: Low, Some (some concerns), High; the definitions and the critical "
           "domains (D1, D5, D6) are in Methods (Risk of bias).",
           "",
           r"\textbf{Source.} Deposited data; files \texttt{protocol/}\allowbreak\texttt{rob\_final\_batch01--03.csv}, "
           "which give the cited text location and reason for every judgment.",
           "",
           r"\begin{longtable}{@{}lccccccc@{}}", r"\toprule",
           r"Study & D1 & D2 & D3 & D4 & D5 & D6 & Overall \\", r"\midrule", r"\endhead"]
    for s in primary:
        r = rob.get(s)
        if not r:
            out.append(f"{s} & \\multicolumn{{7}}{{l}}{{not rated}} \\\\")
            continue
        cells = [cap.get(r[d].strip(), r[d]) for d in ("D1", "D2", "D3", "D4", "D5", "D6", "overall")]
        out.append(f"{s} & " + " & ".join(cells) + " \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


def table_subgroups() -> list[str]:
    text = (HERE / "tables" / "si_subgroups.tex").read_text(encoding="utf-8")
    for a, b in (("SB6 closed-source or undisclosed.", "SB6 closed-source, undisclosed, or a system built from models of different bands."),
                 ("SB6 (closed-source or undisclosed)", "SB6 (closed-source, undisclosed or mixed bands)")):
        text = text.replace(a, b)
    # Bold lead-ins so the legend reads as labeled paragraphs (ROUND v5, 2026-12-21).
    for a, b in ((r"Median $\Delta$Acc (pp) over comparisons",
                  r"\textbf{What this table shows.} Median $\Delta$Acc (pp) over comparisons"),
                 ("Scale bands:", r"\textbf{Scale bands.}"),
                 ("Agent bins:", r"\textbf{Agent bins.}"),
                 ("Item difficulty:", r"\textbf{Item difficulty.}")):
        text = text.replace(a, b, 1)
    text = re.sub(r"(CIhi)\]", r"\1{}]", text)  # \xspace would put a space before the closing bracket
    return [text]


def table_comparisons() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/tables/si_primary_comparisons.csv")
    out = [r"\begin{landscape}", r"\section*{Supplementary Table 5. Primary comparison rows}",
           "",
           r"\emergencystretch=3em \textbf{What this table lists.} Every row of the primary analysis before tie "
           "sets were reduced: one row per comparison of a multi-agent system with its matched single-agent "
           "baseline. Rows of one study are not independent.",
           "",
           r"\textbf{Columns.} Study, the identifier used throughout this document. Evaluation group, benchmark | "
           "version | split | sampling. Arm / backbone, the multi-agent configuration and the underlying model, "
           "taken from the condition key. MAS and Base, accuracy (\\%) of the multi-agent system and of the "
           "matched baseline. $\\Delta$, gain (pp). Baseline, configuration of the matched baseline. Tie, tie set "
           "(T1, T2, ... numbered within the study). $R$, cost ratio with its metric (calls, tokens, or US\\$; "
           "never pooled across units). Best, accuracy of the strongest reported single agent (sensitivity "
           "analysis S6 of the main text); ``--'', no other single-agent result was reported.",
           "",
           r"\textbf{Codes.} \texttt{nr}, not reported (e.g., \texttt{opt\_nr}, number of options not "
           r"reported; \texttt{split\_nr}, split not reported). Version codes give region, language and number "
           r"of options (e.g., \texttt{us\_en\_4opt}). Backbone identifiers such as "
           r"\texttt{pool6\_7to8b\_hetero} or \texttt{combo\_125} name systems built from several models, "
           r"whose members are given in the study's reconciled extraction table.",
           "",
           r"\textbf{Sampling.} \texttt{full}, the whole split; \texttt{topical\_subset}, a clinical-topic "
           r"subset; \texttt{difficulty\_subset} (written \texttt{hard\_subset} in the first extraction "
           r"batch), a subset selected by difficulty; \texttt{unspecified\_subsample}, a subsample whose "
           r"construction is not stated; \texttt{custom\_test}, a test set assembled by the study's authors.",
           "",
           r"\textbf{Baselines.} Named by prompting and shot setting (e.g., \texttt{zero-shot-direct}) or by "
           r"what the single agent used (e.g., \texttt{single-agent-RAG}); the matched-baseline hierarchy is in "
           r"the main text (Methods: Data collection and data items).",
           "",
           r"\textbf{Source.} Deposited data; file \texttt{tables/si\_primary\_comparisons.csv}.",
           "",
           r"\scriptsize\setlength{\tabcolsep}{2.5pt}",
           r"\begin{longtable}{@{}l>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{4.4cm}rrr>{\raggedright\arraybackslash}p{2.4cm}>{\raggedright\arraybackslash}p{1.8cm}>{\raggedright\arraybackslash}p{1.6cm}l@{}}",
           r"\toprule", r"Study & Evaluation group & Arm / backbone & MAS & Base & $\Delta$ & Baseline & Tie & $R$ & Best \\",
           r"\midrule", r"\endhead"]
    ties: dict[tuple, str] = {}
    for r in rows:
        parts = r["condition"].split("~")
        arm = " / ".join(p for p in parts[1:3] if p)
        tie = ""
        if r["tie_group"] not in ("", "NA", "NR"):  # long identifiers -> T1, T2, ... within each study
            key = (r["study"], r["tie_group"])
            if key not in ties:
                ties[key] = f"T{sum(1 for k in ties if k[0] == r['study']) + 1}"
            tie = ties[key]
        rr = (fmt(r["R"], 2) + " " + r["cost_metric"]) if r["R"] else ""
        out.append(" & ".join([r["study"], tex(r["evaluation_group"].replace("|", " | ")), tex(arm),
                               fmt(r["acc_mas"]), fmt(r["acc_baseline"]), signed(r["delta_acc"]),
                               tex(r["baseline_config"]), tex(tie), tex(rr),
                               fmt(r["acc_strongest"]) if r["acc_strongest"] else "--"]) + r" \\")
    out += [r"\bottomrule", r"\end{longtable}", r"\normalsize", r"\end{landscape}", ""]
    return out


def table_prisma() -> list[str]:
    swim = SWIM if (npj_locations() or SWIM is not _NPJ_SWIM) else []  # SWiM locations are npj section titles
    names = "PRISMA 2020, PRISMA-S and SWiM" if swim else "PRISMA 2020 and PRISMA-S"
    head = [r"\begin{longtable}{@{}lp{5.2cm}p{8.6cm}@{}}", r"\toprule", r"Item & Topic & Location \\",
            r"\midrule", r"\endhead"]
    out = [rf"\section*{{Supplementary Table 6. {names} checklists}}",
           "",
           rf"\textbf{{What this table shows.}} The location of each {names} checklist item, so that a reader can "
           "trace every reporting item to the part of the manuscript that covers it."
           + (r" SWiM is the Synthesis Without Meta-analysis reporting guideline (Campbell et al., BMJ 2020)."
              if swim else ""),
           "",
           r"\textbf{Columns.} Item, the checklist item number; Topic, the item's subject; Location, where the "
           "item is addressed (section titles of the main text; Supplementary Notes and Tables by number).",
           r"\subsection*{PRISMA 2020}" if swim else ""] + head
    for i, t, loc in PRISMA:
        out.append(f"{i} & {tex(t)} & {tex(loc)} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    for name, items in (("PRISMA-S", PRISMA_S), ("SWiM", swim)):
        if items:
            out += [rf"\subsection*{{{name}}}"] + head
            out += [f"{i} & {tex(t)} & {tex(loc)} \\\\" for i, t, loc in items]
            out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


# Supplementary Tables 6 and 7 (npj only; added 2026-12-17 for RQ1, RQ2 and RQ4). Data from emit_rq_numbers.py
# (tables/si_rq_baselines.csv, tables/si_rq_ablations.csv); these builders only relabel codes and lay out rows.
# Their text cites Supplementary Tables by npj number, so main() does not pass them through renumber_npj().
BENCHMARK = {"medqa": "MedQA", "medmcqa": "MedMCQA", "mmlu": "MMLU", "mmlu_pro": "MMLU-Pro", "pubmedqa": "PubMedQA",
             "medbullets": "MedBullets", "medxpertqa": "MedXpertQA"}
import si_readable as rd  # noqa: E402  (npj layout of Note 1 and Table 2; plain-language labels)
ITEM_SET = {"full": "whole split", "topical_subset": "topical subset", "unspecified_subsample": "subsample",
            "custom_test": "authors' test set", "nr": "NR", "": "NR"}
BASELINE_CONFIG = {"zero-shot-direct": "zero-shot", "few-shot-direct": "few-shot",
                   "CoT-self-consistency": "CoT self-consistency", "single-agent-tools": "with tools",
                   "single-agent-RAG": "with retrieval"}
FACTOR = {  # ablated_factor codes of the extraction schema (codebook) -> names used in the text
    "m_agg": "answer aggregation", "m_confidence": "confidence weighting", "m_context": "context sharing",
    "m_debate": "debate", "m_hier": "hierarchy", "m_memory": "memory", "m_recruit": "expert recruitment",
    "m_role": "role division", "m_selfrefine": "self-refinement", "m_topology": "topology",
    "m_verify": "verification", "recruitment_scoring": "recruitment scoring", "ctl_adaptive": "adaptive routing"}
# Unit of R in the ablation table, used if the cost_metric column is empty. The RQ4 (mechanism) rows' R
# values were all derived by the reviewers from the described architecture (cost_source =
# derived-from-architecture in extraction/v2/reconciled/ST005.csv and ST022.csv; \RqMechRDerived, none
# reported: \RqMechRReported; review round 1 C-01). Since 2026-12-19 the RQ2 (agent-number) rows of ST129
# carry reported monetary cost ratios (cost_source = reported, cost_metric_used = usd in
# extraction/v2/reconciled/ST129.csv; \RqAgentWithR rows), so panel a can have an R column; the CSV has
# no cost_source column, so table_ablations() labels every RQ4 R as derived and cross-checks both panels'
# R counts against numbers_rq.tex, stopping on a mismatch.
ABLATION_R_METRIC = "calls"
# Plain-language contrast of the rounds ablation (the CSV says "more vs fewer rounds"). ST062: two rounds of
# retrieval exploration (Tmax = 2, extraction/v2/reconciled/ST062.csv n_rounds) vs one; round-1 decision 4 (F-05).
COMPONENT = {  # definitions printed with each block of Supplementary Table 7b
    "adaptive routing": "each question goes to a configuration chosen by its estimated difficulty or type",
    "answer aggregation": "how the final answer is formed (vote, judge or synthesis)",
    "confidence weighting": "agents' stated confidence is used in the answer",
    "context sharing": "what agents pass to one another",
    "debate": "agents criticize and revise one another's answers",
    "expert recruitment": "expert roles are chosen for each question",
    "hierarchy": "a higher-level agent combines the outputs of other agents",
    "memory": "experience is kept across questions",
    "recruitment scoring": "the scores by which agents are selected",
    "role division": "agents have explicit, different roles",
    "self-refinement": "an agent revises its own output after feedback",
    "topology": "which agents exchange messages with which",
    "verification": "a dedicated agent or step checks the answer"}
ROUND_CONTRAST = {"ST062": "2 vs 1 rounds of retrieval exploration"}


def rq_macros() -> dict[str, str]:
    text = (HERE / "numbers_rq.tex").read_text(encoding="utf-8")
    return dict(re.findall(r"\\newcommand\{\\(Rq\w+)\}\{([^{}]*)\\xspace\}", text))


def study_ref(study: str, refs: dict[str, int]) -> str:
    """Study ID as in Supplementary Table 1, with its main-text reference number where the main text cites it."""
    n = refs.get(study.lower())
    return study + (f" [{n}]" if n else "")


LIKE_FOR_LIKE = {"yes": "yes", "no": "no", "shared value": "shared value"}  # like_for_like codes of the CSV


def _check_ranges(label: str, ranges: list[float], mac: dict, keys: tuple, median_key: str | None) -> None:
    """Ranges printed in Supplementary Table 6 (from the rounded study values) against the main-text macros."""
    lo_k, hi_k, n_k = keys
    got = sorted(ranges)
    want = (mac.get(lo_k), mac.get(hi_k), mac.get(n_k))
    have = (f"{got[0]:.1f}", f"{got[-1]:.1f}", str(len(got))) if got else (None, None, "0")
    bad = have != want
    if median_key and got:
        med = mac.get(median_key)
        n = len(got)
        if n % 2:
            bad |= f"{got[n // 2]:.1f}" != med
        else:  # even: the macro is the mean of the two middle values, rounded from unrounded ranges
            bad |= med is None or not (round(got[n // 2 - 1], 1) - 0.05 <= float(med) <= round(got[n // 2], 1) + 0.05)
    if bad:
        raise SystemExit(f"Supplementary Table 6: {label} ranges {got} do not match "
                         f"{', '.join(k for k in (*keys, median_key) if k)} of numbers_rq.tex")


def table_baselines() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/tables/si_rq_baselines.csv")
    refs = reference_numbers()
    unknown = sorted({r.get("like_for_like", "") for r in rows} - set(LIKE_FOR_LIKE))
    if unknown:
        raise SystemExit(f"Supplementary Table 6: unknown like_for_like value(s) {unknown}")
    cells: dict[tuple, list[dict]] = {}
    for r in rows:
        cells.setdefault((r["benchmark"], r["model"]), []).append(r)

    def spread(rs: list[dict]) -> float:
        return max(float(r["baseline_acc"]) for r in rs) - min(float(r["baseline_acc"]) for r in rs)

    ranges = {k: spread(v) for k, v in cells.items()}  # all baseline types (every row of the CSV)
    lfl = {k: [r for r in v if r["like_for_like"] == "yes"] for k, v in cells.items()}
    ranges_lfl = {k: spread(v) for k, v in lfl.items() if len(v) >= 3}  # delta_base without tools or retrieval (CSV column like_for_like)
    # The ranges printed here come from the rounded study values; they must equal the macros of the main text:
    # without tools or retrieval (\RqBaseRange*, \RqBaseCells, \RqBaseCellStudies) and all types (\RqBaseAll*).
    if ranges:
        mac = rq_macros()
        _check_ranges("without-tools-or-retrieval", list(ranges_lfl.values()), mac,
                      ("RqBaseRangeMin", "RqBaseRangeMax", "RqBaseCells"), "RqBaseRangeMedian")
        _check_ranges("all-types", list(ranges.values()), mac,
                      ("RqBaseAllRangeMin", "RqBaseAllRangeMax", "RqBaseAllCells"), None)
        n_st = len({r["study"] for k in ranges_lfl for r in lfl[k]})
        if str(n_st) != mac.get("RqBaseCellStudies"):
            raise SystemExit(f"Supplementary Table 6: {n_st} studies in cells without tools or retrieval, "
                             f"\\RqBaseCellStudies = {mac.get('RqBaseCellStudies')}")
    out = [r"\section*{Supplementary Table 6. Single-agent baselines of the same model and benchmark across studies}",
           r"\emergencystretch=3em How accurate the same model was, on the same benchmark, as the single-agent baseline "
           r"of different studies (RQ1). Accuracy is the median of the matched baselines that a study ran itself; "
           r"values quoted from other papers and question sets selected for difficulty are excluded. Items, number of "
           r"questions; Options, answer options per question; NR, not reported; CoT, chain of thought.",
           "",
           r"The spread, $\delta_{\mathrm{base}}$, is the highest minus the lowest value, and is given only where at "
           r"least three studies contribute. No single version and split of a benchmark reached three studies, so "
           r"versions and splits were combined (Supplementary Table 5): \RqBaseCellsTwo\ model--benchmark pairs had two "
           r"or more studies, and the \RqBaseAllCells\ with three or more are shown. The last column marks the values "
           r"that enter the main-text estimate, which leaves out baselines with tools or retrieval: "
           r"\RqBaseCells\ pairs, \RqBaseCellStudies\ studies, \RqBaseRangeMin\ to \RqBaseRangeMax\ pp "
           r"(\RqBaseAllRangeMin\ to \RqBaseAllRangeMax\ pp with all baselines). Shared value, identical to the value of "
           r"another study that used the same baseline, and counted once; no, a baseline with tools or retrieval, or a "
           r"pair left with fewer than three studies.",
           "",
           r"\textbf{Source.} Deposited data; file \texttt{tables/si\_rq\_baselines.csv}.",
           "",
           r"\begin{center}\footnotesize\setlength{\tabcolsep}{4pt}",
           r"\begin{longtable}{@{}lllrrrlll@{}}", r"\toprule",
           r"Benchmark & Model & Study & Acc & Items & Options & Item set & Baseline & \shortstack[l]{In main\\estimate} \\", r"\midrule", r"\endhead"]
    for i, (key, rs) in enumerate(sorted(cells.items())):
        if i:
            out.append(r"\midrule")
        for j, r in enumerate(sorted(rs, key=lambda x: float(x["baseline_acc"]))):
            head = (tex(BENCHMARK.get(key[0], key[0])), rd.model(key[1])) if j == 0 else ("", "")
            na = lambda x: tex(x) if x and x != "NR" else "NR"  # noqa: E731
            out.append(" & ".join([*head, study_ref(r["study"], refs), fmt(r["baseline_acc"]), na(r["n_items"]),
                                   na(r["n_options"]), tex(ITEM_SET.get(r["item_set"], r["item_set"])),
                                   tex(BASELINE_CONFIG.get(r["baseline_config"], r["baseline_config"])),
                                   tex(LIKE_FOR_LIKE[r["like_for_like"]])]) + r" \\")
        lfl_txt = (f"without tools or retrieval {ranges_lfl[key]:.1f} pp" if key in ranges_lfl
                   else "without tools or retrieval not estimable")
        out.append(rf" & & \multicolumn{{7}}{{l}}{{$\delta_{{\mathrm{{base}}}}$ all types {ranges[key]:.1f} pp; "
                   rf"{lfl_txt}}} \\")
    out += [r"\bottomrule", r"\end{longtable}", r"\end{center}", ""]
    return out


def table_ablations() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/tables/si_rq_ablations.csv")
    refs = reference_numbers()
    unknown = sorted({r["factor"] for r in rows if r["rq"] == "RQ4" and r["factor"] not in FACTOR})
    if unknown:
        raise SystemExit(f"Supplementary Table 7: no name for ablated component(s) {unknown}; add them to FACTOR")

    def cost(r: dict) -> str:
        return f"{fmt(r['R'], 2)} {rd.UNIT[r.get('cost_metric') or ABLATION_R_METRIC]}" if r.get("R") else ""

    def group(r: dict) -> str:
        return tex(rd.item_set(r["benchmark"]))

    a = [r for r in rows if r["rq"] == "RQ2"]
    b = sorted((r for r in rows if r["rq"] == "RQ4"), key=lambda r: FACTOR[r["factor"]])  # stable: study order kept
    a_cost = any(r.get("R") for r in a)
    mac = rq_macros()
    n_r = sum(1 for r in rows if r["rq"] == "RQ4" and r.get("R"))
    n_a_r = sum(1 for r in a if r.get("R"))
    if (mac.get("RqMechRReported") != "0" or str(n_r) != mac.get("RqMechRDerived")
            or str(n_a_r) != mac.get("RqAgentWithR")):
        raise SystemExit(f"Supplementary Table 7: {n_r} cost ratios in the RQ4 rows and {n_a_r} in the "
                         f"RQ2 rows of si_rq_ablations.csv; \\RqMechRDerived = {mac.get('RqMechRDerived')}, "
                         f"\\RqAgentWithR = {mac.get('RqAgentWithR')}, \\RqMechRReported = "
                         f"{mac.get('RqMechRReported')}. Every RQ4 ratio is labeled as derived; the RQ2 "
                         "ratios are reported monetary costs of one study; add a cost_source column to the "
                         "CSV and mark reported values before changing this check")

    def num(key: str, one: str, many: str) -> str:  # macro with a noun that agrees with its value
        return rf"\{key}\ " + (one if mac.get(key) == "1" else many)

    def contrast(r: dict) -> str:  # "3 vs 1 agents" -> "3 agents vs 1" (round 2, C-23)
        if r["factor"] == "n_rounds":
            return ROUND_CONTRAST.get(r["study"], r["contrast"])
        return re.sub(r"^(\d+) vs (\d+) agents$", r"\1 agents vs \2", r["contrast"])

    out = [r"\begin{landscape}",
           r"\section*{Supplementary Table 7. Effect of changing one part of a multi-agent system}",
           r"\emergencystretch=3em Each row compares two versions of one multi-agent system that differ in a single "
           "respect, tested in the same study on the same questions and model. Rows meet the admission criteria of the "
           "primary analysis with two exceptions: they need not include the matched single-agent baseline, and the "
           "ST129 rows use PubMedQA, a secondary benchmark (Methods). Rows of one study are not independent. Properties "
           "of a question set that the study did not report are left out. Gain, difference in accuracy (pp); cost "
           "ratio, cost per question of the first version divided by that of the second; blank, not available. "
           + rd.POOL_NOTE,
           "",
           r"\small\setlength{\tabcolsep}{4pt}",
           r"\subsection*{a. Number of agents and rounds (RQ2)}",
           r"Gain is the version with more agents or rounds minus the version with fewer (\RqAgentRows\ agent-number rows "
           rf"from \RqAgentStudies\ studies; {num('RqRoundRows', 'row', 'rows')} on rounds of retrieval from "
           rf"{num('RqRoundStudies', 'study', 'studies')}). Cost ratios are monetary costs reported by ST129.",
           r"\begin{longtable}{@{}lp{5.4cm}p{6.2cm}p{5.2cm}r" + ("r" if a_cost else "") + "@{}}", r"\toprule",
           r"Study & Comparison & Questions & Model & Gain (pp)" + (r" & Cost ratio" if a_cost else "") + r" \\",
           r"\midrule", r"\endhead"]
    prev = None
    for r in a:
        if prev is not None and r["study"] != prev:
            out.append(r"\addlinespace")
        out.append(" & ".join([study_ref(r["study"], refs) if r["study"] != prev else "", tex(contrast(r)), group(r),
                               rd.model(r["model"]), signed(r["delta_pp"])] + ([cost(r)] if a_cost else [])) + r" \\")
        prev = r["study"]
    out += [r"\bottomrule", r"\end{longtable}",
            r"\subsection*{b. Collaboration components (RQ4)}",
            r"Gain is the reported system minus the same system with the component removed or changed, so a positive "
            r"value favors the reported system (\RqMechRows\ rows, \RqMechStudies\ studies, \RqMechFactors\ components). "
            r"No study reported the cost of such a change; the \RqMechRDerived\ cost ratios, from \RqMechWithRStudies\ "
            r"studies, are ours, counted from the described design.",
            r"\begin{longtable}{@{}lp{7.4cm}p{8.2cm}rr@{}}", r"\toprule",
            r"Study & Questions & Model & Gain (pp) & Cost ratio \\", r"\midrule", r"\endhead"]
    missing = {FACTOR[r["factor"]] for r in b} ^ set(COMPONENT)
    if missing:
        raise SystemExit(f"Supplementary Table 7: definitions and components differ: {sorted(missing)}")
    prev = prev_study = None
    for r in b:
        name = FACTOR[r["factor"]]
        if name != prev:
            out.append((r"\addlinespace " if prev else "") + rf"\multicolumn{{5}}{{@{{}}l}}{{\textbf{{{name[0].upper() + name[1:]}}}: "
                       rf"{COMPONENT[name]}}} \\*")
            prev_study = None
        out.append(" & ".join([study_ref(r["study"], refs) if r["study"] != prev_study else "", group(r),
                               rd.model(r["model"]), signed(r["delta_pp"]), cost(r)]) + r" \\")
        prev, prev_study = name, r["study"]
    out += [r"\bottomrule", r"\end{longtable}", r"\normalsize", r"\end{landscape}", ""]
    return out


# Historical 6 (checklists) goes last as npj 8, since the main text first cites it after the RQ tables;
# npj 7 and 8 in the historical builders' text (RQ tables) become npj 6 and 7.
NPJ_NUMBER = {"2": "1", "5": "2", "4": "3", "3": "4", "1": "5", "6": "8", "7": "6", "8": "7"}


def renumber_npj(text: str) -> str:
    """Historical builder numbers -> npj numbers, in headings and in the PRISMA location column."""
    def one(m: re.Match) -> str:
        return m.group(1) + re.sub(r"\b([1-8])\b", lambda k: "\0" + NPJ_NUMBER[k.group(1)], m.group(2))
    return re.sub(r"(Supplementary[ ~]+Tables?[ ~]*)((?:\d(?:--|, | and | or )?)+)", one, text).replace("\0", "")


def data_files() -> list[str]:
    """Repository file behind each part, listed once instead of under every table."""
    files = [("Note 1", "search/strategies/; search/supplement/"), ("Table 1", "screening/S3/study_groups.csv; "
             "analysis/outputs/exclusion_decomposition.csv"), ("Table 2", "tables/si_primary_comparisons.csv"),
             ("Table 3", "tables/si_subgroups.tex"), ("Table 4", "protocol/rob_final_batch01.csv to batch03.csv"),
             ("Table 5", "protocol/amendments.csv; si_amendments_en.csv"), ("Table 6", "tables/si_rq_baselines.csv"),
             ("Table 7", "tables/si_rq_ablations.csv")]
    return [r"\textbf{Data files.} Every table is generated from these files of the repository (Data availability).", "",
            r"\begin{center}\small\begin{tabular}{@{}ll@{}}", r"\toprule", r"Part & File \\", r"\midrule",
            *[f"{a} & {tex(b)} \\\\" for a, b in files], r"\bottomrule", r"\end{tabular}\end{center}", ""]


def main() -> None:
    import os
    primary = [r["study"] for r in read("paper/npj-Digital-Medicine/figures/per_study_data.csv")]
    title = re.search(r"\\newcommand\{\\paperTitle\}\{(.+)\}", (HERE / "parts" / "01_title_abstract.tex")
                      .read_text(encoding="utf-8")).group(1)
    # CJK font for the Chinese search strategies (CNKI): the macOS default, overridable per machine
    # (e.g., NPJ_CJK_FONT=SimSun on Windows) without editing this file.
    cjk = os.environ.get("NPJ_CJK_FONT", "Songti SC")
    doc = [r"% GENERATED by build_supplementary.py -- do not edit by hand. Compile with XeLaTeX.",
           r"\documentclass[10pt]{article}",
           r"\usepackage[a4paper,margin=2.2cm]{geometry}",
           r"\usepackage{graphicx,booktabs,longtable,array,xspace,amsmath,fvextra,xcolor,pdflscape}",
           rf"\usepackage{{xeCJK}}\setCJKmainfont[AutoFakeBold=2.5]{{{cjk}}}\setCJKmonofont{{{cjk}}}",
           r"\xspaceaddexceptions{\% \ensuremath \_ \$ \{ \} \/}",
           r"\usepackage[hidelinks]{hyperref}",  # PDF bookmarks from the headings (navigation)
           r"\setlength{\extrarowheight}{2pt}",  # breathing room between table rows
           r"\input{numbers}", r"\input{numbers_extra}", r"\input{numbers_derived}", r"\input{numbers_rq}",
           r"\begin{document}",
           rf"\begin{{center}}{{\Large Supplementary Information}}\\[4pt]{title}\end{{center}}",
           r"\noindent\textbf{Draft.} Interim results (data lock \DataLockDate).",
           "",
           r"\section*{About this Supplementary Information}",
           r"This document collects the two Supplementary Notes and the eight Supplementary Tables of the article. They are "
           r"numbered in the order the main text first cites them; every value printed here is generated from the "
           r"deposited analysis data, and every study identifier keeps the meaning it has in Supplementary Table 1 "
           r"throughout this document.",
           "",
           r"\textbf{Structure.} Note 1 gives the search strategy: databases, terms, and how each database received them. Note 2 gives the results behind the one-paragraph answers of the main text, including the sensitivity analyses. Supplementary Tables 1 to 5 describe the "
           r"review's data and process: the included studies and their status (Table 1), every primary comparison row "
           r"(Table 2), the descriptive subgroups (Table 3), the risk-of-bias judgments by domain (Table 4), and the "
           r"amendments, deviations, and the correspondence of the analyses to the research questions (Table 5). "
           r"Supplementary Tables 6 and 7 carry the evidence behind the research questions: the single-agent baselines "
           r"of the same model and benchmark across studies (Table 6, RQ1) and the within-study ablations of agent "
           r"number, rounds, and collaboration components (Table 7, RQ2 and RQ4). Table 8 maps the PRISMA 2020, "
           r"PRISMA-S, and SWiM checklist items to their location in the manuscript.",
           "",
           r"\textbf{Conventions.} pp, percentage points; $\Delta$, difference in accuracy (pp) unless stated; $R$, "
           r"ratio of the inference cost per question of the multi-agent system to that of its baseline, in the unit "
           r"given with the value (calls, tokens, or US\$), never pooled across units; NR, not reported; S1--S9, the "
           r"sensitivity analyses (table in Note 2); RQ1--RQ4, the research questions of the main "
           r"text Introduction.",
           "",
           r"\textbf{Contents.}",
           "",
           r"\begin{description}",
           r"\item[Note 1] Search strategies: databases, search terms, rules for each database, and the citation search.",
           r"\item[Note 2] Additional results for the four research questions, with the sensitivity analyses and Supplementary Figures 1 to 3.",
           r"\item[Table 1] Included main-search studies and their status in the primary analysis.",
           r"\item[Table 2] All comparisons in the primary analysis.",
           r"\item[Table 3] Descriptive subgroups of the primary comparisons (model scale, agent number, "
           r"collaboration mechanisms, item difficulty).",
           r"\item[Table 4] Risk of bias of the primary studies by domain.",
           r"\item[Table 5] Amendments and deviations, and the analyses mapped to the research questions.",
           r"\item[Table 6] Single-agent baselines of the same model and benchmark across studies (RQ1).",
           r"\item[Table 7] Effect of changing one part of a multi-agent system: number of agents and rounds (RQ2) and "
           r"collaboration components (RQ4).",
           r"\item[Table 8] PRISMA 2020, PRISMA-S, and SWiM checklists.",
           r"\item[Data 1] Search queries exactly as run (separate text file).",
           r"\end{description}",
           ""] + data_files()
    # Supplementary Tables are numbered in the order the main text first cites them (Nature style). The
    # builders keep their historical numbers (the TAI wrapper relies on them); NPJ_NUMBER maps them here.
    macros = set()
    for f in ("numbers", "numbers_extra", "numbers_derived", "numbers_rq"):
        macros |= set(re.findall(r"\\newcommand\{\\(\w+)\}", (HERE / f"{f}.tex").read_text(encoding="utf-8")))
    doc += rd.note_search(STRATEGIES, macros) + rd.note_citations(r"\SrcCitations") + [r"\clearpage"]
    doc += [r"\input{parts/08_si_note2}", r"\clearpage"]
    # rd.table_comparisons() already carries its npj number; the others go through renumber_npj().
    comparisons = rd.table_comparisons(read("paper/npj-Digital-Medicine/tables/si_primary_comparisons.csv"), fmt, signed)
    included = table_included()
    at = next(i for i, x in enumerate(included) if x.startswith(r"\begin{longtable}"))
    included[at:at] = [r"\textbf{Not listed.} \DvUngroupedReports\ further included reports have not yet been assigned to a "
                       r"study.", ""]
    for part, renumber in ((included, True), (comparisons, False), (table_subgroups(), True),
                           (table_rob(primary), True), (table_amendments(), True)):
        doc += [renumber_npj(x) if renumber else x for x in part] + [r"\clearpage"]
    for part in (table_baselines(), table_ablations()):  # npj numbers already (no renumbering)
        doc += part + [r"\clearpage"]
    doc += [renumber_npj(x) for x in table_prisma()] + [r"\clearpage"]  # checklists last (npj 8)
    # npj typography: left-aligned table text (no stretched gaps) and identifiers in the text font
    doc = [re.sub(r"(?<!arraybackslash\})p\{", r">{\\raggedright\\arraybackslash}p{", x) if x.startswith(r"\begin{longtable}")
           else re.sub(r"\(\\texttt\{([^{}]*)\}\)", r"(\1)", x) for x in doc]
    doc = [x for x in doc if not x.startswith(r"\textbf{Source.}")]  # files are listed once, in data_files()
    first = doc.index(r"\clearpage")  # US spelling except in Note 1 (strategies are quoted as run)
    doc = doc[:first] + american(doc[first:])
    doc.append(r"\end{document}")
    (HERE / "supplementary.tex").write_text("\n".join(doc) + "\n", encoding="utf-8")
    print("wrote supplementary.tex")


if __name__ == "__main__":
    main()
