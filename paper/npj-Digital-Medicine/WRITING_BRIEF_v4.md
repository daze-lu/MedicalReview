# Writing brief v4: restructure the npj draft around four research questions (2026-12-17)

Every writer reads this file in full, then `WRITING_BRIEF_v3.md` sections 1–2 (journal rules and
number rules, still in force), before editing. Project root: `/Volumes/samsung/PycharmProjects/MedicalReview`;
paths below are relative to `paper/npj-Digital-Medicine/` unless they start with a top-level folder.
The draft before this round is archived in `archive/draft_2026-12-17_pre-RQ/`.

## 0. What changes and why

The authors replaced the draft's framing (one main question plus moderators) with **four research
questions of increasing depth and equal standing**. There is no "primary question" and no "secondary
questions" in the prose; the questions go from *whether and how much* (RQ1) to *at what cost and scale*
(RQ2), *for which items* (RQ3) and *by which mechanism* (RQ4). The protocol's primary *outcome*
(ΔAcc against the matched baseline) is unchanged and is still called the primary outcome/primary analysis
in Methods and in the GRADE table, because the frozen protocol fixed it; do not rename it.

Framing agreed with the authors: the field (developers, many papers, a prior meta-analysis) tends to
assume that multi-agent systems are more accurate than single models. The review does not spend words
re-arguing that assumption; it asks **how much of the reported advantage survives a fair comparison, what
it costs, where it holds and what produces it**. Write it as a test of a common belief, without
overstatement and with citations for any claim about what the field believes (the surveys
`guo2024survey`, `tran2025survey` and the prior review `zhu2026landscape` are in refs.bib; do not claim
"industry" beliefs that no citation supports).

### The four research questions (final wording; use this English text, lightly adapted to the sentence)

- **RQ1** How large is the reported accuracy gain of multi-agent systems over a single-agent baseline,
  how much of it remains against the strongest single-agent result for the same model and benchmark, and
  how much, and why, do single-agent baselines for the same model and benchmark vary across studies?
- **RQ2** At what inference cost is the gain obtained, and in within-study comparisons that vary only the
  number of agents or calls for a fixed model and mechanism, does the marginal gain per added agent
  decline, and does the multi-agent system outperform repeated sampling of a single model
  (self-consistency) at the same call budget?
- **RQ3** Within studies that report accuracy by item difficulty, how do the accuracy gain and
  cost-effectiveness of multi-agent systems differ between hard and easy items?
- **RQ4** In within-study comparisons that change only the collaboration mechanism (for example debate,
  role division, retrieval, or heterogeneous models), how do mechanisms differ in accuracy gain and in
  inference cost?

Labels: "RQ1"–"RQ4" may be used. Introduction: state the four questions explicitly, numbered, in the
last paragraph (this overrides brief v3's "no RQ labels in the Introduction"). Results: descriptive
subheadings (below), each section's first sentence names the question it answers ("(RQ1)"). Discussion:
refer to findings by content; an RQ label in parentheses is allowed where it helps the reader map back.
Protocol hypotheses H1–H4 are named in Methods and, where a result bears on one, in Results.

### Mapping to the protocol (Methods must state this; it is also a deviation row in Supplementary Table 5)

The protocol (`design/plan.md` §1.1–1.4, `protocol/protocol_v1.0.md` item 7) has a main question and
RQ1–RQ4. The manuscript's RQ1 = protocol main question (gain against matched baseline) + protocol RQ1
(baseline dispersion δ_base) + the comparator question that the protocol addressed with sensitivity
analysis S6; manuscript RQ2 = protocol RQ2 with H1 and H4 (and the protocol's cost outcome R);
manuscript RQ3 = protocol RQ4 with H3; manuscript RQ4 = protocol RQ3. The questions were regrouped and
reordered for reporting after the results were known (2026-12-17); no question was added. Protocol
outputs not produced (Pareto fronts, ICAR ranking, recommendation matrix, CEI/RRB) stay listed as not
computed because cost data were too sparse (already in Methods; keep).

## 1. Evidence and numbers for each question

All values are macros. New macros (`\Rq...`) come from `emit_rq_numbers.py` → `numbers_rq.tex`, with the
source of each in `numbers_rq_manifest.json`; read the manifest before using a macro. Existing macro
families (`\Main*`, `\SensSix*`, `\Dv*`, …) keep their meaning (brief v3 §2). Never type a result.
Below, values are given only so you understand the finding; **write the macro, never the number**.

### RQ1 — size of the gain, dependence on the comparator, baseline variation (k = 29 primary studies)

- Primary estimate (unchanged): `\MainMedian` pp (95% CI `\MainCIlo`–`\MainCIhi`), `\MainK` studies,
  `\MainN` comparisons, sign test `\SignP`, etc. Post hoc contrasts (proposed vs re-run, without
  heterogeneous-model systems, least favorable tie member) stay, shortened.
- Against the strongest reported single agent (S6): `\SensSixMedian` (CI `\SensSixCIlo`–`\SensSixCIhi`),
  below the MID; median fell by `\DvShiftSixAbs` pp (difference of medians; the robustness criterion).
- **New (post hoc):** the within-comparison gap *strongest reported single agent − matched baseline*:
  median `\RqGapMedian` pp (IQR `\RqGapQOne`–`\RqGapQThree`; 95% CI `\RqGapCIlo`–`\RqGapCIhi`;
  `\RqGapN` comparisons, `\RqGapK` studies); `\RqGapAtLeastMID` comparisons had a gap ≥ MID;
  in `\RqGapStudiesZero` studies the matched baseline was itself the strongest; in `\RqGapStudiesMID`
  studies the median gap reached the MID. Do not confuse the median of the paired gap (`\RqGapMedian`)
  with the difference of the two medians (`\DvShiftSixAbs`); if both appear, say which is which.
- **New:** what the strongest single agent was, in the `\RqStrongDiffStudies` studies where it exceeded the
  matched baseline (a study can count in several kinds): a different prompting style (chain-of-thought,
  few-shot) `\RqStrongPrompting`; repeated sampling with majority vote `\RqStrongSampling`;
  self-refinement `\RqStrongRefine`; retrieval `\RqStrongRetrieval`; other `\RqStrongOther`.
  Message: most of the comparator effect is ordinary single-agent prompting or sampling choices.
- **New (protocol RQ1, δ_base):** single-agent baselines for the same model and benchmark across
  studies. The protocol cell (same evaluation group and model) never reached the 3 studies required;
  cells were coarsened to benchmark family × model (a deviation). `\RqBaseCells` cells were estimable
  (`\RqBaseCellStudies` studies; `\RqBaseCellsTwo` cells had ≥ 2 studies); the range of baseline accuracy
  within a cell (δ_base) was `\RqBaseRangeMin` to `\RqBaseRangeMax` pp (median `\RqBaseRangeMedian`),
  larger than the primary median gain in all estimable cells (`\RqBaseCellsAboveGain` of
  `\RqBaseCells`). Why (descriptive, from Supplementary Table 7): item sets differ (full test set vs
  subsamples of 50–500 items or topical subsets), option counts differ or are unreported, and the
  single-agent configuration differs (zero-shot, few-shot, self-consistency, with tools or retrieval).
  Message: a single-agent number from another paper cannot serve as a comparator; only within-study
  comparisons can show a gain. Do not overstate: three cells, nine studies, descriptive.
- Model scale (protocol H2): only `\RqScaleStudies` studies evaluated one system on models of different
  sizes; in `\RqScaleSmallerBetter` of them the gain was larger with the smaller model. Too few for the
  sign test (see §2). One sentence, in the RQ1 section where heterogeneity of the gain is described.
- Sensitivity analyses (Table 3) stay in the RQ1 section. Certainty (GRADE) stays in the final
  Results subsection; it rates the RQ1 primary estimate only.

### RQ2 — cost, number of agents, self-consistency

- Cost ratio R by unit (unchanged macros `\RowsR`, `\RowsRPct`, `\DvRCalls*`, `\DvRTokens*`, `\DvRUsd*`,
  `\DvCallsAbs*`); R never pooled across units.
- **New (post hoc extension of H4):** comparisons against a self-consistency baseline at any cost, same
  admission gates as the primary analysis except that the row need not carry the matched baseline:
  `\RqSCK` studies (`\RqSCInPrimary` of them primary studies), `\RqSCN` comparisons, median gain
  `\RqSCMedian` pp (95% CI `\RqSCCIlo` to `\RqSCCIhi`, includes zero); `\RqSCStudiesNeg` studies had a
  negative median. Only `\RqSCWithR` of these studies gave a cost ratio for a self-consistency row.
  At near-equal cost (R 0.8–1.25, any unit): `\RqSCNearRows` comparisons from `\RqSCNearStudies`
  studies, gains `\RqSCNearMin` to `\RqSCNearMax` pp. **This replaces `\DvNearBudgetSCRows`/
  `\DvNearBudgetSCStudies`** (those counted primary rows only and are no longer used in the text).
  Keep `\DvNearBudgetRows`/`\DvNearBudgetStudies` (all near-budget comparisons) if useful.
- **New (protocol C2.1, Type B):** within-study ablations that change only the number of agents:
  `\RqAgentStudies` studies (`\RqAgentRows` rows); more agents more accurate in `\RqAgentMoreBetter`,
  less accurate in `\RqAgentMoreWorse`; differences (more minus fewer) `\RqAgentDiffMin` to
  `\RqAgentDiffMax` pp; none reported cost (`\RqAgentWithR` = 0). Only `\RqLadderThree` study evaluated
  one system at three or more agent counts (accuracy fell as initial experts were added), so
  diminishing returns (H1) cannot be examined. One study varied the number of rounds
  (`\RqRoundStudies`): `\RqRoundDiffMin` to `\RqRoundDiffMax` pp for more rounds.
  Per-row values are in Supplementary Table 8.

### RQ3 — item difficulty

- No study reported the gain on hard and on other items of the same evaluation (`\RqDiffBothStudies`).
  `\RqDiffHardStudies` primary studies were evaluated only on hard subsets (`\RqDiffHardRows`
  comparisons; median `\RqDiffHardMedian` pp) against `\RqDiffRestMedian` pp in the `\RqDiffRestK`
  studies on other item sets — a between-study contrast that cannot separate difficulty from everything
  else that differs (say so in the same sentence). H3 and cost-effectiveness by difficulty could not be
  examined. Per the protocol (plan §9.3) RQ3 becomes a data-availability finding: per-item predictions
  were released by `\StudPredPublic` studies (existing macro), which is what difficulty strata need.
  The old sentence "Only \StudDiffStratified studies … reported accuracy by item difficulty" was
  inaccurate (they reported hard subsets only); do not reuse it.

### RQ4 — collaboration mechanisms

- Use of mechanisms (existing `\SubgMech*K` counts) moves here from Characteristics.
- **New (protocol C3.1, Type B):** within-study ablations that remove or change one mechanism:
  `\RqMechStudies` studies (`\RqMechInPrimary` primary), `\RqMechRows` rows, `\RqMechFactors` distinct
  factors; no factor was ablated in more than `\RqMechMaxK` studies (debate `\RqMechDebateK`, topology
  `\RqMechTopologyK`, verification `\RqMechVerifyK`, context sharing `\RqMechContextK`). In all
  `\RqMechPairs` study × factor contrasts the reported system was more accurate than its ablated version
  (`\RqMechPairsPos` positive, `\RqMechPairsNeg` negative; median `\RqMechPairMedian` pp). Cost was
  reported for `\RqMechWithR` rows from `\RqMechWithRStudies` studies. Interpretation, stated with care:
  author-run ablations that never show a component hurting are what one expects if ablations are
  designed or reported to justify the final design (selective reporting, D5) or if components were added
  because they helped on the test items; they do not show which mechanism is better than another, and
  none compared mechanisms at equal cost.
- Between-study subgroup medians by mechanism (`\SubgMech*Median`, Supplementary Table 3) are
  descriptive only; keep at most one sentence and the reason they cannot distinguish mechanisms.

### Summary table (new, Results; label `tab:rqsummary`)

One compact table "Evidence for each research question": rows RQ1–RQ4 (RQ1 may take two rows: gain and
comparator; baseline variation); columns: question (short), evidence used (within-study or between-study,
comparison type), studies/comparisons, main result (macros), pre-specified test status. It is the reader's
map; the prose must not repeat it line by line.

## 2. Hypothesis tests (Methods, Statistics and reproducibility; Results where relevant)

The protocol pre-specified exact sign tests of H1–H4 on within-study evidence with Holm correction. They
were not run because at most `\RqLadderThree` (H1), `\RqScaleStudies` (H2), `\RqDiffBothStudies` (H3) and
`\RqSCNearStudies` (H4) studies supplied the required contrast, and with five or fewer studies the smallest
attainable two-sided P of a sign test (2^(1−k)) exceeds 0.05. (Guarded by asserts in `emit_rq_numbers.py`;
keep the "five or fewer" wording.) The one test that was run (sign test on the 29 study medians of the
primary analysis) is unchanged. Mechanism ablations were summarized without tests (the protocol named
none for them).

## 3. Structure and labels (fixed; other writers cite these)

Results (`parts/03_results.tex`), in this order:
1. `\subsection{Study selection}` `sec:results-selection` (keep; trim).
2. `\subsection{Characteristics of the primary studies}` `sec:results-characteristics` (keep Table 1;
   move the mechanism counts to RQ4; keep baseline-type shares, which RQ1 needs).
3. `\subsection{Risk of bias}` `sec:results-rob` (keep Table 2).
4. `\subsection{Size of the gain and dependence on the comparator}` `sec:results-rq1` — primary
   estimate, post hoc contrasts, strongest single agent (S6 + gap + kinds), baseline variation across
   studies, model scale sentence, sensitivity analyses with Table 3 (`tab:sensitivity`) and Fig. 2
   (`fig:perstudy`).
5. `\subsection{Inference cost, number of agents, and self-consistency}` `sec:results-rq2`.
6. `\subsection{Item difficulty}` `sec:results-rq3`.
7. `\subsection{Collaboration mechanisms}` `sec:results-rq4`, ending with Table 4 (`tab:rqsummary`).
8. `\subsection{Reporting practice}` `sec:results-reporting` (Table 5 `tab:standard`; update the
   self-consistency row to the `\RqSC*` macros and add, if supported, a row or note on reporting
   ablations of every component including those that did not help).
9. `\subsection{Reporting bias and certainty of evidence}` `sec:results-grade` (Table 6 `tab:grade`).

Old labels `sec:results-primary`, `sec:results-s6`, `sec:results-sensitivity`, `sec:results-cost`,
`sec:results-moderators` disappear; nobody may cite them.

Methods (`parts/05_methods.tex`): keep the subsections and labels (`sec:methods-protocol`,
`-eligibility`, `-search`, `-selection`, `-extraction`, `-rob`, `-synthesis`, `-grade`, `-stats`, `-ai`).
Changes: research questions and their protocol mapping in `sec:methods-protocol`; Type B ablations and
`ablated_factor` in `sec:methods-extraction` (an ablation row compares the reported system with the same
system with one factor removed or changed; the variant's agent count is read from its arm label);
`sec:methods-synthesis` reorganized by RQ1–RQ4 with each analysis named as pre-specified or post hoc;
`sec:methods-stats` updated per §2.

Main-text tables after this round: Table 1 `tab:studies`, Table 2 `tab:robdomains`, Table 3
`tab:sensitivity`, Table 4 `tab:rqsummary`, Table 5 `tab:standard`, Table 6 `tab:grade`.
Figures: Fig. 1 `fig:prisma`, Fig. 2 `fig:perstudy`.

Supplementary Information (numbering fixed; cite by number):
Supplementary Note 1 search strategies; Supplementary Table 1 included studies; 2 primary comparison
rows; 3 descriptive subgroups; 4 risk of bias by study; 5 amendments and deviations; 6 PRISMA 2020,
PRISMA-S and SWiM checklists; **7 single-agent baselines of the same model and benchmark across studies
(RQ1; data `tables/si_rq_baselines.csv`)**; **8 within-study ablations of agent number, rounds and
mechanisms (RQ2, RQ4; data `tables/si_rq_ablations.csv`)**.

## 4. Quality criteria (the authors' list; every writer self-checks against all of them)

逻辑性 (no leaps between claims), 完整性 (definitions, methods, arguments, conclusions without gaps),
必要性 (every paragraph, table and claim must be needed, and everything mentioned must be locatable in the
submission — main text, SI or the repository; no internal file names, decision IDs or log entries that a
reader cannot find), 可读性, 可复现性 (every number traceable to code in the repository), 简洁性 (no
redundancy, repetition, over-explanation or defensive hedging), 一致性 (same term for the same thing in
background, gap, methods, results and conclusions; same notation), 连贯性 (sentences, paragraphs and
sections connect), 相关性 (everything serves the four questions), 客观性 (no overstated results, contribution
or application), 准确性 (text matches data and code), 研究有效性 (design answers the questions; state
confounding and selection), 证据充分性 (each conclusion has adequate evidence; uncertainty shown),
贡献清晰性 (separate prior work, standard practice and what this review adds), 适用边界与透明性 (assumptions,
conditions, failures, limitations, exclusions and method changes stated), 引用可靠性 (each citation supports
its sentence; keep the checked wording of cited works from the current draft), 图表有效性 (tables and figures
serve the argument; titles, units, n and legends clear; nothing misleading).
Depth: sections well ordered, each paragraph and sentence with one job, concise, mutually consistent,
detail proportional to importance, natural transitions, logical flow. Depth order of the questions should
be visible in Results and Discussion.

Terminology (use exactly): multi-agent system; single agent / single-agent baseline; matched baseline;
strongest reported single agent; self-consistency (define at first use in each of Introduction and
Methods); gain (accuracy gain, in percentage points, pp); comparison (analyzed unit) vs row (extracted
unit); study; cost ratio R; within-study ablation (not "Type B" in Results/Discussion prose; Methods may
say "Type B in the protocol"); hard subset; minimal important difference (MID).

## 5. Process for writers

- Edit only your own file(s). Keep the header comment of the file current: what changed in this round
  and which statements were checked against which source.
- Build check before you finish: from this folder,
  `python3 emit_manuscript_numbers.py >/dev/null && python3 build_npj.py` (needs every macro defined;
  report any undefined reference or LaTeX error that is yours). If another writer's file breaks the
  build, report it, do not edit it.
- Finish with a short report: what you changed, every new comparative sentence (so it can be guarded),
  any number you needed that has no macro, and anything in this brief you think is wrong.
