# Batch 6 RQ 证据审查笔记（20 项研究）

审查方式：5 项有 reconciled 提取（ST028/ST035/ST056/ST063/ST099）；
3 项有本地全文按 grep 信号评审（ST077/ST092/ST113）；
12 项无 triage 映射或无本地全文（ST007/ST014/ST021/ST042/ST049/ST070/ST084/ST106/ST120/ST127/ST135/ST142）——评审级判定，extraction pending。

## 批内 per-RQ 证据计数

### RQ2（成本 / agent 数 / 自洽性）
- **agent 数量消融：0/20 确认**（本批 reconciled 研究无 Type B n_agents 行）
- **自洽性比较：3/20** —— ST035（18 行 vs SC，delta −2.8..+24 混合含大正值）、ST063（8 行 vs SC **带 usd+R**）、ST099（6 行 vs SC，无成本）
- **等预算 SC：0/20 干净** —— ST063 有 R 但落在 0.8–1.25 窗口外（R 0.27–0.41，MAS 约为 SC 成本的 1/3）→ 属"成本效率"维度而非等预算
- **成本报告：1 强 + 5 弱** —— 强：ST063（40 usd + 32 R）；弱（定性）：ST042（escalation routing）、ST077（API 成本/延迟/隐私）、ST092（latency/API）、ST113（效率预算）、ST135（workflow）

### RQ3（难度）——本批出现最高证据级
- **确认分层：1/20 —— ST035 Catfish（L4 证据级，全部 337 行）**：调和编码中最高级（L1 ST065 临床 rubric < L3 ST130/ST048 代理/抽样 < **L4 ST035**）；判准需核实
- **候选：2/20** —— ST028（orchestrator 把 hard 题路由给专家——难度自适应路由，RQ3/RQ4 交叉）、ST092（difficulty 提及未验证）
- RQ3 全 review 累计确认：ST065（L1）+ ST130（L3）+ ST048（L3）+ **ST035（L4）** + ST038（逐题 B 级）+ 外部 IRT 路线

### RQ4（协作机制）——编码 2 项，设计词汇大幅扩容
- **编码机制消融：2/20** —— ST035（verify +14 / topology +11,+6 / prompt +5，author-run §5.4）、ST099（**recruit/hier/memory 三机制清洁单因素**，Pri/Con/Bul agents，6 行）
- **设计级机制（新增词汇）**：4-role MDT 自演化（ST007）、multi-doctor+chief 层级（ST014）、GP+specialist+KG（ST021）、hard-item 路由（ST028）、**Catfish 异议注入**（ST035）、routing↔collaboration 中间层（ST042）、**LLM judging 价值分析**（ST049）、support→dominant DAG（ST056）、conventional-method 基准（ST063）、7-role consensus matrix（ST070）、**4-paradigm 比较**（ST077）、planning/role-playing/polishing（ST084）、**memory+reflection+ethical overseer**（ST092）、pre-hoc failure risk（ST106）、**MI-regularized privacy control**（ST113）、PI delegation+planner-critic subteams（ST120）、heterogeneous-LLM 框架比较（ST127）、designer-executor workflow（ST135）、4-role KG debate（ST142）
- **机制级成本：1/20**（ST063 SC 行 usd+R）

### RQ1（简要）
- 有实质比较证据：约 15/20；ST035（337 行）、ST099（54 行）、ST063（32 行）、ST056（11 行含 stronger-model 基线）
- 基线类型亮点：ST056 **stronger-model-than-any-MAS-member** ×3（强基线对照）；ST063 conventional-method 基准（跨研究可比性）

## 突出发现
1. **ST035 Catfish = RQ3 最高证据级（L4）+ 新机制族**：异议注入（"silence is not consensus"）打破一致性偏差；337 行提取；L4 分层判准需核实（若属实，RQ3 证据等级覆盖 L1–L4 全谱）。
2. **ST063 MedAgentBoard = 第三个带成本 SC 比较，但落在等预算窗口外**（R 0.27–0.41：MAS 便宜 3 倍但准确率多数更差）——H4 的**成本效率维度**：等预算证据（ST079/ST090）之外补上"便宜但差/贵但好"的权衡轴。
3. **ST099 MDTace = 最清洁的单因素 RQ4 消融模板**：recruit/hier/memory 三机制 × MedQA/PubMedQA 双基准，6 行 Type B 全部单因素——可作为机制消融编码的范式。
4. **RQ4 设计词汇在 batch 6 大幅扩容**：隐私（MI-regularization）、鲁棒性（failure-risk pre-hoc）、paradigm/框架比较（Meissa/X-MAS/MASLab 三家）、judging 价值分析（ST049）——机制分类学需要扩展（现有 m_* 标志可能不够覆盖）。
5. **12 项无本地全文**：全 review 累计待取全文 ~46 项（batch 1-6）——extraction pending 是最大共性缺口。

## 与 H1/H4 的关系
- H1：本批无新增 agent 数量消融（0/20）——H1 证据池不变（ST074 单调降 / ST041 阶梯待编码 / ST048 一致 +1..2 / ST129 混合 / ST068 最小集 / ST001 峰值 5）。
- H4：ST063 补上成本效率维度（MAS 1/3 成本、准确率多数差）；ST035/ST099 SC 行无成本。定量等预算证据仍 = ST079（R 0.8-1.8）+ ST090（R 0.476-2.4）两项。

## 待办（batch 6 引出）
- ST035：核实 L4 难度判准（RQ3 证据等级定义）
- ST063：核实 pub_status（S3 空白）+ R 口径（usd 2.13–4.32 是否每題）
- ST099：SLAKE 是否多模态（C-5 两层规则）
- ST049/ST077/ST127：paradigm/judging 机制词汇→ m_* 标志覆盖度检查（RQ4 分类学扩展候选）
- 12 项无全文研究：取全文（PM41501128 等 + arXiv 2607.17266）