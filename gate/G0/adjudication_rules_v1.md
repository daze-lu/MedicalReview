# G0 裁定规则 v1（2026-09-25，裁定开始前冻结）

R-A 与 R-B 的结构编码存在分歧时，由独立裁定代理回到原文，按本规则给出**建议裁定**，最终由 ARB（用户）确认或抽查（A-001）。本规则只涉及结构口径，**不引用、不记录任何结局数值**。规则在任何裁定开始前写定；如需修改，按 §11.4 登记。

## 1. 臂的归类

| 情形 | 归类 |
|---|---|
| ≥2 个 LLM 代理，产生最终答案前有明确信息交换（讨论、辩论、批评、审议、层级汇总、裁判） | MAS 臂 |
| 多个模型或多次采样各自作答，只做投票或加权合并，没有任何信息交换（无论论文是否称之为 multi-agent） | 对照臂 `majority_vote_no_interaction` 或 `self_consistency` |
| 单一 LLM 在一次调用或同一上下文中扮演多个角色，没有独立状态 | 对照臂 `single_llm_role_play` |
| 单代理 + 检索 / 单代理 + 工具（含 ReAct 式单代理循环） | 对照臂 `single_agent_rag` / `single_agent_tools` |
| MAS 臂的结果由作者本人运行 | `mas_proposed` 或 `mas_comparator_run` |
| MAS 臂的结果引自他文，作者没有重跑 | `mas_comparator_cited`，保留记录，但**不计入**机制频次 |
| 论文只描述、从未在医学选择题上运行的系统 | 不作为臂，写入 notes |

同一架构换不同 backbone 运行，仍记为一个臂，backbone 另列。

## 2. 机制 flags（按 plan §3.4 候选清单）

- `m_debate`：代理之间就答案互相反驳或说服（含多轮讨论后修改答案）。
- `m_hier`：存在层级汇总，即上级代理汇总下级代理的输出。
- `m_parallel`：同一轮内多个代理独立并行作答后再交换。
- `m_topology`：取 full / star / chain / tree / dynamic / other。
- `m_context`：取 full / summary / answer_only。
- `m_rag`：MAS 在推理时检索外部知识；`m_rag_source` 记录来源。
- `m_tool`：调用检索以外的工具，如代码执行、计算器、网页浏览、API。
- `m_memory`：跨题目保留经验、案例或记忆。只在单题内部保留上下文的不算。
- `m_role`：代理有明确分工。`m_role_type` 取医学专科角色或通用功能角色（批评者、规划者等）。
- `m_hetero`：不同代理使用不同的 LLM。
- `m_finetuned`：本研究**自己训练**了代理所用的模型。直接使用第三方已微调模型不算，但要在 notes 注明。
- `m_agg`：取 vote / judge / synthesis / rank / consensus / other。
- `m_confidence`：显式使用置信度或不确定性，如加权、阈值、校准。
- `m_verify`：有专门的验证或批评代理（或验证步骤）检查其他代理的输出。
- `m_selfrefine`：同一代理根据反馈修改自己的输出。
- `m_abstain`：允许弃权或拒答。
- `m_early_stop`：有停止规则。达成共识即停止、只在代理出现分歧时才进入辩论，都算 `true`。
- `ctl_adaptive`：按题目难度、复杂度或类型**路由**到不同配置（如代理数、专家数），记为自适应。

`other_mechanisms` 用简短标签记录，词表优先使用：`expert_recruitment`（按题动态招募专家）、`knowledge_graph`、`moderator`、`summarizer`、`reflection`、`search_over_architectures`（架构搜索，如 AFlow、ADAS）、`reinforcement_learning`、`logit_aggregation`、`graph_message_passing`。

## 3. 分歧裁定的默认原则

1. 以原文为准。写出节号、表号或图号，但不写结果数字。
2. 原文确实没有说明时取 `unclear`，不猜测。模型的公开属性按下一条处理。
3. 论文未说明模型属性时：开源权重、参数量、是否 MoE、是否推理模型，按**广为人知的公开事实**编码，并标 `param_source = public`。闭源模型的参数量和 MoE 状态一律记 `NR` / `unclear`，规模带记 S6。
4. 枚举值取预设取值；字段不适用时写 `n/a`，例如没有 MAS 臂、没有消融。

## 4. G1 指标（plan §10.2）的操作定义

| 指标 | 判 `true` 的条件 |
|---|---|
| P1 核心三维匹配 | 至少在一个医学选择题评测上，存在单代理基线满足三条：与 MAS 臂**同一 checkpoint**；**同一 benchmark / split / 子集**；**同一题目集**（同一批题，或论文明确说明相同）。基线数字引自他文、且无法确认同题者，判 `false` |
| P2 R 可推算 | 论文报告了主配置下 MAS 每题 LLM 调用数，或能由架构描述写出明确的推算式；单代理基线按 1 次调用计（self-consistency 按 k 次） |
| P3 内部消融 | 作者在同一论文内改变了代理数，或增删、替换了某个机制组件，并报告了对应结果；是否一次只改一个因子另行记录 |
| P4 难度或逐题 | 按难度分层报告结果（难度来源不限，另记证据等级 L1–L4），或逐题结果、预测文件公开可得。只评测"难题子集"而不分层的，不算 |
| P5 重复或区间 | 同一配置重复运行 ≥2 次，或报告了 SD、CI、统计检验 |

**分母**：主分析按 plan 字面，分母为全部 25 篇；另报告两位编码者与裁定一致认为 `llm_mas = true` 且 `text_medical_exam_mcq = true` 的子集，作为补充。两种分母导致的决策不一致时，提交 ARB。

## 5. 预算与规模的汇总口径（供 codebook 使用）

- **每题调用数**：按论文主配置计算。有上下限的（如共识后提前停止），同时记录最小值、最大值；论文报告了平均值的，记平均值及出处。
- **代理数**：取主配置中参与推理的 LLM 代理实例数，包括汇总者和裁判；另记"专家代理数"（不含汇总者和裁判）。
- **规模**：记录 active params（MoE 取 active），单位 B。
- **EG 键**：`benchmark × split × 抽样方式`。抽样方式取：全量 / 定种子子样 / 未说明抽样。
