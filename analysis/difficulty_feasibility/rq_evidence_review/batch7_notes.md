# Batch 7 RQ 证据审查笔记（20 项研究）——末批

审查方式：11 项有 reconciled 提取（ST008/ST015/ST022/ST029/ST036/ST050/ST057/ST064/ST100/ST121/ST128）；
4 项有本地全文按 grep 信号评审（ST071/ST085/ST093/ST107）；
5 项无 triage 映射或无本地全文（ST043/ST078/ST114/ST136/ST143）——评审级判定，extraction pending。

## 批内 per-RQ 证据计数

### RQ2（成本 / agent 数 / 自洽性）——本批成本证据最厚
- **agent 数量消融：1/20** —— ST008 MCC（3 vs 4，−1.5pp，**带 usd 0.02**——罕见的消融+成本组合）
- **自洽性比较：4/20** —— ST057（25 行 vs SC **带 R 1.55/3.38 + 全测试集 USD 55.24 vs 172.43**）、ST121（6 行 vs SC **带 R 1.159–57.043 效率谱**）、ST128（4 行无成本）、ST085（比较词汇提及）
- **等预算 SC：1/20 —— ST121（R 1.159 delta +4.6）**：全 review 第四例（ST079 R 0.8-1.8 / ST090 R 0.476-2.4 / ST063 R 0.27-0.41 之后）
- **成本报告：3 强 + 4 弱** —— 强：ST057（164 reported + 37 R + 全测试集 USD——稀有粒度）、ST121（18 R）、ST008（63 usd）；弱：ST015（mixed）、ST036（derived R）、ST085（re-encoding 分析）、ST107（调用数平价）

### RQ3（难度）——分层证据 +2 确认
- **确认分层：2/20** —— ST022（44 行 study-reports-stratification，判准待核）、ST057（8 行 L2）
- **设计级线索：3/20** —— ST071（6 MAS × 6 数据集分层抽样）、ST093（难度分级路由：easy 题不需精细推理）、ST015（整 EG = hard 子集）
- RQ3 全 review 累计确认：ST065（L1）+ ST035（L4）+ ST130（L3）+ ST048（L3）+ ST022（待核）+ ST057（L2）+ ST093/ST071/ST015（设计级）

### RQ4（协作机制）——编码 3 项，审计/递归/潜通信新族
- **编码机制消融：3/20** —— ST022（**m_debate ×20 + ctl_adaptive ×8 = 28 行，全 review 最多编码消融**）、ST008（n_agents + m_hetero）、ST050（selfrefine ×1，**累积阶梯 caveat**）
- **设计级机制（新增词汇）**：tumor-board+指南检索+共识（ST029）、staged hypothesis+adversarial critique（ST036）、RAG 失败分析（ST043）、三段式逻辑树（ST050）、solo/MDT/ICT 自适应团队（ST057）、inner/inter-group 分层辩论（ST064）、**6 架构审计矩阵**（ST071）、draft+selection（ST078）、**KV-cache 潜通信因果审计**（ST085）、RL 路由（ST093）、异构验证层（ST100）、**推理记忆+比较 Reviewer**（ST107）、配置学习（ST114）、critique+Judge 选择（ST121）、知识增强 judge（ST128）、**递归角色**（ST136）、**后验池化（Blackwell）**（ST143）
- **机制级成本：3/20**（ST057 SC 行 R+USD、ST121 SC 行 R、ST008 agent 行 usd）

### RQ1（简要）
- 有实质比较证据：约 18/20；ST057（152 行 6 基线）、ST008（53 行）、ST064（24 行双语）、ST128（20 行 5 基线含 stronger-model）最厚
- 强基线对照：ST128 有 stronger-model-than-any-MAS-member 基线（与 ST056/ST079 同族）

## 突出发现
1. **ST057 MDAgents = 成本证据粒度之最**：全测试集 USD（CoT 55.24 vs Ours 172.43）+ 调用计数（Solo 6.0/Group 20.3/Adaptive 9.3，prior analysis）+ 152 行 6 基线——RQ2 成本侧的锚点研究。
2. **ST121 iMAD = 效率谱证据**：R 1.159–57.043（选择性辩论把成本压低最多 57×）；R 1.159 落等预算窗（第四例）；per_item TRUE。pub_status 空白需同步（AAAI 2026 Oral per verdict3b）。
3. **ST022 = 编码消融之最**：28 行单因素机制消融（debate ×20 + adaptive ×8）——RQ4 机制×增益证据的主干；难度分层 44 行（判准待核，RQ3 升级候选）。
4. **ST008 = 消融+成本+rare 组合**：3vs4 agent 消融带 usd；per-item A 级（1,273 例已解析）；consensus stopping + ties 设计。
5. **新机制族入库**：潜通信 KV-cache 因果审计（ST085）、递归角色（ST136）、后验池化 Blackwell（ST143）、推理记忆（ST107）、审计矩阵（ST071）——m_* 标志覆盖度需扩展（batch 6 notes 已提）。
6. **ST050 累积阶梯 caveat**：Table 4 step-wise cumulative ablation 多因素混淆——RQ4 编码时须标注非单因素。
7. **5 项无本地全文**（ST043/ST078/ST114/ST136/ST143）：全 review 累计待取全文 ~51 项（batch 1-7）。

## 与 H1/H4 的关系（全 review 汇总视角见 landscape）
- H1：ST008（−1.5，4 agent 略差）加入"更多更差"阵营（ST074 单调降）；与"更多略好"（ST041/ST048/ST002）和混合（ST129）并存——方向证据仍冲突，无严格递减曲线。
- H4：等预算窗第四例（ST121 R 1.159 +4.6）；效率谱（R 至 57×）补上"成本压缩"维度——H4 开始可答：MAS vs SC 的精度差在 1–3× 成本带内，选择性机制可把成本压到 1/57。

## 待办（batch 7 引出）
- ST022：难度分层判准核实（44 行——RQ3 升级候选）
- ST121：pub_status 同步（AAAI 2026 Oral）
- ST057：全测试集 USD 口径核实（是否含推理 token）
- ST050：累积阶梯拆分为单因素行（提取候选）
- 5 项无全文研究：取全文