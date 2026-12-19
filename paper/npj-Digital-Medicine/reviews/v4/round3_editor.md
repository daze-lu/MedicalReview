# Round 3, handling editor (fresh read), 2026-12-18

Read first as a reader: `pdftotext -layout main.pdf -` (Abstract to Declarations). Line numbers below are from `parts/*.tex`.

**Verdict: ready for the authors' own review once four structural fixes are made (E-01 to E-04).** The paper is organized around RQ1 to RQ4. The Introduction asks the four questions in order, Results answers them under matching subheadings, Table 4 maps them, and the Discussion opens with a four-part summary and then takes the questions in turn. The contribution is stated objectively and separated from the prior review and from benchmarking studies. What still blurs the depth order: (1) the RQ1 section buries its central finding (the comparator) behind sensitivity details; (2) Results carries interpretation that the Discussion then repeats almost word for word; (3) one Discussion paragraph merges RQ3 and RQ4; (4) the abstract misnames the unit of the RQ4 count. Main text is about 11,000 words (Intro 1,300; Results prose about 3,500 plus tables; Discussion about 1,950; Methods 4,780), so the should-fix trims below matter for the journal's request for concision.

## Must fix

**E-01 (depth; logic). The RQ1 section does not follow its own question order. The comparator finding is buried, and H2 is attached to the sensitivity paragraph.**
Location: `parts/03_results.tex` 195–312.
Current order: primary estimate → three post hoc contrasts → other sensitivity analyses ("Apart from S6 (below)") + shared-protocol duplicates + H2 ("these same two") → Table 3 → S6 → paired gap, kinds, best-of-k, benchmarking studies → baseline variation.
The question RQ1 asks (gain → how much survives the strongest single agent → baseline variation) appears only in the second half. The S6 result is the paper's headline, but a reader meets it after S1–S9 minutiae. H2 (model scale) is about heterogeneity, not sensitivity, and "these same two" makes a logical link out of a coincidence.
Fix: reorder into five paragraphs, each with one job:
1. Primary estimate (as now).
2. Comparator: the S6 paragraph (269–273), then the paired gap, its kinds, the best-of-k bound and the two benchmarking studies (275–295).
3. Baseline variation (297–312; see E-07).
4. Robustness: Table 3's other analyses and the shared-protocol de-duplication. "Apart from S6 (below)," becomes "Apart from S6,".
5. Heterogeneity of the gain: the three post hoc contrasts (203–215) and H2. Write H2 as its own sentence: "Model size (H2) can be judged only within a study; the 2 studies that evaluated one system on models of different sizes are the two that share an evaluation protocol, and in both the gain was larger with the smaller model, too few for the pre-specified sign test."
Table 3 and Fig. 2 can stay where they float.

**E-02 (conciseness; coherence). Results interprets, and the Discussion repeats the same interpretation almost verbatim (three places).**
- Agent number. Results 335: "so the direction may mainly reflect which agent count the authors chose". Discussion 153–155: "so the direction of each ablation may reflect which agent count they chose to report."
- Hard items. Results 360–362: "strata selected by model failure favor any method that answers again (regression to the mean)". Discussion 169–171: "a selection that favors any method that answers again (regression to the mean)."
- Ablations. Results 392: "All these ablations were designed and reported by each system's authors, and none compared components at equal cost." Discussion 172–176 says the same, then explains it.
Fix: Results states the fact and the Discussion interprets it once.
- Results 335 → "The configuration the authors reported was the more accurate one in 3 of the 4 studies." (end the sentence there)
- Results 360–361 → "Moreover, one study [19] drew its hard items from those that fewer than half of the models it evaluated answered correctly." (delete the rest of that sentence)
- Results 392 → "No ablation compared components at equal cost." (delete "designed and reported by each system's authors")
- Keep the Discussion sentences as they are.

**E-03 (depth: one job per paragraph). One Discussion paragraph answers both RQ3 and RQ4, so RQ4 has no paragraph of its own.**
Location: `parts/04_discussion.tex` 167–180. The paragraph opens "On item difficulty…" and switches to mechanisms at "All \RqMechPairs study-by-component contrasts…".
Fix: start a new paragraph there, "On mechanisms, all 19 study-by-component contrasts …". This also makes the Discussion's four-step order (comparator, cost, difficulty, mechanism) visible, as it already is in Results.

**E-04 (accuracy; consistency). Abstract: the RQ4 count names the wrong unit, "3 at near-equal cost" has no noun, and the baseline-spread claim gives no n.**
Location: `parts/01_title_abstract.tex` 77–81. The abstract is at the 150-word cap.
- "all 19 component ablations favored the reported system" → "all 19 study-by-component ablation contrasts favored the reported system". The 19 are contrasts from 12 studies and 67 rows, as Results 387 and Table 4 say. They are not 19 ablations.
- "\RqSCNearStudies at near-equal cost" → "\RqSCNearStudies studies at near-equal cost".
- "varied across studies by 7.8–10.5 points, exceeding the median gain" → "varied across studies by 7.8–10.5 points (2 cells, 5 studies), exceeding the median gain". As written, a reader takes this as a general finding. It rests on two post hoc like-for-like cells.
- Offsetting cuts (about 7 words): "Only" before "\RqCostReportedStudies"; "a point estimate" before "below the 2.0-point…", if that wording is not guarded; if it is, cut "under a human review lead's rules" → "under human-set rules".

## Should fix

**E-05 (objectivity). Discussion 161–162: "A health system paying for several calls per answer has no evidence that a multi-agent system is more accurate than the same number of calls spent on repeated sampling of one model."**
The estimate is +1.0 pp (−0.5 to +2.9) at any cost, so it is compatible with a small advantage, as the preceding sentence itself says. "Has no evidence" overstates.
→ "For a health system paying for several calls per answer, the published comparisons do not show that a multi-agent system is more accurate than the same number of calls spent on repeated sampling of one model."

**E-06 (conciseness; consistency). Introduction: the four-part triad appears three times, and the last sentence is tacked on.**
The phrase appears in the "open question" sentence (137), in "Its four research questions go from whether and how much…" (195), and in the RQs themselves.
- Delete the sentence at 195 and write "It asked four questions."
- The closing sentence (209–211, "Benchmarking studies test selected frameworks… depend on their comparators") repeats "tests how far the gain depends on the comparator" two lines earlier. Delete it, or fold the [18, 19] contrast into the contribution sentence: "…this review tests how far the gains that published studies report for their own systems depend on their comparators, whereas benchmarking studies test selected frameworks under common conditions [18, 19], …"
- Audiences are named three ways: Intro 208 "developers, reviewers, purchasers, and regulators"; Discussion 192 "journals, peer reviewers, and health systems"; Discussion 194 "health systems and regulators". Use one list, or drop the list from the Introduction.

**E-07 (depth: lead with the finding; necessity). The baseline-variation paragraph (Results 297–312) is method first, finding last, and restates Methods.**
The paragraph re-explains the δbase definition and the coarsening, both given in Methods (Synthesis).
→ "Single-agent baselines for the same benchmark and model also differed between studies by more than the gain. In the 2 cells where like-for-like baselines (no tools or retrieval; restriction post hoc) came from at least three studies (5 studies), δbase, the highest minus the lowest study's baseline accuracy, was 7.8 to 10.5 pp, above the primary median gain in each (Supplementary Table 6). Over all baseline types, 3 cells reached three studies, with δbase from 10.5 to 32.8 pp; the largest was set by one tool-using baseline [29] and the second by a retrieval baseline. Cells are benchmark family × model, because no cell as the protocol defined it held more than 2 studies (Methods, Synthesis). Within cells, studies differed in item set, number of answer options, and prompting, which 2 cells cannot separate."

**E-08 (consistency). Medprompt is named in the Discussion (about 121) and in Methods (Synthesis, RQ1 (2)), but Results 287 paraphrases it: "(including a combination of both with shuffled answer options and an ensemble of answers)".**
Name it once in Results, at first use: "chain-of-thought or few-shot prompting (including Medprompt, which combines both with shuffled answer options and an ensemble of answers) in 10". This is what round-2 decisions 5 and 6 require.

**E-09 (logic; repetition). Discussion 150–151: "…another use of the budget, although in one benchmarking study reasoning and agents compounded [19]."**
"Although" concedes nothing against the point that call counts understate compute. The finding is already in the Introduction (166). Delete the clause.

**E-10 (accuracy). Discussion 155–157: "[the comparison] against self-consistency at the same inference budget, was pre-specified but made in only 3 studies, and then at near-equal cost in any unit".**
No study made an equal-budget comparison. The review found 3 studies inside its own post hoc window.
→ "…was pre-specified, but only 3 studies supplied a self-consistency comparison at near-equal cost (R 0.8 to 1.25 in any unit, a post hoc window), with gains from −5.2 to +4.6 pp."

**E-11 (depth: RQ4 section order). Results 369–380 opens RQ4 with between-study prevalence counts and subgroup medians, evidence that the same paragraph says cannot answer the question.**
The within-study ablations, which are the RQ4 evidence, come second. Put the ablation paragraph (381–394) first. Close with the prevalence counts and the one-sentence subgroup caveat.

**E-12 (proportion; necessity). Study selection (Results 80–110) is about 400 words and restates Fig. 1.**
The interim status is told three times: Results 105–110, Discussion 197, and the end of Methods 4.1.
- Paragraph 1: keep the main-search totals, the included count and the two main exclusion reasons. Leave the per-stage counts and the supplementary-route arithmetic to Fig. 1.
- Keep the full interim paragraph in Results only. Discussion 197 and Methods should just cite it.

## Consider

- **E-13 (echo).** The Discussion never cites Table 4, the paper's map. Add "(Table 4)" to the Discussion's first paragraph, after "by which mechanism".
- **E-14 (depth).** RQ2 opens with a definition (Results 315: "The cost ratio R divides…"). Lead with the finding instead: "Inference cost was rarely reported (RQ2): 11 of the 29 primary studies reported any cost, …". R is defined in Methods.
- **E-15 (conciseness).** Results 342: "Self-consistency is the single-agent control for extra inference" repeats the Introduction, so start with "In a post hoc extension of H4…". "The number of samples per baseline was not extracted" (348) repeats Methods ("The number of self-consistency samples was not recorded"); keep it in one place.
- **E-16 (one job per sentence).** The fourth limitation (Discussion 207–213) carries four points: within-study evidence is sparse; the shared-protocol pair; H2 rests on that pair; δbase is an upper bound. Split the δbase point into its own sentence or limitation. The second limitation repeats the parsing counts given in Results and Table 5; cite them instead ("(Table 5)").
- **E-17 (conciseness).** The closing clause "where errors have consequences and cost matters" (Discussion 244) is rhetorical. End at "whether it transfers to clinical tasks."
- **E-18 (proportion).** Methods (4,780 words) is longer than the Results prose. Without losing transparency, move per-batch audit detail into Supplementary Table 5, which already lists amendments and deviations. Examples: the κ range by batch (0.47–1.00), the feasibility-gate 0.24 passage, and the pre-reconciliation analyses of each extraction agent (+6.2/+3.9). In Methods, keep one sentence each, pointing to that table.
- **E-19 (structure, noted only).** GRADE (2.9) rates the RQ1 estimate only but comes after Reporting practice. The order is fixed by the brief, so this is not raised for change. The Discussion's first paragraph already ties "very low certainty" to RQ1, which is enough.

Checked and found consistent: the RQ wording in the Introduction against Methods 4.1 and the protocol mapping; Table 4's k and n against the Results text; Supplementary Table numbering (6 baselines, 7 ablations, 8 checklists) against `supplementary.pdf` headings and the SI list in the declarations; the abstract word count (150).
