# RQ3: difficulty profiles grouped by mechanism, model and study

These are exploratory reanalyses of released predictions, with external difficulty proxies. They do not replace the review's primary synthesis or imply that the papers published these strata. The manuscript is unchanged.

## Grouping and interpretation

Apply multiple mechanism labels to each study-specific framework implementation. Retain study, backbone/team, baseline, difficulty definition and run. Never pool item-level and dataset-level difficulty, or model-matched and heterogeneous/unmatched comparisons. Unknown coding remains unknown. Do not infer adaptive routing from a framework name.

Each cluster cell is the median of the available framework-specific gains (MAS minus baseline, pp). It is a descriptive framework median, not a pooled accuracy, an independent study estimate or the effect of adding a component. Frameworks often share questions and baselines; their item counts are not added.

## ST063: MedAgentBoard, item-level external IRT terciles

Fixed zero-shot DeepSeek-V3 reference. Homogeneous-model comparisons have 67/72/61 easy/medium/hard paired questions per framework. Mechanism labels come from the study-specific extraction. Exact question, five-option and gold identity was checked in the preceding analysis. External calibration validity and panel independence remain unresolved.

| Mechanism group | Frameworks | Easy | Medium | Hard |
|---|---|---:|---:|---:|
| Debate / discussion | ColaCare;MDAgents;MedAgent | +0.00 | +16.67 | +6.56 |
| Role division | ColaCare;MDAgents;MedAgent | +0.00 | +16.67 | +6.56 |
| Verification / critique | ColaCare;MDAgents;MedAgent | +0.00 | +16.67 | +6.56 |
| Hierarchical coordination | ColaCare;MDAgents;MedAgent | +0.00 | +16.67 | +6.56 |
| Adaptive routing | MDAgents | -1.49 | +5.56 | -1.64 |
| Heterogeneous teams (unmatched comparator) | ReConcile | +0.00 | +13.85 | +3.64 |

The first four groups contain the same three frameworks, so their identical estimates are the same observations repeated under overlapping labels. They do not show that debate, roles, verification and hierarchy have equal effects. Adaptive routing contains only MDAgents. ReConcile uses DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max versus a DeepSeek-only baseline; its gain includes model-composition differences. Its available-case counts are 63/65/55 (183 total, 17 missing logs). Do not compare it as a model-matched mechanism effect.

Retrieval: no confirmed retrieval-positive item-stratified framework is available in these inputs. ColaCare retrieval is explicitly unclear in ST063. This is missing evidence, not a zero gain, and context sharing is not external retrieval.

### Fixed stronger-baseline sensitivity

| Mechanism group | Baseline | Easy | Medium | Hard |
|---|---|---:|---:|---:|
| Debate / discussion | DeepSeek-V3 CoT plus self-consistency | -1.49 | +0.00 | -13.11 |
| Role division | DeepSeek-V3 CoT plus self-consistency | -1.49 | +0.00 | -13.11 |
| Adaptive routing | DeepSeek-V3 CoT plus self-consistency | -2.99 | -11.11 | -21.31 |

Baseline choice materially changes the apparent gain; zero-shot improvements do not establish superiority over strong single-agent inference.

## ST065: MedicalAgentsBench, retain model-specific profiles

MedAgents and MDAgents both carry debate, role division, verification, hierarchy and parallel-generation labels. All five labels therefore select the same two-framework cohort within each model. The table below is reported once for this common cohort. MDAgents in this benchmark is coded as a fixed-role reimplementation, not adaptive routing.

| Model | Easy | Medium (7 questions/framework) | Hard (93 questions/framework) |
|---|---:|---:|---:|
| gpt-4o | NA | +64.29 | +3.76 |
| gpt-4o-mini | NA | +35.71 | -0.54 |
| o1-mini | NA | +7.14 | -6.99 |
| o3-mini | NA | +0.00 | +5.91 |
| DeepSeek-V3 | NA | +64.29 | +18.82 |

These are equal-framework medians of same-model, same-run (run-0), common-question gains. There are no easy items; NA is not zero. Only seven medium questions make that stratum highly unstable. ASTRAL difficulty is transferred from five-option MedQA to these four-option versions after stem, retained options and gold-answer-text validation, so its validity for these versions is unestablished. The selected hard subset does not represent the full MedQA distribution. Invalid predictions are retained as incorrect. Repeated-run stability and cost-effectiveness have not been assessed. DeepSeek-V3 extends the extracted model coverage using raw predictions; its structural tags are inherited from the same framework implementations coded for four other models.

## ST041: whole-dataset difficulty, kept separate

MedAgents carries debate, role division, verification, hierarchy, parallel generation, self-refinement and early-stopping labels. Here every group contains one framework; repeating its estimates does not provide seven independent mechanism findings.

| Model | Easier dataset units | Middle dataset units | Harder dataset units |
|---|---:|---:|---:|
| gpt-3.5 | +5.07 | +1.47 | +6.33 |
| gpt-4 | +4.43 | +4.43 | +9.50 |

Each source estimate averages gains over three dataset units; common ranks are based on the fixed GPT-3.5/GPT-4 baseline panel. These are relative exploratory groups of evaluated subsets. PubMedQA is secondary-tier. Baseline accuracy also appears in the gain calculation, producing algebraic coupling, and topic/format/option-count differences remain confounded. This answers a between-dataset question, not the item-difficulty question.

## Supported answer

Mechanism-labelled difficulty profiles can be described, but the current data do not identify which mechanism benefits most from difficulty. The same components frequently co-occur, model-specific profiles differ, and the comparator changes the gains. In ST063, medium-tier gains are largest against zero-shot for the matched framework cohort; in ST065 the pattern depends on the model. Retrieval-specific difficulty effects are unavailable; heterogeneous-team results are not model-matched.

## Sources and files

- Mechanism flags: extraction/v2/reconciled/ST041.csv, ST063.csv and ST065.csv, using each study's MedQA implementation.
- Input accuracy tables and validation provenance: analysis/outputs/difficulty_model_framework/ and analysis/outputs/difficulty_two_level/.
- ST041: MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning.
- ST063: MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks.
- ST065: MedicalAgentsBench; pinned raw-prediction provenance is in difficulty_model_framework/audit.json.
- study_specific_mechanism_mapping.csv: TRUE/FALSE/unclear coding and supporting extraction model IDs.
- mechanism_framework_model_difficulty_long.csv: source-level framework gains repeated only under confirmed labels.
- mechanism_model_difficulty_summary.csv: model- and baseline-specific framework medians, ranges and counts.
- mechanism_coverage.csv: item-stratified coverage and unmatched-team status.
- Re-run: python analysis/difficulty_feasibility/group_difficulty_by_mechanism.py
