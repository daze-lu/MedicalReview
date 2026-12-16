# Round 1 评审报告：方法与声明部分 × PRISMA 2020 / PRISMA-S / SWiM / GRADE

评审日期：2026-12-15。稿件目录 `paper/npj-Digital-Medicine/`（下称"稿件目录"）。项目根目录 `/Volumes/samsung/PycharmProjects/MedicalReview/`（下文相对路径均以此为根；稿件文件写作 `parts/xx.tex:行号`）。

## 0. 评了什么、没评什么、方法

**评了**：`parts/02_introduction.tex`（引言中的事实陈述与研究空白）、`parts/03_methods_a.tex`（方案/注册/修订、纳排标准、信息源、检索策略）、`parts/04_methods_b.tex`（筛选、数据收集、数据项）、`parts/05_methods_c.tex`（偏倚风险、效应量、综合、报告偏倚、GRADE）、`parts/08_other_information.tex`（声明）。

**没评**：结果（06）与讨论（07）的数字与论证；只在判断"方法—结果是否对应"（PRISMA 13a–f、18、22）和 D-016 合规时参照。文献核验未做（本报告未向外部服务发送任何请求）。

**方法**：逐句把方法与声明中关于本综述过程的事实陈述（谁做的、何时、依据哪份文件、阈值、日期、模型名、样本量）与下列来源核对：`protocol/protocol_v1.0.md`、`design/plan.md`、`protocol/amendments.csv`、`protocol/decision-log.md`、`protocol/execution-log.md`、`protocol/registration/osf_registration_draft.md`、`protocol/codebook_v1.0.md`、`protocol/rob_instrument_v1.md`/`v3.md`/`v3_4.md`、`protocol/grade_framework_v1.md`、`screening/reviewer_instructions_v2.md`、`screening/fulltext_instructions_v2.md`、`screening/S3/adjudication_rules_v1.md`、`extraction/schema_v1.6.json`、`extraction/row_grain_ruling_v1.md`、`extraction/extractor_brief.md`、`extraction/reconciliation_brief.md`、`search/search-log.csv`、`search/strategies/*_v3.txt`、`analysis/lib/selection.py`、`analysis/lib/estimators.py`、`gate/G1_summary.md`、`numbers.tex` / `numbers_extra.tex` 及其生成逻辑、`git log`。每条发现给出文件路径加行号。

---

## 1. 发现清单（按严重度排序）

### S1 必须改（事实错误 / 与来源不符 / 过度声明 / 数字口径错误）

| ID | 严重度 | 位置 | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S1-1 | S1 | `04_methods_b.tex:176-178` | 写成"removing it moved **the pilot's median** ΔAcc from +4.8 to +13.0 percentage points"。来源说的是**一项研究内**的 ΔAcc 因层级 5 的取舍从 +4.8 变为 +13.0，不是 pilot 的中位数。口径错误（把单研究差值写成了样本中位数）。 | `extraction/schema_v1.6.json:565`（`tied_baseline_rule`）："A pilot batch had 34 of 100 primary rows resolving at level 5, **and in one study** the level-5 pick moved ΔAcc from +4.8 to +13.0"；`extraction/extractor_brief.md:46`："某研究因此使 ΔAcc 从 +4.8 变成 +13.0"；`revision_log` v1.3："in one study the choice moved ΔAcc by 8 pp"。 | 改为 "in one study the level-5 pick moved ΔAcc from +4.8 to +13.0 pp"；并把 "pilot" 改为 "the first extraction batch"（34/100 来自 batch 01，不是 5 篇预试）。这是手写数字，建议加 `% PROVISIONAL` 或转宏。 |
| S1-2 | S1 | `03_methods_a.tex:60-62`；`03_methods_a.tex:181-182` | "where a peer-reviewed version existed, **the published version was used for extraction**" / "extraction was based on the peer-reviewed version wherever one existed"。写成已完成的事实。来源显示这是 A-012 的**待办**：18 条疑似发表版尚未核实，且发表版数据与预印本不一致者需重新提取。过度声明。 | `protocol/amendments.csv:18`（A-012 after 栏）："数据以发表版为准，**待核实**"；`protocol/execution-log.md:535-540`（E-039）："逐条核实 18 条发表版…发表版与预印本数据不一致的研究需重新提取…会改变主分析的情形：核实后若某预印本已有同行评审版本…须在核实…之后重跑主分析与 GRADE"。 | 改为 "where a peer-reviewed version exists, the published version **is to be** the report of record; verification of 18 candidate published versions **was pending** at the time of writing, and studies whose published data differ from the preprint **will be re-extracted**"。 |
| S1-3 | S1 | `02_introduction.tex:56-61`；`02_introduction.tex:48-50` | 引言断言 "**no systematic review has quantified** how much accuracy multi-agent LLM systems buy on medical examination questions, at what inference cost"。项目内已登记一篇**同题先行系统综述 + meta 分析**（R01173，Research Square 2026，汇总 8 项研究 30 个 MedQA 比较并做成本复现），裁定规则 A-R8 明确要求在条目 2 与 23d 与之正面比较。稿件全文（含 `refs.bib`）未提及。研究空白陈述与项目记录矛盾。 | `screening/S3/prior_reviews.csv:2`；`screening/S3/adjudication_rules_v1.md:46-58`（A-R8）；`screening/S3/S3_final.csv` R01173 行："prior systematic review and meta-analysis of this review's own question…pooling 30 comparisons from 8 primary studies"。在 `parts/` 与 `refs.bib` 中 grep "R01173" 或 "Application Landscape" 均无命中。 | 引言改为"to our knowledge, one preprint systematic review with meta-analysis (R01173) has pooled MedQA comparisons and reproduced cost estimates; it did not …（说明本综述的增量：匹配规则、EG 分层、成本比 R 的多口径、GRADE）"。A-R8 第 3 点的重叠核查也应在讨论 23d 报告。注意 R01173 为预印本，A-012 不影响其作为先行综述被引用。 |
| S1-4 | S1 | `05_methods_c.tex:121-122` | "a bootstrap that resamples studies with replacement (4,000 resamples, **seed fixed in the protocol**)"。种子 20260923 只存在于代码注释，方案与冻结协议均未登记任何 bootstrap 种子。 | `analysis/lib/estimators.py:20`：`SEED = 20260923  # registered in the protocol`；在 `protocol/protocol_v1.0.md`、`design/plan.md`、`protocol/registration/osf_registration_draft.md` 中 grep "20260923"、"seed"、"种子"，只命中 plan.md:114/278/323 与 protocol:95（校准抽样"固定种子"、EG 键、schema 字段），均非 bootstrap 种子；`grep -rln 20260923 protocol/` 只命中 `failures.md`。 | 改为 "(4,000 resamples; seed 20260923, hard-coded in `analysis/lib/estimators.py` and **not** pre-registered — to be recorded in the amendment log)"，或在 S2 修订表补登后改为 "recorded in amendment A-0xx"。代码注释 "registered in the protocol" 也应同步更正。 |
| S1-5 | S1 | `04_methods_b.tex:54-56` | "resolved under adjudication rules **A-R1 to A-R16, written and frozen on 2026-10-02 before the complete disagreement list was seen**"。只有 A-R1–A-R13 是在看到完整分歧清单前写定的；A-R14、A-R15 是"裁定阶段新增的规则（由裁定代理提出）"，A-R16 是"第二轮重套发现的缺口"，三者都在看到分歧之后立规。把 16 条一并说成"先于分歧清单"是过度声明，正是 A-R13 所批评的"标准随数据演进"。 | `screening/S3/adjudication_rules_v1.md:3-4`（"写定时间…在看到完整分歧清单之前"紧接 A-R1–A-R13）；`:181`（"裁定阶段新增的规则（2026-10-02，由裁定代理提出，已核验与已一致的 527 条判定不冲突）"→ A-R14、A-R15）；`:215-217`（A-R16"由第二轮重套发现的缺口"）。 | 改为 "A-R1 to A-R13 were written on 2026-10-02 before the complete disagreement list was seen; A-R14 to A-R16 were added during adjudication (after the list was seen) and, like the earlier rules, were then re-applied to **all** records, not only disputed ones"。 |

### S2 应改（内容缺失 / 前后不一致 / 表述不清 / 缺少必要细节）

| ID | 严重度 | 位置 | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S2-1 | S2 | `03_methods_a.tex:161-162`；`02_introduction.tex:70-71` | EG 键写成 "benchmark × split × sampling method"（三键）。冻结的 codebook 与提取 schema 的 `eg_id` 是**四键**：benchmark × **version（语言、选项数）** × split × sampling_method。plan §2.5 是三键，但 G0 冻结时加了 version。稿件自称依据 codebook。 | `protocol/codebook_v1.0.md:72`："EG 键为 benchmark × 变体（语言、选项数）× split × 抽样方式"；`extraction/schema_v1.6.json` `E_evaluation_set.eg_id.def`："benchmark x version x split x sampling_method"；`design/plan.md:114`（三键，被 codebook 取代）。 | 改为 "benchmark × version (language, option count) × split × sampling method"。 |
| S2-2 | S2 | `03_methods_a.tex:162-164` | "the **three** sampling classes --- full-benchmark evaluation, seeded subsampling, and unstated sampling"。冻结 schema 的 `sampling_method` 有 5 个取值：full、seeded_subsample、**topical_subset、difficulty_subset**、unspecified_subsample（v1.3 新增 topical_subset，v1.6 固定 difficulty_subset）。 | `extraction/schema_v1.6.json` `E_evaluation_set.sampling_method` 及其 note/migration_note；`revision_log` v1.3 "sampling_method gains topical_subset"、v1.6 "sampling_method value fixed to difficulty_subset"。 | 改为 "five sampling classes (full, seeded subsample, topical subset, difficulty subset, unstated)"，并说明 topical/difficulty subset 是非随机子样、不与全量合并（schema note 原话）。 |
| S2-3 | S2 | `03_methods_a.tex:166-167` | 次级层列举 "PubMedQA MCQ, MedBullets, MMLU-Pro health subsets, Chinese medical examinations"，漏 **MedXpertQA (Text)**——G0 冻结决定 4 确认新增到次级组（出现于 ≥3 项研究）。引文检索也追了 MedXpertQA（`\CitMedXpertQA`）。 | `protocol/codebook_v1.0.md:80`、`:154`；`search/search-log.csv` s2_citations 行 notes 含 "MedXpertQA": 57。 | 次级层加 MedXpertQA (Text)。 |
| S2-4 | S2 | `04_methods_b.tex:151-154`；`05_methods_c.tex:101-103` | 成本比 R 的优先序写成三层：美元 → 每题总 token → 每题调用次数。plan §3.6 与 schema 是**四层**：① 美元 → ② 总 token → ③ **调用次数 × 平均上下文长度**（`cost_metric_used = calls_x_context`）→ ④ 仅调用次数（coarse）。两处一致地漏了第 ③ 层。 | `design/plan.md:173`；`extraction/schema_v1.6.json` `H_cost.cost_metric_used.values` 含 `calls_x_context`。当前数据中该取值为 0 行（README：美元 16、token 21、调用 33），但定义应完整。 | 两处都补第 ③ 层，并可加一句 "no comparison in the current corpus fell at level 3"。 |
| S2-5 | S2 | `03_methods_a.tex:56-66` | A-012 的叙述让读者以为它**改变了主分析的构成**（"both the peer-review-only primary result and the preprint-inclusive sensitivity result are reported"）。事实上主分析从第一版代码起就限定同行评审（`base_eligible` 要求 `peer_reviewed`），A-012 只改变 PRISMA 计数（纳入研究数、X11）和 S8 的角色；E-039 明说"口径不变"。另外 IN7 冻结版的"不可由已发表文献替代"判定**从未逐条执行**（AM-09），稿件未披露。 | `protocol/execution-log.md:539`（E-039）："主分析口径本就只收同行评审行（`analysis/lib/selection.py` 的 `base_eligible` 要求 `peer_reviewed`）…不改变主分析的计算"；`analysis/lib/selection.py:111-121`；`protocol/amendments.csv:13`（AM-09）："该判定是逐条做的、**从未做过**"。 | 加一句："The primary analysis had been restricted to peer-reviewed reports since the frozen design (plan §2.2 IN6/IN7 as implemented in the analysis code), so A-012 changes the PRISMA counts and the role of S8, not the primary estimate; the IN7 'irreplaceable evidence' test had never been applied record by record before A-012 replaced it." |
| S2-6 | S2 | `03_methods_a.tex:184-262` | 信息源部分未披露：**DBLP**（protocol §9、A-004 列为来源，"ACL Anthology 经 DBLP 与 OpenAlex 覆盖"）因反机器人验证**从未成功检索**；ACL Anthology 实际只经 OpenAlex/出版方链接取得 10 篇；**Google Scholar 前 200 条**（protocol §9 补充来源）、**后向引文追溯**、**纳入研究的前向引文追溯**均未执行；对 184+87 篇综述的引文追溯只是"queued"。PRISMA-S 要求逐来源报告，包括未检索的来源。 | `protocol/protocol_v1.0.md:70-76`；`protocol/execution-log.md:33`（E-005 "DBLP API 返回反机器人验证页"）、`:54`（E-008 "DBLP：先可用，后被拒"）、`:57`（"Google Scholar：被拦截"）；`search/search-log.csv` 无 dblp 行；`protocol/execution-log.md:308`（ACL 10 篇）；`:256`（184 篇综述只列入清单）。 | 在 Table sources 下加一段 "Sources specified in the protocol but not searched"，列 DBLP（blocked）、Google Scholar (blocked)、SinoMed (no access route)，并说明前向引文检索只对 9 个基准数据集论文执行、后向引文追溯与纳入研究的引文追溯未执行。 |
| S2-7 | S2 | `03_methods_a.tex`、`04_methods_b.tex`、`05_methods_c.tex`（全节） | 方案的四道硬门禁中 **G0（codebook 冻结）与 G1（可行性门禁）**在方法部分完全未报告：何时、结果如何、谁放行。G1 的 P5 = 0.56 被记为"可以定量合并"，而 13d 说"did not perform random-effects meta-analysis"，两者之间的差异没有解释（是条件分支未触发还是选择不做？）。 | `design/plan.md:19`（四道门禁）、`:421-462`（§10.1–10.2）；`gate/G1_summary.md`（P1 0.76 / P2 0.56 / P3 0.72 / P4 0.24 / P5 0.56，"可以定量合并（P5）"）；`protocol/codebook_v1.0.md:106-171`（门禁③ 冻结决定 1–5）；`protocol/decision-log.md:24`（D-016：G1 的 P4 裁定由执行代理作出）。 | 在 2.1 或 2.5 加一小段 "Pre-extraction gates"：G0（25 篇结构编码，codebook 冻结 2026-10-02，`codebook-v1.0`）与 G1（五个可得率及阈值判定，P4 由证据关闭 0.16→0.24），并说明 P5 = 0.56 是 25 篇上的估计、正式提取后方差可得的行不足以满足 §9.5 的合并门槛（需用实际数字核实后写）。 |
| S2-8 | S2 | `05_methods_c.tex:47-49`；`06_results.tex:172-174` | 偏倚风险工具的演变只写 "v1 to v3.4"。未披露：AM-07 新增次级总体分类 `overall_excl_D4`，AM-10 撤回（因与 `overall` 逐字节相同），并据此决定**以逐域分布为主要报告形式**、"low 档为空及其成因照实写进论文"。结果部分也说逐域分布"will be added"。AM-11 记录首批 45 项的**域级一致率仅 64%、D5 仅 24%**——评价者间一致性低，方法与局限均未提。 | `protocol/amendments.csv:11`（AM-07）、`:14`（AM-10）、`:15`（AM-11）；`protocol/rob_instrument_v3.md:3-5`；`protocol/rob_instrument_v2.md:37-46`（"low 这一档会整个空掉…ST054…仅因 D4 落在 some concerns"）。 | 在 2.8 加一句："A secondary overall classification excluding D4 (AM-07) was withdrawn after it proved byte-identical to the primary classification (AM-10); because nearly every study is high on D3 or D4, the overall 'low' category is almost empty, and domain-level distributions are therefore the primary reporting form. Inter-assessor domain agreement in the first 45 studies was 64% (D5 24%), which prompted v3's explicit definition of 'low'." |
| S2-9 | S2 | `05_methods_c.tex:131-135` | 13e 用现在时/被动将来时写预设分析："interaction tests **are performed** only where…"、"H1–H4 **are to be tested**"。草稿状态是未运行；行尾 `% STATUS` 注释不足以让读者知道。 | `05_methods_c.tex:135` 注释；`main.tex` DraftStatusBox："The tests of H1–H4…have not been computed"。 | 改为 "Four subgroups were pre-specified…; interaction tests **were to be** performed only where at least five studies contribute… None of these tests, nor the H1–H4 sign tests, **had been run** at the time of writing." |
| S2-10 | S2 | `08_other_information.tex:59-71` | D-014 要求在条目 26 如实写明的"残留"——COI 记录若出现评审分歧仍由研究者本人（ARB）裁定、裁定独立性未隔离——未写。 | `protocol/decision-log.md:22`（D-014 依据栏）："**残留**：按所选方案，这两条若出现评审分歧仍由 ARB 本人裁定，裁定独立性未隔离 —— 此点须在条目 26 中如实写明"。R01364 两人一致纳入、R02860 两人一致 X1（`screening/S3/S3_final.csv`），实际未发生分歧，但安排本身须披露。另：偏倚风险校准集 5 篇之一是研究者本人的 R01364（`protocol/rob_calibration_set.csv:2`），未提。 | 加一句："Had either record been disputed, arbitration would have rested with the researcher, who is an author of R01364; this independence gap is disclosed rather than resolved (no disagreement arose). R01364 was also one of the five risk-of-bias calibration papers." |
| S2-11 | S2 | `03_methods_a.tex:45-51` | D-016 代行职能的列举（"pass decisions of the calibration stages, the written adjudication rules, and the settlement of reviewer disagreements"）漏了**门禁②（sentinel 召回通过，D-013）**，而 2.4 节（`:297-304`）把门禁②通过写成既成事实，只以行尾 DATA-TODO 提"待 ARB 签署"。 | `protocol/decision-log.md:24`（D-016 列举的第一项即"门禁② 判定（D-013）"）；`:21`（D-013 决定人"执行代理判定…待 ARB 确认"）。 | 在 `:46-50` 列举中加 "the sentinel-recall gate decision (D-013)"，并在 `:300` 写明 "the gate was passed by the execution agent on 1 October; ARB sign-off was pending"。 |
| S2-12 | S2 | `03_methods_a.tex:129`（X10）；`04_methods_b.tex:31` | X10 条目写 "Not used in this review"，但 E-042 把 113 条称为 "X10 候选"，且 A-012 落地后**预印本的 not-retrieved 将直接记 X11、不计入 not retrieved**（补筛 50 条、主池约 8 条）。方法部分应预告这一计数转移，否则 S1 落地后流程图两栏的变化无法解释。 | `protocol/execution-log.md:559`（E-042 "113 条 X10 候选"）、`:538`（E-039 "均直接记 X11，不计入 'reports not retrieved'"）；`design/plan.md:293`（X10 定义"全文不可获取"）。 | X10 条目改为："Full text unobtainable… Authors were not queried; such reports are reported as 'not retrieved' (PRISMA 2020 flow), not as exclusions. Under A-012, preprint-only reports without full text are coded X11 instead and leave the not-retrieved count." |
| S2-13 | S2 | `04_methods_b.tex:107-112` | 文本准备写成从一开始就用 `-layout`。实际**前四批提取者用的是无 `-layout` 的文本**（表格被压成列优先，靠反推列序），2026-10-02 才对 136 篇重抽为 `text_layout/`（成功 131）。这是影响提取可靠性的过程事实。 | `protocol/failures.md:56`（2026-10-02 P8 "提取材料（表格列序错位…）"："前四批提取者反复报告要靠…反推列序才敢用数…对 136 篇纳入 report 重抽为 `extraction/text_layout/`（成功 131）"）；`extraction/extractor_brief.md:74`。 | 加一句："Batches 01–04 of extraction had used plain `pdftotext` output, in which table columns were linearised; the layout-preserving conversion was introduced on 2026-10-02 and all reports were re-converted (131/136; 7 PMC XML reports had no PDF), and the affected batches were re-checked against it." |
| S2-14 | S2 | `03_methods_a.tex:23-29`；`03_methods_a.tex:36-38` | 冻结与注册叙述只披露了 pilot **search**（"a pilot search that preceded the protocol"），没说 pilot 阶段已做过**294 行结局数据提取与 93 行主分析**（即冻结时团队已见过结局数据）。冻结协议自己写明"本版全部修订均如实标为 Y"。08 说了 "pilot searching and extraction"，03 没有。 | `protocol/execution-log.md:12`（E-001 "extraction/data.csv 294 行…论文草稿主分析 93 行 / 13 项研究"）、`:14`（D-006）；`protocol/protocol_v1.0.md:25`："试点阶段（D-006）已见过部分结局数据，因此本版全部修订均如实标为 `Y`"；`protocol/codebook_v1.0.md:5`。 | `:24-25` 改为 "a pilot phase (searches, saturation loops and a 294-row extraction on 20–23 September 2026) preceded the protocol; its outcome data had been seen by the team before the freeze, so the protocol, codebook and extraction schema are all flagged `seen_any_result_data = Y`"。 |
| S2-15 | S2 | `05_methods_c.tex:49-52` | "Assessment was calibrated on 3--5 papers"：实际校准集为 **5 篇**，且其中含研究者本人论文（见 S2-10）。写成区间显得未定。 | `protocol/rob_calibration_set.csv`（5 行：ST022/R01364、ST071、ST084、ST054、ST035）。 | 改为 "calibrated on five papers"。 |
| S2-16 | S2 | `04_methods_b.tex:114-116` | "exceeded the plan's 10% recalibration threshold (design/plan.md **§9.4**)"：10% 阈值在 plan **§7.3**，§9.4 是敏感性分析。项目内 `reconciliation_brief.md`、`row_grain_ruling_v1.md` 也写错为 §9.4，稿件照搬。 | `design/plan.md:334`（§7.3 "差异率 >10% 触发重新校准"）；`design/plan.md:382-396`（§9.4 为敏感性分析）。 | 改引 §7.3；并建议同步更正两份项目内文件（本研究者决定）。 |
| S2-17 | S2 | `03_methods_a.tex:190-191`；`03_methods_a.tex:252-254` | "a **re-run** of OpenAlex on 1 October" / "Records first retrieved in the OpenAlex **re-run**"。OpenAlex v3 在 9 月 25 日因免费额度耗尽**根本未执行**，10 月 1 日是首次执行，不是重跑；"first retrieved" 与 "re-run" 自相矛盾。 | `protocol/execution-log.md:148`（E-018 表 OpenAlex "未取回"）、`:156`（"OpenAlex 受阻…每日免费额度已用完"）、`:323`（E-027 "OpenAlex 每日额度已恢复…并集 5,568"）；`search/search-log.csv` 无 2026-09-25 的 openalex v3 行。 | 改为 "OpenAlex could not be executed on 25 September (API quota exhausted) and was run once, on 1 October 2026; its records entered the supplementary screening round"。 |
| S2-18 | S2 | `04_methods_b.tex:97-99` | "two AI extraction agents (E-A, E-B) working independently of each other **and of the screening reviewers**"。项目内没有任何记录说明提取/偏倚评价代理与筛选代理是否为不同模型或不同实例；"independent of the screening reviewers" 无法核实。 | 在 `protocol/execution-log.md`、`protocol/decision-log.md` 中 grep "qwen" 或 "模型"，无关于评审/提取模型名的记录；README "第 1–16 批的评审模型名称项目内无记录"。 | 改为 "in separate agent instances from the screening reviewers (model identity not recorded; see Declarations)"，或在核实后写明。 |
| S2-19 | S2 | `05_methods_c.tex:115-118` | "We did not perform random-effects meta-analysis: most rows are paired point values without computable within-study variance"——理由是断言，无数字支持；且与 G1 暂定"P5 = 0.56，可以定量合并"的结论相对（见 S2-7）。应给出主分析行中 `sd_or_ci`/`per_item_available` 可得的实际比例。 | `gate/G1_summary.md` §1、§4；`analysis/outputs/analysis_provisional.json`（未查到方差可得比例的宏）。 | 用实际比例替换 "most rows"（加 `% DATA-TODO` 宏），并说明 §9.5 条件分支（≥5 行、≥3 研究、方差可得）未触发。 |
| S2-20 | S2 | `08_other_information.tex:75-83` | 数据可用性声明 "environment pinned in the manifest"：项目内的 manifest（`numbers_manifest.json`、`numbers_extra_manifest.json`）是数字溯源，不是环境锁定；未见 requirements/lock 文件。 | 稿件目录仅有两个 numbers manifest；`ls analysis/`、项目根目录未见 `requirements*.txt`/`environment*.yml`（本次 `ls` 输出）。 | 要么补环境文件并在声明中指名，要么改为 "environment to be pinned"。 |
| S2-21 | S2 | `05_methods_c.tex:92-95`；`05_methods_c.tex:137-149` | 13a 把主分析的归因门标注为 "**(D6)**"，但实际门是**行级** `attribution_flag`（`clean_attribution`：微调/检索/工具/污染等 flag，`budget-mismatch` 不否决），不是偏倚评价的 D6 域。同时，plan/protocol 写 "D6 → S4"，而 S4 实际是"排除使用 RAG/工具的行"，**没有任何敏感性分析对应 D6 = high**（`build_specs` 只取 D1、D5）。D6 是关键域，其行级后果在方案中承诺却未落实，稿件未披露。 | `analysis/lib/dataset.py:155-170`（`clean_attribution` 定义）；`analysis/lib/selection.py:185`（`d1, d5 = rob_high("D1"), rob_high("D5")`）、`:197-201`（S4 = RAG/工具）；`design/plan.md:359`、`protocol/protocol_v1.0.md:116`（"D6 → S4"）。 | 13a 改为 "(row-level attribution flags, distinct from the D6 risk-of-bias rating)"；并在 13f 或局限中说明："The protocol mapped D6 to sensitivity analysis S4, but S4 as implemented removes rows using RAG or tools; rows within a D6-high scope are not excluded by any spec. Whether to add such a spec is an open decision to be recorded before submission." |

### S3 建议（措辞 / 结构 / 简洁性）

| ID | 严重度 | 位置 | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S3-1 | S3 | `05_methods_c.tex:15-16` | "a custom six-domain instrument, **pre-registered** with the protocol"。回顾性注册背景下，"pre-registered" 只能指"在冻结协议中预先规定"，不是注册库意义上的预注册。 | `protocol/protocol_v1.0.md:5`、`:16`（回顾性注册）。 | 改为 "specified in the frozen protocol (v1.0, 25 September 2026)"。 |
| S3-2 | S3 | `05_methods_c.tex:151-153` | "if the **pooled** ΔAcc moved by at least MID"：代码比较的是**研究级中位数**之差，不是任何"pooled"量；plan 原文"汇总 ΔAcc"也模糊。 | `analysis/lib/estimators.py:89`：`shift = sens["study_median"] - main["study_median"]`。 | 改为 "if the median of study-level medians moved by at least MID"。 |
| S3-3 | S3 | `05_methods_c.tex:138-139` | "each a pure predicate over rows evaluated once"：S5（每研究一行）与 S6（基线替换）是**变换**不是谓词。 | `analysis/lib/selection.py:202-203`、`:212-245`（`one_per_study`、`highest_baseline` 返回新行集）。 | 改为 "each either a predicate over rows (S1–S4, S7–S9) or a deterministic re-selection applied once (S5, S6)"。 |
| S3-4 | S3 | `05_methods_c.tex:119-125` | 把"中位数 + 聚类 bootstrap 95% CI"称为 "structured synthesis following SWiM"。SWiM 针对无定量合并的综合；带 CI 的汇总已超出其范围，plan §9.5 要求任何定量合并标 `exploratory`。 | `design/plan.md:398-404`。 | 加半句 "This is a descriptive summary with cluster-robust intervals, not a pooled effect estimate; no `synthesis_tier = main` was reached." |
| S3-5 | S3 | `03_methods_a.tex:275`、`:291` | "an independent AI agent" / "**a different** independent AI agent"：是否为不同实例/模型，项目内无记录。 | `protocol/execution-log.md:98-99`、`:180-181` 只说"独立 AI 评议人"。 | 保留 "independent"，删 "different" 或核实后保留。 |
| S3-6 | S3 | `03_methods_a.tex:293-295` | "improved from 48/51 to 51/51" 漏了来源的限定 "不含 OpenAlex"。 | `protocol/execution-log.md:185`。 | 加 "(excluding OpenAlex, which had not yet been run)"。 |
| S3-7 | S3 | `04_methods_b.tex:11` | 行尾 `% CITATION-TODO: Page MJ et al. PRISMA 2020…not present in refs.bib` 已过时：`page2021prisma` 在 refs.bib，且 03 已引用。 | `refs.bib` 键列表（本次 grep）。 | 删除该 TODO；若 2.5 想引 PRISMA，直接 `\cite{page2021prisma}`。 |
| S3-8 | S3 | `02_introduction.tex:51-55`；`03_methods_a.tex:247-250` | 注释说 "+87" 来源不明。来源是补筛 S2 的 87 条 `review_for_citation_chasing`。 | `protocol/execution-log.md:453`（E-031）；`\ReviewsFlaggedBacklog` 溯源。 | 更新注释，删 "could not be located"。 |
| S3-9 | S3 | `03_methods_a.tex:205-207` | "**All** searches were restricted to records dated 1 January 2022 or later"：Cochrane 检索式本身无日期限制（计划导出后本地过滤，但未导出）。 | `search/search-log.csv` cochrane 行 `date_filter = none in query`。 | 改为 "All exported searches…"，或对 Cochrane 单独说明。 |
| S3-10 | S3 | `03_methods_a.tex:23-29` vs `:256-260` | 前者说 "before the **formal** searches…were executed"，后者说这些运行 "were logged as **development** runs…deemed formal pending confirmation"。同一组运行两种称呼。 | `search/search-log.csv` 所有主轮 `run_type = dev`。 | 统一为 "the search runs reported here (logged as development runs and designated the formal runs under D-011)"。 |
| S3-11 | S3 | `03_methods_a.tex:329-334` | "near-duplicate clusters were reviewed manually"：plan §6.4/protocol §11a 要求人工抽查 ≥5%，E-011 记"46 对近似重复待人工核查"，是否完成及数量无记录。 | `design/plan.md:303`；`protocol/execution-log.md:71`。 | 补数量（"46 near-duplicate pairs were checked"）或标 DATA-TODO。 |
| S3-12 | S3 | `03_methods_a.tex:297-299` | "confirmed item by item by the **adjudication board**"：ARB 是单人（研究者本人），没有"board"。 | `protocol/protocol_v1.0.md:22`；`protocol/decision-log.md:16`（D-008 用户确认）。 | 改为 "confirmed item by item by the investigator (D-008)"。 |
| S3-13 | S3 | `04_methods_b.tex:184-189` | 规模带写 "parameter count ≤4B, 4–10B, 10–35B, 35–90B, >90B open-weight, and closed or undisclosed"：S5 是 **>90B 开源**，S6 闭源；相邻带边界（4B、10B、35B、90B）归属未写。 | `design/plan.md:135`；`protocol/codebook_v1.0.md:68`。 | 按 codebook 原文写 "S1 ≤4B; S2 >4–10B; S3 >10–35B; S4 >35–90B; S5 >90B open-weight; S6 closed or undisclosed"。 |
| S3-14 | S3 | `04_methods_b.tex:171-174` | 基线层级第 3 级写 "parity of prompting and shot settings"，未提 D-021 的限定（prompt 策略与 shot 数**两项都可确立**才算可判，否则落到第 4 级）。这是实际分析中用的规则。 | `protocol/decision-log.md:29`（D-021）。 | 加脚注或半句。 |
| S3-15 | S3 | `05_methods_c.tex:27-29` | D3 核心问题写 "is the exact checkpoint **and API call date** identifiable"。v2 起工具已放宽：标识符能钉住权重（带日期快照、HF revision、或别名 + 服务时间窗）且环境可复现即可判 low，**调用日期不是必要条件**（校准 5 篇无一报告调用日期）。稿件按 plan §8 原文写，与实际用的 v2+ 工具不一致。 | `protocol/rob_instrument_v2.md:50-60`；`protocol/rob_instrument_v3.md:34-35`。 | 改为 "is the exact checkpoint identifiable such that the weights are pinned (dated snapshot, revision, or alias with service window), and is the environment reproducible? A family name alone is high." |
| S3-16 | S3 | `04_methods_b.tex:170-171` | "**Exactly one** row … is flagged primary" 与同段 `:178-180` 的平局规则（多行 primary）在同一段内自相矛盾。 | `extraction/schema_v1.6.json:565`（tied_baseline_rule）。 | 改为 "Exactly one row, or one tie set, per … is flagged primary"。 |
| S3-17 | S3 | `04_methods_b.tex:159` | "Three derived ratios follow the frozen codebook (design/plan.md **§2.1**)"：RRB/CEI/ICAR 定义在 plan **§1.2**；§2.1 是 PICO 改编表；且 `protocol/codebook_v1.0.md` 不定义这三个量。 | `design/plan.md:29-37`、`:69-77`；在 `protocol/codebook_v1.0.md` 中 grep "RRB"、"CEI"、"ICAR" 均无命中。 | 改为 "follow the frozen design (plan §1.2)"。 |
| S3-18 | S3 | `03_methods_a.tex:326-329` | 声称按 PRISMA-S 逐来源报告，但未给各库**覆盖年限**（PRISMA-S 条目 4）与**检索模式**（条目 12，部分库有：advanced/professional search）。 | PRISMA-S 2019/2021 清单条目 4、12；Table sources 无 coverage years 列。 | Table 加 "Coverage" 列（各库全年限或起始年）。 |

---

## 2. 已核对且无误的要点

以下逐项回到来源核过，稿件陈述与来源一致（列出以便主编知道已查过）：

**纳排标准（03 Table IN1–IN7、X1–X11）**
- IN1–IN6 与 `protocol_v1.0.md` §8、`design/plan.md` §2.2、`fulltext_instructions_v2.md` 逐条一致；IN1 的"内部消融也算"保留。
- IN7 "as frozen" 与冻结版一致（`protocol_v1.0.md:57`、`plan.md:89`）；"as revised by A-012" 与 `amendments.csv:18` 一致。
- X1–X10 逐条与 `plan.md` §6.3、`fulltext_instructions_v2.md:56-67` 一致；X11 与 A-012 一致（日期 13 December 2026）。X10 "not used / reported as not retrieved" 与 `flow_counts.py` 的 `\FlowNotRetrieved` 处理方式一致（但见 S2-12）。
- MAS 操作化判据（"whether a second LLM agent performs content-level evaluation, critique, adjudication or aggregation…not whether the agents 'debate'"）与 C-2 原文一致；"fixed pipelines…qualify"、"judge-, reviewer- and selector-type configurations qualify" 与 C-2 一致。
- 六种不算 MAS 的情形 (i)–(vi) 与 codebook 决定 3 的 C-7–C-11 一一对应：(i) C-7/pipeline_no_adjudication；(ii) C-11；(iii) C-8 + A-R1；(iv) C-7/single_llm_role_play；(v) C-10；(vi) C-9 + A-R15。不多不少。
- C-3（自建量表 include + `INHOUSE:`、由 `eg_tier` 决定是否进主分析）与 C-4（仅有摘要的 report）转述准确；A-R16（无外部效度证据的自建量表 → evidence-map）在 03:168 的 "evidence-map (in-house scales and other benchmarks without cross-study validity evidence…)" 中体现。
- EG 四层 primary / secondary / evidence-map / background 与 `schema_v1.6.json` `eg_tier` 枚举一致；"Only primary-tier EGs contribute to the primary quantitative synthesis" 与 `selection.py:114` 一致。
- 分析单位与 study/report 归并（标题相似 + 作者重叠 + 系统名一致；每份 report 单独筛选）与 `plan.md` §2.4、`fulltext_instructions_v2.md:72` 一致。

**注册与时间线**
- 冻结日期 2026-09-25、tag `protocol-v1.0`、commit `ce6139e`、SHA-256 `5176d76b…6675`：与 `execution-log.md:28`（E-004）一致；08 的完整哈希与之一致。
- 第一次日志检索 02:51:12 -0700 晚于 tag commit 02:46:35 -0700：注释 `% VERIFIED` 的说法与 `search/search-log.csv` 第一行（`pubmed_dev_20260925T025112`）一致。
- 回顾性注册（A-002）、PROSPERO 不适用的理由、OSF 模板名（Generalized Systematic Review Registration）：与 `protocol_v1.0.md:16`、`osf_registration_draft.md` 一致。
- A-012 日期 2026-12-13、"after outcome data had been seen" 的披露：与 `amendments.csv:18`（`seen_any_result_data = Y`）、D-040 一致。
- D-016 披露：03:42-54、04:13-20、04:85-88、05:51-55、08:47-50、08:96-99 六处均未表述为"研究者本人逐条裁定"，符合 D-016。（07:92-93 "with the researcher arbitrating" 不在本报告范围，但同样违反 D-016，见 §5。）

**信息源与检索**
- 主轮 8 个来源、日期、命中数（`\SrcPubMed` 1131、`\SrcEuropePmc` 1113、`\SrcArxiv` 1019、`\SrcSemanticScholar` 3182、`\SrcOpenAlex` 5568、`\SrcIeee` 501、`\SrcAcm` 558、`\SrcCnki` 492）与 `search/search-log.csv` 的 v3 行逐一相符；补检 Embase 1574 / Scopus 2734→2722 / WoS 1676 / Cochrane 56 无导出，与 E-029 一致。
- A-004（未检索 Embase/Scopus/WoS/SinoMed）、A-011（补检）转述准确。
- 引文检索 9 个基准数据集论文、658 条、各基准计数：与 search-log `s2_citations` 行 notes 一致。
- PubMed v3 节选 verbatim（`:311-324`）与 `search/strategies/pubmed_v3.txt` 的 #1/#2/#3/QUERY 行一致；主行 + 补充行 A_core∧C_core 与 A-006 一致。
- PRESS 第一轮四个阻断项（B1 OpenAlex 截词、B2 B 分面结构性漏检、B3 arXiv/ACM 拆分、B4 IEEE 配置/年份上限）、R1–R11 采纳、R12 不采用（100 条抽样 0 条合格）：与 E-016、D-010 一致。
- v3 修改清单（补充行、显式词形、题名或摘要、年份上限 2027、S2 不用 year 参数、只增同义词）：与 A-006、E-018 一致。
- sentinel 门禁 12/12、无 strategy-level miss、两处单源漏检属元数据缺词：与 D-013、E-027 一致。
- 去重脚本（并查集；DOI、PMID、arXiv 号、规范化题名 ±1 年）：与 E-011、`dedup.py` 一致。

**筛选过程（04 2.5）**
- 校准集 60/60/12、κ 0.81/0.90/1.00：与 E-021、E-022、D-015 及 `numbers_extra.tex` 一致；"S3 fewer than planned"（plan 要求 ≥50+10）如实。
- C-2/C-3/C-4 在全量筛选前写定（A-009）：与 `amendments.csv:9` 一致。
- 主臂 κ（S1 0.88、S2 0.92、S2b 0.95、S3 0.90，n=658）、补筛 κ（0.85/0.92/1.00）：与 E-023/E-024/E-026/E-030/E-031/E-042 及宏一致。
- 分批 κ 0.47–1.00、最低在更换模型后的第一批（b17）：与 E-042 一致。
- 24 条决定分歧 + 43 条理由码冲突待仲裁：与 `S3_agreement.json`、宏一致。
- ARB 抽查样本 171/235/20/102/148，判定数均为 0：与 `arb_spotcheck_*.csv` 及 `\Spot*Judged` 宏一致。
- "maybe-advances"、"no automated tool made eligibility decisions"：与 `reviewer_instructions_v2.md` §2、`plan.md` §6.4 一致。
- 独立性审计引用 E-031（补筛 S2）：与 `execution-log.md:449` 一致。

**数据收集与数据项（04 2.6–2.7）**
- 提取者各 136/136、合计 7,299 行、schema 1.6-FINAL：与 `numbers.tex`、`schema_v1.6.json` 一致。
- 12 篇文本审计、数值 token 数相同：与 `failures.md:56`、`extractor_brief.md:74` 一致（但见 S2-13）。
- 45.9% 行集分歧、基线配对 97%：与 `reconciliation_brief.md` 一致。
- D-017 两条规则：与 `row_grain_ruling_v1.md`、`decision-log.md:25` 一致。
- AM-08 重编码：145 行 +1.42 vs 344 行 +3.48：与 `amendments.csv:12` 一致。
- 21 天作者询问窗口未使用：与 `plan.md:337` 一致。
- `\Reconciled` 56 / `\StudiesTotal` 134 / `\PrimaryStudies` 28：与 `numbers.tex` 一致。
- R 定义、`cost_source` 四值、派生量 RRB/CEI/ICAR 公式、`outcome_polarity`：与 `plan.md` §1.2、§3.6、schema 一致。（注意 README 已记 `estimators.py:108` 的 RRB 实现为 `R`，稿件未报 RRB 数值，无影响。）
- 基线层级 1–4 + 平局规则、禁止按准确率选基线、`acc_strongest_single_agent` 供 S6：与 `plan.md:335`、schema `tied_baseline_rule` 一致。
- 15 个机制 flag + 2 个对照标记：与 codebook 冻结清单（决定 1）逐项一致（codebook 自称 "13 个" 与其列出的 15 个不符，是 codebook 内部笔误；稿件按实际列表写 15，正确）。
- 规模带 S1–S6、代理档 A0–A5、预算档 B1–B4、14 值基线词表、难度证据级 L1–L4、pub_status、funding/coi：与 codebook §3–§4、schema 一致。

**偏倚风险（05 2.8）**
- 六域 D1–D6 的核心问题与 high 锚点、关键域 D1/D5/D6、总体规则（不加总）：与 `plan.md` §8、`protocol_v1.0.md` §14 一致。
- D1 路由"按结局选取（臂、题、超参）"：与 D-024/D-028/D-029/D-033 一致。
- D4 "只重复 MAS 臂不得判 low"：与 D-034 一致。
- scope 记录与行级剔除：与 v3 §10、D-023、`selection.py` `rob_high`/`in_scope` 一致。
- 校准 3–5 篇 → 双人独立 → 回原文 → 规则裁定：与 `plan.md:357` 一致（实际 5 篇，见 S2-15）。
- COI 处理（自有研究 D1/D5/D6 从严 + S7；纳入研究作者 COI 分开、不进 S7）：与 D-014、D-022 一致。
- 补检新增研究的 RoB 未完成：与 `\RoBRated` 134 = `\StudiesTotal` 一致（补筛纳入的 15 条未评价）。

**效应量与综合（05 2.9–2.10）**
- MID 2.0 pp、三分类、"no important difference" 不写 "equivalence"：与 `plan.md:41` 一致。
- 13a 的准入门（resolvable cluster、primary tier、peer-reviewed、可算 ΔAcc、Type A、core3/strict）+ 三项附加条件（D6 归因、基线非按结局选、RAG 同权限）：与 `selection.py` `base_eligible` + `primary_spec` 逐条一致。
- 13b：无方差不算 SE、R 按指标分开汇总、延迟不并入 R：与 `plan.md` §3.6、README 一致。
- 13d：不做随机效应合并、研究为推断单位、聚类 bootstrap 4,000 次、禁止 vote counting：与 `estimators.py`（`ITERATIONS = 4000`、按 study 重抽样）、`plan.md` §9.5 一致。
- 13e：四个亚组、k≥5 才做交互检验、H1–H4 符号检验 + Holm：与 `plan.md` §1.4、§9.4 一致。
- 13f：九项敏感性分析 S1–S9 的定义：与 `plan.md` §9.4（S1–S6）、A-007（S7）、AM-09（S8）、AM-12（S9）及 `selection.py` `build_specs` 一致；"结论改变"三判据与 `plan.md:394`、`estimators.py:85-99` 一致。
- S6 "computed exactly once and never reused"：与 `selection.py:228-237` docstring 一致。

**报告偏倚与 GRADE（05 2.11–2.12）**
- 漏斗图/Egger 的门槛（≥10 研究 且 ≥70% 行有方差）：与 `protocol_v1.0.md` §16、`plan.md` §9.7 一致。
- 52/298 = 17.4%：与 `grade_framework_v1.md:68`、`codebook_v1.0.md:156`（决定 4）一致；但 `benchmark_mention_vs_use.py` 输出文件不存在（README 已记，稿件 05:167-169 已标 DATA-TODO）。
- GRADE 起点 Moderate、五维度阈值（50/75%；25%/40% + 3×MID；固定 −1；CI 含 0 / 4×MID / k<10；10% / MID 差 / 25%）、成本 derived >50% 额外 −1、不设升级、派生量不高于输入：与 `grade_framework_v1.md` 逐条一致。
- 实际评级（Very Low，−5）：与 `analysis/outputs/grade_reconciled.json` 一致；分母 249（未折叠）与 n=195（折叠）的差别 README 已记，06 已分别说明。

**声明（08）**
- 修订表 17 条（11 A + 6 AM）：与 `amendments.csv`（17 行数据）及宏一致。
- COI：2 条自有记录、R01364 第一作者为研究者、R02860 两人一致 X1、R01364 进主分析（1/28）、S7 排除 1 项：与 `coi_records.csv`、`S3_final.csv`、`\SensSevenK` 一致。
- 纳入研究作者 COI 10 项：与 `included_study_coi.csv`（10 个 study_id）一致。
- 引用键全部存在于 `refs.bib`（page2021prisma、page2021prismaee、rethlefsen2021prismas、campbell2020swim、shamseer2015prismap、mcgowan2016press、sterne2019rob2、sterne2016robinsi、guyatt2008grade）。
- 伦理不适用、全文不再分发的理由：与 `execution-log.md:364-366` 的版权处理一致。

---

## 3. 未能核实的事项

| # | 事项 | 查了哪里 | 说明 |
|---|---|---|---|
| U-1 | 第 17–20 批评审模型 "Qwen4-35B-A3B" | `grep -rn -i qwen protocol/execution-log.md protocol/decision-log.md protocol/amendments.csv protocol/failures.md screening/S3/S3_agreement.json screening/S3/batches/*`：无命中；`git show 50852d2` 提交信息无模型名。唯一来源是稿件侧的 `paper/outline_v1.md:77` 与稿件目录 `README.md:76`。 | 该事实在过程记录中**没有来源**。稿件 03:68-73、04:71-76、08:42-46 把它写成既定事实。建议先在 `amendments.csv` 登记（含模型名、批次数、是否一位或两位评审都更换），稿件再引用修订号。 |
| U-2 | 第 1–16 批评审模型、提取/偏倚评价代理模型 | 同上；README 已记"项目内无记录"。 | 稿件 04:20、08:94-96 已标 DATA-TODO，如实。 |
| U-3 | PRESS 两轮是否为"不同"的 AI 代理 | E-009/E-016/E-020 只说"独立 AI 评议人"。 | 见 S3-5。 |
| U-4 | 去重后 ≥5% 人工核查是否执行、数量 | E-011 "46 对近似重复待人工核查"；无后续记录。 | 见 S3-11。 |
| U-5 | GRADE 阈值是否在看到 52/298 之前写定 | `grade_framework_v1.md:8` 自称"先于 grade.py 首次运行"，但同一文件 `:68` 已引用 17.4%；文件 mtime Oct 2 12:09 早于 grade.py（17:42）。 | 阈值（≥10%）与实测值（17.4%）的先后无法从文件时间戳判断。 |
| U-6 | "independent of the screening reviewers"（提取者 vs 筛选者） | 无记录。 | 见 S2-18。 |
| U-7 | `benchmark_mention_vs_use.py` 的当前输出 | `analysis/outputs/` 无 `benchmark_mention_vs_use.json`；README 已记。 | 52/298 有 codebook 决定 4 作来源，但脚本未重跑。 |
| U-8 | 环境锁定文件 | 项目根目录与 `analysis/` 未见 requirements/lock 文件。 | 见 S2-20。 |
| U-9 | `pdftotext` 版本、Python 版本 | 无记录。 | 可复现性缺口，见 §4。 |
| U-10 | OpenAlex v3 未筛条数：D-038 说 2,128，E-030 补筛池取 232 + 1,499 = 1,731 | `execution-log.md:433` vs `:437`。 | 两个数字不一致，稿件未引用具体数，不影响；建议执行日志澄清。 |

---

## 4. 可复现性（任务第 3 项）

一个未参加项目的人按方法部分能否复现各步？逐步列出**缺少的信息**，以及项目里**是否其实存在**（存在则给位置，供补入）。

### 4.1 检索

| 需要 | 稿件是否给了 | 项目内位置 | 备注 |
|---|---|---|---|
| 各库完整检索式 | 节选 + "Supplementary S1" | `search/strategies/{pubmed,europepmc,arxiv,s2,openalex,ieee,acm,cnki}_v3.txt`（8 个）；补检 `search/supplement/unlv_2026-10-17/strategies/*_candidate_v3.txt` | S1 尚未汇编。 |
| 每次运行的日期、命中、导出数、SHA-256 | Table sources 给日期与命中 | `search/search-log.csv`（含 `strategy_sha256`、`raw_file`） | 可直接作 S1 附表。 |
| API 端点与参数 | 部分（Table "Platform / interface"） | `search/formal/runners.py`、`build_strategies.py`、`common.py` | |
| 日期过滤的精确形式 | "on or after 1 Jan 2022" | search-log `date_filter` 列（PubMed `[dp]`、Embase `[2022-2027]/py`、WoS `PY=(2022-2027)`、IEEE `2022_2027_Year`、ACM `AfterYear=2022..BeforeYear=2027`） | 上限 2027 的写法各库不同，应进 S1。 |
| 引文检索的 9 个种子论文的标识 | 只给基准名 | `search/formal/citation_search.py`、`search/raw/s2_citations/` | |

### 4.2 去重

| 需要 | 稿件 | 项目内位置 |
|---|---|---|
| 键与窗口 | 给了（DOI、PMID、arXiv 号、规范化题名 ±1 年） | `search/formal/dedup.py`；E-011 |
| 题名规范化规则 | 未给 | `dedup.py`（需读代码） |
| 近似重复对的人工核查记录 | "reviewed manually" | E-011 说 46 对待查；结果未见 |
| 补检与主池的去重、与已筛池的题名相似度阈值 | 未给 | `protocol/decision-log.md:48`（D-039：≥0.92 的 50 对逐对核对，42 条沿用判定）；`screening/backlog_2026-12-06/near_matches_decisions.csv` |
| JMIR 预印本—正式 DOI 漏去重的 4 对 | 未提 | E-033 |

### 4.3 筛选

| 需要 | 稿件 | 项目内位置 |
|---|---|---|
| 评审说明 v1/v2、全文说明 v2 | 引用 | `screening/reviewer_instructions_v1.md`、`reviewer_instructions_v2.md`、`fulltext_instructions_v2.md`、`screening/S3/reviewer_brief.md` |
| 评审模型名与版本 | **缺**（1–16 批无记录；17–20 批仅 outline/README） | 无（U-1、U-2） |
| 每批评审代理数、并发 | 未给（不必要） | E-021/E-023/E-024/E-030/E-031/E-036/E-042 |
| 批次划分种子 | 未给 | S1/S2 校准与分批 20260925（E-019）；S3 批次 20261213（E-042）；补筛 S3 批次 20261211（E-036/E-038） |
| 校准集抽样规则 | "random sample" | E-019：种子 20260925 抽 50 + 种子 20260926 各选 1 条 ×10 类难判情形 |
| S2b 摘要补取方法 | 一句 | E-025（逐来源途径表、题名匹配 ≥0.85、摘要 ≥80 字符） |
| κ 的计算方法 | 未给（Cohen's κ，三值还是二值） | `screening/tools/screen_tools.py` 的 `cohen_kappa`；宏注释说 "on the advance decision"（二值：放行/排除） |
| 排除码冲突的统一规则 | 给了（A-R5） | `adjudication_rules_v1.md` |
| ARB 抽查样本种子 | 给了（20260925） | E-023/E-024/E-026/E-030/E-031 |
| 全文获取途径与失败分类 | 未给 | `screening/S3/fulltext_index.csv`、`retrieval_log.csv`、`not_retrieved.csv`；E-026–E-028、E-032–E-035、E-040–E-041 |
| digest（评审所见摘录）的生成规则 | 未给 | `screening/tools/s3_prep.py`；E-036 "同一摘录规则" |

### 4.4 提取与核对

| 需要 | 稿件 | 项目内位置 |
|---|---|---|
| schema 全文 | 引用 | `extraction/schema_v1.6.json` |
| codebook | 引用 | `protocol/codebook_v1.0.md`、`codebook_changelog.csv` |
| 提取者作业说明 | 未引 | `extraction/extractor_brief.md` |
| 核对者作业说明 | 未引 | `extraction/reconciliation_brief.md` |
| 行粒度裁定 | 引用 | `extraction/row_grain_ruling_v1.md` |
| D-018（tied 可出现在非 primary 行）、D-020（平局规则适用非主桶）、D-021（层级 3 的两项条件）、D-026（引用基线不具 primary 资格） | 未提 | `protocol/decision-log.md:26-34` |
| 提取/核对代理模型 | **缺** | 无 |
| 文本转换工具版本 | `pdftotext -layout` | 版本无记录 |
| `text` vs `text_layout` 的切换时点 | 未提 | `failures.md:56`（S2-13） |
| 严格匹配（strict）的操作定义 | "core matching plus prompt/decoding and budget parity" | plan §4.1；schema `match_level`；实际 S2 结果 k=0（`\SensTwoK`），说明没有行被标 strict——原因未在稿件解释 |

### 4.5 偏倚风险

| 需要 | 稿件 | 项目内位置 |
|---|---|---|
| 判定表全文（v1→v3.4） | 只说 "v1 to v3.4" | `protocol/rob_instrument_v1.md`、`v2.md`、`v3.md`、`v3_2.md`、`v3_3.md`、`v3_4.md` |
| 逐域 low 定义 | 未给 | `rob_instrument_v3.md` §1 |
| 逐条裁定（D-024–D-037） | 未给 | `protocol/decision-log.md:32-46` |
| 评价者作业说明 | 未引 | 未见独立文件（`rob/` 目录？未查到 `rob/rob_form_v1-draft.md`，`fulltext_instructions_v2.md:81` 引用了它） |
| 评价者模型名 | **缺** | 无 |
| 逐研究判定表 | 引用 S5 | `protocol/rob_final_batch01–03.csv`、`rob_adjudicated_batch01–03.csv` |
| 域级一致率 | 未给 | `amendments.csv:15`（AM-11：64%，D5 24%） |

### 4.6 分析

| 需要 | 稿件 | 项目内位置 |
|---|---|---|
| 主分析行选择规则 | 给了（13a） | `analysis/lib/selection.py` `base_eligible`、`primary_spec` |
| bootstrap 次数 | 4,000 | `estimators.py:21` |
| bootstrap 种子 | **"fixed in the protocol"——错** | `estimators.py:20` = 20260923（S1-4） |
| CI 类型 | percentile 95% | `estimators.py:57`（索引 2.5%/97.5%） |
| 平局折叠 | 给了 | `estimators.py:25-38` `collapse_ties` |
| 研究级中位数、IQR 的计算 | 给了 | `estimators.py:60-82` `summarise` |
| 结论改变判据的比较量 | "pooled ΔAcc"——不准 | `estimators.py:89`（study_median 之差；S3-2） |
| S5 的每研究一行的选择规则 | "outcome-independent rule" | `selection.py:212-225`：按 `baseline_selection_level` 最低、`cond_id` 升序 |
| S6 的行处理 | 给了 | `selection.py:228-245`：缺 `acc_strongest` 的行**丢弃** |
| GRADE 脚本与阈值 | 给了阈值 | `analysis/grade.py`；`protocol/grade_framework_v1.md` |
| GRADE 偏倚风险维度的分母 | "rows" | `grade_reconciled.json`：149/249（未折叠）；README 已记 |
| 运行入口与环境 | "analysis scripts…released" | `analysis/main_analysis.py`、`reconcile.py`、`grade.py`、`flow_counts.py`、`emit_numbers.py`；环境文件缺 |

**结论**：检索、去重、筛选规则、提取 schema、分析规则在项目内都有可复现粒度的文件，稿件通过补充材料 S1–S6 引用后基本可复现；**真正缺的**是（a）评审/提取/评价代理的模型名与版本（U-1、U-2），（b）bootstrap 种子的登记（S1-4），（c）环境锁定（S2-20），（d）去重人工核查与 digest 生成规则的记录，（e）strict 匹配为何 k=0 的解释。

---

## 5. 方法学严谨性（任务第 4 项）：设计/表述弱点是否如实、充分披露

| 弱点 | 稿件披露位置 | 评价 | 建议 |
|---|---|---|---|
| AI 双评审的独立性（同模型两实例） | 04:78-81（三条 caveat 之首）、07 | **充分**。κ 只测一致性不测效度、共享训练偏差不可见——写得清楚。 | 可补一句：S2 主池与补筛的工具调用日志审计（E-024、E-031）未发现互看；但审计本身只能查"读对方文件"，查不出同一模型对同一输入的同步错。 |
| 单人仲裁 + AI 代行 ARB（D-016） | 03:42-54、04:13-20、04:85-88、05:51-55、08 | 03/04/05/08 **充分**。但 **07:92-93 "with the researcher arbitrating" 与 "the arbitration of every such decision rests with a single researcher" 违反 D-016**（范围外，提请主编）。D-032 记录的"AI 代理协作中的事实传递"错误（三次把未经核实的事实写进规则，decision-log 自己要求"须写入论文的方法局限"）在 04/05 均未提。 | 07 改为与 03/04 一致的措辞；04 或 05 加一句 D-032 的事实（规则中的事实前提曾三次未经核实即写入，由此立了"每条事实前提须由协调者本人核过"的元规则 v3.4 §0）。 |
| 回顾性注册 | 03:32-40、08:16-28 | **充分**（08 说 "is being registered"，如实未提交）。但 03:24-25 只披露 pilot search，未说 pilot extraction 已见结局数据（S2-14）；07:119 "was registered" 过度（范围外）。 | 见 S2-14。 |
| 事后修订 A-012 | 03:56-66、08:42-46、07:118-123 | 时点与"已看结局数据"**充分**披露；07 正确指出"不改变主估计"。但 03 未说清"主分析本就限同行评审"（S2-5），且 IN7 "不可替代"判定从未执行未披露。 | 见 S2-5。 |
| 评审模型中途更换 | 03:68-73、04:71-76、08:42-46 | **如实**披露（未登记、是否重筛未决、κ 最低批次在更换后第一批）。但事实来源只有 outline/README（U-1）。 | 先登记再引用。 |
| 发表状态与效应的关系 | 07:125-139、05 GRADE 发表偏倚 −2 | **充分**：预印本效应远小于已发表（+0.15 vs +4.70）、A-012 可能不成比例地剔除零/负结果——写得直接。 | 无。 |
| 判定规则随数据演进（A-R13） | 04:81-85 | **充分**（早期批次在更薄规则下判；最终规则集重套全部记录；跨 report 一致性核查）。但 04:54-56 对 A-R14–16 的"先于分歧清单"说法与此自相矛盾（S1-5）。 | 见 S1-5。 |
| 校准集规模偏小（S3 仅 12 条） | 04:39 "fewer than planned" | **如实**。 | 可加一句"plan 要求 ≥50 + 10"。 |
| 偏倚评价者间一致性低（D5 24%） | 未提 | **不足**（S2-8）。 | 见 S2-8。 |
| 总体 low 档几乎为空、逐域分布为主要形式 | 未提（06 说 "will be added"） | **不足**（S2-8）。 | 见 S2-8。 |
| COI 记录的裁定独立性未隔离；COI 论文入 RoB 校准集 | 未提 | **不足**（S2-10）。 | 见 S2-10。 |
| 全文未获取 113/771（主池）+ 补筛 136/307 | 07:108-111 | **充分**（"unresolved and are not assumed ineligible"）。 | 无。 |
| 引文追溯未执行 | 03:244-250 以 "queued" + DATA-TODO 处理 | **部分**：正文措辞如实，但未在局限中列为搜索缺口（07 只提 OpenAlex/SinoMed/Cochrane）。 | 07 "Search gaps" 加一句。 |
| 先行综述存在（R01173） | 未提 | **缺失**（S1-3）。 | 见 S1-3。 |

**是否有局限写得过轻**：03 的冻结叙事（"frozen…before the formal searches"）读者会理解为"方案先于任何数据"，而事实是冻结前已有 294 行结局提取与 93 行主分析（S2-14）；04 的 A-R14–16 "先于分歧"（S1-5）；05 的 "pre-registered"（S3-1）与 "seed fixed in the protocol"（S1-4）——四处都把"事后"写得像"事前"。07 4.3 整体是坦率的，主要问题是 07:92-93 的 D-016 违规和 07:119 的 "was registered"。

---

## 6. 补充材料 S1–S7 应包含什么、项目内已有材料

`main.tex` 的 `\bmhead{Supplementary information}` 已列 S1–S7 的主题；对应项目材料如下（均已在仓库中，只需汇编；标 ⚠ 的需先补做）：

| S | 应包含 | 项目内材料（路径） | 状态 |
|---|---|---|---|
| **S1** 检索策略（PRISMA-S） | 8 个主库 + 4 个补检库的完整检索式原文；每次运行的日期、命中、导出数、SHA-256、过滤条件；引文检索的种子论文；PRESS 两轮报告与 R1–R12 处置；sentinel 清单与召回表；去重脚本说明 | `search/strategies/*_v3.txt`；`search/supplement/unlv_2026-10-17/strategies/*_candidate_v3.txt`；`search/search-log.csv`；`search/press-review.md`、`search/press-review-round2.md`；`search/sentinel.md`、`search/sentinel-recall_v3.csv`；`search/formal/dedup.py`、`citation_search.py`、`build_strategies.py` | 可汇编 |
| **S2** 修订与偏离 | 修订表（ID、日期、章节、前后文、理由、`seen_any_result_data`、决策日志交叉引用）；决策日志；模型更换登记 | `protocol/amendments.csv`（17 条）；`protocol/decision-log.md`（D-001–D-040）；`protocol/execution-log.md`（E-001–E-042） | 可汇编；⚠ 模型更换需先登记（U-1） |
| **S3** 全文排除清单 + 16b 边界案例 | 每份排除报告的 record_id、题目、主要理由码、一句理由；X1–X6 中"看似合格却被排除"的清单（A-R2 的 simulated_encounter 族、A-R1 的自聚合族、A-R14 的三类非考试任务等） | `screening/S3/S3_final.csv`、`S3_merged.csv`、`exclusion_table.csv`、`adjudication_notes.md`、`adjudicated.csv`、`screening/S3/study_groups.csv`；补筛 `screening/backlog_2026-12-06/S3/` | 可汇编；⚠ 110 条未定稿 |
| **S4** 研究特征表 | 全部纳入研究的书目、系统结构、模型、基准、基线类型、匹配层级、发表状态、funding/COI | `tables/tab_primary_studies.tex`（仅 28 项主分析）；`extraction/v2/reconciled/ST*.csv`（56 项已核对）；`screening/S3/study_groups.csv` | ⚠ 134 项中 78 项未核对 |
| **S5** 偏倚风险判定 | 逐研究、逐域判定 + 理由 + scope；裁定结果；判定表 v1→v3.4；域级分布 | `protocol/rob_final_batch01–03.csv`；`rob_adjudicated_batch01–03.csv`；`rob_instrument_v1.md`…`v3_4.md`；`included_study_coi.csv`；`analysis/rob_distribution.py`（输出待生成） | 可汇编；⚠ 域级分布未生成 |
| **S6** 逐比较数据 | 每个比较行的 acc_mas、acc_baseline、ΔAcc、R（按指标）、cost_source、baseline 类型、匹配层级、primary、tie_group、attribution_flag | `analysis/outputs/reconcile_primary.csv`；`extraction/v2/reconciled/`；`extraction/schema_v1.6.json`（字段定义） | 可汇编 |
| **S7** PRISMA 2020 清单 | 27 条逐条标注页码/小节 | 本报告 §7 的核对表可作底稿 | ⚠ 尚未标注页码 |

---

## 7. PRISMA 2020 清单核对表

条目 3–15、24a–27 逐条核对。"要求"为 PRISMA 2020 原条目的一句话概括；"稿件位置"为文件:行或小节。

| 条目 | 要求（一句话） | 稿件位置 | 状态 | 备注 |
|---|---|---|---|---|
| **3 理由** | 说明已知、未知、为何需要本综述 | `02_introduction.tex:9-73` | **部分** | 已知/未知写得清楚；但"无系统综述做过"与项目内登记的先行综述 R01173 矛盾（S1-3）；"LLMs 已接近或超过及格线"仍为 CITATION-TODO（`:14-17`）。 |
| **4 目的** | 明确研究问题、PICO、RQ、假设 | `02_introduction.tex:75-141` | 已报告 | PICO 改编声明、RQ1–RQ4、H1–H4 与 plan §1.2–1.4 一致；MID 用宏。 |
| **5 纳排标准** | 给出纳排标准及理由（时间、语言） | `03_methods_a.tex:81-182`，Table IN1–IN7 / X1–X11 | **部分** | 逐条与冻结方案一致；但 EG 键漏 version（S2-1）、抽样类漏两种（S2-2）、次级层漏 MedXpertQA（S2-3）；时间限制理由给了（IN4），语言限制理由未给（plan §2.3 有成稿句）；IN7 "不可替代"判定从未执行未披露（S2-5）。 |
| **6 信息源** | 列出所有数据库、注册库、网站、组织，注明检索日期 | `03_methods_a.tex:184-262`，Table sources | **部分** | 12 个来源的日期与命中与 search-log 一致；但 protocol 列出的 DBLP、Google Scholar 未检索未披露，ACL Anthology 实际覆盖方式未说明，后向引文追溯未提（S2-6）；OpenAlex "re-run" 措辞不准（S2-17）；PRISMA-S 条目 4（各库覆盖年限）未报（S3-18）。 |
| **7 检索策略** | 给出全部数据库的完整检索式，含过滤限制 | `03_methods_a.tex:264-334`；节选 + S1 | 已报告 | PubMed 节选与 `pubmed_v3.txt` 一致；"complete strings…in S1"，S1 材料已存在待汇编；过滤条件（无语言/文献类型过滤）已报。 |
| **8 筛选过程** | 说明筛选方法（独立双筛、仲裁、校准、一致性） | `04_methods_b.tex:8-88` | 已报告（有 S1/S2） | 双 AI 独立、maybe 上浮、校准 κ、分阶段 κ、分歧处理、抽查、模型更换、三条 AI 评审局限均已报；A-R14–16 "先于分歧清单"过度声明（S1-5）；D-016 列举漏门禁②（S2-11）；模型名缺（U-1）。 |
| **9 数据收集过程** | 说明数据提取方法、独立提取、核对过程 | `04_methods_b.tex:95-143` | 已报告（有 S2） | 双提取、行粒度、D-017、AM-08、21 天窗口未用、核对状态均已报；+4.8/+13.0 口径错（S1-1）；前四批文本问题省略（S2-13）；§9.4 引用错（S2-16）。 |
| **10a 数据项（结局）** | 列出并定义所有结局（含其他变量） | `04_methods_b.tex:147-182`；`05_methods_c.tex:64-80` | 已报告 | ΔAcc、R（三口径 + 四值 cost_source）、RRB/CEI/ICAR、MID、polarity、多结局选取层级均已定义；成本优先序漏第 ③ 层（S2-4）。 |
| **10b 数据项（其他）** | 列出并定义研究/系统级变量、分类依据 | `04_methods_b.tex:184-204` | 已报告 | 规模带、代理档、预算档、15 flag + 2 对照、难度证据级、14 值基线词表、pub_status、funding/COI；与 codebook/schema 一致。 |
| **11 偏倚风险** | 评价工具、逐研究/逐结局、评价者数、一致性 | `05_methods_c.tex:7-62` | **部分** | 工具、域、总体规则、评价流程、COI 处理、补检研究未评均已报；但 AM-07/AM-10（次级分类撤回、逐域分布为主要形式）与 AM-11（域级一致率 64%/D5 24%）未披露（S2-8）；校准集实为 5 篇且含自有论文未提（S2-10、S2-15）。 |
| **12 效应量** | 说明每个结局的效应量 | `05_methods_c.tex:64-80` | 已报告 | ΔAcc（pp）、R（按指标）、MID 三分类；与 04 10a 交叉引用一致。 |
| **13a 进入综合的研究** | 说明哪些研究进入各综合及理由 | `05_methods_c.tex:84-95` | 已报告 | 准入门与 `selection.py` 一致；未匹配比较进证据地图已说；但归因门标为 "(D6)" 不准（行级 flag ≠ D6 域，S2-21）。 |
| **13b 数据准备** | 说明合并前的数据处理 | `05_methods_c.tex:97-107` | 已报告 | 无方差不算 SE；R 按指标分开、不混合；漏第 ③ 层（S2-4）。 |
| **13c 表与图** | 列出呈现结果的表与图 | `05_methods_c.tex:109-113` | **部分** | 只写 "Planned displays"，未说明哪些已生成、哪些不会生成；06 的图 1–5 均为占位。 |
| **13d 综合方法** | 说明综合方法及选择理由 | `05_methods_c.tex:115-128` | 已报告（有 S1） | 不做随机效应合并的理由、聚类 bootstrap、禁止 vote counting 已报；"seed fixed in the protocol"错（S1-4）；"most rows" 无数字（S2-19）；与 G1 "可以定量合并"的差异未解释（S2-7）。 |
| **13e 异质性** |说明异质性探索方法 | `05_methods_c.tex:130-135` | 已报告 | 四亚组、k≥5、H1–H4 + Holm；时态问题（S2-9）。 |
| **13f 敏感性分析** | 说明敏感性分析及判据 | `05_methods_c.tex:137-153` | 已报告 | S1–S9 定义与 plan/A-007/AM-09/AM-12 一致；"pooled ΔAcc" 措辞（S3-2）；"pure predicate"（S3-3）；D6 = high 的行无任何 spec 剔除，plan 的 "D6 → S4" 未落实且未披露（S2-21）。 |
| **14 报告偏倚** |说明评估报告偏倚的方法 | `05_methods_c.tex:155-172` | 已报告 | 漏斗图/Egger 门槛、两项直接测量（基准命名缺口、D5）已报；52/298 的脚本输出不存在（README、05:167-169 已标 TODO）。 |
| **15 确定性** |说明评级方法（GRADE 等） | `05_methods_c.tex:174-221` | 已报告 | 起点、五维阈值、成本额外规则、不升级、派生量规则、报告方式；与 `grade_framework_v1.md` 逐条一致。 |
| **24a 注册** | 注册号或声明未注册；注册表名称 | `03_methods_a.tex:32-40`；`08:16-28` | 已报告（待补号） | 回顾性注册（OSF）、PROSPERO 不适用理由、冻结锚点、试点披露均已报；OSF DOI 与提交日期为 DATA-TODO（草稿未提交）。pilot extraction 未在 03 披露（S2-14）。 |
| **24b 方案获取** | 说明方案何处可获取 | `08:30-36` | **部分** | "will be deposited…attached to the OSF registration"；尚无 DOI（CITATION-TODO）。提交前须有可访问的方案。 |
| **24c 修订** |说明对方案的修订及是否见过结局数据 | `03:42-79`；`08:38-50`；S2 表 | 已报告 | A-001、A-004、A-005、A-009、A-011、A-012 均提及；A-012 的 "after outcome data had been seen" 明示；修订表 17 条；模型更换未登记（U-1）。 |
| **25 资助** | 资助来源与资助方角色 | `08:52-55` | **缺失** | 占位（DATA-TODO："to be confirmed"）；protocol §5a 也是占位。提交前必须填。 |
| **26 利益冲突** | 声明作者利益冲突 | `08:57-71` | 已报告（有 S2） | 自有 2 条、处理方式（从严 + S7）、纳入研究作者 COI 分开处理均已报；D-014 要求的"裁定独立性未隔离"未写（S2-10）；个人声明为 DATA-TODO。 |
| **27 数据可用性** | 说明数据、代码、材料的可得性 | `08:73-85` | **部分** | 存档清单、不再分发全文的理由已报；DOI 为 DATA-TODO；"environment pinned in the manifest" 无对应文件（S2-20）。 |

**缺失/部分条目汇总**：缺失 — **25**；部分 — **3、5、6、11、13c、24b、27**。

---

## 8. 最要紧的三个问题（供主编）

1. **S1-3 先行综述 R01173**：引言的"研究空白"与项目内 `prior_reviews.csv` / A-R8 的记录直接矛盾，且 A-R8 明确要求正面比较与重叠核查。这是审稿人一查即知的问题，必须在引言和讨论 23d 处理。
2. **"事前"写得过满**（S1-4、S1-5、S2-14、S3-1）：bootstrap 种子未在方案登记却说 "fixed in the protocol"；A-R14–16 在看到分歧后立规却说 "before the complete disagreement list was seen"；冻结前已有 294 行结局提取却只披露 pilot search。四处都是可被审稿人对照补充材料 S2 发现的表述。合并为一类修订：凡"先于数据"的声明，逐一核对日期并改到与 S2 修订表一致。
3. **A-012 的落地状态被写成已完成**（S1-2、S2-5、S2-12）："published version was used for extraction" 实为 18 条待核实、可能需重新提取；"不改变主估计"的真正原因（代码本就限同行评审）未写清；预印本 not-retrieved 转 X11 的计数转移未预告。这关系到流程图与纳入研究数在终稿中如何变化，须按 E-039 的待办状态如实写。

紧随其后、属于设计层面而非措辞的第四项（S2-21）：偏倚风险的**关键域 D6 在方案中承诺映射到敏感性分析 S4，但 S4 实际只剔除使用 RAG/工具的行，没有任何 spec 剔除 D6 = high 的行**；稿件 13a 还把行级归因 flag 门误标为 "(D6)"。这需要在提交前做出决定（补一个 spec 或在方案修订中说明为何不补），不是改几个词能解决的。
