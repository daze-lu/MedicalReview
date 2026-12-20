# Batch 5 RQ 证据审查笔记（20 项研究）

审查方式：7 项有 reconciled 提取（ST027/ST034/ST041/ST048/ST062/ST091/ST119）；
3 项有本地全文按 grep 信号评审（ST076/ST083/ST112）；
10 项无 triage 映射或无本地全文（ST006/ST013/ST020/ST055/ST069/ST098/ST105/ST126/ST134/ST141）——评审级判定，extraction pending。

## 批内 per-RQ 证据计数

### RQ2（成本 / agent 数 / 自洽性）
- **agent 数量消融：2/20** —— ST041（Table 7 同领域 4/5/6 阶梯，增量 +1.6/+1.7——**尚未编码为 Type B 行，提取待做**）、ST048（3 vs 2，**跨 5 个 Claude 骨干一致 +1..+2pp**）；候选：ST027（pairs vs trios）、ST069（small-group 框架）
- **自洽性比较：2/20** —— ST041（18 行 vs SC，**带 usd 0.014**，delta −5.9..+6.8 混合）、ST112（consensus vs majority-vote 讨论，"debate merely reinforces consensus"）
- **等预算 SC：0/20 干净**（ST041 有 usd 无 R——部分）
- **成本报告：1 强 + 5 弱** —— 强：ST041（152 行 reported usd）；弱：ST062（Table 5 每題 LLM 调用数——稀有粒度）、ST076（token budget）、ST098（test-time scaling）、ST112（iterative tokens）、ST126（小模型成本效率框架）

### RQ3（难度）——第四批仍仅 1 确认 + 2 候选
- **确认分层：1/20** —— ST048（50 道抽样 hard 题，**hardness 判准未说明**，L3 证据）
- **未验证候选：2/20** —— ST076（difficulty + high-uncertainty cases）、ST112（23 道挑战任务 curated suite）
- **编码注意**：ST027 的 difficulty_level 列编码的是 **agent 排名**（best/middle/lowest-ranked）而非题目难度——不计入 RQ3
- RQ3 全 review 累计：ST065（L1 rubric）+ ST130（L3 一致性代理）+ ST048（L3 hard-50）+ ST038（逐题 B 级）+ 外部 IRT 路线（MedQA ASTRAL）

### RQ4（协作机制）——编码 4 项，设计词汇再扩容
- **编码机制消融：4/20** —— ST041（debate/hierarchy/recruitment + 多样性对照 +4.9 单独记）、ST048（n_agents ×5）、ST062（role/rounds/verify ×7 行）、ST119（batch_size/context ×4 行）
- **设计级机制（新增词汇）**：planner-executor-verifier（ST006）、MEDAGENTS/MDAGENTS 讨论（ST013）、专家输入协作（ST020）、pairs/trios + 人机讨论（ST027）、MCTS+双记忆（ST034）、聚合验证器（ST055）、四角色 small-group（ST069）、结构化 debate+MoA 混合（ST076）、**经验挖掘/复用**（ST083）、状态机多模态（ST091）、并行图检索链+合成（ST098）、自适应路由+共享前缀信用（ST105）、非对称认知势能 debate（ST112）、Actor-Reflector 跨实例（ST119）、小模型 MoA 联盟（ST126）、**6+ 框架统一比较**（ST134 MASLab）、critic/generator（ST141）
- **机制级成本：1/20**（ST041 usd 有但无 R）

### RQ1（简要）
- 有实质比较证据：约 17/20；ST034（231 行）、ST041（90 行 6 学科）、ST062（80 行 4 基准）、ST119（24 行）最厚
- ST013 是**最干净的单 vs 多 agent 直接对比形式**（西语医学考试）；ST034 有 4 类基线（含 RAG + tools）

## 突出发现
1. **ST041 MedAgents：Table 7 阶梯未编码**——4/5/6 同领域阶梯（+1.6/+1.7 增量）是评审已核实的 agent 数量证据，但 reconciled 里没有 Type B 行；**提取待做**（与 ST129 同流程）。多样性对照（+4.9，6 领域）按前评审修正单独记 RQ4 证据，不混入数量阶梯。
2. **ST048 跨骨干一致性**：MAD3>MAD2 在 5 个 Claude 变体上全部 +1..+2pp——罕见的泛化性 agent 数量证据；但 hardness 判准未说明（L3 弱证据）。
3. **ST083 EMR：H1 混淆警示**——经验库随 agent 数量增长不固定（前评审已核实），数量效应与经验积累混淆；**0 条 reconciled 行**（已纳入未提取）——机制证据的优先提取候选。
4. **ST062 每題 LLM 调用数**（Table 5）：RQ2 成本侧的稀有粒度（调用计数而非 USD）。
5. **ST034 231 行**：全 review 第二大提取；4 类基线（zero-shot/few-shot/RAG/tools）是 RQ1 基线变异的厚证据。
6. **ST141 Self-BioRAG 角色vs实例 caveat**：与 ST102/ST139 同族（单权重 critic/generator 角色）——ARB 需一次裁定覆盖三项。
7. **10 项无本地全文**：全 review 累计待取全文 ~34 项（batch 1-5）。

## 与 H1/H4 的关系
- H1：本批新增 ST041（增量 +1.6/+1.7——近似恒定而非递减）与 ST048（+1..2 一致）支持"更多略好"；与 batch 3 ST074（单调降）、batch 4 ST068（最小集优化）方向相反——**H1 证据正面冲突**：4 项研究 3 种方向（略好/单调降/混合）。无严格递减曲线呈报。
- H4：ST041 SC 行带 usd（混合 delta）但无 R；ST112 consensus-vs-vote 讨论（"debate merely reinforces consensus"——支持 vote/SC 不劣于 debate 的旁证）。等预算定量证据仍只有 ST079（R 0.8-1.8）+ ST090（R 0.476-2.4）。

## 待办（batch 5 引出）
- ST041：Table 7 阶梯编码为 Type B n_agents 行（提取候选，流程同 ST129）
- ST083：正式提取（0 行；经验挖掘机制 + H1 混淆注记）
- ST048：hardness 判准核实（RQ3 L3→L2 升级候选）
- 角色vs实例口径裁定：ST102/ST139/ST141 三项一次裁
- 10 项无全文研究：取全文（PM41708802/PM40336004 + arXiv 2609.05069/2609.15161/2603.06801 已有，其余需取）