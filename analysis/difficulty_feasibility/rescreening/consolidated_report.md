# 重筛判定汇总（供 ARB 审阅）

verdict 文件: 7 份，共 1109 行判定

## 计数

| verdict | n |
|---|---|
| include | 18 |
| include_preprint_only_for_S8 | 30 |
| uncertain | 113 |
| exclude | 948 |
| 其他/空 | 0 |

## 清单 1：建议新纳入（11 条唯一研究，未匹配到现有 study_groups；同研究多记录已合并，发表版为主报告）

| rid(s) | title | slice | confidence | 关键证据 |
|---|---|---|---|---|
| AX2405.07960 | AgentClinic: a multimodal agent benchmark to evaluate AI in simulated clinical e | verdict1 | high | MAS: LLM-powered Patient/Measurement/Doctor/Moderator agents (Appendix A.1) exchange dialogue before diagnosis; Appendix |
| PM42045532 | AgentClinic: a multimodal benchmark for tool-using clinical AI agents. | verdict1 | high | MAS: LLM-powered Patient/Measurement/Doctor/Moderator agents exchange dialogue before diagnosis; Appendix F.4 compares M |
| AX2604.09482 | Process Reward Agents for Steering Knowledge-Intensive Reasoning | verdict1 | high | MAS: PRA (process reward agent) interacts with a frozen policy model online - observes current reasoning trace, decides  |
| AX2609.02191 | Examining the Vulnerability of Multi-Agent Medical Systems to Human Intervention | verdict1 | medium | MAS: five-agent medical framework on GPT-4.1 - Patient, Doctor, Specialist, Measurement, Priming agents; 'each agent com |
| AX2401.15269 | Improving Medical Reasoning through Retrieval and Self-Reflection with Retrieval | verdict3a | medium | Self-BioRAG (ISMB 2024): framework with separate Critic Language Model and Generator Language Model components; critic a |
| AX2607.17266 | Debate-on-Graph: Reliable and Adaptive Reasoning of Large Language Model on Unce | verdict3b | high | Full text Sec 4.2: Multi-Agent Debate with four roles (Proponent, Challenger, Decision-Making, Judge) exchanging content |
| AX2605.06028 | Multi-agent decision making: A Blackwell's informativeness approach | verdict3b | medium | Full text Sec 5 Experiments: MA-PoP pools per-agent posteriors (product-of-posteriors estimator) BEFORE final answer; si |
| AX2508.12393 | MedKGent: A Large Language Model Agent Framework for Constructing Temporally Evo | verdict4 | medium | MedKGent (accepted npj Digital Medicine): LLM-agent framework with Extractor Agent + Constructor Agent building temporal |
| AX2604.10389 | BLUEmed: Retrieval-Augmented Multi-Agent Debate for Clinical Error Detection | verdict7b | high | Full text (arxiv.org/html/2604.10389): BLUEmed = 2 domain-expert agents + Adjudicator Judge debate with hybrid RAG; eval |
| AX2608.03648 | Group Perspective Matters: Regulating Debate Relationships Can Mitigate Blind Co | verdict7b | high | Full text (arxiv.org/html/2608.03648): DEAR regulates debate relationships among multiple agents; QA tasks include MMLU_ |
| AX2601.02854 | M3MAD-Bench: Multi-Dimensional Evaluation of Multi-Agent Debate Across Domains a | verdict7b | high | Full text (arxiv.org/html/2601.02854): MAD evaluation benchmark; Medicine domain = MedMCQA + MedQA (text MCQ); tables gi |

## 疑似重复对（ARB 人工合并候选，未自动合并；内容词 Jaccard ≥ 0.40）

| rid 1 | rid 2 | Jaccard | 标题 1 | 标题 2 |
|---|---|---|---|---|
| AX2405.07960 | PM42045532 | 0.42 | AgentClinic: a multimodal agent benchmark to evaluate AI in  | AgentClinic: a multimodal benchmark for tool-using clinical  |
| AX2604.06180 | AX2604.06180 | 1.00 | MedRoute: RL-Based Dynamic Specialist Routing in Multi-Agent | MedRoute: RL-Based Dynamic Specialist Routing in Multi-Agent |

## 清单 2：纳入判定但已有研究覆盖（7 条，去重候选——发表版为主报告）

| rid | title | 匹配的现有研究 | slice |
|---|---|---|---|
| PM42583150 | Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration. | ST002 (ratio 1.00) | verdict1 |
| AX2604.17148 | Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration | ST002 (ratio 1.00) | verdict1 |
| AX2502.11271 | OctoTools: An Agentic Framework with Extensible Tools for Complex Reasoning | ST040 (ratio 1.00) | verdict1 |
| AX2511.06727 | S-DAG: A Subject-Based Directed Acyclic Graph for Multi-Agent Heterogeneous Reas | ST056 (ratio 1.00) | verdict1 |
| AX2503.05641 | Skill-Based Mixture-of-Experts: Adaptive Routing for Heterogeneous Reasoning via | ST079 (ratio 1.00) | verdict1 |
| AX2608.19029 | Adaptive Memory and Reflection Multi-Agent System for Medical Question Answering | ST092 (ratio 1.00) | verdict1 |
| AX2511.11306 | iMAD: Intelligent Multi-Agent Debate for Efficient and Accurate LLM Inference | ST121 (ratio 1.00) | verdict3b |

## 清单 3：仅预印本 → S8（29 条唯一研究，D-040 口径）

| rid(s) | title | 匹配现有研究? | slice | 关键证据 |
|---|---|---|---|---|
| AX2303.17071 | DERA: Enhancing Large Language Model Completions with Dialog-Enabled Resolving A | ST066 (ratio 1.00) | verdict1 | 2-agent dialogue (Researcher + Decider): 'discussion between two agent types - a Researcher, who pro |
| AX2405.02957 | Agent Hospital: A Simulacrum of Hospital with Evolvable Medical Agents | ST025 (ratio 1.00) | verdict1 | MAS: all patients, nurses, doctors are LLM-powered autonomous agents exchanging information (triage  |
| AX2509.24107 | Fathom-DeepResearch: Unlocking Long Horizon Information Retrieval and Synthesis  | 否 | verdict1 | MAS: agentic system composed of two specialized models - Fathom-Search-4B (multi-turn web search/rea |
| AX2606.00405 | From Talking Words to Sharing Thoughts: Scalable Multi-LLM Aggregation via Struc | ST031 (ratio 1.00) | verdict1 | MAS-relevant: multiple LLMs as variable nodes in a bipartite factor graph; check nodes assess consis |
| AX2609.01045 | AgentFactory: Towards Automated Agentic System Design and Optimization | ST090 (ratio 1.00) | verdict1 | MAS-relevant: framework jointly optimizing foundation models + workflow structures of agentic system |
| AX2410.23526 | LEAF: Learning and Evaluation Augmented by Fact-Checking to Improve Factualness  | 否 | verdict3a | LEAF: sentence-level fact-checking stage decomposes each response and computes fact-check scores; Me |
| AX2605.10064 | MAGE: Multi-Agent Self-Evolution with Co-Evolutionary Knowledge Graphs | ST033 (ratio 1.00) | verdict3b | Full text: 'Multi-Agent Graph-guided Evolution' framework with six-agent role/tier assignment (Appen |
| AX2606.25338 | Hybrid-IR: Dual-Path Hybrid Retrieval with Iterative Reasoning for Complex Medic | 否 | verdict3b | Full text: dual-path (graph-based exploration + dense semantic matching, RRF-fused) retrieval with i |
| AX2603.00460 | MED-COPILOT: A Medical Assistant Powered by GraphRAG and Similar Patient Case Re | 否 | verdict3b | Full text: framework aggregates two evidence streams (GraphRAG guideline communities + similar-patie |
| AX2601.09280 | ReGraM: Region-First Knowledge Graph Reasoning for Medical Question Answering | 否 | verdict3b | Full text: pipeline with Region Selector, multi-hop decomposition, Answer Synthesizer, and a Reviewe |
| AX2601.18496 | DEEPMED: Building a Medical DeepResearch Agent via Multi-hop Med-Search Data and | 否 | verdict3b | Full text Sec 5.1: evaluated on seven plain-text medical datasets (HLE-Med, MedXpert, MMLU-Pro-Med,  |
| AX2601.19921 | Demystifying Multi-Agent Debate: The Role of Confidence and Diversity | 否 | verdict3b | Full text: diversity-aware initialization + confidence-modulated MAD; Table 1 reports accuracy acros |
| AX2603.20640 | Hear Both Sides: Efficient Multi-Agent Debate via Diversity-Aware Message Retent | 否 | verdict3b | Full text: diversity-aware message retention for efficient MAD; six benchmark datasets incl. 'Factua |
| AX2505.19538 | DoctorRAG: Medical RAG Fusing Knowledge with Patient Analogy through Textual Gra | ST095 (ratio 1.00) | verdict4 | DoctorRAG: multi-agent Med-TextGrad (context + patient optimizers) iteratively refining medical answ |
| AX2604.06180 + AX2604.06180 | MedRoute: RL-Based Dynamic Specialist Routing in Multi-Agent Medical Diagnosis | ST093 (ratio 1.00) | verdict4 | MedRoute: RL-based dynamic specialist routing in multi-agent medical diagnosis (collaborative specia |
| AX2305.14325 | Improving Factuality and Reasoning in Language Models through Multiagent Debate | 否 | verdict7a | MAS: multiple LLM instances (personas: professor, doctor, mathematician) propose and debate response |
| AX2503.16874 | MARS: Multi-Agent Adaptive Reasoning with Socratic Guidance for Automated Prompt | 否 | verdict7a | MAS: MARS - five complementary agents with Socratic guidance for automated prompt optimization. MCQ  |
| AX2508.17536 | Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Mode | 否 | verdict7a | MAS: decomposes MAD into Majority Voting + inter-agent Debate; multiple agent configurations. MCQ be |
| AX2509.20502 | MARS: toward more efficient multi-agent collaboration for LLM reasoning | 否 | verdict7a | MAS: MARS (Multi-Agent Review System) - role-based multi-agent collaboration inspired by peer review |
| AX2510.07517 | When Identity Skews Debate: Anonymization for Bias-Reduced Multi-Agent Reasoning | 否 | verdict7a | MAS: identity-bias framework for multi-agent debate; two-agent standard debate + Response Anonymizat |
| AX2601.22297 | Learning from Self-Debate: Preparing Reasoning Models for Multi-Agent Debate | 否 | verdict7a | MAS: Self-Debate RL (SDRL) - training framework where a model learns from self-debate to synthesize  |
| AX2601.22964 | EvoClinician: A Self-Evolving Agent for Multi-Turn Medical Diagnosis via Test-Ti | 否 | verdict7a | MAS: EvoClinician self-evolving agent driven by internal multi-agent Diagnose-Grade-Evolve loop; Med |
| AX2602.07905 | MedCoG: Maximizing LLM Inference Density in Medical Reasoning via Meta-Cognitive | 否 | verdict7a | MAS: MedCoG = Meta-Cognition Regulator (Monitoring/Planning/Evaluating) + Executor with strategy poo |
| AX2603.02216 | ATPO: Adaptive Tree Policy Optimization for Multi-Turn Medical Dialogue | 否 | verdict7a | MAS: multi-turn clinical case reasoning environment with two LLM-based agents (User Simulator + Assi |
| AX2603.06801 | Breaking the Martingale Curse: Multi-Agent Debate via Asymmetric Cognitive Poten | ST112 (ratio 1.00) | verdict7a | MAS: AceMAD - multi-agent debate via asymmetric cognitive potential energy; heterogeneous LLMs, pers |
| AX2605.15706 | Differentiable Mixture-of-Agents Incentivizes Swarm Intelligence of Large Langua | 否 | verdict7b | Full text (arxiv.org/html/2605.15706): Differentiable Mixture-of-Agents (RNN-Router over agent pool, |
| AX2608.07418 | ResidencyRL: Reinforcement Learning in Simulated Clinical Environments | 否 | verdict7b | Full text (arxiv.org/html/2608.07418): ResidencyRL pairs a policy (doctor) agent with an LLM-driven  |
| AX2608.27338 | One Model, Many Minds: Unlocking Multi-Agent Synergy in a Single Agent via Mixtu | ST102 (ratio 1.00) | verdict7b | Full text (arxiv.org/html/2608.27338): Mixture-of-Roles internalizes multi-agent synergy inside one  |
| AX2608.29528 | MedCache: Efficient and Temporally Valid Memory for Longitudinal Clinical Agents | 否 | verdict7b | Full text (arxiv.org/html/2608.29528): LEMMA-Bench = 188 multiple-choice questions from 91 MIMIC-IV  |

## 清单 4：待定，需 ARB 裁定（113 条）

| rid | title | slice | 待定原因/翻转条件 |
|---|---|---|---|
| AX2309.13007 | ReConcile: Round-Table Conference Improves Reasoning via Consensus amo | verdict7a | Strong MAS + MCQ signal but zero medical evaluation - exclude candidate unless S8 counts non-medical MCQ reasoning. |
| AX2405.14751 | AGILE: A Novel Reinforcement Learning Framework of LLM Agents | verdict7 | Why excluded despite medical signal: S3 reviewers judged the architecture single-agent (X1) - full-text verification confirms the factual ba |
| AX2406.04692 | Mixture-of-Agents Enhances Large Language Model Capabilities | verdict7a | Canonical general MAS framework; medical MCQ evaluation absent. |
| AX2406.11776 | Improving Multi-Agent Debate with Sparse Communication Topology | verdict7a | General MAD variant; medical evaluation absent. |
| AX2406.12374 | Problem-Solving in Language Model Networks | verdict7a | MAS + MCQ signal present but evaluated domain is mathematics, not medical. |
| AX2407.10718 | Sibyl: Simple yet Effective Agent Framework for Complex Real-world Rea | verdict7a | General agent framework; medical evaluation absent. |
| AX2407.18521 | Patched MOA: optimizing inference for diverse software development tas | verdict7b | MAS-plausible (MoA) but software-domain evaluation; no medical MCQ benchmark identified. Full text inaccessible (fetch failed) -> uncertain  |
| AX2407.21051 | An Active Inference Strategy for Prompting Reliable Responses from Lar | verdict4 | MAS criterion likely met; verify if any MCQ benchmark |
| AX2409.11527 | Improving LLM Reasoning with Multi-Agent Tree-of-Thought Validator Age | verdict7a | MAS design clear; evaluation is arithmetic-only. |
| AX2409.18924 | Simulated patient systems powered by large language model-based AI age | verdict3a | criteria 1/3/4 clearly met (MAS + ablation + extractable accuracy + comparison); criterion 2 unconfirmed - custom factoid EHR-based QA rated |
| AX2410.19000 | Make LLMs better zero-shot reasoners: Structure-orientated autonomous  | verdict3a | MAS met (criteria 1/3/4); medical coverage only via MMLU Biology domain (medical-adjacent MCQ subset; Physics non-medical); no dedicated med |
| AX2410.22932 | Multi-Agent Large Language Models for Conversational Task-Solving | verdict7a | Solid MAS study with MCQ tasks, but no medical exam benchmark in the evaluated set. |
| AX2411.03284 | SMoA: Improving Multi-agent Large Language Models with Sparse Mixture- | verdict7a | General MAS framework; medical MCQ evaluation not found in full text - if S8 accepts generic benchmarks covering medical subjects, could be  |
| AX2412.12475 | RareAgents: Autonomous Multi-disciplinary Team for Rare Disease Diagno | verdict3a | criteria 1/3/4 met; criterion 2 judgement call - tasks are open profile-based clinical reasoning (ranked DDx, medication lists), objective a |
| AX2501.09484 | Exploring the Inquiry-Diagnosis Relationship with Advanced Patient Sim | verdict4 | Verify MCQ benchmark; MAS criterion borderline |
| AX2503.17509 | Follow-up Question Generation For Enhanced Patient-Provider Conversati | verdict4 | MAS criterion likely met; verify MCQ benchmark |
| AX2503.21720 | Collab: Controlled Decoding using Mixture of Agents for LLM Alignment | verdict7a | Full text inaccessible - uncertain per method rule 3; abstract shows general alignment focus, no medical benchmark mentioned. |
| AX2504.03699 | Enhancing Clinical Decision-Making: Integrating Multi-Agent Systems wi | verdict4 | MAS criterion met; extractable numbers; verify MCQ benchmark |
| AX2504.11301 | Learning to Be A Doctor: Searching for Effective Medical Agent Archite | verdict4 | Verify benchmark; MAS borderline |
| AX2505.24442 | RMoA: Optimizing Mixture-of-Agents through Diversity Maximization and  | verdict7a | General MAS framework; medical evaluation only implicit through MMLU-redux subject mix. |
| AX2506.06574 | The Optimization Paradox in Clinical AI Multi-Agent Systems | verdict4 | MAS criterion met; extractable numbers; verify MCQ benchmark |
| AX2507.03928 | CortexDebate: Debating Sparsely and Equally for Multi-Agent Debate | verdict7a | Strong general-MAD signal; medical coverage only implicit via MMLU subject mix - same treatment as other generic-MMLU entries. |
| AX2507.05755 | An autonomous agent for auditing and improving the reliability of clin | verdict4 | Verify benchmark; MAS borderline |
| AX2507.22504 | Collaborative Medical Triage under Uncertainty: A Multi-Agent Dynamic  | verdict4 | Verify exam-style/MCQ; possible duplicate/related of AX2511.01445 (same 3 agents, same dataset) |
| AX2508.11567 | AgentMental: An Interactive Multi-Agent Framework for Explainable and  | verdict4 | MAS criterion met; verify MCQ benchmark |
| AX2509.11078 | Patient-Zero: Scaling Synthetic Patient Agents to Real-World Distribut | verdict1 | Uncertain: qualifies as medical MCQ-adjacent (downstream training gains) but MAS contribution not clearly separable; MCQ accuracy is a downs |
| AX2509.14034 | Enhancing Multi-Agent Debate System Performance via Confidence Express | verdict7a | General MAD framework; MMLU includes medical subjects but no medical-subset results isolated. |
| AX2509.16839 | Roundtable Policy: Confidence-Weighted-Consensus Aggregation Improves  | verdict7a | MAS contribution clear; biology tasks are closest to medical but no exam-style MCQ medical benchmark found. |
| AX2509.18167 | SIRAG: Towards Stable and Interpretable RAG with A Process-Supervised  | verdict3b | Cannot verify medical MCQ benchmark from accessible full text. If SIRAG evaluates on MedQA/MMLU-medical MCQs it would qualify; needs manual  |
| AX2509.24958 | The Dialogue That Heals: A Comprehensive Evaluation of Doctor Agents'  | verdict4 | MAS borderline (simulator/judge); Diagnostic Judge scores after answers (boundary rule: judge alone not MAS); verify MCQ |
| AX2510.07748 | Haibu Mathematical-Medical Intelligent Agent:Enhancing Large Language  | verdict4 | Verify benchmark; MAS borderline |
| AX2510.12697 | Multi-Agent Debate for LLM Judges with Adaptive Stability Detection | verdict7a | MAS contribution clear; medical task link is illustrative only - exclude candidate if S8 requires an actual medical benchmark. |
| AX2510.18297 | From Retrieval to Generation: Unifying External and Parametric Knowled | verdict3b | Medical MCQ benchmarks + baseline/ablation confirmed; MAS status hinges on whether two cooperating LLM modules (generator producing backgrou |
| AX2510.23995 | M-Eval: A Heterogeneity-Based Framework for Multi-evidence Validation  | verdict4 | Verify MCQ benchmark; MAS borderline |
| AX2511.01445 | From Passive to Proactive: A Hierarchical Multi-Agent Framework for Au | verdict4 | Verify exam-style/MCQ; related/possible duplicate of AX2507.22504 |
| AX2511.11040 | Key Decision-Makers in Multi-Agent Debates: Who Holds the Power? | verdict7a | General MAD framework; medical evaluation absent - uncertain only because MAS signal is strong and domain coverage was not exhaustively chec |
| AX2512.13297 | MedInsightBench: Evaluating Medical Analytics Agents Through Multi-Ste | verdict4 | Verify whether the 3 modules count as MAS and whether benchmark includes MCQ; multimodal insight-discovery primary |
| AX2601.00290 | ClinicalReTrial: Clinical Trial Redesign with Self-Evolving Agents | verdict4 | MAS criterion met; extractable numbers; verify MCQ benchmark |
| AX2601.02814 | Causal-Enhanced AI Agents for Medical Research Screening | verdict4 | Medical task = research-abstract screening, not exam MCQ; MAS unclear (single causal-RAG system with KG, no 2+ agent content exchange); extr |
| AX2601.02814 | Causal-Enhanced AI Agents for Medical Research Screening | verdict7b | Medical + extractable numbers + baseline; but screening categorization is not exam-style MCQ and the system is a single RAG agent (no >=2 co |
| AX2601.05746 | DynaDebate: Breaking Homogeneity in Multi-Agent Debate with Dynamic Pa | verdict7a | General MAS debate framework; MMLU covers medical subjects but medical subsets not isolated. |
| AX2601.10020 | EHRNavigator: A Multi-Agent System for Patient-Level Clinical Question | verdict3b | MAS criterion met per abstract, but cannot confirm a TEXT-BASED MEDICAL EXAM MCQ benchmark (MedQA/MMLU-med etc.) vs EHR-grounded QA; public  |
| AX2601.17173 | Beyond Factual QA: Mentorship-Oriented Question Answering over Long-Fo | verdict3b | Architecture comparison (single vs multi-agent) is review-relevant, but abstract shows education/career-guidance domain; medical task and MC |
| AX2601.22964 | EvoClinician: A Self-Evolving Agent for Multi-Turn Medical Diagnosis v | verdict4 | MAS criterion met; verify whether Med-Inquire has MCQ component or convertible diagnostic accuracy |
| AX2602.00953 | SAGE: Agentic Framework for Interpretable and Clinically Translatable  | verdict4 | Verify MCQ benchmark; MAS criterion met |
| AX2602.05176 | Among Us: Measuring and Mitigating Malicious Contributions in Model Co | verdict7a | General model-collaboration MAS safety study; MMLU-redux includes medical subjects but medical results not isolated. |
| AX2602.05374 | Cross-Lingual Empirical Evaluation of Large Language Models for Arabic | verdict3b | Medical MCQ + extractable accuracy confirmed; MAS criterion unmet on visible evidence (single-model empirical evaluation study, HeaLing-EACL |
| AX2602.07905 | MedCoG: Maximizing LLM Inference Density in Medical Reasoning via Meta | verdict4 | Verify whether Regulator and Executor are distinct agents/LLMs; if 2 agents, MAS met; benchmarks are MCQ; venue ICML 2026 |
| AX2602.18773 | LAMMI-Pathology: A Tool-Centric Bottom-Up LVLM-Agent Framework for Mol | verdict4 | MAS present (component agents + top-level planner); pathology domain (likely image/multimodal); abstract states no text exam MCQ benchmark a |
| AX2603.02216 | ATPO: Adaptive Tree Policy Optimization for Multi-Turn Medical Dialogu | verdict4 | MAS borderline (RL training algorithm, single policy agent); medical MCQ benchmarks clear; verify MAS framing |
| AX2603.14771 | OpenHospital: A Thing-in-itself Arena for Evolving and Benchmarking LL | verdict4 | Verify MCQ benchmark; MAS criterion met; extractable metrics; diagnostic accuracy is correctness vs ground truth (not stated MCQ) |
| AX2603.20215 | Multi-Agent Debate with Memory Masking | verdict7a | General MAD framework; medical evaluation absent. |
| AX2603.22767 | Can LLM Agents Generate Real-World Evidence? Evaluating Observational  | verdict4 | Verify MCQ benchmark; MAS borderline; extractable task-success numbers |
| AX2603.23520 | From Physician Expertise to Clinical Agents: Preserving, Standardizing | verdict3b | Medical clinical-agents framework confirmed, but MCQ benchmark evaluation and multi-agent information exchange unverified (full text inacces |
| AX2603.24649 | MedOpenClaw and MedFlowBench: Auditing Medical Agents in Full-Study Wo | verdict4 | Image primary (radiology studies + whole-slide pathology) -> X1 likely; text task answers + structured evidence exist but no objective exam  |
| AX2603.29709 | Symphony for Medical Coding: A Next-Generation Agentic System for Scal | verdict4 | Verify MAS structure and benchmark format; medical-coding tasks |
| AX2603.29709 | Symphony for Medical Coding: A Next-Generation Agentic System for Scal | verdict7b | Staged agents (crit1 plausible) and accuracy outcomes (crit3) present; medical coding classification is not exam-style MCQ (crit2 unmet as s |
| AX2604.05051 | This Treatment Works, Right? Evaluating LLM Sensitivity to Patient Que | verdict3b | Medical QA evaluation with (likely) MCQ-style items and numeric outcomes, but no MAS component visible -> probably exclude (X3/MAS) unless a |
| AX2604.05116 | Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequentia | verdict4 | Verify MCQ benchmark; MAS borderline (planning/diagnostic agents); extractable accuracy |
| AX2604.08927 | Beyond the Individual: Virtualizing Multi-Disciplinary Reasoning for C | verdict4 | Verify MCQ benchmark; MAS criterion met; extractable numbers; venue ACL 2026 Findings (verify) |
| AX2604.08927 | Beyond the Individual: Virtualizing Multi-Disciplinary Reasoning for C | verdict7b | Crit1/3/4/6 clearly met; open question: whether ClinicalBench contains text-based exam-style MCQ items (criterion 2). Diagnostic-accuracy ev |
| AX2604.10389 | BLUEmed: Retrieval-Augmented Multi-Agent Debate for Clinical Error Det | verdict4 | Verify MCQ benchmark; MAS criterion met; extractable numbers; peer-reviewed ICHI 2026 |
| AX2604.10535 | Evaluating Small Open LLMs for Medical Question Answering: A Practical | verdict3b | Medical MCQ benchmarks + metrics confirmed; MAS unverified. Ensemble/aggregation of multiple small models could count as aggregation if mode |
| AX2604.12196 | Beyond Majority Voting: Efficient Best-Of-N with Radial Consensus Scor | verdict3b | MAS enhancement (MAD) + MCQ outcomes present; medical criterion hinges on whether MMLU-Pro medical subjects count and are separable. If per- |
| AX2604.15456 | DeepER-Med: Advancing Deep Evidence-Based Research in Medicine Through | verdict1 | No venue found (preprint). Uncertain: agentic MAS contribution real, but MCQ-format benchmark evidence thin - binary-choice evaluation may p |
| AX2604.16333 | A Discordance-Aware Multimodal Framework with Multi-Agent Clinical Rea | verdict4 | Verify MCQ benchmark; MAS borderline; multimodal |
| AX2605.02943 | Healthcare AI GYM for Medical Agents | verdict4 | Verify MAS framing and benchmark composition; RL training environment |
| AX2605.02943 | Healthcare AI GYM for Medical Agents | verdict7b | Strong medical MCQ evaluation (crit2/3/4) but the studied system is a single tool-using agent trained with RL; no >=2 content-exchanging age |
| AX2605.11814 | MedMemoryBench: Benchmarking Agent Memory in Personalized Healthcare | verdict7b | Medical + agent comparison signals present, but no text medical MCQ benchmark identified in available text; evaluation appears trajectory/ru |
| AX2605.13542 | RealICU: Do LLM Agents Understand Long-Context ICU Data? A Benchmark B | verdict7b | MAS + medical + baselines/ablations met; tasks are open/semantic-matching rather than objective MCQ, though MedQA/PubMedQA cited as related  |
| AX2605.26691 | Mind the Tool Failures: Achieving Synergistic Tool Gains for Medical A | verdict4 | Verify the 7 medical benchmarks (MCQ?) and whether tool-aggregation/override counts as MAS; RL method |
| AX2605.27082 | Can Broad Biomedical Knowledge be Contextualized into Scenario-Grounde | verdict4 | Verify MCQ benchmark; MAS borderline; outcomes are subgroup/proposition quality, not exam accuracy |
| AX2606.01094 | CAREAgent: Clinical Agent with Structured Reasoning and Tool-Integrate | verdict4 | Verify benchmark format; MAS comparison interpretable (single-agent vs multi-agent baselines) |
| AX2606.01094 | CAREAgent: Clinical Agent with Structured Reasoning and Tool-Integrate | verdict7b | MAS comparison and extractable outcomes met; criterion 2 open: tasks are clinical order generation / end-to-end clinical scenarios, no expli |
| AX2606.03399 | Selective Token-Level Cryptographic Redaction for Privacy-Preserving C | verdict3b | Medical MCQ evaluation confirmed (MedQA/MedMCQA/MMLU/USMLE keywords present), but contribution is a privacy redaction pipeline, not an MAS - |
| AX2606.05510 | Severity-Aware Curriculum Learning with Multi-Model Response Selection | verdict4 | Verify whether MAQA is MCQ-format and whether BERTScore-based selection counts as MAS aggregation; primary outcome is BERTScore (generation  |
| AX2606.09365 | Experience Makes Skillful: Enabling Generalizable Medical Agent Reason | verdict7b | Medical MCQ-capable benchmarks present (MedXpertQA-Text, exact-match accuracy) and ablations, but the system is a single agent with memory ( |
| AX2606.18203 | RubricsTree: Scalable and Evolving Open-Ended Evaluation of Personal H | verdict7b | Medical + agent evaluation; primary outcome is open-ended rubric scoring rather than objective MCQ accuracy. Uncertain (X2 vs include depend |
| AX2606.20663 | DrugBench: Evaluating AI Control Protocols for Medication Harm Mitigat | verdict4 | Verify MAS framing; control protocols; HealthBench-derived conversations |
| AX2606.20663 | DrugBench: Evaluating AI Control Protocols for Medication Harm Mitigat | verdict7b | Medical QA-adjacent with extractable metrics; but conversations are open-ended (rubric/LLM-judge scored), MedQA/MedMCQA/PubMedQA only cited  |
| AX2606.23301 | EHR-Complex: Benchmarking Medical Agents for Complex Clinical Reasonin | verdict7b | Medical task + extractable accuracy, but (a) tasks are interactive SQL/code reasoning, not exam-style MCQ, and (b) agents are single-agent-p |
| AX2606.26205 | Knowledge-augmented Agentic AI for Mental Health Medication Informatio | verdict4 | Verify MCQ benchmark; MAS borderline; information-integration outcomes |
| AX2606.26205 | Knowledge-augmented Agentic AI for Mental Health Medication Informatio | verdict7b | MAS (crit1) and extractable outcomes (crit3) met; evaluation is NER F1 + cross-source AE comparison, no medical exam MCQ benchmark (crit2 un |
| AX2606.29746 | DEEPMED Search: An Open-Source Agentic Platform for Medical Deep Resea | verdict4 | Verify MCQ benchmark; MAS criterion met (multi-agent debate); demo-track paper, thin evaluation |
| AX2607.01470 | World Feedback for Clinical Agents: Diagnosing RL in FHIR Environments | verdict7b | Medical + extractable outcomes + baseline comparison; but single-agent tool-use tasks, no MAS component and no MCQ benchmark identified. Unc |
| AX2607.02879 | MedCalc-Pro: Solving Complex Medical Calculations with LLM Agents | verdict7b | Medical calculation tasks with extractable outcomes; no exam-style MCQ benchmark identified, and framework appears to be a single-agent pipe |
| AX2607.06435 | Trust but Verify:Evidence-Linked Multi-Agent Clinical Information Extr | verdict4 | Verify MCQ benchmark; MAS present (nMAS) with single-model comparator (interpretable comparison) but no demonstrated superiority; extraction |
| AX2607.06641 | Healthier LLMs: Retrieval-Augmented Generation for Public Health Quest | verdict3b | Medical/public-health MCQ benchmark + extractable accuracy confirmed, but MAS criterion unmet on visible evidence (single-agent RAG). If any |
| AX2607.09322 | LongMedBench: Benchmarking Medical Agents for Long-Horizon Clinical De | verdict3b | 'Medical agents' benchmark with task taxonomy; need to confirm (a) text MCQ-style questions with extractable accuracy and (b) whether a mult |
| AX2607.12886 | A Multi-Agent System for Autonomous, Fine-Tuning-Free Clinical Symptom | verdict4 | Verify MCQ benchmark; MAS criterion met; extractable sensitivity/specificity; baselines (lexicon, BERT) interpretable |
| AX2607.12886 | A Multi-Agent System for Autonomous, Fine-Tuning-Free Clinical Symptom | verdict7b | MAS (crit1) and baselines (crit4) met; task is symptom extraction from notes (sensitivity/specificity), not exam-style MCQ (crit2 unmet as s |
| AX2607.18999 | MedDDC-Eval: Diagnosis-Decoupled Evaluation of Multi-Turn Medical Cons | verdict3b | Medical consultation agent evaluation framework; needs confirmation of text MCQ benchmark (MedQA-style) and of an MAS with information excha |
| AX2608.05107 | CoPlan: A Trustworthy Co-Intelligence Interface for Care Planning thro | verdict7b | Care-planning MAS signals (role-based argument graphs) but no full-text verification performed; medical exam MCQ use unknown. Marked uncerta |
| AX2608.06112 | From Siloed Algorithms to Compliance-First Agentic Platforms: A Multi- | verdict4 | Verify benchmark/numbers; architecture/position paper with synthetic demonstration; withdrawn from arXiv; journal ref IJISRT 2026 |
| AX2608.07418 | ResidencyRL: Reinforcement Learning in Simulated Clinical Environments | verdict4 | Verify whether patient simulators count as agents and whether AgentClinic-MedQA reports MCQ accuracy; policy+simulator dialogue is interacti |
| AX2608.14212 | APTER: Adaptive Post-Training with Expert-Grounded Rubrics | verdict3b | Medical MCQ outcomes + baseline comparison confirmed. MAS status unclear: 'multi-role rubric generation' may be distinct LLM roles exchangin |
| AX2608.16211 | BaT: Towards Self-Evolving Medical Research Agent with Stage Rubrics | verdict4 | Verify MAS framing and AutoMedBench-Lite task format; self-improvement/post-training system |
| AX2608.22583 | Clinical Graph-JEPA: Predictive Patient-State Knowledge Graphs for Cog | verdict4 | Verify MCQ benchmark; MAS borderline (multi-agent relation proposal); extractable MRR/Hits@k/AUC |
| AX2608.24555 | StrokeGuard: A Multi-Agent Guided System for Prehospital Stroke Assess | verdict4 | Verify MCQ/exam component; MAS criterion met; extractable MATES-9 numbers; user-experience primary outcome |
| AX2608.24555 | StrokeGuard: A Multi-Agent Guided System for Prehospital Stroke Assess | verdict7b | Clear MAS (crit1) and medical domain, but evaluation is user-experience/mechanism ablation, no text medical MCQ benchmark or accuracy outcom |
| AX2608.29528 | MedCache: Efficient and Temporally Valid Memory for Longitudinal Clini | verdict4 | Verify MCQ benchmark; MAS comparison interpretable (single-agent vs multi-agent baselines + memory-design ablation); custom benchmark |
| AX2608.30188 | GPAgentBench-2K: Benchmarking Large Language Model Agents in Complex C | verdict7b | Medical + extractable accuracy + baseline, but action-space MDP tasks rather than objective MCQ; single-agent evaluation, no MAS comparison  |
| AX2609.05090 | Constructing and Evaluating Clinical Reasoning Trajectories for Medica | verdict7 | MAS question resolves in FAVOR of inclusion: generator + separate LLM judge evaluating content before the final answer satisfies the boundar |
| AX2609.05480 | CaseWeaver: A Multi-Agent Framework for Multimodal Virtual Clinical Ca | verdict4 | Verify whether AgentClinic protocol includes MCQ scoring; MAS criterion met; outcomes are inferability/diversity, not exam accuracy |
| AX2609.05480 | CaseWeaver: A Multi-Agent Framework for Multimodal Virtual Clinical Ca | verdict7b | MAS + clinical signals; 'multimodal' and 'case generation' suggest open-ended/multimodal primary output, but body not checked. Uncertain (po |
| AX2609.17398 | Enhancing Accessibility of Medical Texts through Large Language Model- | verdict4 | Verify whether MoA counts as MAS and whether PLA evaluation has MCQ/accuracy component; TREC peer-reviewed (conference proceedings) |
| AX2609.24838 | MedRSI: Recursive Self-Improvement for Medical Agents via Clinically A | verdict7b | Single reasoning agent + tools (no >=2 content-exchanging agents identified) and no MCQ benchmark identified in fetched text. Uncertain pend |
| AX2609.25756 | MedVLA: A Hierarchical Vision-Language-Action Framework for Closed-Loo | verdict4 | Verify whether multi-agent pipeline (data generation) counts toward MAS criterion; primary outcome is robotic task success, not exam accurac |
| PM41907581 | Tabular LLMs for Interpretable Few-Shot Alzheimer's Disease Prexdictio | verdict4 | Preprint; single LLM; multimodal/tabular data; verify |
| PM42194832 | Artificial Intelligence for American Society of Anesthesiologists Phys | verdict4 | Verify whether ASA-PS vignette classification counts as exam-style objective MCQ; MAS absent (4 LLMs compared independently); strong numeric |
| PM42394554 | [A retrieval-augmented generation-based clinical decision support syst | verdict4 | Verify whether any MCQ/exam-style component; MAS absent (RAG module + single LLMs); extractable ROUGE/BERTScore + Likert |
| PM42428122 | Proposed Context-of-Use Evaluation Framework for Medication Management | verdict4 | Preprint (medRxiv); framework/evaluation study, not a MAS system |
| PM42539756 | Retrieval-augmented clinical decision support for structured hip-joint | verdict4 | Verify MCQ benchmark; MAS criterion met; extractable accuracy |

## 观察到的排除码分布（含智能体提出的新码）

| code | n |
|---|---|
| X9 | 164 |
| X15 | 92 |
| X14 | 88 |
| X5 | 67 |
| X4 | 66 |
| X12 | 59 |
| X6 | 52 |
| X16 | 46 |
| X1 | 44 |
| X13 | 36 |
| X15-NO-MED-BENCH | 26 |
| X10 | 17 |
| X2 | 6 |
| X7 (systematic review) | 5 |
| X18-DIALOGUE-NO-MCQ | 3 |
| X1 (image primary) | 3 |
| X29-FINANCIAL-DOCREASON | 2 |
| X30-LEGAL-DOMAIN | 2 |
| X7 (position paper) | 2 |
| X5 (radiotherapy planning) | 2 |
| X8 | 2 |
| X7 | 1 |
| X12-FINANCE-DOMAIN | 1 |
| X12-CODING-DOMAIN | 1 |
| X2-OPEN-ENDED-NO-MAS | 1 |
| X13-REWARD-MODEL-NO-MAS | 1 |
| X14-SFT-TRAINING-NO-MAS | 1 |
| X16-MMLU-NO-MED-SUBSET | 1 |
| X17-BENCHMARK-NO-MAS | 1 |
| X2-DIALOGUE-GENERATION | 1 |
| X19-FINANCE-REPORT-GEN | 1 |
| X3-NO-MAS | 1 |
| X20-CONTROL-SYSTEMS | 1 |
| X1-ML-MULTIMODAL-NO-MED | 1 |
| X21-SYSTEMS-KV-CACHE | 1 |
| X22-MOLECULAR-DYNAMICS | 1 |
| X1-CARTOON-VQA | 1 |
| X2-OPEN-ENDED-CULTURE | 1 |
| X23-MUSIC-IR | 1 |
| X24-ROBOTICS-COORDINATION | 1 |
| X25-TRAINING-METHOD-NO-MAS | 1 |
| X26-POLITICAL-EVASION | 1 |
| X27-TREC-TRACK-REPORT | 1 |
| X2-QUESTION-GENERATION | 1 |
| X28-MATH-ASSESSMENT | 1 |
| X2-SUMMARIZATION-NO-MED | 1 |
| X14-PROMPT-EVAL-NO-MAS | 1 |
| X31-MICROMANIPULATION | 1 |
| X32-RE-SCENARIO-NO-MCQ | 1 |
| X33-EVAL-FRAMEWORK-NO-MAS | 1 |
| X1-BOTANY-MULTIMODAL | 1 |
| X34-GUARDRAILS-NO-MED | 1 |
| X35-RAG-POISONING-NO-MED | 1 |
| X36-SINGLE-AGENT-RL-NO-MCQ | 1 |
| X1-CT-MULTIMODAL-PRIMARY | 1 |
| X14-CALIBRATION-TRAINING-NO-MAS | 1 |
| X1-OPHTHALMIC-MULTIMODAL | 1 |
| X37-SINGLE-AGENT-BENCH-NO-MAS | 1 |
| X14-RUBRIC-GRPO-NO-MAS | 1 |
| X38-WHITEPAPER-NO-MCQ-BENCH | 1 |
| X2-TRAINING-SIM-NO-MCQ | 1 |
| X39-ADAPTATION-STUDY-NO-MAS | 1 |
| X40-TOOL-BENCH-NO-MED-MCQ | 1 |
| X41-EARLY-STOPPING-NO-MED | 1 |
| X42-PROMPT-GUIDELINES-NO-MAS | 1 |
| X43-HDL-QA | 1 |
| X44-RERANKER-NO-MAS | 1 |
| X45-BRIDGE-ENGINEERING | 1 |
| X2-CBT-SYNTHESIS-NO-MCQ | 1 |
| X46-CODING-AGENT-BENCH | 1 |
| X47-CYBERSECURITY-QA | 1 |
| X1-VLM-MANIPULATION-VQA | 1 |
| X48-COMPETITIVE-PROG | 1 |
| X18-DIALOGUE-DATASET-NO-MCQ | 1 |
| X49-ENERGY-MARKETS | 1 |
| X50-SURVEY-NO-EXPERIMENTS | 1 |
| X51-EMBODIED-PHYSICS-BENCH | 1 |
| X52-INDUSTRIAL-SE-REPORT | 1 |
| X53-PLATFORM-PAPER-NO-MAS | 1 |
| X54-CONFORMAL-MOA-NO-MED-MCQ | 1 |
| X3-UQ-PIPELINE-NO-MAS | 1 |
| X1-TIMESERIES-MULTIMODAL | 1 |
| X55-ENGINEERING-DOCS | 1 |
| X2-OPEN-ENDED-ADVICE-EVAL | 1 |
| X56-EMBODIED-GOVERNANCE | 1 |
| X19-FINANCE-QA | 1 |
| X57-REGULATORY-COMPLIANCE | 1 |
| X58-POSITION-BENCH-NO-OUTCOMES | 1 |
| X59-PERSIAN-LITERARY | 1 |
| X60-EDU-RCT-NO-MAS | 1 |
| X61-SR-MA-NO-MAS | 1 |
| X62-EDITORIAL-NO-EXPERIMENTS | 1 |
| X63-SINGLE-LLM-EVAL | 1 |
| X64-SINGLE-LLM-EVAL | 1 |
| X21 (no medical exam-style MCQ benchmark; general-domain benchmarks only) | 1 |
| X6 (clinical assistant pilot) | 1 |
| X5 (evidence generation) | 1 |
| X7 (survey) | 1 |
| X5 (diagnostic trajectory modeling) | 1 |
| X5 (genomics analysis) | 1 |
| X5 (wearable data science) | 1 |
| X6 (coding agents) | 1 |
| X7 (audit framework) | 1 |
| X7 (position/co-work) | 1 |
| X6 (single-agent framework) | 1 |
| X1 (medical image primary) | 1 |
| X4 (logistics/robotics) | 1 |
| X1 (neuroimaging primary) | 1 |
| X6 (single probabilistic agent) | 1 |
| X4 (operations simulation) | 1 |
| X1 (image-primary) | 1 |
| X5 (dataset harmonization) | 1 |
| X5 (knowledge representation) | 1 |
| X9 (privacy MAS) | 1 |
| X2 (generation primary) | 1 |
| X9 (agent debugging) | 1 |
| X2 (open-ended research task) | 1 |
| X2 (simulation/training) | 1 |
| X1/X5 (ECG reporting) | 1 |
| X9 (MoA scaling) | 1 |
| X4 (non-medical domain) | 1 |
| X2 (open-ended research) | 1 |
| X5 (clinical information extraction) | 1 |
| X9 (MAS triage analysis) | 1 |
| X9 (physics/visual extraction) | 1 |
| X7 (architecture paper) | 1 |
| X9 (browser agents) | 1 |
| X1 (ultrasound primary) | 1 |
| X5 (research-workflow agent) | 1 |
| X9 (environmental domain) | 1 |
| X9 (topology design) | 1 |
| X9 (AV scheduling) | 1 |
| X5 (knowledge-graph CDS) | 1 |
| X5 (model-dev pipeline) | 1 |
| X5 (report generation) | 1 |
| X9 (control-theoretic MAS) | 1 |
| X9 (hardware design) | 1 |
| X2 (note generation) | 1 |
| X5 (feature extraction) | 1 |
| X9 (inference systems) | 1 |
| X9 (MAS privacy/safety) | 1 |
| X9 (agent transport/finance) | 1 |
| X9 (chemistry benchmark) | 1 |
| X9 (reliability study) | 1 |
| X2 (text simplification) | 1 |
| X9 (privacy/platform) | 1 |
| X1 (robotics/vision-language-action) | 1 |
| X6 (single-LLM comparison) | 1 |
| X9 (MoA inference) | 1 |
| X6 (single-LLM evaluation) | 1 |
| X6 (single-LLM scoring) | 1 |
| X6 (clinical CDS tool) | 1 |
| X6 (single-model eval) | 1 |
| X6 (framework comparison) | 1 |
| X1 (multimodal) | 1 |
| X2 (open-ended) | 1 |
| X5 (information extraction) | 1 |
| X6 (framework) | 1 |
| X5 (drug discovery) | 1 |
| X7 (narrative review) | 1 |
| X1 (video) | 1 |
| X10 (classical ML) | 1 |
| X5 (registry/resource) | 1 |
| X5 (RECIST assessment) | 1 |
| X6 (RAG CDS) | 1 |
| X1 (ultrasound) | 1 |
| X6 (single-model classification) | 1 |
| X10 (ensemble ML) | 1 |
| X6 (neuro-symbolic system) | 1 |
| X1 (radiographs) | 1 |
| X1 (CT imaging) | 1 |
| X1 (imaging workflow) | 1 |
| X9 (general MAD benchmarks) | 1 |
| X9 (molecular dynamics) | 1 |
| X1 (radiograph primary) | 1 |
| X7 (normative framework) | 1 |
| X1 (imaging agents) | 1 |
| X1 (segmentation) | 1 |
| X9 (code refactoring) | 1 |
| X5 (summarization) | 1 |
| X5 (scheduling) | 1 |
| X7 (bibliographic review) | 1 |
| X5 (clinical framework) | 1 |
| X5 (study protocol) | 1 |
| X1 (ECG) | 1 |
