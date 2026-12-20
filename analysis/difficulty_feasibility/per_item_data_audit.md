# 29 项主分析研究：逐题数据可用性审计汇总

**日期**: 2026-12-19
**方法**: 7 个并行 agent 分批检查 GitHub 仓库、论文补充材料、出版社存档
**目的**: 找出哪些纳入研究提供了逐题（per-item）结果，可用于难度分层分析（RQ3）

## 分级汇总

### ✅ A 级：逐题数据已发布，可直接使用（3 项）

| 研究 | 系统 | 数据位置 | 格式 | 覆盖 |
|------|------|---------|------|------|
| **ST008** | MCC (Cell Reports Medicine 2026) | GitHub `sunxinti/MCC` → `logs/MedQA/case_*.txt`；补充材料 Data S1–S11 (XLSX, DOI 10.1016/j.xcrm.2025.102547) | 纯文本日志（每题一个文件，含 gold answer + 正确性判定）；XLSX | MedQA 1,273 题全覆盖 + PubMedQA 500 + 6 个 MMLU 医学子集 + MetaMedQA 1,373 |
| **ST063** | MedAgentBoard (NeurIPS 2025 D&B) | Zenodo 22299495 `MedAgentBoard_full_log.zip`（已下载并分析）；GitHub `yhzhu99/MedAgentBoard` | JSON（每题一个文件） | MedQA 1,992 结果文件；全基准 22,150 条目；10 种方法 |
| **ST065** | MedicalAgentsBench (Patterns 2026) | GitHub `gersteinlab/MedicalAgentsBench` → `output/run-{0,1,2}/` + `baselines/*/output/`（226 个预测文件）；题目在 `data/*.jsonl` | JSON 数组（每题一个对象，含 `predicted_answer`、`token_usage`、`difficulty` 字段） | 891 题 hard set × 10 任务；含 token 成本（可直接支持 RQ2） |

### ⚠️ B 级：数据未发布但代码可复现（7 项）

| 研究 | 系统 | 仓库 | 复现方式 | 备注 |
|------|------|------|---------|------|
| **ST002** | GoA (ICLR 2026) | `UNITES-Lab/GoA` | 运行代码 → `outputs/{data}/{eval}/` 逐题 JSON（idx、instruction、final_response、answer） | 仓库含 MedMCQA 测试集输入 |
| **ST005** | Peer-Reviewed Framework | `Learner4everrr/Multi-agent-peer-reviewed-framework-for-MedQA` | 运行 `main.py` → `logs/reasoning/` 逐题 JSON（index、input、label、reasoning、answer）+ judge 分数 | 仓库极简（1 commit）；投票阶段只存聚合指标 |
| **ST056** | S-DAG (AAAI 2026) | `WanyuGroup/AAAI2026_S-DAG`（注意下划线） | 运行 `S-DAG.ipynb`；已提交逐题 CSV（问题+答案+路由决策，~535 题跨 4 基准） | CSV 无最终预测/正确性标记，需重跑 notebook |
| **ST057** | MDAgents (NeurIPS 2024) | `mitmedialab/MDAgents` | 运行 `main.py` → `output/{model}_{dataset}_{difficulty}.json`（question、label、answer、options、response、**difficulty**） | 输出自带 difficulty 字段，与 IRT 分层直接兼容 |
| **ST062** | SEMA-RAG (ACL 2026 Findings) | `cheryyy710/SEMA-RAG` | 运行 `runner.py` → `results.jsonl` + `logs/trace_b{id}.json` | 需 Ollama API；题库文件也未在仓库中 |
| **ST074** | KAMAC (EMNLP 2025) | `XiaoXiao-Woo/KAMAC` | RADCURE 已有 1,500 个逐题 JSON（`final_results/`）；MedQA 臂需重跑 | MedQA 数据集已提交（`data/cached_med_qa.arrow/`） |
| **ST128** | MADKE (Neurocomputing 2025) | `FutureForMe/MADKE` | 运行 `madke.py` → `--test_output_path` JSON（question、answer、llm_answers、debate rounds） | 支持 `mmlu_med` 数据集（595 题）；需 GPT/Qwen API |

### ⚠️ C 级：部分信息待确认或链接失效（4 项）

| 研究 | 系统 | 状态 |
|------|------|------|
| **ST041** | MedAgents (ACL 2023) | 代码在 `gersteinlab/MedAgents`；README 提到 Google Drive 但内容未验证；`datasets/MedQA/` 目录存在但逐题文件未确认 |
| **ST048** | Game-Theoretic MAD (ICASSP 2026) | IEEE 付费墙无法读全文；无 arXiv 版、无仓库；倾向 FALSE |
| **ST079** | Skill-MoE | README 承诺的 Google Drive 链接已 404；"unclear" 应改为 FALSE |
| **ST121** | iMAD (AAAI-26) | 提取表 per_item=TRUE **与已发布物不符**——仓库只有分类器代码（7 个文件），无结果目录；开放 issue #2 请求完整管线发布。应修正为 FALSE 或标注"可复现" |

### ❌ D 级：无逐题数据（15 项）

ST001 (MediHive)、ST022 (MeSH Debate)、ST026 (MedChain)、ST034 (ClinicalAgents)、ST044 (LLM-MedQA)、ST059 (Multi-Planners，仓库 404)、ST080 (MDTeamGPT，项目页 404)、ST087 (QM-ToT)、ST090 (AgentFactory)、ST097 (QAlign-RAG)、ST099 (MDTace)、ST104 (StateBridge)、ST115 (Agent Primitives)、ST129 (DebateLLM/InstaDeep，代码可复现但无发布物)、ST130 (MedBench)

注：ST129 的截断 URL 已确认为 `https://github.com/instadeepai/DebateLLM`；其 `eval_system.py` 内置逐题输出（`save_question_answer_mode: True`），归入"可复现"亦合理。

## 对 RQ3 难度分层分析的直接影响

### 立即可做（无需重跑任何模型）

1. **ST063 MedAgentBoard** — 已完成分析（`RQ3_stratified_analysis_report.md`）：
   - 1,273 题 IRT 三分层 × 10 方法 × 200 题
   - 发现：MAS 增益在中等难度最大；困难题目上强基线（CoT+SC）反超所有 MAS

2. **ST065 MedicalAgentsBench** — 226 个预测文件已带 `difficulty` 字段和 `token_usage`：
   - 可直接做难度分层（RQ3）**和**成本分层（RQ2）
   - 下一步：下载仓库，解析 `output/run-*/` JSON，与 ASTRAL IRT 分数交叉验证其内置 difficulty 字段

3. **ST008 MCC** — `logs/MedQA/case_*.txt` 纯文本日志可解析：
   - 每题含 Case_description、Options、Correct Answer、各模型结论、共识、正确性标记
   - 解析后可直接按 IRT 三分层统计 MCC vs 各单模型基线的逐题增益

### 需要重跑代码（如资源允许）

- ST002 (GoA)、ST005、ST057 (MDAgents)、ST062 (SEMA-RAG)、ST128 (MADKE)、ST129 (DebateLLM)
- ST057 优先：输出自带 difficulty 字段，且 MDAgents 是主分析中高频机制（debate）的代表

### 数据修正建议（提取表层面）

| 研究 | 字段 | 现值 | 建议值 | 依据 |
|------|------|------|--------|------|
| ST121 | per_item_available | TRUE | FALSE（或"regenerable"） | 仓库无结果文件，只有分类器代码 |
| ST079 | predictions_available | unclear | FALSE | Drive 链接 404 |
| ST080 | predictions_available | unclear | FALSE | 项目页 404，无存档 |
| ST048 | per_item/predictions | FALSE | FALSE（确认） | 无任何发布物 |
| ST056 | code_url | "AAAI2026 S-DAG"（空格） | "AAAI2026_S-DAG"（下划线） | 空格形式 404 |
| ST129 | code_url | 截断 | "https://github.com/instadeepai/DebateLLM" | 论文 Code availability 声明 |
| ST065 | predictions_available | unclear | TRUE | `gersteinlab/MedicalAgentsBench` 有 226 个预测文件 |

## 产出文件

- 本审计：`analysis/difficulty_feasibility/per_item_data_audit.md`
- 难度分层表：`analysis/difficulty_feasibility/medagentboard_alignment/medqa_difficulty_stratification.csv`（1,273 题）
- MedAgentBoard 分析：`analysis/difficulty_feasibility/medagentboard_alignment/RQ3_stratified_analysis_report.md`
- MedAgentBoard 日志：`analysis/difficulty_feasibility/medagentboard_alignment/MedAgentBoard_logs/`（1,980 个 JSON）
- 原始 Zenodo 包：`analysis/difficulty_feasibility/medagentboard_alignment/MedAgentBoard_full_log.zip`（1.9 GB）