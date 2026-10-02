# G0 结构编码说明 v1（plan §10.1；A-001）

**目的**：在正式提取之前，看清文献里实际出现了哪些系统结构、机制、模型、基准、基线、消融与成本信息，据此冻结 codebook（机制 flags、主对比因子、代理数档与预算档切点、规模带、评测组 EG）。同一批编码也用于计算门禁④ G1 的 P1–P5。

**铁律：只编结构，不编结果。** 不得记录任何准确率、得分、差值、排名，也不得写"哪个更好"。读到结果表时只看表头与行列结构（有哪些臂、哪些基准、哪些基线），不抄数字。**违反这一条会使 G0 失效。**

两位编码员（R-A、R-B）各自独立编码，互不可见。每篇论文输出一个 JSON 文件：`gate/G0/<RA|RB>/<study_key>.json`。

## 输出 JSON 结构

```json
{
  "study_key": "2311.10537",
  "title": "...",
  "coder": "RA",
  "paper_type": "method (proposes a MAS) | benchmark/comparison (evaluates existing MAS) | application | other",
  "eligible_signals": {"llm_mas": true, "text_medical_exam_mcq": true, "original_experiment": true, "notes": ""},
  "mas_arms": [
    {
      "name": "MedAgents (proposed)",
      "is_proposed": true,
      "n_agents": "5 | 'dynamic' | 'NR'",
      "n_rounds": "3 | 'until consensus (max k)' | 'NR'",
      "calls_per_question_reported": "number or 'NR' (only the count of LLM calls if the paper states it; NOT accuracy)",
      "calls_per_question_derivable": "yes/no + formula in words, e.g. '5 experts x 3 rounds + 1 summary'",
      "tokens_or_usd_reported": "yes/no",
      "interaction": ["debate", "discussion", "critique/review", "hierarchical aggregation", "judge", "voting only", "sequential pipeline", "other: ..."],
      "topology": "full | star | chain | tree | dynamic | other | NR",
      "context_shared": "full | summary | answer_only | NR",
      "roles": "medical specialist roles | generic functional roles (e.g. critic, planner) | none",
      "heterogeneous_models": true,
      "aggregation": "vote | judge | synthesis | rank | consensus | other | NR",
      "verifier_or_critic": true,
      "self_refine": false,
      "confidence_or_uncertainty_mechanism": false,
      "rag": {"used": false, "source": ""},
      "tools": false,
      "memory": false,
      "adaptive_routing_or_difficulty_based": false,
      "early_stopping_or_consensus_threshold": false,
      "fine_tuned_agents": false,
      "other_mechanisms": []
    }
  ],
  "control_arms": [
    {"name": "Self-consistency@5", "type": "self_consistency | majority_vote_no_interaction | single_llm_role_play | single_agent_rag | single_agent_tools | other", "k_or_samples": "5"}
  ],
  "backbones": [{"model": "GPT-4 (gpt-4-0613)", "checkpoint_stated": true, "open_weights": false, "params_stated": "NR or e.g. 70B", "moe": false, "medical_finetuned": false, "reasoning_model": false, "api_date_stated": false}],
  "benchmarks": [{"name": "MedQA", "version_or_language": "USMLE 4-option, English", "split": "test", "subset": "", "n_items": "1273 or NR", "sampling": "full | seeded subsample | unspecified subsample | NR", "seed_stated": false}],
  "baselines": {
    "single_agent_baseline_present": true,
    "types": ["zero-shot", "few-shot", "CoT", "self-consistency", "same backbone", "different backbone", "RAG single agent", "other"],
    "same_checkpoint_as_mas": "yes | no | mixed | unclear",
    "same_benchmark_split_and_items_as_mas": "yes | no | unclear",
    "baseline_numbers_run_by_authors_or_cited": "run | cited | mixed | unclear"
  },
  "ablations": {"present": true, "factors_varied": ["number of agents", "number of rounds", "mechanism component: ...", "backbone scale", "other: ..."], "one_factor_at_a_time": "yes | no | unclear"},
  "difficulty": {"stratified_results": false, "per_item_results_available": false, "difficulty_source": "dataset label | IRT/pass rate | author-defined | NR"},
  "uncertainty": {"repeated_runs": "number or NR", "sd_ci_or_test_reported": false},
  "availability": {"code": false, "prompts": false, "predictions": false},
  "notes": "free text, structural observations only"
}
```

## 编码细则

- 有多个 MAS 臂时，**每个 MAS 臂一项**（包括论文提出的方法，以及它比较的其他 MAS 框架）。
- 布尔字段不确定时写 `"unclear"`。数字没有报告写 `"NR"`，不要推测；但"可推算"一栏请按架构描述写出推算式。
- 只依据论文正文、表格、附录，不查外部资料。
- 每个判断都应能在原文中找到依据；关键判断可以在 `notes` 里写出节号或表号。
- 输出必须是合法 JSON（UTF-8）。
