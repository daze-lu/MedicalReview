# 代理数量与框架表现：定向文献检索

本次检索覆盖医学问答和通用 agent scaling；不是穷尽性系统检索。按原始论文核对主要实验位置，区分正式发表与预印本、实际交互与独立投票。没有修改纳入集、提取表或稿件。预印本及范围外任务不自动成为主分析证据。

## 首要发现：已纳入 ST041 的数值证据未进入当前数量分析

**MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning，Findings of ACL 2024，599–621。**

- 正式版本 §4.3、Figure 3：分别变化问题专家数（横轴 1–8）和选项专家数（1–5），作者声明其余变量固定。Table 5 列出各题库选用的数量。
- §4.5、Table 7：另做同领域代理数量实验，GPT-3.5，300 个样本；4、5、6 个同领域代理的 MedQA 准确率依次为 55.9%、57.5%、59.2%，MedMCQA 为 57.0%、57.3%、58.1%。不要将同表“6 个不同领域代理”的一行混入纯数量曲线。
- 这条三点序列显示在其测试区间内增加代理有改善，但两个相邻增量并不呈递减；不能因为存在多档就宣称 H1 成立。
- 本地 `screening/S3/study_groups.csv` 将该文归为 ST041。当前 `extraction/v2/reconciled/ST041.csv` 的 Type B 因子为 m_debate、m_hier、m_recruit，没有 n_agents。应补查原始记录是否遗漏或误分类，再补提取，不能继续概括为“无三档可提取证据”。

正式 PDF：https://aclanthology.org/2024.findings-acl.33.pdf

## 医学领域：优先核查的研究

| 论文 | 原文实验与发现 | 主要限制／下一步 |
|---|---|---|
| MediHive: A Decentralized Agent Collective for Medical Reasoning，2026，ST001 | “Impact of the Number of Agents”、Fig. 4；固定其他参数比较 N=3/5/7；MedQA、PubMedQA 在 5 达到所测配置峰值，7 下降 | 本地已纳入。原文文字支持非单调；精确点值主要在图中，需数字化并记录读图误差，不把视觉估计当作者公布精确数值 |
| EMR: Self-Evolving Medical Multi-Agent System via Experience Mining and Reuse，2026，ST083 | 正式 IJCNLP-AACL 2026 Findings 版本附录 F、Fig. 5：Qwen3-8B、MedQA，数量增加初期改善，随后趋于饱和；同时考察经验库大小 | 第二轮检索已核实正式发表，上一轮仅标为预印本的状态已过时。本地登记仍需同步核查。数量变化也改变经验积累，需判断经验库是否固定，不直接称纯推理时数量效应；其他题库的 Fig. 6 是检索经验数量，不是代理数量 |
| MedMASLab: A Unified Orchestration Framework for Benchmarking Multimodal Medical Multi-Agent Systems，2026，预印本 | v2 §4.2 Compute Scaling Properties、Fig. 6；比较代理数量和通信设置的扩展，报告任务相关的性能与成本权衡；MedQA 上 MDTeamGPT 最优配置对应 8 个代理，继续增加下降 | 同一图可能混合数量和轮次。须固定框架、骨干、轮次后提取子曲线；其默认采用模型辅助判分，兼容原纳排口径需核查 |

来源：

- MediHive 正式全文：https://pmc.ncbi.nlm.nih.gov/articles/PMC13522319/
- EMR v1：https://arxiv.org/html/2609.15161v1#A6
- MedMASLab v2：https://arxiv.org/html/2603.09909v2

**候选但尚不能当直接数量证据：TeamMedAgents，arXiv:2508.08115。** 本地 ST047、预印本、未调和。早期版本提到 2–5 人团队，但当前版本强调按难度动态分配 2–4 个代理，不能据此认定存在固定其他条件的完整数量阶梯。需要版本对应和实验表复核。https://arxiv.org/abs/2508.08115

## 通用／混合领域：可用于讨论与机制背景

| 论文 | 数量实验 | 与本研究的关系 |
|---|---|---|
| Understanding Agent Scaling in LLM-Based Multi-Agent Systems via Diversity，arXiv:2602.03794，2026，预印本 | §5 与 Table 1：N=2/4/8/12/16，Vote 和 Debate；包含 Pro Medicine；同质扩展总体呈饱和或波动，作者强调多样性 | 含医学子任务，值得核查 MMLU Professional Medicine 的独立结果；严格区别 Vote 与有交互的 Debate，并核实“matched calls”的比较单位及提示配置 |
| Towards a Science of Scaling Agent Systems，arXiv:2512.08296 | Fig. 5：N=1/3/5/7/9，不同模型和协调架构的峰值与退化位置不同 | Finance-Agent、BrowseComp-Plus、PlanCraft、Workbench 等交互任务；是协调开销背景证据，不是医学考试的直接效应证据 |
| Improving Factuality and Reasoning in Language Models through Multiagent Debate，ICML 2024 | §3.3：固定两轮讨论，变化代理数；算术任务的表现随数量上升 | 增至较多代理时引入摘要以处理上下文，因而跨该切换点并非只改数量；数值实验在非医学任务上 |
| More Agents Is All You Need，TMLR 2024 | 独立采样＋投票，研究 ensemble size、性能和 token 开销 | 支持额外采样带来的规模效应；按本研究 IN1，独立投票不等于代理间内容交互，适合作为 self-consistency／ensemble 对照背景 |

来源：

- Diversity scaling：https://arxiv.org/html/2602.03794
- Science of scaling：https://arxiv.org/html/2512.08296
- ICML 2024 正式页面：https://proceedings.mlr.press/v235/du24e.html
- TMLR 正式论文：https://openreview.net/pdf?id=bgzUSZ8aeg

## 对当前 RQ2 的影响

1. 文献中确实存在同一框架的多档代理数量实验；数量效应既有改善，也有峰值后下降，不能写成文献整体没有研究。
2. 首先补审 ST041 Table 7（直接数值）及 Fig. 3，再复核 ST001 Fig. 4。二者均已纳入，不必先做新实验。
3. 分开初始代理数、最终／平均活跃代理数、问题专家数、选项专家数；区分动态招募和固定团队。对不等间距档位按 ΔAcc/ΔN 比较边际变化。
4. 增加总调用预算与固定总预算下重新分配，是不同估计目标，不混为一个数量效应。原始曲线未给成本时，不能据准确率阶梯确定最优成本配置。
5. 小样本研究无需为了统计显著而拼成伪独立行；先逐研究呈现曲线和不确定性。未核实发表状态的新增候选只作补检候选，不自动加入主分析。

建议稿件表述：已有研究在同一框架内变化代理数量，观察到小幅改善、性能饱和及非单调变化；这些结果表明更多代理并不保证更好。数量定义、交互与采样协议、成本记录的异质性仍限制可推广的边际收益和最优团队规模估计。

## 第二轮补检：新增核实的原始研究

本轮继续检索医学数量消融、临床团队规模与通用多代理实验，并检查正式 PDF、附录及图表。以下“新增”指此前本检索笔记未列出，不代表全部都是纳入集以外的新研究。未修改正式提取表、纳入决定或稿件。

### 最高优先级：已纳入 ST129 的固定轮次数量阶梯

**Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs，ICML 2024，Smit et al.**

- 正式版本 Appendix A.2、Table 3，PDF 第 18 页：Society of Mind、GPT-3.5-turbo、CoT，N=2/3/4；讨论轮次为 2 或 3，并分别提供 summarized / 不摘要配置。因此能在固定轮次、固定摘要策略的子组内比较数量，而不是把所有调参结果混成一条曲线。
- PubMedQA 的三档结果如下，均为表中印出的两位小数转换成百分数，不能反推精确正确题数：

| 轮次 | 摘要策略 | N=2 | N=3 | N=4 |
|---|---|---:|---:|---:|
| 2 | 不摘要 | 72% | 73% | 71% |
| 3 | 不摘要 | 72% | 71% | 71% |
| 2 | 摘要 | 69% | 74% | 73% |
| 3 | 摘要 | 69% | 69% | 71% |

- 第一条曲线增量为 +1、-2 pp，第三条为 +5、-1 pp；另外两条没有同样形状。这是条件依赖性证据，不能概括为所有配置均支持递减。四条曲线来自同一研究、同一题库，不能视为四项独立研究。
- Table 3 同时列有 Cost $。例如 PubMedQA、两轮、不摘要，N=2/3/4 对应 6.00/9.00/12.02；未在本轮确定成本的归一化单位，不标成每题费用。
- **原文内部不一致，须保留疑点：**Table 3 标为 MedQA 的 SoM 分数可达 0.73，而 Table 2 的 MedQA 最佳值仅为 0.64；Table 3 标为 MMLU 的 SoM 最大值恰为 0.64，Table 2 的 MMLU 最大值为 0.73，疑似两列标题对调，但尚未用作者运行记录证明，禁止擅自交换。本文先保存 PubMedQA 三档数据；MedQA/MMLU 的正式数值提取应暂停到核对作者数据后。
- 本地 ST129 已有 55 行调和记录，但 comparison_type 是 A=36、C=18、NA=1，没有 Type B；现有数量字段多数记为 swept/NR。这解释了它为何没有进入“4 项研究、9 行”数量消融统计。

正式页面：https://proceedings.mlr.press/v235/smit24a.html

正式 PDF：https://raw.githubusercontent.com/mlresearch/v235/main/assets/smit24a/smit24a.pdf

作者代码：https://github.com/instadeepai/DebateLLM

本轮核对点值另存 `agent_count_st129_pubmedqa_points.csv`，只作为补提取工作表。

### 其他已核实原文实验

| 论文与发表状态 | 数量实验及原文位置 | 对 RQ2 的用途和限制 |
|---|---|---|
| MDAgents: An Adaptive Collaboration of LLMs for Medical Decision-Making，NeurIPS 2024，ST057 | §4.4、Fig. 6(a–b)，N=2/3/5/7；图中准确率标签依次 74.7/83.5/66.9/60.6%，3 个时达到所测峰值；同时给 API calls | 已纳入且正式发表。图注称医学 benchmarks 的结果，不能当作 MedQA 单独结果；动态招募及不同复杂度团队的具体控制、聚合单位仍需核实。现有调和文件 197 行无 Type B。图中的 5/7 不是二手解读中的 4/5 |
| Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?，NeurIPS 2025，Choi et al. | §3.2、Fig. 3，Qwen2.5，N=1/3/5；包含 MMLU Professional Medicine。Appendix A.2 说明该医学题库使用全部 272 道测试题 | 与本综述题库直接相关，新增候选优先筛查。医学曲线改善幅度很小；作者总体认为集成解释了很多收益。必须分别提取 MAD 与纯投票；图 3 的固定轮次需进一步追踪配置，未核实固定总预算 |
| TriageAgent: Towards Better Multi-Agents Collaborations for Large Language Model-Based Clinical Triage，Findings of EMNLP 2024 | §5.2、Fig. 3(a)，N=1–8，ESI 分诊；4 个时 Total Discordance 最低，随后较差；Table 3/4 给耗时和调用数 | 正式发表、医学实证。变化的是 role-specific agents，包含角色配置变化；Total Discordance 越低越好，不能直接写成准确率。临床分诊不自动满足本综述考试题库范围 |
| MedAide: Information Fusion and Anatomy of Medical Intents via LLM-based Agent Collaboration，Information Fusion 127，103743，2026 | 可访问作者版本 v3 §4.10、Fig. 12：2–6 阶段/代理；总体描述 4 阶段最佳、5–6 收益减弱；图是四类医疗任务的 GLEU，个别任务峰值可不同 | 已查到正式期刊版本；实验细节依据可访问作者稿。代理数与任务分工粒度共同变化，不能称纯数量效应，也不是 MCQ 准确率 |
| Learning to Break: Knowledge-Enhanced Reasoning in Multi-Agent Debate System（MADKE），Neurocomputing，2025，ST128 | 作者版 §5.4、Fig. 7–9，GPT-3.5 Turbo；变化 N 时固定最大讨论轮次=3，另单独变化轮次；报告一致性/正确性相关指标 | 正式发表且已纳入，但数量敏感性实验在 TriviaQA / HotpotQA，医学 MMLU 在另一个实验；不可把通用领域的数量曲线冒充医学曲线 |
| Many Heads Are Better Than One: Improved Scientific Idea Generation by A LLM-Based Multi-Agent System（Virtual Scientists / VIRSCI），ACL 2025 | Fig. 4，同时考察团队规模与轮次；作者报告 8 人、5 轮新颖性最高，继续扩张较差；两类学术数据集 | 同一框架内的团队规模实证，适合讨论协调与多样性；不是医学问答。固定轮次时提取规模曲线，作者的 inference cost 以人数×轮次为代理量，不是实测美元或 token 成本 |

原始来源：

- MDAgents 正式 PDF：https://proceedings.neurips.cc/paper_files/paper/2024/file/90d1fc07f46e31387978b88e7e057a31-Paper-Conference.pdf
- Debate or Vote 正式 PDF：https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf
- TriageAgent 正式页面：https://aclanthology.org/2024.findings-emnlp.329/
- MedAide 正式期刊：https://doi.org/10.1016/j.inffus.2025.103743；实验作者稿：https://arxiv.org/html/2410.12532v3
- MADKE 正式期刊：https://doi.org/10.1016/j.neucom.2024.129063；实验作者稿：https://arxiv.org/html/2312.04854v2
- Virtual Scientists 正式页面：https://aclanthology.org/2025.acl-long.1368/

### 额外候选与不能直接合并的证据

- **Multidisciplinary large language model agent teams for precision oncology enhance complex gynecologic oncology decision support（MDAT）**，medRxiv 2025，DOI 10.1101/2025.10.30.25339199。原文索引明确写固定 3/5/7/9 人团队；作者称理想区间 5–7，LLaMA-4 有平台。完整网页/PDF本轮直接打开失败，只核实到原站检索片段，尚未完成表格和团队成分审计；作为临床领域预印本候选，不能当已完成纯数量提取。https://www.medrxiv.org/content/10.1101/2025.10.30.25339199v1.full
- **Information-Theoretic Privacy Control for Sequential Multi-Agent LLM Systems**，arXiv:2603.05520。Tables 1–2，MedQA、串行 N=2/3/4/5，多个模型的 CE、Benign Succeeded 与隐私指标。Qwen-4B baseline 的 BS=0.94/0.92/0.90/0.88，MINE-Reg=0.88/0.85/0.83/0.81；这是串行深度和隐私训练设置，不等同于固定横向专家团，也不能把 BS 未经口径核对直接当原考试准确率。模型版本名称/训练与评估划分仍需审计，暂作预印本候选。https://arxiv.org/html/2603.05520
- **Mitigating Cognitive Biases in Clinical Decision-Making Through Multi-Agent Conversations Using Large Language Models: Simulation Study**，JMIR 2024，正式发表。16 病例、每配置重复 5 次；3 人、4 人、4-C 最终诊断正确数 51/80、55/80、61/80。但 4 与 4-C 是同人数不同专家/认知偏差导师角色；只有两个数量档位，不能画成三个数量档位。https://www.jmir.org/2024/1/e59439
- **AI Agents in Clinical Medicine: A Systematic Review**，2025，当前核实的 PubMed 记录为 medRxiv 预印本，PMID 40909853。其“4–5 个最佳、倒 U 型”来自跨研究架构/任务的关联，作者也承认异质性与基线差异；不是受控的同一框架数量实验，更不是新增原始研究。PMC/PubMed 收录不能证明正式期刊发表。https://pubmed.ncbi.nlm.nih.gov/40909853/；全文：https://pmc.ncbi.nlm.nih.gov/articles/PMC12407621/

### 发表状态修正与后续优先级

- EMR 已核实正式版本：Findings of IJCNLP-AACL 2026，3736–3752，附录 F / Fig. 5 是 MedQA 的代理数量实验；附录 G / Fig. 6 是经验检索数量，不要混淆。https://aclanthology.org/2026.findings-aacl.188/
- 优先补查 ST041 和 ST129 的遗漏数量条件，并审核 ST057 的图表聚合与控制设置；新增候选中优先审 Debate or Vote 的 Professional Medicine 曲线。
- 现有证据足以否定“从未研究过 / 没有多档数量实验”的笼统表述；尚不能给出跨框架统一最佳 N，或宣称 H1 普遍成立。是否进行正式检验取决于数据口径、独立性与不确定性，不能仅凭图形趋势作总体推断。
