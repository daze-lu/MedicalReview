# Mean gains by mechanism, model and difficulty

Arithmetic means give each available framework one equal-weight contribution within a fixed study, model/team, baseline, difficulty stratum and run. They do not average across mechanism labels, models or studies, and are not pooled item accuracies or isolated component effects. Single-framework cells equal that framework's gain; two-framework means equal their medians. All gains are percentage points. The summary CSV includes both mean and median columns.

All difficulty, missingness and model-matching limitations in results.md still apply. Mechanism groups overlap. External IRT strata are exploratory; calibration independence and validity remain unestablished. ST065 additionally transfers five-option difficulty to four-option versions, has no easy items and only seven medium items, and uses one run.

## ST063: MedAgentBoard, DeepSeek-V3 zero-shot reference

| Mechanism group | Framework count | Mean easy gain | Mean medium gain | Mean hard gain |
|---|---:|---:|---:|---:|
| Debate / discussion | 3 | +0.00 | +12.96 | +4.37 |
| Role division | 3 | +0.00 | +12.96 | +4.37 |
| Verification / critique | 3 | +0.00 | +12.96 | +4.37 |
| Hierarchical coordination | 3 | +0.00 | +12.96 | +4.37 |
| Adaptive routing | 1 | -1.49 | +5.56 | -1.64 |
| Heterogeneous team (unmatched model comparator) | 1 | +0.00 | +13.85 | +3.64 |
| External retrieval | 0 confirmed | NA | NA | NA |

The first four rows contain the same three frameworks (ColaCare, MedAgent and MDAgents) and are not independent findings. Adaptive routing contains only MDAgents. The heterogeneous team is ReConcile (DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max) against a DeepSeek-only baseline; available-case counts are 63/65/55 with 17 absent logs. The homogeneous comparisons have 67/72/61 paired questions per framework. No confirmed retrieval-positive configuration is available; ColaCare retrieval activation is unclear.

## ST063: stronger-baseline sensitivity

| Mechanism group | Framework count | Mean easy gain | Mean medium gain | Mean hard gain |
|---|---:|---:|---:|---:|
| Debate / discussion | 3 | -1.49 | -3.70 | -15.30 |
| Role division | 3 | -1.49 | -3.70 | -15.30 |
| Adaptive routing | 1 | -2.99 | -11.11 | -21.31 |

Fixed reference is DeepSeek-V3 CoT plus self-consistency.

## ST065: shared debate/roles/verification/hierarchy cohort

Each model has two frameworks: MedAgents and MDAgents. Identical membership across these mechanism labels is reported once. Fixed reference is same-model zero-shot; run-0 only.

| Model | Frameworks | Mean easy gain | Mean medium gain (n=7/framework) | Mean hard gain (n=93/framework) |
|---|---:|---:|---:|---:|
| gpt-4o | 2 | NA | +64.29 | +3.76 |
| gpt-4o-mini | 2 | NA | +35.71 | -0.54 |
| o1-mini | 2 | NA | +7.14 | -6.99 |
| o3-mini | 2 | NA | +0.00 | +5.91 |
| DeepSeek-V3 | 2 | NA | +64.29 | +18.82 |

## ST041: dataset-level difficulty, separate from item strata

One framework (MedAgents) carries debate, role division, verification, hierarchy, parallel generation, self-refinement and early-stopping labels. Means across frameworks equal its own results; each source result itself averages gains over three dataset units. Common dataset ranks are based on the fixed GPT-3.5/GPT-4 zero-shot panel and have baseline-gain algebraic coupling and between-dataset confounding.

| Model | Easier datasets | Middle datasets | Harder datasets |
|---|---:|---:|---:|
| gpt-3.5 | +5.07 | +1.47 | +6.33 |
| gpt-4 | +4.43 | +4.43 | +9.50 |

Sources and provenance: results.md and the source-table fields in mechanism_framework_model_difficulty_long.csv. Re-run group_difficulty_by_mechanism.py. No manuscript or formal extraction changes.
