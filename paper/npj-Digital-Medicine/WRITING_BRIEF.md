# 写作简报（WRITING BRIEF）— npj Digital Medicine 稿件草稿

> 生成日期：2026-12-15。所有分节写作 agent 必须先完整阅读本文件，再阅读
> `paper/outline_v1.md`（项目根目录下）中与自己章节对应的部分。
> 项目根目录：`/Volumes/samsung/PycharmProjects/MedicalReview`（下文相对路径均以此为根）。

## 0. 任务与稿件定位

- 目标期刊：**npj Digital Medicine**（Springer Nature；LaTeX 模板 `sn-jnl.cls`，
  `\documentclass[pdflatex,sn-nature]{sn-jnl}`，模板原件在本目录 `sn-article.tex`）。
- 稿件类型：systematic review（PRISMA 2020 合规；另参考 PRISMA-S、SWiM、GRADE）。
- 本稿是**工作草稿**：补检 S3 未做完（主池 658/771）、ARB 裁定未完成、
  A-012（预印本排除 X11）尚未落地、主分析为过程性结果。草稿必须**如实反映**这一状态，
  不得把暂定数字写成最终结论。合并稿 main.tex 顶部会插入 `\ProvisionalBanner`。

## 1. 研究问题（写作的事实基准）

主问题：LLM 多代理系统（MAS）在**文本型医学考试式选择题**上，相对
**核心三维匹配的单代理基线**的准确率增益 ΔAcc 与推理成本倍数 R 如何权衡。

- PICO（design/plan.md §1.2 改编）：P=文本医学考试 MCQ 题集；I=LLM 驱动 MAS
  （含内部消融）；C=匹配单代理基线（**禁止按准确率选基线**）；O=(ΔAcc, R) 对，
  及派生指标 RRB、CEI、ICAR；MID_ΔAcc = 2.0 pp；R 主口径 = 每题 LLM 调用次数。
- RQ1–RQ4 与 H1–H4：见 `design/plan.md` §1.3–§1.4 与 outline §1.2。
  H4（同预算下 MAS vs self-consistency@k）是最尖锐的检验，摘要与讨论须提及。
- EG（Evaluation Group）概念：`benchmark × split × 抽样方式` 为键，不同抽样永不合并；
  定义见 design/plan.md §2.5。主分析 EG = MedQA、MedMCQA、MMLU 医学子集（具名）；
  次级 = PubMedQA、MedBullets、MMLU-Pro health、中文医考等。

## 2. 数字规则（硬性）

1. **一律使用宏，不得手抄任何数字。** 本目录有两个生成文件，均由
   `emit_manuscript_numbers.py` 生成（运行：`python3 paper/npj-Digital-Medicine/emit_manuscript_numbers.py`）：
   - `numbers.tex` — 项目自带的 `analysis/emit_numbers.py` 输出（重定向到本目录）：
     流程图主池计数、`\GradeLevel`、`\RoB*`、`\MID`、`\PrimaryStudies`、`\Reconciled`、`\StudiesTotal`，
     以及两个提取臂的 `\ArmA*`（提取者 EA）/`\ArmB*`（提取者 EB）。
   - `numbers_extra.tex` — 补充宏：**调和后主分析 `\Main*`**（`\MainK`、`\MainN`、`\MainMedian`、
     `\MainStudyMedian`、`\MainCIlo`、`\MainCIhi`、`\MainPctAtMID`…）、敏感性 `\SensOne*`…`\SensNine*`
     （S1–S9；S6 = `\SensSix*`）、未定稿筛选数 `\FlowPendingDecisions`、排除码计数 `\FlowExclXOne`…、
     纳入报告的发表状态 `\IncPublished`/`\IncPreprint`/`\IncPubUnknown`、
     补检这一路流程 `\Supp*`/`\OpenAlexVThree*`/`\Backlog*`、κ `\KappaSThreeMain`/`\KappaSTwo` 等。
   溯源见 `numbers_manifest.json` 与 `numbers_extra_manifest.json`。
2. **口径（2026-12-15 更正）**：`\ArmA*`/`\ArmB*` 是**两个提取臂各自未调和的估计**
   （EA 研究级中位 +6.15，EB +3.90），**不是主分析**。主分析 = 调和后的 `\Main*`
   （k=\MainK，n=\MainN，比较级中位 +4.70，CI +3.00–6.30）——outline_v1 中的 "+4.7 pp（3.0–6.3）"
   正是这个口径，并不过时。稿件标题级数字一律用 `\Main*` 与 `\SensSix*`；
   `\ArmA*`/`\ArmB*` 只用于报告"两个 AI 提取者之间的差异"（透明性），须明确标注为提取臂、未调和。
3. 流程图有**两路**：主池（`\Flow*`）与补检+OpenAlex v3（`\Supp*`→`\Backlog*`），
   合并稿必须两路都报。主池有 `\FlowPendingDecisions` 份已双人评审但未定稿（待 ARB），
   须如实写明；`\FlowIncludedReports` 含 `\IncPreprint` 份仅预印本（X11 落地后将排除）。
4. 宏里没有的数字（如 H1–H4 检验结果、R 中位数、报告实践比例）：能从
   `analysis/outputs/*.json|csv` 核实则在行尾加 `% PROVISIONAL — regenerate after pipeline rerun`；
   拿不到就用 `\todo{...}`（或 `% DATA-TODO` 注释），**勿造数**。
5. **不得虚构任何数值、引用、注册号、日期。** 不确定就用 `% DATA-TODO` 标记。

## 3. 引用规则（硬性）

- 只允许使用能在项目内核实出处的引用：优先从 `paper/latex/medical-review.bbl`
  提取真实文献条目（可复制到本目录 `refs.bib`），或 `search/` 下有据可查的条目。
- 引用键无法核实时，写 `% CITATION-TODO: <作者/年份/出处提示>` 占位，不要编造。
- PRISMA 2020 清单（Page et al., BMJ 2021）、PRISMA-S、SWiM、GRADE 等方法学文献
  在 .bbl 中若不存在，同样用 CITATION-TODO。

## 4. 写作格式

- **正文语言：英文**（npj 为英文期刊）。术语首次出现给全称。
- 每个 part 文件是**纯 LaTeX 片段**：不含 `\documentclass`、`\begin{document}`，
  从 `\section{...}` 或 `\subsection{...}` 开始。合并由 main.tex 用 `\input{parts/...}` 完成。
- 表格用 `booktabs`（\toprule/\midrule/\bottomrule）；图用占位
  `% FIGURE-TODO: ...` 加说明文字（图尚未生成，勿引用不存在的文件）。
- 章节编号由 main.tex 统一管理，part 内用 `\section`/`\subsection` 即可。
- 篇幅目标（正文，不含补充材料）：Introduction ~800 词；Methods ~3000 词；
  Results ~2500 词；Discussion ~1800 词。超出时优先砍重复内容而非删必要信息。
- 每写完一小节即落盘（增量写作），不要攒到最后一次性写文件——网关可能中断。

## 5. 大纲 §0 的三项锁定决策（全文必须遵守）

1. `paper/latex/medical-review.tex` 是预试（A 线）稿，方法与结果**整体重写**；
   引言、讨论框架可改写沿用，但数字口径以 B 线为准。
2. **核心信息**：增益随对照强度单调下降，对最强单代理时不再可辨（numbers.tex 的
   ArmA/ArmB 与 S6 口径）。主分析按方案报告匹配基线；S6 结果必须出现在
   摘要和讨论的显著位置。不得只报 "+X pp" 单一数字。
3. **纳入范围（A-012）**：只纳入同行评审发表研究；仅预印本研究排除（X11，
   落地中），其数据作敏感性分析 S8 报告。Methods 与 Results 须写明。

## 6. 纳入/排除标准（Methods 必须写清楚，用户特别强调）

- 纳入 IN1–IN7：见 `screening/fulltext_instructions_v2.md`（判定口径 C-2/C-3/C-4）
  与 `design/plan.md` §2.2；`protocol/protocol_v1.0.md` §8 为冻结版原文。
- MAS 操作化定义：≥2 个 LLM 代理有不同角色/状态/推理轨迹，最终答案前有内容层面的
  信息交换与裁决；**判据是"第二个 LLM 是否对另一代理产出做内容层面裁决"**，不是"有没有辩论"。
  边界（codebook C-7–C-11）：自聚合、仅作平票裁决、仅训练期多代理、非 LLM 打分器不算。
- 排除码 X1–X11 定义表（X11 = 仅预印本，A-012）：`design/plan.md` §2.3、
  `screening/fulltext_instructions_v2.md`。
- 分析单位：study × arm × backbone × EG × 条件；study 与 report 归并规则见 plan §2.4。
- EG 分层：primary / secondary / evidence-map / background。

## 7. 关键源文件地图（写各节时按需精读）

| 内容 | 文件 |
|---|---|
| 大纲（章节任务书） | `paper/outline_v1.md` |
| 冻结方案 | `protocol/protocol_v1.0.md` |
| 研究设计（RQ、EG、纳排、合并） | `design/plan.md` |
| 修订与偏离 | `protocol/amendments.csv`、`protocol/decision-log.md` |
| 判定说明（筛选口径） | `screening/reviewer_instructions_v2.md`、`screening/fulltext_instructions_v2.md` |
| 检索策略与日志 | `search/formal/`、`search/supplement/`、`search/search-log.csv`、`search/sentinel-recall_v3.csv`、`search/press-review.md`、`search/press-review-round2.md` |
| 提取 schema 与 codebook | `extraction/schema_v1.6.json`、`protocol/codebook_v1.0.md` |
| 偏倚风险工具 | `protocol/rob_instrument_v3_4.md`、`protocol/rob_final_batch0*.csv` |
| GRADE 框架 | `protocol/grade_framework_v1.md`、`analysis/outputs/grade_reconciled.json` |
| 分析输出 | `analysis/outputs/`（numbers_manifest.json、analysis_provisional.json、reconcile_primary.csv、exclusion_decomposition.csv） |
| 数字宏 | `paper/npj-Digital-Medicine/numbers.tex` |
| 执行日志（过程事实） | `protocol/execution-log.md` |
| 预试稿（可改写引言/讨论框架） | `paper/latex/medical-review.tex`、`paper/latex/medical-review.bbl` |

## 8. 16 项质量要求（每个 agent 自查；评审 agent 按此打分）

1. **逻辑性**：论证链完整；每个结论有对应证据；无循环论证。
2. **完整性**：覆盖大纲分配的全部小节与 PRISMA 条目；不缺必要内容。
3. **必要性**：每段都服务于研究问题或 PRISMA 合规，无填充文字。
4. **可读性**：英文清晰；术语首现给全称；长句拆分；npj 读者（临床+技术）可懂。
5. **可复现性**：检索式、筛选规则、提取口径、分析方法写到可复现粒度。
6. **简洁性**：无节内重复；与其他节重复的内容用交叉引用（\S、Table）。
7. **一致性**：数字、术语、标准跨节一致；数字与 numbers.tex 宏一致。
8. **连贯性**：节间有过渡；Methods–Results–Discussion 一一对应。
9. **相关性**：紧扣 RQ1–RQ4；不跑题。
10. **客观性**：如实报告零结果与不利证据（尤其 S6、H4、Very Low GRADE）；不夸大。
11. **准确性**：数字/标准/日期/引用与源文件一致；暂定状态如实标注。
12. **研究有效性**：方法学选择（配对差、研究为推断单位、聚类 bootstrap、预设 MID、
    禁止计票）表述正确。
13. **证据充分性**：结论强度与证据等级匹配；不足处明说。
14. **贡献清晰性**：引言点明空白（配对比较+成本分析+EG 分层+对照梯度），讨论呼应。
15. **适用边界与透明性**：写明外推边界（考试题≠临床）、AI 评审局限、回顾性注册、
    预印本排除的代价。
16. **引用可靠性**：只引可核实的文献；占位用 CITATION-TODO，不虚构。

## 9. 当前过程状态（写 Results/Discussion 时的诚实基线，2026-12-15）

- 主池 S3 全文筛选 658/771（113 份全文未获取）；backlog 176/307。
- ARB 待裁定：3 条新 S3 分歧 + 21 条旧分歧 + 43 条理由码冲突。
- A-012（X11 预印本排除）落地中：18 条疑似已发表候选待核实。
- 主分析（贡献主分析的 28 项研究）已核对；证据地图核对 56/134 未完成。
- 因此：Results 中所有 k/n/效应值使用 numbers.tex 宏并标注 provisional；
  Discussion 4.3（评审过程局限）必须如实写 AI 评审、单人 ARB、回顾性注册、
  评审模型中途更换（第 17–20 批）等事实。
## 10. 合并阶段的更正与补充规则（2026-12-15）

各 part 写完后合并时发现并更正了以下问题。评审 agent 请把这些当作**已知的敏感点**核对，
但不要默认它们已经改对——逐条回到来源验证。

1. **主估计 = 调和后分析**：`\Main*`（k、n、比较级中位数、CI、研究级中位数）。`\ArmA*`/`\ArmB*`
   只用于说明两个 AI 提取者之间的差异，且必须标注"未调和、非正式分析"。
2. **成本比 R 按指标分开报告**：R 由提取时"两臂都可得的第一个指标"算出（美元 → token → 调用），
   三种单位的比值不可合并。只用 `\RCallsMedian`/`\RUsdMedian`/`\RTokensMedian` 及对应的
   `\StudRCalls` 等；`\RCostMedian` 是混合单位的值，**不得用于陈述**。
3. **只写已经算出来的结果**。尚未由流水线产出的量（H1–H4、对照类型梯度、δ_base、Pareto/ICAR、
   按结局 R 的 GRADE）只能写"尚未分析"，不得写成已有结论，也不得用"单调下降"这类梯度措辞
   （目前只有主分析与 S6 两个点）。
4. **D-016 措辞**：手稿不得表述为"由研究者本人裁定"。正确表述：研究者是仲裁人与担保人；
   执行中多数仲裁职能由 AI 执行代理在研究者明确授权下行使并逐条留痕；未决事项待研究者处理；
   ARB 抽查样本已抽出、尚未判定。
5. **流程图两路都要报**，并如实写出未定稿数（主池 `\FlowPendingDecisions`、补检
   `\BacklogPendingDecisions`）；`\FlowIncludedReports` 含预印本（A-012 未落地）。
6. **标题风格**：正文一律用自动编号的 `\section`/`\subsection`/`\subsubsection`，不带手写编号，
   PRISMA 条目号写在标题行尾的注释里；每个小节带 `\label{sec:...}`。
7. **引用**：方法学文献已加入 `refs.bib`（经 Crossref 核验）；仍不得引用 `refs.bib` 中没有的键。
8. 表格须适配 372pt 版心（模板 `sn-nature` 选项的版心宽度）。
