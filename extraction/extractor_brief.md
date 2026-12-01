# 提取作业说明（E-A / E-B 共用）

你是本系统综述的**一位独立提取者**。另一位提取同一批论文，互不可见。

## 必读（按顺序，全部读完再开始）

1. **`extraction/schema_v1.6.json`（**已冻结，提取期间不再升版**）** —— 冻结的 schema。注意 `row_grain`、`row_grain_rules`、
   `arm_classification_rule`，以及 `revision_log` 里 v1.1/v1.2 改了什么和为什么。
2. **`protocol/codebook_v1.0.md`** —— §1 机制 flag、§3 代理数与预算档、§4 规模带、§5 EG 组、
   §6 约定 C-1…C-11，以及文末「门禁③ 冻结决定」。
3. **`screening/S3/adjudication_notes.md`** —— 某些记录的 IN1 是靠**哪个臂**成立的，这里写明了。
   不读这份，你会把论文的招牌系统当成 MAS 臂（ST025 就是这样：IN1 靠 MedAgents，
   而 MedAgent-Zero 是单代理对照，因为它的多代理只存在于训练期，C-10）。

## 行的单位：一个**比较**

```
study × MAS 臂 × backbone × benchmark(EG) × condition × 基线臂
```

同一个 MAS 臂因此出现在多行、各对一个基线。其中**恰好一行** `primary=TRUE`，由
`baseline_selection_level` 按 plan §7.3 的层级选出。非 primary 行是对照梯度分析与 S2/S6 的数据。

**哪些臂生成行**（`row_grain_rules`）：只有 MAS 臂生成行。codebook 命名的对照臂
（`ctl_selfconsistency`、`pipeline_no_adjudication`、`vote_only`、`tiebreak_only`、
`single_llm_role_play`、`training_time_only`）与普通单代理配置**只作为基线**出现，不自成行。

## 行数的两条上限（v1.4 新增，务必遵守）

- **基线展开上限**：同一 `arm × backbone × EG × condition` 下，**每个不同的 `baseline_config` 只展开一行**。
  对照梯度是对基线**类型**的梯度（zero-shot / CoT / CoT-SC / self-refine / single-agent-RAG / mas-comparator…），
  不是对每个基线实例的梯度；同一 config 的两个实例落在梯度的同一点上。同 config 多实例时保留 §7.3 层级最高的那个，
  其余写进 `acc_note`。
- **消融与变体是同一臂的 condition**，不是新臂。基线集只在该臂的**主 condition** 上展开，
  非主 condition 只配层级选出的那一个基线。**单因子消融是本综述唯一的调节级（Type B）证据**，必须自成一行：
  基线取**同一臂、只少一个机制因子**的那个 condition，记 `comparison_type = B`、
  `ablated_factor = <该因子>`。只有"恰好差一个因子"才算 Type B；
  动了多个因子的记 `ablated_factor = multiple-or-unclear`，分析阶段不计入 Type B。
  （v1.5 修正：原先"基线不得是同一臂的其他 condition"这条把 Type B 变成了不可达，而 RQ3 只能靠它。）

## 平局时不要挑（v1.3）

§7.3 的层级 1–4 若仍留下多个同等合格的基线，**不要挑一个**：把所有平局行都记 `primary=TRUE`、
`baseline_selection_level='tied'`、共用一个 `tie_group_id`。分析阶段取该臂在平局集上的 **ΔAcc 中位数**。
原来的"层级 5 取 cond_id 最小"已删除 —— 它等于按**臂的命名**决定主估计量，
而 batch 01 有 34/100 的 primary 行落在层级 5，某研究因此使 ΔAcc 从 +4.8 变成 +13.0。

## 五条最吃重的规则，每条都对应试点线真实犯过的错

1. **基线选取**：按 plan §7.3 的**与结局无关**层级，记 `baseline_selection_level`。
   **禁止按准确率选基线** —— 那会改变 estimand 并引入 winner's curse。
   另把该研究中最强单代理臂的准确率记入 `acc_strongest_single_agent`（供敏感性分析 S6），
   **它不参与主对比**。预试中 5 篇有 3 篇的 ΔAcc 符号随基线选择而变，所以这两件事必须分开记。
2. **`acc_location` 记到表内的"块"**，不只是表号。有论文同一张表前 15 行是 CoT 多数投票、
   后 15 行是 peer review，混取产生了完全反掉的结论。另注意「选择性准确率」与「操作性准确率」
   可能同表并列而分母不同。
3. **`cost_source`**：优先用原文自报的调用数/token 数；推算值**不得覆盖**自报值，并标 `derived`。
4. **`attribution_flag`（列表）**：凡增益无法单独归因于多代理就要标 —— 在基准训练集上微调、
   基线没有的 RAG 或工具、**优势在基线侧**、预算不对等、基线引自他文、各臂题目不同、疑似污染。
5. **`benchmark_actually_scored`**：只有该基准在**本文中确有被评分的结果**才为 TRUE。
   提到基准名不是证据（实测 17.4% 的记录提了却从未评测）。

## 缺失与推断

`NR` = 未报告，`NA` = 不适用，**一律不推测**。推导值标 `*_source = derived`，公式写进 `acc_note`。
外部查证仅限**模型属性**（参数量、是否闭源等），标 `param_source = public`；
**不得**从 codebook 把 1,273 / 4,183 这类条目数回填到论文没写的 `n_items`。

## 工具

**优先读 `extraction/text_layout/<同名>.txt`** —— 这是用 `pdftotext -layout` 重抽的，**保留了表格的行列对齐**。
`extraction/text/` 里的版本把表格压成了列优先，前几批提取者反复要靠论文自报的行均值去反推列序。

**实测**：两种抽法的数值 token 数**完全相同**（抽样 12 篇，2680 vs 2680）—— `-layout` 不是补回了丢失的数字，
而是把数字留在**正确的单元格里**。这比补数字更重要：错位的数字会产出一个自信但错误的 ΔAcc，
而这正是 A 线那个"已发表结论完全反掉"的成因。

仍需交叉验证：用论文自报的行均值、正文锚点数字、或图中标签核对后再用。
PMC 来源的全文仍在 `documents/fulltext_pmc/`。**搜索一律用 `grep -a`**（含 NUL 字节，
普通 grep 静默返回空）。`python3 extraction/find_tables.py <文本名不含.txt> <块数>` 定位数值密集块，
是找结果表最快的办法。表格在文本层常被打成**列优先**，用论文自报的行均值或图中标签交叉验证后再用。

## 产出

`extraction/v2/<EA|EB>/batch_NN.csv`，列 = `cond_id`、`primary`，然后 schema 的 A→K 各组叶字段，按组内顺序。
每批跑完报告：行数、最难填的字段、schema 缺的字段、以及**哪些论文你无法确信地定出基线**。


## 用力的分配（v1.6 起）

不是所有行都值得同等精度。按 `eg_tier` 分配工作量：

- **`primary` / `secondary` 层的行**：**全字段填满**。这些进定量合并，ΔAcc、R、基线选取层级、
  `attribution_flag`、`acc_location` 的块定位一个都不能省。
- **`evidence-map` / `background` 层的行**：**只填这些字段**，其余记 `NA`：
  `cond_id`、`primary=FALSE`、A 组书目、`arm_class`、`benchmark`、`eg_id`、`eg_tier`、
  `benchmark_actually_scored`、`acc_source`，以及一行 `acc_note` 说明为何降级。
  它们不进合并，精细化没有收益。

**`eg_tier` 的判法（已裁定，优先于本 brief 早先的简写）**：

层级**跟随 codebook §5 的分组**，只要 (a) 该基准在 §5 中有分组，且 (b) 题目以**原生考试选择题形式**被评分：
- primary：MedQA（各变体）、MedMCQA、MMLU 医学六科目
- secondary：PubMedQA(选择题形式)、MedXpertQA(Text)、MedBullets、MMLU-Pro health、中文医考

**抽样方式改变 `eg_id`，不改变 tier。** 难度子集、题目子集、定种子子样都记进 `sampling_method`，
该 EG 仍按其基准的层级计 —— §5 本身就规定 MedAgentsBench「按构成基准分别归组，并标注为难题子集抽样」。
MedQA 的一个难度子集**仍然是 MedQA**。

**只有这些落 evidence-map / background**：`eg_tier_overrides.csv` 列明的记录；自建量表；
§5 无分组的基准（HLE、CureBench、GPQA、BioMaze 等）；以及**非选择题形式的改写**
（自由作答后用余弦相似度判对错、改成多轮问诊、改成断言核验）。

> 早先那句"题目子集 → evidence-map"是我的简写错误。按字面执行会把约 340 行、约 100 个 primary 行
> 逐出合并 —— 其中包括本综述最大的单一证据来源。E-A 按 §5 判是对的。

## 三条本批之前已定的新规则

1. **`baseline_config = mas-comparator` 的行不得作 primary**（protocol §2.1 的 PICO 对照是单代理）。
   记 `comparison_type = C`，描述性。注意 §7.3 的层级 1「R 最接近 1」会系统性偏向另一个 MAS 臂，
   因为两个 MAS 之间预算最匹配——所以这条必须显式遵守。
2. **折叠与平局是复合的**：同 config 的基线，只在 §7.3 层级 1–4 **确实能区分**时才折叠；
   区分不了就全部保留为平局集（共用 `tie_group_id`，都记 primary）。上限按
   `(baseline_config × match_level)` 计，不是只按 config。
3. **`outcome_polarity` 必填**。有研究的"准确率"指的是选中禁用药，越低越好。
   每行都要声明，分析阶段才能先改号再合并。
