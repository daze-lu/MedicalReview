# Batch 2 RQ 证据审查笔记（21 项研究）

审查方式：9 项有 reconciled 提取（ST002/ST017/ST038/ST045/ST052/ST059/ST080/ST095/ST130）；
6 项有本地全文按 grep 信号评审（ST031/ST066/ST073/ST088/ST102/ST138）；
6 项无 triage 映射且无本地全文（ST010/ST024/ST109/ST116/ST123/ST145）——评审级判定，extraction pending。

## 批内 per-RQ 证据计数

### RQ2（成本 / agent 数 / 自洽性）
- **agent 数量消融：1/21** —— ST002 GoA（3 vs 6，+1pp；**注意调和行 n_agents=4 是已知提取错误，修正待做**）
- **自洽性/投票比较：3/21** —— ST002（13 行 SC，delta −2.65..+4.48 含负值）、ST052（vote-no-exchange 基线，delta −6.0..+0.4 **主要为负**）、ST066（"SC 更强"提及，未验证）
- **等预算 SC（带成本比值）：0/21** —— 本批无近等预算 SC 证据（batch 1 仅 ST079 一例）
- **成本报告：4/21** —— ST031（6× API 调用削减）、ST052（derived-from-architecture，R=2.0）、ST059（13 行 usd + 6 行 R）、ST102（20× token 成本削减声明）；全部是削减倍数/派生值，**无一项是每題 USD 口径**（batch 1 仅 ST129 有打印 USD）

### RQ3（难度）——持续薄弱
- **难度分层：1/21** —— ST130 MedBench（**L3 证据**：模型间初始一致性比值作难度代理，非外部难度标签）
- **逐题数据：1/21** —— ST038 GuidelineGuard（per_item_available TRUE，B 级）
- 难度提及但未验证：ST073（harder benchmarks）、ST088（difficulty proxies + stratified sampling）
- 对比 batch 1（ST065 L1 clinician rubric + A 级逐题）：RQ3 全 review 证据 = 2 项研究（ST065 强、ST130 弱代理）

### RQ4（协作机制）——设计词汇丰富，编码消融少
- **编码机制消融：5/21** —— ST002（aggregation +2.12）、ST038（verification，delta −1.7..−10 移除即损）、ST052（stance-debate vs vote，R=2.0）、ST080（memory/hierarchy/debate 3 机制 8 行，hier 最大 +7.4）、ST130（debate ≈0）
- **设计级机制（无编码消融）：14/21** —— debate+summarizer（ST010）、peer-review 迭代（ST017）、状态机（ST024）、message-passing（ST031）、routing（ST045/ST116）、researcher-decider（ST066）、context/refine/verify（ST073）、模态专家（ST088）、roles-internalized（ST102）、latent-text 协议（ST109）、四模块编排（ST123）、角色对话+工具（ST138）、adjudicator-debate（ST145）
- **机制级成本：1/21**（ST052 R=2.0）

### RQ1（简要）
- 有实质比较证据：约 17/21；ST130（144 行）、ST002（58 行）、ST095（64 行 6 基准多语）、ST080（22 行）最厚
- 基线类型亮点：ST045 **human-comparator**（稀有基线型）；ST038/ST095 **single-agent-RAG**（检索对照）；ST052 **multi-model-vote-no-exchange**（弱 MAS 对照）

## 突出发现
1. **ST052 Consistency Illusion：debate 输给简单投票**（delta −6.0..+0.4）——H4 方向的重要反例证据：多模型无交流投票 ≥ 立场辩论。
2. **ST038 GuidelineGuard：验证机制移除即损**（PubMedQA −10/−8.8）——RQ4 verification 机制的最干净证据；且逐题数据可用。
3. **ST066 DERA：SC 强于双agent对话**（提及级）——若全文核实，是 H4 的又一体现（batch 内无等预算数据）。
4. **成本证据形态差**：本批 4 项成本全是削减倍数/派生值；每題 USD 口径仍只有 ST129（batch 1）+ ST059/ST079（reported 但口径未断言）。
5. **ST002 提取错误未修**：n_agents=4 应为 3（论文"6 选 3"）；AGENT_LEVELS ("ST002","topk6"):(4,6) 也需同步改 (3,6)——列入待办。
6. **新纳入研究首评**：ST138 AgentClinic（npj DM，多模态基准 → C-5 两层规则）、ST145 BLUEmed（ICHI 2026，无本地全文）均标 extraction pending。

## 与 H1/H4 的关系
- H1：本批仅 ST002 一个 agent 数对比（+1pp，6>3 微弱正向）——与 batch 1 的 ST129（混合）、ST001（峰值 5）合并看，仍无单调递减证据。
- H4：ST052（vote ≥ debate）+ ST066（SC ≥ dialogue，未验证）+ batch 1 ST079（近等预算 SC ±）——方向证据在积累但**等预算窗口**仍只有 ST079 一项。

## 待办（batch 2 引出）
- ST002：n_agents=4→3 调和修正 + AGENT_LEVELS 同步（(4,6)→(3,6)）
- ST010/ST024/ST109/ST116/ST123/ST145：取全文后正式审查（无本地文本）
- ST066：全文核实 SC-vs-dialogue 比较形式（H4 证据升级候选）
- ST073/ST088：难度分层声明核实（RQ3 候选）