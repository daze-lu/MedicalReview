# Round 1 — methods_stats (systematic-review methodology, PRISMA 2020 / SWiM / GRADE)

## 1. Overall verdict

The synthesis is careful and mostly coded the way the text says: a study-clustered percentile bootstrap, tie sets collapsed to their median, S6 applied as a value transform, the three-part robustness rule, and GRADE thresholds that can be traced to `grade_framework_v1.md`. Deviations are disclosed more fully than in most reviews. Four problems remain.

- **The review is still at an interim stage, but the Abstract and Impact Statement read as if it were complete.**
- **Two headline statements are contradicted by the coded data:** the call-budget claim and the H4 claim.
- **The matched baseline for heterogeneous ensembles is never defined.** In practice it is the median member, and this drives the tie-set statistic.
- **The S6 correction (D-042) is disclosed, but not in proportion to its effect.** Its direction and size are not given.

Several protocol deviations are also missing from Table S1. None of these problems overturns the main message: the gain depends on the comparator, and certainty is very low. They do affect accuracy, calibration and reproducibility.

## 2. Findings

**1. Critical. The review is incomplete, and the front matter does not say so.** Locations: `00_abstract.tex:14–22`, Impact Statement (`00_abstract.tex:27`), `05_discussion.tex:70–74`, Fig. 1.
- *Problem.*
  - 110 of the 658 assessed main-search reports are "awaiting decision".
  - 15 reports included from the supplementary search (8 peer-reviewed) have not been extracted.
  - 17 preprint-only studies have candidate peer-reviewed versions that have not been checked (`\PreprintPubCandidatesMain`=17). Any of them that is confirmed enters the primary analysis.
  - D-042 is still marked "待研究者（ARB）确认" (awaiting confirmation by the review lead) in `decision-log.md:51`.
  - Taken together, the number of studies that could still enter the analysis is comparable to the 28 analysed.
- *Evidence.* I compared `S3_merged.csv` with `S3_final.csv`. Of the 110 pending reports, 107 were agreed by both reviewers (9 agreed includes, all published; 98 excludes, 40 of them with conflicting reason codes) and only 3 are true disagreements. So "reviewed, not yet settled (n=110)" in Fig. 1 overstates what is unresolved and hides 9 agreed includes. The Impact Statement says "every published comparison we could find". The Discussion says "some preprint-only studies".
- *Fix.*
  - Preferably, settle and extract these studies before submission.
  - Otherwise, add one sentence to the Abstract and quantify the backlog in Limitations: 9 agreed and 3 disputed main-search includes not extracted, 8 peer-reviewed supplementary includes, 17 unverified peer-reviewed versions.
  - Split the Fig. 1 dashed box into "agreed, not yet merged (107: 9 include)" and "disputed (3)".
  - Replace "every published comparison we could find" with "the published comparisons analysed to date".

**2. Major. "No comparison held the call budget equal" and "H4 could not be made from the coded data" are not accurate.** Locations: `00_abstract.tex:19`, `06_conclusion.tex:8`, `05_discussion.tex:23–25`, Table V row 2, `04_results.tex:127–130`.
- *Evidence.*
  - All 249 primary rows are coded `match_level=core3`, so "strict" was never coded for any row.
  - 18 primary rows from 8 studies have R between 0.8 and 1.25.
  - ST079 compares four multi-agent arms with CoT self-consistency at call ratios 0.8, 1.2, 1.2 and 1.8 (ΔAcc +2.50, +2.44, −5.22, +3.89; `cost_metric_used=calls`, reported).
  - ST121 has a self-consistency comparison at a token ratio of 1.16, and ST090 has self-refine comparisons at cost ratios of 0.90–0.98.
- *Fix.* Reword to: "no comparison was coded as strictly budget-matched; the extraction did not code budget equality". Then report the near-equal-cost comparisons against self-consistency or self-refine descriptively, as partial evidence for H4. The Conclusion's "none of the comparisons controls the call budget" should be removed.

**3. Major. The matched baseline for heterogeneous ensembles is undefined, and the tie-set statistic is misread.** Locations: `03_methods.tex:140–147`, `04_results.tex:99–101`, `05_discussion.tex:14–15`.
- *Evidence.*
  - I recomputed the tie sets from the reconciled data. 15 of the 20 tie sets consist of the individual member models of a heterogeneous ensemble: ST008 (7 sets: o1, QwQ, R1), ST002 (4 sets: six 7–8B models), ST005 (3), ST130 (1, MedGemma-4B to 27B).
  - The other 5 sets are retriever variants (ST097, 3) and router variants (ST056, 2).
  - The ranges of 48.0 and 39.8 pp come from members of very different strength. The tie sets come from only 6 studies, and ST002 plus ST008 supply 11 of the 20.
- *Problem.*
  - "Same backbone" is undefined for an ensemble. The primary comparison is in effect "ensemble versus its median member", which credits the system with gains from simply combining different models.
  - The 7.35 pp figure is presented as comparator arbitrariness. In fact it mostly measures how much the member models differ.
- *Fix.*
  - Methods: "For heterogeneous ensembles the tied candidates were the member models, so the matched baseline was the median member; S6 used the strongest member."
  - Results: "In 15 of the 20 tie sets (6 studies in all) the tied baselines were ensemble members; the range was…". Report the range per study rather than per tie set.

**4. Major. Proposed and comparator multi-agent arms are pooled, and this is not reported.** Locations: `03_methods.tex:121–131, 179–187`, Results IV-B.
- *Evidence.* 123 of the 249 primary rows are `arm_class=mas_comparator_run`, from 17 studies. This is my own recomputation with `summarise()`:

  | Arm class | Median (pp) | 95% CI | Studies (k) | Study-level median |
  |---|---|---|---|---|
  | Proposed | +6.0 | 4.3 to 8.7 | 21 | — |
  | Comparator-run | +3.5 | 0.9 to 5.1 | 17 | +2.44 |

- *Problem.* The estimand is undefined: should it include competitor systems that authors re-ran, possibly with less tuning? The difference between the two classes is also direct evidence about how authors' own systems fare against competitors' (allegiance and tuning).
- *Fix.* State in Methods that every multi-agent arm, proposed or re-run, enters the primary analysis. Report the split as a post hoc descriptive subgroup, labelled as post hoc. In the Discussion, note that "best of several tried" applies mainly to the proposed arms.

**5. Major. The S6 correction is disclosed without its size or direction.** Locations: `03_methods.tex:149–155`, Table S1 (D-042 row), Abstract.
- *Evidence.*
  - Before D-042, S6 had k=26, n=180, median +2.00 (−1.00 to 4.50), a study-level median of +2.49 and a shift of −2.39. This comes from `git show HEAD:analysis/outputs/analysis_provisional.json`.
  - After D-042 the median is +1.41 (−0.76 to 2.99), with a shift of −2.95.
  - The robustness verdict is the same before and after. But the Abstract's "below the pre-specified minimal important difference" depends on the correction: before it, the point estimate equalled the MID.
- *Fix.*
  - In Table S1, give the values before and after the correction and say that the verdict did not change.
  - State that D-042 is awaiting the review lead's confirmation.
  - In the Abstract, lead with the robustness failure: "the study-level median fell by 2.95 pp, more than the MID".

**6. Major. S8, and the peer-reviewed versus preprint gap, rest on 4 of the 27–30 eligible preprint-only studies.** Locations: Table III S8 row, `04_results.tex:185–187`, Table IV (publication bias), `05_discussion.tex:53–55`.
- *Evidence.*
  - `\PreprintSSixK`=4. A further `\TaiSEightUnrecLo`–`\TaiSEightUnrecHi` (23–26) preprint-only studies are unreconciled.
  - The study-level medians of the 4 included preprint studies are −10.4, −2.4, +0.7 and +6.55, so the comparison-level figure of +0.15 is driven by ST089.
  - Table III reports "Robust: yes" for S8.
- *Fix.*
  - Mark S8 (and S9: 4 of 9–10 eligible studies) as "partial; robustness not assessable".
  - Optionally, give the unreconciled estimates from the two extraction agents as a bound.
  - In Section IV-I, state that the overall rating would still be very low without the publication-bias domain: risk of bias, inconsistency and indirectness alone already reach the floor.

**7. Major. Some conclusions overreach very-low-certainty evidence.**

| Location | Problem | Suggested change |
|---|---|---|
| `06_conclusion.tex:6` | "Published comparisons show…" | "In published comparisons… were more accurate (very low certainty)" |
| `00_abstract.tex:19–20` | "depend on the comparator as much as on collaboration" implies the collaboration effect was measured; the review says it cannot be | "depend substantially on the comparator" |
| Impact Statement | "extra cost and energy": energy was not measured | Remove "energy" |
| Impact Statement | "1.20 to 5.00 times": the 5.00 was derived by the review team | Note that the 5.00 is derived, from one study |
| `05_discussion.tex:15–16` | Applies "very low certainty" to the S6 statement, but GRADE was applied only to the matched-baseline estimate (Table IV title) | Say which estimate was graded |

**8. Major. Some protocol deviations are missing from Table S1.** These items are in the protocol or plan but are absent from Table S1:
- (a) The protocol (§11) requires recalibration when extraction disagreement exceeds 10%. Observed disagreement was 45.9%. It is unclear whether the reconciliation counts as recalibration; state which.
- (b) Authors were not contacted for missing data, although protocol §11 provides a 21-day window. D-041 covers only full-text retrieval.
- (c) Subgroup interaction tests were due where k≥5 (protocol §15c), and the mechanism subgroups have k of 13–24. Table S1 lists only H1–H4 as not run.
- (d) The cost outcome was not graded, although protocol §17 and the GRADE framework require a separate rating for cost.
- (e) Plan §9.4 says the robustness rule applies to the "pooled ΔAcc" without specifying the quantity; the paper chose the median of study-level medians. The verdicts are identical with the comparison-level median (S6 shift −3.29; S5 −1.11), so say so.
- (f) The order of cost metrics differs: protocol §13 makes calls primary, but the manuscript (`03_methods.tex:136`) and plan §3.6 put US$ first.
- Table S1 is also not in chronological order: the tie-set row dated 2026-10-02 comes last.

**9. Major. Reproducibility materials are incomplete for an AI-conducted review.** Location: `07_endmatter.tex:6–11`.
- *Problem.* The list of deposited materials omits:
  - the agent instructions and prompts (screening instructions v2, extraction brief, reconciliation brief);
  - the risk-of-bias instrument v3.x with its definitions of a low rating;
  - the 16 adjudication rules;
  - the written rule defining a comparison row.
  These are the methods. The software used (Python version, standard library) is also not named (PRISMA item 13d).
- *Fix.* Add these materials to the availability list, with a pointer to each from Methods III-D to III-F.

**10. Minor. Preprint-only studies are counted as included even though criterion 7 makes them ineligible.** Locations: Fig. 1, `04_results.tex:11–12, 65`. X11 = 0 and 134 studies are "included", although 67 of them fail criterion 7. The caption discloses this, but the Methods (`03_methods.tex:51–54`) say such reports are excluded as X11. Show them as "included in review, excluded from synthesis (criterion 7)", or code them X11.

**11. Minor. The GRADE wording needs tightening.** Location: `04_results.tex:191–195`.
- Justify "no imprecision downgrade" against the MID as well as zero: both intervals lie entirely above 2.0 pp (3.00–6.30 for the comparison-level median, 2.49–6.58 for the study-level median).
- Add that the interval excludes within-study and run-to-run error (as `05_discussion.tex:49–50` already says), so imprecision is understated.
- "Downgraded by 5 levels" from moderate is not GRADE usage. Write "concerns in four domains (five levels); very low".
- Starting at moderate because comparisons are "unblinded and unregistered" double-counts concerns that the risk-of-bias domain already covers. Acknowledge this.

**12. Minor. The selection hierarchy has a tension with the Introduction.** Location: `03_methods.tex:142–144`. Level 2 of the hierarchy is the authors' own designated baseline (42 primary rows). This reimports the author choice that the Introduction (`01_introduction.tex:17–18`) criticises. Acknowledge it in one clause.

**13. Minor. Pooling across evaluation groups needs a clarifying sentence.** Location: `03_methods.tex:57–58`. "Groups with different sampling were never merged" sits uneasily with a primary median that pools all evaluation groups. Clarify that groups were kept separate in definition and tabulation, while the median spans them. Consider adding per-benchmark medians to Table S4.

**14. Minor. S2 is marked inconsistently in Table III.** Under criterion 3 of the pre-specified rule, S2 (all comparisons lost) is not robust, yet its Robust cell shows "--". S5 is shown as "no". Mark S2 "not assessable (empty)".

**15. Minor. Some PRISMA-S details are missing or contradicted.**
- The Embase platform (Embase.com versus Ovid) is not named.
- The Embase header in Note S1 reads "Year syntax pending live validation", so the date limit actually applied is undocumented.
- The Cochrane search was "run without a date limit", which contradicts `03_methods.tex:82`.

**16. Minor. The Abstract misses two PRISMA 2020 for Abstracts items.** It gives no risk-of-bias method or result (17 of 28 primary studies at high risk) and no registration statement (a placeholder is acceptable).

## 3. Checked and found correct

- **Bootstrap.** 4,000 resamples of studies, percentile interval. Seed 20260923 is present in the `protocol-v1.0`-tagged `main_analysis.py`, so "fixed at the protocol freeze" is verified. The comment in `estimators.py` saying "registered in the protocol" is wrong; Table S1 is right.
- **Robustness rule.** The three criteria in `estimators.robustness()` match plan §9.4. All S1–S9 values in Table III match `analysis_provisional.json`.
- **Pre-specification and pre-freeze code.** The MID of 2.0 pp is in protocol §13. The peer-review filter was already in the code at the freeze.
- **Tie sets and S6.** 249 − 74 + 20 = 195; the tie-range median of 7.35 reproduces. S6 is never below the matched baseline (21 studies lower + 7 equal = 28).
- **GRADE thresholds.** Table IV matches the framework (its third publication-bias criterion is omitted but is capped). The inconsistency inputs (4/28 studies negative; IQR 7.81) and the imprecision width (3.30) are correct.
- **Meta-analysis threshold.** The statement that no evaluation group met the threshold matches protocol §15a (`VarEgsEligible`=0).
- **Accuracy sources.** Values were taken from tables (245) or appendices (4); none were digitised from figures.
- **Screening counts.** Calibration and the κ values are consistent. Of 24 full-text disagreements, 21 are settled and 3 pending, consistent with `S3_merged.csv`.
- **Table S6.** Every PRISMA 2020 item points to the correct section letter, table or figure.
- **Cost counts.** Cost ratios available for 10 studies (4 calls + 2 tokens + 4 US$); 6 studies with token or monetary ratios.
