# Round 3 (v4) — Fact-checker report

**Verdict:** Nearly ready for the authors' own review. Every number in the abstract, main text, Tables 1–6, the figure captions and the supplement traces to a generator and a manifest entry: 530 macros are used and all 530 have a manifest entry. The build log has no undefined macros or references. The round-1 must-fix items F-01 to F-05 are resolved, and the key values re-derive from `extraction/v2/reconciled` through `analysis/lib`. Two wording errors remain that make statements untrue (F3-01, F3-02). Four consistency issues should also be fixed.

Scope:
- Manuscript: `parts/01`–`06`, `main.tex`, Tables 1–6, the captions of Fig. 1 and Fig. 2.
- Supplement: `supplementary.pdf`, extracted with `pdftotext -layout`.
- Generators and manifests: `emit_manuscript_numbers.py`, `emit_derived_numbers.py`, `emit_rq_numbers.py`, and the four manifests.

Re-derivation scripts are in the session scratchpad and are not in the repository.

## Re-derived values (all match the macros)

| Quantity | Macro value | Re-derived |
|---|---|---|
| Primary analysis | 255 rows → 201 comparisons, 29 studies, median +4.8 (95% CI 3.1 to 6.3), study median 5.0 | same |
| S6 | +1.3 (−1.0 to +2.67, printed +2.7) | same |
| Paired gap | median 2.4 (IQR 0.0 to 6.5) | same. Gap positive in at least one comparison in 24 studies; study median zero in 9 (all comparisons zero in 5). The Results wording "study median was zero in \RqGapStudiesZero" is correct. |
| Cost | \RqCostReportedStudies 11 | 11: ST008, ST041, ST057, ST059, ST062, ST063, ST074, ST079, ST090, ST115, ST121. R is reported for 9 of them; ST005 adds 19 derived rows, so \StudR = 10. ST008 and ST041 reported cost for the multi-agent system only, which matches the NR note of Table 1. |
| Self-consistency | 116 rows → \RqSCN 109, 15 studies | same. All 5 \RqSCWithR studies have `cost_source = reported` (ST057, ST063, ST079, ST090, ST121). Near-budget rows: ST079 ×3, ST090 ×2, ST121 ×1, gains −5.2 to +4.6. Top study: ST065 with 30 rows. |
| Within-study ablations | Agent-number: 2 better, 2 worse, reported configuration better in 3 | Agent-number values agree with the AGENT_LEVELS rows. Supplementary Table 7 also agrees: 67 mechanism rows, 12 studies, 12 components, 19 contrasts, none negative, 15 derived R (ST022 ×4 at 2.00, ST005 ×11 at 4–6). The 7 components ablated in two studies are the named seven. The top five row losses are context sharing (ST115 ×4, ST104 ×1). |
| δ_base | Like-for-like 7.8 (MedQA/GPT-3.5: 52.7–60.5) and 10.5 (MMLU: 65.5–76.0), 5 studies; all baseline types 10.5–32.8 | same |
| Table 1 cost column | | US$ study medians 0.94–1.44 (4 studies), tokens 0.94–12.27 (2), reported calls 1.20–1.60 (3), derived 5.00 (ST005) |
| Counts and identities | | All hold: Supplementary Table 1 statuses sum to 134 (29 + 66 + 19 + 6 + 2 + 4 + 1 + 4 + 3); Supplementary Table 2 has 255 rows; the baseline types sum to 201. |
| GRADE | 5 levels down | Arithmetic and thresholds consistent: risk of bias 61% (−1), inconsistency IQR 7.8 > 6 (−1), indirectness 12% (fixed −1), imprecision 0, publication bias 17.4% and 6.4 pp (−2). |

## Round-1 and round-2 fixes: status

**Resolved:**
- F-01: shared-source de-duplication sentence; H2 and context-sharing studies named as non-independent; assert.
- F-02: like-for-like range used in the headline.
- F-03: \RqCostReportedStudies used; ST005 named as derived.
- F-04 and round-2 decision 1: chance excess compared with the paired gap; upper-bound wording; assert `win_hi < RqGapMedian`.
- F-05: rounds row.
- F-07: Methods states the recruitment coding; Results lists all seven components.
- F-08, F-09 (rows), F-12, F-13, F-14 (removed), F-16 (dropped), F-17 (sentence gone).

**Partly resolved:**
- F-06: zero-shot direct is now named inside "zero-shot direct prompting or an unspecified or other configuration", but it is not classified as prompting.
- F-18: see F3-02.
- F-11: typed process numbers remain, but each is sourced in the Methods header and covered by "process statistics are quoted from dated project records". Acceptable.

## Supplement agrees with the main text

These all agree:
- Table numbering: Supplementary Table 6 is baselines, 7 is ablations, 8 is the checklists. Citation order is 1 to 8, with 8 first cited in Methods. The SI statement in `main.tex` matches.
- Supplementary Table 5:
  - 17 amendments;
  - 34 of 100 rows;
  - seven S6 studies;
  - pre-correction S6 +2.0 (26/28 studies);
  - MainRetr +5.0 (3.6 to 6.7; 194; 28);
  - 3 of 16 rules written late;
  - batches 17–20.
- Supplementary Tables 6 and 7: every count and range.
- Supplementary Table 3: mechanism medians and the hard subsets (30 + 5 = \RqDiffHardRows 35).

Only F3-04 below is a mismatch.

---

## Must fix

**F3-01 (准确性): "No handling of unparseable answers was stated in \RqParseNRStudies (27) studies (226 of 255 rows)" undercounts. No primary study states it.**
- Locations: Results line 450; Table 5 row 5; Discussion line 200; Abstract header.
- Evidence: `emit_rq_numbers.py` lines 171–178 count as "stated" any `parse_failure_handling` value that does not start with NR. The only two such studies describe tie or consensus rules, not unparseable outputs:
  - ST008: "ties after three rounds counted with weight 0.5 … main runs: NR";
  - ST022: "majority voting applied when agents do not reach consensus".
- So the true count is 29 of 29 studies (255 rows).
- Fix:
  - Count values about ties or consensus as not stated (or recode the two cells), and regenerate.
  - Text: "None of the \MainK primary studies stated how unparseable answers were handled."
  - Add an assert that every non-NR value mentions parse, format or invalid output.

**F3-02 (准确性): the abstract says "all \RqMechPairs component ablations favored the reported system".**
- Location: abstract, `parts/01` line 80.
- Evidence: the 19 are study-by-component contrasts (study medians). The ablation rows number 67, and some do not favor the reported system: ST005 combo_135 −0.1, combo_1345 −0.1, and two rows at 0.0 (Supplementary Table 7b).
- The header claims the round-1 wording "component-ablation contrasts", but the compiled text dropped "contrasts".
- Fix (same word count): "all \RqMechPairs study-level component contrasts favored the reported system". Alternative: "in all \RqMechPairs study-by-component ablations".

## Should fix

**F3-03 (一致性): "Medprompt" appears in the Discussion but was removed from Results.**
- Locations: Discussion line 121 "(chain-of-thought, few-shot, or Medprompt)"; also Methods line 348.
- Results deliberately dropped the name (no bib entry) and describes it instead (Results lines 286–287).
- Round-2 decision 6 kept the name in the Discussion only "if Results keeps it".
- Fix: use the Results description, or drop "or Medprompt" in both the Discussion and Methods.

**F3-04 (一致性/准确性): Supplementary Table 3 calls ST065's hard subset "rubric-defined".**
- Location: caption of Supplementary Table 3 ("1 study reported a rubric-defined hard subset (30 comparisons…)").
- ST065 selected hard items by model failure: "Questions where less than 50% of models provide correct answers … are categorized as hard candidates" (`extraction/text/arXiv_2503.07459.txt`, Benchmark construction). The rubric was only used afterwards to check reasoning depth.
- Results line 360 and Discussion line 170 state the selection correctly.
- Fix in `build_supplementary.py`: "1 study reported a hard subset selected by model failure (30 comparisons, +5.0 pp)".

**F3-05 (一致性): Discussion line 128 says "baselines of the same kind (single agents without tools or retrieval)".**
- The like-for-like cells mix zero-shot, few-shot and CoT self-consistency baselines (Supplementary Table 6; ST057 and ST128).
- The same sentence then says the baselines differ in "prompting".
- Fix: "baselines without tools or retrieval on the same model and benchmark differed by …".

**F3-06 (客观性): "chance selection … could account for part of the paired gap" (Results line 285; Discussion line 144).**
- The upper bound (\DvWinnerHi 2.3) is 0.1 pp below the median gap (2.4), and the assert passes by that margin.
- "Part" is formally true but undersells it.
- Suggest: "…could account for up to nearly all of the median paired gap, though less if, as is likely, the results are correlated".
- Note: the assert will fail on any small data change. Decide now what wording to use if \DvWinnerHi ≥ \RqGapMedian.

## Consider

- **F3-07:** Table 5 cost cell: "\RqCostReportedStudies of \MainK report any cost; \StudR for both arms, \StudRDerived of them (ST005) derived by us". It reads as if the 10 were a subset of the 11 reporters, but ST005 is not among the 11. Use "cost for both arms in \StudR (one, ST005, derived by us)".
- **F3-08:** Discussion line 238: "compatible … with one of about the MID". The upper limit is +2.7 against a MID of 2.0. Consider "with one slightly above the MID" or "up to \SensSixCIhi pp".
- **F3-09:** Methods lines 401–403 say that "primary rows in this window were counted" (\DvNearBudgetRows). That result no longer appears in the main text; it is only referred to in Supplementary Table 5. Report it or drop the clause (必要性).
- **F3-10:** The manifest gloss for \RqGapStudiesZero says "the matched baseline was the strongest". That holds for only 5 of the 9 studies, so the gloss should read "median gap 0". The text itself is correct.
- **F3-11:** `emit_derived_numbers.py` line 357 still asserts the old "probably not all of the S6 fall" sentence, which no longer exists. It is harmless, but it can stop the build for a sentence that is not in the paper. Remove it.
- **F3-12:** `supplementary.pdf` (06:07:48) was built before the last `emit_rq_numbers.py` run (06:07:56). The values are identical now, but follow the README order (build_npj, then build_supplementary) for the final build.

## Comparative sentences without an assert

All other comparative sentences have a guard: `emit_derived_numbers.py` lines 202–397, or `emit_rq_numbers.py` lines 535–595. These do not:

1. Results lines 325–326: "call ratios are small because … the baseline closest in cost … was often itself a multi-call configuration". True: 13 of the 14 reported call rows have a CoT self-consistency baseline.
2. Results line 389: "in both studies that ablated it". The top-five assert checks the factor, not that both studies appear. True now.
3. Discussion lines 158–159: "the first is weighted toward one benchmarking study". ST065 supplies 30 of 116 rows, and its median is −0.3. True but unguarded.
4. Discussion line 238: "about the MID" (F3-08).
5. Discussion lines 109–110: "cost was seldom reported for both arms" and "few comparisons held the budget equal". Qualitative: 9/29 and 6 rows.
6. Results lines 171–172: "most studies named a model family without a dated version and reported a single run". D3 high in 19/29 and multi-run in 9/29. True.
7. Discussion lines 210–211: δ_base "is an upper bound". A reasoning claim from coarsening; no check is possible.
