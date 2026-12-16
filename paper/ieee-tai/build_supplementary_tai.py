#!/usr/bin/env python3
"""Build supplementary.tex for the IEEE TAI version (anonymised for double-anonymous review).

Reuses the table builders of paper/npj-Digital-Medicine/build_supplementary.py, so both versions show
the same generated content, and changes only what differs for TAI:
  * the institution name in strategy file headers and paths is masked (double-anonymous review);
  * the amendments table adds the deviations that the TAI text discloses (rows in DEVIATIONS_TAI,
    each with the project record it comes from);
  * the PRISMA 2020 checklist points to the TAI section numbers;
  * table references use IEEE numbering (Table I ...).

Run after build_tai.py (which copies the number macros into shared/), then compile with XeLaTeX
(the CNKI strategy contains Chinese text):

    python3 build_supplementary_tai.py
    latexmk -xelatex -interaction=nonstopmode supplementary.tex
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NPJ = HERE.parent / "npj-Digital-Medicine"

spec = importlib.util.spec_from_file_location("npj_si", NPJ / "build_supplementary.py")
si = importlib.util.module_from_spec(spec)
spec.loader.exec_module(si)

MASK = [("studies authored by the investigator or the investigator's group",
         "studies co-authored by a member of the review team"),
        ("assigns to the investigator", "assigns to the review lead"),
        ("unlv_2026-10-17", "[institution]_2026-10-17"), ("unlv\\_2026-10-17", "[institution]\\_2026-10-17"),
        ("UNLV", "[institution]"), ("the investigator's authorisation", "the review lead's authorisation"),
        ("the investigator arbitrates", "the review lead arbitrates"),
        ("confirmed one by one by the investigator", "confirmed one by one by the review lead"),
        ("by the investigator", "by the review lead"),
        ("Preprint only (X11 under A-012)", "Preprint only (not admitted)"),
        ("Included main-arm studies", "Included main-search studies"),
        ("SB6 closed-source or undisclosed.", "SB6 closed-source, undisclosed, or a system built from models of different bands."),
        ("SB6 (closed-source or undisclosed)", "SB6 (closed-source, undisclosed or mixed bands)")]

# US spelling for the prose of the supplement (not applied to Note S1, whose strategies are quoted as run).
US = [(r"\b([Aa])nonymis", r"\1nonymiz"), (r"\b([Oo])rganis", r"\1rganiz"), (r"\b([Nn])ormalis", r"\1ormaliz"),
      (r"\b([Ss])ummaris", r"\1ummariz"), (r"\b([Rr])andomis", r"\1andomiz"), (r"\b([Aa])uthoris", r"\1uthoriz"),
      (r"\b([Ss])pecialis", r"\1pecializ"), (r"\b([Ff])inalis", r"\1inaliz"), (r"\b([Hh])armonis", r"\1armoniz"),
      (r"\b([Pp])rioritis", r"\1rioritiz"), (r"\b([Rr])ecognis", r"\1ecogniz"), (r"\b([Cc])haracteris", r"\1haracteriz"),
      (r"\b([Ss])tandardis", r"\1tandardiz"), (r"\b([Cc])ategoris", r"\1ategoriz"), (r"\b([Ee])mphasis(e|ed|es)\b", r"\1mphasiz\2"),
      (r"\b([Jj])udgement", r"\1udgment"), (r"\b([Aa])nalys(ed|ing)\b", r"\1nalyz\2"), (r"\b([Ff])avour", r"\1avor"),
      (r"\b([Bb])ehaviour", r"\1ehavior"), (r"\b([Ll])abelled", r"\1abeled"), (r"\b([Mm])odelling", r"\1odeling")]


def american(lines: list[str]) -> list[str]:
    out = []
    for x in lines:
        for a, b in US:
            x = re.sub(a, b, x)
        out.append(x)
    return out

# Deviations disclosed in the TAI text but not rows of si_amendments_en.csv. Source records in brackets
# (not printed): decision-log D-042 (2026-12-16); grade_framework_v1.md header; decision-log D-011/D-013
# and extraction/schema_v1.6.json (tie set); design/plan.md sections 2 and 9 versus analysis outputs;
# protocol section 4 versus search-log.csv; execution-log spot-check entries; analysis code (S8/S9 source).
DEVIATIONS_TAI = [
    ("Deviation", "2026-12-16",
     "S6 comparator rule made explicit (most accurate single-agent result for the same evaluation group on "
     "the model or models of the multi-agent arm; otherwise the best matched-baseline candidate) and values "
     "corrected against the source tables in seven studies (copied across benchmarks, missing, or from a "
     "model outside the system) after S6 had first been computed; one risk-of-bias record re-keyed to the "
     "study it had been merged into.", "Yes"),
    ("Deviation", "during review",
     "GRADE domain thresholds written into a framework document before grading, after the extraction "
     "agents' provisional estimates had been seen.", "Yes (extraction-arm estimates)"),
    ("Deviation", "2026-10-02",
     "Final tie-break of the baseline hierarchy (lowest condition identifier) replaced by the median of the "
     "tied baselines (tie set), after pilot extraction showed that the identifier decided about a third of "
     "primary rows.", "Pilot data"),
    ("Deviation", "analysis",
     "Registered accuracy--cost outputs (cost-efficiency measures, Pareto fronts per evaluation group, "
     "recommendation matrix, between-study spread of baselines) not computed because cost ratios were "
     "available for too few rows; within-study tests of H1--H4 not yet run.", "Yes"),
    ("Deviation", "search",
     "DBLP, the first 200 Google Scholar results, backward citation tracking of included studies and "
     "searches for other work by their authors, all named in the protocol, not carried out.", "--"),
    ("Deviation", "screening",
     "Spot check of about 10% of each stage's exclusions by the investigator sampled but not completed.",
     "--"),
    ("Deviation", "analysis",
     "S8, S9 and the peer-reviewed versus preprint-only comparison computed from reconciled studies only; "
     "further eligible studies in the unreconciled extraction tables not included.", "Yes"),
    ("Deviation", "2026-12-16",
     "Publication status of one study corrected from preprint to peer-reviewed: its reconciled values were "
     "already taken from the peer-reviewed report (Findings of ACL 2026), but the status field still read "
     "preprint, so the study had been kept out of the primary analysis (decision D-043).", "Yes"),
    ("Deviation", "2026-12-13 onwards",
     "Preprint-only studies reported as included studies not admitted to the syntheses, rather than as "
     "exclusions (code X11) as A-012 specifies, because the search for their peer-reviewed versions was "
     "not complete.", "Yes"),
    ("Deviation", "screening",
     "Full-text calibration set of 12 records instead of at least 60; supplementary search screened without "
     "a new calibration; OpenAlex records screened with the supplementary search instead of being merged "
     "into the main pool.", "--"),
    ("Deviation", "screening",
     "Three of the 16 full-text adjudication rules written after the list of disagreements had been seen "
     "(applied to every record). Disagreements about the study with author overlap not adjudicated "
     "independently of the team member concerned.", "No (outcome values never consulted)"),
    ("Deviation", "extraction",
     "Recalibration rule (extraction disagreement above 10%) replaced by a written row rule and "
     "reconciliation of every difference against the source text; authors not contacted for missing data "
     "(protocol: 21-day window).", "Yes (extraction data)"),
    ("Deviation", "analysis",
     "Cost outcome not graded separately as the protocol requires; cost metric taken in the order of the "
     "extraction schema (monetary cost first), whereas one protocol section names calls per question as "
     "the main metric; subgroup interaction tests not run; proposed versus re-run competitor systems added "
     "as a post hoc contrast.", "Yes"),
]

PRISMA_TAI = [  # (item, topic, location in main.tex or the SI)
    ("1", "Title", "Title"),
    ("2", "Abstract", "Abstract"),
    ("3", "Rationale", "Sec. I, paragraphs 1--2; Sec. II"),
    ("4", "Objectives", "Sec. I, paragraph 3 (RQ1--RQ3)"),
    ("5", "Eligibility criteria", "Sec. III-B"),
    ("6", "Information sources", "Sec. III-C"),
    ("7", "Search strategy", "Sec. III-C; Supplementary Note S1"),
    ("8", "Selection process", "Sec. III-D"),
    ("9", "Data collection process", "Sec. III-E"),
    ("10a", "Data items: outcomes", "Sec. III-E"),
    ("10b", "Data items: other variables", "Sec. III-E, last paragraph"),
    ("11", "Study risk of bias assessment", "Sec. III-F"),
    ("12", "Effect measures", "Sec. III-E; Sec. III-G"),
    ("13a", "Synthesis: eligibility for each synthesis", "Sec. III-G, paragraph 1"),
    ("13b", "Synthesis: data preparation", "Sec. III-E (matched baseline, tie sets); Sec. III-G"),
    ("13c", "Synthesis: tabulation and display", "Tables I, III; Fig. 2; Supplementary Table S3"),
    ("13d", "Synthesis: methods", "Sec. III-G, paragraph 2"),
    ("13e", "Synthesis: heterogeneity", "Sec. III-G, paragraph 3"),
    ("13f", "Synthesis: sensitivity analyses", "Sec. III-G, paragraph 4"),
    ("14", "Reporting bias assessment", "Sec. III-H"),
    ("15", "Certainty assessment", "Sec. III-H"),
    ("16a", "Study selection", "Sec. IV-A; Fig. 1"),
    ("16b", "Excluded studies that might appear to meet the criteria", "Not compiled separately; included studies not admitted to synthesis, with reasons: Sec. IV-A, Table S2; reason codes of every full-text exclusion: screening records (Data and Code Availability)"),
    ("17", "Study characteristics", "Sec. IV-B; Table I"),
    ("18", "Risk of bias in studies", "Sec. IV-C; Table II; Supplementary Table S5"),
    ("19", "Results of individual studies", "Table I; Fig. 2; Supplementary Table S3"),
    ("20a", "Results of syntheses: characteristics", "Sec. IV-B"),
    ("20b", "Results of syntheses: statistical results", "Sec. IV-D; Sec. IV-E"),
    ("20c", "Results of syntheses: heterogeneity", "Sec. IV-D; Sec. IV-H; Supplementary Table S4"),
    ("20d", "Results of syntheses: sensitivity analyses", "Sec. IV-F; Table III"),
    ("21", "Reporting biases", "Sec. IV-J"),
    ("22", "Certainty of evidence", "Sec. IV-J; Table V"),
    ("23a", "Discussion: interpretation", "Sec. V-A; Sec. V-B"),
    ("23b", "Discussion: limitations of the evidence", "Sec. V-C, paragraph 1"),
    ("23c", "Discussion: limitations of the review process", "Sec. V-C, paragraph 2"),
    ("23d", "Discussion: implications", "Sec. V-D; Table IV; Sec. VI"),
    ("24a", "Registration", "Sec. III-A"),
    ("24b", "Protocol", "Sec. III-A"),
    ("24c", "Amendments", "Sec. III-A; Supplementary Table S1"),
    ("25", "Support", "Acknowledgment (final version; withheld for double-anonymous review)"),
    ("26", "Competing interests", "Sec. III-F (author overlap); Competing Interests (final version)"),
    ("27", "Availability of data, code and other materials", "Data and Code Availability"),
]


def mask(text: str) -> str:
    for a, b in MASK:
        text = text.replace(a, b)
    return text


def renumber(lines: list[str]) -> list[str]:
    """npj headings 'Supplementary Table 1.' -> 'Table S1.'; main-text 'Table 1' -> 'Table I'."""
    out = []
    for s in lines:
        # TAI order of first citation: comparisons (npj 5) become S3, risk of bias (npj 3) becomes S5.
        s = re.sub(r"Supplementary Table (\d)", lambda m: "Table S" + {"3": "5", "5": "3"}.get(m.group(1), m.group(1)), s)
        s = re.sub(r"Table S(\d)\.", r"Table S\1.", s)
        s = re.sub(r"Supplementary Note 1\.", "Note S1.", s)
        s = s.replace("main text (Table 1)", "main text (Table I)")
        out.append(s)
    return out


def note_citation_search() -> list[str]:
    """Citation search of 25 September 2026 (search/formal/citation_search.py): seeds, filter, terms."""
    import sys
    sys.path.insert(0, str(si.ROOT / "search" / "formal"))
    import build_strategies as bs  # noqa: E402  (defines the facets; no side effects at import)
    import citation_search as cs  # noqa: E402
    seeds = "; ".join(f"{si.tex(name)} ({si.tex(key.replace('ARXIV:', 'arXiv:'))})"
                      for name, key in cs.DATASET_PAPERS.items())
    terms = "; ".join(si.tex(t) for _, t in bs.FACETS["A_multiagent"])
    return [r"\subsection*{Citation search (run 25 September 2026)}",
            r"\texttt{search/formal/citation\_search.py}. Platform: Semantic Scholar Graph API, endpoint "
            r"\texttt{paper/\{id\}/citations}. Seeds (source papers of nine benchmarks; MMLU was not a seed): "
            + seeds + ". Filter: citing works with a publication year of 2022 or later, or no year, whose "
            r"title or abstract matches the multi-agent concept of the main strategies (case-insensitive; "
            r"\texttt{*} marks truncation): " + terms + r". Records kept: \SrcCitations.", ""]


def table_amendments() -> list[str]:
    out = si.table_amendments()
    out.insert(2, "A-001 to A-006 were made before protocol version 1.0 was frozen on 25 September 2026; the "
                  "identifier A-008 was not assigned. ``Review lead'' is the investigator named in the protocol. Combined "
                  "effect of D-042 and D-043 on S6: median \\TaiSSixPreMedian\\ pp (\\TaiSSixPreK\\ studies with a value; before D-043, "
                  "\\TaiSSixPreMainK\\ primary studies) before, \\SensSixMedian\\ pp (\\SensSixK\\ studies) after; "
                  "effect of D-043 on the primary analysis: \\TaiSSixPreMainK\\ to \\MainK\\ studies.")
    end = out.index(r"\bottomrule")
    dated = sorted((r for r in DEVIATIONS_TAI if r[1][:4].isdigit()), key=lambda r: r[1])
    rows = dated + [r for r in DEVIATIONS_TAI if not r[1][:4].isdigit()]
    extra = [f"{si.tex(i)} & {si.tex(d)} & {si.tex(c)} & {si.tex(s)} \\\\" for i, d, c, s in rows]
    return out[:end] + extra + out[end:]


PRISMA_S = [  # (item, topic, location)
    ("1", "Database name", "Sec. III-C; Note S1"),
    ("2", "Multi-database searching", "Sec. III-C (each database searched on its own platform)"),
    ("3", "Study registries", "Sec. III-C (none searched)"),
    ("4", "Online resources and browsing", "Sec. III-C (DBLP and Google Scholar named in the protocol, not searched)"),
    ("5", "Citation searching", "Sec. III-C; Note S1 (citation search); tracking of included studies not done"),
    ("6", "Contacts", "Sec. III-C and III-D (authors not contacted)"),
    ("7", "Other methods", "Sec. III-C (sentinel papers used to test the strategies)"),
    ("8", "Full search strategies", "Note S1"),
    ("9", "Limits and restrictions", "Sec. III-C (date limits; no language or document-type limits)"),
    ("10", "Search filters", "Note S1 (no published filter used; strategies as run)"),
    ("11", "Prior work", "Sec. III-C (strategies written for this review)"),
    ("12", "Updates", "Sec. III-C (supplementary search, 1 October and 6 December 2026)"),
    ("13", "Dates of searches", "Sec. III-C; Note S1"),
    ("14", "Peer review", "Sec. III-C (PRESS check by an AI agent)"),
    ("15", "Total records", "Fig. 1; Sec. III-C; Note S1"),
    ("16", "Deduplication", "Sec. III-C (script of the review; near-duplicates checked by pair)"),
]


def table_prisma() -> list[str]:
    out = si.table_prisma()
    out[0] = out[0].replace("PRISMA 2020 checklist", "PRISMA 2020 and PRISMA-S checklists")
    out += [r"\subsection*{PRISMA-S}", r"\begin{longtable}{@{}lp{5.2cm}p{8.6cm}@{}}", r"\toprule",
            r"Item & Topic & Location \\", r"\midrule", r"\endhead"]
    out += [f"{i} & {si.tex(t)} & {si.tex(loc)} \\\\" for i, t, loc in PRISMA_S]
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


def full_titles() -> dict[str, str]:
    """Full titles from screening/S3/pool.jsonl (study_groups.csv truncates titles at 120 characters)."""
    import json
    out = {}
    with open(si.ROOT / "screening" / "S3" / "pool.jsonl", encoding="utf-8") as fh:
        for line in fh:
            d = json.loads(line)
            out[d["record_id"]] = d.get("title") or ""
    return out


def table_included() -> list[str]:
    titles = full_titles()
    orig_read = si.read

    def read(path: str):
        rows = orig_read(path)
        if path.endswith("study_groups.csv"):
            for r in rows:
                t = titles.get(r.get("record_id", ""))
                if t and t.startswith(r["title"][:60]):
                    r["title"] = t
        return rows
    si.read = read
    try:
        return si.table_included()
    finally:
        si.read = orig_read


def table_comparisons() -> list[str]:
    out = si.table_comparisons()
    i = next(k for k, x in enumerate(out) if x.startswith("Every row of the primary analysis"))
    out[i] += (" Codes: \\texttt{nr}, not reported (e.g., \\texttt{opt\\_nr}, number of options not reported; "
               "\\texttt{split\\_nr}, split not reported); backbone identifiers such as \\texttt{pool6\\_7to8b\\_hetero} "
               "or \\texttt{combo\\_125} name systems built from several models, whose members are given in the "
               "study's reconciled table.")
    return out


def main() -> None:
    si.PRISMA = PRISMA_TAI
    si.HERE = NPJ  # the npj builders read tables/si_subgroups.tex and per_study_data.csv from there
    primary = [r["study"] for r in si.read("paper/npj-Digital-Medicine/figures/per_study_data.csv")]
    title = ("Do Multi-Agent Large Language Models Outperform Single Agents on Medical Examinations? "
             "A Systematic Review")
    doc = [r"% GENERATED by build_supplementary_tai.py -- do not edit by hand. Compile with XeLaTeX.",
           r"\documentclass[10pt]{article}",
           r"\usepackage[letterpaper,margin=2.2cm]{geometry}",
           r"\usepackage{booktabs,longtable,array,xspace,amsmath,fvextra,xcolor,pdflscape}",
           r"\usepackage{xeCJK}\setCJKmainfont{Songti SC}\setCJKmonofont{Songti SC}",
           r"\xspaceaddexceptions{\% \ensuremath \_ \$ \{ \} \/}",
           r"\input{shared/numbers}", r"\input{shared/numbers_extra}", r"\input{tai_numbers}",
           r"\begin{document}",
           rf"\begin{{center}}{{\Large Supplementary Material}}\\[4pt]{title}\end{{center}}",
           r"\noindent Anonymized for double-anonymous review: the institution is masked in file paths "
           r"and strategy headers. Numbers are generated from the analysis outputs, as in the main text.",
           ""]
    for part in (si.note_strategies() + note_citation_search(), table_amendments(), table_included(),
                 table_comparisons(), si.table_subgroups(), si.table_rob(primary), table_prisma()):
        doc += renumber([mask(x) for x in part]) + [r"\clearpage"]
    # US spelling everywhere except Note S1 (the strategies are quoted as run)
    first = doc.index(r"\clearpage")
    doc = doc[:first] + american(doc[first:])
    doc.append(r"\end{document}")
    text = "\n".join(doc) + "\n"
    leaks = [w for w in ("unlv", "UNLV", "github.com", "Daze") if w in text]
    if leaks:
        raise SystemExit(f"identifying strings left in supplementary.tex: {leaks}")
    (HERE / "supplementary.tex").write_text(text, encoding="utf-8")
    print("wrote supplementary.tex")


if __name__ == "__main__":
    main()
