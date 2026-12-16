# Round 2 — copyedit_coherence (IEEE Transactions copy editor / writing coach)

Read: `sections/00`–`07`, `figures/prisma_flow.tex`, `figures/per_study_fig.tex`, `tables/tab_studies.tex`, `main.pdf` (11 pp, `pdftotext -layout`), `round1_response.md`. Abstract 242/250 words, Impact Statement 135 words (recounted).

## 1. Verdict

The draft is well arranged and mostly precise. Section order follows TAI's template. RQ1–RQ3 are carried through the Results headings and the Discussion, and the round-1 restructuring (RQs in the Introduction, II-D removed, "review lead", "strongest reported single agent") has been carried out. Three problems remain for an AI readership. The paper's two key terms, *matched baseline* and *strongest reported single agent*, are used in Results headings but are never introduced where the RQs are posed, and the later sections use about ten paraphrases of them. The *row* vs *comparison* and *benchmark* vs *evaluation group* distinctions are used before they are defined, or are defined in circles. IEEE house style is not yet applied: British spelling, no serial comma, supplementary tables out of citation order, and systematic-review acronyms left unexpanded. None of these is critical. All of them can be fixed with wording changes, and the replacements below fit the abstract's word budget.

## 2. Findings

**1. Major: the comparator terms are not anchored and drift.** *Loc.* 01_introduction.tex:28–31; 00_abstract:14, 29; 05_discussion:17; 06_conclusion:7–8; 03_methods:133. *Problem.* "Matched baseline" first appears in III-E, and "strongest reported single agent" first appears in III-E as well, yet the Results headings IV-D and IV-E depend on both. Variants found: "basic single-model setup" (Impact Statement and Conclusion), "strongest single agent a study reports" (V-A), "strongest single agent the same studies report" (VI), "strongest-comparator test" (VI), "S6 comparator" (III-E, III-G), and "most accurate single agent … reported on/for" (the abstract says *on*, while RQ2 and V-A say *for*). Separately, III-E:133 says "competing multi-agent systems that a study re-ran **as comparators**". Everywhere else "comparator" means the single-agent baseline. *Fix.*
- RQ1: "How much more accurate are multi-agent systems than a single-agent baseline from the same study, chosen by a pre-specified rule that does not use accuracy (the *matched baseline*), and how certain is that estimate?"
- RQ2: "How far does the gain depend on the comparator, judged against the most accurate single-agent result each study reported for the same model and benchmark (the *strongest reported single agent*)?"
- Abstract:14: change "reported on" to "reported for".
- Conclusion:7–8: "…more accurately than a matched single-agent baseline, but most of that advantage disappears against the strongest reported single agent, and few comparisons were made at a similar inference cost."
- V-A:17: change to "…an advantage over the strongest reported single agent."
- VI:15: change "strongest-comparator test" to "comparison with the strongest reported single agent".
- III-E:133: change "re-ran as comparators" to "re-ran for comparison".

Keep "basic single-model setup" only in the lay Impact Statement.

**2. Major: "evaluation group" is defined in a circle, and "benchmark" is overloaded.** *Loc.* 03_methods:62–69; 04_results:124–125; 05_discussion:42–43. *Evidence.* "evaluation groups (referred to as benchmarks below), each defined by benchmark…". The next sentence still says "Primary-tier groups". Results and Discussion also call MedAgentBoard and MedicalAgentsBench "benchmark studies". *Fix.* Rewrite III-B:62–65 as: "Results on one benchmark were kept apart when they differed in version, split or sampling method (full benchmark, seeded subsample, topical or difficulty subset, or unstated), although the summary statistics pool comparisons across them. Primary-tier benchmarks were…; secondary-tier benchmarks (for example…) and in-house question sets without validity evidence (*evidence-map sets*)…". Then use "evidence-map sets" in S9, Table III and Table V. In IV-E and V-B, write "benchmarking studies", which matches II-C's "studies that compared several systems under common conditions".

**3. Major: *row* and *comparison* are used before the distinction is defined.** *Loc.* 03_methods:31–32, 70, 131–138, 202; 04_results:32–34. *Problem.* III-A says "27% of primary comparison rows" before rows, the primary analysis or tie sets exist. The reader learns only in IV-B that 255 rows become 201 comparisons. *Fix.*
- III-A:31: change to "…for only \RowsRPct\% of the comparisons in the primary analysis…".
- At the end of the III-E tie-set paragraph, add: "Counts of *rows* below refer to extracted comparisons before tie sets were reduced; counts of *comparisons* refer to the analysed units after reduction."
- III-E:135: change "in 45.9% of cases" to "for 45.9% of rows".

**4. Major: IEEE house style.** *Loc.* Global.
- (a) British spelling: organised (03:32, 62), normalised (100), authorisation (03:121; 05:72), summarised (149), judgement (03:57, 185), specialisation (02:23), favours (02:39; 05:25), emphasised and equalising (05:45–46), anonymised (07:11–12), summarises (04:200). Fix: use US spelling throughout. This also removes the clash between "judgement" and "Acknowledgment" (07:22).
- (b) No serial comma, e.g. "screened, extracted and assessed", "MedQA, MedMCQA and…". The IEEE Editorial Style Manual uses the serial comma. Add it globally.
- (c) A sentence starts with a numeral (04_results:185; PDF p. 7, "18 comparisons from 7 studies"). Change to "In all, \TaiNearBudgetRows\ comparisons from…".

**5. Major: supplementary items are not numbered in order of first citation.** *Evidence.* First citations run S6 (03:19), S1, S2, Note S1, **S5** (04:33), **S4** (04:38), **S3** (04:72). *Fix.* Renumber the tables in citation order: S3 becomes all primary comparisons, S4 descriptive subgroups, S5 risk of bias. Keep the PRISMA checklist last, as is conventional, and cite it in III-A as "(checklist in the Supplementary Material)". Then update 07_endmatter and `build_supplementary_tai.py`.

**6. Major: abbreviations and jargon for an AI audience.** *Loc.* 03_methods:19–21, 96, 144, 178, 205, 243; 04_results:255; 03:120.
- `Acc_MAS`: MAS is never defined. Either add "where MAS denotes the multi-agent system", or use subscripts `multi` and `single`.
- The interval goes by three names: "95% percentile interval" (03:205), "95% CI" (Results) and "bootstrap interval" (IV-J). Fix 03:205 to "with a 95% bootstrap percentile confidence interval (CI)" and use "CI" thereafter.
- Table V uses "interquartile range" and "IQR" in the same cell. Write "IQR" in the cell and define it in the note.
- Expand at first use, once each:
  - "Preferred Reporting Items for Systematic reviews and Meta-Analyses (PRISMA) 2020"
  - "the Synthesis Without Meta-analysis (SWiM) guideline"
  - "a Peer Review of Electronic Search Strategies (PRESS) check"
  - "the Grading of Recommendations, Assessment, Development and Evaluation (GRADE) approach"
  - "the Cochrane risk-of-bias tools for randomized trials (RoB 2) and non-randomized studies (ROBINS-I)"
  - "OSF (Open Science Framework) Registries"
- "review lead" (03:120) is never glossed, so readers cannot tell whether any human decided anything. Write "the review lead (a human author)".
- "condition" (03:70, 132) is undefined. Write "condition (prompting and shot setting)".

**7. Major: the RQ1 echo is incomplete, and the contribution does not reach the Conclusion.** *Loc.* 04_results:236; 06_conclusion. *Problem.* RQ1 asks "how certain is that estimate?", but IV-J has no RQ tag. The Introduction names the minimum evaluation standard as the contribution, yet Section VI never mentions it. *Fix.* Retitle IV-J "Certainty of Evidence (RQ1)". Add to VI after the first paragraph: "The minimum evaluation standard in Table IV states what reports must contain for these components to be separated."

**8. Major: repeated content.** *Loc.* 01:20–22; 02:56–60; 05:38–49. *Problem.* zhu2026landscape is described three times as taking "each study's own comparison as given". The st129 and wunderlich/choi results are stated in II-B/II-C and again in V-B. *Fix.*
- Delete 02:59 "It took each study's own comparison as given and"; start instead with "It did not rate…", and change "these gaps" to "the gaps stated in Section I".
- V-B:39–41: "…eight studies [13]. Our analysis shows that the size of the gain depends on the comparator, which that review took as reported."
- V-B:45–49: "Like the debate evaluation in our primary analysis [25] and the matched-budget comparisons outside medicine [21], [22] (Section II-B), our data leave open whether interaction adds anything beyond voting."

**9. Minor: Methods and Results disagree on S2.** *Loc.* 03_methods:173 vs 04_results:141–143. III-E lists "'strict' if prompting and call budget were also equal" as an extracted item. IV-F says extraction did not record it. *Fix.* Append to 03:174: "(the strict level was not coded in practice; Section IV-F)".

**10. Minor: overlong and nested sentences.**
- 03_methods:213–219: about 60 words come before the verb. Replace with: "The protocol pre-specified subgroups by model scale, number of agents, mechanism and item difficulty; interaction tests where at least five studies contributed; and sign tests of four hypotheses on within-study evidence with Holm correction: H1, …; H2, …; H3, …; H4, …."
- 02_background:56–58: "which it abbreviates as MedQA" reads as the benchmark. Replace with: "One preprint systematic review [13] pooled 30 comparisons from eight studies of medical question answering (a task it abbreviates "MedQA", not the benchmark) as odds ratios and concluded…".
- 04_results:181–185: "For LLM calls per question (\StudRCalls\ studies), study-level median ratios were \TaiRCallsRepStudyMin\ to \TaiRCallsRepStudyMax\ where reported and \TaiRDerivedStudyMedian\ in the one study whose ratios we derived; for tokens (\StudRTokens\ studies), \TaiRTokensStudyMin\ to \TaiRTokensStudyMax; for monetary cost (\StudRUsd\ studies), \TaiRUsdStudyMin\ to \TaiRUsdStudyMax."
- 04_results:107–111: "In the \TieSets\ tie sets, the gain of one multi-agent arm differed across the tied baselines by a median of \TieRangeMedian\pp; \TaiTieSetsEnsemble\ of these sets (\TaiTieSetsEnsembleStudies\ studies) held the single-agent results of a system's member models, so the range mainly reflects differences between those models."
- 05_discussion:19–34: this paragraph does two jobs. Split it before "The comparison that would isolate collaboration…" so that the first half covers comparator bias and the second covers budget and cost (RQ3).

**11. Minor: signed shifts read awkwardly.** *Loc.* 04_results:139, 141; 05_discussion:64. "moved it by −0.80 pp" and "changed the median by only −0.20 pp". *Fix.* Write "lowered it by \TaiShiftEightAbs\pp", "lowered it by \TaiShiftFiveAbs\pp" and "lowered the median by only \TaiShiftNineAbs\pp". Keep the build assertion on the sign.

**12. Minor: Introduction wording.**
- 01:13: "Many recent systems are multi-agent systems" becomes "Many recent proposals are multi-agent systems".
- 01:16: "introduces an orchestration" becomes "introduces a new arrangement of agents".
- 01:17–19: "Two features… The baseline… And a multi-agent system…" becomes "First, the baseline… Second, a multi-agent system…".
- 01:24: "conducted under a frozen protocol and PRISMA 2020" becomes "conducted under a frozen protocol and reported according to PRISMA 2020".
- 03:41: "as defined in Section II" becomes "Section II-A".

**13. Minor: abstract and Impact Statement.**
- Abstract:9: "seven databases and benchmark citations" becomes "seven databases and works citing nine benchmark papers" (+3 words).
- Abstract:10: "extracted" becomes "extracted data" (+1).
- Abstract:21–22: "of a supplementary search" becomes "of 15 reports from a supplementary search" (use \BacklogIncludedReports; +3). The total of about 249 words is still within the limit.
- Impact:30: "Teams also use more computation, up to…" overstates, because the token and cost ratio minimum is 0.94 (\TaiROtherStudyMin). Write "Teams usually use more computation, up to…".

**14. Minor: Table IV cells.** *Loc.* 04_results:217–229.
- The "Current practice" entry for item 1, "S6 below the MID", is a result, not a practice. Write "Matched baseline was the strongest in \SSixEqualStudies\ of \MainK; S6 gain below the MID".
- "D3 high in 19" becomes "Undated in \RobPrimDThreeHigh\ (D3 high)".
- "Code 14; predictions 2" becomes "Code: \StudCodeUrl; per-item predictions: \StudPredPublic".

**15. Minor: odd details.**
- 03:55 cites "(code X11)", but the list on 03:48–50 ends at X9 and X10 was removed. Delete "(code X11)" from the main text; the supplement keeps it.
- 03:186 "Two AI assessors" becomes "Two AI assessment agents", matching III-I.
- 03:238 uses "Reporting bias", while Table V uses "Publication bias". Add "(the publication-bias domain of GRADE)" in III-H.
- III-B:70–71: "The unit of analysis… Reports of the same work formed one study" does not belong in a paragraph about benchmark tiers. Move it to the start of III-E.

## 3. Checked and correct

- Section and subsection titles are in IEEE title case.
- Fig./Table/Section references use the "Fig. 1", "Table III" and "Section IV-E" forms.
- Main-text Tables I–V and Figs. 1–2 are numbered in order of first citation.
- En dashes are correct in ranges (20–23 September, S1–S6, RQ1–RQ3, H1–H4, SB bands).
- "pp" is defined at first body use (III-E) and set with a thin space.
- Table notes define every symbol in Tables I–III and V (apart from IQR, finding 6).
- Every acronym in the Table I, II and III notes resolves.
- RQ tags appear on IV-D, IV-E, IV-G and IV-I, and the Discussion echoes RQ1–RQ3.
- The Introduction's section roadmap matches the PDF.
- Round-1 items verified as fixed: II-D removed; II-C retitled; "investigator" replaced by "review lead"; Methods cites Section IV-J for the GRADE thresholds; the "interim report" wording appears in the abstract, V-C and VI; Fig. 2 caption labels read correctly.
- The abstract (242 words) and Impact Statement (135) are within limits; the PDF is 11 of 15 pages.
