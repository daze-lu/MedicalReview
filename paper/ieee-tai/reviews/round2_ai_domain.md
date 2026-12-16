# Round 2 review: ai_domain (LLM agents, multi-agent systems, test-time compute)

Reviewer role: senior AI researcher, reviewing for IEEE TAI; not a medical expert. Object: `main.pdf` (11 pages)
and `sections/*.tex` as of 2026-12-16, after D-043 (k 29, n 201).

## 1. Overall verdict

For an AI readership this is a useful and mostly careful paper. The main result is that the gain falls from
+4.80 to +1.30 pp when the comparator changes, and that evidence controlling for test-time compute is almost
absent. Both points matter beyond medicine and are stated without overclaiming. The round-1 fixes in my area
hold (Section 3). Four problems remain, all fixable:
1. One of the new test-time-compute citations (Brown et al.) is cited for a claim that its own results
   contradict in the multiple-choice setting, and Choi et al. is described as a matched-budget comparison.
2. The cost reporting understates how much more inference the multi-agent systems use. Because the first step
   of the matched-baseline rule picks the closest-cost baseline, the comparator is not the same kind of
   baseline across studies.
3. Heterogeneous-model systems are compared with the median member model. This credits them with ensembling,
   which is not collaboration.
4. The minimum standard (Table V) measures budget in calls rather than tokens, and it leaves out the
   configuration-selection problem that the Discussion itself raises.

Several ML papers that tested debate against self-consistency at equal budget, or that set agent-evaluation
standards, are not cited.

## 2. Findings

**1. Major: brown2024monkeys cited for the opposite of its finding in this setting.**
- Location: `02_background.tex:27-29`.
- Problem: In a sentence about self-consistency (majority vote), the text says accuracy "grows with the number
  of samples". Brown et al. measure *coverage* (pass@k), not voted accuracy. They report that without an
  automatic verifier, majority voting and reward models plateau beyond a few hundred samples. In 4–5-option
  multiple-choice questions, coverage tends to 100% trivially, so coverage is not a meaningful measure here.
- Evidence: the arXiv 2407.21787 abstract states both the coverage result and the plateau of majority voting
  without a verifier. This is from my knowledge of the paper; please confirm against the abstract page the
  header says was read.
- Fix: "…returns the majority answer; its accuracy rises with the number of sampled paths but saturates
  \cite{wang2023selfconsistency}, and without a verifier, gains from majority voting plateau even when
  coverage keeps growing \cite{brown2024monkeys}."

**2. Major: the reported call ratios understate how much extra inference the systems use, and step (1) of the
rule makes the comparator non-uniform.**
- Location: `05_discussion.tex:29-31`, `03_methods.tex:152-155`, `04_results.tex:180-188`.
- Problem: "Multi-agent systems used 1.20 to 1.60 times as many calls as their baseline" reads as a small
  overhead. These ratios are small because, where costs were reported, the matched baseline was by rule the
  *closest-cost* baseline, which is usually self-consistency or RAG. Against a single call, the same systems use
  4–9 calls. So studies that report cost are scored against a stronger, multi-call baseline, while the others
  default to step (2)–(4) baselines, mostly zero-shot.
- Evidence: reconciled CSVs.
  - ST057: the system makes 9.3 calls per question; R = 1.55 against CoT-self-consistency.
  - ST062: 4.8 calls per question; R = 1.6 against single-agent RAG, and 4.8 against zero-shot CoT.
  - ST079: R = 4 against zero-shot CoT.
  - `n_calls_per_q` is recorded for primary rows of 6 studies, with study medians from 2.9 to 12 calls.
- Fix:
  - Report the system's absolute calls per question where it is known.
  - Reword: "…as many calls as their matched baseline, which in these studies was itself a multi-call
    configuration; against a single call they used 4 to 12."
  - Add one sentence to the Discussion noting that step (1) gives a stronger comparator in studies that report
    cost.

**3. Major: "compared arms at a similar inference cost" overstates what the 18 near-budget rows show.**
- Location: `00_abstract.tex:17-18`, `04_results.tex:185-188`, Table V row 2.
- Problem: These rows fall in the range 0.8 ≤ R ≤ 1.25 by coincidence and in mixed units; they were not
  matched by design.
  - 7 of the 18 rows are ST115: tokens against *zero-shot direct*, with R ≈ 0.76–0.81.
  - Some rows are monetary ratios near 1. With models at different prices, a US$ ratio near 1 does not mean
    equal compute.
- Evidence: my recount of the near-budget rows by study, unit and baseline: ST115 tokens/zero-shot-direct 7;
  ST079 calls/CoT-SC 3; ST059 US$/tools 2; ST090 US$ 3; ST063, ST074 US$ 1 each; ST121 tokens/SC 1.
- Fix: in the abstract, write "had any comparison whose cost ratio, in calls, tokens or US\$, lay between 0.8
  and 1.25". Name the units in IV-G.

**4. Major: choi2025debatevote described as a matched-budget comparison.**
- Location: `02_background.tex:42-45`, `05_discussion.tex:47-48`.
- Problem: Choi et al. compare debate with majority voting over the agents' *initial* answers. Voting therefore
  uses a fraction of the debate's calls. This makes their finding stronger, but it is not budget-matched. I am
  confident of this setup but did not re-read the paper.
- Fix: "…whereas majority voting over the agents' first-round answers, at a fraction of the debate's calls,
  accounted for most of the gains attributed to debate \cite{choi2025debatevote}." In the Discussion, write
  "the compute-aware comparisons outside medicine".

**5. Major: key ML evidence and prior evaluation standards are missing, so the standard's novelty is
implicit.**
- Location: Background II-B; Discussion V-D; Table V.
- Problem: Three papers bear directly on RQ2, RQ3 and Table V:
  - Huang et al., "Large Language Models Cannot Self-Correct Reasoning Yet" (ICLR 2024). One section finds
    that multi-agent debate does not beat self-consistency with an equal number of responses. This is the
    canonical equal-budget test.
  - Wang et al., "Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key?" (ACL 2024).
    A single agent with a strong prompt approaches multi-agent discussion. This is the comparator effect of
    RQ2.
  - Kapoor et al., "AI Agents That Matter" (arXiv 2407.01502). It argues for cost-controlled evaluation and
    simple strong baselines.

  Without these, TAI readers may read the standard as new rather than as an application of existing
  recommendations.
- Evidence: none of the three is cited (`refs_tai.bib`, `shared/refs.bib`). Their findings are given here from
  my own knowledge; the authors should verify them against the full texts.
- Fix: add one sentence each to II-B and V-D, and state that the standard applies these general
  recommendations to the medical-benchmark evidence. There is room: 11 of 15 pages are used.

**6. Major: heterogeneous-model systems are scored against the median member.**
- Location: `03_methods.tex:157-158`, `04_results.tex:107-111`.
- Problem: When a system's members are tied in the baseline rule, the tie-set median is the "average member"
  baseline. In the ensemble literature this baseline is known to favour the ensemble: combining a strong and a
  weak model beats the median member without any interaction. The text admits that the 7.35 pp tie range
  "mainly reflects differences between member models". It does not say that the primary estimate is inflated
  for these systems.
- Evidence:
  - 15 of the 20 tie sets are ensemble tie sets (`\TaiTieSetsEnsemble`).
  - By my count through `lib.dataset` / `primary_spec`, 91 of the 255 primary rows, from 9 studies, carry the
    heterogeneous-models mechanism.
  - 14 primary comparisons use a no-exchange multi-model vote baseline (`\BaseMultiModelVoteN`).
- Fix:
  - Report the primary median without heterogeneous-model arms, or with the best member. The best member is
    the standard ML comparator for an ensemble, and S6 already uses it.
  - In Table V row 2, add "for systems of several models, a vote of the same models without exchange".

**7. Major: Table V as an ML standard.**
- Location: `04_results.tex:209-234`.
- Problems and fixes, in order:
  - (a) Row 2 sets the budget in *calls*. In debate, later calls carry every agent's earlier output, so tokens
    per call grow with agents × rounds, and a self-consistency control at equal calls spends far fewer
    tokens. Write "at the same call and token budget".
  - (b) Missing: *configuration selection on a validation split, with the number of configurations tried
    reported*. The Discussion (`05:26-27`) says both estimates are too high if multi-agent configurations were
    best-of-several, but the standard does not address it.
  - (c) Row 4 would gain from "and a paired test over items". Per-item predictions (row 7) make this
    possible, and run dispersion alone does not capture item-level pairing.
  - (d) Row 1's "Current practice" cell gives a result ("S6 below the MID"), whereas every other row gives a
    count. Use "\SSixLowerStudies\ of \MainK\ reported a stronger single agent than the matched baseline".
  - No item looks unnecessary.

**8. Minor (borders on major): the S6 interpretation can be made quantitative.**
- Location: `05_discussion.tex:24-26`.
- Problem: The direction of the winner's-curse argument is correct: the maximum of noisy results favours the
  comparator. But readers will ask whether it could explain the 3.50 pp shift.
- Evidence: a rough bound. On the 1,273-item MedQA test set, the standard error of a paired accuracy
  difference is about 1 pp. The expected maximum of about 4 single-agent candidates exceeds their mean by
  about 1 SE, which is well below 3.50. A crude keyword count of `strongest_single_agent_config` also suggests
  that the S6 comparator is self-consistency or a vote in roughly a fifth of primary rows; this count is
  uncertain.
- Fix:
  - State a bound computed from the number of candidates per study and the benchmark size.
  - Tabulate the type of S6 comparator in the supplement.
  - Note that when it is self-consistency, S6 partly reflects extra test-time compute, so the S6 drop is
    consistent with the compute confound.

**9. Minor: the proposed-vs-competitor contrast is stated too firmly and given one explanation.**
- Location: `04_results.tex:103-107`, `05_discussion.tex:22-24`.
- Problem: The CIs overlap (+4.30 to +8.72 vs +0.90 to +5.15), the contrast is post hoc, and no CI for the
  difference is given. "Tuning" is one explanation among several:
  - competitors are often older, generic designs (e.g., plain debate);
  - re-implementations may be less faithful to the original systems;
  - publication selection favours the systems that won.
- Fix: report the within-study paired difference in the studies that have both kinds of arm, with a study
  bootstrap CI, and write "…consistent with greater tuning of the authors' own systems, with less faithful
  re-implementations of competitors, or with selective publication".

**10. Minor: the definition of a multi-agent system conflicts with the exclusion rule.**
- Location: `02_background.tex:16-18` vs `03_methods.tex:45-46`.
- Problem: Under "distinct roles, states *or reasoning paths*" plus "aggregates", sample-then-LLM-aggregate
  designs (universal self-consistency, ensemble refinement) would qualify. The Methods section excludes them.
  The project's own rule A-R1 (`screening/S3/adjudication_rules_v1.md:20-26`) notes this ambiguity.
- Fix: "…at least two LLM agents, each with its own context (separate instances or different models), and a
  second agent evaluates…". Drop "or reasoning paths".

**11. Minor: the Snell et al. claim needs its condition.**
- Location: `02_background.tex:29-30`.
- Fix: "…can outperform a much larger model in a FLOPs-matched comparison on questions of easy to
  intermediate difficulty for the base model \cite{snell2024testtime}".

**12. Minor: the Conclusion's open questions.**
- Location: `06_conclusion.tex:12-19`.
- Assessment: The four questions are the right ones. Three changes:
  - Q1: state the budget in calls *and tokens*, and drop "on medical examinations". It is a general question.
  - Q2: name reasoning models, which already spend test-time compute internally. Whether multi-agent gains
    survive them is the most pressing question for AI readers, and MedicalAgentsBench gives a first data point.
  - Q3: add "on items released after the models' training cutoff". This addresses the contamination
    limitation in V-C.

  Do not add a fifth question.

## 3. Checked and found correct

- **Contribution:**
  - RQ1–RQ3 and the standard are clearly stated and echoed in the Discussion and Conclusion.
  - The claim of generality beyond medicine is suitably limited (`02:35-36`, `05:90-91`).
  - Abstract and Impact Statement claims match the macros (4.80→1.30, CI −1.00 to +2.67, 11 negative studies,
    12.27× tokens).
- **Citations:**
  - guo2024survey and tran2025survey support the sentences that cite them (abstract-level check).
  - wunderlich2605 ("small margins at equal compute", MMLU-Pro) is consistent with the 1.3/2.7-point
    abstract figures checked in npj round 3.
  - st129 is now correctly described as an included study without matched budgets (round-1 F2/C2 fixed).
  - MedAgentBoard is quoted as "best single LLM" (C3 fixed).
- **Round-1 fixes in my area:**
  - M3: member candidates are defined and the tie range is qualified.
  - M4: both arm classes enter the analysis; the contrast is labelled post hoc.
  - M5: the pre-correction S6 is reported (+2.00, same verdict).
  - E2: near-budget counts replace "no comparison".
  - E8: Background now covers surveys, test-time compute and the eight mechanisms.
  - E3: "energy", "as much as" and the derived 5.00 headline are gone.
- **Numbers and logic:**
  - The shift macros are comparison-level and consistent with Table III (4.80 − 1.30 = 3.50; S5 −1.55).
  - The direction of the winner's curse and "both estimates too high if the multi-agent arms were
    best-of-several" are stated correctly.
  - The S6 comparator never falls below the matched baseline (22 lower, 7 equal).
  - Where the S6 comparator is single-agent RAG (ST097), the multi-agent system also uses RAG, so retrieval
    access is consistent.
- **Format:** 11 pages; the title has 14 words.
