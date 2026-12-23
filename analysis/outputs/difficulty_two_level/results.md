# Exploratory analysis of the two-level difficulty definition

No manuscript, protocol, formal extraction, primary estimate or existing analysis output was changed.

## Operational definition

At sample level, use existing item labels or item-difficulty IRT scores. The present calculation uses the existing external MedQA IRT terciles; it does not establish their calibration validity or independence.

At dataset level, average single-agent reference accuracy across a fixed common reference-model panel under the same prompting configuration. Define difficulty = 100 minus average reference accuracy: lower accuracy means harder, higher accuracy means easier. Each benchmark version, split and sampled set must remain identified. Do not mix changing model panels across datasets or use MAS accuracy itself to define the difficulty groups.

The nine-dataset example uses ST041, a common panel of GPT-3.5 and GPT-4, zero-shot-direct references, equal model weights, and the same reported MedAgents system. Whole benchmark evaluations are ranked; each named MMLU subject is a separate evaluation unit. PubMedQA is secondary-tier in this review and is included here as an explicitly exploratory example. The paper reports subsampling, so these ranks describe its evaluated item sets, not all possible versions of each benchmark. Harder/middle/easier are relative thirds of these nine units, not validated absolute difficulty labels. This choice was made after prior results were available and is exploratory.

## Sample-level results: ST063 MedAgentBoard

All retained question stems, options and gold answers were checked against the IRT-linked item file (1183 log records). Common items are used separately for each system-baseline pair. Invalid predictions present in the logs count as wrong; ReConcile has 17 absent logs, so its available-case estimate cannot be treated as a full 200-item evaluation. The fixed strong reference is CoT plus self-consistency, not a winner chosen separately within each tier.

### Against the fixed zero-shot reference

| System | Paired items easy / medium / hard | Gain easy (pp) | Gain medium (pp) | Gain hard (pp) |
|---|---|---:|---:|---:|
| ColaCare | 67 / 72 / 61 | +0.00 | +16.67 | +6.56 |
| MDAgents | 67 / 72 / 61 | -1.49 | +5.56 | -1.64 |
| MedAgent | 67 / 72 / 61 | +1.49 | +16.67 | +8.20 |
| ReConcile | 63 / 65 / 55 | +0.00 | +13.85 | +3.64 |

The largest observed gains against zero-shot are on the medium tier for each of these configurations. This is a descriptive result in one study's released log sample.

### Against the fixed CoT plus self-consistency reference

| System | Paired items easy / medium / hard | Gain easy (pp) | Gain medium (pp) | Gain hard (pp) |
|---|---|---:|---:|---:|
| ColaCare | 67 / 72 / 61 | -1.49 | +0.00 | -13.11 |
| MDAgents | 67 / 72 / 61 | -2.99 | -11.11 | -21.31 |
| MedAgent | 67 / 72 / 61 | +0.00 | +0.00 | -11.48 |
| ReConcile | 63 / 65 / 55 | -1.59 | +0.00 | -16.36 |

These systems have lower relative accuracy on hard items than on easy items against this fixed strong reference in this log sample. The result is comparator-dependent: the CSV also reports zero-shot comparisons. It is not evidence of universal mechanism superiority, validated difficulty calibration, equal inference budgets, or clinical benefit.

## Dataset-level rankings: ST041 MedAgents

| Relative rank (hardest first) | Dataset | Mean reference accuracy (%) | Mean MAS accuracy (%) | Gain (pp) | Relative third |
|---:|---|---:|---:|---:|---|
| 1 | medmcqa | 62.65 | 67.05 | +4.40 | harder |
| 2 | medqa | 63.65 | 73.90 | +10.25 | harder |
| 3 | college_medicine | 69.60 | 78.70 | +9.10 | harder |
| 4 | anatomy | 70.00 | 74.35 | +4.35 | middle |
| 5 | pubmedqa | 74.95 | 74.85 | -0.10 | middle |
| 6 | clinical_knowledge | 79.75 | 84.35 | +4.60 | middle |
| 7 | medical_genetics | 82.00 | 86.00 | +4.00 | easier |
| 8 | college_biology | 82.50 | 86.40 | +3.90 | easier |
| 9 | professional_medicine | 82.70 | 89.05 | +6.35 | easier |

| Relative third | Dataset units | Mean reference accuracy (%) | Mean MAS gain (pp) |
|---|---:|---:|---:|
| harder | 3 | 65.30 | +7.92 |
| middle | 3 | 74.90 | +2.95 |
| easier | 3 | 82.40 | +4.75 |

The harder third has larger gains than the easier third in this example, but the pattern is not monotonic across thirds. This is a comparison across datasets in one study, not a causal effect of difficulty or a meta-analytic result. Topic, option count, sampling, and framework settings can also differ. Raw accuracy is not chance-normalized, so different option counts further limit interpretation.

The reference average and reported gain share baseline accuracy algebraically. Consequently, their association can be partly mechanical. A separate-reference sensitivity ranks with one model and evaluates gains with the other model:

| Difficulty reference | Evaluated model | Harder-third gain (pp) | Easier-third gain (pp) |
|---|---|---:|---:|
| gpt-3.5 | gpt-4 | +7.17 | +6.00 |
| gpt-4 | gpt-3.5 | +6.33 | +5.07 |

The two levels answer different questions and must not be pooled: item-level strata within MedQA do not identify differences between whole benchmarks. The external IRT calibration remains a limitation. Difficulty-specific cost-effectiveness has not been established by these calculations.

## Sources and reproducibility

- ST041 / R01838: MedAgents, Table 2; extraction/v2/reconciled/ST041.csv.
- ST063: MedAgentBoard released MedQA logs; medagentboard_alignment/MedAgentBoard_logs/.
- External MedQA IRT score provenance: medqa_external_irt_provenance.json; item-level strata: medagentboard_alignment/medqa_difficulty_stratification.csv.
- Re-run: python analysis/difficulty_feasibility/analyze_two_level_difficulty.py.
