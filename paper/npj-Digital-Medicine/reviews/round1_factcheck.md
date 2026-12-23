# Round 1 数据核查报告（fact-check）

> 评审日期 2026-12-15。评审对象：`parts/01_title_abstract.tex`、`parts/06_results.tex`、`parts/07_discussion.tex`、
> `main.tex` 草稿状态框；数字来源 `emit_manuscript_numbers.py`、`numbers.tex`、`numbers_extra.tex`、两个 manifest、
> `tables/tab_primary_studies.tex`；上游 `analysis/outputs/*`、`analysis/lib/*`、`analysis/flow_counts.py`、
> `screening/S3/*`、`screening/backlog_2026-12-06/*`、`search/search-log.csv`、`search/supplement/.../summary.json`、
> `protocol/rob_final_batch*.csv`、`extraction/v2/reconciled/`。

## 0. 评了什么、没评什么、方法

**评了**：(1) 生成器 `emit_manuscript_numbers.py` 逐段审计，并对 `\Main*`、`\Sens*`、`\Subg*`、`\Rows*`/`\Stud*`
成本与报告实践宏、`\Flow*`、`\Backlog*`、`\Inc*`/`\Gate*`/`\Exdec*`、κ 与校准 κ 全部**独立复算**
（只读脚本放在 `/tmp/factcheck/`，用项目的 `lib.dataset.load_reconciled` + `primary_spec` 取行，但中位数、
分位数、聚类 bootstrap（同种子 20260923、4,000 次）、计数全部自写，未调用生成器里的同名代码）；
(2) 摘要、结果、讨论逐句核对每个量化陈述与宏的口径；(3) 隐含数据的定性陈述回数据核实；
(4) `parts/` 里手写的统计数字逐个到来源文件核对。

**没评**：`parts/02`–`05`、`08` 的非数字内容（只在第 4 节核对其手写数字）；参考文献的真实性；
`documents/` 下的版权全文（因此 MedAgentBoard/MedicalAgentsBench 两篇的"原文结论"未核）；
去重与检索的原始命中数未从原始文件重数（只核了 `flow_counts` 的各框自洽）。

**方法**：宏值 vs. 复算值逐一比对；正文语义 vs. `analysis/lib/estimators.py`（`summarise`、
`cluster_bootstrap`、`collapse_ties`、`robustness`）与 `analysis/grade.py` 的实际计算比对。
复算脚本与输出：`/tmp/factcheck/recompute_main.py`、`recompute_subgroups.out`、`recompute_kappa.out`、
`recompute_misc.out`（会话结束后可能被清理；关键输出已摘录在 §5）。

**结论概要**：S1 共 9 条，S2 共 7 条，S3 共 10 条。所有分析宏（`\Main*`、`\SensOne*`–`\SensNine*`、
`\Subg*`、基准族计数）与当前数据**完全一致**，CI 可用同种子精确复现；流程图两路的各框在"含未定稿"
口径下自洽。问题集中在四类：(a) 把"任何单位的成本比"说成"调用次数比"（摘要 B、结果报告实践段）；
(b) 三个报告实践宏（`\StudUncertainty`、`\StudSeedStated`）和 A-012 候选宏（`\NonPublishedIncluded` 族）、
GRADE 发表偏倚宏（`\GradePubNamed*`）因生成器的"精确匹配缺失值"/"未按池过滤"/"正则从中文理由抽取"
而**名实不符**；(c) 讨论里把 S6 的点估计（+2.00 = MID）误写成"区间上界接近 MID"（上界是 +4.50）；
(d) "24 条分歧 + 43 条理由码冲突待仲裁"与 `S3_final.csv` 的"已裁定"状态矛盾。

---

## 1. 发现清单

### S1 — 必须改

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S1-01 | S1 | `parts/01_title_abstract.tex:82-83`（摘要 B） | "a **call ratio** was available for only `\StudR` studies, **expressed in heterogeneous units**"——自相矛盾。`\StudR`=10 是"任一成本指标"的研究数；调用次数比只有 `\StudRCalls`=4 项研究。 | `numbers_extra.tex:266-269`：StudR 10 / StudRCalls 4 / StudRTokens 2 / StudRUsd 4；复算 `recompute_main.out` COST 段一致。 | 改为 "a cost ratio was available for only 10 studies, in different units (LLM calls in 4)"。 |
| S1-02 | S1 | `parts/06_results.tex:476-477` | "for `\StudR` of them could a **call ratio** be obtained"——同上，把 10（任一指标）当作调用次数比的研究数。 | 同 S1-01。 | "for `\StudRCalls` of them could a call ratio be obtained (for `\StudR`, a cost ratio in any unit)"。 |
| S1-03 | S1 | `parts/07_discussion.tex:24-26` | "That interval includes zero, its **upper bound lies close to the MID** of 2.0 pp"。S6 的 CI 上界是 `\SensSixCIhi`=+4.50，是 MID 的 2.25 倍；与 MID 相等的是**点估计** `\SensSixMedian`=+2.00。 | `numbers_extra.tex:215-219`；`analysis_provisional.json` S6：median 2.0, ci [−1.0, 4.5]；复算同。 | "its point estimate equals the MID and its interval (+−1.00 to +4.50) includes both zero and gains above the MID"。 |
| S1-04 | S1 | `parts/06_results.tex:478`；`parts/07_discussion.tex:76-77` | "`\StudUncertainty`（15）studies reported a standard deviation or confidence interval for at least one comparison"。实际只有 **11** 项：ST034（7 行）、ST062（1）、ST074（4）、ST090（6）仅因 `sd_or_ci` 单元格以 "NR …" 开头（如 "NR for the Table 9 accuracy cells"、"NR (this table prints no std)"、"NR per cell; Table 6 reports t-tests"）被生成器的 `filled()`（精确匹配 `MISSING`）当作"已报告"。行数同样虚高：130 → 107。 | `emit_manuscript_numbers.py:462` `filled = lambda r,k: str(r.raw.get(k,"")).strip() not in MISSING`；`lib/dataset.py:34` `MISSING={"","NA","NR",...}`；复算 `recompute_subgroups.out`："studies counted in StudUncertainty only via NR-prefixed cells: {ST034:7, ST062:1, ST074:4, ST090:6}; StudUncertainty as emitted: 15, excluding NR-only: 11"。 | 生成器：`filled()` 对以 `NR`/`NA`/`N/A` 开头（大小写不敏感）的单元格视为缺失，重跑；正文数字随之变为 11。 |
| S1-05 | S1 | `parts/06_results.tex:480`；`parts/07_discussion.tex:78` | "`\StudSeedStated`（3）stated that a random seed was fixed"。ST059 唯一的 seed 单元格是 `NR ("randomly selecting 500 unique questions"; no seed given)`——明确**未**给种子。正确值 **2**（ST005、ST056）。 | 复算 `recompute_subgroups.out`："seed cells per study: ST005 {fixed random seeds…:19}, ST056 {fixed (value NR):5}, ST059 {NR (\"randomly selecting 500 \":3}"。 | 同 S1-04 修 `filled()`；正文变为 2。 |
| S1-06 | S1 | `parts/06_results.tex:99-101` | "Of the `\NonPublishedIncluded`（80）included reports without a peer-reviewed version on record, a candidate … for `\PreprintPubCandidates`（18）and none for `\PreprintNoVersion`（62）"。上一句刚说主池 136 份纳入中 63 已发表、69 预印本、4 无记录 → 主池非已发表应为 **73**，不是 80。差 7 条来自**补检池**（`preprint_published_check.csv` 的 `pool` 列：main 56+17，backlog 6+1）。 | 复算（Bash 输出）："pool x hit: main/none 56, main/PUBLISHED? 17, backlog/none 6, backlog/PUBLISHED? 1"；"non-published included (S3_final): 73"。`emit_manuscript_numbers.py:180-186` 未按 pool 过滤。 | 生成器按 `pool=="main"` 过滤（73/17/56），或正文改为 "Of the 80 included reports in either arm…"；补检的 7 条在补检段说明。 |
| S1-07 | S1 | `parts/06_results.tex:425-429` | 三处问题：(a) 分母标签错——"`\GradePubNamedPct`% of **in-scope records**（52 of 298）"：298 是"有可读全文且全文出现 ≥1 个范围内基准名的已筛记录"，不是 in-scope（05_methods_c:162-165 的描述是对的，06 与之不一致）；(b) 数值陈旧——52/298 是 `grade.py` 写死的 10-02 状态（548 份），脚本对当前 658 份的输出是 **81/431 = 18.8%**（仍 ≥10%，降级不变，但稿件数字对不上任何现有输出，且 06 没有 PROVISIONAL 标记）；(c) 解释过度——"without ever reporting a score on it, which is **direct evidence of selective outcome reporting**"：脚本量的是"提到基准名的记录中被 X2（非考试式选择题）排除的比例"，脚本自己的注释说它衡量"基准名出现 vs 真正用它做选择题评测"的落差，不等于"从未报告分数"，更不是选择性报告的直接证据。 | `analysis/grade.py:112-113` `rate = 52 / 298`（`benchmark_mention_vs_use.json` 不存在）；`python3 -I analysis/benchmark_mention_vs_use.py` 当前输出：已判 658、提到 431、X2 81、18.8%；`analysis/benchmark_mention_vs_use.py` 末尾注释；`05_methods_c.tex:167-169` 已有 DATA-TODO 承认此事。 | 分母改述为 "of screened records whose full text names an in-scope benchmark"；数字改为当前输出并加 `% PROVISIONAL`（或等 `benchmark_mention_vs_use.json` 落盘后由生成器读取）；解释降为 "a named-but-unused benchmark gap consistent with selective reporting"。 |
| S1-08 | S1 | `parts/07_discussion.tex:110-111`；同类 `parts/04_methods_b.tex:62-63` | "At the time of writing `\DisagreementsSThree`（24）decision disagreements and `\CodeConflictsSThree`（43）reason-code conflicts … **awaited arbitration**"。两个宏是 `S3_agreement.json` 对全部 658 份（裁定前合并表）的计数。`S3_final.csv` 显示其中 **21 条分歧已裁定**（`settled_by=adjudication`，19 排除/2 纳入）、**20 条理由码冲突已由 A-R5 code fix 统一**；真正待裁的是 **3 条**（批 17–18）与 **23 条**（批 17–20）。这与结果 `06_results.tex:37` "`\FlowDecided`（548）of them had a **settled** decision" 直接矛盾（同一批 21 条既"已定稿"又"待仲裁"）。 | 复算（Bash）："merged disagreements: 24; of which in S3_final (settled): 21; settled_by: adjudication 21; batch of old disagreements: 01..15"；"S3_final settled_by: … 'adjudication': 21, 'A-R5 code fix': 20"；`code_conflicts.csv` 按批：17–20 共 23 条。注意 `WRITING_BRIEF.md:140` 与 `README.md:74` 把 21 条旧分歧也列为"待 ARB"——若项目口径是"AI 代理裁定后仍待研究者确认"，则 Results 不能称 548 为 settled；两种口径只能选一。 | 新增宏 `\DisagreementsPending`（3）/`\CodeConflictsPending`（23）并改写三处；或统一口径为 "21 settled by the AI execution agent under the pre-written rules (A-R*), pending the researcher's sign-off"。 |
| S1-09 | S1 | `parts/01_title_abstract.tex:36`；`parts/07_discussion.tex:92-93` | "Two independent AI reviewer instances screened records in duplicate, **with the researcher arbitrating disagreements**" / "…, **with the researcher arbitrating**"。违反 D-016：手稿"不得表述为'由研究者裁定'"，须写明仲裁职能由 AI 执行代理在研究者授权下行使、研究者为 guarantor。04_methods_b:85-88 与 08:47-50 写法正确，摘要与讨论与之不一致。 | `protocol/decision-log.md:24`（D-016）；`WRITING_BRIEF.md:159-161`。 | 摘要："…screened records in duplicate; disagreements were routed to adjudication rules and to an arbiter (ARB functions were partly discharged by the AI execution agent under the researcher's authorization)"。讨论同 04 的措辞。 |

### S2 — 应改

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S2-01 | S2 | `parts/06_results.tex:112-130`（表 tab:boundary）；正文 107-110 | 正文说表覆盖"remaining 103 项有配对比较的研究 + 3 项无配对值"，但表 7 行合计 67+19+6+4+1+4+3 = **104**，缺 `match_level not core3/strict` 门（`\GateMatchLevel`=2：ST007、ST084）。 | `analysis/outputs/exclusion_decomposition.csv`（ST007、ST084）；`emit_manuscript_numbers.py:56` 已有 GATES 映射，宏 `\GateMatchLevel` 已生成（`numbers_extra.tex:72`）但表未用。 | 加一行 "Matching: no comparison matched on the three core dimensions — \GateMatchLevel"（置于 Attribution 之后，与 `exclusion_decomposition.py` 的固定顺序一致）。 |
| S2-02 | S2 | `main.tex:39-40`；注释 `parts/06_results.tex:11-12` | 草稿状态框："`\BacklogPendingDecisions` supplementary-arm reports **reviewed but not settled**"。补检池的 6 = 有全文（176）− `S3_merged` 行（170），即**尚未双人评审**；"已评审未定稿"只适用于主池的 110（658 − `S3_final` 548）。`README.md:51` 写的是"补检有 6 份未评审"，与状态框矛盾。 | `emit_manuscript_numbers.py:334-335` `"derived: full texts in hand minus S3 rows dual-reviewed"`；`backlog .../S3_agreement.json` n=170。 | 状态框改为 "(\FlowPendingDecisions\ main-arm reports reviewed but not settled; \BacklogPendingDecisions\ supplementary-arm reports with full text not yet dual-reviewed)"；06 注释同改。 |
| S2-03 | S2 | `parts/06_results.tex:168`；生成器 `emit_numbers.py:133-139` | "`\RoBRated`（134）studies with a settled rating" 与 `\StudiesTotal`=134 相等是巧合：`rob_final_batch*.csv` 含 **ST131**（R04866 并入 ST080 后空出的旧编号）而无 **ST080**（MDTeamGPT）。134 项纳入研究中实际只有 133 项有评级。不影响主分析（ST080 不在 28 项内），但"134/134"会被读成全覆盖。 | 复算（Bash）："RoB study ids not in study_groups: {'ST131'}; study_groups ids not in RoB: {'ST080'}"；`protocol/failures.md:66`（P8："R04866 原编号 ST131 空出"）。 | 补 ST080 的 RoB 评定并删 ST131 行；或正文注明 "133 of 134（one study added by a late merge is unrated）"。 |
| S2-04 | S2 | `parts/07_discussion.tex:52-55` | "These results **agree in direction** with the two controlled benchmark studies … MedAgentBoard and MedicalAgentsBench, which … found the frameworks not superior to the best single-agent configuration"。在调和后的提取数据里，ST063（MedAgentBoard）主分析中位 −2.65 pp，但 **ST065（MedicalAgentsBench）主分析中位 +5.00 pp（30 个比较）**，且 ST063 根本不在 S6 集合内（无 `acc_strongest`，见 S2-06）。"方向一致"只是对两篇原文结论的转述（稿内已挂 CITATION-CHECK），不是本综述数据与它们的一致。 | `tables/tab_primary_studies.tex:18-19`；`recompute_main.out`："studies in main not in S6: ['ST057','ST063']"。 | 改为 "The source publications of the two controlled benchmark studies among the included studies … reported … (not re-verified here); in this review's matched-baseline data ST063 shows a negative median (−2.65) whereas ST065 shows a positive one (+5.00), so the agreement is with their headline finding, not with every extracted comparison." |
| S2-05 | S2 | `parts/01_title_abstract.tex:46-47` | 摘要 A："…and the `\BacklogIncludedReports`（15）reports included in the supplementary arm were **not yet finalised**"。补检池 15 份纳入在筛选层面已双人一致（κ=1.00），未完成的是**提取**；`06_results.tex:78-79` 的说法（"had not yet been extracted"）才准确。 | `backlog .../S3_agreement.json`：kappa 1.0, both_include 15, A_only 0, B_only 0。 | 改为 "…the 15 reports included in the supplementary arm had not yet been extracted"。 |
| S2-06 | S2 | `parts/06_results.tex:229-232` | S6 段只给 k=26、n=180，未说明**为何比主分析少 2 项研究、15 个比较**：`highest_baseline()` 把缺 `acc_strongest_single_agent` 的行整行剔除（ST057 全部 12 行、ST063 全部 3 行）。读者无法判断 S6 与主分析是否同一证据集。 | `lib/selection.py:240-244`；`recompute_main.out`："S6 rows dropped for missing acc_strongest: 15; studies in main not in S6: ['ST057','ST063']"。 | 加半句 "…(26 studies, 180 comparisons; 2 studies/15 comparisons without a reported strongest single agent were dropped rather than left at the primary baseline)"。 |
| S2-07 | S2 | `parts/06_results.tex:478-482`；`parts/07_discussion.tex:76-78`、`150-152` | 报告实践宏全是"**研究内任一行**满足即计入"（`len({r.study for r in …})`），正文只对不确定性写了 "for at least one comparison"，对 `\StudMultiRun`（9）、`\StudSeedStated`、`\StudCodeUrl`（13）、`\StudPredPublic` 都写成 "studies reported results averaged over repeated runs / stated a seed / linked a code repository"，读起来像整篇研究的属性。例如 ST090 有 1 行 n_runs=3 也会计入。 | `emit_manuscript_numbers.py:491-505` 各宏 source 注释 "(studies with any … row)"；复算 StudMultiRun 9 项、StudCodeUrl 13 项与宏一致，但口径如上。 | 段首统一说明 "Counted at study level: a study counts if any of its primary comparisons has the attribute"；或改为"多数行满足"的口径并重算。 |

### S3 — 建议

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S3-01 | S3 | `parts/06_results.tex:232-233`、`381-382` | "shifts **by** `\SensSixShift` pp（\ensuremath{-}2.39）"、"within `\SensOneShift` pp（+0.13）"——宏带符号，介词后读作 "by −2.39 / within +0.13"。 | `numbers_extra.tex:205,221`。 | 生成器另发无符号版（`\SensSixShiftAbs`）或改写 "shifts by 2.39 pp (from +4.88 to +2.49)"。 |
| S3-02 | S3 | `parts/06_results.tex:438-450` | "**Five judgements reduced** the certainty … to Very Low: … imprecision −0"。五个维度中四个降级（1+1+1+0+2 = 5 级）。 | `grade_reconciled.json` total_down 5。 | "Four of the five dimensions reduced certainty by five levels: …" |
| S3-03 | S3 | `parts/06_results.tex:283-288` | 亚组表只列 S1–S4、S6，S5（>90B 开源）无行被直接省略；表 tab:characteristics 脚注（L161）却定义了 S5。 | 复算 "scale S5: []"。 | 加 "S5 (>90B, open-weight): no comparisons"。 |
| S3-04 | S3 | 生成器 `emit_manuscript_numbers.py:336-338` | `\BacklogExcl*` 五个码合计 149 ≠ `\BacklogExcludedReports` 155：补检池 6 份排除报告合并码为空（理由码冲突）。稿件未列表，但宏族静默不完整；主池同理，`S3_merged` 同意码里有 X4（1 条，在未定稿批）而 `\FlowExcl*` 只含 S3_final。 | `backlog .../S3_merged.csv` reason_code 空白 6；`S3_agreement.json` code_only_conflicts 6。 | 生成器对未映射/空码发 `\BacklogExclOther` 并在 manifest 注明；或 manifest 加一致性断言。 |
| S3-05 | S3 | `parts/07_discussion.tex:40-41` | "…this rests on `\StudRCalls`（4）studies, and in `\RowsRDerived`（19）of the `\RowsR`（70）rows the ratio was derived by us"。19 行全部是**调用次数**指标、且全部来自 **ST005 一项研究**（19/33 调用行）；放在"calls"之后易读成"70 行调用比中 19 行推算"。 | 复算："derived share by metric: usd 0/16, tokens 0/21, calls 19/33; by study: ST005 19"。 | "…and 19 of the 33 call-ratio rows, all from one study, were derived by us from the system architecture"。 |
| S3-06 | S3 | `parts/06_results.tex:170-171`、`441-442` | GRADE 偏倚风险比例 60% 的分母是未折叠行（149/249）；按折叠后比较算是 129/195 = 66%。正文已注明 "extracted primary rows"，无误，但两个分母并存易混。 | 复算："on tie-collapsed comparisons: 129/195 = 66.2%"。 | 括注 "(66% of the 195 collapsed comparisons)"。 |
| S3-07 | S3 | `parts/06_results.tex:29-31` vs `parts/03_methods_a.tex:190` | 结果说"main search of **seven** sources"，方法说"main search round covered **eight** sources"（含 OpenAlex）。两者都对（OpenAlex v3 的 5568 条走补检池），但读者会以为矛盾。 | `summary.json` openalex_v3_gap；`06_results.tex:66-67` 已说明 OpenAlex 记录未并入。 | 结果 L29 加 "(OpenAlex v3 entered the supplementary arm; see below)"。 |
| S3-08 | S3 | 生成器 `emit_manuscript_numbers.py:102-103,150,156-158,180,381-382,394` | `read_csv` 对缺失文件返回 `[]`，各族宏用 `if x:` 守卫，缺文件时**静默不发宏**（LaTeX 编译会报 undefined control sequence，算是兜底）；`\FlowPendingDecisions` 仅在 `decided`、`assessed` 同时存在时发。建议改为显式抛错或在 manifest 写 "source missing"。 | 代码行。 | 把守卫改为 `raise SystemExit(f"missing source: {path}")`。 |
| S3-09 | S3 | `tables/tab_primary_studies.tex`；`06_results.tex:158-160` | R 列对 ST059/ST063/ST074/ST090 显示 "NR"，但这些研究**有**成本比（美元口径）；脚注 "NR, not available in calls" 不错，但丢掉了"有美元数据"这一信息。 | 复算 COST："usd: studies ST059, ST063, ST074, ST090"。 | 单元格改 "USD" / "tokens"，脚注同改。 |
| S3-10 | S3 | `parts/06_results.tex:45-62` 表 tab:exclusions | 只列 S3_final 中出现的 X1/X2/X5/X6/X7；X3/X4/X8–X10 为 0 未列，X11（A-012）尚未落地。表题已写 "settled decisions only"，可再加一句 "codes with zero settled reports omitted; X11 not yet applied"。 | `S3_final.csv` reason_code 计数。 | 表题加注。 |

---

## 2. 生成器审计（按宏族）

| 宏族 | 名字—含义—计算方式 | 判断 |
|---|---|---|
| `\Main*`（L347-363） | 直接读 `analysis_provisional.json` `arms.reconciled.main`；k=研究数、n=折叠后比较数、median/q1/q3=比较级、study_median=研究级中位数的中位数、ci=比较级中位数的聚类 bootstrap。 | **一致**。独立复算 k=28 n=195 median 4.70 q1 1.72 q3 9.53 studmed 4.875 neg_rows 30 neg_stud 4 atMID 145 CI [3.00, 6.30]，与 JSON 及宏完全相同；CI 用同种子自写 bootstrap 精确复现。`MainPctAtMID`=round(145/195·100)=74 ✓。 |
| `\Sens*`（L364-378） | 读 `sensitivity[]`，按 label 首词 S1–S9 映射；`.get()` 容忍 S2 的 null。 | **一致**。S1/S3/S4/S5/S6/S7/S8/S9 的 k、n、median、study_median、CI、shift、robust 全部复算相同；S2 n=k=0。注意 shift 带符号（S3-01）。 |
| `\Subg*`（L394-402） | 读 `subgroups[]`，按中文组名/水平映射。 | **一致**。25 个水平（规模 5、代理数 6、难度 3、机制 8）复算全同；两个难度水平 k=1 → CI NaN → "--" ✓。 |
| `\FlowPendingDecisions`/`\FlowDecided`/`\FlowExcludedReports`/`\FlowExcl*`（L148-160） | `flow_counts.py --json`：decided = `S3_final.csv` 行数（已定稿），assessed = `fulltext_index` 持有全文数，pending = assessed − decided。 | **一致且自洽**：已评估 658 = 已定稿 548 + 未定稿 110；已定稿 548 = 纳入 136 + 排除 412；排除码 250+153+5+3+1 = 412；上游 5023→3315→771→658/113 各框平衡。110 份确为批 17–20、均在 `S3_merged` 中有双人判定（"completed dual review but awaited settlement" 成立：9 份双人纳入、98 双人排除、3 分歧）。 |
| `\Backlog*`（L309-341） | `pool_summary.json` + backlog S1/S2/`fulltext_index`/`S3_merged`。 | **一致**：3469 项→2840 簇→−42 结转=2798→−1015=1783→−1476=307 寻求→131 未取+176 评估；170 已评审 = 15 纳入 + 155 排除；pending 6 = 176 − 170（**未评审**，见 S2-02）；`\BacklogExcl*` 合计 149 ≠ 155（S3-04）。结转 42 = `near_matches_decisions.csv` 的 42 条 `same_report_carry_over` ✓。 |
| `\IncPublished`/`\IncPreprint`/`\IncPubUnknown`（L161-166） | `S3_final.csv` include=True 的 pub_status。 | **一致**：63/69/4 = 136。 |
| `\Gate*`/`\Exdec*`（L381-391） | `exclusion_decomposition.csv`。 | 宏与 CSV 一致（28/103/3；门 67+19+6+4+1+2+4=103）。28 项 in_primary 与 `tab_primary_studies` 的 28 行逐一相同。但稿件表漏 `\GateMatchLevel`（S2-01）。另：该 CSV（10-02）对 78 项未调和研究用的是 EA+EB 原始行，预印本门在前、客观，不影响结论。 |
| 成本 `\RowsR*`/`\StudR*`/`\R*Median`（L463-486） | 按 `cost_metric_used` 分 usd/tokens/calls；`RCostMedian` 混合单位（稿件未用，已核实 parts/ 无 `\RCost`）。 | **一致**：70 = 16+21+33；10 = 4+2+4（无研究跨指标）；中位 1.28/1.16/4.00；`\RowsRDerived` 19（全为 calls、全为 ST005）。`\RowsRPct`=28 ✓。 |
| 报告实践 `\StudMultiRun`/`\StudUncertainty`/`\StudPredPublic`/`\StudCodeUrl`/`\StudSeedStated`/`\StudCostAny`（L488-505） | `filled()` 精确匹配 MISSING；研究层面"任一行满足即计入"。 | 数值与宏一致，但 `\StudUncertainty`（15→11）与 `\StudSeedStated`（3→2）**名实不符**（S1-04/05）；"任一行"口径正文未如实描述（S2-07）。`\StudCostAny`=12、`\StudPredPublic`=2（ST008、ST063）、`\StudCodeUrl`=13、`\StudMultiRun`=9 复算一致。 |
| `\Grade*`（L407-440） | 用正则从 `grade_reconciled.json` 的中文理由抽数。 | 抽查：149/249=60%（复算 59.8%，独立按 RoB overall=high 的研究计数一致）；IQR 7.81（=9.53−1.72）；4/28=14%；+4.70/+0.15/4.55（复算：published 4.70、preprint 0.15）；**但** 52/298=17.4% 是 `grade.py` 写死的陈旧值，当前脚本输出 81/431=18.8%（S1-07）。正则本身目前匹配；若理由文本改格式会静默漏发。 |
| `\Kappa*`/`\Calib*`（L188-229） | `cohen_kappa` 自算或读 `S3_agreement.json`/`S2_stats.json`。 | **一致**：S1 0.88(5023)、S2b 0.95(349)、补检 S1 0.85、S2 0.92；S3 主池 0.9041→0.90，批范围 0.472（批 17）–1.00；补检 S3 1.00；校准 0.81/0.90/1.00（n 60/60/12）。 |
| `\Supp*`/`\OpenAlexVThree*`/`\Sentinel*`/`\Src*`/`\Cit*`（L250-307） | `summary.json`、`search-log.csv`、`sentinel-recall_v3.csv`。 | **一致**：1574+2722+1676=5972；3350−2009=1341=1109+232；1341+2128=3469；Scopus 2734 报告/2722 导出（"export 12 short of display, dropped by the platform"）；Cochrane 56 全为 CENTRAL、未导出；12 sentinel 全部 retrieved_any=Y，补检 11/12（SN09 全 N）；`FlowIdentified` 8654 = 1131+1113+1019+3182+501+558+492+658。 |
| `\RoB*Pct`（L136-145）vs `emit_numbers.py` 的 `\RoB*`/`\RoBRated` | 前者只数 `study_id` 非空行；后者数全部行 / 去重 study_id。 | 三文件 134 行、无空 study_id、无重复，两套一致（80/52/2；59.7/38.8/1.5%）。但 ST131/ST080 问题见 S2-03。 |
| `\NonPublishedIncluded` 族（L180-186） | `preprint_published_check.csv` 全表，未按 pool 过滤。 | **不一致**（S1-06）。 |

静默出错风险汇总：`filled()` 精确匹配（S1-04/05）；未按池过滤（S1-06）；GRADE 正则抽数依赖中文理由格式与
写死常量（S1-07）；缺文件静默跳过（S3-08）；除零方面 `MainPctAtMID`、`RowsRPct` 等分母来自非空集合，
当前无风险。

---

## 3. 逐句核对：摘要 / 结果 / 讨论

已逐句核对并**无误**的量化陈述（宏用法与解释）：

- **摘要 A/B**：`\MainK`/`\MainN` 为研究数/比较数 ✓；`\MainMedian` 为比较级中位数、CI 为其聚类 bootstrap ✓；
  `\SensSixMedian`/CI ✓；`\StudR` 与 `\StudRCalls` 在摘要 A 中用对 ✓；`\GradeLevel` ✓；"eleven databases"
  = 7 主池源 + OpenAlex + Embase/Scopus/WoS ✓；"1 January 2022"/"6 December 2026" 与 `search-log.csv` 的
  `date_filter` 和最后一次补检日期一致 ✓。
- **结果·选择**：主池各框、排除码表、补检池各框（见 §2）；"the platform truncated the export" 与日志
  "export 12 short of display" 一致 ✓；"all CENTRAL trial records, which could not be exported" ✓；
  "SinoMed could not be searched" ✓（日志无 SinoMed 行）。κ 段 ✓；"lowest κ in first batch with new model"
  （04_methods_b:72-74）：批 17 = 0.472 最低 ✓。
- **结果·特征**：`\BenchMedQAN` 127/23、`\BenchMedMCQAN` 33/7、`\BenchMMLUMedN` 35/7 为**折叠后**比较数，合计 195 ✓；
  `\EgDistinctPrimary` 40、`\RowsEgSplitOrSamplingNR` 81/249（33%）为**未折叠**行，正文写明 "extracted rows" ✓。
  表 tab_primary_studies 28 行、n 合计 195、4 个负中位数（ST026/063/128/129 = `\MainNegStudies`）、R 列只取
  calls 口径（ST005 5.0、ST057 1.6、ST062 1.6、ST079 1.2）✓。
- **结果·偏倚风险**：134/80/52/2 与 59.7/38.8/1.5% ✓；"149 of the 249 extracted primary rows" ✓。
- **结果·主分析**：`summarise()` 的 n=折叠后、k=研究数、median=比较级、study_median=研究级、CI=比较级的
  bootstrap 百分位（`estimators.py:41-82`）——正文 L185-201、表题 L208-213 描述一致 ✓；"The interval excludes
  zero" ✓；IQR 1.72–9.53 ✓；`\MainPctAtMID` 74% ✓。
- **结果·提取臂**：表 tab:primary 第 3/4 行 `\ArmARowMedian`（比较级）配 CI、`\ArmAMedian`（研究级）配
  "Study med." ✓（`emit_numbers.py:110-113`）；"Both intervals exclude zero"（[3.10,7.46]、[0.60,4.80]）✓；
  "difference … same order as the MID"（6.15−3.90 = 2.25 ≈ 2.0）✓；"either side of 4.88" ✓。
- **结果·S6**：shift −2.39，`robustness()` 判 |shift| ≥ MID → 不稳健 ✓；"the interval includes zero" ✓。
- **结果·S1–S9 文字**：S1/S3/S4/S7/S9 shift ≤ 0.13 且 robust ✓；S5 不稳健的原因是"比较数减少 86% > 50%"
  而非 shift（−1.29 < 2.0）——表题已给三条判据，正文 "moved towards zero, and both variants fail" 不算错但
  可点明（见 S3-01 同处）。S8 "lowered the median from 4.70 to 4.00" 为比较级中位数 ✓；S2 n=0 ✓。
- **结果·RQ2/RQ3/RQ4**：A2 最大（75/15）✓；S6 规模带 132/195、4.90 ✓；S1 中位最大 18.60、k=2 ✓；"several
  other cells k<5"（A1=4、A4=2、S3=4）✓；RQ4：`\StudDiffStratified` 2（ST065 硬子集 30 比较、ST048 抽样
  难题 5 比较——**来自不同研究** ✓）；30+5+160=195、1+1+26=28 ✓；"fewer than three studies" 规则见
  `design/plan.md:380` ✓；机制表 8 行复算一致 ✓；H1/H2/H3/H4、对照梯度、δ_base、Pareto/ICAR 均只写
  "未分析"，无梯度措辞 ✓（grep "monoton/diminish" 仅出现在"不能回答是否递减"的否定句里）。
- **结果·成本**：`\RowsR` 70 of `\RowsPrimary` 249（未折叠，正文写 "extracted primary rows"）✓；三指标
  行/研究/中位 ✓；`\RCostMedian` 未被使用 ✓。
- **结果·GRADE 段**：start Moderate、1+1+1+0+2=5、Very Low ✓；不精确性 "excludes zero and narrower than
  four MIDs"（宽 3.30 < 8.0；k=28 ≥ 10）✓；不一致性 "IQR 7.81 > 3×MID；负 4/28=14% < 25%" ✓；
  发表偏倚 "one for … and one for the peer-reviewed/preprint discrepancy" ✓（gap 4.55 ≥ 2.0）；
  "more than twice the MID"（4.55 > 4.0）✓。
- **讨论**：主估计、S6、负研究数、`\StudR`/`\StudRCalls`/`\RCallsMedian`/`\RowsRDerived` 的用法在 4.1 成本段 ✓；
  `\FlowNotRetrieved` 113 of `\FlowSought` 771 ✓；"three subscription databases" ✓；`\BacklogRecords` 2840 ✓；
  sentinel 12/12 与 11 ✓；"spot-checks … drawn but not yet judged"（五个 `*Judged` 宏均 0）✓；
  "batches 17–20 … Qwen4-35B-A3B" 与 `execution-log.md` E-042 一致 ✓；`\IncPreprint` 69 of 136 ✓；
  S8 4.70→4.00 与预印本 +0.15 ✓。

**未发现**"249 行 vs 195 比较"的混用（每处 249 都带 "extracted/primary rows"，每处 195 都带 "comparisons"）；
**未发现** R 被说成"调用次数比"以外的地方（除 S1-01/02）；**未发现**超出已计算范围的陈述。

---

## 4. 手写数字清单（`parts/` 全部；标识符、日期、方案阈值不计）

| 位置 | 手写数字 | 来源 | 判定 |
|---|---|---|---|
| 03:294-295 | PRESS 召回 "48/51 → 51/51" | `search/press-review-round2.md:25,131`（并注明"还没有计入 OpenAlex"） | 相符 |
| 03:281-283 | "recommendations R1–R11; one further recommendation rejected" | `press-review.md` R1–R11；`decision-log.md:18`（D-010 不采用 R12）；`execution-log.md:106`（抽样 100 条宽泛 C 独有记录合格 0 条） | 相符 |
| 03:190-192 | "eight sources … 25 September 2026 … OpenAlex 1 October 2026 … four further sources … 6 December 2026" | `search-log.csv`（7 源 09-25；OpenAlex v3 10-01；Embase/Scopus/WoS/Cochrane 12-06） | 相符 |
| 03:53, 04:63 | "spot-checks of about 10%"、"re-review a 10% random sample … seed 20260925" | `S2_stats.json` arb_spotcheck fraction 0.1 seed 20260925；方案阈值 | 相符（阈值） |
| 04:37 | κ ≥ 0.70 | 方案阈值 | 相符（阈值） |
| 04:54-55 | "rules A-R1 to A-R16 … frozen on 2026-10-02" | `adjudication_rules_v1.md` 含 A-R1…A-R16 | 相符 |
| 04:109 | "a 12-paper audit found identical numeric token counts" | `extraction/extractor_brief.md:74`（抽样 12 篇，2680 vs 2680） | 相符 |
| 04:115-117 | "row-set disagreement 45.9% … plan's 10% … baseline pairing agreed in 97%" | `extraction/reconciliation_brief.md:13,16`；`design/plan.md §9.4` | 相符 |
| 04:125-129（注释） | "median +1.42 pp for 145 recoded rows vs +3.48 pp for 344 non-recoded"（PROVISIONAL 注释，不渲染） | `extraction/reconciliation_brief.md`（未逐字核） | 未逐字核（注释，不进 PDF） |
| 04:132 | "single 21-day author-query window" | `design/plan.md:337`；`protocol_v1.0.md:101` | 相符（方案） |
| 04:175-177 | pilot "34 of 100 … +4.8 to +13.0" | `extraction/extractor_brief.md:46`（batch 01 34/100，+4.8→+13.0） | 相符 |
| 05:50 | RoB "calibrated on 3–5 papers" | `design/plan.md:357`；`rob_calibration_set.csv` 5 篇 | 相符 |
| 05:122 | "4,000 resamples, seed fixed in the protocol" | `estimators.py:20-21` ITERATIONS 4000, SEED 20260923 | 相符 |
| 05:153, 191-192, 204 | 50% 比较数丢失；GRADE 50%/75%、4×MID、k<10 | `estimators.robustness()`；`grade.py` | 相符（阈值） |
| 05:159-160 | "fewer than 10 independent studies … fewer than 70% of rows" | 方案阈值 | 相符（阈值） |
| 06:210, 05:122 | "4,000 resamples" | 同上 | 相符 |
| 06:276, 370 | "Levels with k<5 … descriptive only" | `main_analysis.py:138,154,169` "[k<5，仅描述]" | 相符 |
| 06:362-363 | "fewer than three studies with stratified results → RQ4 downgraded" | `design/plan.md:380` | 相符 |
| 07:105-106; 08:43, 95-96 | "batches 17–20 … Qwen4-35B-A3B"; "batches 1–16 … not documented" | `S3_merged.csv` 批 17–20 为未定稿批；`execution-log.md:557-564`（E-042）；1–16 模型名项目内无记录（README 已承认） | 相符 / 1–16 模型名**找不到来源**（稿件已如实写"not documented"） |
| 08:21 | "Pilot searching and extraction (20–23 September 2026)" | 日期；未核 | 未核（日期） |
| 01:34, 78-79 | "1 January 2022", "6 December 2026", "2022 to December 2026" | `search-log.csv` | 相符 |
| 01:32-33, 78 | "eleven databases" | 7+1+3 | 相符 |

---

## 5. 已核对且无误的要点（摘要）

1. `\Main*`、`\SensOne*`–`\SensNine*`、`\Subg*`（25 个水平）、`\Bench*`、`\EgDistinctPrimary`：独立复算与
   `analysis_provisional.json` 及宏**逐值相同**；主分析 CI [3.00, 6.30] 用同种子自写 bootstrap 精确复现。
2. 流程图主池各框自洽：8654−3631=5023；5023−1708=3315；3315−2544=771；771−113=658；658=548+110；
   548=136+412；412=250+153+5+3+1。补检池：3469→2840→2798→1783→307→131+176；176=170+6；170=15+155。
3. 110 份未定稿 = 批 17–20，均已完成双人评审（9 双人纳入、98 双人排除、3 分歧）；"reviewed but not settled" 对主池成立。
4. `\Inc*` 63/69/4；`\BacklogInc*` 8/7；`\Exdec*` 28/103/3 与 28 项主分析研究一致；`\Gate*` 与 CSV 一致。
5. 成本宏按 `cost_metric_used` 分开：70=16+21+33，10=4+2+4，无研究跨指标；`\RCostMedian` 稿内未用。
6. 所有 κ/校准 κ（12 个宏）自算一致；批 17 的 0.47 最低且为换模型后第一批。
7. `\Supp*`/`\OpenAlexVThree*`/`\Sentinel*`/`\SuppCochraneHits`/`\SuppScopusReported` 与 `summary.json`、`search-log.csv` 一致。
8. 表 tab_primary_studies 28 行、n 合计 195、ΔAcc 列与 R 列逐行复算一致。
9. `\ArmA*`/`\ArmB*` 在表 tab:primary 与两处正文中的"比较级/研究级"用法正确。
10. 手写统计数字（不含方案阈值与日期）14 处：13 处相符，1 处（04 的 PROVISIONAL 注释）未逐字核，0 处不符；另 4 处方案阈值与代码一致。

---

## 6. 未能核实的事项

1. **MedAgentBoard / MedicalAgentsBench 原文结论**（07:52-55）："found the frameworks not superior to the best
   single-agent configuration" 未对照 `documents/` 全文核实（稿内已挂 CITATION-CHECK）；本综述提取数据对 ST065
   为 +5.00（见 S2-04）。
2. **12 篇 sentinel "known to be eligible"**（07:128-129）：只核了 12/12 与 11/12 被检出，未核 `search/sentinel.md`
   中每篇的合格性。
3. **批 17–20 是否两位评审实例都换成 Qwen4-35B-A3B**（07:104-106；04:72-76 有 DATA-TODO）：项目内无记录。
4. **21 条旧分歧的"待仲裁"状态**：`S3_final.csv` 记为 adjudication（10-02），`WRITING_BRIEF`/`README` 又列为
   待 ARB——哪一个是项目口径无法从文件判定（S1-08 已给两种处理）。
5. **去重与各源命中数**（8654/3631/1131 等）：未从 `search/dedup/` 与 raw 文件重数，只核了 `flow_counts`
   的平衡与 `search-log.csv` 的 `records_saved`。
6. **`extraction/reconciliation_brief.md` 的 +1.42/+3.48**（04 注释）：未逐字核（不渲染）。
7. **"the 21-day author-query window … was not exercised"**（04:132-133）：未在日志中找到"未行使"的正面记录。
8. **两篇基准文献（`zhu2505`、`tang2503`）的 BibTeX 条目**是否与 `refs.bib` 一致——引用核验不在本次范围。
