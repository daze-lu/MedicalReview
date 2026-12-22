# RQ3: exploratory model x framework x difficulty breakdown

Gain is MAS accuracy minus a fixed single-agent baseline, in percentage points (pp). These are descriptive reanalyses, not primary pooled review estimates or author-published difficulty-stratified results. The manuscript and formal extraction are unchanged.

## ST065: MedicalAgentsBench — same-model, same-run comparisons

Fixed baseline: zero-shot of the same model, run-0, test-hard, identical paired items and options. Every arm has 100 observed predictions. Invalid outputs count as incorrect. There are no easy items, 7 medium items and 93 hard items under the external IRT proxy. A single medium item changes the estimate by 14.29 pp. These are not 300 independent questions.

**Difficulty caveat:** exact stem and gold-answer-text identity was verified, along with all retained option texts. However, this release uses four options whereas the external IRT calibration uses five. Therefore the strata are transferred difficulty proxies, not validated difficulty labels for these exact four-option versions. Calibration-panel independence also remains unestablished.

| Model | Framework | Easy | Medium (n=7) | Hard (n=93) |
|---|---|---:|---:|---:|
| gpt-4o | MedAgents | NA | +57.14 | +7.53 |
| gpt-4o | MDAgents | NA | +71.43 | +0.00 |
| gpt-4o-mini | MedAgents | NA | +42.86 | -1.08 |
| gpt-4o-mini | MDAgents | NA | +28.57 | +0.00 |
| o1-mini | MedAgents | NA | +14.29 | -1.08 |
| o1-mini | MDAgents | NA | +0.00 | -12.90 |
| o3-mini | MedAgents | NA | +0.00 | +5.38 |
| o3-mini | MDAgents | NA | +0.00 | +6.45 |
| DeepSeek-V3 | MedAgents | NA | +71.43 | +11.83 |
| DeepSeek-V3 | MDAgents | NA | +57.14 | +25.81 |

This table is limited to two frameworks with common raw predictions across these five models. It does not establish a framework ranking, model-by-difficulty statistical interaction, repeated-run stability or equal-budget superiority.

## ST063: MedAgentBoard — all three item-level strata

The common backbone for ColaCare, MDAgents and MedAgent is DeepSeek-V3 (paper snapshot 0324; scripts/logs use deepseek-v3-ark). Exact stems, all five options and gold were verified in the preceding analysis. There are 67 easy, 72 medium and 61 hard paired items per homogeneous-model framework. Log snapshot equivalence is not independently pinned.

| Model | Framework | Baseline | Easy | Medium | Hard |
|---|---|---|---:|---:|---:|
| DeepSeek-V3 | ColaCare | SingleLLM_zero_shot | +0.00 | +16.67 | +6.56 |
| DeepSeek-V3 | MDAgents | SingleLLM_zero_shot | -1.49 | +5.56 | -1.64 |
| DeepSeek-V3 | MedAgent | SingleLLM_zero_shot | +1.49 | +16.67 | +8.20 |
| DeepSeek-V3 | ColaCare | SingleLLM_cot_sc | -1.49 | +0.00 | -13.11 |
| DeepSeek-V3 | MDAgents | SingleLLM_cot_sc | -2.99 | -11.11 | -21.31 |
| DeepSeek-V3 | MedAgent | SingleLLM_cot_sc | +0.00 | +0.00 | -11.48 |

ReConcile uses DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max, so its contrast with a DeepSeek-only baseline is not model-matched. It is preserved in the CSV with that explicit label, not grouped under DeepSeek-V3 alone. Its available logs cover 183/200 questions (63/65/55 across tiers).

## ST041: MedAgents — whole-dataset difficulty, separated by model

These are equal-weight means of gains over three dataset units per relative difficulty group, not gains for easy/medium/hard items inside a dataset. A fixed panel (GPT-3.5 and GPT-4 zero-shot-direct) defines common ranks, so the same dataset groups apply to both evaluated models. Easier: medical genetics, college biology, professional medicine. Middle: anatomy, PubMedQA, clinical knowledge. Harder: MedMCQA, MedQA, college medicine.

| Model | Framework | Easier datasets | Middle datasets | Harder datasets |
|---|---|---:|---:|---:|
| gpt-3.5 | MedAgents | +5.07 | +1.47 | +6.33 |
| gpt-4 | MedAgents | +4.43 | +4.43 | +9.50 |

These groups are relative, exploratory and based on reported evaluated subsets. PubMedQA is a secondary-tier benchmark in the review. Topic, format, subsampling and option count differ across units. Reference accuracy also appears in the gain calculation, creating algebraic coupling; the existing cross-model sensitivity in difficulty_two_level remains relevant. Item-level and dataset-level estimates must not be pooled.

## Interpretation for RQ3

Report difficulty-specific gains conditional on study, framework, backbone, baseline and evaluation set. The available strata do not support a universal rule that harder questions always receive larger gains. Separate descriptive patterns by model and framework, retain negative gains and missing strata, and distinguish external difficulty proxies from validated within-study labels. These analyses do not establish difficulty-specific cost-effectiveness.

## Sources and reproducibility

- ST065: MedicalAgentsBench, gersteinlab/MedicalAgentsBench, pinned commit 2e0ee95748523e02d15051f9fbe2961538afdd92. Source files and SHA-256 hashes are in audit.json.
- ST063: MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks; published Table 3 model note, public medagentboard/medqa/run.sh configuration, and released MedQA logs. Prior item validation: analysis/outputs/difficulty_two_level/audit.json.
- ST041 / R01838: MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning, Table 2; extraction/v2/reconciled/ST041.csv.
- External IRT: analysis/difficulty_feasibility/medqa_external_irt_provenance.json; scores grouped into full-MedQA terciles.
- Re-run: python analysis/difficulty_feasibility/analyze_model_framework_difficulty.py
