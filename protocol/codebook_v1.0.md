# Codebook v1.0（G0 冻结稿，plan §10.1）

- **状态**：**草案，待 ARB（用户）确认后冻结**。确认后打 git tag `codebook-v1.0`，此后的变更按 §11.4 登记在 `protocol/codebook_changelog.csv`。
- **依据**：25 篇 G0 样本的结构编码（R-A、R-B 独立编码，3 个独立代理裁定）。汇总结果见 `gate/G0/g0_summary.json`，脚本为 `gate/G0/summarize.py`。
- **只用了结构信息**：冻结的各项内容都来自结构字段的出现频次和分布，没有读取任何结局数值。按 A-001 与 D-006，试点阶段曾经见过结局数据，所以冻结决定标记 `seen_any_result_data = Y`。

## 1. 机制 flags（plan §3.4）

**保留规则**：至少 3 项研究的作者自跑 MAS 臂出现该机制，就保留为独立 flag；不足 3 项的并入 `other` 并在表注列名。只有引用、没有自跑的 MAS 臂不计入频次。

| flag | 含义（判定细则见 `gate/G0/adjudication_rules_v1.md` §2） | 出现研究数 | 决定 |
|---|---|---|---|
| `m_debate` | 代理就答案互相反驳、说服或修改 | 15 | 保留 |
| `m_parallel` | 同一轮内多个代理独立作答后再交换 | 14 | 保留 |
| `m_early_stop` | 有停止规则（达成共识即停，或只在出现分歧时才辩论） | 13 | 保留 |
| `m_hier` | 上级代理汇总下级输出（含 summarizer、moderator 角色） | 12 | 保留 |
| `m_verify` | 有专门的验证或批评代理（或步骤） | 11 | 保留 |
| `ctl_adaptive` | 按难度、复杂度或题型路由到不同配置 | 11 | 保留（控制策略） |
| `m_role` + `m_role_type` | 有明确分工；医学专科角色 / 通用功能角色 | 17 | 保留 |
| `m_hetero` | 不同代理使用不同的 LLM | 7 | 保留 |
| `m_recruit`（**新增**） | 按题动态招募专家角色（G0 中 `expert_recruitment` 出现于 7 项研究） | 7 | 新增为独立 flag |
| `m_rag` + `m_rag_source` | MAS 推理时检索外部知识 | 6 | 保留；按 plan §4.2 规则 3，只进 RQ3 的 RAG 专项 |
| `m_confidence` | 显式使用置信度或不确定性 | 5 | 保留 |
| `m_selfrefine` | 同一代理根据反馈修改自己的输出 | 4 | 保留 |
| `m_tool` | 调用检索以外的工具 | 2 | 并入 `other` |
| `m_memory` | 跨题目保留记忆或经验 | 2 | 并入 `other` |
| `m_finetuned` | 研究自己训练了代理所用模型 | 2 | 并入 `other` |
| `m_abstain` | 允许弃权或拒答 | 0 | 并入 `other` |

**分类描述变量**（不计频次，按取值描述）：
- `m_topology`：full / star / chain / tree / dynamic / NR。作者自跑的 MAS 臂中：full 10、star 9、dynamic 7、chain 2、NR 25。
- `m_context`：full / summary / answer_only / NR。
- `m_agg`：vote / judge / synthesis / rank / consensus / other / NR。

**`other` 中列名的机制**（各 ≤2 项研究）：`m_tool`、`m_memory`、`m_finetuned`、`search_over_architectures`（AFlow、ADAS 一类）、`knowledge_graph`、`majority_vote_fallback`、`graph_message_passing`，以及只出现过一次的机制。

## 2. 主对比因子（≤ 6 个，进入 Type B 主对比）

**选取原则**（与结局无关）：
- 在 G0 中出现 ≥ 5 项研究，保证有足够的 Type B 消融证据；
- 与 RQ3 或 H4 直接相关，要么影响收益，要么是成本杠杆；
- 各因子之间尽量正交；
- `m_rag` 按 §4.2 规则 3 不进入"协作收益"主表。

| # | 因子 | 研究数 | 入选理由 |
|---|---|---|---|
| F1 | `m_debate` | 15 | 交互本身（辩论/讨论 vs 独立作答后聚合），与 H4 直接相关 |
| F2 | `m_role`（`m_role_type` 分层） | 17 | 角色分工，特别是医学专科角色 |
| F3 | `m_hetero` | 7 | 异质模型组合，是"协作多样性"的来源 |
| F4 | `m_verify` | 11 | 验证或批评环节 |
| F5 | `m_early_stop` | 13 | 共识停止，是成本杠杆（影响 R） |
| F6 | `ctl_adaptive` | 11 | 按难度自适应，是成本杠杆，与 RQ4 相关 |

备选：`m_recruit`（7）、`m_hier`（12）、`m_confidence`（5）。ARB 可以替换，但主对比因子最多 6 个。

## 3. 代理数档与预算档（plan §3.3）

G0 中作者自跑的 MAS 臂：
- **代理数**：A1 1、A2 11、A3 10、A4 2、A5（动态）7、NR 22；
- **每题调用数**：B1 4、B2 5、B3 8、B4 4、NR 32。

**决定**：保持 §3.3 的切点不变（A1 = 2，A2 = 3–4，A3 = 5–7，A4 ≥ 8，A5 = 动态；B1 ≤ 3，B2 = 4–9，B3 = 10–29，B4 ≥ 30）。A1 与 A4 样本少，分析时若某 EG 内一档不足 3 项研究，就与相邻档合并，并在表注说明。每题调用数取主配置；有上下限的取中点，并同时报告上下限。

## 4. 模型规模带（plan §3.2）

G0 中 MAS 所用 backbone 按研究计：S1 5、S2 9、S3 6、S4 8、S5 0、S6（闭源或未披露）13。

**决定**：切点（S1 ≤ 4B，S2 4–10B，S3 10–35B，S4 35–90B，S5 > 90B 开源，S6 闭源未披露）与同带阈值（严格 0.15、宽松 0.30，按 log10 active params）保持不变。G0 期间没有找到更权威的既有分档。MoE 模型按 active params 计，例如 DeepSeek-V3 为 37B，属 S4。

## 5. 评测组（EG，plan §2.5）

EG 键为 `benchmark × 变体（语言、选项数） × split × 抽样方式`，抽样方式分全量 / 定种子子样 / 未说明抽样。**不同抽样方式不合并。**

| 组 | benchmark | G0 研究数 | 变体与说明 |
|---|---|---|---|
| **主组** | MedQA | 17 | 按变体分开：US 英文 4 选项、US 英文 5 选项、MedQA-CN（MCMLE）、MedQA-TW。官方 test 为 1,273 题（US）；MIRAGE 版视为 US 4 选项全量 |
| 主组 | MedMCQA | 9 | 公开 test 没有答案，多数研究用 dev（4,183 题）。按"dev 全量 / 子样"分组；论文把 dev 写成 "test" 的，按题数认定为 dev |
| 主组 | MMLU 医学子集 | 6 | **列名（解决 plan §13 第 4 项）**：anatomy、clinical_knowledge、college_biology、college_medicine、medical_genetics、professional_medicine，共 1,089 题（MIRAGE 与 Med-PaLM 口径）。只报告 MMLU 总体、不能分出医学子集的，不进入本组 |
| **次级组** | PubMedQA（选择题形式，yes/no/maybe） | 12 | 约定 C-1；自由问答、长答案变体不计入 |
| 次级组 | MedXpertQA（Text） | 3 | **新增到次级组**：G0 中出现 ≥ 3 项研究 |
| 次级组 | MedBullets；MMLU-Pro health；中文医考（CMExam、CMB、CMMLU-医学） | 各 1–2 | 按 plan §2.5 保留 |
| 描述层 | USMLE 样题、各国执业考试（EUNACOM、以色列神经科专科考试等）、HeadQA、MedExQA、MetaMedQA、RABBITS | 各 1–2 | 进入证据地图和描述表，不单独成组 |
| 拆分 | MedAgentsBench（难题子集合集） | 1 | 按其构成 benchmark 分别归组，并标注为"难题子集"抽样 |

## 6. 编码约定（由 G0 裁定产生）

| 约定 | 内容 |
|---|---|
| C-1 | 选择题形式的 PubMedQA 计入文本选择题（次级组）；自由问答变体不计 |
| C-2 | 臂的归类按 `adjudication_rules_v1.md` §1。无信息交换的投票或集成是对照臂，**与论文自己的称呼无关**；结果引自他文的 MAS 臂标为 `mas_comparator_cited`，不计入机制频次 |
| C-3 | "只在分歧时才辩论"记为 `m_early_stop = true`，不记为 `ctl_adaptive` |
| C-4 | `m_memory` 只计跨题目的记忆 |
| C-5 | `m_finetuned` 只计研究自己训练的模型；直接使用第三方已微调模型的，在备注中说明 |
| C-6 | 论文没有说明的模型属性按公认的公开事实编码，并标 `param_source = public`；闭源模型的参数量记 NR，规模带记 S6 |
| C-7 | 单一 LLM 在同一上下文中扮演多个角色，是对照臂 `single_llm_role_play`。**分别调用、有独立上下文的多角色链**（如 SEMA-RAG）暂按 MAS 处理，待 ARB 确认（见 `gate/G1_summary.md` §3） |

## 7. 待 ARB 确认

1. §1 的 flag 清单，以及新增的 `m_recruit`；
2. §2 的 6 个主对比因子；
3. §5 的 EG 划分，特别是 MedXpertQA 进入次级组、MedMCQA 按 dev 认定两处；
4. 约定 C-7，以及 `gate/G1_summary.md` 中关于 P4 的决定。

---

# 门禁③ 冻结决定（2026-10-02，ARB 职能由执行代理代行，见 D-016）

S3 全文筛选（548 条双评、138 份 report 纳入）产生了草案起草时没有的证据，以下四项据此裁定。

## 决定 1 · 保留全部 flag，不并入 `other`

草案拟把 `m_tool`(2)、`m_memory`(2)、`m_finetuned`(2)、`m_abstain`(0) 并入 `other`。**不采纳。**

**理由**：这些计数来自 G0 的 **25 篇**样本，而纳入集是 **137 项 study**。在 n=25 上判定"罕见"并不可靠，
而合并是**不可逆**的——记录一个 flag 的提取成本近于零，合并后想拆回来就得重读全文。
`m_recruit` 确认新增为独立 flag。

**冻结清单（13 个机制 flag + 2 个对照标记）**：
`m_debate`、`m_parallel`、`m_early_stop`、`m_hier`、`m_verify`、`m_role`(+`m_role_type`)、
`m_hetero`、`m_recruit`、`m_rag`(+`m_rag_source`)、`m_confidence`、`m_selfrefine`、
`m_tool`、`m_memory`、`m_finetuned`、`m_abstain`；对照标记 `ctl_selfconsistency`、`ctl_adaptive`。

## 决定 2 · 主对比因子取草案的 F1–F6，不变

F1 `m_debate`、F2 `m_role`、F3 `m_hetero`、F4 `m_verify`、F5 `m_early_stop`、F6 `ctl_adaptive`。
`m_parallel` 不单列：F1 已经承担"有交互 vs 独立作答后聚合"这一区分。

## 决定 3 · C-7 裁定（最重要的一条，直接取自 S3 的判定线）

**问题**：分别调用、各有独立上下文的多角色链（如 SEMA-RAG），算 MAS 臂还是对照臂？

**裁定**：**"分别调用 + 独立上下文"是必要条件，不是充分条件。**
该臂计为 MAS 臂，当且仅当**存在某个代理对另一个代理的产出做内容层面的裁决**
（评价、批评、裁定、选择、聚合）——即 S3 判定说明的 C-2 判定线。

- 满足：SEMA-RAG（A-Agent 作为 Evidence Arbiter 调和冲突）、带 Reflector/Critic/Judge 的流水线
- 不满足 → 对照臂 `pipeline_no_adjudication`：GeneGenie、MA-RAG 式的
  planner→retriever→synthesizer 链；仅传递检索证据或工具输出的角色分工

**为什么必须这样定**：S3 的 248 条 X1 正是按这条线排除的。若 codebook 用另一条线分类臂，
**提取阶段的臂归类就会与筛选阶段的纳入判定相互矛盾**——同一个系统在一处算多代理、在另一处不算。

据此补充约定：

| 约定 | 内容 |
|---|---|
| C-8 | 单模型自聚合（self-consistency、ensemble refinement、self-refine、单条自辩证轨迹）**一律是对照臂** `ctl_selfconsistency`，不是 MAS 臂。独立状态指分离的模型实例与独立上下文，不是同一实例的不同采样轨迹（A-R1） |
| C-9 | 若默认路径无交互（独立作答 + 投票或非 LLM 打分器），而内容裁决只是残余兜底（仅平票时启用），该臂按**对照臂**处理（A-R15） |
| C-10 | 多代理只用于造训练数据、知识图谱、奖励信号或训练期架构，而测试时为单模型推理 → 该臂不是 MAS 臂 |
| C-11 | 非 LLM 打分器（过程奖励模型、训练出的 reward/action head、conformal prediction、学习型重排、概率电路融合）做的聚合**不构成** MAS 交互；另起一个 LLM 评判推理链**构成** |

## 决定 4 · EG 划分确认，并据 S3 证据补一条

§5 的划分全部确认：MedXpertQA(Text) 进次级组、MedMCQA 按题数认定 dev、MMLU 医学六科目列名。

**补充（由 S3 的基准落差分析得出）**：298 条提到范围内基准名的记录中，**52 条（17.4%）从未用它评测**，
MMLU 医学科目的落差最高（20%）。因此 EG 归组的判据是**该基准是否真有被评分的结果**，
不是论文是否提到它。§5 原有的"只报 MMLU 总体、不能分出医学子集的不进本组"即此原则，现扩展到所有基准。

**另**：`eg_tier` 的强制降级见 `screening/S3/eg_tier_overrides.csv`（A-R16，4 条自建量表无效度证据 → `evidence-map`）。

## 决定 5 · G1 的 P4

由证据关闭：`per_item_available` 经核实为 6/25 = 0.24（两种分母一致），**RQ4 保留难度分层分析**，
不转为数据可得性调查。依据见 `gate/G1_summary.md` §5。

---

**门禁③ 以上决定生效即冻结。** 此后对编码体系的任何改动须经 `protocol/amendments.csv` 登记。
**`seen_any_result_data = Y`**：A 线试点已见过结局数据，本冻结的决定均不依赖结局数值
（依据为系统结构、评测设置与筛选判定），但此事实必须在条目 24c 如实报告。
