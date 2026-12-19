# Round 1 — fact-check and data-chain audit (npj v3, 2026-12-16)

Role: fact-checker / data-chain auditor. Scope: `parts/01–06`, `figures/prisma_flow.tex`,
`figures/per_study_fig.tex`, `tables/tab_primary_studies.tex`, `supplementary.tex`; macros in
`numbers.tex`, `numbers_extra.tex`, `numbers_derived.tex` and their manifests. No file other than this
report was edited.

## Method

1. Resolved every macro in the parts (the values that appear in the PDF) and checked each sentence
   against the macro's manifest entry for population, unit, and level (comparison vs study, rows vs
   comparisons, reconciled vs EA/EB, primary vs S6).
2. Recomputed derived and headline values independently from `extraction/v2/reconciled` through
   `analysis/lib` (`load_reconciled`, `primary_spec`, `collapse_ties`, `summarise`,
   `highest_baseline`), from `screening/S3/S3_merged.csv` / `S3_final.csv`,
   `search/sentinel-recall_v3.csv`, `search/search-log.csv`,
   `analysis/outputs/grade_reconciled.json`, and `git show 2029bd9:analysis/outputs/analysis_provisional.json`.
3. Checked hand-typed facts against `protocol/protocol_v1.0.md`, `design/plan.md`,
   `protocol/amendments.csv`, `protocol/decision-log.md`, `protocol/execution-log.md`,
   `protocol/coi_records.csv`, `protocol/grade_framework_v1.md`, `extraction/reconciliation_brief.md`,
   `extraction/extractor_brief.md`, `screening/S3/adjudication_rules_v1.md`, `analysis/lib/estimators.py`,
   and git history.
4. Checked the claims the writers added relative to TAI (`paper/ieee-tai/sections/*.tex`), and checked
   consistency between the main text and the Supplementary Information (SI).

## Recomputed values (all match unless a finding says otherwise)

| Quantity | Manuscript | Recomputed |
|---|---|---|
| Primary: rows / comparisons / studies | 255 / 201 / 29 | 255 / 201 / 29 |
| Primary median, 95% CI, study-level median | +4.80 (3.10 to 6.30), +5.00 | 4.80 (3.10, 6.30), 5.00 |
| IQR | +1.90 to +9.67 | q1 1.90, q3 9.665 |
| Positive / zero / negative comparisons; negative studies | 169 / 2 / 30; 4 | 169 / 2 / 30; 4 |
| Tie rows / sets / sizes / median range | 74 / 20 / 2–6 / 7.35 | 74 / 20 / 2–6 / 7.35 |
| S6 median, CI, study median, negative rows/studies, % ≥ MID, IQR | +1.30 (−1.00, +2.67), +1.50, 76/11, 39%, −2.35 to +3.70 | identical (q3 3.695) |
| S6 lower / equal than primary, by study | 22 / 7 | 22 / 7 (with the generator's 1e-9 tolerance) |
| ST063 / ST065 primary and S6 medians | −2.65/−5.25; +5.00/−2.80 | identical |
| R rows / studies; calls/tokens/USD rows | 70 / 10; 33/21/16 | identical |
| Reported call ratios (study medians); derived study | 1.20–1.60; 5.00 | ST079 1.20, ST057 1.55, ST062 1.60; ST005 5.00, `cost_source = derived-from-architecture` |
| Token and USD study medians | 0.94–12.27; 0.94–1.44 | ST115 0.94, ST121 12.27; 0.94–1.44 |
| Near-budget rows / studies; with SC baseline | 18 / 7; 4 rows from 2 studies | identical (ST079 ×3, ST121 ×1) |
| Absolute calls per question (study medians, derived excluded) | 2.9–11.9, 5 studies | 2.945–11.9, 5 studies (row minimum 2.55) |
| Reasoning-model rows / studies | 82 / 7 | 82 / 7 |
| Heterogeneous rows / studies; median without them | 91 / 9; +4.44 (2.20, 6.00; 24) | identical |
| Proposed vs re-run competitor | 88 comparisons from 21 studies, +6.00; 113 from 18, +3.53 | identical |
| Median SE of a single accuracy; best-of-2 to best-of-5 inflation | 1.9 over 105 rows; 1.1–2.3 | 1.943; 1.10–2.26 |
| Baseline types (114/34/23/14/7/4/3/2) and percentages 57/17/11 | as printed | identical; they sum to 201 |
| Late-screened: total / included / excluded / pending | 110 / 9 / 98 / 3 | identical; batches 17–20 |
| Full-text disagreements / settled | 24 / 21 | 24 / 21 |
| Full-text κ, overall and batch range | 0.90, 0.47–1.00 | 0.90; minimum 0.47 in batch 17 (a batch with the changed model) |
| Sentinels: total / main search / OpenAlex only | 12 / 11 / 1 (SN12) | identical |
| S6 before D-042 | +2.00 (−1.00, +4.50; 26 studies), primary k 28 | identical (commit 2029bd9) |
| Table 2 risk of bias by domain | as printed | matches SI Table 4 row by row |
| GRADE domains and levels | Table 5 | match `grade_reconciled.json` and `grade_framework_v1.md` thresholds |
| Search counts | PubMed 1131 … citations 658; OpenAlex 5568; Embase 1574; Scopus 2722 of 2734; WoS 1676; Cochrane 56 | match `search-log.csv`; 7996 + 658 = 8654; 5568 + 5972 = 11540 |
| Flow arithmetic, main and supplementary | Fig. 1 | every subtraction closes (8654→5023→3315→771→658→548+110; 11540→2840→2798→1783→307→176) |
| Seed / iterations / percentile indices | 20260923, 4,000, 2.5th and 97.5th | `estimators.py`: SEED, ITERATIONS, `boots[int(0.025n)]`, `boots[int(0.975n)]` |
| Seed in code before freeze | "fixed in the analysis code before the protocol was frozen and is not named in the protocol" | `random.seed(20260923)` in `analysis/main_analysis.py` at 0653894 (2026-09-23); freeze 1adc8fe (2026-09-25); no seed in `protocol_v1.0.md` or `plan.md` |
| Protocol SHA-256 | — | current file `5176d76b…6675`, as recorded in `execution-log.md` E-004 |

Hand-typed values that were verified: freeze date of 25 September 2026; pilot on 20–23 September with
PubMed and arXiv and 13 studies (D-006, E-001); search dates of 25 September, 1 October, and 6 December
2026; the six MMLU subsets (`plan.md` §2.5); the cost-metric order USD, tokens, calls × context, calls
(`plan.md` §3.6) against calls as the main metric (`plan.md` §1.2, protocol §13); the baseline hierarchy
(plan §7.3); the 21-day window and the 10% recalibration rule (protocol §11c); calibration on ≥60
records; κ ≥ 0.70; spot checks of about 10%; RoB calibration on five papers (`rob_calibration_set.csv`,
5 rows); 64% agreement on the first 45 studies (AM-11); 45.9% row disagreement and 97% baseline
agreement (`reconciliation_brief.md`); 34/100 rows decided by the identifier (`extractor_brief.md`);
13 + 3 adjudication rules (A-R1–A-R13, then A-R14–A-R16); difficulty strata needing at least three
studies (plan §9.3); pooling needing ≥5 comparisons from ≥3 studies with variances; interaction tests
at k ≥ 5; a starting GRADE level of moderate; no α or sidedness for the sign tests (none in the protocol
or the plan); the seven corrected S6 studies (D-042: ST008, ST041, ST022, ST057, ST063, ST056, ST128);
ST080 in Findings of ACL 2026 (D-043); prior meta-analysis with OR 2.22 (1.31–3.74) from 30
comparisons in eight studies (preprint full text, line 1329, and abstract); R02860 excluded as X1 by
both reviewers (`S3_merged.csv`, batch 11); sentinels proposed by AI and confirmed by the review lead
(A-003, D-004, D-008); reconciliation by an agent (`reconciliation_brief.md`); and the GRADE meaning of
"very low" ("likely to be substantially different").

## Findings

### F1 (must-fix): A-006 was made after the protocol freeze, not before
- Location: `parts/05_methods.tex:44` ("\AmendmentsTotal amendments (six of them made to the draft
  before the protocol was frozen)"); `supplementary.tex:692` ("A-001 to A-006 were made before protocol
  version 1.0 was frozen").
- Evidence: `protocol_v1.0.md:4` says the frozen version incorporates "A-001 至 A-005". In
  `execution-log.md` the freeze (E-004) comes before the PRESS review (E-009), and D-010 adopted the PRESS
  recommendations as search strategy v3, which is A-006. In `search-log.csv` the v2 runs are at 02:51–03:35
  and the v3 runs at 04:05 or later on 25 September, both after the freeze commit 1adc8fe (02:46 −07:00).
- Fix (Methods): "…lists the \AmendmentsTotal amendments (five incorporated in the protocol when it was
  frozen, and a sixth, the revised search strategy after the PRESS check, made the same day before the
  searches reported here)…". Fix (SI Table 5 note): "A-001 to A-005 were incorporated in protocol
  version 1.0 when it was frozen on 25 September 2026; A-006 (search strategies v3, after the PRESS
  check) followed the same day, before the searches reported here." Also change the A-006 row's
  "Outcome data seen" cell if needed (it already reads "Pilot data; based on search counts and recall
  only", which is correct).

### F2 (must-fix): Fig. 2 does not show every comparison
- Location: `parts/05_methods.tex:281` ("Fig.~\ref{fig:perstudy} shows every comparison by study").
- Evidence: the figure legend (`figures/per_study_fig.tex`) says "Each point is the median of a study's
  comparisons", and `per_study_data.csv` holds one median per study. The npj rule that plots show the
  full data distribution is therefore not met by the sentence as written.
- Fix: "…Fig.~\ref{fig:perstudy} shows the median of each study under both comparators, and
  Supplementary Table~2 lists every comparison row." Optionally, if the authors want to meet the
  full-distribution rule in the figure itself, add per-comparison points (small grey dots) to the
  per-study rows. That is a figure change for the merger to decide.

### F3 (must-fix): the claim that the prior review did not report inference cost is contradicted by its text
- Location: `parts/02_introduction.tex:72–74` ("It did not fix the comparator in advance, test how far
  the gain depends on that choice, report inference cost, or rate the certainty of the evidence."). This
  sentence was added relative to TAI, which said only "It did not rate the certainty of the evidence"
  (`ieee-tai/sections/02_background.tex:66`).
- Evidence: the preprint (`extraction/text/DOI_10_21203_rs_3_rs_10668337_v1.txt`, abstract lines
  212–222 and section at line 976) states "Cost data were extracted and summarized". It also reports an
  economic-benefit comparison (accuracy per dollar) for two studies and concludes that
  "cost-effectiveness is architecture-dependent". It was prospectively registered on PROSPERO, so
  "did not fix the comparator in advance" cannot be checked from the files we hold. Its sensitivity
  analyses were leave-one-out and correlation corrections (lines 757–762), so "did not test how far the
  gain depends on that choice" is supported.
- Fix: "It took each study's comparator as reported and did not test how far the gain depends on that
  choice; it summarized cost for two studies but did not relate the gain to inference cost across
  comparisons, and it did not rate the certainty of the evidence." (Same length; the Discussion at
  `04_discussion.tex:57`, "which that review took as reported", already agrees.)

### F4 (should-fix): "the build fails if a sentence that compares two such values no longer holds" overstates the guard
- Location: `parts/05_methods.tex:298–300`.
- Evidence: `build_npj.py:79` runs `emit_derived_numbers.py` with `check=True`, and its asserts cover
  the main comparative sentences. Several comparisons in the text are not asserted, however:
  - "fell by \DvShiftSixAbs pp, more than the MID" (Results l.181): there is no assert that |S6 shift| ≥ 2;
  - "with the same verdict" for the S6 values before correction (Results l.192);
  - "it would remain \gradelevel without the publication-bias downgrade" (Results l.337);
  - "the current value, \BenchNamedXTwoPct%, also exceeds the threshold" (Table 5 note);
  - "differed by about the MID (\ArmAMedian versus \ArmBMedian)" (Discussion l.110);
  - "Most comparisons (\SubgScaleSixN of \MainN)" and "most exclusions were … X1 … or X2" (Results);
  - "fewer than the three the protocol required" (\StudDiffStratified < 3).
- Fix: either add these asserts (each is a single line in `emit_derived_numbers.py`; list them for the
  merger) or reword: "…and the build stops if one of the comparative statements that the generator
  checks no longer holds." Also remove the stale header comment at `04_discussion.tex:9–10` ("Not
  asserted … part, but probably not all"). That comparison is now asserted (the winner's-curse assert
  in `emit_derived_numbers.py`).

### F5 (should-fix): the protocol's version-control tag no longer exists
- Location: `parts/05_methods.tex:33` ("time-stamped by a version-control tag and the SHA-256 digest of
  the protocol file"); SI Table 5, A-002.
- Evidence: `git tag -l` returns nothing, and `.git/refs/tags` is empty. `execution-log.md` E-004 records
  "commit `ce6139e`, tag `protocol-v1.0`", but ce6139e no longer exists after the 2026-12-16 history
  rewrite; the freeze commit is now 1adc8fe. The SHA-256 still matches (`5176d76b…6675`).
- Fix: recreate the tag on 1adc8fe before deposit (author action), or reword: "…is time-stamped by the
  freeze commit and the SHA-256 digest of the protocol file (recorded in the execution log)". Add a
  note to the execution log about the hash change (author action, outside this report's scope).

### F6 (should-fix): the second conflict-of-interest record is described as sharing a co-author "with the review team"
- Location: `parts/06_declarations.tex:36–37` ("A second screened report shares a co-author with the
  review team").
- Evidence: D-014 and `coi_records.csv` state that the investigator is not an author of R02860, which
  shares a co-author with R01364 (ST022) and is from the same research group. Whether that shared
  co-author is an author of this review cannot be checked (the author list is `\authortodo`). The X1
  exclusion by both reviewers is verified.
- Fix (if the shared co-author is not an author of this review): "A second screened report, from the
  same research group (it shares a co-author with ST022), was excluded at full-text screening by both
  reviewer agents." Otherwise keep the sentence and add the initials.

### F7 (should-fix): "several model calls" should give the range
- Location: `parts/04_discussion.tex:76–78` ("because each answer from a multi-agent system took several
  model calls where this was reported"). This sentence was added relative to TAI.
- Evidence: the study medians run from 2.9 to 11.9 in the five studies that reported them, and the lowest
  row value is 2.55 calls. "Several" is defensible, but "each answer" generalizes from 5 of 29 studies.
- Fix: "…because, in the five studies that reported it, a multi-agent answer took about \DvCallsAbsStudyMin
  to \DvCallsAbsStudyMax model calls, each of which adds cost."

### F8 (should-fix): the four preprint candidates "would enter" the primary analysis is too strong
- Location: `parts/04_discussion.tex:104–105` (carried over from TAI).
- Evidence: `DvPreprintCandEligible` counts studies that meet the other criteria "in the reconciled or
  either extraction table" (manifest), that is, partly in unreconciled data.
- Fix: "…the \DvPreprintCandEligible of them that meet the other admission criteria in at least one
  extraction table could enter the primary analysis after reconciliation."

### F9 (should-fix): the main text and the SI disagree on which citation tracking was not done
- Location: `parts/05_methods.tex:99` ("forward and backward citation tracking of included studies");
  `supplementary.tex:725` ("backward citation tracking of included studies").
- Evidence: the protocol (§9, "补充" row) names forward and backward tracking of included studies.
  Neither was done; the forward citation search covered benchmark papers only.
- Fix: SI Table 5 row: "forward and backward citation tracking of included studies".

### F10 (optional): the date of the arbitration deviation
- Location: `supplementary.tex:715` ("2026-09-25 onwards … (decision D-016)").
- Evidence: D-016, which delegated the review lead's arbitration to the execution agent, is dated
  2026-10-02. Earlier agent-made decisions (D-010 on 2026-09-25, D-013 on 2026-10-01) are logged as
  pending review-lead confirmation.
- Fix: "2026-10-02 onwards (D-016; earlier execution-agent decisions logged as pending confirmation)",
  or keep 09-25 and cite D-010/D-013 as well.

### F11 (optional): rows and comparisons are mixed in the S4 sentence
- Location: `parts/03_results.tex:200` ("which removed \RowsRagTool rows from \StudRagTool studies").
- Evidence: 26 rows, but Table 3 shows n = 187 comparisons (201 − 14). A reader subtracting will not
  find 26.
- Fix: "…which removed \RowsRagTool rows (14 comparisons) from \StudRagTool studies". This needs a
  macro, for example `\SensFourRemovedN` = MainN − SensFourCorrN, or simply drop the parenthesis.

### F12 (optional): the IQR width in Table 5 differs from the printed quartiles
- Location: Table 5, inconsistency row: "IQR \GradeIncIqr pp" = 7.76; Results l.152 prints the
  quartiles as +1.90 and +9.67, whose difference is 7.77.
- Evidence: q3 = 9.665 is rounded up for display, while 9.665 − 1.90 = 7.765 is rounded down in
  `grade_reconciled.json`.
- Fix: print `GradeIncIqr` to one decimal place (7.8), or compute it from the rounded quartiles in
  `emit_manuscript_numbers.py`.

### F13 (optional): the citation-search count is described as "retrieved"
- Location: `parts/05_methods.tex:89` ("retrieved \SrcCitations publications citing …, keeping citing
  works whose title or abstract matched").
- Evidence: SI Note 1 and `search-log.csv` give 658 as the records kept after the filter.
- Fix: "…a citation search on the same date kept \SrcCitations of the publications citing the source
  papers…, those whose title or abstract matched the multi-agent concept."

### F14 (optional): "standard library only"
- Location: `parts/05_methods.tex:300–301`, `parts/06_declarations.tex:22`.
- Evidence: every current pipeline script imports the standard library only. The exception is the pilot
  script `analysis/figs.py`, which imports numpy and is not used by this paper.
- Fix: exclude `analysis/figs.py` (and `analysis/pilot/`) from the deposit, or say "the analysis and
  number-generation scripts use the standard library only".

### F15 (optional): PRISMA-S item 6 points to the wrong section
- Location: `supplementary.tex`, PRISMA-S row 6 ("Contacts: Methods: Information sources and search
  (authors not contacted)").
- Evidence: the non-contact of authors is stated in Methods, Selection process ("author requests were
  not used") and in Data collection and data items, not in Information sources and search.
- Fix: "Methods: Selection process; Data collection and data items (authors not contacted)".

### F16 (optional): "pilot extraction" for the 34/100 finding
- Location: `parts/05_methods.tex:176–177`; SI Table 5, tie-set deviation row.
- Evidence: `extractor_brief.md` attributes 34/100 to "batch 01" of the formal extraction (the
  deviation is dated 2026-10-02, after the freeze), not to the September pilot.
- Fix: "after the first extraction batch showed that this label decided 34 of 100 primary rows".

### F17 (note to merger, no text change): SI numbering differs from the writing brief, but the manuscript is consistent
- The writing brief maps SI Table 1 to amendments, Table 3 to risk of bias, and Table 5 to comparison
  rows. The built SI uses 1 = study status, 2 = comparison rows, 3 = subgroups, 4 = risk of bias,
  5 = amendments and deviations, 6 = PRISMA. Every in-text citation (Results l.43, 52, 65, 114, 191, 268;
  Methods l.31, 44, 74, 212, 237, 292–296) and the SI list in `main.tex` follow the built numbering. I
  found no mismatch. The stale comment in `emit_manuscript_numbers.py` ("Supplementary Table 5: every
  primary row") should read Table 2.

### Checked and correct: the writers' additions relative to TAI
- Seed fixed in code before the protocol freeze and not named in the protocol: correct (see the table above). TAI's "at the protocol freeze" was less precise; the npj wording is better.
  The code comment in `estimators.py` ("registered in the protocol") is wrong. That is outside the
  manuscript, but the authors should correct it before deposit.
- Protocol named no α or sidedness: correct.
- Agents proposed the sentinel papers and reconciled the extraction tables: correct.
- R02860 excluded as X1 by both reviewers: correct (the wording about the co-author is F6).
- GRADE gloss of "very low": correct.
- ST005 ratios derived by us: correct (`cost_source = derived-from-architecture`; the only derived study).
- Build-fail claim: F4. "Several model calls": F7.

### Consistency between the main text, tables, and SI (all correct)
- SI Table 1 status counts: Primary 29, preprint 66, no primary-tier 19, no within-study comparison 6,
  no matched comparison 2, attribution 4, baseline on accuracy 1, no comparison meeting all criteria 4,
  no paired comparison 3, total 134. These match the Results gate macros.
- SI Table 2 has 255 rows (= \RowsPrimary).
- SI Table 4 tallies equal Table 2.
- SI Table 5 has 17 amendment rows (= \AmendmentsTotal).
- The PRISMA checklist's paragraph references (Introduction 1–5 and 6; Discussion 1–5, 6, 7, 8, 9) match
  the parts.
- Table 1's per-study n values sum to 201; the benchmark study counts (24/7/7), the SB1 count (2
  studies) and the A4 count (2 studies) match the Results text.

## Scores (1–5)

1. Logic: 5. The chain from the matched baseline to S6, cost, and the standard is tight.
2. Completeness: 4. PRISMA and PRISMA-S items are located; the tag and anchor are missing (F5).
3. Necessity: 4. Every statement traces to a submitted file except the missing tag (F5).
4. Readability: 4. Not the focus of this audit; no number is ambiguous apart from F11 and F12.
5. Reproducibility: 4. The seed, iterations, generators, and manifests all verified; the tag is missing (F5).
6. Concision: 4. Not assessed in depth.
7. Consistency: 4. The main text and SI agree except for citation tracking (F9) and the A-006 note (F1).
8. Coherence: 4. Not assessed in depth.
9. Relevance: 5.
10. Objectivity: 4. There are small overstatements (F4, F7, F8).
11. Accuracy: 3. Every macro recomputed correctly, but three hand-written claims are wrong (F1, F2, F3).
12. Validity: 4. The definitions of macros match their sentences (population, level, unit) throughout.
13. Sufficiency of evidence: 4. F7 and F8 rest on partial data.
14. Clarity of contribution: 5.
15. Scope limits and transparency: 4. The interim status and deviations are disclosed; the tag history is not (F5).
16. Citation reliability: 3. The description of the prior review contradicts its text (F3).
17. Figure and table effectiveness: 4. Fig. 2 is described as showing every comparison, which it does not (F2).

## Five most important findings
1. **F1**: A-006 is described as made before the protocol freeze in both the Methods and SI Table 5;
   the protocol and the execution and search logs show it came after the freeze.
2. **F3**: the new Introduction sentence says the prior review did not report inference cost; that
   review extracted and summarized cost data.
3. **F2**: the Methods say Fig. 2 shows every comparison; it shows study medians only. This also bears
   on npj's full-distribution rule.
4. **F4**: "the build fails if a sentence that compares two such values no longer holds" is broader
   than the asserts. About seven comparative sentences are unguarded.
5. **F5/F6**: the `protocol-v1.0` tag cited as a time stamp no longer exists after the history
   rewrite. The R02860 conflict-of-interest sentence asserts a co-author shared "with the review team",
   which the records do not establish.

All headline and derived numbers I recomputed (over 40 values, listed in the table above) match their
macros. No macro is used with the wrong population, unit, or level; `\ArmA*`/`\ArmB*` appear only in the
Discussion's description of the gap between the two extraction agents, correctly as study-level medians.
