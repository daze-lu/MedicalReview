# Round 3: handling editor's report (20-page version, 2026-12-16)

**Verdict (5 lines)**
1. The structure meets the npj Article format: 20 pages (pdfinfo), title 14 words, abstract 144 words counted from source (each macro one word), Methods last, and the required back matter is present. There is almost no slack: page 20 is about half full and the abstract has about 4 words to spare.
2. The argument is sound and hedged honestly. The Introduction raises three problems, the Results measure the first two, and the Discussion says plainly that the third (collaboration versus extra inference) cannot yet be resolved.
3. Six points mislead or block a reader, and all must be fixed before submission. The Discussion's "4 times as many calls" comes mostly from one study whose ratios we derived ourselves. The central term "matched baseline" is never defined. A known extraction error is carried into the S6 headline. The abstract says "peer-reviewed" and "eleven databases … to December 2026", and both overstate. Decision IDs cited in Methods cannot be found anywhere in the submission. A limitation that amendment AM-12 requires is missing.
4. Concision: about 26 lines can be cut with no loss, mainly flow counts that Fig. 1 already shows, the "three checks" paragraph, S4 explained three times, and Methods facts repeated in the Discussion. That more than pays for the ~10 lines of additions proposed below.
5. Recommendation: major revision, mostly editorial; only M3 needs new data work.

Scope: criteria 3, 4, 6, 7, 8, 9, 10 and 14, plus the deep-review standard. I read all six part files in order, the two figure sources, Table 1, the PDF (`pdftotext -layout`), `supplementary.tex` (for things the main text refers to), and the protocol and amendments where the text depends on them. Line references are `file:line` in `parts/` unless stated otherwise.

---

## A. Format compliance check

| Item | Requirement | Status |
|---|---|---|
| Title | ≤15 words, no punctuation | 14 words; only punctuation is the hyphen in "multi-agent". Pass |
| Abstract | ≤150 words, no subheadings | 144 counted from source, ≈146 in the PDF. Pass, but no room to add anything |
| Introduction | no subheadings | Pass |
| Results | subheadings | Pass (9) |
| Discussion | no subheadings, no separate limitations or conclusions | Pass. The limitations sit in two paragraphs inside the Discussion, which is allowed |
| Methods | last, subheadings, all methods in the main file | Mostly passes. Two methods are mentioned but never described: the spot checks (only in the Discussion, 04:61) and how hierarchy step (1) works when cost is not reported (see S8) |
| Back matter | Data, Code, Acknowledgements (funding), Contributions, Competing interests | Present (placeholders accepted) |
| References | ≤60 | 48. Pass |
| Figure legends | ≤350 words | Fig. 1 ≈80, Fig. 2 ≈245. Pass |
| Length | ≤20 pages | Exactly 20. The draft box (−5 lines) roughly cancels the real author block, Acknowledgements and Contributions (+6–9 lines). Any addition must be paid for by a cut |

---

## B. Findings, most severe first

### M1 — must-fix — The Discussion's call ratio comes mostly from one study whose ratios we derived (criteria 10, 13, 7)
**Location:** 04:25-27; also 03:183-186 and Table 1, column R.
**Problem.** 04:26: "Where it could be computed, multi-agent systems used a median of \RCallsMedian (4.00) times as many calls as their baseline." From `tables/si_primary_comparisons.csv`, the call-metric rows are ST005 (19 rows, R = 5.00), ST057 (9 rows, 1.55), ST062 (1 row, 1.60) and ST079 (4 rows, 1.20). The 4.00 is a median over rows, and 19 of the 33 rows come from ST005, whose call ratios "were derived by us from the system architecture" (03:185). The study-level values are 1.20, 1.55, 1.60 and 5.00, with a median of 1.58. The Discussion also leaves out the token ratio (\RTokensMedian = 1.16) and the monetary ratio (\RUsdMedian = 1.28) that Results report. Those are the ratios that would weaken its point that the system "is allowed several attempts". Quoting the single largest figure, without saying it is row-weighted and mostly derived, is selective.
**Fix.** Report study-level ranges for each unit (new macros from `emit_manuscript_numbers.py`), flag derived values in Table 1, and in 04:25-27 write:
> "Where a cost ratio could be computed, multi-agent systems used 1.20 to 5.00 times as many calls as their baseline (4 studies, one with ratios derived by us from its architecture); token and monetary ratios, from six other studies, ranged from 0.94 to 12.27. These data are too few to say whether the gain is bought with additional inference."

In 03:183-186, give per-unit ranges of study medians alongside the row medians, or instead of them.

### M2 — must-fix — "matched baseline" is never defined, and the primary comparator goes by four names (criteria 4, 7, 8)
**Location:** abstract 01:19 ("baselines chosen without regard to accuracy"); 02:42 ("chosen by a pre-specified rule that ignores accuracy"); 03:46, 03:55, 03:101, 03:121 and 04:17 ("matched baseline"); Fig. 2 legend ("protocol-matched single-agent baseline"); 03:103 ("the baseline chosen by the pre-specified rule").
**Problem.** "Matched baseline" is the paper's key term, but Methods never uses it. Methods says only "one baseline chosen by a hierarchy that does not use accuracy" (05:122). "Match level" (05:129-130), which means same backbone and items, is a different idea. Because npj puts Methods last, a reader meets "The matched baseline was zero-shot direct prompting in 55%…" (03:46) without knowing either that the baseline was selected by a rule or that it was matched.
**Fix.** Choose one name (recommended: **matched baseline**) and define it once, at first use in Results. Replace the first sentence of 03:103 with:
> "Each multi-agent arm was compared with one single-agent baseline from the same study, run on the same backbone and items and selected by a pre-specified hierarchy that does not use accuracy (the matched baseline; Methods). Against it, the median gain over the \MainN comparisons was …"

Add "(the matched baseline)" after "hierarchy that does not use accuracy" in 05:122. Change "protocol-matched single-agent baseline" in the Fig. 2 legend to "matched baseline". Cost: +2 lines, paid for by C1.

### M3 — must-fix — A known extraction error is carried into the S6 headline, with a defensive paragraph, a legend element and a table footnote to explain it (criteria 6, 10, 11)
**Location:** 03:120-133; Table 1 footnote b (03:61); Fig. 2 legend (per_study_fig.tex:41-44) and the legend entry "S6 point from an inconsistently recorded comparator".
**Problem.** In ST008 the most accurate single agent is recorded as 89.7 for every benchmark, including MMLU college biology, where the matched baseline is 95.2–98.5. In ST041 it is 62.1 throughout. Both are plainly copied values, and the text calls them "an extraction inconsistency" (03:130). This error is why S6 is "higher in \SSixHigherStudies (2)" studies (03:122), and the S6 median moves from +2.00 to +1.49 without these studies. Two further problems:
- ST063 (MedAgentBoard) has an empty `acc_strongest`, and 03:124 says it "reported no most accurate single agent". MedAgentBoard's whole design compares frameworks with the best single-LLM configuration (02:26, 04:32), so the statement is implausible. If its strongest single agent is the matched CoT baseline (87.3), the study should enter S6 as "equal", not be dropped.
- 03:128-129 says that in 3 studies the recorded most accurate single agent was less accurate than the matched baseline. By definition that is impossible, so all 3 are errors, not 2.

A submitted paper should not report a sensitivity analysis of its own unfixed extraction error.
**Fix.** Re-extract `acc_strongest` for ST008, ST041, the third study and ST063, and regenerate. Then cut 03:124-133 to one sentence: "Dropping the \SensSixDropStudies studies without a most accurate single agent did not change the S6 median, and on the comparisons common to both analyses the primary median was \MainCommonMedian pp." Delete Table 1 footnote b, the hollow-diamond series and its legend sentences. Saves about 8 lines plus about 40 words of legend. Either give 03:132-133 ("13 of the 26 studies … a single study-level value") a consequence ("which, if anything, favours the comparator") or cut it, because as written it leaves the reader without a conclusion.

### M4 — must-fix — "28 peer-reviewed studies" while 3 have no confirmed venue and Table 1 cites arXiv for them (criteria 7, 10)
**Location:** abstract 01:19; Discussion 04:9; 03:50; Table 1 rows ST115 [18], ST079 [33] and ST129 [39], whose references read "arXiv (2026)", "arXiv (2025)" and "arXiv (2023)".
**Problem.** The primary analysis admits only peer-reviewed studies (05:149), yet the report of record printed for three of them is a preprint. A reviewer will see this in Table 1 within a minute.
**Fix.** Before submission, confirm the venues and cite the published versions, or move these studies to S8. Until then, write "\MainK studies (\StudPubUnverified awaiting venue confirmation)" in 04:9, and in the abstract write "\MainK studies" without "peer-reviewed".

### M5 — must-fix (unless the supplementary arm is extracted before submission) — The abstract describes a wider and later search than the one analysed (criteria 10, 15)
**Location:** 01:16-17 ("We searched eleven databases and the citations of benchmark papers (2022 to December 2026)"); compare 03:20-22 (the 15 supplementary-arm inclusions "had not been extracted and do not enter the analyses below").
**Problem.** Every number in the abstract comes from the seven-database search of 25 September 2026.
**Fix.** Use this replacement abstract (146 words counted from source, ≤150 in the PDF). It also absorbs M4, S2 and part of S3:
> Multi-agent systems of large language models (LLMs) are often reported to outperform single models on medical examination questions, but authors choose the comparator and often omit inference cost. We searched seven databases and benchmark citations (2022 to September 2026) for studies comparing an LLM multi-agent system with a single-agent baseline on text-based medical examination questions; AI agents screened and extracted in duplicate. \MainK\ peer-reviewed studies contributed \MainN\ comparisons. Against baselines selected by a pre-specified rule that ignores accuracy, the median gain was \MainMedian\ percentage points (95\% CI \MainCIlo\ to \MainCIhi). Against the most accurate single agent each study reported, it was \SensSixMedian\ points (\SensSixCIlo\ to \SensSixCIhi), a fall larger than the pre-specified minimal important difference (\MID\ points). Cost ratios were available for \StudR\ studies, in three incompatible units. Certainty was \gradelevel. Reported gains depend on the comparator, and the evidence cannot separate collaboration from additional inference.

(Drop "peer-reviewed" if M4 is not resolved. Once the supplementary arm is extracted, restore "eleven databases … December 2026".)

### M6 — must-fix — Items the main text refers to cannot be found in the submission (criterion 3)
**Location:** 05:94 (D-016), 05:101 (D-041), 05:110 (D-017), 05:124 (D-021); amendment IDs A-005, A-011, A-012, AM-11.
**Problem.** D-017 and D-021 appear nowhere in `supplementary.tex`. D-016 and D-041 appear once each, inside free text in Supplementary Table 1. Amendment IDs use two schemes (A-001…A-012 and AM-07…AM-12), and A-008 is missing. A reader counting "All 17 amendments" (05:23) against Supplementary Table 1 will be confused.
**Fix.** Remove the decision IDs from the main text; the sentences stand without them (e.g. "under a written rule fixing what a row is, applied to all studies"). Alternatively, add a "Decision" column to Supplementary Table 1 that lists D-016, D-017, D-021 and D-041. Add one line to the Supplementary Table 1 legend: "A- numbers are protocol amendments and AM- numbers analysis amendments; A-008 was withdrawn before use" (if true; check `protocol/amendments.csv`).

### M7 — must-fix — A limitation the project's own amendment requires is missing (criteria 10, 15)
**Location:** Discussion 04:45-56. Source: `protocol/amendments.csv` AM-12, which states that the evidence excluded by the tier rule "is not a random batch". It includes ST038 (GuidelineGuard), among the lowest-risk studies (D1, D5 and D6 all low), in which the multi-agent arms lost to matched single agents by 8.3 to 13.3 pp. AM-12 says this must be written into the limitations.
**Problem.** The Discussion reports that the peer-review restriction may inflate the estimate (04:52-56) but says nothing about the tier rule. The two restrictions belong together.
**Fix.** Replace the fourth limitation (04:52-56) with:
> "Fourth, two admission rules remove evidence that is not a random subset. Preprint-only studies reported smaller gains (\GradePubPreprintMedian versus \GradePubPublishedMedian pp; \PreprintSSixK studies), and admitting them lowered the median to \SensEightMedian pp (S8). The tier rule excluded in-house and secondary benchmarks, including at least one study at low risk of bias in which the multi-agent system lost to its single-agent baselines, although admitting all such evidence changed the median by only \SensNineShift pp (S9)."

Net +1 line.

---

### S1 — should-fix — The Introduction promises one thing the Results cannot test and leaves out two things they deliver; the contribution is implied rather than stated (criteria 9, 14, 8)
**Location:** 02:30-32 (third feature), 02:34-38 (prior review), 02:40-46 (aims).
**Problem.** The third feature (no equal-budget control) sets up the paper's final message, but no aim addresses it. The Results answer it with S2 being empty (03:144-146) and H4 not run (03:192). The reporting-practice audit (Results 2.8), which supports the Discussion's minimum standard, is not motivated at all. The prior-review paragraph lists what that review did not do but never says what this review adds.
**Fix.** End of 02:38: add
> "To our knowledge, no review has fixed the comparator before seeing results, tested how far the gain depends on that choice, or reported cost alongside accuracy."

In 02:45-46, change aim 3 to:
> "The third was to describe the inference cost of the gain and how often studies reported the equal-budget controls and run-to-run variation needed to attribute it to collaboration."

Pay for this with S1b.

**S1b.** Cut 02:25-28 ("Two controlled benchmark studies illustrate how much this matters. MedAgentBoard … whereas MedicalAgentsBench …"). The sentence says the studies "illustrate how much this matters", but it then reports opposite conclusions without explaining how the baseline choice reconciles them. The Discussion (04:31-37) makes the same point with data. Keep the citations: end 02:25 with "… several sampling rounds and an aggregation step \citep{st063,st065}." Saves about 3 lines.

### S2 — should-fix — "Seldom reported" contradicts the paper's own data (criteria 7, 10)
**Location:** 01:16 and 02:29 ("inference cost is seldom reported"); 03:199 (\StudCostAny = 12 of 28 primary studies reported some cost information).
**Fix.** Change the wording to "often not reported" (02:29) and "often omit inference cost" (abstract, as in M5).

### S3 — should-fix — The strongest within-study evidence for the main message is buried (criteria 8, 13)
**Location:** 03:109-110: "The choice among equally eligible baselines alone moved the gain of the same multi-agent arm by a median of \TieRangeMedian (7.35) pp across the \TieSets tie sets." This range is larger than the primary median itself (4.70), and the Discussion never mentions it.
**Fix.** Rewrite Discussion paragraph 1 (04:9-15):
> "Across \MainK studies, LLM multi-agent systems were more accurate on medical examination questions than single-agent baselines selected without regard to accuracy, by a median of \MainMedian percentage points. How large the gain is depends on the comparator. Against the most accurate single agent each study reported, it fell to \SensSixMedian points, with an interval that includes zero and a negative median in \SensSixNegStudies of \SensSixK studies. Even choosing among baselines that the selection rule could not separate moved the gain of the same multi-agent arm by a median of \TieRangeMedian points. At \gradelevel certainty, the published evidence neither establishes nor excludes an advantage over the strongest single agent a study reports."

Same length as now. In 03:109 add the gloss "(baselines that the selection hierarchy could not separate)".

### S4 — should-fix — The MedAgentBoard sentence and the prior-review sentence do not say what they mean (criteria 1, 10)
**Location:** 04:31 ("The two controlled benchmark studies in the primary set show the same dependence within single studies"), 04:39-42.
**Problem.** MedAgentBoard has no S6 value in our data (Table 1: "–"), so it cannot "show the same dependence" (see also M3). In 04:40-42 ("The difference lies in the comparator: taking each study's own comparison, as that review did, yields a gain, whereas a comparator chosen by a fixed rule and then the strongest reported comparator show how much of that gain depends on the choice"), our own fixed-rule analysis also "yields a gain", so the contrast does not work.
**Fix.**
> "The two controlled benchmark studies in the primary set illustrate the point. MedAgentBoard, which concluded that multi-agent frameworks do not consistently surpass the best single-LLM configuration \citep{st063}, gave a median of \StudyMedagentboardMedian pp even against the matched baseline; MedicalAgentsBench, which concluded that agent frameworks add accuracy even to strong models \citep{st065}, gave \StudyMedicalagentsbenchMedian pp against the matched baseline but \StudyMedicalagentsbenchSSixMedian pp against the most accurate single agent it reported. Our primary estimate agrees in direction with the prior systematic review, which pooled 30 MedQA comparisons from eight studies (odds ratio 2.22, 95\% CI 1.31 to 3.74) \citep{zhu2026landscape}. That review took each study's own comparison as given; our analysis shows that the size of the gain depends on that choice. How far its eight studies overlap with ours could not be established, because its study list was not available."

Saves about 1 line.

### S5 — should-fix — Two units ("rows" and "comparisons") and two summary statistics are used without saying which is which (criteria 4, 7)
**Location:** 03:40-42 (249 rows → 195 comparisons); rows are used again in 03:48, 03:80, 03:147, 03:181 and Table 4, comparisons elsewhere. The headline is the median over comparisons (01:20, 03:104), robustness is judged on the median of study-level medians (03:118, 03:139, 05:178), and 03:142-143 switches between them in the middle of a paragraph ("moved it by at most 0.13 pp. Admitting preprint-only studies (S8) lowered the median over comparisons from +4.70 to +4.00").
**Fix.** In 03:40 define "comparison rows (before tie sets were reduced)", and use "rows" only for statements about extraction coverage. In Methods 05:158-161 add one sentence:
> "The median over comparisons is the headline estimate; robustness was judged on the median of study-level medians, which gives each study equal weight."

In 03:142-143, report S8 on the same metric: "Admitting preprint-only studies (S8) moved it by \SensEightShift pp."

### S6 — should-fix — The S8 and publication-bias contrast rests on 4 studies, but the reader sees 67 preprint-only studies (criteria 1, 10, 7)
**Location:** 03:31 ("preprint only (\GatePreprint = 67)"), 03:205-206 ("+0.15 pp; 4 studies"), Table 3 S8 (k 32 = 28 + 4), 04:52-54.
**Problem.** No sentence explains why only 4 of the 67 preprint-only studies enter S8 (presumably because only reconciled studies are analysed: 05:112-113, \Reconciled = 56 of 134). One of the two publication-bias downgrades rests on this 4-study median, and the Discussion quotes it without the denominator.
**Fix.** At 03:206 add: "S8 could admit only the \PreprintSSixK preprint-only studies already reconciled; the others have not been reconciled." Include "\PreprintSSixK studies" in the Discussion (as in M7).

### S7 — should-fix — "Arm" means three different things (criterion 7)
**Location:** "main arm" / "supplementary arm" (search; 03:12-22, 04:66, 05:66, Fig. 1); "multi-agent arm" (comparison; 03:41, 05:52, 05:122); "extraction agents" (ArmA/ArmB in the macros, 04:63).
**Fix.** Call the searches "main search" and "supplementary search" throughout the text and Fig. 1, and keep "arm" for the multi-agent arm of a comparison.

### S8 — should-fix — Methods gaps (npj requires all methods in the main file) (criteria 2, 3)
- **Spot checks.** 04:61 says "the planned spot checks of excluded records had not been judged", but Methods never describes them. The protocol (§11b) plans the arbiter spot-checking about 10% of decisions at each stage. Add to 05:95-97: "The protocol's spot check of about 10% of decisions at each stage by the investigator had not been completed." Then in the Discussion keep only "and the planned spot checks were incomplete".
- **Hierarchy step (1) when cost is missing.** 05:123 says "(1) the baseline whose cost is closest to that of the multi-agent arm". Cost was available for only 10 of 28 studies, and 55% of matched baselines were zero-shot direct, which suggests step 1 rarely applied. Write: "(1) where costs were reported or derivable, the baseline whose cost is closest to that of the multi-agent arm".
- **MID.** "The pre-specified MID of 2.0 pp" (05:161) has no rationale; the protocol gives none either. Reviewers will ask. Add a half-sentence if a rationale exists. If not, write "an interpretive threshold fixed in the protocol without empirical anchoring".
- **"Every study was reconciled".** 04:64-65 ("which is why every study was reconciled against its source text before analysis") contradicts 05:112-113 (56 of 134 reconciled). Write "every primary study".

### S9 — should-fix — Wording and arithmetic in the certainty and risk-of-bias sections (criteria 4, 11)
- 03:212-213: "The imprecision criterion was met because the bootstrap interval excluded zero" reads as though the criterion was triggered. Replace with: "No downgrade was made for imprecision because the bootstrap interval excluded zero; that interval does not, however, reflect the uncertainty from the choice of comparator (S6)."
- Table 4, Indirectness: "evidence-map comparisons >25%; observed 12%". The primary analysis excludes evidence-map groups (05:50-52), so the share in the primary analysis is 0. State the denominator (e.g. "12% of all extracted comparisons") or drop the clause.
- 03:75-76: 79 + 52 + 2 = 133, not \StudiesTotal = 134 (the `RobAll*` macros sum to 133). Add "and 1 was not yet assessed", or correct the count.
- 03:78-79: change "were rated high in 18 and 18 studies" to "were each rated high in 18 studies".
- Table 4: "Very Low" in the table, "very low" in the text. Use one form.

### S10 — should-fix — The Discussion repeats Results numbers and Methods facts (criteria 6, 8)
**Location:** 04:46-50 re-quotes 33%, 9 of 28 and 2 seeds (from 03:48-49 and 03:199-201). 04:58-72 restates the reviewer-model change (05:96-97), the pilot and retrospective registration (05:20-22), A-012 timing (05:24-25) and non-retrieval (05:100-102).
**Fix.** Use these replacements for 04:45-72. They keep every limitation, save about 6 lines, and absorb M7 and S8:
> "The evidence has four limitations. First, examination accuracy is a surrogate, and no included study showed that it transfers to clinical tasks. Second, evaluation conditions were poorly reported (Results), so within-study sampling error could not be propagated and our intervals reflect variation between comparisons and studies only. Third, results are tied to the model versions available when each study was run, and benchmark contamination, which several open-weight models show on public medical benchmarks \citep{st065}, was rarely checked. Fourth, [M7 text]."
>
> "The review process has its own limitations. Pairs of AI agents built on similar models did all screening, extraction and risk-of-bias assessment, so their agreement measures consistency rather than validity. Disagreements were settled under written rules by an AI execution agent acting on the investigator's authorisation, not by the investigator item by item, and the planned spot checks were incomplete. Before reconciliation, the two extraction agents' estimates differed by about the MID (\ArmAMedian versus \ArmBMedian pp), which is why every primary study was reconciled against its source. The protocol was frozen after a pilot whose results had been seen, registration is retrospective, the reviewer model was changed for the last four full-text batches without registration, and amendment A-012 was adopted after provisional results were known. In addition, \FlowNotRetrieved reports, including Chinese-language sources, were not retrieved, and SinoMed, DBLP and Google Scholar could not be searched."

Drop the final sentence about H1–H4 (04:71-72). It is already stated in 03:192-193 and 05:170, and in the draft box.

### S11 — should-fix — Logic in the closing paragraph (criterion 1)
**Location:** 04:77-79: "Only 2 of the 28 primary studies released per-item predictions, which is why questions about item difficulty could not be answered." Results gives a different reason: only \StudDiffStratified studies reported accuracy by difficulty (03:193-195).
**Fix.**
> "Per-item predictions, released by only \StudPredPublic of the \MainK primary studies, would have allowed gains to be stratified by item difficulty, which only \StudDiffStratified studies reported."

### S12 — should-fix — The same thing is said three to six times (criterion 6)
- The S4 filter bug appears in 03:146-148, Table 3 footnote a and 05:179-181. Keep the footnote and the Methods sentence, and in Results write only "With a corrected filter (Methods), S4 removed … and gave …". Saves 1 line.
- A-012 appears six times (03:26, 04:55, 04:68, 05:24, 05:34, Fig. 1). In 05:30-35 merge criterion (6) with the next sentence: "(6) were peer-reviewed reports of original experiments (amendment A-012; where a preprint had a peer-reviewed version, that version was the report of record)." Delete the second A-012 clause in 05:24-25, because Supplementary Table 1 already says that outcome data had been seen.
- 05:82: "Two AI reviewer agents (R-A and R-B)". The labels are never used again, and "R" is the cost ratio. Delete them.

### S13 — should-fix — Study selection (2.1) repeats Fig. 1, and its second paragraph uses terms that are defined only in Methods (criteria 4, 6)
**Location:** 03:12-22, 03:28-34.
**Fix (C1, saves about 5 lines).** Replace 03:12-22 with:
> "Fig.~\ref{fig:prisma} shows the flow of records. Of \FlowSought reports sought in the main search, \FlowNotRetrieved could not be retrieved, \FlowDecided of the \FlowAssessed assessed had a settled decision and \FlowPendingDecisions awaited one. In total, \FlowIncludedReports reports of \FlowIncludedStudies studies were included; most exclusions were not LLM multi-agent systems (X1, \FlowExclXOne) or not examination multiple-choice tasks (X2, \FlowExclXTwo). The supplementary search added \BacklogIncludedReports included reports, not yet extracted, which do not enter the analyses."

In 03:30 gloss "no primary-tier benchmark (MedQA, MedMCQA or the medical subsets of MMLU)". "Attribution flag" (03:32) also needs a gloss or a pointer to Methods: "(for example, retrieval available only to the multi-agent arm; Methods)".

### S14 — should-fix — Who did the work: "we", "the investigator", "the author", "the authors" (criteria 7, 10)
**Location:** 05:59 ("we searched"), 05:93 and 04:60 ("the investigator"), 05:199 ("the author is responsible"), 06:29 ("The investigator is an author of one included study"), 06:32 ("The authors declare").
**Problem.** In Competing interests in particular, "The investigator" reads as a third party. npj expects author initials.
**Fix.** In 06:29, write "[Initials] is an author of one included study…". Elsewhere use "we" for actions and "the senior author ([initials])" for arbitration, and make "the author"/"the authors" match the final byline.

### S15 — should-fix — Characteristics (2.2) picks two subgroup counts arbitrarily and mislabels one (criteria 9, 11)
**Location:** 03:44-46: "Systems built on closed-source models accounted for 132 comparisons, and systems with three or four agents for 75." SB6 is "closed-source or undisclosed" (Table 1 caption), and nothing explains why these two cells were chosen.
**Fix.** "Most comparisons used closed-source or undisclosed models (\SubgScaleSixN of \MainN); the distribution by scale band and agent number is in Supplementary Table 4."

### S16 — should-fix — Fig. 2 legend disagrees with the text, and sentences start with numerals (criteria 7, 4)
- Fig. 2 legend: "less accurate than the matched baseline in **most** comparisons"; 03:128-129: "in **some** comparisons". This becomes moot if M3 is fixed.
- Sentences begin with a numeral at 03:15 ("113 could not…"), 03:18 ("136 reports…"), 03:41 ("74 rows…"), 03:105 ("74% of…"), 03:117 ("51% of…"), 04:69 ("113 main-arm…"), the Fig. 2 legend ("8 studies…", "2 studies…") and the abstract ("28 peer-reviewed…"). Nature style avoids this. Lead with a word ("In total, …", "Of these, …", "Of the comparisons, \MainPctAtMID\% reached …").
- Fig. 1 legend: "The main search and the supplementary search with the OpenAlex run were screened in two arms with the same rules" → "The main and supplementary searches were screened separately under the same rules".

### S17 — should-fix — Smaller definition-before-use gaps (criterion 4)
See the audit in section C. The main ones: define "pp" in running text at its first use (03:104: "percentage points (pp)"); define "evidence map" properly at 05:51: "in-house question sets without validity evidence, which were tabulated descriptively as an evidence map". Use "benchmark" in Results and Tables and "evaluation group" only in Methods, with one linking clause at 05:47: "evaluation groups (referred to as benchmarks in Results)".

---

### O1 — optional — Title
The current title is compliant, but it announces the topic rather than the finding. Two alternatives that keep PRISMA item 1 and use ≤15 words with no colon:
- "Comparator choice and the accuracy gains of multi-agent large language models on medical examinations: a systematic review". This has a colon, so use it only if the colon is allowed.
- "Systematic review of comparator dependence in multi-agent large language model gains on medical examinations" (14 words).

### O2 — optional — Precision
Two decimals ("+4.70", "+2.00", "7.35 pp") are spurious for medians of percentage-point differences when the MID is 2.0. Consider having the generator round to one decimal for the main text.

### O3 — optional — Label collisions
A1–A5 (agent bins) vs A-012 (amendments); D1–D6 (risk-of-bias domains) vs D-016 (decisions); SB6 (scale band) vs S6 (sensitivity analysis). Removing the decision IDs (M6) settles the second. Renaming the agent bins "N1–N5" would settle the first.

### O4 — optional — Over-defensive sentences that can go
- 05:162-164: "The median describes this set of comparisons and weights studies by their number of comparisons; it is not an estimate of the effect of any particular system." Keep the first clause and drop the second (S5 makes the weighting explicit).
- 05:192-193: "GRADE has not been validated for benchmark comparisons, and we use it as a structured record of concerns." Keep; it is necessary.
- 02:12-14: "Examination accuracy is a surrogate: it does not show that a system helps clinicians or patients. It is, however, the evidence most often offered for a new system, so how such gains are measured matters." → "Examination accuracy is only a surrogate for clinical benefit, but it is the evidence most often offered for a new system, so how its gains are measured matters." Saves 1 line.
- 02:14: "A growing share of these systems are multi-agent systems" is an uncited trend claim. → "Many recent systems are multi-agent systems".

---

## C. Definition-before-use audit (reading order: abstract → Results → Discussion → Methods)

| Term | First use | Defined where | Status |
|---|---|---|---|
| MID | abstract (spelled out), 03:106 (abbreviated) | 03:106, inline | OK; no rationale given (S8) |
| pp | Table 1 caption; running text 03:104 | Table 1 caption, 05:116 | Define in running text (S17) |
| matched baseline | 03:46 | never | **M2** |
| S6 | Table 1 caption, 03:115 | inline both times | OK |
| S8 | 03:27 | partly inline | OK |
| S1–S9 | 03:139-148 | Table 3 and 05:172-178 | OK |
| tie set | 03:41 | inline ("equally eligible baselines") | Needs "that the selection hierarchy could not separate" (S3) |
| primary-tier | 03:30 | 05:49 | Gloss in Results (S13) |
| secondary-tier, evidence map | 03:142, Table 3, Table 4 | 05:50-51 (a parenthesis) | S17 |
| evaluation group | 05:47 only | 05:47 | Results says "benchmark" (S17) |
| comparison row vs comparison | 03:40 | not distinguished | S5 |
| attribution flag, admission criterion, paired comparison | 03:29-33 | 05:149-153 (partly) | S13 |
| H1–H4 | 03:192 | 05:166-168 | OK (Methods last is the format) |
| main arm / supplementary arm | 03:12 | 05:66 | S7 |
| X1, X2 | 03:19-20 | inline | OK |
| SB1–SB6, A1–A5 | Table 1 | Table 1 caption | OK |
| D1–D6 | 03:78 | Table 2 caption | OK |
| R | Table 1 caption, 03:181 | inline, 05:117 | OK |
| AI execution agent | 05:93 | inline | OK |
| spot checks | 04:61 | never | S8 |
| D-016 / D-017 / D-021 / D-041 | Methods | not in submission (D-017, D-021) | **M6** |

---

## D. Paragraph-by-paragraph audit (what each paragraph is for, and whether it earns its place)

| § / para | What it does | Assessment | Action |
|---|---|---|---|
| Intro 1 | Field, surrogate status, what a multi-agent system is | Good. The surrogate sentence pair is wordy | O4 |
| Intro 2 | Three problems with current comparisons | Good. The benchmark-study sentences jump in logic and are repeated in the Discussion | S1b |
| Intro 3 | Prior review | Says what is missing but not what this review adds | S1 |
| Intro 4 | Aims | Aim 3 does not mention separability, which the paper's closing message depends on | S1 |
| Res 2.1 p1 | Flow | Repeats Fig. 1 | S13 (−5 lines) |
| Res 2.1 p2 | Who entered the primary analysis | Needed, but the terms are undefined | S13 |
| Res 2.2 | Characteristics | Arbitrary subgroup counts | S15 |
| Res 2.3 | Risk of bias | Arithmetic and wording | S9 |
| Res 2.4 | Primary result | Comparator undefined; tie-set finding buried | M2, S3 |
| Res 2.5 p1 | S6 | Strong paragraph | – |
| Res 2.5 p2 | "Three checks" | Defends an extraction error | M3 (−6 lines) |
| Res 2.6 | Other sensitivity analyses | Metric switch; S4 told three times | S5, S12 |
| Res 2.7 | Cost, moderators | Row medians only | M1 |
| Res 2.8 | Reporting practice and bias | Preprint denominator not explained | S6 |
| Res 2.9 | GRADE | "Criterion was met" | S9 |
| Disc 1 | Main finding | Good; add tie-set evidence | S3 |
| Disc 2 | Why neither estimate measures collaboration | The paper's best paragraph; the cost sentence is selective | M1 |
| Disc 3 | Benchmark studies and prior review | Overclaims; muddled contrast | S4 |
| Disc 4 | Limitations of the evidence | Repeats Results; missing the tier-rule limitation | M7, S10 |
| Disc 5 | Limitations of the process | Repeats Methods; "every study" is wrong | S10, S8 |
| Disc 6 | Recommendations | Good and well matched to the evidence; one logic slip | S11 |
| Methods | – | Complete except spot checks and the hierarchy when cost is missing; A-012 repeated | S8, S12 |

Proportion: Results ≈3,200 words with tables, Discussion ≈925, Methods ≈2,200. The balance suits a review whose contribution is methodological. Do not lengthen the Discussion beyond the net-neutral changes above.

Transitions: generally good, and each Results subsection opens on its subject. The weakest joins are Intro 2 → 3 (no bridge from "three features" to "one review has addressed part of this"; S1 fixes it with the contribution sentence) and Disc 2 → 3 ("The two controlled benchmark studies … show the same dependence", which is false for MedAgentBoard; S4).

Objectivity: hedging is generally well judged ("neither establishes nor excludes", "may therefore inflate", GRADE caveat), and I found no inflated claim of clinical relevance. The over-statements are specific and fixable: M1, M4, M5, S2 and S4. The closing sentence (04:79-81) is appropriately firm.

---

## E. Page ledger (all figures approximate, in lines of the PDF)

| Change | Lines |
|---|---|
| C1/S13: compress 2.1 para 1 | −5 |
| M3: delete the "three checks" paragraph after re-extraction | −6 |
| M3: Fig. 2 legend trim | −3 |
| S1b: cut the benchmark sentences from the Intro | −3 |
| S10: condense Discussion paras 4–5, drop the H1–H4 sentence | −6 |
| S12: S4 once, A-012 merged, R-A/R-B dropped | −3 |
| O4: surrogate sentence | −1 |
| **Cuts** | **≈ −27** |
| M2: orienting definition at 2.4 | +2 |
| M1: cost ranges in the Discussion | +1 |
| M7: tier-rule limitation | +1 |
| S1: contribution sentence and aim 3 | +2 |
| S5: summary-statistic sentence | +1 |
| S6: S8 denominator | +1 |
| S8: spot checks, hierarchy clause, MID | +2 |
| **Additions** | **≈ +10** |
| Submission: remove the draft box (−5); add the author block, Acknowledgements and Contributions (+6–9) | ≈ +3 |
| **Net** | **≈ −14 lines (about a third of a page of slack)** |

---

## F. Already sound (do not change)
- Discussion paragraph 2 (why neither estimate isolates collaboration; winner's curse on the S6 comparator; best-of-several selection of the multi-agent configuration): clear, balanced and well placed.
- The S2-empty and H4-not-run disclosures in 03:144-146 and 03:189-193: honest and brief.
- Disclosure of AI-agent screening and arbitration (05:91-97, 04:58-62), required by decision D-016: adequate in substance, and S10 condenses it without loss.
- The Table 3 robustness column and Table 4 threshold/observed layout: efficient and self-explanatory.
- The recommendations paragraph (04:74-77): specific, actionable and tied to what was missing.
