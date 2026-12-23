# 论文大纲 v1：LLM 多代理系统在医学考试问答中的性能—成本权衡（系统综述）

> 起草日期：2026-12-15。依据：PRISMA 2020（27 条 + 摘要 12 条）、PRISMA-S、SWiM、GRADE；本项目的改编说明见 `docs/13-applying-to-this-project.md`。
> 每一节列出：**必须写的内容**（对应 PRISMA 条目号）→ **本项目的具体内容** → **数据来源文件** → **状态**。
> 状态记号：☑ 已有可用材料　◐ 有材料但数字会变　☐ 尚未产生。
> **凡标"暂定"的数字都会在补检 S3 完成、预印本核实（A-012）、ARB 裁定后重跑，写作时一律从 `paper/latex/numbers.tex` 引用，不手抄。**

---

## 0. 写作前必须先定的三件事

1. **现有 LaTeX 稿（`paper/latex/medical-review.tex`）是预试（A 线）稿**：只检索了 PubMed + arXiv，纳入 30 项研究，主结论是"相对最强单代理 −1.7 pp"。B 线（正式综述）的检索、筛选、提取、分析全部不同，**方法和结果两节需整体重写**；引言、讨论的框架可部分沿用。
2. **主比较的对照口径决定结论方向，必须在写之前锁定表述**：
   - 方案规定的主对照 = "核心三维匹配的单代理基线"：暂定中位 ΔAcc **+4.7 pp**（k = 28，95% CI 3.0–6.3）；
   - 敏感性分析 S6（基线改取同研究内准确率最高的单代理）：**+2.0 pp（CI −1.0 至 4.5，含 0）**；
   - 预试稿相对最强单代理：−1.7 pp。
   → 论文的核心信息很可能是"**增益随对照强度单调下降，对最强单代理时不再可辨**"，而不是单一的"+4.7 pp"。主分析仍按方案报告匹配基线（不得事后改主结局），S6 的结果放在摘要和讨论的显著位置。
3. **纳入范围（A-012）**：只纳入同行评审发表的研究；仅有预印本的研究排除（X11），其数据作为敏感性分析 S8 报告。

---

## 标题与摘要

### Title（条目 1）
- 必须：标明是 systematic review。
- 暂定：*Accuracy gains and inference cost of large language model multi-agent systems on medical examination questions: a systematic review*
- 备选（若主信息定为对照依赖）：*… depend on the comparator: a systematic review of multi-agent LLM systems on medical examination questions*
- 状态：◐

### Structured abstract（条目 2；PRISMA 2020 摘要清单 12 条）
| 摘要清单条目 | 本项目要写的内容 | 状态 |
|---|---|---|
| 1 标题 | 同上 | ◐ |
| 2 目的 | 主问题一句话：MAS 相对匹配单代理的 ΔAcc 与成本倍数 R 如何权衡 | ☑ |
| 3 纳入标准 | 文本型医学考试选择题；LLM 多代理（有代理间内容裁决）；有同研究单代理基线；同行评审发表 | ☑ |
| 4 信息源 | 11 个来源 + 引文追溯，各自检索日期 | ◐（补检日期 2026-12-06） |
| 5 偏倚评价 | 自建六领域工具（D1–D6），3 个关键领域 | ☑ |
| 6 综合方法 | 研究内配对 ΔAcc；以研究为推断单位的聚类 bootstrap 中位数；不做 meta 回归，按 SWiM | ☑ |
| 7 纳入研究 | 研究数、报告数、比较数 | ◐ 暂定 |
| 8 结果综合 | 主分析 ΔAcc + CI；S6 结果；R 中位数；GRADE 等级 | ◐ 暂定（ΔAcc：Very Low） |
| 9 证据局限 | 间接性（考试题 ≠ 临床推理）、偏倚风险高、发表偏倚 | ☑ |
| 10 解释 | 一句话结论 + 对研究者的建议（报告强基线与成本） | ☐ |
| 11 资助 | | ☐ |
| 12 注册 | OSF 回顾性注册 + protocol v1.0 冻结的 SHA-256 锚点（A-002） | ◐ 注册号待取得 |

---

## 1. Introduction

### 1.1 Rationale（条目 3）
必须：已知什么、未知什么、为什么需要这篇综述。
- LLM 在医学考试题上已接近或超过及格线，多代理框架（辩论、角色分工、层级聚合、验证者）被大量提出作为进一步提升手段。
- 现有比较的三个问题：① 对照常常偏弱（零样本、不同模型、不同检索权限）；② 几乎不报告推理成本；③ 增益可能来自"多采样/多预算"而非"协作"。
- 现有综述（来自 S2 标记的 184 + 87 篇综述，`screening/S2/reviews_for_citation_chasing.csv`）多为叙述性，未做配对比较或成本分析 → 本综述的空白。
- 状态：☑（预试稿引言可改写）

### 1.2 Objectives（条目 4）
必须：明确的问题陈述，说明 PICO 要素。
- 主问题 + PICO 改编（P = 考试题题集，I = LLM MAS，C = 匹配单代理，O = (ΔAcc, R) 及 RRB、CEI、ICAR），并**显式声明改编理由**（对象是计算实验而非患者）。
- RQ1–RQ4（`design/plan.md` §1.3）与预设假设 H1–H4（§1.4）。H4（同预算下 MAS vs self-consistency@k）单列为关键检验。
- 状态：☑

---

## 2. Methods

### 2.1 Protocol, registration and amendments（条目 24a–c，写在方法开头或"Other information"）
- protocol v1.0 冻结（tag `protocol-v1.0`，SHA-256 锚点）；OSF 回顾性注册及理由（PROSPERO 不收录非健康结局）。
- **偏离与修订表**（正文一句话 + 补充表全文），来源 `protocol/amendments.csv`：
  - A-001 评审为两个独立 AI 代理，研究者为 ARB；
  - A-002 先执行后注册；
  - A-004 / A-011 信息源变更与 12 月补检（Embase、Scopus、WoS、Cochrane）；
  - A-005 PRESS 由独立 AI 代理执行；
  - A-006 检索式 v3；A-007 新增敏感性分析 S7（利益冲突）；A-009 / A-010 判定说明与提取 schema 修订；
  - A-012 预印本不纳入；
  - D-038 OpenAlex v3 结果未并入已筛池的缺口及补救；
  - **主池 S3 第 17–20 批评审模型更换为 Qwen4-35B-A3B（尚未登记，须补登并决定是否重做）**。
- 状态：◐

### 2.2 Eligibility criteria（条目 5）
必须：纳入/排除标准，以及如何把研究分组用于综合。
- 纳入 IN1–IN7（`design/plan.md` §2.2，`screening/fulltext_instructions_v2.md`）；MAS 的操作化定义（至少一个代理裁决另一代理的内容；codebook C-7 至 C-11 的边界：自聚合、仅作平票裁决、仅训练期多代理、非 LLM 打分器不算）。
- 排除码 X1–X11 的定义表（补充材料）。
- **分析单位**：study × arm × backbone × 评测组（EG）× 条件；study 与 report 的归并规则（§2.4）。
- 评测组分层：primary（考试式医学选择题）/ secondary / evidence-map / background。
- 状态：☑

### 2.3 Information sources（条目 6）
必须：每个来源的名称、平台和最后检索日期。
- 主检索 8 个来源（据 `search/search-log.csv`）：PubMed、Europe PMC（含 medRxiv）、arXiv、Semantic Scholar、OpenAlex、IEEE Xplore、ACM DL、CNKI；+ 12 月补检 Embase、Scopus、WoS Core Collection、Cochrane CENTRAL（只计数未导出）。
- 注意：主检索在日志中均记为 `dev` 运行，按 D-011 认定为正式运行（待 ARB 签署），须在 PRISMA-S 和修订表中说明执行时间早于定版 tag。
- 其他方法：9 个医学考试基准数据集论文的施引文献检索；综述的引文追溯。
- 状态：◐（引文追溯是否已完成需核对）

### 2.4 Search strategy（条目 7 + PRISMA-S）
必须：**所有数据库**的完整检索式（含过滤器和限制），正文给一个、补充材料给全部。
- 三分面 A（LLM）∧ B（多代理）∧ C（医学/考试）；v1 → v3 的演变；12 篇 sentinel 召回检验（门禁②，12/12）；PRESS 两轮。
- PRISMA-S 额外要求：每库的平台、检索日期、命中数、是否用了检索过滤器、去重方法与软件。
- 来源：`search/formal/`、`search/supplement/unlv_2026-10-17/strategies/`、`search/sentinel-recall_v3.csv`、`search/press-review*.md`。
- 状态：☑

### 2.5 Selection process（条目 8）
必须：几位评审、是否独立、如何解决分歧、是否用了自动化工具。
- 三阶段 S1（题名）/ S2（题名 + 摘要，含 S2b 补摘要重判）/ S3（全文）；两个互相独立的 AI 评审（说明模型名称与版本），"任一人 yes/maybe 即放行"；校准门槛 κ ≥ 0.70；S3 分歧按预先写定的裁定规则（`screening/S3/adjudication_rules_v1.md`）处理，剩余交 ARB。
- ARB 对每阶段排除记录随机抽查 10%（种子 20260925）及其结果。
- **必须如实写明 AI 评审的局限**：同一模型的两个实例不是真正独立的两人；补检与主池使用的模型（若 Qwen 批次保留）不同。
- 状态：◐（ARB 抽查未做）

### 2.6 Data collection process（条目 9）
- 两个独立 AI 提取者逐条提取，按行粒度裁定规则（D-017，`extraction/row_grain_ruling_v1.md`）核对，分歧回原文，未决者交 ARB；schema 冻结版本 v1.6；保留版式的全文文本用于读表。
- 是否联系原作者（若未联系，写明）。
- 状态：◐（主分析 28 项已核对完；证据图 78 项与补检新纳入研究待做）

### 2.7 Data items（条目 10a 结局、10b 其他变量）
- 10a：ΔAcc（研究内配对）、R（主口径 = 每题 LLM 调用次数；次口径 token；三口径美元）、RRB、CEI、ICAR；R 可由架构推算时标 `cost_source = derived`。结局极性、多个结果时的选择规则（选择层级，删除的第 5 层）。
- 10b：模型规模带、代理数档与调用预算档、机制要素 flags（m_parallel、m_debate、m_verify、m_role、m_hier、m_selfrefine、m_hetero、m_early_stop、m_rag 等）、题目难度、基线类型、发表状态、资助与利益冲突。
- 缺失或不清楚的信息如何处理。
- 来源：`extraction/schema_v1.6.json`、`protocol/codebook_v1.0.md`。
- 状态：☑

### 2.8 Study risk of bias assessment（条目 11）
- 自建六领域工具（说明为何 RoB 2 / ROBINS-I 不适用）：D1 基线可比性★、D2 评测集与抽样透明度、D3 模型版本可追溯性、D4 随机性与不确定性、D5 选择性报告★、D6 归因可分离性★；总体判定规则（任一关键域 high → 总体 high；不加总分）；利益冲突研究从严（D-014）。
- 工具版本演变 v1 → v3.4 及每次修订的裁定（D-022 至 D-037），双人独立评价 + 裁定。
- 来源：`protocol/rob_instrument_v3_4.md`、`protocol/rob_final_batch0*.csv`。
- 状态：☑（补检新纳入研究待评价）

### 2.9 Effect measures（条目 12）
- 主效应 ΔAcc（pp），MID = 2.0 pp（三分类：> MID / |ΔAcc| < MID 写作"无重要差异"/ < −MID）；R 为比值。
- 状态：☑

### 2.10 Synthesis methods（条目 13a–f）
| 条目 | 本项目写法 |
|---|---|
| 13a 哪些研究进哪个综合 | primary EG + 同行评审 + 有匹配基线 + 多代理贡献可分离（`analysis/lib/selection.py` 的 `base_eligible`） |
| 13b 数据准备 | 缺 SD / 逐题结果时不计算研究内标准误；成本推算规则 |
| 13c 表格与图示 | 比较类型分组表、ΔAcc–R 散点与 Pareto 前沿、难度分层图 |
| 13d 综合方法及理由 | 不做随机效应 meta 分析（配对数据无方差、比较不独立）；报告研究级中位数，95% CI 由按研究聚类的 bootstrap（4,000 次）给出；按 SWiM 报告；禁止单纯计票 |
| 13e 异质性探索 | 预设亚组：规模带、代理数档、机制主因子、难度档；H1–H4 用研究内配对差的符号检验，Holm 校正 |
| 13f 敏感性分析 | S1–S9（见结果 3.6） |
- 状态：☑

### 2.11 Reporting bias assessment（条目 14）
- 不做漏斗图（无方差）；用领域特有指标：在范围内基准有命名但从未打分的记录比例（17.4%，`analysis/benchmark_mention_vs_use.py`），只报最好运行/最好基准的证据（D5）。
- 状态：☑

### 2.12 Certainty assessment（条目 15）
- GRADE 改编：起点 Moderate（理由要写），五个维度的预设阈值（`protocol/grade_framework_v1.md`）；间接性固定 −1（考试题准确率是临床推理的替代结局）。
- 状态：☑

---

## 3. Results

### 3.1 Study selection（条目 16a、16b）
- **PRISMA 2020 流程图（Figure 1）**，需分两路（数据库/注册库 vs 其他方法）并把补检合并进来：
  - 识别：各来源记录数（主检索 8,654 + OpenAlex 5,568 + 补检 5,972 + 引文检索）→ 去重后 **7,863**；
  - 题名筛选 7,821（另 42 条沿用原判）→ 题名 + 摘要 5,098 → 寻求全文 1,078 → 未能获取 n（主池 113 + 补检待定）→ 全文评估 n → 排除（按 X1–X11 计数）→ **纳入 n 项研究 / n 篇报告**（暂定：已发表 80 篇报告，待核实与裁定）；
  - 预印本单列为"因 A-012 排除（X11）"。
- 正文报告各阶段 κ（S1 0.88 / 0.85，S2 0.915 / 0.92，S3 0.91 / 1.00，Qwen 批次另报）。
- **16b 表**："看似合格却被排除"的研究 + 唯一主要理由（如单代理多次采样、仅训练期多代理、多代理但只有单模型臂上在范围内基准有数值、结果只在攻击场景下报告等边界案例）。
- 来源：`analysis/flow_counts.py`、`screening/S3/exclusion_table.csv`。
- 状态：◐

### 3.2 Study characteristics（条目 17）
- **Table 1（正文简表）+ 补充全表**：每项研究的引用、发表载体与年份、MAS 名称与机制、代理数/轮数、底座模型与规模带、基准与评测组、对照类型、成本是否报告、资助与利益冲突。
- 正文一段描述性综述（RQ1 的一部分）：基准分布（MedQA、MedMCQA、PubMedQA、MMLU 医学子集等）、底座模型分布、发表年份趋势。
- 状态：◐

### 3.3 Risk of bias in studies（条目 18）
- **Figure / Table：六领域交通灯图 + 汇总条形图**；正文：总体 high 的研究比例及其贡献的主分析行比例（暂定 60%）；最常见的 high 领域。
- 来源：`analysis/rob_distribution.py`。
- 状态：◐

### 3.4 Results of individual studies（条目 19）
- 补充材料：每个比较的 ΔAcc、R、基线类型与准确率（不做森林图，用排序点图代替）。
- 状态：◐

### 3.5 Results of syntheses（条目 20a–d），按研究问题组织
- **20a 每个综合的贡献研究与偏倚风险**（每张表都给 k 和 n）。
- **RQ1 评测与对照**：评测组划分、样本量与抽样方式；基线离散度 δ_base；**比较类型梯度表**（零样本 / CoT + SC / 同规模单模型 / 同底座无检索 / 最强单代理各自的 ΔAcc）。
- **主分析（20b）**：中位 ΔAcc、研究级中位数、95% 聚类 bootstrap CI、ΔAcc 三分类比例；暂定 k = 28、n = 195、+4.7 pp（3.0–6.3）。
- **RQ2 代理数与规模**：代理数档 × 规模带矩阵；H1（拐点）与 H2（小模型获益更多）的检验结果。
- **RQ3 机制与成本**：机制主因子的 ΔAcc 与 R；**ΔAcc–R 散点与 Pareto 前沿（Figure）**；ICAR 排序表；**H4：同等预算下 MAS vs self-consistency@k**。
- **RQ4 难度**：难度分层的 ΔAcc（目前仅 2 项研究提供难度分层，预计只能描述性报告，须如实写明）；H3 检验。
- **综合产出**：每个评测组的 Pareto 前沿、推荐矩阵（难度 × 预算档）；如果数据不足以支持推荐矩阵，要在这里说明。
- **20c 异质性**：亚组结果与解释限度。
- **20d 敏感性分析表**（暂定值）：

| 编号 | 内容 | 暂定结果 |
|---|---|---|
| S1 | 排除 D1 = high | +4.75（k 25） |
| S2 | 仅严格匹配行 | 无可用行（k 0），需说明 |
| S3 | 排除 D5 = high | +4.75（k 20） |
| S4 | 排除使用 RAG/工具的行 | +4.7（k 28） |
| S5 | 每研究一个主要比较 | +3.6（0.85–7.0） |
| S6 | 基线取最强单代理 | **+2.0（−1.0–4.5）** |
| S7 | 排除利益冲突研究 | +4.9（k 27） |
| S8 | 纳入预印本 | +4.0（k 32） |
| S9 | 放开评测组层级 | +4.7（k 32） |

- 状态：◐（全部需在合并补检后重跑；成本 R、H1–H4 的结果尚未汇总进写作材料）

### 3.6 Reporting biases（条目 21）
- 命名基准但未打分的比例；只报最好运行的研究比例；预印本与发表版数据不一致的情况（A-012 核实时发现的）。
- 状态：◐

### 3.7 Certainty of evidence（条目 22）
- **Summary of findings 表**：每个结局（ΔAcc 主分析；R；必要时 S6 口径）的效应、k、n 和 GRADE 等级及每个降级维度的理由。暂定 ΔAcc = Very Low（偏倚 −1、不一致 −1、间接 −1、发表偏倚 −2）。
- 状态：◐

### 3.8 Reporting practice（可选，非 PRISMA 条目，但对本领域有价值）
- 报告成本、报告重复运行、公开代码/逐题预测、标明模型版本的研究比例。

---

## 4. Discussion（条目 23a–d）

### 4.1 Principal findings（23a）
- 结合其他证据解释：增益随对照强度下降；协作的贡献 vs 预算/采样的贡献（H4）；成本代价；难题是否更值得多花钱。
- 与已有综述和大型受控基准（如 MedAgentsBench）的结果比较。

### 4.2 Limitations of the evidence（23b）
- 考试题准确率是间接结局（efficacy ≠ effectiveness）；基线不匹配常见；单次运行、无方差；模型版本漂移；测试集污染；成本多为推算。

### 4.3 Limitations of the review process（23c）
- AI 评审与 AI 提取（两实例非真正独立；评审模型中途更换）；ARB 为单人；回顾性注册；OpenAlex 缺口（D-038）及补检；无法获取全文的记录；排除预印本的代价（领域内大量研究只在 arXiv）；SinoMed 未检索；Cochrane 只计数。

### 4.4 Implications（23d）
- 对实践：不要把考试题增益直接外推为临床价值；
- 对研究：建议的最低报告集——最强单代理基线、同预算 self-consistency 对照、每题调用次数与 token、多次运行与区间、逐题预测公开；
- 对未来综述：活综述的更新节点。

### 4.5 Conclusion
- 两到三句，与摘要结论一致，不超出证据等级。

---

## 5. Other information（条目 24–27）

| 条目 | 内容 | 状态 |
|---|---|---|
| 24a 注册 | OSF 注册号与日期，PROSPERO 不适用的说明 | ☐ |
| 24b protocol | protocol v1.0 的访问地址与 SHA-256 | ☑ |
| 24c 修订 | 修订表（2.1 节）全文放补充材料 | ◐ |
| 25 资助 | | ☐ |
| 26 利益冲突 | 研究者本人或其课题组的 2 项研究（R01364、R02860）及处理（S7、D1/D5/D6 从严） | ☑ |
| 27 数据、代码与材料 | 检索式原文、各阶段判定 CSV、提取表、偏倚评价表、分析脚本、`numbers.tex` 生成链；OSF/Zenodo DOI。**全文与 digest 因版权不公开** | ◐ |
| AI 使用声明（期刊要求） | 各阶段使用的模型名称、版本、日期、提示词位置、人类监督方式 | ☐ |

---

## 6. 图表清单

| 编号 | 内容 | 对应条目 | 状态 |
|---|---|---|---|
| Figure 1 | PRISMA 2020 流程图（含补检） | 16a | ◐ |
| Figure 2 | ΔAcc 按对照类型的梯度 | 20b、RQ1 | ◐（预试版 fig1 需重画） |
| Figure 3 | ΔAcc–R 散点与 Pareto 前沿 | RQ3 | ◐ |
| Figure 4 | 难度分层 | RQ4 | ◐ |
| Figure 5 | 偏倚风险汇总 | 18 | ☐ |
| Table 1 | 纳入研究特征（简表） | 17 | ☐ |
| Table 2 | 主分析与亚组 | 20b–c | ◐ |
| Table 3 | 敏感性分析 S1–S9 | 20d | ◐ |
| Table 4 | Summary of findings（GRADE） | 22 | ◐ |
| 补充 S1 | 全部检索式（PRISMA-S） | 7 | ☑ |
| 补充 S2 | 修订与偏离表 | 24c | ◐ |
| 补充 S3 | 全文阶段排除表 + 16b 边界案例 | 16b | ◐ |
| 补充 S4 | 纳入研究特征全表 | 17 | ◐ |
| 补充 S5 | 逐研究偏倚评价与理由 | 18 | ☑ |
| 补充 S6 | 逐比较数据 | 19 | ◐ |
| 补充 S7 | PRISMA 2020 清单（标页码） | — | ☐ |

---

## 7. 动笔前仍需完成的步骤（按依赖顺序）

1. 补检 S3：剩余全文获取与双人全文筛选；主池 S3 第 17–20 批的评审模型问题（补登 + 决定是否用 Claude 重做）。
2. ARB：五份抽查表、3 条 S3 分歧、重复研究对、decision-log 中 6 条待签署决定。
3. A-012 落地：核实 18 条疑似已发表的预印本与 4 条未标注记录，`S3_final.csv` 加 X11。
4. 新纳入研究：提取、核对、偏倚评价；证据图 78 项研究的核对。
5. 重跑：流程图计数、主分析、敏感性、亚组、H1–H4、成本 R、GRADE → 更新 `numbers.tex`。
6. 按本大纲重写方法与结果；更新 `design/steps.md`。

可以先写、不依赖最终数字的部分：引言、方法全节（2.1–2.12）、讨论中"评审过程的局限"、补充材料 S1 / S5。
