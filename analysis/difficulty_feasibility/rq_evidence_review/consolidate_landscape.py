#!/usr/bin/env python3
"""Consolidate the 7 batch verdict CSVs into rq_evidence_landscape.md.

Answers: how much evidence exists across the 144 included studies to answer
RQ1-RQ4, with depth on RQ2/RQ3/RQ4. Aggregates Y/partial/N flags from
batch{1..7}_verdicts.csv, lists the studies behind each RQ evidence type,
and embeds the curated assessment from the seven batch notes.
"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "rq_evidence_landscape.md"

rows = []
for n in range(1, 8):
    with (HERE / f"batch{n}_verdicts.csv").open() as f:
        rows.extend(list(csv.DictReader(f)))

n_studies = len(rows)
n_rec = sum(1 for r in rows if (r.get("has_reconciled") or "").strip() == "Y")


def y_list(field):
    return sorted(r["study_id"] for r in rows if (r.get(field) or "").strip().upper().startswith("Y"))


def partial_list(field, word):
    out = []
    for r in rows:
        v = (r.get(field) or "").strip()
        if v and not v.upper().startswith("Y") and word.lower() in v.lower():
            out.append(r["study_id"])
    return sorted(out)


def fmt(ids):
    return ", ".join(ids) if ids else "(none)"


# ---- aggregates ----
rq1_gain = y_list("rq1_gain_matched")
rq1_strong = y_list("rq1_strongest_single")
rq2_agent = y_list("rq2_agent_ablation")
rq2_agent_pos = partial_list("rq2_agent_ablation", "possible")
rq2_cost = y_list("rq2_cost")
rq2_cost_part = partial_list("rq2_cost", "partial")
rq2_cost_pos = partial_list("rq2_cost", "possible")
rq2_sc = y_list("rq2_sc")
rq2_eqb = y_list("rq2_sc_equal_budget")
rq2_eqb_part = partial_list("rq2_sc_equal_budget", "partial")
rq3_strat = y_list("rq3_stratified")
rq3_strat_pos = partial_list("rq3_stratified", "possible")
rq3_hard_other = y_list("rq3_hard_other_gain")
rq3_cost_diff = y_list("rq3_cost_by_difficulty")
rq4_mech = y_list("rq4_mech_ablation")
rq4_mech_part = partial_list("rq4_mech_ablation", "partial")
rq4_mech_pos = partial_list("rq4_mech_ablation", "possible")
rq4_mech_cost = y_list("rq4_cost_by_mech")
rq4_mech_cost_part = partial_list("rq4_cost_by_mech", "partial")

strength = Counter((r.get("evidence_strength") or "?").strip() for r in rows)
answerable = Counter()
for r in rows:
    for rq in (r.get("answerable_rqs") or "").split(";"):
        rq = rq.strip().split("(")[0].strip()
        if rq:
            answerable[rq] += 1

md = f"""# RQ 证据格局（144 项纳入研究，7 批逐一审查汇总）

生成：2026-12-20，由 batch{{1..7}}_verdicts.csv 汇总（consolidate_landscape.py）。
审查深度：{n_rec} 项有 reconciled 结构化提取（行级证据），{n_studies - n_rec} 项全文/评审级（extraction pending）。
证据强度分布：{dict(strength)}。

## 总览：四个 RQ 能答到什么程度

| RQ | 判定 | 核心数字 |
|----|------|---------|
| RQ1 增益幅度+基线变异 | **可答（最强）** | {len(rq1_gain)}/{n_studies} 项有匹配基线比较；调和 Type-A 行 2,264 条；基线变异证据厚（4–7 配置常见；强模型/人类/RAG/工具对照各有代表） |
| RQ2 成本/agent 数/SC | **部分可答（三子问不等厚）** | agent 数量证据 ~{len(rq2_agent)+len(rq2_agent_pos)} 项（H1 方向冲突）；成本 ~{len(rq2_cost)+len(rq2_cost_part)+len(rq2_cost_pos)} 项（比值形态可答，每題 USD 仅 ~6）；等预算 SC Y {len(rq2_eqb)} 项（定量 R 窗 3 + 提及级 4）+ partial {len(rq2_eqb_part)} 项（H4 窄窗可答） |
| RQ3 难度 | **仅凭发表聚合证据基本不可答；外部路线可部分答** | 确认分层 {len(rq3_strat)} 项；**配对 hard-vs-other 增益 {len(rq3_hard_other)} 项**；按难度成本效益 {len(rq3_cost_diff)} 项；逐题 A 级 2 项（ST008/ST065）+ 外部 IRT 路线已做（MedQA ASTRAL） |
| RQ4 协作机制 | **部分可答（精度厚、成本薄、分类学需扩）** | 编码机制消融 {len(rq4_mech)} 项（+{len(rq4_mech_part)} 部分 +{len(rq4_mech_pos)} 候选）；机制级成本 {len(rq4_mech_cost)} 项（+{len(rq4_mech_cost_part)} 部分）；设计词汇 ~100 项但 m_* 标志覆盖不足 |

## RQ2 细目（重点）

### (a) agent 数量 → H1（每增一 agent 收益递减）
- **编码消融行**：ST129（2/3/4 梯 × 4 配置，12 行，带 usd+R——全 review 最强）、ST074（1/3/5 初始专家，单调降 88.14→87.98→80.28，带 usd 两侧定价）、ST048（3vs2 × 5 Claude 骨干，一致 +1..2pp）、ST008（3vs4，−1.5pp，带 usd 0.02）、ST002（3vs6，+1pp；调和行 n_agents=4 为已知提取错误待修）
- **论文级未编码（flag=Y，无行级提取）**：ST041（Table 7 同领域 4/5/6 阶梯 +1.6/+1.7 增量；多样性对照 +4.9 单独记 RQ4）、ST068（移除式归因最小集，成本 −35%）、ST001（N∈{{3,5,7}} 峰值 5，图内值）、ST125（3→5 未验证）、ST069（四角色小组构成）；设计级线索（flag=N，未计入）：ST027（pairs/trios 未验证）
- **H1 判定**：方向证据**冲突**——更多略好（ST041/ST048/ST002/ST068）vs 更多更差（ST074/ST008）vs 混合/峰值（ST129/ST001）。**无研究呈报严格递减曲线**（每步增量缩小）。与稿件现状一致：RqLadderThree=2（ST074+ST129），k≤4 → sign test 不可跑，H1 只能"候选支持"。

### (b) 推理成本
- **定量（usd/R）**：ST129（配置级 USD + R 1.33–2.02）、ST074（usd 5.01 两侧定价）、ST057（**全测试集 USD 55.24 vs 172.43 + 调用计数 Solo 6.0/Group 20.3/Adaptive 9.3**——粒度之最）、ST121（R 谱 1.159–57.043 效率谱）、ST090（usd 0.17–1.59 + R 0.476–2.4）、ST079（R 0.8–1.8）、ST063（usd 2.13–4.32 + R 0.267–0.411）、ST005（derived R ×329 行）、ST008（usd ×63 行）、ST115（R ×35 行）、ST096（R ×16 行）、ST041（usd ×152 行 0.014）、ST062（每題 LLM 调用数 Table 5）
- **全名单**：Y={len(rq2_cost)} 项（{fmt(rq2_cost)}）；partial={len(rq2_cost_part)} 项（{fmt(rq2_cost_part)}）
- **口径问题**：每題 USD 仅 ~6 项（ST129/ST074/ST057/ST008/ST041/ST090）；多数是比值或派生值；per-question vs per-run 口径大多未断言（ST129 已注明"比值与口径无关"）
- **判定**：成本侧**比值形态可答**（MAS 相对基线/SC 的成本倍数）；**绝对每題成本**证据薄（~6 项）。

### (c) MAS vs 自洽性等预算 → H4
- **SC 比较行**：~{len(rq2_sc)} 项研究有 SC 基线行（ST001/ST026/ST035/ST041/ST057/ST063/ST067/ST079/ST087/ST089/ST090/ST099/ST121/ST128/ST112 提及…）
- **等预算/近等预算（计算 Y={len(rq2_eqb)} + partial={len(rq2_eqb_part)}，分三档）**：
  - **定量 R 窗 3 项（真等预算证据）**：ST079（R 0.8–1.8，delta +3.89/−5.22）、ST090（R 0.476–2.4，delta +20.8/+11.9 正 vs −1.3/−0.5 负）、ST121（R 1.159 近等预算 delta +4.6；R 至 57 = 选择性辩论压缩成本）
  - **成本效率维度 partial 3 项**：ST063（R 0.27–0.41：MAS 便宜 3× 但准确率多数差）、ST057（R 1.5–3.4× SC 成本，等预算窗外）、ST041（usd 有但无 R）
  - **提及级 4 项（比较形式未验证）**：ST060/ST073/ST112/ST139（self-consistency 原则/consensus/test-time-scaling 文本提及）
- **方向旁证**：ST052（debate ≤ multi-model-vote-no-exchange，delta −6.0..+0.4）、ST089（SC ≫ MAS −13..−37pp，**量级待核**）、ST066（"SC 更强"提及待核）、ST067（MAS > SC 全正 +1.7..+14.9 无成本）
- **H4 判定**：**窄窗可答（候选级）**——定量等预算/近预算证据 **3 项**（ST079/ST090/ST121）：MAS 通常优于 SC 但成本 ~1–2.4×；ST063 提供"便宜但差"权衡轴、ST121 提供"选择性机制压成本至 1/57"权衡轴；另 4 项提及级（ST060/ST073/ST112/ST139）仅方向旁证。k=3–4 → sign test 不可跑；方向混合（ST052/ST089 反向）限制结论强度。

## RQ3 细目（重点）

- **确认难度分层 {len(rq3_strat)} 项**：ST065（**L1** 五级临床医生 rubric，hard subset，862 hard 题）、ST035（**L4** 判准待核——若属实为最高级）、ST130（**L3** 模型间初始一致性代理）、ST048（**L3** 50 道 hard 题，hardness 判准未说明）、ST022（44 行 study-reports-stratification，判准待核）、ST057（**L2** 8 行）
- **配对 hard-vs-other 增益：{len(rq3_hard_other)} 项**——与稿件宏 RqDiffBothStudies=0 一致：**没有研究在配对设计下报告 hard 与 other 题的增益差**。ST065 仅 hard subset；ST130 用代理；ST048 仅 hard。
- **按难度成本效益：{len(rq3_cost_diff)} 项**——空白。
- **设计级线索（未验证）**：ST071（6 MAS × 6 数据集分层抽样）、ST093（难度分级路由：easy 题免精细推理）、ST015（整 EG = hard 子集）、ST028（hard 题路由给专家）、ST076/ST112/ST068/ST092/ST088（difficulty 提及；possible 级 {fmt(rq3_strat_pos)}）
- **逐题数据（可复算路线）**：A 级 = ST008（1,273 例已解析，consensus 增益随难度扩大 +0.9/+2.4/+5.4pp）+ ST065（46,676 items 已解析）；B 级 = ST038/ST036/ST121（per_item TRUE）
- **外部 IRT 路线**：MedQA ASTRAL 对齐已完成（1,273 题，terciles 425/424/424）——支持对 A 级研究做事后难度分层（rq_analysis/RQ234_analysis_report.md 已部分实现）
- **判定**：**仅凭发表聚合证据，RQ3 基本不可答**（无配对 hard-vs-other、无难度×成本）；**经外部 IRT + 逐题数据路线可部分答**（ST008/ST065 已做难度分层增益；扩展到其他 A/B 级研究即可）。稿件现状（RQ3 = "问题变成协议问题"）与证据一致。

## RQ4 细目（重点）

- **编码机制消融 {len(rq4_mech)} 项**（行级 Type B）：ST005（prompt ×15 + topology ×33，derived R）、ST022（**debate ×20 + adaptive ×8 = 28 行，编码之最**）、ST097（backbone ×36）、ST115（recruitment ×4 + context ×8 + backbone ×2）、ST087（verify/backbone/topology ×12）、ST041（debate/hier/recruit ×8）、ST080（memory/hier/debate ×8）、ST062（role/rounds/verify ×7）、ST099（recruit/hier/memory ×6 清洁单因素模板）、ST001（cot/recruit/confidence ×6）、ST035（verify/topology/prompt ×4）、ST090（backbone ×4）、ST104（context ×4，+39.6 离群待核）、ST052（prompt ×3）、ST119（batch/context ×3）、ST130（debate ×2）、ST129（n_agents+配置 ×12）、ST074（n_agents+agg ×3）、ST048（n_agents ×5）、ST008（n_agents+hetero ×2）、ST016（hier ×1）、ST044（backbone ×1）、ST050（selfrefine ×1，**累积阶梯 caveat**）；部分：{fmt(rq4_mech_part)}；候选：{fmt(rq4_mech_pos)}。**全名单（Y，{len(rq4_mech)} 项）**：{fmt(rq4_mech)}
- **机制级成本 {len(rq4_mech_cost)} 项**（{fmt(rq4_mech_cost)}）：ST005（derived R ×48 行）、ST115（R ×35）、ST129（usd+R ×12）、ST074（Table 5 usd 两侧）、ST052（R=2.0）、ST063（usd+R on SC 行）、ST068（−35% 成本主张）、ST096（R ×16 行）、ST121（SC 行 R 谱）；+部分 {len(rq4_mech_cost_part)} 项（{fmt(rq4_mech_cost_part)}）：ST022（部分行 derived R）、ST036（derived R×2）、ST057（SC 行 R）；caveat：ST090 backbone 行有 usd 无 R（未计入 Y）
- **设计词汇 ~100 项**（m_* 标志覆盖不足的家族）：隐私/MI 正则（ST113）、潜通信 KV-cache（ST085/ST110/ST132）、审计矩阵（ST071）、递归角色（ST136）、后验池化 Blackwell（ST143）、推理记忆（ST107/ST092/ST083）、路由/自适应（ST105/ST116/ST117/ST093/ST028）、judging 价值（ST049）、动态 workflow（ST135）、框架/paradigm 比较（ST134/ST127/ST077）、conformal 停止/升级（ST032）、层级掩码（ST053）、工具增强 debate+Judge（ST118）、小模型 MoA 联盟（ST126）、配置学习（ST114）、draft+selection（ST078）、状态机（ST091）、DAG（ST056）、consensus matrix（ST070）、MDT 角色（ST007）、层级隐私（ST014）、GP+KG（ST021）、PI delegation（ST120）、三段逻辑树（ST050）、tumor-board（ST029）、staged critique（ST036）、RAG 失败分析（ST043）、异构验证层（ST100）、知识增强 judge（ST128）、pairs/trios 人机（ST027）、8-agent MoA（ST076）、5-role+ethical overseer（ST092）、4-role KG debate（ST142）、council+facilitator（ST011）、planner-executor-verifier（ST006）、specialist 输入协作（ST020）、aggregation verifier（ST055）、small-group 四角色（ST069）、并行图链+合成（ST098）、共享前缀信用（ST105）、非对称认知势能（ST112）、Actor-Reflector（ST119）、critic/generator（ST141）、roles-internalized（ST102）、latent-text 协议（ST109）、自适应路由（ST116）、evolvable 病房（ST025）、memory+reflection（ST092）
- **判定**：RQ4 **部分可答**——机制×精度证据厚（{len(rq4_mech)} 项编码消融，debate/hierarchy/memory/verification/recruitment/topology/backbone/context/rounds/batch 均有行级数据）；机制×成本薄（{len(rq4_mech_cost)} 项）；**m_* 分类学需扩展**（隐私/潜通信/审计/递归/池化/路由/记忆家族未覆盖）。无单一机制跨研究占优（debate、hier、memory、verify、recruit 各自出现）——与稿件"机制异质、无 dominant mechanism"基调一致。

## RQ1 细目（简要）

- 匹配基线比较 {len(rq1_gain)}/{n_studies} 项；最强单 agent 对照 {len(rq1_strong)} 项
- 基线变异证据厚：4–7 基线配置常见（zero-shot-direct/CoT、few-shot、SC、self-refine、RAG、tools、vote）；强基线代表：stronger-model-than-any-MAS-member（ST056/ST079/ST128）、human-comparator（ST045）、single-agent-RAG（ST034/ST062/ST095/ST097/ST099）、multi-model-vote（ST052/ST096/ST128 等）
- 稿件已答（RqGapMedian/RqBaseCells 等宏）；本审查未推翻任何 RQ1 结论
- 提取最厚：ST035（337 行）、ST034（231 行）、ST057（152 行）、ST041（152 行）、ST130（147 行）、ST005（329 行含 C）

## 跨批共性缺口

1. **extraction pending ~{n_studies - n_rec} 项**（无 reconciled 行）：设计级证据无法行级汇总；优先 ST083（0 行，机制词汇富）、ST050（累积阶梯拆分）、ST041（Table 7 阶梯编码）、ST125/ST068（消融编码）
2. **成本口径不统一**：per-question vs per-run vs 全测试集 vs 派生比值——比值可比、绝对值不可比；~6 项每題 USD
3. **难度证据等级参差**：L1（ST065）→ L4（ST035 待核）；判准未说明的 L3（ST048）；配对 hard-vs-other 空白
4. **无全文研究 ~51 项**（batch 1-7 累计）：PubMed-only 或 NOT-in-triage 记录需取全文
5. **跨 agent 分歧未裁定**：ST144 MedKGent（verdict4 include vs verdict7a X13）、ST141/ST102/ST139 角色vs实例口径、ST140 workshop venue、ST147 基准资格
6. **提取错误待修**：ST002 n_agents=4→3（+ AGENT_LEVELS (4,6)→(3,6)）；ST089 SC 差值 −35pp 量级核实；ST104 m_context +39.6 离群；ST091 delta +24..67 核实

## 与稿件宏的对照（一致性检查）

| 宏 | 现值 | 本审查印证 |
|----|------|-----------|
| RqAgentStudies | 5 | ✓ ST002/ST008/ST048/ST074/ST129 编码行确认；ST041/ST068/ST001/ST125 论文级未入宏（提取后可升 9） |
| RqLadderThree | 2 | ✓ ST074（1/3/5）+ ST129（2/3/4）；ST001（3/5/7 图内）若读数编码可升 3 |
| RqAgentWithR | 12 | ✓ 全部来自 ST129；ST057/ST121/ST090/ST079/ST063 的 R 未入调和行（成本侧扩展候选） |
| RqDiffBothStudies | 0 | ✓ 无配对 hard-vs-other（6 项确认分层均非配对设计）——一致 |
| RqSCNearStudies | （H4 宏） | ST079/ST090/ST121 三项近等预算行未入调和——H4 宏低估候选 |
| RqMechMaxK | ≤2 | ⚠ ST022（debate+adaptive=2 因子）/ST005（prompt+topology=2）/ST115（3 因子 recruitment+context+backbone）/ST087（3 因子）——ST115/ST087 若计入，max K 可能 >2（核宏定义后定） |

## 结论（直接回答"有多少证据"）

- **RQ2**：agent 数量 **{len(rq2_agent)+len(rq2_agent_pos)} 项研究**（5 项编码行 + 论文级）→ H1 方向冲突、严格递减 0 项，**候选可答**；成本 **{len(rq2_cost)} 项 Y + {len(rq2_cost_part)} partial**（比值可答、绝对每題 USD 仅 ~6 项）；等预算 SC **定量 3 项（ST079/ST090/ST121）+ 成本效率 partial 3 项（ST063/ST057/ST041）+ 提及级 4 项（ST060/ST073/ST112/ST139）** → H4 **窄窗可答（候选级）**（MAS 通常优 SC 于 1–2.4× 成本，k=3–4 sign test 不可跑）。
- **RQ3**：发表聚合证据 **不可答**（配对 hard-vs-other 0 项、难度×成本 0 项）；外部 IRT + 逐题路线 **部分可答**（ST008/ST065 A 级已做分层，扩展即答）。
- **RQ4**：机制×精度 **{len(rq4_mech)} 项编码消融可答**（含 ST022 28 行、ST005 48 行主干）；机制×成本 **{len(rq4_mech_cost)} 项 Y + {len(rq4_mech_cost_part)} partial，薄**；m_* 分类学需扩展（~15 个设计家族未覆盖）。
"""

OUT.write_text(md, encoding="utf-8")
print(f"landscape written: {OUT.name}")
print(f"studies={n_studies}, reconciled={n_rec}")
print(f"RQ2: agent={len(rq2_agent)}+{len(rq2_agent_pos)}pos, cost={len(rq2_cost)}+{len(rq2_cost_part)}part+{len(rq2_cost_pos)}pos, SC={len(rq2_sc)}, equal-budget={len(rq2_eqb)}+{len(rq2_eqb_part)}part")
print(f"RQ3: stratified={len(rq3_strat)}+{len(rq3_strat_pos)}pos, hard-other={len(rq3_hard_other)}, cost-by-diff={len(rq3_cost_diff)}")
print(f"RQ4: mech={len(rq4_mech)}+{len(rq4_mech_part)}part+{len(rq4_mech_pos)}pos, mech-cost={len(rq4_mech_cost)}+{len(rq4_mech_cost_part)}part")
print(f"RQ1: gain={len(rq1_gain)}, strongest-single={len(rq1_strong)}")
print(f"answerable dist: {dict(answerable)}")