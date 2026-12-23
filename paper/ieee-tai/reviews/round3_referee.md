# Round 3: skeptical referee (statistics and ML evaluation), 2026-12-16

## 1. Overall verdict

I recomputed every new round-2 quantity independently from `extraction/v2/reconciled` through `lib.dataset`, `lib.selection` and `lib.estimators`. Every value reproduces.

The problems are in what some sentences say about those values, in one mislabelled count, and in the S7 safeguard. Several sentences do not describe what was computed:
- the standard-error yardstick in V-A;
- "same studies";
- "conceal";
- "would bring them into the primary analysis".

The S7 safeguard is weaker than the build assertion implies. Published information narrows the overlap study to 4 candidates, not 12.

None of this changes the main conclusions. The winner's-curse conclusion survives, and can be stated more firmly, once the right quantity is used. The paper is 12 of 15 pages, so there is room for the two additions proposed below.

Scratch scripts: /private/tmp/claude-501/s/974219759817/scratchpad/r3ref/ (recheck.py, recheck2.py, wc.py, s7.py, calls.py, cand.py, costgrp.py).

## 2. Findings

**1. Major: the S7 anonymity set is 4 studies, not 12.**
Location: Table III (review version); 03_methods.tex:189–191; build_tai.py S7 assertion.
- **Route.**
  1. Table S3 lists every primary row with its Tie column. From it a reader can recompute each leave-one-out comparison-level median and study-level median.
  2. 12 studies give the printed S7 pair (+4.90, +5.00). This is the set the build assertion protects.
  3. The Methods sentence "could not be rated low on D1, D5 or D6", combined with Table S5, removes every candidate rated low on any of those domains. Only 9 of the 29 primary studies survive that filter alone. Together with the S7 pair, 4 remain, and the overlap study is among them, so the Methods sentence is true.
  4. A further, softer signal: the 4 candidates are not cited uniformly in the running text. A reader looking for a self-citation pattern could weigh that.
- **Fix (choose one).**
  - (a) In the review version, drop or generalize the D1/D5/D6 clause (move it to the final version). The set returns to 12.
  - (b) Print the S7 row as verdict only, and keep the grouped "at most 0.20" sentence. That gives 8 candidates with the clause and 26 without.
- **Also.** Extend the assertion to apply every published constraint jointly: median, study median, k, and the RoB filter. Require a floor such as at least 5 candidates.

**2. Major: the count of preprint-only studies with a possible peer-reviewed version is mislabelled and overclaims.**
Location: 05_discussion.tex:76–77.
- **Text.** It reads "\PreprintPubCandidatesMain (17) preprint-only studies … would bring them into the primary analysis".
- **Evidence.** The 17 are *records* with an OpenAlex hit in `preprint_published_check.csv`:
  - 4 belong to studies already in the primary analysis;
  - 2 matched only arXiv DOIs;
  - 1 is a reconciled study that fails the tier gate, so verifying it would not admit it.
  - That leaves 11 candidate studies. Only the 2 reconciled ones (the same 2 as \TaiPreprintContrastCand) pass every other gate. The other 8 are unreconciled.
- **Fix.** "…and 11 further preprint-only studies have a possible peer-reviewed version; if verified, these would pass the peer-review criterion, and the 2 already reconciled meet all other criteria." Add new macros for these counts.

**3. Major: the winner's-curse yardstick is the wrong quantity, although the conclusion holds.**
Location: 05_discussion.tex:27–30.
- **What the code computes.** `\TaiSEDiffMedian` is √(2p(1−p)/n) at the baseline accuracy. That is the SE of the difference between two *independent* accuracies, taken as a median over 105 *rows* (18 studies; median n 500, p 0.76).
- **Why it is the wrong yardstick.** The upward bias of a best-of-m comparator is about E[max of m standard normals] × SE of *one* accuracy × √(1−ρ):
  - SE of one accuracy is √(p(1−p)/n) = 1.9 pp;
  - ρ is the correlation of results on the same items, which is positive for prompting variants of one model.
  - With equal true accuracies and independence, the bias is 1.1, 1.6, 2.3 and 3.0 pp for m = 2, 3, 5 and 10. With ρ = 0.5 it is 30% smaller.
  - Where the S6 comparator differs from the matched baseline (131 of 201 comparisons), the median per-comparison drop is 5.0 pp.
- **Conclusion.** Selection noise can explain part but not all of the drop, and the stated direction is correct: it favors the comparator. The sentence, however, cites a quantity that does not govern the bias. It also calls rows "comparisons", against the definition in III-E.
- **Fix.** "One accuracy estimate on the median stated number of items (\TaiNItemsMedian) has a standard error of about \TaiSESingleMedian pp. If the strongest single agent were the best of three to five results with equal true accuracy and independent errors, it would exceed its true accuracy by about 1.6 to 2.3 pp, and by less for results on the same items. Where it differed from the matched baseline, the median drop was \TaiSSixDropNonzero pp. Selection on noise could therefore account for part, but probably not all, of the \TaiShiftSixAbs pp fall." Add new macros for these values, and correct the build_tai.py comment "in the S6 comparisons" (the code uses all primary rows).

**4. Major (round-2 D2 not fixed): competitors were not re-run by "the same studies" or "the same authors".**
Location: 04_results.tex:108 ("competing systems the same studies re-ran"); 05_discussion.tex:24 ("re-run by the same authors").
- **Evidence.** 8 of the 18 competitor studies report no proposed system, and 11 of the 21 proposed-system studies have no competitor.
- **Fix.**
  - Results: "than competing systems re-run by study authors (… 18 studies)".
  - Results, after the paired interval: "within the \TaiArmPairK studies that had both, the median within-study difference was … (positive in 9)". The bootstrap rests on 10 study values.
  - Discussion: "re-run by study authors". Add "differences between the two sets of studies" as a fourth explanation of the overall gap.

**5. Minor: "conceal" pairs two different sets of studies.**
Location: 05_discussion.tex:36–38; Impact Statement.
- **Evidence.**
  - The call-ratio studies (1.20–1.60) made 4.8–9.3 calls per question.
  - The range endpoints 2.9 and 11.9 come from two studies whose ratios are in US$. In one of them the multi-agent arm was *cheaper* in US$ (ratio < 1).
- **Fix.** "Ratios near 1 do not mean the systems were cheap: where reported, the multi-agent arms made \TaiCallsAbsStudyMin to \TaiCallsAbsStudyMax calls per question (study medians), and, where costs were reported, the selection rule matched them to multi-call baselines." In the Impact Statement, add "(study medians)".

**6. Minor: an unsupported post hoc claim.**
Location: 05_discussion.tex:38–39.
- **Text.** "Studies that reported cost were judged against stronger baselines".
- **Evidence.** The data support it, but nothing in the text shows it. The median of (strongest − matched baseline accuracy) is 0.00 pp in the 10 cost-reporting studies and 3.56 pp in the other 19 (rows). The primary gain is nonetheless *higher* in the cost-reporting studies (5.34 vs 4.35 pp, rows).
- **Fix.** Either report these numbers as macros, labelled post hoc, or soften to "were more often matched to multi-call baselines".

**7. Minor: the abstract's self-consistency count reads as exhaustive.**
Location: 00_abstract.tex:16.
- **Text.** "only \TaiNearBudgetSCStudies studies compared … with self-consistency at a similar cost".
- **Evidence.** The count covers matched-baseline rows with a reported ratio inside a post hoc 0.8–1.25 window. Two further primary studies had a self-consistency matched baseline: one at a call ratio of 1.55, one with no cost reported.
- **Fix.** "only 2 studies reported a comparison with self-consistency at a similar cost".

**8. Minor: the heterogeneous-system contrasts are under-interpreted.**
Location: 04_results.tex:114–118; 05_discussion.tex:21–23.
- **Problem.**
  - The reductions are 0.80 pp (tie minimum) and 0.36 pp (without heterogeneous systems), both below the MID, but the Discussion says only "lower".
  - The median-member mechanism applies to 4 of the 9 heterogeneous studies, the ones with ensemble tie sets.
  - 9 rows coded `m_hetero = unclear` are retained in the "without" analysis.
- **Fix.** "…against the best member the median was \TaiTieMinMedian pp, and without such systems \TaiNoHeteroMedian pp; both are within the MID of the primary estimate." Write "where member models formed a tie set". Mention the unclear rows in the Methods.

**9. Minor: the robustness description needs tightening.**
Location: Table III note; 03_methods.tex:227–230.
- **Evidence.** `estimators.robustness()` applies the MID and direction criteria to study-level medians, and the retention criterion to comparison counts. The macros match `analysis_provisional.json` (S1, S3, S4, S7, S8, S9 yes; S5, S6 no).
- **Fix.**
  - In the Table III note, "at either level" should read "at both levels".
  - In the Methods, add "(retention judged on comparisons)".
- **Statements with no build assertion yet.**
  - "Apart from S6, no sensitivity analysis moved … by the MID" (S5 at 1.55 and S8 at 0.80 are unchecked);
  - TieMin < Main;
  - Proposed > Competitor;
  - Preprint < Published.

**10. Minor: rows versus comparisons, and D-042 versus D-043.**
- 03_methods.tex:32: "27% of the comparisons" is 70 of 255 *rows*. Change it to "rows".
- Table S1 note: "Effect of D-042 on S6" compares values before and after both D-042 and D-043. Write "Effect of D-042 and D-043".

**11. Minor: underclaim.**
Location: Discussion V-A.
- **Problem.** The S6 interval upper bound (+2.67) lies below the primary point estimate (+4.80). That is informative and is not stated.
- **Fix.** "…neither establishes nor excludes an advantage of about the MID, but excludes one as large as the primary estimate."

**Pages.** Nothing needs cutting. With 3 pages free I would add two things:
- a compact table of the post hoc contrasts, giving k, n, median and CI for each of: proposed, competitor, within-study difference, without heterogeneous systems, and tie minimum (the tie minimum currently has no CI or k);
- the two-sentence winner's-curse calculation from finding 3.

## 3. Checked and correct

- **\TaiArmPair\*.** 10 studies; median +1.90; CI +0.35 (0.355) to +5.00; 9 of 10 positive. No tie set mixes arm classes. Proposed and competitor comparisons number 88 and 113.
- **\TaiNoHetero\*.** 152 comparisons, 24 studies, +4.44 (+2.20, +6.00). \TaiHetero\*: 91 rows from 9 studies, 5 of which drop out entirely.
- **\TaiTieMinMedian.** +4.00 over 201 comparisons, and the same value if only the 15 ensemble sets are reduced. Every tie set has a constant MAS accuracy, so the minimum gain does correspond to the best baseline.
- **\TaiSEDiffMedian.** 2.748, from 105 rows in 18 studies.
- **\TaiCallsAbs\*.** 5 studies, study medians 2.945 to 11.9. Every value is source "reported", and the derived study is excluded.
- **\TaiNearBudget\*.** 18 rows, none tied, so they equal comparisons: 7 studies; 3 in calls, 8 in tokens, 7 in US$. Self-consistency: 4 rows from 2 studies.
- **\TaiPreprintContrast\*.** 3 studies, 2 of which are candidates.
- **\TaiSSixPreMainK.** 28. At a26bcb8: main 4.70, S6 +2.00 (k 26), robust False, so "same robustness verdict" holds.
- **Robustness verdicts.** Comparison-level and study-level verdicts agree for all analyses. No direction flips.
- **S7 values.** Before any RoB filter, the median and study median of S7 correspond to 12 leave-one-out studies. The overlap study lies inside the 4-study set from finding 1.
- **Built PDF.** It hides S7 n and CI. PDF dates are UTC, the Author field is empty, and no registration identifier or link is printed.
- **Direction of the winner's-curse argument.** Correct: noise favors the comparator, and selecting the best multi-agent configuration inflates both estimates.
