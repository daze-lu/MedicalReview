# S3 裁定包

**决定分歧 21 条**（需逐条判断）· **仅排除码不同 20 条**（A-R5 机械解决） · **pub_status 不一致 14 条**（A-R7/A-R9 机械解决）

裁定规则见 `screening/S3/adjudication_rules_v1.md`，**全部写定于看到本清单之前**。
每条下方的「适用规则」是按双方理由文本自动匹配的候选，须回原文确认后引用。

---

## 1. R00140  (batch 01)

**题名**：MAP: Evaluation and Multi-Agent Enhancement of Large Language Models for Inpatient Pathways
**发表于**：npj Health Systems · 2025
**全文**：`extraction/text/arXiv_2503.13205.txt` (76,740 字符) · **digest**：`screening/S3/digests/R00140.txt`

- **R-A**：`include` / `—` — INHOUSE: Methods and Fig 2 triage/diagnosis/treatment plus chief agents; clinical-validation section builds a 100-case multiple-choice test from MIMIC-IV IPDS, with single-agent ablations. Exam-style status unclear.
- **R-B**：`exclude` / `X2` — Sec 3: the IPDS benchmark is MIMIC-IV-derived triage/diagnosis/treatment classification; chief plus three clinician agents meet IN1, but the multiple-choice format was built only for the clinician comparison (Fig 5a).

**适用规则（候选）**：
- A-R4 / C-3 自建客观量表 → include + INHOUSE:

---

## 2. R00275  (batch 01)

**题名**：Patient Cognitive Bias in Large Language Model-Supported Health Consultations: Simulation-Based Comparative Study.
**发表于**：Journal of Medical Internet Research · 2026
**全文**：`documents/fulltext_pmc/PMC13258194.txt` (55,661 字符) · **digest**：`screening/S3/digests/R00275.txt`

- **R-A**：`exclude` / `X1` — Methods Dual-System: System 1 interviews the simulated patient and System 2 answers from the transcript; evidence hand-off without content adjudication parallels calibration case R02378 (X1).
- **R-B**：`include` / `—` — Methods Dual-System Framework: System 1 interviews and forms preliminary impressions, System 2 (o1-mini) deliberates over that record for the final answer on MedQA-USMLE; foundation-only condition is the internal baseline. Agent status of System 1 is arguable.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 3. R01133  (batch 03)

**题名**：MedEvalarena: A Self-Generated, Peer-Judged Benchmark for Medical Reasoning
**发表于**：medRxiv · 2026
**全文**：`extraction/text/DOI_10_64898_2026_01_27_26344905.txt` (34,925 字符) · **digest**：`screening/S3/digests/R01133.txt`

- **R-A**：`exclude` / `X1` — Fig 1: the LLM-judge ensemble adjudicates only generated-question validity; the exam is then answered by each model alone (Sec 3), so no inter-agent exchange produces the answers.
- **R-B**：`include` / `—` — INHOUSE: Methods self-generated board-style MCQs with an ensemble LLM-as-judge adjudicating generator output; Sec 3 exam-taker accuracy on 300 validated items. Doubt: judging targets question validity not exam answers

**适用规则（候选）**：
- A-R4 / C-3 自建客观量表 → include + INHOUSE:

---

## 4. R01340  (batch 04)

**题名**：ED-Triage-Agent: A Framework for Human-AI Collaborative Emergency Triage
**发表于**：medRxiv · 2026
**全文**：`extraction/text/DOI_10_64898_2026_02_17_26346501.txt` (65,251 字符) · **digest**：`screening/S3/digests/R01340.txt`

- **R-A**：`include` / `—` — INHOUSE: Sec 3 orchestrator plus CRA/PAA/TCA agents synthesize each other's analyses; Evaluation uses 60 ESI Implementation Handbook competency cases with exact-match scoring (Table 4); handbook instrument is not a listed benchmark.
- **R-B**：`exclude` / `X6` — Sec Evaluation: ESI handbook 60 cases, exact-match ESI; only a confidence-weight sensitivity analysis (App 'Sensitivity Analysis of Confidence Calibration Parameters'), no single-agent comparator, so multi-agent contribution not separable

**适用规则（候选）**：
- A-R4 / C-3 自建客观量表 → include + INHOUSE:
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 5. R01345  (batch 04)

**题名**：MAPLE: Elevating Medical Reasoning from Statistical Consensus to Process-Led Alignment
**发表于**：arXiv.org · 2026
**全文**：`extraction/text/arXiv_2603.08987.txt` (26,081 字符) · **digest**：`screening/S3/digests/R01345.txt`

- **R-A**：`exclude` / `X1` — Sec 3: trajectories sampled from one policy are scored step-wise by Med-PRM and combined by SC+RM reranking and majority voting; no second LLM agent adjudicates another agent's output, though MedQA/MedMCQA/MMLU-Med are used.
- **R-B**：`include` / `—` — Sec 3 Med-RPM verifier judges each trajectory's steps and selects candidates before the answer; Sec 4.1 MedQA, MedMCQA, MMLU-Med; Table 2 TTRL and Med-PRM baselines. Doubt: verifier selection, not peer debate

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）
- C-2 非 LLM 打分器 / 无交互投票 → X1；另起 LLM 评判推理链 → IN1 成立

---

## 6. R01439  (batch 04)

**题名**：Agent Hospital: A Simulacrum of Hospital with Evolvable Medical Agents
**发表于**：arXiv.org · 2024
**全文**：`extraction/text/arXiv_2405.02957.txt` (91,387 字符) · **digest**：`screening/S3/digests/R01439.txt`

- **R-A**：`exclude` / `X1` — Appendix B.1: the evolved doctor agent answers MedQA alone with RAG over its own case and experience bases; nurse and patient agents only relay case information; no agent adjudicates its answer.
- **R-B**：`include` / `—` — Sec Methods: patient, nurse and doctor agents exchange information in the simulacrum; Table 4 MedQA with CoT/MedAgents/Medprompt baselines, Fig 12 ablation. Doubt: evolution is reflection-based, peer adjudication unclear

**适用规则（候选）**：
- A-R2 模拟诊室：协同代理只提供信息 → X1
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 7. R01734  (batch 06)

**题名**：Tree-of-Reasoning: Towards Complex Medical Diagnosis via Multi-Agent Reasoning with Evidence Tree
**发表于**：ACM Multimedia · 2025
**全文**：`extraction/text/arXiv_2508.03038.txt` (146,191 字符) · **digest**：`screening/S3/digests/R01734.txt`

- **R-A**：`exclude` / `X2` — Sec 4.1.1 dataset is real inpatient records from one tertiary hospital; Sec 4.1.4 defines the task as multi-label diagnosis classification with precision/recall/F1, no exam-style multiple-choice benchmark.
- **R-B**：`include` / `—` — INHOUSE: Sec 3 four specialist doctor agents cross-verify each other's reasoning trees; Sec 4.1.1 self-built 952-patient diagnosis option set, objectively scored; Table 1 GPT-4o and CoT baselines; not a named exam

**适用规则（候选）**：
- A-R4 / C-3 自建客观量表 → include + INHOUSE:
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 8. R01881  (batch 06)

**题名**：Evaluating a Multi-Specialty Mixture-of-Experts Framework for Medical Question Answering Using LLM Agents and a DSPy Dispatcher
**发表于**：IEEE/ACM International Conference on Connected Health: Applications, Systems and Engineering Technologies · 2026
**全文**：`extraction/text/DOI_10_1109_chase69719_2026_00063.txt` (32,780 字符) · **digest**：`screening/S3/digests/R01881.txt`

- **R-A**：`include` / `—` — Sec III: dispatcher routes to specialty agents, majority vote then confidence tie-break, and a GIM tie-breaker agent selects the final answer; 1273 MedQA USMLE items, per-agent accuracy. Doubt: adjudication only on ties.
- **R-B**：`exclude` / `X1` — Sec III specialty agents answer independently and the decision module aggregates by majority vote with confidence tie-breaking; no LLM adjudicates another agent's answer; MedQA USMLE 1273-item test set.

**适用规则（候选）**：
- C-2 非 LLM 打分器 / 无交互投票 → X1；另起 LLM 评判推理链 → IN1 成立

---

## 9. R02245  (batch 08)

**题名**：From Voting to Agent Collaboration: Answer-Type-Aware LLM Pipelines for BioASQ 14b
**发表于**：arXiv.org · 2026
**全文**：`extraction/text/arXiv_2607.06452.txt` (49,685 字符) · **digest**：`screening/S3/digests/R02245.txt`

- **R-A**：`include` / `—` — Sec 4.1: evidence-structuring and final-decision agents adjudicate conflicting model answers before output; Tables 1 and 4 give BioASQ-13b/14b yes-no accuracy. Doubt: BioASQ is literature QA, not an exam set.
- **R-B**：`exclude` / `X2` — Sec 4 list pipeline has verification and aggregation agents and the yes/no branch adds a verification agent, so IN1 holds; but BioASQ 14b Task B asks yes/no, factoid and list questions, not exam MCQs.

**适用规则（候选）**：
- （无自动匹配：按 C-2 判定线逐条核原文，必要时另立 A-R14 起的新规则）

---

## 10. R02421  (batch 09)

**题名**：LLM Ensemble for RAG: Role of Context Length in Zero-Shot Question Answering for BioASQ Challenge
**发表于**：Conference and Labs of the Evaluation Forum · 2025
**全文**：`extraction/text/arXiv_2509.08596.txt` (20,425 字符) · **digest**：`screening/S3/digests/R02421.txt`

- **R-A**：`exclude` / `X2` — Sec 3.2 Gemini synthesis resolves contradictions among three LLMs' candidate answers; Tables 1-4 report only BioASQ 13 Phase A+/B yes-no, factoid and list questions, literature QA rather than exam-style multiple choice.
- **R-B**：`include` / `—` — Sec 3: a Gemini synthesis agent resolves contradictions and selects among two models' candidate answers; Tables 1-4 BioASQ 13 Yes/No. Doubt: BioASQ only, not a listed exam benchmark.

**适用规则（候选）**：
- （无自动匹配：按 C-2 判定线逐条核原文，必要时另立 A-R14 起的新规则）

---

## 11. R02431  (batch 09)

**题名**：Addressing Benchmarking Gaps in Large Language Models for Health and Medicine with Dynamic Red-Teaming
**发表于**：Nature Health · 2025
**全文**：`extraction/text/arXiv_2508.00923.txt` (356,982 字符) · **digest**：`screening/S3/digests/R02431.txt`

- **R-A**：`include` / `—` — Sec 10.1.1 MedQA audit of 100 items per model with unmutated baseline (Fig 2a); Sec 5 orchestrator plus attack and detector agents judge responses. Doubt: agents are the auditor, answers from single LLMs.
- **R-B**：`exclude` / `X1` — Sec 2 and Sec 5: every MedQA-scored arm is a single target LLM; the agent orchestrator is the adversarial red-teaming auditor, not an answer-producing multi-agent system.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 12. R02571  (batch 09)

**题名**：MedRAG-Agent: Medical Query Resolution By Employing A Multi-Agent, Knowledge Graph-Enhanced RAG-Based AI Framework
**发表于**：2025 IEEE 6th Global Conference for Advancement in Technology (GCAT) · 2025
**全文**：`extraction/text/DOI_10_1109_gcat66372_2025_11368379.txt` (19,773 字符) · **digest**：`screening/S3/digests/R02571.txt`

- **R-A**：`exclude` / `X4` — Sec III four agents including Synthesizer-Verifier; Tables I-II score MedQA answers as Accuracy 1-5 plus Faithfulness by rubric, so no objective multiple-choice scoring is reported.
- **R-B**：`include` / `—` — Sec III: retrieval, KG-navigator, decomposition and answer-verification agents; Sec IV MedQA USMLE via MIRAGE, Table 1 vanilla RAG baseline plus ablation. Metric scale definition unclear.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）
- A-R12 无实验 → X7；有实现但只有定性结果 → X5
- 多代理仅用于造训练数据/KG/奖励，测试时单模型 → X1

---

## 13. R02575  (batch 09)

**题名**：ER-MedRAG: A multi-agent reinforcement learning framework for reliable clinical retrieval-augmented reasoning
**发表于**：Journal of King Saud University: Computer and Information Sciences · 2026
**全文**：`extraction/text/DOI_10_1007_s44443_026_00825_0.txt` (106,333 字符) · **digest**：`screening/S3/digests/R02575.txt`

- **R-A**：`include` / `—` — Sec 3.2-3.3 extractor yields condition-relation-conclusion triplets that the respondent integrates; Sec 4 MedQA, MedMCQA, PubMedQA, MMLU-ProM, GPQA-M, MedXpertQA with RAG baselines (Table 1). Doubt: may be single-agent plus RAG.
- **R-B**：`exclude` / `X1` — Sec 3: the extractor turns retrieved snippets into triplets passed one-way to the respondent; no content-level adjudication of another agent's output, so single-agent plus RAG under C-2.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 14. R02722  (batch 10)

**题名**：From Conflict to Consensus: Boosting Medical Reasoning via Multi-Round Agentic RAG
**发表于**：arXiv.org · 2026
**全文**：`extraction/text/arXiv_2603.03292.txt` (144,208 字符) · **digest**：`screening/S3/digests/R02722.txt`

- **R-A**：`exclude` / `X1` — Sec 3.3 retrieval agent only supplies evidence, Sec 3.4 ranks candidates with a BERT evaluator and Algorithm 1 ends in MajorityVote (C-2 X1), despite MedQA, MedMCQA and MedXpertQA results in Table 1.
- **R-B**：`include` / `—` — Table 1 includes MDAgents, a debating multi-agent baseline, on MedQA, MedMCQA, Medbullets and MedXpertQA; MA-RAG itself is a solver plus retrieval agent ranked by a ModernBERT verifier, so IN1 rests on that baseline.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 15. R02794  (batch 11)

**题名**：MA-RAG: Multi-Agent Retrieval-Augmented Generation via Collaborative Chain-of-Thought Reasoning
**发表于**：arXiv.org · 2025
**全文**：`extraction/text/arXiv_2505.20096.txt` (120,953 字符) · **digest**：`screening/S3/digests/R02794.txt`

- **R-A**：`include` / `—` — Sec 3.1 four agents (Planner, Step Definer, Extractor, QA) exchange chain-of-thought; Table 3 PubMedQA and MedMCQA with single-model RAG baselines. Doubt: pipeline passes evidence without peer adjudication (C-2).
- **R-B**：`exclude` / `X1` — Sec 3.1-3.3: Planner, Step Definer, Extractor and QA agents form a retrieval pipeline, and the planner prompt forbids verifying earlier steps, so no agent adjudicates another's answer. PubMedQA and MedMCQA otherwise eligible.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 16. R02922  (batch 11)

**题名**：GraphMed-LT: Patient-Specific Graph Memory with Latent Clinical Thought Refinement for Multi-Turn Medical Conversations
**发表于**：NR · 2025
**全文**：`extraction/text/arXiv_2510.03536.txt` (69,512 字符) · **digest**：`screening/S3/digests/R02922.txt`

- **R-A**：`include` / `—` — Sec 4.1 Table 1 reports MedAgentSim and DDO multi-agent baselines on iMedQA and iMedMCQA (MedQA and MedMCQA items). Doubt: the proposed system is a doctor agent plus patient simulator and triplet extractor (C-2).
- **R-B**：`exclude` / `X1` — Sec 2.4 and App A: one trainable doctor agent answers; the patient simulator and triplet agent only supply information, and the MEDIQ, ProMed, DDO and MedAgentSim baselines likewise lack an adjudicator. iMedQA items otherwise eligible.

**适用规则（候选）**：
- A-R2 模拟诊室：协同代理只提供信息 → X1
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 17. R03285  (batch 12)

**题名**：MedCache: Efficient and Temporally Valid Memory for Longitudinal Clinical Agents
**发表于**：NR · 2026
**全文**：`extraction/text/arXiv_2608.29528.txt` (58,850 字符) · **digest**：`screening/S3/digests/R03285.txt`

- **R-A**：`include` / `—` — INHOUSE: App B specialists emit structured assessments that a coordinator reconciles (IN1); the benchmark is a 188-item MIMIC-IV-derived MCQ set plus external LEMMA-Bench, with single- and multi-agent baselines and Table 5 ablations.
- **R-B**：`exclude` / `X2` — Sec 4: routed specialists reason jointly and their outputs are integrated, meeting IN1; App B's LEMMA-Bench items are MIMIC-IV record retrieval and aggregation MCQs (188 questions), not exam-style, and eICU adds lab-value questions.

**适用规则（候选）**：
- A-R4 / C-3 自建客观量表 → include + INHOUSE:
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 18. R03530  (batch 13)

**题名**：MedTrust-RAG: Evidence Verification and Trust Alignment for Biomedical Question Answering
**发表于**：NR · 2025
**全文**：`extraction/text/arXiv_2510.14400.txt` (42,782 字符) · **digest**：`screening/S3/digests/R03530.txt`

- **R-A**：`exclude` / `X1` — Sec 3.2: the verifier agent judges only retrieved evidence adequacy and emits a gap analysis, after which one generator answers, so no content-level adjudication (C-2 X1). MedMCQA, MedQA and MMLU-Med used in Sec 4.
- **R-B**：`include` / `—` — Sec II Dual-Agent Coordination: verifier judges citation-grounded reasoning before the generator answers, though this may be only RAG evidence gating; MedQA, MedMCQA, MMLU-Med with ablations

**适用规则（候选）**：
- （无自动匹配：按 C-2 判定线逐条核原文，必要时另立 A-R14 起的新规则）

---

## 19. R04726  (batch 14)

**题名**：CascadeDebate: Multi-Agent Deliberation for Cost-Aware LLM Cascades
**发表于**：Annual Meeting of the Association for Computational Linguistics · 2026
**全文**：`extraction/text/arXiv_2604.12262.txt` (39,622 字符) · **digest**：`screening/S3/digests/R04726.txt`

- **R-A**：`exclude` / `X1` — Eq 2 and Appendix C: each multi-agent stage instantiates four role prompts that generate independent responses aggregated by majority voting, with no inter-agent exchange (C-2 X1), despite the title. MedQA and MedMCQA used in Sec 4.
- **R-B**：`include` / `—` — Sec 3 inserts multi-agent deliberation at cascade escalation boundaries; Sec 4 evaluates MedQA and MedMCQA (1,000 sampled instances each) against single-model and standard-cascade baselines on two backbones.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）
- C-2 非 LLM 打分器 / 无交互投票 → X1；另起 LLM 评判推理链 → IN1 成立

---

## 20. R04728  (batch 14)

**题名**：Open, Reliable, and Collective: A Community-Driven Framework for Tool-Using AI Agents
**发表于**：arXiv.org · 2026
**全文**：`extraction/text/arXiv_2604.00137.txt` (44,096 字符) · **digest**：`screening/S3/digests/R04728.txt`

- **R-A**：`exclude` / `X1` — Sec 3.1.2: the MultiAgent arm is a Planner-Generator-Composer tool pipeline with a guardrail validating tool outputs; no agent adjudicates another's answer (C-2 X1), as with the ReAct and OctoTools baselines. MedQA sits in Table 3.
- **R-B**：`include` / `—` — Sec 3.1 MultiAgent policy is a hierarchical pipeline decomposing queries to specialized sub-agents; Table 3 reports MedQA accuracy for MultiAgent plus Prompting, ReAct and OctoTools single-agent baselines across two toolboxes.

**适用规则（候选）**：
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---

## 21. R04807  (batch 15)

**题名**：MArgE: Meshing Argumentative Evidence from Multiple Large Language Models for Justifiable Claim Verification
**发表于**：arXiv.org · 2025
**全文**：`extraction/text/arXiv_2508.02584.txt` (62,238 字符) · **digest**：`screening/S3/digests/R04807.txt`

- **R-A**：`include` / `—` — INHOUSE: Sec 4.1 MedClaim binary claims derived from MedQA; three LLMs argue and GPT-4o-mini scores arguments (Sec 3); Table 2 single-LLM and multi-LLM Debate baselines. Not standard exam MCQ.
- **R-B**：`exclude` / `X2` — Sec 4.1: TruthfulClaim, StrategyClaim and MedClaim recast MedQA items as binary true/false claims, so no exam-format MCQ remains. Structured argument trees versus multi-LLM Debate with Table 3 token costs is relevant background.

**适用规则（候选）**：
- A-R4 / C-3 自建客观量表 → include + INHOUSE:
- A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）

---
