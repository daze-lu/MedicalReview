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
    # Main-text tables (aux, 2026-12-18): 1 studies, 2 risk-of-bias domains, 3 sensitivity analyses, 4 RQ
    # summary, 5 evaluation standard (Results: Reporting practice), 6 GRADE; Fig. 1 PRISMA flow, Fig. 2 per study.
    # Results section titles as fixed in WRITING_BRIEF_v4.md section 3 (2026-12-17).
    ("1", "Title", "Title"),
    ("2", "Abstract", "Abstract"),
    ("3", "Rationale", "Introduction, paragraphs before the last"),
    ("4", "Objectives", "Introduction, last paragraph (research questions RQ1--RQ4)"),
    ("5", "Eligibility criteria", "Methods: Eligibility criteria"),
    ("6", "Information sources", "Methods: Information sources and search"),
    ("7", "Search strategy", "Methods: Information sources and search; Supplementary Note 1"),
    ("8", "Selection process", "Methods: Selection process"),
    ("9", "Data collection process", "Methods: Data collection and data items; Use of AI agents and large language models"),
    ("10a", "Data items: outcomes", "Methods: Data collection and data items"),
    ("10b", "Data items: other variables", "Methods: Data collection and data items"),
    ("11", "Study risk of bias assessment", "Methods: Risk of bias"),
    ("12", "Effect measures", "Methods: Data collection and data items; Synthesis"),
    ("13a", "Synthesis: eligibility for each synthesis", "Methods: Synthesis"),
    ("13b", "Synthesis: data preparation", "Methods: Data collection and data items (matched baseline, tie sets); Synthesis"),
    ("13c", "Synthesis: tabulation and display", "Results: Tables 1, 3 and 4, Fig. 2; Supplementary Tables 5, 7 and 8"),
    ("13d", "Synthesis: methods", "Methods: Synthesis; Statistics and reproducibility"),
    ("13e", "Synthesis: heterogeneity", "Methods: Synthesis"),
    ("13f", "Synthesis: sensitivity analyses", "Methods: Synthesis"),
    ("14", "Reporting bias assessment", "Methods: Reporting bias and certainty of evidence"),
    ("15", "Certainty assessment", "Methods: Reporting bias and certainty of evidence"),
    ("16a", "Study selection", "Results: Study selection; Fig. 1"),
    ("16b", "Excluded studies that might appear to meet the criteria", "Not compiled separately (deviation, Supplementary Table 1); included studies not admitted to synthesis, with reasons: Results: Study selection; Supplementary Table 2; reason codes of every full-text exclusion: screening records (Data availability)"),
    ("17", "Study characteristics", "Results: Characteristics of the primary studies; Table 1; Supplementary Table 2 (all included studies)"),
    ("18", "Risk of bias in studies", "Results: Risk of bias; Table 2; Supplementary Table 3"),
    ("19", "Results of individual studies", "Table 1; Fig. 2; Supplementary Tables 5, 7 and 8"),
    ("20a", "Results of syntheses: characteristics", "Results: Characteristics of the primary studies; Risk of bias; Reporting practice; Tables 2 and 5"),
    ("20b", "Results of syntheses: statistical results", "Results: Size of the gain and dependence on the comparator (median, CI, sign test); Inference cost, number of agents and rounds, and self-consistency; Item difficulty; Collaboration mechanisms; Table 4"),
    ("20c", "Results of syntheses: heterogeneity", "Results: Size of the gain and dependence on the comparator; Inference cost, number of agents and rounds, and self-consistency; Item difficulty; Collaboration mechanisms; Supplementary Tables 4, 7 and 8"),
    ("20d", "Results of syntheses: sensitivity analyses", "Results: Size of the gain and dependence on the comparator; Table 3"),
    ("21", "Reporting biases", "Results: Reporting bias and certainty of evidence"),
    ("22", "Certainty of evidence", "Results: Reporting bias and certainty of evidence; Table 6"),
    ("23a", "Discussion: interpretation", "Discussion"),
    ("23b", "Discussion: limitations of the evidence", "Discussion"),
    ("23c", "Discussion: limitations of the review process", "Discussion"),
    ("23d", "Discussion: implications", "Discussion; Table 5"),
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
    ("8", "Full search strategies", "Supplementary Note 1"),
    ("9", "Limits and restrictions", "Methods: Information sources and search (date limits; no language or document-type limits)"),
    ("10", "Search filters", "Supplementary Note 1 (no published filter used; strategies as run)"),
    ("11", "Prior work", "Methods: Information sources and search (strategies written for this review)"),
    ("12", "Updates", "Methods: Information sources and search (the main search was not updated; supplementary searches of further sources on 1 October and 6 December 2026)"),
    ("13", "Dates of searches", "Methods: Information sources and search; Supplementary Note 1"),
    ("14", "Peer review", "Methods: Information sources and search (PRESS check by an AI agent)"),
    ("15", "Total records", "Methods: Information sources and search (records per source); Fig. 1"),
    ("16", "Deduplication", "Methods: Information sources and search (script of the review; pairs with similar titles listed but not merged; no manual check recorded, Supplementary Table 1)"),
]

_NPJ_PRISMA, _NPJ_PRISMA_S = PRISMA, PRISMA_S

SWIM = [  # (item, topic, location); SWiM reporting guideline (Campbell et al., BMJ 2020), items 1a-9
    ("1a", "Grouping studies for synthesis: groups and rationale", "Methods: Eligibility criteria (benchmark tiers; evaluation groups by version, split and sampling); Synthesis (admission to the primary analysis; analyses by research question; subgroups)"),
    ("1b", "Grouping studies for synthesis: changes after the protocol", "Methods: Protocol, registration, and deviations; Synthesis; Supplementary Table 1"),
    ("2", "Standardized metric and transformation methods", "Methods: Data collection and data items (accuracy gain in percentage points; cost ratio per metric, never pooled)"),
    ("3", "Synthesis methods", "Methods: Synthesis (no meta-analysis, with reasons; medians); Statistics and reproducibility (cluster bootstrap intervals; sign test)"),
    ("4", "Criteria used to prioritize results for summary and synthesis", "Methods: Data collection and data items (matched-baseline hierarchy; tie sets); Synthesis (admission criteria; headline summary)"),
    ("5", "Investigation of heterogeneity in reported effects", "Methods: Synthesis (subgroups; sensitivity analyses; within-study ablations); Results: Size of the gain and dependence on the comparator (sensitivity analyses; baseline variation across studies); Inference cost, number of agents and rounds, and self-consistency; Item difficulty; Collaboration mechanisms; Supplementary Tables 4, 7 and 8"),
    ("6", "Certainty of evidence", "Methods: Reporting bias and certainty of evidence; Results: Reporting bias and certainty of evidence; Table 6"),
    ("7", "Data presentation methods", "Methods: Statistics and reproducibility; Tables 1 and 4; Fig. 2; Supplementary Tables 5, 7 and 8"),
    ("8", "Reporting results", "Results: Size of the gain and dependence on the comparator; Inference cost, number of agents and rounds, and self-consistency; Item difficulty; Collaboration mechanisms; Tables 3 and 4"),
    ("9", "Limitations of the synthesis", "Discussion"),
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
     "Relative error reduction ($\\Delta$Acc$/(100-$baseline accuracy$)$), a pre-specified output that "
     "needs no cost data, not computed.", "--"),
    ("Deviation", "analysis",
     "Subgroup interaction tests not run in this interim analysis; subgroup medians reported descriptively. "
     "The sign test that the analysis plan lists for the SWiM summary was run, on study-level medians "
     "(Methods).", "Yes"),
]
RQ_ROW_PREFIXES = ("Research questions regrouped", "Cells for the spread of single-agent baseline",
                   "Post hoc analyses added when the research", "Exact sign tests of H1--H4",
                   "Within-study ablations that change", "Spread of single-agent baseline accuracy",
                   "Collaboration-component ablations (RQ4)", "Expected chance excess of the strongest")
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
# (Methods, Protocol paragraph): H1 and H4 to RQ2, H2 to RQ1, H3 to RQ3.
RQ_CORRESPONDENCE = [
    ("Matched-baseline gain (primary analysis)", "RQ1",
     "Pre-specified primary analysis"),
    ("Strongest reported single agent (S6); single-agent baseline variation across studies", "RQ1",
     "Pre-specified S6; the earlier post hoc adjustments (coarsened baseline cells; restriction to "
     "baselines without tools or retrieval) are retained and listed above"),
    ("Number of agents, discussion rounds, inference cost", "RQ2 (H1)",
     "Pre-specified contrasts; the agent-count curve rules (more-minus-fewer orientation, ladder "
     "detection at three or more counts) were fixed later and are labeled post hoc clarification"),
    ("Self-consistency at equal budget", "RQ2 (H4)",
     "Pre-specified; the near-equal-cost window (R between 0.8 and 1.25, any unit) is a previous post "
     "hoc extension, fixed at these bounds and not widened afterwards"),
    ("Difficulty stratification as reported by each study", "RQ3 (H3)",
     "Pre-specified"),
    ("External item-response-theory + per-item re-analysis", "RQ3",
     "Exploratory; verification status in Methods: candidate scores; stratification complete for the "
     "studies with released per-item results; validation not complete; feeds no primary estimate"),
    ("Collaboration-mechanism ablations", "RQ4",
     "Pre-specified taxonomy (six codebook factors) and the post hoc extension to every "
     "single-component ablation, labeled apart"),
]


def table_amendments() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/si_amendments_en.csv")
    out = [r"\section*{Supplementary Table 1. Amendments and deviations}",
           r"\emergencystretch=3em "  # file names in legends (global from here; also set in Supplementary Table 1)
           "Amendments are those of the amendment log, summarized in English (deposited data; file "
           "\\texttt{protocol/}\\allowbreak\\texttt{amendments.csv}). A-series, "
           "amendments to protocol sections, each with an entry in the decision log; AM-series, amendments "
           "to the risk-of-bias instrument, the extraction schema and the sensitivity analyses, raised in the "
           "assessment and extraction agents' reports and logged without a decision-log entry. Deviations "
           "were not entered in that log when they occurred and are recorded in the decision log, the "
           "execution log or the analysis code; they are listed by date, then by stage. ``Outcome data "
           "seen'' states whether any outcome data had been seen when the change was made; for the A-series "
           "of 25 September 2026 these were pilot data.",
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
            "Introduction; hypotheses map as H1 and H4 to RQ2, H2 to RQ1, and H3 to RQ3):",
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
    legend = (r"\emergencystretch=3em "  # long file names in the legend; global from here
              "All studies included from the main search at the time of writing, with the first report of each "
              "study (title as recorded in the study grouping, and its DOI or arXiv identifier from the "
              "screening records) and the first admission criterion of the primary analysis that the study "
              "fails, or ``Awaiting extraction'' for the studies included after the first extraction rounds "
              "whose comparison tables are not yet built (deposited data; files "
              "\\texttt{screening/}\\allowbreak\\texttt{S3/}\\allowbreak\\texttt{study\\_groups.csv} and "
              "\\texttt{analysis/}\\allowbreak\\texttt{outputs/}\\allowbreak\\texttt{exclusion\\_}\\allowbreak\\texttt{decomposition.csv}). "
              "Year, publication year of the earliest report of the study. Studies in the primary analysis "
              "are cited in the main text (Table 1)")
    legend += (", with their reference number in brackets; for these studies the report of record is the "
               "reference cited there, whose title and year can differ from the first report." if refs else
               "; for these studies the report of record is the reference cited there, whose title and year "
               "can differ from the first report.")
    out = [r"\section*{Supplementary Table 2. Included main-search studies and their status in the primary analysis}",
           legend,
           r"\begin{longtable}{@{}p{1.3cm}p{8.4cm}p{0.8cm}p{4.3cm}@{}}", r"\toprule",
           r"Study & First report (identifier) & Year & Status \\", r"\midrule", r"\endhead"]
    exd_by_id = {r["study_id"]: r for r in exd}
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
           "Final judgments; the cited text location and reason for every judgment are in the deposited "
           "data (files \\texttt{protocol/}\\allowbreak\\texttt{rob\\_final\\_batch01--03.csv}). D1, baseline comparability; D2, evaluation "
           "set and sampling; D3, model-version traceability; D4, randomness and uncertainty; D5, selective "
           "reporting; D6, separability of attribution; Some, some concerns. Studies are in the order of Table 1 of "
           "the main text (descending median gain).",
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
    text = re.sub(r"(CIhi)\]", r"\1{}]", text)  # \xspace would put a space before the closing bracket
    return [text]


def table_comparisons() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/tables/si_primary_comparisons.csv")
    out = [r"\begin{landscape}", r"\section*{Supplementary Table 5. Primary comparison rows}",
           "Every row of the primary analysis before tie sets were reduced "
           "(deposited data; file \\texttt{tables/si\\_primary\\_comparisons.csv}). "
           "Arm and backbone are taken from the condition key; evaluation group is benchmark | version | split | "
           "sampling. Acc, accuracy (\\%); $\\Delta$, gain (pp); Tie, tie set (numbered within the study); $R$, cost ratio with "
           "its metric; Best, accuracy of the strongest reported single agent (S6). "
           "Codes: \\texttt{nr}, not reported (e.g., \\texttt{opt\\_nr}, number of options not reported; "
           "\\texttt{split\\_nr}, split not reported). Sampling: \\texttt{full}, the whole split; "
           "\\texttt{topical\\_subset}, a clinical-topic subset; \\texttt{difficulty\\_subset} (written "
           "\\texttt{hard\\_subset} in the first extraction batch), a subset selected by difficulty; "
           "\\texttt{unspecified\\_subsample}, a subsample whose construction is not stated; "
           "\\texttt{custom\\_test}, a test set assembled by the study's authors. Version codes give region, "
           "language and number of options (e.g., \\texttt{us\\_en\\_4opt}). Baselines are named by "
           "prompting and shot setting (e.g., \\texttt{zero-shot-direct}) or by what the single agent used "
           "(e.g., \\texttt{single-agent-RAG}). Backbone identifiers such as \\texttt{pool6\\_7to8b\\_hetero} "
           "or \\texttt{combo\\_125} name systems built from several models, whose members are given in the "
           "study's reconciled extraction table.",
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
           f"Location of each {names} item in the manuscript (section titles of the main text)."
           + (" SWiM, Synthesis Without Meta-analysis reporting guideline (Campbell et al., BMJ 2020)." if swim else ""),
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
           "Each block is one cell: a benchmark (all its versions, splits and item sets) and a model. A study's "
           "value is the median accuracy of the matched single-agent baselines that the study ran itself in "
           "that cell (baselines quoted from other papers excluded); peer-reviewed studies and primary-tier "
           "benchmarks only; item sets selected by difficulty (hard subsets) excluded, as they belong to item "
           "difficulty (RQ3). The protocol estimates the range of baseline accuracy across studies, "
           r"$\delta_{\mathrm{base}}$ (highest minus lowest study value; last line of each block), only where "
           "at least three studies contribute. It specified cells of one evaluation group and one model, none of "
           "which reached three studies, so cells were coarsened to benchmark and model (Supplementary Table 5); "
           r"\RqBaseCellsTwo\ cells had two or more studies, and the \RqBaseAllCells\ with three or more are "
           "shown. Column without tools or retrieval: the main text reports $\\delta_{\\mathrm{base}}$ over "
           "single-agent baselines without tools or retrieval only, with an identical value that studies "
           "of one shared-baseline group report counted once (Supplementary Table 5); these baselines still differ "
           "in prompting, number of options and item set. Values: yes, the value enters the "
           r"$\delta_{\mathrm{base}}$ without tools or retrieval of its cell; shared value, identical to the value "
           "of another study of the same shared-baseline group and counted once with it; no, a baseline with tools "
           "or retrieval, or a value whose cell keeps fewer than three studies without tools or retrieval. "
           r"$\delta_{\mathrm{base}}$ without tools or retrieval could be estimated in \RqBaseCells\ cells (\RqBaseCellStudies\ studies; "
           r"\RqBaseRangeMin\ to \RqBaseRangeMax\ pp); with all baseline types kept, the \RqBaseAllCells\ cells "
           r"range from \RqBaseAllRangeMin\ to \RqBaseAllRangeMax\ pp. "
           "Study, identifier as in Supplementary Table 1, with the reference number of the main text where it "
           "is cited there. Acc, baseline accuracy (\\%); Items, number of items evaluated; Options, answer "
           "options per item; NR, not reported. Item set: whole split, every item of the split; topical subset, "
           "items on selected clinical topics; subsample, a subsample whose construction is not stated. "
           "Baseline: zero-shot and few-shot, a direct answer without chain of thought; CoT self-consistency, "
           "chain-of-thought answers sampled several times and the majority answer taken; with tools and with "
           "retrieval, a single agent that could call tools or retrieve documents. Within a cell, studies differ "
           "in item set (whole splits, subsamples and topical subsets are all kept), number of options and "
           "baseline configuration, as the columns show. Deposited data; file "
           r"\texttt{tables/si\_rq\_baselines.csv}.",
           r"\begin{center}\small\setlength{\tabcolsep}{4pt}",
           r"\begin{longtable}{@{}llp{1.5cm}rrrlll@{}}", r"\toprule",
           r"Benchmark & Model & Study & Acc & Items & Options & Item set & Baseline & \shortstack[l]{Without tools\\or retrieval} \\", r"\midrule", r"\endhead"]
    for i, (key, rs) in enumerate(sorted(cells.items())):
        if i:
            out.append(r"\midrule")
        for j, r in enumerate(sorted(rs, key=lambda x: float(x["baseline_acc"]))):
            head = (tex(BENCHMARK.get(key[0], key[0])), tex(key[1])) if j == 0 else ("", "")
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
        return f"{fmt(r['R'], 2)} {tex(r.get('cost_metric') or ABLATION_R_METRIC)}" if r.get("R") else ""

    def group(r: dict) -> str:
        return tex(r["benchmark"].replace("|", " | "))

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
           r"\section*{Supplementary Table 7. Within-study ablations of the number of agents, rounds and "
           r"collaboration components}",
           "Each row compares a multi-agent system with a version of the same system, in the same study and on "
           "the same items and model, that differs in one respect: the number of agents, the number of rounds, "
           "or one collaboration component. Rows meet the admission criteria of the primary "
           "analysis (peer-reviewed study, primary-tier benchmark, comparison matched on model and items, no "
           "attribution flag; Methods), with its equal-retrieval condition applied, except that they need not "
           "carry the matched baseline. $\\Delta$, difference in accuracy (pp). "
           r"\textbf{a}, number of agents (\RqAgentRows\ rows, \RqAgentStudies\ studies) and of rounds "
           rf"({num('RqRoundRows', 'row', 'rows')}, {num('RqRoundStudies', 'study', 'studies')}: rounds "
           "of retrieval exploration; RQ2): $\\Delta$ is the version with more agents or rounds minus the version "
           "with fewer, whichever of the two the study reported as its system. "
           r"\textbf{b}, collaboration components (\RqMechRows\ rows, \RqMechStudies\ studies, \RqMechFactors\ "
           r"components; RQ4): $\Delta$ is the reported system minus the same system with the component removed "
           "or changed (the ablated version), so a positive value favors the reported system. Components: "
           "adaptive routing, each question sent to one of several configurations according to its estimated "
           "difficulty, complexity or type (one of the six factors that the codebook designated; Supplementary "
           "Table 5); answer aggregation, how the final "
           "answer is formed (vote, judge or synthesis); confidence weighting, agents' stated confidence used in "
           "the answer; context sharing, what agents pass to one another; debate, agents criticize and revise "
           "one another's answers; expert recruitment, expert roles chosen for each question; hierarchy, a "
           "higher-level agent that combines the outputs of other agents; memory, experience kept across "
           "questions; recruitment scoring, the scoring by which agents are selected to take part; role "
           "division, explicit division of roles; self-refinement, an agent revises its own output after "
           "feedback; topology, which agents exchange messages with which; verification, a dedicated verifying "
           "or critiquing agent or step. "
           + r"$R$, ratio of the inference cost per question of the reported system to that of its ablated "
           r"version. Panel b: derived by us from the architecture that the study describes "
           r"(\RqMechRDerived\ rows of \RqMechWithRStudies\ studies); no study reported the cost of a "
           r"mechanism ablation (reported ratios: \RqMechRReported); blank, no ratio could be derived. "
           r"Panel a: \RqAgentWithR\ of the \RqAgentRows\ agent-number rows carry a reported monetary cost "
           r"ratio from one study; in every such row the multi-agent system was the more expensive arm. "
           + "Study, identifier as in Supplementary Table 1, with the reference number of the main text where it "
           "is cited there. Evaluation group as in Supplementary Table 2 (benchmark | version | split | "
           "sampling). Model, the backbone identifier as extracted; identifiers joined by + or \\_\\_ give the "
           "model of each role (for example classification and debate models, or agent and evaluator models), "
           "and identifiers such as \\texttt{combo\\_125} or \\texttt{pool6\\_7to8b\\_hetero} name systems built "
           "from several models. Rows of one study are not independent. Deposited data; file "
           r"\texttt{tables/si\_rq\_ablations.csv}.",
           r"\scriptsize\setlength{\tabcolsep}{3pt}",
           r"\subsection*{a. Number of agents and rounds (RQ2)}",
           r"\begin{longtable}{@{}lp{2.6cm}p{6.6cm}p{5.4cm}r" + ("l" if a_cost else "") + "@{}}", r"\toprule",
           r"Study & Contrast & Evaluation group & Model & $\Delta$" + (r" & $R$" if a_cost else "") + r" \\",
           r"\midrule", r"\endhead"]
    for r in a:
        out.append(" & ".join([study_ref(r["study"], refs), tex(contrast(r)), group(r), tex(r["model"]),
                               signed(r["delta_pp"])] + ([cost(r)] if a_cost else [])) + r" \\")
    out += [r"\bottomrule", r"\end{longtable}",
            r"\subsection*{b. Collaboration components (RQ4)}",
            r"\begin{longtable}{@{}p{2.6cm}lp{6.6cm}p{5.4cm}rl@{}}", r"\toprule",
            r"Component & Study & Evaluation group & Model & $\Delta$ & $R$ (derived) \\", r"\midrule", r"\endhead"]
    prev = None
    for r in b:
        name = FACTOR[r["factor"]]
        if prev is not None and name != prev:
            out.append(r"\addlinespace")
        out.append(" & ".join([tex(name) if name != prev else "", study_ref(r["study"], refs), group(r),
                               tex(r["model"]), signed(r["delta_pp"]), cost(r)]) + r" \\")
        prev = name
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


def main() -> None:
    primary = [r["study"] for r in read("paper/npj-Digital-Medicine/figures/per_study_data.csv")]
    title = re.search(r"\\newcommand\{\\paperTitle\}\{(.+)\}", (HERE / "parts" / "01_title_abstract.tex")
                      .read_text(encoding="utf-8")).group(1)
    doc = [r"% GENERATED by build_supplementary.py -- do not edit by hand. Compile with XeLaTeX.",
           r"\documentclass[10pt]{article}",
           r"\usepackage[a4paper,margin=2.2cm]{geometry}",
           r"\usepackage{booktabs,longtable,array,xspace,amsmath,fvextra,xcolor,pdflscape}",
           r"\usepackage{xeCJK}\setCJKmainfont{Songti SC}\setCJKmonofont{Songti SC}",
           r"\xspaceaddexceptions{\% \ensuremath \_ \$ \{ \} \/}",
           r"\input{numbers}", r"\input{numbers_extra}", r"\input{numbers_derived}", r"\input{numbers_rq}",
           r"\begin{document}",
           rf"\begin{{center}}{{\Large Supplementary Information}}\\[4pt]{title}\end{{center}}",
           r"\noindent\textbf{Draft.} Interim results (data lock \DataLockDate); numbers are regenerated from the "
           r"analysis outputs by \texttt{emit\_manuscript\_numbers.py}, \texttt{emit\_derived\_numbers.py} and "
           r"\texttt{emit\_rq\_numbers.py}, as in the main text. File names and decision identifiers refer to the deposited "
           r"repository (Data availability).",
           ""]
    # Supplementary Tables are numbered in the order the main text first cites them (Nature style). The
    # builders keep their historical numbers (the TAI wrapper relies on them); NPJ_NUMBER maps them here.
    for part in (note_strategies() + note_citation_search(), table_included(), table_comparisons(),
                 table_subgroups(), table_rob(primary), table_amendments()):
        doc += [renumber_npj(x) for x in part] + [r"\clearpage"]
    for part in (table_baselines(), table_ablations()):  # npj numbers already (no renumbering)
        doc += part + [r"\clearpage"]
    doc += [renumber_npj(x) for x in table_prisma()] + [r"\clearpage"]  # checklists last (npj 8)
    first = doc.index(r"\clearpage")  # US spelling except in Note 1 (strategies are quoted as run)
    doc = doc[:first] + american(doc[first:])
    doc.append(r"\end{document}")
    (HERE / "supplementary.tex").write_text("\n".join(doc) + "\n", encoding="utf-8")
    print("wrote supplementary.tex")


if __name__ == "__main__":
    main()
