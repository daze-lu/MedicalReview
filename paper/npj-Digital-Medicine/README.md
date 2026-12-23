# npj Digital Medicine 稿件草稿

LLM 多代理系统在医学考试题上的性能—成本权衡（系统综述，B 线）。模板：Springer Nature LaTeX
模板（`paper/npj_template/`，类选项 `sn-nature`）。**当前是工作草稿，数字为过程性结果，不得引用。**

## 构建与更新数字（2026-12-18 更新）

从仓库根目录起，按顺序运行。上游三步只在提取或筛选数据变化后需要；**`main_analysis.py` 必须带
`--source reconciled`**，默认值 `arms` 会把 `analysis_provisional.json` 覆盖成两个提取臂的结果，
`\Main*` 随之出错。

```bash
python3 analysis/main_analysis.py --source reconciled   # 上游 1：主分析、敏感性、亚组 -> analysis/outputs/analysis_provisional.json
python3 analysis/grade.py --source reconciled           # 上游 2：GRADE -> analysis/outputs/grade_reconciled.json
python3 analysis/exclusion_decomposition.py             # 上游 3：排除原因分解 -> analysis/outputs/exclusion_decomposition.csv
cd paper/npj-Digital-Medicine
python3 emit_manuscript_numbers.py   # numbers.tex、numbers_extra.tex 及生成表（Table 1 表体、Fig. 2 数据、si_*.csv）
python3 build_npj.py                 # 依次跑 emit_derived_numbers.py、emit_rq_numbers.py、emit_recheck_numbers.py、emit_included_refs.py，
                                     # 检查题目/摘要字数和全部断言，再 latexmk -> main.pdf
python3 build_supplementary.py       # 生成 supplementary.tex
TZ=UTC latexmk -xelatex -interaction=nonstopmode supplementary.tex   # 含中文检索式，须用 XeLaTeX
```

中文（CNKI）检索式所需 CJK 字体默认 macOS 的 "Songti SC"；其他机器在运行 `build_supplementary.py` 前设置环境变量
`NPJ_CJK_FONT`（如 Windows 用 `NPJ_CJK_FONT=SimSun`）；IEEE TAI 的包装脚本
`../ieee-tai/build_supplementary_tai.py` 使用同一变量。

生成的补充材料以 "About this Supplementary Information" 开头：说明 Note 与八张表如何组织（按正文首次引用顺序编号）、
pp / $\Delta$ / $R$ / NR / S1--S9 / RQ1--RQ4 的约定，以及一行一条的 Contents 列表；每张表另起一页，图例改为加粗
引导段（"What this table lists/shows"、"Columns"、"Codes"/"Sampling"/"Values"、"Source"）；PDF 带 hyperref 书签便于
导航；表 7 的十三个协作组件改为项目符号列表。

需要 TeX Live 2026（`build_npj.py` 里写死了本机路径 `/Volumes/samsung/texlive/2026/bin/universal-darwin`，
换机器时设环境变量 `TEX_BIN`）和 Python 3.11+（只用标准库）。

稿件里**不手抄任何结果数字**：正文只用宏。宏来自四个生成文件，各有溯源清单：

| 文件 | 生成脚本 | 内容 | 溯源 |
|---|---|---|---|
| `numbers.tex` | `emit_manuscript_numbers.py`（调用 `analysis/emit_numbers.py`） | 流程计数、GRADE、偏倚风险、两个提取臂 `\ArmA*`/`\ArmB*`（**不是主分析**） | `numbers_manifest.json` |
| `numbers_extra.tex` | `emit_manuscript_numbers.py` | 调和后主分析 `\Main*`、敏感性 `\Sens*`、亚组 `\Subg*`、补检流程、κ、成本（按指标分开）、报告实践 | `numbers_extra_manifest.json` |
| `numbers_derived.tex` | `emit_derived_numbers.py` | 派生量 `\Dv*`（逐行位移、近等预算窗、best-of-k 上界等），带断言 | `numbers_derived_manifest.json` |
| `numbers_rq.tex` | `emit_rq_numbers.py` | RQ1–RQ4 `\Rq*`（配对差距、同类基线离散度、同源去重、自洽性、消融、难度、答案解析），带守卫断言；另写补充表 6–7 的数据 `tables/si_rq_*.csv` | `numbers_rq_manifest.json` |
| `numbers_recheck.tex` | `emit_recheck_numbers.py` | 盲法 AI 复核（A-014）`\Rc*`：核查者间 κ、误排率与提取错误率（精确区间）、更正前估计，带断言 | `numbers_recheck_manifest.json` |

## 文件（2026-12-18，RQ1–RQ4 版）

```
main.tex                    合并稿（草稿状态框可用 \draftfalse 关闭）
parts/01_title_abstract     标题、关键词、摘要（≤150 词）
parts/02_introduction       引言（6 段：背景与意义 → RQ1–RQ4 各一段 gap → 末段列 RQ 与文章结构）
parts/03_results            结果：开篇导览段（重述 RQ1–RQ4、说明各小节结构）、筛选（Fig. 1）、研究特征（Table 1）、
                            偏倚（Table 2）、RQ1（Fig. 2、Table 3）、RQ2、RQ3、RQ4（Table 4 各问题证据汇总）、
                            报告实践（Table 5 评价标准）、GRADE（Table 6）、Summary（末段回应研究目标）
parts/04_discussion         讨论（RQ1→RQ4、有效设计、适用条件、局限段、结语段；npj 不允许 Limitations/Conclusion 小节）
parts/05_methods            方法（含 Statistics and reproducibility；RQ3 定义样本级与数据集级两层难度）
parts/06_declarations       数据与代码可用性（GitHub 占位链接）、资助（无）、作者贡献（三作者方案）、利益冲突（无）
parts/08_si_note2           补充材料 Note 2（RQ1–RQ4 的补充结果，含敏感性分析表；由 build_supplementary.py 引入）（2026-12-21 新增）
si_readable.py              补充材料 Note 1（检索词表，自动核对可逐字还原 12 个库的检索式）与 Table 2、7 的可读标签（2026-12-21 新增）
supplementary_search_queries.txt  Supplementary Data 1：各库原始检索式（由 build_supplementary.py 生成）
figures/                    流程图（宏驱动）、逐研究图（生成）、RQ2/RQ3 图（rq2_*.pdf、rq3_*.pdf，由仓库根目录 figures/make_rq_plots.py 生成并复制）
tables/                     Table 1 表体与补充表数据（生成）
si_amendments_en.csv        补充表 5（修订与偏离，英文摘要）
build_supplementary.py      生成 supplementary.tex：补充说明 1；补充表 1 纳入研究、2 比较行、3 亚组、4 偏倚、
                            5 修订与偏离、6 同模型同题库基线、7 消融、8 PRISMA 2020/PRISMA-S/SWiM 清单
                            （与 ../ieee-tai 共用；npj 编号由 NPJ_NUMBER 映射）
refs.bib / refs_included.bib  参考文献（后者由 emit_included_refs.py 生成）
WRITING_BRIEF_v4.md         本版写作说明（研究问题、结构、术语、17 条标准）
reviews/v4/                 本版评审：REVIEW_BRIEF.md、各轮报告 roundN_<角色>.md、roundN_decisions.md
archive/                    旧稿（draft_2026-12-17_pre-RQ/ 为改 RQ 前的版本）
```

## 存档内容（正文 Data availability 的文件清单，2026-12-22 移至此处；路径相对仓库根目录）

- 方案与分析计划：`protocol/protocol_v1.0.md`、`design/plan.md`
- 修订、决策、执行日志：`protocol/amendments.csv`、`protocol/decision-log.md`、`protocol/execution-log.md`
- 可行性门禁编码：`gate/`；检索式与日志：`search/`
- 各 AI 代理的指令、裁定规则、两名评审代理的全部筛选决定与理由码：`screening/`
- 提取模式 `extraction/schema_v1.6.json`、比较行定义 `extraction/row_grain_ruling_v1.md`、调和后数据 `extraction/v2/reconciled/`
- 研究分组与共享基线：`screening/S3/study_groups.csv`、`screening/S3/shared_baseline_sources.csv`
- 偏倚风险工具与判断：`protocol/rob_instrument_v3_4.md`、`protocol/rob_final_batch0*.csv`
- 证据确定性框架与评级：`protocol/grade_framework_v1.md`、`analysis/outputs/grade_reconciled.json`
- 盲法 AI 复核（A-014）：计划与抽样、裁定脚本 `verification/`；抽样条目与标准 `agent_check/shared/items/`、`agent_check/shared/criteria/`；
  两名核查代理与裁定代理的结果 `agent_check/author1/`、`author2/`、`author3/`；原判定（答案键）`agent_check_key/`
- 生成的补充数据表：`paper/npj-Digital-Medicine/tables/si_*.csv`；数字溯源清单：`numbers*_manifest.json`
- 纳入文献全文受版权保护，不随仓库分发

**注意**：`analysis/lib/`、`parts/`、`emit_derived_numbers.py`、`emit_rq_numbers.py`、`build_npj.py` 目前未纳入
git（`.gitignore` 排除了 `lib/` 与 `parts/`），克隆仓库无法复现，提交前须由作者处理。

## 合并时做过的更正（2026-12-15）

这些是初稿各 part 之间不一致或与来源不符、在合并阶段改掉的地方，供复核时重点看：

1. **主估计口径**：`\ArmA*`/`\ArmB*` 是两个提取臂未调和的估计，不是主分析。主分析是调和后的
   `\Main*`（k=\MainK，n=\MainN，中位 +\MainMedian pp，CI +\MainCIlo 至 +\MainCIhi）。
2. **成本比 R 不能混指标**：提取时按"两臂都可得的第一个指标"计算（美元 → token → 调用次数），
   所以 70 个 R 值分属三种单位（美元 16 行、token 21 行、调用 33 行），只按指标分别报告。
3. **流程图两路**：主池之外还有补检 + OpenAlex v3 一路（`\Backlog*`）；主池有
   `\FlowPendingDecisions` 份已评审未定稿，补检有 `\BacklogPendingDecisions` 份未评审。
4. **D-016**：手稿不得写成"由研究者本人裁定"；仲裁职能多数由 AI 执行代理在研究者授权下行使。
5. 不再陈述尚未计算的东西："随对照强度单调下降"（只有主分析与 S6 两点）、H1–H4、对照类型梯度、
   δ_base、Pareto/ICAR。
6. 删除未核实的陈述：Cochrane 命中"均已被其他库收录"、S1 的 κ 用错了池、S1 规模带的方向写反、
   "中位 R 高出一个数量级"等。
7. 利益冲突：R02860 在全文阶段被两人一致排除（X1），只有 R01364（ST022）进入主分析，S7 排除 1 项。
8. 修订表共 `\AmendmentsTotal` 条（初稿写 19 条有误）。

## 已知问题与待办（提交前必须解决）

**流水线侧（不是稿件能解决的，需要研究者处理）**

- `analysis/lib/estimators.py` 的 `RRB` 实现为 `R`，与 `design/plan.md` 的定义
  `ΔAcc/(100−Acc_baseline)` 不一致。稿件未报告 RRB 数值。
- `analysis/grade.py` 的"命名基准但未评分"比例用的是写死的 52/298（因为
  `analysis/outputs/benchmark_mention_vs_use.json` 不存在），需要重跑 `benchmark_mention_vs_use.py` 核实。
- GRADE"偏倚风险"一栏的分母是未折叠的 249 行，而主分析的 n 是折叠后的 195，稿件里已分别说明。
- （2026-12-18）H1–H4 的研究数都不足以做符号检验，已在稿中说明；δ_base 已按同类基线计算（偏离方案，见补充表 5）。
  对照类型梯度、ΔAcc–R Pareto、ICAR/CEI、按结局 R 的 GRADE 仍未计算。
- `emit_numbers.py` 若吸收 `numbers_extra.tex` 的宏，可删除 `emit_manuscript_numbers.py`。

**评审状态**

- 主池 110 份、补检 6 份已评审/有全文但未定稿；24 条决策分歧 + 43 条理由码冲突待仲裁。
- A-012（X11）尚未落到筛选表和流程计数；18 条疑似已发表版本待核实。
- 第 17–20 批更换评审模型（Qwen4-35B-A3B）尚未登记；第 1–16 批的评审模型名称项目内无记录。
- ARB 抽查样本已抽出（171/235/20/102/148 条），尚未判定。

**稿件侧**

- 作者信息、资助、OSF 注册号、数据/代码 DOI 均为占位。
- 图 1–5 均为占位框（流程图、对照梯度、ΔAcc–R、难度、偏倚风险）。
- 补充材料 S1–S7 尚未汇编；PRISMA 2020 清单（S7）尚未标注页码。
- 方法部分少数过程统计仍是按来源文件手写的（如提取核对差异率、预试数字），
  位置见 `reviews/round1_factcheck.md`。
- npj Digital Medicine 的现行作者指南（字数、摘要、展示项数量、参考文献上限）未核对：
  模板目录的 README 记录抓取模板时未读这些页面。

## 模板相关

- `sn-jnl.cls`、`sn-article.tex`：模板原样副本。
- `sn-nature.bst`：**本地副本，含一处修复**（文件头有说明）。官方 v1.1 的
  `format.in.ed.booktitle` 漏了开头的 `booktitle`，导致所有无编者的会议论文条目 BibTeX 报
  "can't pop an empty literal stack"，且印出的参考文献缺会议名。模板目录里的原件未改动。
- 该类选项下版心只有 372pt 宽，表格都按此宽度重排；逐研究特征表用横排表（`sidewaystable`）。

## 2026-12-21 五位 AI 评审后的修订（v5）

- 合并后的问题清单与处理状态：`reviews/v5/combined_review_2026-12-21.md`。
- 新脚本（仓库根目录运行）：`extraction/v2/s6_comparator_fix_2.py`（ST008、ST056 的 S6 对照）、
  `extraction/v2/st002_agent_count_fix.py`、`tables/rq3_st063_uncertainty.py`（现含 ST063 全部五个基线与 ST065）、
  `analysis/bootstrap_coverage_simulation.py`。两项数据更正都待研究者确认。
- 重建顺序：上述脚本 → `analysis/main_analysis.py`、`grade.py`、`exclusion_decomposition.py` → `emit_*` → `build_npj.py`、`build_supplementary.py` → LaTeX。
