#!/usr/bin/env python3
"""Build supplementary.tex for the IEEE TAI version (anonymised for double-anonymous review).

Reuses the table builders of paper/npj-Digital-Medicine/build_supplementary.py, so both versions show
the same generated content, and changes only what differs for TAI:
  * the institution name in strategy file headers and paths is masked (double-anonymous review);
  * the PRISMA 2020 checklist points to the TAI section numbers;
  * table references use IEEE numbering (Table I ...).

Run after build_tai.py (which copies the number macros into shared/), then compile with XeLaTeX
(the CNKI strategy contains Chinese text):

    python3 build_supplementary_tai.py
    latexmk -xelatex -interaction=nonstopmode supplementary.tex
"""
from __future__ import annotations

import importlib.util
import os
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


PRISMA_S_TAI = [  # (item, topic, location)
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


def table_amendments() -> list[str]:
    out = si.table_amendments()
    out[2] = out[2].replace("the identifier A-008 was not assigned. ",
                            "the identifier A-008 was not assigned. ``Review lead'' is the investigator named in the protocol. ")
    return out


def main() -> None:
    si.PRISMA = PRISMA_TAI
    si.PRISMA_S = PRISMA_S_TAI
    si.HERE = NPJ  # the npj builders read tables/si_subgroups.tex and per_study_data.csv from there
    primary = [r["study"] for r in si.read("paper/npj-Digital-Medicine/figures/per_study_data.csv")]
    title = ("Do Multi-Agent Large Language Models Outperform Single Agents on Medical Examinations? "
             "A Systematic Review")
    # CJK font for the Chinese search strategies (CNKI); override per machine with NPJ_CJK_FONT
    # (e.g., SimSun on Windows), as in the npj builder.
    cjk = os.environ.get("NPJ_CJK_FONT", "Songti SC")
    doc = [r"% GENERATED by build_supplementary_tai.py -- do not edit by hand. Compile with XeLaTeX.",
           r"\documentclass[10pt]{article}",
           r"\usepackage[letterpaper,margin=2.2cm]{geometry}",
           r"\usepackage{booktabs,longtable,array,xspace,amsmath,fvextra,xcolor,pdflscape}",
           rf"\usepackage{{xeCJK}}\setCJKmainfont{{{cjk}}}\setCJKmonofont{{{cjk}}}",
           r"\xspaceaddexceptions{\% \ensuremath \_ \$ \{ \} \/}",
           r"\input{shared/numbers}", r"\input{shared/numbers_extra}", r"\input{shared/numbers_derived}",
           r"\begin{document}",
           rf"\begin{{center}}{{\Large Supplementary Material}}\\[4pt]{title}\end{{center}}",
           r"\noindent Anonymized for double-anonymous review: the institution is masked in file paths "
           r"and strategy headers. Numbers are generated from the analysis outputs, as in the main text.",
           ""]
    for part in (si.note_strategies() + si.note_citation_search(), table_amendments(), si.table_included(),
                 si.table_comparisons(), si.table_subgroups(), si.table_rob(primary), si.table_prisma()):
        doc += renumber([mask(x) for x in part]) + [r"\clearpage"]
    # US spelling everywhere except Note S1 (the strategies are quoted as run)
    first = doc.index(r"\clearpage")
    doc = doc[:first] + si.american(doc[first:])
    doc.append(r"\end{document}")
    text = "\n".join(doc) + "\n"
    leaks = [w for w in ("unlv", "UNLV", "github.com", "Daze") if w in text]
    if leaks:
        raise SystemExit(f"identifying strings left in supplementary.tex: {leaks}")
    (HERE / "supplementary.tex").write_text(text, encoding="utf-8")
    print("wrote supplementary.tex")


if __name__ == "__main__":
    main()
