# Whole-dataset difficulty: literature reassessment and revised operationalization

The literature supports model-relative benchmark challenge. The direct medical references are Medmarks (W1) and Oh et al. (W2). Preserve each observed accuracy and each dataset version. No universal cutoff is inferred. Methodological citations do not add studies to the review or receive new ST identifiers.

## Revised criterion

Primary: D_d = 100 - mean baseline accuracy across the same reference panel, with higher D denoting greater challenge for that panel. Here the panel is GPT-3.5 and GPT-4 under zero-shot-direct in ST041. Report D continuously. Retain the original rank thirds only as optional Higher/Middle/Lower reference-challenge display groups. They are post hoc and are not intrinsic easy/medium/hard medical labels.

Sensitivity: for uniform random guessing c_d=1/K_d, compute D_chance = 100 - mean[(A_m,d - 100*c_d)/(1-c_d)]. K=3 for PubMedQA; K=4 for the remaining reported versions. This is a low/high-anchor normalization inspired by W5, not a validated clinical difficulty scale. Do not truncate below-chance observations or assume uniform guessing is a majority-class baseline.

Use a held-out reference model to define difficulty when describing the other model's gains. This removes the literal same-baseline term shared by difficulty and gain, but leaves cross-dataset and correlated-model confounding. More independent reference models and a common linked IRT calibration would strengthen the analysis.

## Reassessment of the nine evaluated units

| Dataset | Mean baseline acc. (%) | Continuous challenge D | Chance-adjusted sensitivity | Optional relative third | Reference-model group stable? | Published label, source-specific |
|---|---:|---:|---:|---|---|---|
| MedMCQA | 62.65 | 37.35 | 49.80 | Higher | Yes | Moderate [W1] |
| MedQA | 63.65 | 36.35 | 48.47 | Higher | Yes | Intermediate [W2]; moderate [W1] |
| MMLU College Medicine | 69.60 | 30.40 | 40.53 | Higher | No | Not established in located sources |
| MMLU Anatomy | 70.00 | 30.00 | 40.00 | Middle | No | Not established in located sources |
| PubMedQA | 74.95 | 25.05 | 37.58 | Middle | Yes | Easy [W2] |
| MMLU Clinical Knowledge | 79.75 | 20.25 | 27.00 | Middle | No | Not established in located sources |
| MMLU Medical Genetics | 82.00 | 18.00 | 24.00 | Lower | No | Not established in located sources |
| MMLU College Biology | 82.50 | 17.50 | 23.33 | Lower | Yes | Not established in located sources |
| MMLU Professional Medicine | 82.70 | 17.30 | 23.07 | Lower | Yes | Not established in located sources |

Four of nine units change third when ranking with GPT-3.5 alone versus GPT-4 alone: MMLU College Medicine, MMLU Anatomy, MMLU Clinical Knowledge, MMLU Medical Genetics. This is reference-panel sensitivity, not statistical uncertainty. Neither sample-based confidence intervals nor a difficulty-by-model interaction can be inferred from it.

Chance normalization leaves the ordering of these nine units unchanged. The old relative memberships therefore stay the same under this sensitivity, while their interpretation changes: the continuous score is primary and the thirds are optional. Published qualitative labels are separate annotations, not substituted into the ST041 ranking. W2's five-option MedQA label is not automatically transferable to ST041's four-option version.

External labels not currently represented by the nine-unit table: W2 labels text MedBullets Intermediate, text MedXpertQA Difficult and MedCalc-Bench Difficult. These labels describe those authors' task versions and reasoning-based judgments; MedCalc-Bench is a calculation task rather than an examination-style MCQ comparison. No MMLU subject is assigned an external grade without direct support.

## Papers and support boundaries

### W1: Warner et al. (2026)

[Medmarks: A Comprehensive Open-Source LLM Benchmark Suite for Medical Tasks](https://arxiv.org/html/2605.01417v1#S3.SS3) — Section 3.3; Figures 16-17.

Direct medical precedent: compares benchmark challenge using model-performance distributions and means. Its reference panel and evaluation protocols differ from ST041; its qualitative tiers are not universal thresholds.

### W2: Oh et al. (2026)

[Model and Task-Aware Test-Time Scaling Strategies for Large Language and Vision-Language Models in Medicine: Evaluation Study](https://www.jmir.org/2026/1/e90693/) — Methods: Datasets; Table 1.

Direct medical precedent: assigns dataset-level labels using prior work, answer format and reasoning demands. Source-specific judgments; five-option MedQA differs from the four-option ST041 evaluation. Does not cover the six MMLU subjects.

### W3: Zhang et al. (2026)

[RankLLM: Weighted Ranking of LLMs by Quantifying Question Difficulty](https://arxiv.org/html/2602.12424v1#S4) — Version 1, Section 4.

Explicit computational precedent: dataset weighting uses 1 minus mean accuracy across models. This is a baseline in a controlled simulation and the paper demonstrates its limitations; not validation of medical cutoffs.

### W4: Vania et al. (2021)

[Comparing Test Sets with Item Response Theory](https://aclanthology.org/2021.acl-long.92/) — ACL-IJCNLP 2021, pp. 1141-1158.

Cross-dataset comparison using predictions from a common model panel and item-response modeling. IRT difficulty and discrimination need item-level data on a linked scale; these parameters are not recoverable from our two-model aggregate table alone.

### W5: Srivastava et al. (2023)

[Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models](https://arxiv.org/pdf/2206.04615) — Section 3.1, p. 11; arXiv version 3.

Normalizes cross-task scores using task-specific low/high anchors; motivates a chance-anchored MCQ sensitivity. Does not prescribe our difficulty score or its categories; normalization does not remove topic, format or model-familiarity differences.

### W6: Rodriguez et al. (2022)

[Clustering Examples in Multi-Dataset Benchmarks with Item Response Theory](https://aclanthology.org/2022.insights-1.14/) — Insights from Negative Results in NLP, pp. 100-112.

Relevant caution: standard IRT does not automatically recover meaningful dataset differences. Supports careful interpretation and linked measurement; is not positive validation of our categorical labels.

## Interpretation for the review

Recommended wording: "When item-level difficulty estimates were unavailable, we characterized each evaluated dataset using a continuous reference-model challenge score, defined as one minus average single-agent accuracy for a fixed common model panel. Higher scores indicated greater challenge for that panel. Relative thirds were used only for descriptive presentation, with chance-normalized and held-out-reference sensitivity analyses. Published qualitative difficulty labels were retained as source-specific contextual annotations. These comparisons were exploratory and did not identify an intrinsic or causal effect of difficulty."

Do not pool question-level IRT groups and whole-dataset grades. Do not compare separately fitted IRT difficulty means across datasets without linked calibration. Difficulty-discrimination and difficulty-cost questions remain distinct. Original manuscript and formal extraction remain unchanged; table artifacts are revised.
