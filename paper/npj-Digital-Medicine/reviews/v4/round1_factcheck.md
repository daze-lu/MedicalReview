# Round 1 (v4) — Fact-checker report

**Verdict:** Not yet ready. Almost every macro is used with its correct meaning, and the headline numbers re-derive from the reconciled data. Before the authors read the draft, fix two data or validity problems (F-01, F-02) and three wording errors (F-03 to F-05) that make sentences false or misleading.

Scope: parts/01–05, tables/ (Tables 1–6 and the SI csvs), figures/ (Fig. 1 and Fig. 2 captions). Generators checked: emit_manuscript_numbers.py, emit_derived_numbers.py, emit_rq_numbers.py and their manifests, plus analysis/lib (dataset, selection, estimators). The spot checks used lib.dataset.load_reconciled. Scratch scripts are in the session scratchpad and are not part of the repository.

## Re-derived values (all match)

| Value | Macro | Re-derived |
|---|---|---|
| Primary analysis | \MainMedian +4.8, \MainN 201, \MainK 29, study median +5.0 | 4.8 / 201 / 29 / 5.0 |
| S6 (Acc_MAS − Acc_strongest, ties collapsed) | \SensSixMedian +1.3 | 1.3 (201 comparisons) |
| Paired gap | \RqGapMedian 2.4, \RqGapAtLeastMID 111 | 2.4, 111 |
| Self-consistency at any cost | 116 rows → \RqSCN 109; \RqSCK 15; \RqSCStudiesNeg 7 | 109 / 15 / 7 (ST002, ST026, ST063, ST065, ST099, ST128, ST129) |
| Self-consistency near budget | \RqSCNearRows 6, \RqSCNearStudies 3, −5.2 to +4.6 | ST079 ×3, ST090 ×2, ST121 ×1. None tied, so here rows = comparisons |
| Near budget, primary | \DvNearBudgetRows 18 from 7 studies | 18. None tied, so rows = comparisons |
| δ_base cells (si_rq_baselines.csv) | 10.5 / 23.6 / 32.8 | 76.0−65.5, 76.6−53.0, 60.5−27.7 |
| Mechanism ablations | 12 studies, 12 factors, 19 study×factor contrasts, 0 negative | agree with si_rq_ablations.csv |
| Agent-number ablations | 2 better / 2 worse; −7.9 to +2.0 | agree |
| Ensemble tie-set studies | \DvTieSetsEnsembleStudies 4 | ST002, ST005, ST008, ST130, all among the 9 \DvHeteroStudies |

Arithmetic identities also hold:
- Rows: 255 − 74 tie rows + 20 tie sets = 201.
- Benchmarks: 133 + 35 + 33 = 201.
- Baseline types: 114 + 34 + 23 + 30 = 201.
- Admission gates: 66 + 19 + 6 + 2 + 4 + 1 + 4 = 102; 102 + 29 + 3 = 134.
- Reports: 63 + 69 + 4 = 136. Late screening: 98 + 9 + 3 = 110; 548 + 110 = 658.
- RoB: 80 + 52 + 2 = 134 (all studies); 18 + 11 + 0 = 29 (primary).
- Runs: 81 + 56 + 118 = 255. Cost ratios: \RowsR 70 = 33 + 21 + 16.
- Comparison counts: S4 201 − 187 = 14; equal-retrieval 201 − 194 = 7.
- Every DvShift equals Sens*Median − 4.8. GRADE levels add to 5 (1 + 1 + 1 + 2). Sign test: 25/4, P = 1.0e-4.

No \ArmA/\ArmB macro is headlined. They appear once, in Methods line 191, correctly as the extraction agents' estimates before reconciliation. R is never pooled across units in the text. Table 3's Shift column correctly uses \DvShift* (comparison level), not \Sens*Shift (study level, from analysis_provisional.json).

---

## Must fix

**F-01 (研究有效性/准确性): ST104 and ST115 share identical numbers, which looks like copied results.** Affects the primary analysis, the δ_base cell, H2 and the RQ4 context ablations.
- Evidence from the reconciled primary rows: on Qwen3-4B and Qwen3-8B the two studies have the same values to one decimal:
  - baseline 47.7 and 53.0;
  - LatentMAS 66.3 and 75.3;
  - TextMAS 65.3 and 75.0.
- Both studies have `baseline_numbers = run`. Six identical values across two papers are very unlikely to come from independent runs. Most likely one study (probably ST115) reproduced the other's (or LatentMAS's) table.
- Consequences if confirmed:
  - (a) The qwen3-8b δ_base cell reaches three studies only through the duplicated 53.0. Without it the cell has two studies, so \RqBaseCells becomes 2, \RqBaseCellStudies drops, and \RqBaseRangeMedian changes. The 23.6 range is ST097's retrieval baseline against 53.0.
  - (b) \RqScaleStudies = 2 (H2: "in both, the gain was larger with the smaller model") rests on exactly these two studies. They are not two independent observations.
  - (c) Four primary comparisons (TextMAS/LatentMAS on 4B/8B) may count twice, and a cited baseline should fail the primary gate ("a baseline cited from another paper").
  - (d) \RqMechContextK = 2 (ST104, ST115) may also be one source counted twice.
- Fix:
  - Check both full texts.
  - If ST115's values are cited, set `baseline_numbers = cited` (or the attribution flag) on those rows and regenerate.
  - Reword Results lines 180–183 and 263–271 and the Table 4 RQ1 row to the new values.
  - Add a duplicate-value check to emit_rq_numbers.py.

**F-02 (客观性/图表有效性): the abstract's "up to 32.8 points" comes from one atypical baseline.**
- Location: abstract line 41; Results line 270; Table 4.
- The 32.8 is ST059's GPT-3.5 matched baseline, a single agent with tools at 27.7% on a 4- or 5-option MedQA subsample, against ST057's 60.5. si_rq_baselines.csv shows this.
- The strongest single agent ST059 itself reported was plain zero-shot prompting, which was stronger than this baseline.
- Without the tool and retrieval baselines, the estimable spreads are 7.8 (MedQA/GPT-3.5, 4 studies) and 10.5 (MMLU). Those still exceed the 4.8 median gain, so the conclusion survives, but the headline number is set by one near-chance tool configuration.
- Fix, either of:
  - Report the spread among baselines without tools or retrieval in the abstract (new macro).
  - Qualify it: "…differed between studies by 10.5 to 32.8 points, partly because of different single-agent configurations".
- Add an assert that the conclusion still holds without tool or retrieval baselines.

**F-03 (准确性): "reported … for both arms" counts a study whose cost we derived.**
- Locations: Results lines 283–285; Table 5 rows "Calls, tokens, and cost …" and "\StudCostAny of \MainK report any cost; \StudR for both arms"; Table 4 RQ2 cost row; Methods line 402.
- Evidence:
  - \StudCostAny (12) counts studies with any `cost_source` filled.
  - \StudR (10) counts studies with R not None.
  - Both include ST005, whose `cost_source` is `derived-from-architecture` on all 19 of its primary rows. ST005 reported no cost.
  - So 11 studies reported a cost, 9 reported it for both arms, and 1 had ratios derived by us.
- Fix: "Of the \MainK primary studies, \StudCostReported reported some inference cost and \StudRReported reported it for both arms; for one more (ST005) we derived call ratios from the described architecture." Emit the new macros as StudCostAny − StudRDerived and StudR − StudRDerived, with an assert that the derived study has no reported row.
- Same issue in RQ4, Results lines 356–357: "Cost was reported for \RqMechWithR rows from \RqMechWithRStudies studies". 11 of the 15 rows are ST005's derived ratios (`cost_source = derived-from-architecture`, checked on its ablation rows). Use "reported or derived".

**F-04 (逻辑性/准确性): the winner's-curse bound is compared with the wrong quantity.**
- Location: Discussion lines 80–85, guarded by emit_derived_numbers.py line 357.
- The expected excess of the best of k results over their mean (\DvWinnerLo–\DvWinnerHi = 1.1–2.3 pp) is a per-comparison quantity. The sentence compares it with \DvShiftSixAbs (3.5), a difference of two medians. Brief v4 §1 warns against exactly this confusion.
- The matching quantity is the paired gap, median \RqGapMedian = 2.4. Against 2.4, a chance excess of up to 2.3 could explain nearly all of it, so "probably not all" is not supported.
- Fix:
  - Compare with the paired gap: "…would exceed their mean by about \DvWinnerLo to \DvWinnerHi pp by chance, close to the median paired gap of \RqGapMedian pp, so selection by chance could account for much of the gap between the two comparators, though the bound is relative to the mean, not to the matched baseline, and k is assumed."
  - Change the assert to compare with RqGapMedian, or drop "probably not all".

**F-05 (准确性): the "rounds" ablation partly removes an agent, and the rounds are not rounds of interaction.**
- Locations: Results lines 320–322; Table 4 (not shown there); Supplementary Table 8; brief.
- Evidence: \RqRoundStudies = 1 (ST062). Its two analyzed rows are:
  - `sema_rag__tmax1` (+3.4): one exploration round instead of two;
  - `sema_rag__wo_e_agent` (+6.4): the system without its E-Agent, which reconciliation coded as one retrieval round (comment in emit_rq_numbers.py lines 141–144; acc_note).
- Removing an agent is a mechanism change, and these are retrieval or exploration rounds, not rounds of agent interaction.
- Fix:
  - "The number of retrieval rounds was varied in \RqRoundStudies study (more minus fewer rounds: \RqRoundDiffMin and \RqRoundDiffMax pp; the larger value compares the system with a version without its exploration agent)."
  - Or move the `wo_e_agent` row to the RQ4 mechanism ablations.

## Should fix

**F-06 (一致性/准确性): "unspecified or other" hides plain zero-shot prompting.**
- Location: Results lines 207–211; Discussion line 60; strongest_kind() in emit_rq_numbers.py.
- Of the 8 "other" studies, 4 recorded the strongest single agent as `zero-shot-direct`: ST022, ST034, ST059, ST099. This happens where the matched baseline was a tool-using, aggregate or member configuration.
- That is a recognizable prompting configuration, so the header claim "no recognizable keyword" is not true.
- Fix:
  - Classify zero-shot direct as prompting, or add a kind "plain zero-shot single agent".
  - Regenerate \RqStrongPrompting, \RqStrongOther and \RqStrongPromptOrSampling. The Discussion's "in \RqStrongPromptOrSampling of them" would likely rise, strengthening the message.

**F-07 (准确性/一致性): the RQ4 parenthetical is incomplete.**
- Location: Results lines 352–353.
- "none ablated in more than \RqMechMaxK studies (debate 2, topology 2, verification 2, context sharing 2)" reads as a full list. Aggregation (ST002, ST074), hierarchy (ST080, ST099) and recruitment (ST001, ST099) also reach 2.
- `recruitment_scoring` (ST115) is a separate factor. Merged with `m_recruit`, recruitment would reach 3 and break the "no more than two" assert. State the coding choice.
- Fix: "none ablated in more than \RqMechMaxK studies (for example debate, network topology, verification and context sharing, each in two)". Note in Methods that recruitment and recruitment scoring were coded as different factors.

**F-08 (准确性): self-consistency studies "of which \RqSCInPrimary are among the primary studies".**
- Location: Results line 304.
- \RqSCInPrimary = \RqSCK = 15, and an assert forces this equality, so the sentence says "15 studies, of which 15". Say "all among the \MainK primary studies".
- Note: only 23 of the 116 rows are matched-baseline rows. The others are self-consistency arms that were not chosen as the matched baseline.

**F-09 (一致性 with brief v4 §4 terminology, row vs comparison): near-budget counts.**
- \DvNearBudgetRows and \RqSCNearRows count rows. The text calls them "comparisons": Results lines 297 and 307; Table 4 "\RqSCNearRows comparisons".
- Methods line 348 says "primary rows in the window were counted".
- Numerically identical today, because no near-budget row is in a tie set. Still, either compute both macros on tie-collapsed comparisons, or call them rows consistently.

**F-10 (完整性): Table 4's RQ2 cost row drops the derived calls study without saying so.**
- The k; n cell is \StudR; \RowsR (10 studies, 70 rows, including ST005's 19 derived rows).
- The calls range is \DvRCallsRepStudyMin–Max, which covers the 3 reported studies only.
- Add "reported calls" and the derived 5.00 (or remove ST005 from k and n).

**F-11 (可复现性/brief v3 §2 rule 1): typed results in Methods and Discussion that should be macros or traced.**
- Methods:
  - line 68: "294 rows from 68 studies", "13 studies";
  - line 133: "nine medical question-answering benchmarks" (use \CitBenchmarks);
  - line 189: "45.9% of rows", "97%";
  - line 215: "34 of 100 primary rows";
  - lines 250–251: "five papers", "64%", "first 45 studies";
  - line 171: "13 rules … three after";
  - line 223: "seven studies".
- Discussion:
  - line 166: "three factual errors";
  - line 176 and Methods line 166: "last four full-text batches".
- These are process results, not design constants. Emit them from the pilot, calibration and log sources, or name the source document in a header comment. External figures (OR 2.22, 1.31–3.74, 30 comparisons from eight studies; 1.3 and 2.7 points) are citations and fine.

**F-12 (客观性): the abstract says "No study compared hard with easier items".**
- \RqDiffBothStudies counts primary studies only. ST048 is on a difficulty subset; studies outside the primary set were not checked.
- Use "No primary study", as Results and Discussion line 49 do.

**F-13 (准确性): ST008's agent-number ablation also changes models.**
- AGENT_LEVELS records ST008 "4 vs 3" as "MCC with three models; variant adds a fourth". Adding a different LLM changes the model composition as well as the count, so it is not a pure agent-number ablation.
- Either exclude it, which leaves 2 better / 1 worse (RqAgentMoreWorse stays > 0, so the assert still holds), or say so in Supplementary Table 8.

## Consider

- **F-14:** Results line 177: "This was mainly because \DvTieSetsEnsemble of the \TieSets sets … held the results of a system's member models". This causal claim is unguarded; no code compares the tie ranges of ensemble and other sets. Add a check (median range in ensemble sets > other sets) or say "most of these sets held…".
- **F-15:** Results lines 293–294: "The call ratios are small because … the baseline closest in cost … was often itself a multi-call configuration." Unguarded. The data support "often": 38 of the 70 R rows have a self-consistency, multi-model-vote or self-refine baseline. Add an assert or give the count.
- **F-16:** Results line 299: "none was matched by design" is not computed by any generator. Trace it to an extraction field, or keep it in the header's list of checked statements.
- **F-17:** Discussion line 156: "including results in which a multi-agent system was less accurate than all of its single-agent baselines" refers to ST038 (selection.py docstring). It is unguarded; add a check, or cite ST038.
- **F-18:** Abstract line 43: "study-level single-component ablations". These contrasts are study × component (19 contrasts from 12 studies), not study-level. Use "all \RqMechPairs study-by-component ablation contrasts favored the full system".

## Comparative sentences with no assert (F-04 also asks for an assert to change)

Every other comparative sentence checked has a guard: in emit_derived_numbers.py lines 202–397 or in emit_rq_numbers.py lines 416–462. Unguarded or warn-only:

1. Results lines 211–215 and Discussion lines 124–127: ST063/ST065 "both gave smaller or negative gains against the strongest reported single agent" (values −2.7→−5.3 and +5.0→−2.8; true now). **No assert.**
2. Results line 177: "mainly because" ensemble tie sets (F-14).
3. Results lines 293–294: "often itself a multi-call configuration" (F-15).
4. Results line 299: "none was matched by design" (F-16).
5. Discussion line 75: "\DvTieSetsEnsembleStudies of \DvHeteroStudies such studies" (subset relation true now: all four ensemble studies are heterogeneous; no assert).
6. Discussion line 156: "less accurate than all of its single-agent baselines" (F-17).
7. Discussion line 167: "differed by about the MID" (\ArmAMedian 6.2 vs \ArmBMedian 3.9; warning only, not an assert).
8. Discussion lines 52–54: the interim update "should change mainly the size of the primary estimate". Speculative and cannot be checked; consider softening.
