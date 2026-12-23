# 行粒度裁定 v1（对已冻结 v1.6 `row_grain_rules` 的澄清，**不是** schema 升版）

**产生原因**：核对（`analysis/reconcile.py`）测出两臂差异率远超 plan §9.4 的 10% 阈值，
按规定应**重新校准两位提取者**，而不是逐条裁定分歧。进一步分解表明差异**不是读数错误**：

- 只出现在一臂的 (基准, `acc_mas`) 值共 246 个，其中 **215 个在另一臂完全不存在**（行粒度差异），
  仅 31 个是另一臂有相近值的取整差异；
- 两臂都出了行、`acc_mas` 相同的 233 处里，基线选择只有 **9 处（3.9%）**不同。

即：**两人把表读对了，但对"哪些比较应当成行"理解不同**。两臂都提取的 66 项研究中，
**36 项（55%）的 MAS 臂集合不同**。分解为两个成因，分别裁定如下。

---

## 成因 1 · 把 condition 写进了 `arm_id`（**既有规则的执行问题，非新规则**）

E-A 系统性地把**代理数、backbone、成员模型配对**写入 `arm_id`，于是一个系统被拆成多个臂：

| 研究 | E-A 的 arm_id | 实际应为 |
|---|---|---|
| [ID hidden] | `medihive_n3`、`medihive_n7` | 一个臂 `medihive`，代理数进 `n_agents` 与 `condition_id` |
| [ID hidden] | `mcc_2model_o1_qwq`、`mcc_2model_o1_r1`、`mcc_2model_qwq_r1` | 一个臂 `mcc`，成员配对进 `condition_id` |
| [ID hidden] | `debate_6agents`、`debate_6agents_4o`、`dylan_8agents_4o` | 臂 `debate`、`dylan`，代理数与 backbone 各归其列 |
| [ID hidden] | `medarc_dr2`、`medarc_dr3`、`medarc_hetero` | 一个臂 `medarc` |

**裁定**：维持 extractor_brief 已写明的规则 ——
「**消融与变体是同一臂的 condition，不是新臂**」。
`arm_id` 只标识**系统**；代理数进 `n_agents`，backbone 进 `backbone_id`，
成员配对与消融进 `condition_id`。拆臂会在两处造成实质错误：
① 同一系统的多个变体被当成多项独立比较，放大该研究在合并中的权重；
② `n_agents` 阶梯本应是 Type B 的消融证据，拆成不同臂后变成 Type A，RQ3 失去该证据。

## 成因 2 · 论文自跑的**他人已发表 MAS 系统**算不算一个臂（**本裁定新增**）

E-B 把论文里作为对比的 `medagents`、`mdagents`、`moa`、`reconcile`、`autogen`、`dylan` 等
**各记为一个 MAS 臂**；E-A 把它们记为 `baseline_config = mas-comparator` 的**基线**。
受影响的研究至少有 [ID hidden]、[ID hidden]、[ID hidden]、[ID hidden]、[ID hidden]、[ID hidden]、[ID hidden]。

**裁定（按证据来源二分，不按系统是谁做的）**：

1. **论文作者在同一实验里亲自跑的**他人 MAS 系统 → **自成一个 MAS 臂**，
   与匹配的单代理基线构成合法 Type A 比较。
   依据：A-R11「MAS-as-baseline 满足 IN1」及其**同一实验限定**；
   这类数据正是本综述最有价值的证据（同一套题、同一 backbone、同一作者跑出来的多系统横比），
   [ID hidden] 的 6 个已发表 MAS × 4 backbone 设计就是此类，E-A 自己评价为"本批最干净的匹配设计"。
2. **从别的论文引用来的**数值 → **只作基线**，并标 `attribution_flag = baseline-cited-from-other-paper`。
   依据：没有同一实验的内部对照，不构成 Type A；该 flag 已在分析阶段剔除。
3. 该臂**同时**作为某个主系统的对照出现时，两种身份并存：
   作为臂有自己的行，作为基线出现在主系统的行里。不重复计数 —— 聚类单元是 **study**，
   同一研究内的所有臂共享一个聚类。

**本裁定会增加证据量**（更多 Type A 行），方向上不利于"多代理有效"的结论，
因为被补进来的恰是作者为显示自家系统更好而跑的他人系统。

---

## 适用范围（按 A-R13 的教训）

**对全部研究统一重套，不只修 36 项有分歧的。** 筛选阶段已经吃过一次这个亏：
第一轮只裁有分歧的记录，第二轮全量重套后 147 条一致 include 里改判了 11 条（7.5%）。
两人**一致地**按各自的理解处理的研究，同样可能一致地错。

**与冻结的关系**：`extraction/schema_v1.6.json` 的 `freeze_statement` 禁止提取期间升版 schema。
本文件不改任何字段、取值或列顺序，只澄清**既有** `row_grain_rules` 在两种情形下的读法，
因此不构成升版。v1.6 仍是唯一 schema。
