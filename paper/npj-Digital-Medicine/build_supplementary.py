#!/usr/bin/env python3
"""Build supplementary.tex (Supplementary Information) from repository files.

Every table is generated from a project file; nothing is typed by hand except the English summaries
of the amendment log (si_amendments_en.csv, translated from protocol/amendments.csv) and the
location column of the PRISMA 2020 checklist, which points to section titles of main.tex.

Run after emit_manuscript_numbers.py (it needs tables/si_primary_comparisons.csv and the number
macros), then compile with XeLaTeX (the CNKI strategy contains Chinese text):

    python3 emit_manuscript_numbers.py
    python3 build_supplementary.py
    latexmk -xelatex -interaction=nonstopmode supplementary.tex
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
    "IN7 publication-status gate (preprint)": "Preprint only (X11 under A-012)",
    "eg_tier not primary": "No primary-tier benchmark",
    "no Type A comparison": "No within-study single-agent comparison",
    "match_level not core3/strict": "No matched comparison",
    "every row carries a disqualifying attribution flag": "Attribution flag on every comparison",
    "baseline selected on the outcome": "Baseline chosen on accuracy",
    "row-level combination unmet": "No comparison meets all criteria",
}

PRISMA = [  # (item, topic, location in main.tex or the SI)
    ("1", "Title", "Title"),
    ("2", "Abstract", "Abstract"),
    ("3", "Rationale", "Introduction, paragraphs 1--3"),
    ("4", "Objectives", "Introduction, last paragraph"),
    ("5", "Eligibility criteria", "Methods: Eligibility criteria"),
    ("6", "Information sources", "Methods: Information sources and search"),
    ("7", "Search strategy", "Methods: Information sources and search; Supplementary Note 1"),
    ("8", "Selection process", "Methods: Selection process"),
    ("9", "Data collection process", "Methods: Data collection and data items"),
    ("10a", "Data items: outcomes", "Methods: Data collection and data items"),
    ("10b", "Data items: other variables", "Methods: Data collection and data items"),
    ("11", "Study risk of bias assessment", "Methods: Risk of bias"),
    ("12", "Effect measures", "Methods: Data collection and data items; Synthesis"),
    ("13a", "Synthesis: eligibility for each synthesis", "Methods: Synthesis, paragraph 1"),
    ("13b", "Synthesis: data preparation", "Methods: Synthesis, paragraph 2"),
    ("13c", "Synthesis: tabulation and display", "Results: Tables 1--4, Figs. 1--2"),
    ("13d", "Synthesis: methods", "Methods: Synthesis, paragraph 2"),
    ("13e", "Synthesis: heterogeneity", "Methods: Synthesis, paragraph 3"),
    ("13f", "Synthesis: sensitivity analyses", "Methods: Synthesis, paragraph 4"),
    ("14", "Reporting bias assessment", "Methods: Reporting bias and certainty of evidence"),
    ("15", "Certainty assessment", "Methods: Reporting bias and certainty of evidence"),
    ("16a", "Study selection", "Results: Study selection; Fig. 1"),
    ("16b", "Studies excluded from synthesis", "Results: Study selection; Supplementary Table 2"),
    ("17", "Study characteristics", "Results: Characteristics of the primary studies; Table 1"),
    ("18", "Risk of bias in studies", "Results: Risk of bias; Table 2; Supplementary Table 3"),
    ("19", "Results of individual studies", "Table 1; Fig. 2; Supplementary Table 5"),
    ("20a", "Results of syntheses: characteristics", "Results: Characteristics of the primary studies"),
    ("20b", "Results of syntheses: statistical results", "Results: Accuracy gain against the matched baseline; Dependence on the comparator"),
    ("20c", "Results of syntheses: heterogeneity", "Results: Accuracy gain against the matched baseline; Cost, moderators and item difficulty; Supplementary Table 4"),
    ("20d", "Results of syntheses: sensitivity analyses", "Results: Sensitivity analyses; Table 3"),
    ("21", "Reporting biases", "Results: Reporting practice and reporting bias"),
    ("22", "Certainty of evidence", "Results: Certainty of evidence; Table 4"),
    ("23a", "Discussion: interpretation", "Discussion, paragraphs 1--3"),
    ("23b", "Discussion: limitations of the evidence", "Discussion, paragraph 4"),
    ("23c", "Discussion: limitations of the review process", "Discussion, paragraph 5"),
    ("23d", "Discussion: implications", "Discussion, paragraph 6"),
    ("24a", "Registration", "Methods: Protocol, registration and amendments"),
    ("24b", "Protocol", "Methods: Protocol, registration and amendments"),
    ("24c", "Amendments", "Methods: Protocol, registration and amendments; Supplementary Table 1"),
    ("25", "Support", "Acknowledgements"),
    ("26", "Competing interests", "Competing interests"),
    ("27", "Availability of data, code and other materials", "Data availability; Code availability"),
]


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


def note_strategies() -> list[str]:
    out = [r"\section*{Supplementary Note 1. Search strategies}",
           "The strategy files are reproduced verbatim from the project repository (path given for each). "
           "The headers of the four files of 6 December 2026 were written before execution and still "
           "read ``candidate''; their main and supplementary lines were typed verbatim and checked by "
           "SHA-256 before submission (execution log E-029).", ""]
    for label, path, date in STRATEGIES:
        text = (ROOT / path).read_text(encoding="utf-8").rstrip()
        out += [rf"\subsection*{{{tex(label)} (run {date})}}", rf"\texttt{{{tex(path)}}}",
                r"\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\scriptsize]", text,
                r"\end{Verbatim}", ""]
    return out


def table_amendments() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/si_amendments_en.csv")
    out = [r"\section*{Supplementary Table 1. Amendments and deviations}",
           "Amendments are those in \\texttt{protocol/amendments.csv} (summarised in English); "
           "deviations were not entered in that log when they occurred and are recorded in the decision "
           "log or the analysis code. ``Outcome data seen'' states whether any outcome data had been "
           "seen when the change was made; for the A-series of 25 September 2026 these were pilot data.",
           r"\begin{longtable}{@{}p{1.3cm}p{1.8cm}p{9.6cm}p{2.2cm}@{}}", r"\toprule",
           r"ID & Date & Change & Outcome data seen \\", r"\midrule", r"\endhead"]
    for r in rows:
        out.append(f"{tex(r['id'])} & {tex(r['date'])} & {tex(r['change'])} & {tex(r['seen'])} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


def table_included() -> list[str]:
    sg = read("screening/S3/study_groups.csv")
    first: dict[str, dict] = {}
    for r in sg:
        first.setdefault(r["study_id"], r)
    exd = read("analysis/outputs/exclusion_decomposition.csv")
    out = [r"\section*{Supplementary Table 2. Included main-arm studies and their status in the primary analysis}",
           "All studies included in the main arm at the time of writing, with the first report of each "
           "study (title, year and DOI as recorded in \\texttt{screening/S3/study\\_groups.csv}) and the "
           "first admission criterion of the primary analysis that the study fails "
           "(\\texttt{analysis/outputs/exclusion\\_decomposition.csv}). Studies in the primary analysis "
           "are cited in the main text (Table 1).",
           r"\begin{longtable}{@{}p{1.1cm}p{8.6cm}p{0.8cm}p{4.3cm}@{}}", r"\toprule",
           r"Study & First report (DOI) & Year & Status \\", r"\midrule", r"\endhead"]
    for r in sorted(exd, key=lambda x: x["study_id"]):
        g = first.get(r["study_id"], {})
        doi = (g.get("dois") or "").split(";")[0].strip()
        title = tex(g.get("title", "")) + (f" (\\texttt{{{tex(doi)}}})" if doi else "")
        if r["status"] == "in_primary_analysis":
            status = "Primary analysis"
        elif r["status"] == "no_paired_comparator_value":
            status = "No paired comparison"
        else:
            status = GATES.get(r["binding_gate"], r["binding_gate"])
        out.append(f"{r['study_id']} & {title} & {tex(g.get('year', ''))} & {status} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


def table_rob(primary: list[str]) -> list[str]:
    rob: dict[str, dict] = {}
    for b in ("01", "02", "03"):
        for r in read(f"protocol/rob_final_batch{b}.csv"):
            rob[r["study_id"]] = r
    cap = {"low": "Low", "some concerns": "Some", "high": "High"}
    out = [r"\section*{Supplementary Table 3. Risk of bias of the primary studies by domain}",
           "Final judgements (\\texttt{protocol/rob\\_final\\_batch01--03.csv}); the cited text location "
           "and reason for every judgement are in those files. D1, baseline comparability; D2, evaluation "
           "set and sampling; D3, model-version traceability; D4, randomness and uncertainty; D5, selective "
           "reporting; D6, separability of attribution; Some, some concerns.",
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
    return [(HERE / "tables" / "si_subgroups.tex").read_text(encoding="utf-8")]


def table_comparisons() -> list[str]:
    rows = read("paper/npj-Digital-Medicine/tables/si_primary_comparisons.csv")
    out = [r"\begin{landscape}", r"\section*{Supplementary Table 5. Primary comparison rows}",
           "Every row of the primary analysis before tie sets were reduced "
           "(\\texttt{tables/si\\_primary\\_comparisons.csv}, written by \\texttt{emit\\_manuscript\\_numbers.py}). "
           "Arm and backbone are taken from the condition key; evaluation group is benchmark | version | split | "
           "sampling. Acc, accuracy (\\%); $\\Delta$, gain (pp); Tie, tie set (numbered within the study); $R$, cost ratio with "
           "its metric; Best, accuracy of the most accurate single agent reported (S6).",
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
                               fmt(r["acc_mas"]), fmt(r["acc_baseline"]), fmt(r["delta_acc"]),
                               tex(r["baseline_config"]), tex(tie), tex(rr),
                               fmt(r["acc_strongest"]) if r["acc_strongest"] else "--"]) + r" \\")
    out += [r"\bottomrule", r"\end{longtable}", r"\normalsize", r"\end{landscape}", ""]
    return out


def table_prisma() -> list[str]:
    out = [r"\section*{Supplementary Table 6. PRISMA 2020 checklist}",
           "Location of each PRISMA 2020 item in the manuscript (section titles of the main text).",
           r"\begin{longtable}{@{}lp{5.2cm}p{8.6cm}@{}}", r"\toprule",
           r"Item & Topic & Location \\", r"\midrule", r"\endhead"]
    for i, t, loc in PRISMA:
        out.append(f"{i} & {tex(t)} & {tex(loc)} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", ""]
    return out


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
           r"\input{numbers}", r"\input{numbers_extra}",
           r"\begin{document}",
           rf"\begin{{center}}{{\Large Supplementary Information}}\\[4pt]{title}\end{{center}}",
           r"\noindent\textbf{Draft.} Numbers are provisional and generated from the analysis outputs, as in the main text.",
           ""]
    for part in (note_strategies(), table_amendments(), table_included(), table_rob(primary),
                 table_subgroups(), table_comparisons(), table_prisma()):
        doc += part + [r"\clearpage"]
    doc.append(r"\end{document}")
    (HERE / "supplementary.tex").write_text("\n".join(doc) + "\n", encoding="utf-8")
    print("wrote supplementary.tex")


if __name__ == "__main__":
    main()
