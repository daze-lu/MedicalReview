# npj Digital Medicine 稿件草稿

LLM 多代理系统在医学考试题上的性能—成本权衡（系统综述，B 线）。模板：Springer Nature LaTeX
模板（`paper/npj_template/`，类选项 `sn-nature`）。**当前是工作草稿，数字为过程性结果，不得引用。**

## 构建与更新数字

```bash
cd paper/npj-Digital-Medicine
python3 emit_manuscript_numbers.py                 # 1. 重新生成全部数字宏和生成表（流水线有任何变化后都先跑）
latexmk -pdf -interaction=nonstopmode main.tex     # 2. 正文 -> main.pdf（目标 ≤20 页）
python3 build_supplementary.py                     # 3. 由仓库文件生成 supplementary.tex
latexmk -xelatex -interaction=nonstopmode supplementary.tex   # 4. 补充材料 -> supplementary.pdf（含中文检索式，须用 XeLaTeX）
```

稿件里**不手抄任何结果数字**：正文只用宏。宏来自两个生成文件，各有溯源清单：

| 文件 | 内容 | 溯源 |
|---|---|---|
| `numbers.tex` | 项目自带的 `analysis/emit_numbers.py` 的输出（输出重定向到本目录，`paper/latex/` 不受影响）：主池流程计数、GRADE、偏倚风险、两个提取臂 `\ArmA*`/`\ArmB*` | `numbers_manifest.json` |
| `numbers_extra.tex` | 该脚本尚未输出的宏：**调和后主分析 `\Main*`**、敏感性 `\SensOne*`…`\SensNine*`、亚组 `\Subg*`、补检一路的流程 `\Supp*`/`\Backlog*`、未定稿数、排除码、κ、成本（**按指标分开**）、报告实践、GRADE 依据 | `numbers_extra_manifest.json` |

## 文件（2026-12-16 改为 20 页版）

按 npj Digital Medicine 的 Article 格式重写（内容类型页 2026-12-16 读取：题目 ≤15 词且无标点；摘要 ≤150 词、
无小标题；引言无小标题；结果有小标题；讨论无小标题、不设单独的局限或结论节；**方法放最后，且全部方法必须在正文**；
参考文献约 60 条以内；图注每幅 ≤350 词）。旧的 44 页稿在 `archive/draft_2026-12-15/`。

```
main.tex                    合并稿（草稿状态框可用 \draftfalse 关闭）
parts/01_title_abstract     标题、关键词、摘要（150 词）
parts/02_introduction       引言
parts/03_results            结果（Fig. 1 流程图、Table 1 研究特征、Table 2 偏倚、Fig. 2 逐研究、Table 3 敏感性、Table 4 GRADE）
parts/04_discussion         讨论（含证据与过程的局限）
parts/05_methods            方法
parts/06_declarations       数据与代码可用性、致谢（资助）、作者贡献、利益冲突
figures/prisma_flow.tex     流程图（宏驱动）
figures/per_study_*         逐研究图（生成）
tables/tab_primary_studies.tex   Table 1 表体（生成）
tables/si_primary_comparisons.csv  补充表 5 的数据（生成）
tables/si_subgroups.tex     补充表 4（亚组，宏驱动）
si_amendments_en.csv        补充表 1（修订与偏离的英文摘要，据 protocol/amendments.csv 与决策日志手写）
build_supplementary.py      生成 supplementary.tex：补充说明 1 检索式；补充表 1–6
refs.bib / refs_included.bib  参考文献（后者由 emit_included_refs.py 生成，仅主分析 28 项；其余纳入研究见补充表 2）
reviews/                    评审报告（REVIEW_BRIEF_v2.md 为 20 页版的评审说明）
```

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
- H1–H4 检验、对照类型梯度、δ_base、ΔAcc–R Pareto、ICAR/CEI、按结局 R 的 GRADE 都还没有算。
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
