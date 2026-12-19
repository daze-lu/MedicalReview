# Round 1 (v4) — Methods and statistics review

Reviewer role: methods and statistics. Sources read: `REVIEW_BRIEF.md`, `WRITING_BRIEF_v4.md`,
`parts/05_methods.tex`, `parts/03_results.tex`, `emit_rq_numbers.py`, `numbers_rq.tex`,
`analysis/lib/{estimators,selection,dataset}.py`, `tables/si_rq_baselines.csv`, `tables/si_rq_ablations.csv`,
`si_amendments_en.csv` rows 22–27, `design/plan.md` §1.3–1.4, §4.2–4.3, §9.1–9.5, `protocol/protocol_v1.0.md`
items 7, 13, 15, and `pdftotext -layout main.pdf`. I re-ran the gates with `lib.dataset.load_reconciled`
(scratch scripts, not committed) to check the claims below. Line numbers refer to the current `parts/*.tex`.

**Verdict:** Not yet ready for the authors' review. The design is labeled honestly in most places, and the
statistics section is correct. But three RQ2 and RQ1 results are presented in ways the data do not support
as written: the self-consistency summary leaves out the study-level median; the agent-number "2 versus 2"
reflects which agent count the authors chose to report; and the 32.8-pp headline for baseline spread comes
from a tool-using baseline near chance level. Also, "equal call budget" is defined in a way that contradicts
itself. Each needs a short fix, not a redesign.

---

## Must fix

### M-01 · objectivity / completeness · Results RQ2 l.301–309; Table 4 RQ2 self-consistency row; Abstract
**What is wrong.** Methods (l.344–346) says the comparison with self-consistency was "summarized like the
primary analysis". The primary analysis reports two summaries: the median over comparisons and the median of
study-level medians. For self-consistency only the first is reported (`\RqSCMedian` = +1.0, CI −0.5 to
+2.9). The study-level median is +2.5 pp (cluster bootstrap with the same seed and settings: −1.7 to +4.0),
above the MID. The gap between the two summaries comes from one study: ST065 (MedicalAgentsBench) supplies 30
of the 116 rows, with a study median of −0.3. Without ST065 the pooled median is +2.0 (−0.7 to +3.3).
Evidence: `summarise(sc_rows)` → `study_median` = 2.47; rows per study ST065 30, ST041 16, ST002 13, … ST044 1.
**Why it matters.** The abstract and Discussion use "+1.0" to say that multi-agent systems do no better than
self-consistency. If each study counts equally, the point estimate exceeds the MID. Both summaries have
intervals that include zero, so the conclusion "not established" still holds. But reporting only the
weighted summary picks the one that looks more favorable to the paper's message.
**Fix.** In `emit_rq_numbers.py`, add `\RqSCStudyMedian` with `\RqSCStudyCIlo`/`\RqSCStudyCIhi`, using
`median_of_medians_ci` as for `\MainStudy*`. Then report it next to `\RqSCMedian` in Results and Table 4.
Proposed wording: "The median gain was \RqSCMedian\pp\ over comparisons (95% CI …) and \RqSCStudyMedian\pp\
over study medians (…); both intervals include zero, and one benchmarking study supplied \RqSCTopShare\ of
the comparisons." Add an assert that both CIs include zero, so the sentence is guarded.

### M-02 · validity / objectivity · Results RQ2 l.315–322; Table 4 "number of agents" row; Discussion ("Adding agents raised accuracy in some studies and lowered it in others")
**What is wrong.** The ablation direction "more minus fewer" hides the fact that in 3 of the 4 studies the
configuration the authors reported was the more accurate one. Whether "more agents helped" therefore
depends on whether the authors' chosen system had more or fewer agents than its variant.
Evidence (`delta_acc` = reported minus variant, from the gated rows):
ST048 MAD-3 vs MAD-2, +2.0/+1.0 (reported had more → "more better");
ST008 MCC-3 vs MCC-4, +1.5 (reported had fewer → "more worse");
ST074 KAMAC 1 vs 3/5 initial experts, +0.16/+7.86 (reported had fewer → "more worse");
ST002 GoA top-4 vs top-6, −1.0 (the only case where the reported system lost).
This is the same selective-reporting problem the manuscript discusses for RQ4 (l.358–361), but RQ2 does not
mention it.
**Why it matters.** "Helped in 2, hurt in 2" reads as evidence about agent number. Mostly it shows which
configuration the authors chose to report, so it cannot speak to H1 or to the direction of the effect.
**Fix.** Add one sentence and an asserted macro (`\RqAgentReportedBetter` = 3). Proposed wording: "In
\RqAgentReportedBetter\ of the \RqAgentStudies\ studies the configuration the authors reported was the more
accurate one, so the direction mainly reflects which agent count they chose to report." Shorten the
Discussion sentence to match.

### M-03 · objectivity / validity · Abstract ("differed between studies by up to 32.8 points"); Results l.263–276; Table 4 RQ1 baseline-variation row
**What is wrong.** Two of the three estimable cells get their range from a single baseline that is not a
prompted single model.
`tables/si_rq_baselines.csv`:
- MedQA × GPT-3.5 (range 32.8): the minimum is ST059 at 27.7%, a `single-agent-tools` baseline on 4-option
  MedQA, which is close to chance. With only prompted baselines, the cell runs 52.7–60.5, a range of 7.8 pp.
  ST057 also contributes a 50-item subsample (binomial SE ≈ 7 pp).
- MedQA × Qwen3-8B (range 23.6): ST104 53.0 and ST115 53.0 against ST097 76.6, which is `single-agent-RAG`.
  Without the retrieval baseline the cell has two studies and is not estimable.
- MMLU × GPT-3.5 (range 10.5) pools different MMLU medical subjects (topical subset vs 595-item sample).
**Why it matters.** The abstract presents 32.8 pp as a same-model, same-benchmark spread. Mostly it reflects
a tool agent near chance. The qualitative conclusion still holds: the spread is larger than the median gain
(7.8 and 10.5 > 4.8). The magnitude in the headline, however, is overstated about threefold. Results lists
"a single agent with tools or retrieval" among the reasons but never says this is what produces the largest
values.
**Fix.** Either (a) report the range restricted to prompted baselines (zero/few-shot, CoT, self-consistency)
as the main figure and the unrestricted range as a secondary figure, or (b) keep the current figure but say
so in the same sentence. Proposed wording for the abstract: "…differed between studies by 7.8 to 10.5 points
when run with prompting alone (up to 32.8 points including tool- or retrieval-augmented baselines)." Add
macros and an assert in the δ_base block.

### M-04 · accuracy / consistency · Methods l.344–348; Table 4 footnote b; Results l.307–309
**What is wrong.** "An equal call budget was taken, post hoc, as $R$ between 0.8 and 1.25 in any unit"
contradicts itself: a token or US$ window is not a call budget. H4 (plan §1.4) is stated for an equal *call*
budget. Of the 6 near-budget self-consistency rows, only ST079 (3 rows) is in calls. ST090 (2 rows) is in
US$ and ST121 (1 row) in tokens. So under H4's own definition, \RqSCNearStudies = 3 is in fact 1 study.
**Fix.** Methods: "An equal budget was taken, post hoc, as $R$ between 0.8 and 1.25 in whichever unit was
reported (calls, tokens, or US\$), a broader condition than the equal call budget of H4; …" In Results, give
the split by unit (one line, like `\DvNearBudget*Rows`). The sign-test argument is unaffected.

### M-05 · accuracy / validity · Discussion ¶2 ("in 14 of them through another prompting style … or self-consistency. Part of what the primary estimate credits to collaboration is therefore available to a single model prompted or sampled differently"); Results l.206–211
**What is wrong.** `strongest_kind()` classifies the *configuration of the strongest single agent*, not *the
way it differs from the matched baseline*. In several of the 14 "prompting or sampling" studies, the strongest
and the matched baseline use the same prompting, and the difference is the model:
- ST008 (18 rows): strongest `zero-shot-CoT (strongest of the three constituent LLMs run alone)` vs matched
  `zero-shot-CoT`;
- ST005: strongest `zero-shot-CoT (strongest member …)` vs matched `zero-shot-CoT` (4 rows) or
  `multi-model-vote-no-exchange` (12 rows);
- ST130: `zero-shot-CoT (Qwen3-VL-32B)` vs matched `zero-shot-CoT`.

In ST087 the strongest (`zero-shot-CoT`) is a *simpler* configuration than the matched `CoT-self-consistency`.
About 10 studies, not 14, differ in prompting or sampling on the same model (ST001, ST002, ST026, ST041,
ST044, ST057, ST063, ST074, ST080, ST128). Also, `zero-shot-direct` (ST022, ST034, ST059, ST099) falls into
"unspecified or other", although it is a named prompting style. In ST022 the difference is the member model.
**Why it matters.** The causal reading in the Discussion ("through", "therefore available to a single model
prompted or sampled differently") goes beyond what the classification measures.
**Fix.** Better: classify the difference. Compare the strongest's configuration with the matched baseline's,
and flag "different member model" when the system uses several models. Then emit `\RqStrongDiff{Prompt,
Sampling,Model,…}`. At minimum, reword Results as "the strongest single agent's configuration was …". In the
Discussion, replace "through" with "the strongest single agent was a chain-of-thought, few-shot or
self-consistency configuration in \RqStrongPromptOrSampling" and drop "therefore", or base it on the
corrected count. Rename "unspecified or other" to "zero-shot direct, unspecified, or other".

---

## Should fix

### M-06 · transparency · Methods l.74–84; Supplementary Table 5 row 22
The mapping does not say that two hypotheses moved: H2 belongs to protocol RQ2 (plan §9.2, "H1/H2 用研究内
配对差值的符号检验") and now sits in RQ1, and H4 is contrast C3.3 in the protocol-RQ3 block (plan §4.3) and
now sits in RQ2. Methods mentions H2 ("H2 is reported with it") but not where H4 came from. SI row 22 mentions
neither. Separately, "no question was added" is accurate only if one accepts that a sensitivity analysis was
raised to a research question *after its result (failed robustness) was known*. Proposed addition to l.78–79:
"…no question was added, but the dependence on the comparator, which the protocol examined only as
sensitivity analysis S6, became part of RQ1 after its result was known; H2 moved from the protocol's second
sub-question to RQ1, and H4 from its third to RQ2." Mirror this in SI row 22.

### M-07 · validity · Results l.315–322; RQ2 wording ("for a fixed model and mechanism"); Supplementary Table 8
Two of the five RQ2 contrasts do not vary only the agent or round count:
- ST008's variant `mcc4_o1_qwq_r1_qwen3` adds a fourth, *different* model (Qwen3) to a three-model system.
  That changes model composition, not just number, and it breaks "fixed model".
- ST062 `wo_e_agent` removes an agent (the E-Agent) and is coded as a rounds ablation
  (`ROUND_FEWER` comment: "coded by reconciliation as a single retrieval round").

Either exclude these rows or flag them in Supplementary Table 8 and say in Methods
(`sec:methods-synthesis`, RQ2) that the agent counts and round directions come from a hand-checked lookup in
`emit_rq_numbers.py` (`AGENT_LEVELS`, `ROUND_FEWER`). Without ST008, agent-number evidence is 3 studies (2
"more better", 1 "more worse").

### M-08 · consistency / reproducibility · Methods l.359–365; Results l.350–353
The RQ4 factor set is wider than the eight mechanisms defined in `sec:methods-extraction` (l.236–238). The
analyzed factors are `m_agg, m_confidence, m_context, m_debate, m_hier, m_memory, m_recruit, m_role,
m_selfrefine, m_topology, m_verify, recruitment_scoring`. Context sharing, topology, memory, confidence,
aggregation and recruitment are not among the eight. Methods defines the set only by exclusion. Also,
`recruitment_scoring` (ST115) and `m_recruit` (ST001, ST099) look like the same component under two codes;
I am not certain, because ST115's `wo_knowledge_pool` row is also coded `recruitment_scoring`. If they were
merged, recruitment would span 3 studies. That would make "none ablated in more than \RqMechMaxK (=2)
studies" false (asserted at l.458 of the script) and change `\RqMechFactors` from 12 to 11. Fix: state in
Methods that any single component other than the excluded factors was analyzed, list the factors in
Supplementary Table 8's legend, and have the reconciliation agent confirm or merge the two recruitment codes.

### M-09 · reproducibility · `emit_rq_numbers.py` l.444–446; Methods l.280–281
The assert behind "No row in these contrasts was affected by the retrieval coding mismatch" is tautological.
`contrast_rows` already passed `secondary_gate`, which drops every `retrieval_advantage` row, so the assert
can never fail. I re-checked the claim directly: applying the gate without its retrieval clause gives the
same rows (SC 116, agents 9, rounds 2, mechanisms 67; 0 removed by either coding). The sentence is true now
but not guarded. Fix: assert on the candidates *before* the retrieval clause. Also, `yes()` reads
`baseline_same_access = "true (the single-planner control also queries Tavily …)"` (ST059) as *not* equal
access, whereas `emit_manuscript_numbers.flag()` reads it as equal access. The two generators parse this
field differently. It changes no current number, but it should be harmonized. Separately, the header comment
of `parts/05_methods.tex` (l.39–40) says `secondary_gate` "omits the baseline-chosen-on-accuracy check". The
code applies it (`r.baseline_selected_on_outcome`, l.92). Correct the comment.

### M-10 · accuracy · Discussion ¶1 last sentence ("New within-study contrasts for RQ2 to RQ4 allow a pre-specified sign test to reach P < 0.05 only when more than five studies supply one")
(a) The protocol pre-specified no test for RQ4 (Methods l.416–417 says so), so "RQ2 to RQ4" is wrong; it
should read "for H1–H4". (b) The tests were pre-specified *with Holm correction* across four hypotheses.
With Holm, the smallest hypothesis must reach 0.0125, which needs k ≥ 8 (2^(1−7) = 0.0156). "More than five"
is necessary but not close to sufficient, and the sentence suggests six studies would do. Proposed wording:
"A pre-specified sign test of H1–H4 needs at least six studies supplying the contrast to reach an unadjusted
two-sided P < 0.05, and more under the protocol's Holm correction."

### M-11 · transparency · Methods l.411–415 (Statistics)
Methods says the protocol named "neither a significance level nor sidedness". The justification then uses a
two-sided 0.05 threshold, but that threshold is not stated as an assumption. The conclusion holds for any
convention, because the largest k is 3 and even one-sided 2^(−3) = 0.125. Say so; it closes the gap without
adding hedges. Proposed: "…exceeds 0.05 (two-sided; the largest k was \RqSCNearStudies, for which even a
one-sided test cannot fall below 0.125)." Keep "five or fewer" as the brief requires.

### M-12 · completeness · Methods l.300–304 (best-of-k) vs Results
The third post hoc RQ1 analysis (expected best-of-k inflation) appears in Methods and in the Discussion (1.9
pp SE; 1.1–2.3 pp) but not in Results. Each analysis described in Methods should have its result in Results.
Add one sentence after the paired-gap paragraph (l.198–211), or move the Methods description to the
Discussion and label it there as a post hoc calculation.

### M-13 · validity · Methods l.306–316; Results l.263–276
State that the coarsened δ_base is an upper bound for the protocol's quantity. Merging versions, splits and
MMLU subjects adds item-set differences to the spread by construction (the Discussion's fourth limitation
partly says this). Also state that the cell includes baselines with tools or retrieval and baselines from
non-primary studies (ST039 is not a primary study). That way the reader can tell Table 4's "\RqBaseCellStudies
studies" apart from the 29 primary studies. One clause each.

---

## Consider

- **M-14 · statistics · Results l.198–204.** The gap's CI lower bound is 0.0 because the gap is
  non-negative by construction and 9 studies have a median of zero. A percentile bootstrap at a boundary has
  poor coverage. One clause would help: "(lower bound at the constraint)".
- **M-15 · statistics · Methods l.395–397.** The code takes `boots[int(0.025·4000)]` and
  `boots[int(0.975·4000)]`, the 101st and 3901st order statistics. "2.5th and 97.5th percentiles" is close
  enough. Note that the bootstrap with few clusters (k = 15 for self-consistency, 4 for agent number if a CI
  were ever reported) is unreliable. No CI is currently reported below k = 15, which is good. Keep it so.
- **M-16 · validity · Results l.319–320.** "In it, accuracy was lower when the system started with more
  agents": ST074's 1→3 difference is −0.16 pp (shown as −0.2), far inside run-to-run noise. Only the
  1→5 step (−7.9) is substantive. Say "lower with five initial agents, and nearly unchanged with three".
- **M-17 · validity · Supplementary Table 8 / Discussion "very large losses on removing context sharing".**
  The ≥ 39 pp rows are destructive controls, not removals of a collaboration step: ST104
  `random_noise_prefix` (70.3 → 30.7) and ST115 `wo_rope` (81.9 → 36.6). The Discussion's reading ("a system
  was built around a component") is fair, but Methods calls these "removed or changed one collaboration
  mechanism". Flag destructive controls in the table legend.
- **M-18 · transparency · Methods l.415–416.** "The protocol's interaction tests were not run in this
  interim analysis" suggests they will be run later. Give the reason: between-study subgroups cannot support
  moderator claims under plan §4.2 rule 1. Otherwise readers will ask whether any subgroup reached k ≥ 5.
- **M-19 · necessity · Methods l.282–285 and l.387–391.** The first paragraph of Statistics repeats the list
  of contrasts per RQ already given in Synthesis. It could be cut to one sentence pointing to Synthesis
  (conciseness).
- **M-20 · reproducibility · Methods l.420–424.** Name the two commands a reader runs (`python3
  emit_manuscript_numbers.py`, then `python3 build_npj.py`, which runs `emit_derived_numbers.py` and
  `emit_rq_numbers.py`) here or in Code availability. The draft banner in the PDF lists only two generators.

---

## Checked and correct (no action)

- `secondary_gate` = the primary gates (peer-reviewed, primary tier, core3/strict, no disqualifying flag, not
  chosen on accuracy, retrieval/tools with equal access) minus `primary`/Type A. `disqualifying_flags` is
  equivalent to `not clean_attribution` (dataset.py l.151–169). The one-exception wording at l.278–280 is
  accurate in effect (0 rows differ).
- The strongest-kind precedence in Methods l.297–300 matches `strongest_kind()` order.
- The H2 operationalization (l.318–321) matches the code (smallest minus largest `active_params_b` within
  study × arm × EG; per-study median; sign).
- δ_base cell definition, "≥ 3 studies", own-run matched baselines, hard subsets excluded, and protocol cell
  max = 2 all match the code and plan §9.1.
- No hidden agent-count ladders: grouping by study × EG × backbone across arm ids finds only different
  systems (ST002 GoA/debate/MoA/DyLAN), so `\RqLadderThree` = 1 is right.
- Sign-test arithmetic, cluster bootstrap description, seed, 4,000 iterations and exclusive quartiles all
  match `estimators.py`. The seed-spread macro is generated.
- Supplementary Table 5 rows 22–26 record the regrouping, coarsening, post hoc additions, untested
  hypotheses and ablation rules (except the gaps in M-06).
