# Response to round 2 (ai_domain, datachain, copyedit, transparency) — 2026-12-16

Build after the fixes: main.pdf 12 pages, no undefined references or overfull boxes; abstract 250 words,
Impact Statement 136; supplementary.pdf 36 pages. All new numbers are `\Tai*` macros from `build_tai.py`
(provenance in `tai_numbers_manifest.json`).

## New computations (build_tai.py)
- Absolute calls per question of the multi-agent arm (`\TaiCallsAbs*`: 5 studies, 2.9–11.9).
- Near-budget rows by unit (`\TaiNearBudget{Calls,Tokens,Usd}Rows`: 3, 8, 7).
- Within-study proposed − competitor difference (`\TaiArmPair*`: 10 studies, +1.90, +0.35 to +5.00).
- Primary median without systems built from several models (`\TaiNoHetero*`: +4.44, +2.20 to +6.00,
  24 studies; 91 rows from 9 studies) and with tie sets reduced to their minimum (`\TaiTieMinMedian` +4.00).
- Median SE of an accuracy difference (`\TaiSEDiffMedian` 2.7 pp, 105 rows with n_items), used to bound
  the winner's-curse explanation of the S6 shift.
- Preprint-only studies behind the publication-bias contrast that have an unverified peer-reviewed
  candidate (`\TaiPreprintContrastCand` 2 of 3).
- `\TaiSSixPreMainK` (primary k at commit a26bcb8 = 28).
- New assertions: S7 median is produced by dropping more than one study (anonymity); comparison-level and
  study-level shifts give the same robustness verdict for every analysis; "lowered" for S5/S8/S9; S6
  interval below zero.

## Disposition (A = ai_domain, D = datachain, C = copyedit, T = transparency)
| Finding | Action |
|---|---|
| T1 (critical) S7 CI identifies the overlap study | Fixed: in the review version Table III prints S7 k, median, study median, shift and verdict only (n, CI withheld, footnote d); build asserts the median matches ≥2 leave-one-out studies; A-007 reworded in Table S1 ("a member of the review team") |
| A1 brown2024monkeys miscited | Fixed (verified on the abstract page: voting without a verifier plateaus) |
| A2 call ratios understate extra inference; step (1) gives stronger comparator | Fixed: IV-G and V-A give absolute calls per question and explain the closest-cost rule |
| A3/T2 "compared arms at a similar inference cost" | Fixed: abstract now names the 2 studies with a self-consistency baseline; IV-G labels the window post hoc, by unit, "none matched by design" |
| A4 choi2025debatevote not budget-matched | Fixed (verified: vote over initial answers); Background reworded |
| A5 missing ML literature | Added huang2024selfcorrect (ICLR 2024), wang2024rethinking, kapoor2024agents (all verified on arXiv pages); Background II-B, Discussion V-B, V-D |
| A6 heterogeneous systems vs median member | Fixed: post hoc analyses without them and with best member (IV-D); Discussion; Table IV row 2 adds a no-exchange vote of the same models |
| A7 Table IV (standard) gaps | Fixed: calls and tokens; configuration selection row; paired test; row 1 now a count |
| A8 winner's-curse size | Fixed: SE-based statement in V-A (could explain part, probably not all, of the 3.50 pp). S6 comparator type not tabulated (keyword counts unreliable) |
| A9/T7/D2 proposed vs competitor | Fixed: "re-run by the same authors" corrected; within-study difference with CI; three explanations; labelled post hoc. Arm-class column in Table S3 not added (the post hoc contrast is reproducible from `arm_class` in the reconciled tables) |
| A10 MAS definition vs exclusion | Fixed ("each with its own role or context"; consistent with the Methods exclusions) |
| A11 Snell condition | Fixed (FLOPs-matched, difficulty-dependent; wording follows the abstract) |
| A12 Conclusion questions | Fixed (calls and tokens; reasoning models; items after training cutoff; not medicine-specific) |
| D1 other studies may have peer-reviewed versions (ST052, ST119 in the preprint contrast; 17 candidates) | Disclosed in V-C and limitations (counts as macros); NOT changed in data: verifying the EMNLP versions needs the review lead (see author items) |
| D minor: pre-D-042 S6 also predates D-043 | Fixed in IV-E and Table S1 note |
| D minor: Robust column uses study-level shifts | Fixed: Methods states the code's level; build asserts identical verdicts at both levels; comment corrected |
| D minor: Impact Statement 12.27 | Fixed (absolute calls per question) |
| D minor: IQR 7.76 vs 7.77 | Not changed: computed from unrounded quartiles |
| D minor: Table S2 ST080 shows arXiv title | Not changed (title of the first report of the study group); author item |
| D minor: year field inconsistent | Not changed (not used in analysis) |
| D minor: S4 caption SB6; ST121 tokens | Fixed |
| C1 comparator terms | Fixed: RQ1/RQ2 introduce *matched baseline* and *strongest reported single agent*; variants removed (lay wording kept only in the Impact Statement) |
| C2 evaluation groups / benchmark | Fixed: III-B rewritten; "evidence-map sets"; "benchmarking studies" |
| C3 rows vs comparisons | Fixed: definition in III-E; III-A wording |
| C4 IEEE style | US spelling (main text and supplement prose; strategies untouched); sentence-initial numeral removed. Serial comma not applied globally (risk of introducing errors; IEEE copy-editing applies it) |
| C5 supplementary order | Fixed: S3 comparisons, S4 subgroups, S5 risk of bias; checklist cited as "Supplementary Material" |
| C6 abbreviations | Fixed (MAS, CI, PRISMA, SWiM, PRESS, GRADE, RoB 2, ROBINS-I, OSF; review lead glossed; condition defined) |
| C7 RQ1 echo, contribution in Conclusion | Fixed |
| C8 repetition | Fixed (Background and V-B trimmed) |
| C9–C15 minor | Fixed (strict level not coded; long sentences split; signed shifts; intro wording; abstract; Table IV cells; X11, assessors, publication-bias domain, unit of analysis moved) |
| T4 reports vs studies | Fixed |
| T5 pre-correction S6 | Fixed |
| T6 certainty language | Fixed (V-A, Conclusion, Impact Statement) |
| T8 supplement labels | Fixed (status label, "main-search", SB6 legend, deviations in date order) |
| T9 PRISMA-S | Fixed: PRISMA-S table in S6; III-C states registries, prior work, de-duplication. Fig. 1 layout kept (citation search shown in the main box with its own count) |
| T10 pre-submission | Author items (README) |
