# Batch 4 RQ 证据审查笔记（21 项研究）

审查方式：6 项有 reconciled 提取（ST005/ST026/ST033/ST090/ST097/ST104）；
9 项有本地全文按 grep 信号评审（ST040/ST047/ST054/ST061/ST068/ST111/ST118/ST125/ST140）；
6 项无 triage 映射或无本地全文（ST012/ST019/ST075/ST082/ST133/ST147）——评审级判定，extraction pending。

## 批内 per-RQ 证据计数

### RQ2（成本 / agent 数 / 自洽性）——本批出现 H4 关键证据
- **agent 数量消融：0/21 确认**（ST125 "three agents to 5"、ST068 移除式归因 = 候选，未验证）
- **自洽性比较：3/21** —— ST026（15 行 vs SC，delta −6.5..+5.8 混合，无成本）、ST090（8 行 vs SC，**带 usd+R**）、ST118（majority-vote 提及）
- **等预算 SC（带成本比值）：1/21 —— ST090 AgentFactory**（R 0.476–2.4，usd 0.17–1.59）：全 review 第二例（batch 1 ST079 之后），H4 首次可定量评估
- **成本报告：2 强 + 4 弱** —— 强：ST005（329 行 derived R）、ST090（44 行 usd + 40 行 R）；弱（定性）：ST068（−35% 削减声明）、ST047（latency/计算）、ST118（API/RAG）、ST125（token 级）

### RQ3（难度）——连续第三批 0 确认
- **确认分层：0/21**；未验证线索：ST140（stratified tiers）、ST068（tier 提及）
- RQ3 全 review 累计证据仍 = ST065（L1）+ ST130（L3）+ ST038（逐题 B 级）+ 外部 IRT 对齐路线（MedQA ASTRAL，已做）

### RQ4（协作机制）——编码消融 4 项，设计词汇持续扩容
- **编码机制消融：4/21** —— ST005（prompt_strategy ×15 + **m_topology ×33**，全部带 derived R）、ST090（backbone ×4）、ST097（**backbone ×36**，delta 至 +19.6）、ST104（m_context ×4，+39.6 离群待核）
- **设计级机制（新增词汇）**：迭代共识（ST012）、draft+reflection（ST019）、招募+置信融合（ST054）、复杂度评估+MDT（ST061）、**移除式归因**（ST068）、自演化+残差讨论（ST075）、persona roundtable（ST082）、信念驱动均衡+Meta-Agent（ST111）、工具增强 debate+Judge（ST118）、**拓扑×移除×人格×安全**（ST125）、信用分配提示优化（ST133）、五角色脆弱性（ST140）、MAD 多维基准（ST147）
- **机制级成本：2/21**（ST005 derived R、ST090 backbone 行 usd）

### RQ1（简要）
- 有实质比较证据：约 17/21；ST005（281 行）、ST097（60 行）、ST026（60 行）、ST090（32 行）、ST104（16 行）最厚
- ST026 的 3 基准 × 4 基线平衡设计是 RQ1 基线变异的干净模板

## 突出发现
1. **ST090 AgentFactory = H4 第二块拼图**：8 行 SC 比较带 usd+R（0.476–2.4）——MAS 增益发生在 0.5–2.4× SC 成本处；R<1 案例（+11.9 delta @ R 0.476 = MAS 更便宜且更好）是 H4 的最强单点证据。
2. **ST005（329 行）= 全 review 最大提取**：topology 消融 33 行 + prompt_strategy 15 行全带 derived R——RQ4 机制×成本证据最富；但成本是派生值非实测 USD。
3. **ST068 移除式归因 = H1 直接相关**：找最小有效 agent 集，成本降 35%——与 ST074（单调降）互补：一个说"少即是多"，一个说"更多更差"。
4. **ST125 MedSentry 安全族词汇**：consensus hijacking / 信息投毒 / 伪装专业性——RQ4 鲁棒性机制的新维度；拓扑×移除×人格三重消融设计。
5. **ST097 的基线缺口**：36 行 backbone 消融但"NO SINGLE-AGENT BASELINE EXISTS AT THIS BACKBONE"——单 agent 对照缺失限制 RQ1 解读（note 已标）。
6. **6 项无本地全文**（ST012/ST019/ST075/ST082/ST133/ST147）：全 review 累计待取全文 24 项。

## 与 H1/H4 的关系
- H1：ST068（归因优化最小集）+ ST074（单调降，batch 3）支持"少/递减"方向；ST129 混合、ST001 峰值 5。H1 证据 = 2 支持 + 1 混合 + 1 峰值，仍无严格递减曲线（每步增量缩小）呈报。
- H4：ST090（R 0.476–2.4 定量）+ ST079（R 0.8–1.8，batch 1）= 两项等预算证据；方向混合（ST090 +20.8/+11.9 正 vs −1.3/−0.5 负；ST079 +3.89/−5.22）；ST026/ST067/ST089 无成本不能判。**H4 首次可定量评估：MAS 通常优于 SC 但成本 1–2.4×，偶见更便宜且更好。**

## 待办（batch 4 引出）
- ST090：核实 usd 口径（0.17–1.59 是每題还是每 run）——H4 定量结论的关键
- ST104：核实 m_context +39.6 离群值
- ST125/ST068：拓扑与移除消融编码为正式 RQ4 Type B 行（提取候选）
- ST054/ST111：全文过简（疑似仅摘要级）——需取完整全文
- 6 项无全文研究：取全文（PM40669284、arXiv 2601.02854 等）