# Difficulty classification: criterion and literature support

The measurement principles have published support. The exact three-way groups in these exploratory tables are review-defined choices, not validated cutoffs prescribed by the cited papers. The whole-dataset measure has now been reassessed using six additional references; see `whole_dataset_difficulty_review.md` and `whole_dataset_references.bib`.

## Question level

Use the external MedQA IRT item-difficulty score, `b_mean` (higher means harder), and rank all 1,273 linked items. Easy is the lowest third (425 items), medium the middle third (424), and hard the highest third (424). Keep those assignments fixed when analyzing a study subset.

Observed score ranges in the current mapped file are:

| Group | Items | Minimum b_mean | Maximum b_mean |
|---|---:|---:|---:|
| Easy | 425 | -2.402598 | -0.532489 |
| Medium | 424 | -0.532263 | 0.210981 |
| Hard | 424 | 0.211141 | 3.668593 |

The direct score source is Sun et al. (2026), Section 3.1 and Appendix C.3; the medical benchmark and count are in Appendix C.1. The three equal-sized groups are this review's exploratory discretization. Snell et al. use five success-rate quantiles, providing a precedent for quantile grouping, not validation of our IRT tertiles.

The IRT parameter b measures item difficulty; theta measures model/respondent ability. Model ability should not be used as an item's difficulty label. External calibration independence and version transfer require validation; especially, our ST065 analysis transfers difficulty between five-option and four-option versions.

## Whole-dataset level

For each dataset evaluation d, compute D_d = 100 - mean_m(accuracy_m,d), using the same reference-model panel, prompts and evaluation definition across datasets. In the current ST041 example the panel is GPT-3.5 and GPT-4, both zero-shot-direct. Report D continuously as the primary measure. Keep the nine-unit thirds as optional Higher/Middle/Lower reference-challenge display groups; their membership is unchanged from the original calculation.

This is a reference-model-relative descriptive proxy. Additional direct support comes from Medmarks, which compares medical benchmark challenge by model-performance distributions, and RankLLM, which uses 1 minus mean accuracy as a simulation baseline (and demonstrates its limitations). Oh et al. provide source-specific medical dataset grades. These sources do not validate our exact two-model panel or thirds as intrinsic difficulty. Topic, question format, option count and model familiarity remain confounded. Chance adjustment preserves our nine-unit ordering, but four units change third when ranking with GPT-3.5 alone versus GPT-4 alone. Difficulty and gain share baseline accuracy; the new held-out-reference CSV avoids their literal shared-baseline term while retaining other confounding. Keep published labels separate from our empirical groups, and keep this analysis separate from question-level strata.

## Verified papers

1. Sun Y, Yu N, Gong J, Shen J, Zhang H (2026). **Your Benchmark Is an Empirical Measure Over Difficulty.** arXiv:2610.29927. Direct MedQA IRT source. [Paper](https://arxiv.org/abs/2610.29927), [methods](https://arxiv.org/html/2610.29927v1#S3.SS1), [pinned difficulty artifact](https://github.com/ASTRAL-Group/benchmark-difficulty-measure/tree/e1e53274e64974530f72196e5f151a4696efae35/data/benchmarks/MedQA).
2. Ding M et al. (2024). **Easy2Hard-Bench: Standardized Difficulty Labels for Profiling LLM Performance and Generalization.** NeurIPS 2024, Datasets and Benchmarks Track. IRT-based difficulty annotation in LLM evaluation; general methodological support, not a medical cutoff validation. [Paper and proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4e6f22305275966513990f53cec908e0-Abstract-Datasets_and_Benchmarks_Track.html).
3. Snell C, Lee J, Xu K, Kumar A (2024). **Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters.** arXiv:2408.03314. Section 3.2 estimates per-question pass@1 from 2,048 samples and uses five quantile bins. [Paper](https://arxiv.org/abs/2408.03314), [Section 3.2](https://arxiv.org/html/2408.03314v1#S3.SS2).
4. De Champlain AF (2010). **A primer on classical test theory and item response theory for assessments in medical education.** Medical Education 44(1):109-117. DOI:10.1111/j.1365-2923.2009.03425.x. Foundation for correct-response-rate and IRT-based item difficulty in medical assessment. [Paper](https://doi.org/10.1111/j.1365-2923.2009.03425.x).

Bibliographic records are in `difficulty_criteria_references.bib` and `whole_dataset_references.bib`. The compiled table PDF contains the original criteria notes plus the reassessment and new literature evidence. Literature checked on 21 December 2026; the papers are methodological references, not newly assigned review study IDs.
