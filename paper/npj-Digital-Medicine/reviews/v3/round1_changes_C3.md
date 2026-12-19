# Round 1 (v3), work order C-3: Methods, declarations, `main.tex` — changes

Files edited: `parts/05_methods.tex`, `parts/06_declarations.tex`, `main.tex` (draft box l.45–53 and
Supplementary-information paragraph l.80–84 only). No build was run. All labels are unchanged
(`sec:methods`, `sec:methods-protocol`, `-eligibility`, `-search`, `-selection`, `-extraction`, `-rob`,
`-synthesis`, `-grade`, `-stats`, `-ai`); subsection titles are unchanged.

Line numbers refer to the files as saved at the end of this work order.

## Methods (`parts/05_methods.tex`)

| Finding | Change | Line |
|---|---|---|
| S1 / M-05 | "(PRISMA 2020, PRISMA-S and SWiM checklists in Supplementary Table~6)" | 40 |
| F5 / M-03 | "time-stamped by the freeze commit and the SHA-256 digest of the protocol file" (no tag) | 42–43 |
| M-04 | "The protocol, the analysis plan, and the amendment log are available in the repository (Data availability)." | 43–44 |
| M-11 | New pilot paragraph: sources (PubMed, arXiv, plus Google Scholar, ACL Anthology, citation tracking), 294 rows from 68 studies, 13-study analysis against the most accurate single agent; comparator history (plan dated 20 Sep used the most accurate matched single agent; revision dated 21 Sep replaced it with the accuracy-blind hierarchy and moved it to S6). Sources: `protocol/gap-audit_2026-09-25.md` §1 and item 13, `design/frozen/plan_v1.0_2026-09-20.md`, `plan_v1.1_2026-09-21.md`, `analysis/pilot/README.md` | 48–53 |
| ED-12 (protocol ¶2) | Cut to one sentence on the uncomputed cost outputs; list of Pareto fronts/recommendation matrix removed | 55–56 |
| F1 / M-02 | "Amendments A-001 to A-005 were incorporated when the protocol was frozen; A-006 … was made the same day, before the searches reported here." | 58–60 |
| ED-02 Fix 4 / §1.1 | Data-lock sentence with `\DataLockDate` and pointer to Results, Study selection | 60–62 |
| §H (eligibility) | Preprint history condensed (A-012 kept in one clause); sampling-method enumeration removed | 82–86, 88 |
| ED-06 / M-06 (title search) | "such versions were also sought by a title search in OpenAlex, whose candidate matches await verification" | 84–85 |
| M-10 | Not needed (ST115 confirmed); nothing added | — |
| F13 | Citation search "kept \SrcCitations of the publications that cite …"; benchmark list moved to Supplementary Note 1 (already there) | 99–102 |
| ED-12 (search mechanics) | Emtree mapping and Semantic Scholar/Cochrane date-limit details removed (in Supplementary Note 1); Scopus export count kept in one parenthesis (not in SI) | 103–110 |
| PRISMA-S 12 | "The main search was not updated." | 108 |
| PRISMA-S 6 (contacts) | "No authors or experts were contacted to identify studies." | 108–109 |
| M-13 | Sentinel gate counted the OpenAlex-only sentinel; main-search runs of 25 Sep adopted as final, unchanged, when the check passed on 1 Oct; screening had begun on 25 Sep (D-011, D-013) | 116–121 |
| PRISMA-S 16 | De-duplication sentence kept; "near-duplicates were checked pair by pair" replaced by "pairs with similar titles were listed but not merged" (the logs show the list, `search/dedup/*/near_duplicates.csv`, but no record of a manual check) | 121–123 |
| (concision) | Selection: κ sentences merged; "advance" vs "full-text decision" distinction kept | 130–138 |
| M-12 (converter) | "converted with `pdftotext -layout` (Poppler)" (`extraction/extractor_brief.md:71`) | 154–155 |
| ED-06d | `\ArmAMedian`/`\ArmBMedian` sentence moved here, after the 45.9% sentence | 156–158 |
| F16 | "after the first extraction batch showed that this label decided 34 of 100 primary rows" | 181–182 |
| §H (S6 history) | Strongest-single-agent correction history cut to one sentence with SI Table 5 pointer | 186–190 |
| M-15 (part) | "whether the model was a reasoning model" added to data items | 192 |
| M-14 | Instrument versions 3.2–3.4 applied to all studies; D1 high when arms or items compared were chosen on test-set accuracy (D-024, D-028, D-033) | 211–213 |
| G-04 | Not added to Methods; left to the Discussion (C-1) to avoid repeating it | — |
| M-09 | "bounds" removed; value with the equal-retrieval condition applied: `\MainRetrMedian` (`\MainRetrCIlo` to `\MainRetrCIhi`; `\MainRetrN` comparisons, `\MainRetrK` studies) | 222–226 |
| M-15 (part) | Pooling gate: "no benchmark (by version, split, and sampling)" | 228–229 |
| M-08 | "The protocol required a study-level summary or an interval that allows for clustering but named no headline; this one was chosen when the results were written up." | 231–232 |
| Y-01 | Subgroup medians are between-study contrasts; Type B ablations (`\TypeBRows` rows, `\TypeBStudies` studies) extracted, not yet analyzed | 240–244 |
| ED-06 / M-06 | Post hoc list now includes the near-equal-cost window (0.8–1.25, any unit); best-of-k method (median binomial SE of one baseline accuracy × expected maximum of k standard normals, k = 2–5, excess over the mean of k results, k assumed); evaluation standard proposed by the authors from the gaps and high-risk domains and \citep{kapoor2024agents}, no consensus process | 245–254 |
| §H (sensitivity) | S4 first-run sentence cut to "(S4; filter corrected after its first run)"; unreconciled S8/S9 ranges kept in one shorter sentence | 256–268 |
| (concision) | GRADE paragraph tightened; full GRADE name dropped (defined in Results) | 272–284 |
| ED-10 | "Centre" → "Center" | 286 |
| S-04 | Quartiles by the exclusive method of Python's `statistics.quantiles` | 287–288 |
| ED-05 / F2 / M-01 | "Fig. 2 shows every comparison against the matched baseline and each study's median against both comparators" (depends on work order A adding the grey ticks) | 288–289 |
| M-07 | Resampled statistic named: median of pooled comparisons, or median of the drawn studies' values for study-level summaries | 290–293 |
| S-05 | Path `analysis/lib/estimators.py` removed; pointer to Code availability | 290–293, 312 |
| S-02 | "No hypothesis tests were performed" removed. One test: the plan's pre-specified SWiM sign test, applied to the `\MainK` study-level medians, exact two-sided binomial, zeros dropped; no significance level set, exact P reported. H1–H4 and interaction tests "not run in this interim analysis" | 299–305 |
| S-01 | "Intervals are not adjusted for multiplicity and are not used as tests; with this many intervals some will exclude zero by chance." | 305–306 |
| S-03 / F4 | "calculated by scripts from the search logs, screening records, and extraction tables …; the build stops if a comparative statement that the scripts check no longer holds" | 308–310 |
| F14 | "The analysis and number-generation scripts use Python 3.14 and its standard library only"; figures drawn with TikZ from generated data | 310–312 |
| ED-12 (AI) | Pair roles stated once ("as described above"); arbitration not re-described; "weak points" sentence removed | 317–318 |
| M-12 | "both agents of each pair ran on the same underlying model, so their agreement measures consistency, not independent judgment"; coding and drafting agents had access to the outcome data | 318–323 |
| SI-2 / S2 | Agents ran the searches of IEEE Xplore, ACM DL, CNKI, Embase, Scopus, Web of Science and Cochrane CENTRAL by operating a web browser (execution log E-008, E-010, E-014, E-018, E-029) | 319–321 |
| M-12 / ED-13 | `\authortodo` extended: add the search agents, and ask the authors to confirm the same-model statement for the extraction and assessment pairs (recorded only for the reviewer pair, A-001/D-015) | 323–326 |
| F4 (header) | Header comment rewritten with the sources of every added fact | 1–31 |

## Declarations (`parts/06_declarations.tex`)

| Finding | Change | Line |
|---|---|---|
| M-04 | Data availability lists the analysis plan and the certainty framework (both cited in Methods) | 14, 18 |
| F14 | Code availability: "The analysis and number-generation scripts use Python 3.14 and its standard library only"; scripts generate every number, table and figure "from the review data" | 23–26 |
| F6 | "A second screened report, from the same research group (it shares a co-author with ST022), was excluded at full-text screening by both reviewer agents." | 40–42 |

## `main.tex`

| Finding | Change | Line |
|---|---|---|
| S1 / SI-1 | SI paragraph: "PRISMA 2020, PRISMA-S and SWiM checklists" | 83–84 |
| ED-02 / §1.1 | Draft box now gives the data lock (`\DataLockDate`) and the same pending items as the Results status paragraph: `\DvLateIncluded` late-screened inclusions and `\DvLatePending` pending decisions; `\BacklogIncludedReports` supplementary inclusions and `\BacklogPendingDecisions` full texts awaiting a decision; `\DvPreprintCandEligible` preprint-only studies that could enter after verification and reconciliation (F8 wording) | 47–52 |

## Notes for the merger and the other agents

- **Length.** Methods body is 3,536 words (macros = 1 word; comments, headings' labels and citations
  excluded), against the 3,000–3,300 target and 3,622 before. The §H and ED-12 cuts (≈ −500 words) were
  applied; the mandated additions (pilot and comparator history, data lock, M-13, post hoc methods,
  best-of-k, standard provenance, M-08, M-09, Y-01, sign test, multiplicity, M-12, SI-2) add ≈ +420. A
  further ≈ −230 would need cutting substantive content (e.g., the calibration κ values, the per-database
  counts, or the S1–S9 definitions already in Table 3); I did not do this without a decision.
- **Work order B (SI).** PRISMA-S 16 currently reads "near-duplicates checked by pair". The logs show
  only that the pairs were listed (`search/dedup/*/near_duplicates.csv`); no manual check is recorded,
  and protocol §11a/plan §6.4 asked for a ≥5% manual check. A deviation row is warranted. The SWiM
  checklist rows can point to: 1 Eligibility criteria and Synthesis; 2 Data collection and data items; 3
  Synthesis and Statistics and reproducibility; 4 Data collection (matched baseline); 5 Synthesis; 6
  Reporting bias and certainty of evidence.
- **Work order C-1.** Methods no longer contains G-04 (the three unchecked rule premises; D-032). The
  Discussion clause should carry it. The Discussion pointer for the extraction agents' gap can now
  cite (Methods, \nameref{sec:methods-extraction}).
- **Table 2.** Methods no longer refers to `tab:robdomains` (Results does), so moving Table 2 to the SI
  needs no Methods change.
- **Author items.** No OSF number, model names, DOIs, funding or initials were invented. The same-model
  statement is recorded for the reviewer pair only; the `\authortodo` asks the authors to confirm it for
  the other pairs.
