# Round 3 — methods and statistics review (role: methods, M3-)

Reviewer seeing the draft for the first time. Read: main.pdf, supplementary.pdf (pdftotext -layout),
parts/05_methods.tex, parts/03_results.tex, emit_rq_numbers.py, emit_derived_numbers.py (best-of-k,
near-budget), analysis/lib/{selection,estimators,dataset}.py, protocol/protocol_v1.0.md, design/plan.md,
protocol/codebook_v1.0.md, screening/S3/shared_baseline_sources.csv, README.md.
Checks run (read-only, outputs in a scratch directory): `emit_rq_numbers.py` re-run with output redirected
reproduces `numbers_rq.tex`, `tables/si_rq_baselines.csv` and `tables/si_rq_ablations.csv` byte for byte
from the current reconciled tables.

**Verdict: not yet ready for the authors' own review from the methods side, but close.** The primary
analysis, S6, the self-consistency extension, the near-budget window, the shared-source check and the
sign-test rule are implemented as described, and the numbers reproduce. Four items need fixing first: one
claim that the data contradict (the best-of-k "upper bound"), one undisclosed departure from the frozen
codebook (the pre-specified ablation factors), one label that overstates comparability ("like-for-like" /
"same-benchmark"), and one abstract statement that is wrong at row level ("all 19 component ablations").

---

## Must fix

### M3-01 · accuracy / validity · Methods Synthesis (05_methods.tex l.347–352); Results RQ1 (03_results.tex l.282–285); Discussion ¶3 ("chance could account for part of its paired gap")
**What is wrong.** The best-of-k chance excess assumes k = 2 to 5 single-agent results per comparison and
is then called "an upper bound". Correlation on shared items does push the true excess down. But the
assumed k pushes it up, and the data show k is often larger than 5. Counting the distinct single-agent
baselines extracted per study × evaluation group × backbone (type A rows, MAS comparators excluded), the
results are: median k = 4 over the 255 primary rows, maximum 16, and 68 of 255 rows have k > 5. Over the
176 primary rows with a positive gap, the median is 5 and 56 rows have k > 5 (mostly ST002, ST097, ST057,
ST034). The strongest reported single agent can also come from results that were not extracted as rows
(ST065: "the highest non-agent Table 4 value"), so these counts are lower bounds. At k = 16 the expected
maximum of standard normals is about 1.77, which gives 1.77 × \DvSESingleMedian (1.9) ≈ 3.4 pp. That is
above the median paired gap of 2.4 pp. The guard `DvWinnerHi < RqGapMedian` holds only because k is capped
at 5.
**Why it matters.** The sentence makes the paired gap look mostly real, and with it the comparator
finding. Under the data's own k the claim is not an upper bound.
**Fix.** In emit_derived_numbers.py, take k per comparison from the extracted single-agent results (and
the row's own n_items for the SE). Report the median expected excess over comparisons and keep the guard on
that value. Otherwise, drop "upper bound" and write: "assuming two to five candidates; 56 of the 176
comparisons with a positive gap had more single-agent results than that, for which the chance excess would
be larger". In both cases, give the direction of both biases in one clause: correlation lowers the excess,
more candidates raise it.

### M3-02 · transparency (pre-specified vs post hoc) · Methods Synthesis RQ4 (05_methods.tex l.412–418); Supplementary Table 5
**What is wrong.** The frozen codebook (protocol/codebook_v1.0.md §2 and "决定 2") fixed **six main
contrast factors for the Type B analysis**: F1 debate, F2 role division, F3 heterogeneous models, F4
verification, F5 early stopping and F6 adaptive routing (`ctl_adaptive`). The analysis does something
else. It summarizes every coded component (12, most of them not among F1–F6), and it **excludes F6**,
citing the analysis plan's view that adaptive routing is not a mechanism. It also excludes model swaps
(`backbone`: 10 rows, ST087, ST090 and ST115), which are the nearest evidence for F3. Neither change
appears in Supplementary Table 5, and Methods calls the RQ4 within-study evidence "pre-specified for
mechanisms" without qualification. The data effect is small: the F6 rows (8, all ST022) are all positive,
and the excluded `prompt_strategy` rows of ST005 have a median of 0.0.
**Why it matters.** The brief asks for every deviation to be listed. This one also changes the RQ4
finding. Of the six pre-designated factors, only debate (2 studies), verification (2) and role division (1)
were ablated at all, and heterogeneous models and early stopping never were. That is a sharper statement
of the evidence gap than "no component in more than 2 studies".
**Fix.** Add to Methods (RQ4): "The codebook designated six main contrast factors (debate, role division,
heterogeneous models, verification, early stopping, adaptive routing). We summarized every coded component
instead and excluded adaptive routing, which the analysis plan classes as a control strategy, and model
swaps (post hoc)." Add a deviation row to Supplementary Table 5 (outcome data seen: yes). In Results, add
one clause: "of the six pre-designated factors, only debate, verification and role division were ablated;
including adaptive routing (\N rows, 1 study) adds one contrast that also favors the reported system".

### M3-03 · objectivity / consistency · Abstract (01_title_abstract.tex l.77); Results RQ1 (03_results.tex l.305–314); Discussion ¶3 (04_discussion.tex l.128); Methods l.363; Supplementary Table 6
**What is wrong.** The label "like-for-like" (and "baselines of the same kind" in the Discussion) means
only *no tools or retrieval*. The two cells that remain mix the following (Supplementary Table 6):
- configurations: zero-shot direct, few-shot (ST128) and CoT self-consistency (ST057);
- MedQA versions: 4-option and 5-option (ST057), and options NR (ST039);
- item sets of 50 to 1,273 items, including topical subsets;
- in the MMLU cell, different medical subjects (ST129: 123-item topical subset; ST041 and ST128: subsamples).

The abstract's "Same-model, same-benchmark baselines" hides the coarsening to benchmark *family*.
**Why it matters.** RQ1 asks *why* baselines vary. The label suggests that configuration was held equal
when it was not, and the abstract overstates comparability. The conclusion (another paper's baseline
cannot serve as a comparator) stands, and is if anything stronger.
**Fix.** Replace "like-for-like" with "without tools or retrieval" throughout, including the Supplementary
Table 6 column heading and the Supplementary Table 5 row. Abstract: "Baselines without tools or retrieval
for the same model and benchmark family varied across studies by …". Discussion l.128: delete "of the same
kind". Results: name the remaining differences in one clause ("zero-shot, few-shot and self-consistency
configurations, 4- and 5-option versions, and 50 to 1,273 items").

### M3-04 · accuracy · Abstract ("all 19 component ablations favored the reported system"); Table 4 RQ4 row is correct
**What is wrong.** There are 67 ablation rows, and several do not favor the reported system: ST005
topology −0.1, −0.1, 0.0 and 0.0, and ST022 debate 0.0 (Supplementary Table 7b). "19" counts
study-by-component medians.
**Fix.** "all 19 study-by-component ablation contrasts favored the reported system".

---

## Should fix

### M3-05 · transparency / validity · Results RQ1 (03_results.tex l.222–228); Methods l.369–375; Discussion limitations ("Two studies that followed one protocol …")
The two shared-source studies ST104 [33] (Sheffield) and ST115 [30] (UIUC) have **no author overlap**, and
both report digit-identical Single / TextMAS / LatentMAS values (47.7 / 65.3 / 66.3 and 53.0 / 75.0 / 75.3).
The extraction notes record the origin as "unresolved". screening/S3/shared_baseline_sources.csv (SB03)
says that if the values are cited rather than run, the rows fail the primary rule (`baseline-cited-from-
other-paper`), and it plans a leave-one-out check. These two studies carry **all** the H2 evidence and
both context-sharing ablations, which are the largest losses in RQ4. Counting the identical rows once
(+4.6 pp) assumes one of the two ran them. The more relevant checks I computed are:

| Check | Result |
|---|---|
| Drop both copies of the 4 identical rows | +4.5 pp (+3.0 to +6.0; 193 comparisons) |
| Drop both studies | +4.3 pp (+2.8 to +5.6; 27 studies) |
| Planned leave-one-out | 4.4 to 4.7 pp (also for SB02, ST080/ST099) |

All are below the MID.
**Fix.** In Results, say the values are identical although the studies share no authors, that their origin
is unresolved, and give "excluding both studies: +4.3 pp". Run and report the leave-one-out planned for
SB01–SB03 (it takes a few lines in emit_rq_numbers.py) instead of calling the check "narrower". Label the
de-duplication post hoc in Results. In the Discussion, attach the caveat to H2 and to the context-sharing
losses.

### M3-06 · transparency · Methods Statistics (05_methods.tex l.455–462); Results RQ2 (l.552); Table 4 footnote a
The protocol says "H1–H4 用研究内配对差值的符号检验" (sign test on within-study paired differences, protocol
item 15c; plan §9.2). It does not name the unit. The manuscript takes the study as the unit without saying
so. With rows as the unit, H4 has 6 near-budget rows, and 2^(1−6) = 0.031 is attainable. The test would
still be null (3 positive, 3 negative, P = 1).
**Fix.** Add: "taking the study as the unit, because rows within a study are not independent (the protocol
does not name the unit); on the 6 near-budget rows, 3 were positive and 3 negative." Add "unit chosen by
us" to the Supplementary Table 5 row.

### M3-07 · validity · Results RQ1 kinds (03_results.tex ~l.286–296); Discussion ¶2 ("Part of the gain … may be obtainable from one model configured differently")
The keyword classification records the strongest agent's own configuration. In 2 of the 10 "prompting"
studies (ST005 and ST008, "strongest member … run alone"), the difference from the matched baseline is the
*member model*, not the prompt. The 14-of-24 count therefore does not show how many gaps come from a
different configuration of one model. The Discussion sentence relies on it.
**Fix.** Classify the *contrast*: same model with a different configuration, or a different member model.
Both are available from baseline_config, strongest_single_agent_config and the notes. Report "\N studies:
same model, other configuration; \M: other member model". If that is not possible, cut the Discussion
inference to "the strongest was often a chain-of-thought, few-shot or self-consistency configuration or
another member model".

### M3-08 · reproducibility · README.md; Code availability (06_declarations)
- `analysis/lib/`, `parts/`, `build_npj.py`, `emit_derived_numbers.py` and `emit_rq_numbers.py` are
  untracked (`git status`), and `.gitignore` excludes `lib/` and `parts/`. A clone cannot run the
  pipeline. This was already reported as R-01; it remains the single blocker for "every number
  reproducible".
- The GRADE publication-bias input is hard-coded (`analysis/grade.py` l.113, `rate = 52 / 298`) because
  `analysis/outputs/benchmark_mention_vs_use.json` does not exist. Add `analysis/benchmark_mention_vs_use.py`
  to the run order, or say in the Table 6 footnote that the value at grading is a recorded constant.
- README and Code availability disagree on two points:
  - Python version: README says 3.11+, Code availability says 3.14.
  - Order of `emit_included_refs.py`: Code availability puts it before `emit_manuscript_numbers.py`;
    README says `build_npj.py` runs it.
- README's "已知问题" section is stale: it lists placeholder figures 1–5, uncompiled S1–S7, and "249/195"
  rows. It should list only current issues.

---

## Consider

- **M3-09 · statistics.** The two bootstrap helpers take different upper percentiles:
  `estimators.cluster_bootstrap` uses `boots[int(0.975·n)]` and `emit_rq_numbers.study_median_ci` uses
  `boots[int(0.975·n) − 1]`. Use one helper for every CI.
- **M3-10 · Methods l.243–245 (secondary admission).** "Admitted rows by the primary rules … except that
  the comparator … need not be the matched baseline" is exact except for one more relaxation. Dropping the
  `primary` flag also lets an arm contribute a non-main condition: ST087's fp16 condition enters the
  self-consistency set beside alpha_0.6, which is 1 extra comparison and leaves the median unchanged (+1.0).
  Add "and an arm may contribute more than one condition", or keep main-condition rows only.
- **M3-11 · validity, ST059.** The cost-closest rule selected a tool-using baseline at 27.7% on 4-option
  MedQA (near chance), which produces the largest gain in Table 1 (+33.2). This is within the rules and
  the median is robust, but a footnote in Table 1 would pre-empt a reader's objection.
- **M3-12 · consistency.** Supplementary Table 3 note calls ST065's subset "rubric-defined", while Results
  and Discussion say it was selected by model failure. Use one description.

## Checked and found as described (no action)
- Primary analysis: tie collapsing, study-clustered bootstrap (4,000 draws, seed 20260923), median over
  comparisons and of study medians, and the sign test (25 positive, 4 negative; exact P ≈ 1.0 × 10⁻⁴).
- Equal-retrieval coding mismatch: it is disclosed and the corrected value is given. The secondary gate
  applies the condition in full, which matches Methods.
- Self-consistency set: 116 rows, 109 comparisons, 15 studies, all primary studies. The near-budget window
  holds 6 rows from 3 studies (ST079 calls; ST090 US$; ST121 tokens), all with reported R and none
  derived. "5 studies gave a cost ratio" is correct (ST057, ST063, ST079, ST090, ST121).
- Sign-test arithmetic: 2^(1−k) > 0.05 for k ≤ 5, and the one-sided clause holds for k ≤ 4. The guard
  asserts k ≤ 4.
- H1 ladder search: no study has the same system at three or more agent counts beyond ST074. ST002's
  4/6/7/8-agent arms are different systems.
- Supplementary Table 5 lists the following, each labeled post hoc with outcome data seen: the regrouping
  of the questions, δbase coarsening, the tools/retrieval restriction, de-duplication, the paired gap and
  configuration kinds, the self-consistency extension and its study-level CI, the near-budget window,
  best-of-k, the hard-subset contrast, the H1–H4 tests not run, and the ablation rules.
