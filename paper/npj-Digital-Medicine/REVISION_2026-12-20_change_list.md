# 修改清单 · v4.4（2026-12-20）

范围：仅 npj Digital Medicine 稿件（`parts/`、`build_supplementary.py`、`protocol/`、`si_amendments_en.csv`）。
IEEE TAI 稿未动。冻结方案 `protocol/protocol_v1.0.md` 未回写。

## 1. 引言（parts/02_introduction.tex）
- 末段四个研究问题按指令逐字替换（RQ1 增益幅度＋比较者选择与评价条件敏感性；RQ2 代理数/讨论轮次→准确率与推理成本＋与自洽性在可比推理预算下比较；RQ3 增益随难度变化＋证据支持程度；RQ4 研究内消融支持的机制＋准确率贡献与推理成本的区分）。问题顺序不变，未增删问题。
- 第 4 段（RQ2 动机）补 "or the number of discussion rounds"；贡献句补 "and rounds"。
- 头部注释新增 ROUND v4.4 块（含与 Methods/Suppl Table 5 的对应关系）。

## 2. 方法（parts/05_methods.tex）
- 假设 H1–H4 文字原样保留；新增映射句 "The mapping is H1 to RQ2, H2 to RQ1, H3 to RQ3, and H4 to RQ2"。
- 修订说明：重组发生在结果已知之后、措辞修订发生在证据盘点之后；纳排标准与预设假设未变；冻结方案未回写（引用 amendment A-013）。
- RQ1 标题改为 "size of the gain and its sensitivity to comparator choice and evaluation conditions"。
- RQ2 标题补 rounds；新增 "Two budgets are distinguished"（严格等调用预算 vs 事后近成本窗口，0.8–1.25 边界固定未扩大）。
- RQ3 新增探索性重分析段：外部 IRT 候选难度分数（MedQA 题项，公开仓库，provenance 已记录）＋逐题结果按题文连接；分层仅对已发布逐题结果的研究完成；身份对齐、校准面板独立性、与各研究自身题目统计的验证未完成；不进入主估计。
- RQ4 新增多因素配置变化句（记录而未分析；预设六机制、事后单成分扩展、多因素变化分别记录）。
- 头部注释新增 ROUND v4.4 块。

## 3. 结果（parts/03_results.tex）与讨论（parts/04_discussion.tex）
- Results RQ2 小节标题补 "and rounds"。代理数段落：
  - "None of these ablations reported cost" → "A cost ratio was reported for \RqAgentWithR\ of the \RqAgentRows\ rows (one study, monetary cost); it rose with the number of agents added, at most roughly doubling the cost from two to four agents"（守卫：agent_R 全部 >1、最大 <2.1）。
  - KAMAC 专属括注 → 双阶梯研究句（ST074 随初始专家增加而下降；ST129 随配置变化，方向混合）。
  - 新增 "in the remaining study the direction varied across configurations"（第 5 项研究中位差为 0）。
- Results RQ3 新增一句：探索性外部 IRT＋逐题重分析（验证状态；不进入主估计）。
- Results RQ4："No study reported the cost of an ablation" → "...of a mechanism ablation"（机制行 RqMechRReported=0 守卫覆盖；代理数行已含报告成本，属 RQ2）。
- Table 4（rqsummary）RQ2 代理行："cost not reported" → "direction mixed in the rest; cost ratio reported for \RqAgentWithR\ rows of one study"。
- Discussion RQ2 段：代理消融句同步（"cost was reported for 12 of the 21 rows from one study, the 2 studies that tested three or more agent counts disagree on direction"）。
- Discussion RQ3 段：新增探索性 IRT 从句（同 Methods 验证状态）。
- 两文件头部注释新增 ROUND v4.4 / v4-4 块。

## 4. 补充修订表（Supplementary Table 5）与协议文件
- build_supplementary.py：新增 RQ_CORRESPONDENCE（7 行：分析｜对应问题｜来源说明），渲染为 Suppl Table 5 内第二张表（含 H1–H4 映射导语）。
- si_amendments_en.csv：新增 A-013（2026-12-20，"Yes (results and evidence inventory seen)"）。
- protocol/amendments.csv：新增 A-013 行（中文，同内容；decision_ref D-044）。
- protocol/decision-log.md：新增 D-044 行（研究者下达修订指令、执行代理落实；依据＝修订指令＋144 项证据盘点；影响条款列表）。
- 编号未占用（A-008 未启用、D-044 为下一个可用号）；实际日期 2026-12-20。

## 5. 摘要（parts/01_title_abstract.tex）与补充材料
- 摘要目的句新增 "asking gain size, cost, item dependence, mechanism"（对应 RQ1–RQ4）；新增代理数事实句 "More agents helped (2 studies) or hurt (2)"（守卫：两计数均 >0）；为守 150 词上限：CI 改逗号式、"study-by-component"→"component-ablation"、删 "systematic"（标题已含设计名）。恰 150 词（build_npj.py 计数）。
- 探索性 IRT 结果未进入摘要（验证未完成）。
- build_supplementary.py table_ablations()：成本检查改为分面板（RQ4 行数 vs \RqMechRDerived；RQ2 行数 vs \RqAgentWithR）；图例更新（面板 a 报告货币成本比、面板 b 派生比值）；ABLATION_R_METRIC 注释更新。
- PRISMA/SWiM 位置索引：4 处 "Inference cost, number of agents, and self-consistency" 同步为新小节标题。

## 6. 数字级联修正（重跑 emit_manuscript_numbers.py 后对齐已提交的筛选状态）
- \StudiesTotal\ 134→144、\FlowIncludedReports\ 136→156、\FlowDecided\ 548→669、\FlowExcludedReports\ 412→513、\FlowExclXOne\ 250→301、\FlowExclXTwo\ 153→194、\DvLate*\ →0、\DataLockDate\ →20 December 2026、\AmendmentsTotal\ 17→18、\AmendmentsSeriesA\ 11→12（来源：commit 625ecfe 的筛选合并＋本轮 A-013）。
- 新增宏：\RobRatedTotal\（134 已评）、\ExdecPending\（10 待提取）。
- Results RoB 句改为 "134 of the 144 included studies were rated ...; the remaining 10 ... await assessment"（不再声称全部已评）。
- Results 选择段改为 "Of the 134 included studies with extraction tables, ..."＋段末 "The remaining 10 included studies await extraction."。
- build_supplementary.py table_included()：Suppl Table 1 现列出全部 144 项研究；ST138–ST147 状态 "Awaiting extraction"，图例同步说明。
- 主分析（29 项、+4.8 pp）与 GRADE 表不变（10 项新研究尚无提取行）。

## 构建与验证（步骤 6）
- `python3 emit_manuscript_numbers.py` → `python3 build_npj.py`（含 emit_derived/emit_rq，全部守卫通过）→ `python3 build_supplementary.py` → `TZ=UTC latexmk -xelatex supplementary.tex`。
- main.pdf 35 页（A4）、supplementary.pdf 43 页；两日志无错误；PDF 文本抽取核验：四个 RQ 逐字一致、H1–H4 保留、映射/两预算/IRT/成本/阶梯句全部渲染、无未展开宏。
- 标题 14 词、摘要 150 词、Intro/Discussion 无小标题、Methods 含 Statistics and reproducibility（build_npj.py 格式检查通过）。

## 交付物
- 修改后源文件：parts/01–05、build_supplementary.py、emit_manuscript_numbers.py、si_amendments_en.csv、protocol/amendments.csv、protocol/decision-log.md。
- 两个 PDF：paper/npj-Digital-Medicine/main.pdf、paper/npj-Digital-Medicine/supplementary.pdf。
- 本清单。
