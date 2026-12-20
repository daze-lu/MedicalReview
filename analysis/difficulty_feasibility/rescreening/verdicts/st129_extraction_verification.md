# ST129 Extraction Verification — Second (Blind) Extractor Report

**Study:** Smit, Grinsztajn, Duckworth, Barrett, Pretorius. "Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs." ICML 2024, PMLR v235.
**Protocol role:** Second independent extractor (protocol §11c, dual independent extraction).
**Date of verification:** 2026-12-19.

## Source actually used

- **Published PMLR version** (no arXiv fallback needed): `https://raw.githubusercontent.com/mlresearch/v235/main/assets/smit24a/smit24a.pdf` (23 pages, PDF 1.5).
- Extraction method: `pdftotext -layout` text layer, cross-checked visually against a rendered PNG of PDF p.18 (Table 3) and p.4 (Table 2). Text layer and rendered image agree; no ambiguous or unreadable cells were encountered in the SoM rows.
- Table 3 ("Complete table of experiment configurations", Appendix A.2) spans PDF pp.17–18; all 12 Society of Mind (SoM) rows are on **p.18**.
- Blind transcription written to: `analysis/difficulty_feasibility/rescreening/verdicts/st129_blind_transcription.csv` (transcribed before opening the worksheet).

## 1. Blind transcription summary (what the PDF shows)

**Table 3 structure:** columns are System Name | Debate Prompt | Agent prompt | Debate Config | Score + Cost $ for each of MedQA, PubMedQA, MMLU, CosmosQA, CIAR, GPQA. Accuracy is printed as a **proportion (0–1)** in a column headed "Score". Cost columns are headed "Cost $" (i.e., USD); the table itself states no per-question qualifier (the main text describes accuracy-vs-cost plots with "cost (measured in USD)").

**Agent ladder:** SoM appears in exactly 12 rows — agents {2, 3, 4} × rounds {2, 3} × summarization {on, off}. The Debate Config strings literally read "N agents, R rounds[, summarized]".

**Backbone:** Table 3 has no backbone column. The backbone "GPT-3.5-turbo" comes from the main-text Experimental Setup ("we ... GPT-3 ... with the 3.5-turbo engine"), not from the table. Recorded as such in the transcription.

**SoM rows on PubMedQA (accuracy / cost, exactly as printed):**

| n_agents | rounds | summarized | PubMedQA Score | PubMedQA Cost $ |
|---|---|---|---|---|
| 2 | 2 | no  | 0.72 | 6.00  |
| 2 | 2 | yes | 0.69 | 6.00  |
| 2 | 3 | no  | 0.72 | 9.00  |
| 2 | 3 | yes | 0.69 | 9.00  |
| 3 | 2 | no  | 0.73 | 9.00  |
| 3 | 2 | yes | 0.74 | 9.00  |
| 3 | 3 | no  | 0.71 | 13.52 |
| 3 | 3 | yes | 0.69 | 13.50 |
| 4 | 2 | no  | 0.71 | 12.02 |
| 4 | 2 | yes | 0.73 | 12.00 |
| 4 | 3 | no  | 0.71 | 18.22 |
| 4 | 3 | yes | 0.71 | 18.00 |

Note two as-printed cost asymmetries between summarized/unsummarized variants: 3×3 (13.50 vs 13.52) and 4×2 (12.00 vs 12.02) and 4×3 (18.00 vs 18.22). These are transcribed exactly; they are in the paper, not extraction artifacts.

**MedQA / MMLU columns of the same SoM rows (recorded for the inconsistency check):**
- MedQA scores across the 12 configs: 0.70, 0.70 (2×2 no/yes), 0.71, 0.69 (2×3), 0.70, 0.70 (3×2), 0.70, 0.71 (3×3), 0.73, 0.69 (4×2), 0.72, 0.68 (4×3). Range 0.68–0.73: min 0.68 (4 agents, 3 rounds, summarized), max 0.73 (4 agents, 2 rounds, no).
- MMLU scores across the 12 configs: 0.60, 0.60 (2×2), 0.61, 0.61 (2×3), 0.63, 0.60 (3×2), 0.63, 0.61 (3×3), 0.62, 0.61 (4×2), 0.64, 0.61 (4×3). Range 0.60–0.64.

## 2. Cell-by-cell comparison with the worksheet

Worksheet: `analysis/difficulty_feasibility/agent_count_st129_pubmedqa_points.csv` (12 rows, ST129, Society of Mind, GPT-3.5-turbo, PubMedQA).

| # | agents | rounds | summarized | Worksheet accuracy | PDF accuracy (Table 3, p.18) | Worksheet cost_usd | PDF Cost $ | Match? |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 2 | false | 0.72 (72%) | 0.72 | 6.00 | 6.00 | MATCH |
| 2 | 2 | 2 | true  | 0.69 (69%) | 0.69 | 6.00 | 6.00 | MATCH |
| 3 | 2 | 3 | false | 0.72 (72%) | 0.72 | 9.00 | 9.00 | MATCH |
| 4 | 2 | 3 | true  | 0.69 (69%) | 0.69 | 9.00 | 9.00 | MATCH |
| 5 | 3 | 2 | false | 0.73 (73%) | 0.73 | 9.00 | 9.00 | MATCH |
| 6 | 3 | 2 | true  | 0.74 (74%) | 0.74 | 9.00 | 9.00 | MATCH |
| 7 | 3 | 3 | false | 0.71 (71%) | 0.71 | 13.52 | 13.52 | MATCH |
| 8 | 3 | 3 | true  | 0.69 (69%) | 0.69 | 13.50 | 13.50 | MATCH |
| 9 | 4 | 2 | false | 0.71 (71%) | 0.71 | 12.02 | 12.02 | MATCH |
| 10 | 4 | 2 | true | 0.73 (73%) | 0.73 | 12.00 | 12.00 | MATCH |
| 11 | 4 | 3 | false | 0.71 (71%) | 0.71 | 18.22 | 18.22 | MATCH |
| 12 | 4 | 3 | true | 0.71 (71%) | 0.71 | 18.00 | 18.00 | MATCH |

**Result: 24/24 numeric cells identical (12 accuracy values, 12 cost values). Zero discrepancies.**

Secondary checks:
- **Design coverage:** worksheet's 12 points exactly span the PDF's 12 SoM configs (2/3/4 agents × 2/3 rounds × summarized true/false). No missing cells in either source.
- **Units/format:** worksheet stores `accuracy_proportion_as_printed` (matches PDF proportion scale 0–1) and a derived `accuracy_percent` (×100; e.g., 0.72 → 72). The PDF prints proportions only. The percent column is a correct deterministic transformation, not a discrepancy — but it is worksheet-derived, not "as printed".
- **Cost unit:** worksheet column `cost_usd_as_printed` assumes USD; PDF header is "Cost $" with no per-question qualifier. Consistent with the main text's "cost (measured in USD)". Worksheet's `cost_normalization` field ("unresolved; not asserted per question") is appropriately conservative.
- **Provenance nit (non-blocking):** the worksheet's `source_location` is "Appendix A.2 Table 3, PDF p.18" — correct for all values, including `backbone=GPT-3.5-turbo`, which Table 3 does not print (it comes from the main-text Experimental Setup). Recommend the worksheet note that the backbone attribution is main-text-derived if provenance granularity matters downstream.

## 3. Discrepancies list

**None.** All 12 worksheet rows match the PDF cell-for-cell, including the as-printed cost oddities (13.50/13.52, 12.00/12.02, 18.00/18.22), which the worksheet reproduced faithfully.

## 4. MedQA/MMLU appendix-vs-main-text inconsistency — finding

The inconsistency the worksheet flags is real and is **localized to the Society of Mind row of Table 2** (main text, PDF p.5, "Best performance achieved by each system").

- **Table 2 (main text), SoM row:** MedQA = 0.64 (0.61); MMLU = 0.73 (0.70). Format: best score (median over configurations in parentheses).
- **Table 3 (appendix), SoM configs:** MedQA best = **0.73**, median of the 12 SoM MedQA scores = **0.70**; MMLU best = **0.64**, median = **0.61**.
- The Table 2 SoM values are exactly the Table 3 MMLU values in the MedQA slot and vice versa: best/median pairs (0.64, 0.61) and (0.73, 0.70) appear in the wrong columns. This is consistent with a **column transposition for the SoM row** in Table 2.
- **Control check:** for the other six systems with full Table 3 coverage (Medprompt, ChatEval, Ensemble Refinement, Self-Consistency, Single Agent, Multi-Persona), Table 2's MedQA and MMLU best values equal the maxima of their Table 3 rows — no swap. SoM is the only system where the main text disagrees with the appendix.
- Implication: the appendix Table 3 values are internally consistent and match every other system's aggregation convention; the likely error is in the paper's Table 2 SoM row, not in the appendix. For ST129 (PubMedQA only) this does not affect any extracted number, but if downstream reconciliation uses the paper's MedQA/MMLU "best" claims for SoM, the appendix-derived values (MedQA best 0.73; MMLU best 0.64) are the defensible ones.

## 5. Recommendation

**The worksheet is CONFIRMED — no correction needed before reconciliation.** All 12 accuracy and cost cells are exact transcriptions of PMLR v235 Appendix A.2 Table 3 (PDF p.18); design coverage is complete; proportion/percent handling is correct.

Two optional (non-blocking) annotations for the worksheet owner:
1. Note that `backbone=GPT-3.5-turbo` is inferred from the main-text Experimental Setup, not printed in Table 3.
2. The MedQA/MMLU inconsistency flag can be sharpened: the evidence points to a MedQA↔MMLU column transposition in Table 2's SoM row specifically (main-text best values 0.64/0.73 vs appendix-derived 0.73/0.64, with matching medians swapped too); all other systems' Table 2 values agree with Table 3.

---
*Files produced by this verification:*
- *Blind transcription: `/Volumes/samsung/PycharmProjects/MedicalReview/analysis/difficulty_feasibility/rescreening/verdicts/st129_blind_transcription.csv`*
- *This report: `/Volumes/samsung/PycharmProjects/MedicalReview/analysis/difficulty_feasibility/rescreening/verdicts/st129_extraction_verification.md`*
- *No existing files were modified.*