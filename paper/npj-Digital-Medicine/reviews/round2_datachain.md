# 第 2 轮·复现与数据链核查报告（round2_datachain）

> 评审日期 2026-12-15（第 1 轮修订之后）。评审对象：`emit_included_refs.py`、`emit_manuscript_numbers.py` 及其全部输出
> （`numbers.tex`、`numbers_extra.tex`、两个 manifest、`tables/tab_primary_studies.tex`、`figures/per_study_tikz.tex`、
> `figures/per_study_data.csv`、`refs_included*.bib/json`）、`figures/prisma_flow.tex`、`figures/per_study_fig.tex`、
> `main.tex`、`parts/01`、`06`、`07` 的全部量化陈述，以及 `parts/03`–`05` 中与数字宏直接相关的段落。
> 上游：`analysis/flow_counts.py`、`analysis/benchmark_mention_vs_use.py`、`analysis/outputs/*.json|csv`、
> `analysis/lib/*`、`screening/S3/*`、`screening/backlog_2026-12-06/*`、`search/*`、`protocol/*`、`extraction/v2/reconciled/`、
> `gate/G1_summary.md`、`design/plan.md` §9.5。

## 0. 评了什么、没评什么、方法

**评了**：(1) 在 `/tmp/r2dc/` 的项目副本（除 `documents/*.pdf` 与 `.git` 外全量复制，467 MB；`documents/fulltext_pmc/` 与
`extraction/text/` 已复制，供 `benchmark_mention_vs_use.py` 读全文）里完整重跑三步构建链，并与原目录逐字节比较；
(2) 逐段审计 `emit_manuscript_numbers.py` 第 2 轮新增的宏族（按池的 A-012 候选数、已裁定/待裁定分歧、命名未用比例、
逐域偏倚风险、方差可得性、可行性门禁、逐研究 S6 中位数、发表状态），对每个宏**独立复算**（只读脚本放在
`/tmp/r2dc_scripts/`，只用项目的 `lib.dataset.load_reconciled`/`primary_spec` 取行，折叠、中位数、计数、κ、正则全部自写，
未调用生成器里的同名代码）；(3) 图 1、表 5、图 2、表 7/9/10/11 的"正文—表—图—宏—上游"五处比对；(4) 用 `pdftotext` 与
`pdftoppm` 渲染检查粘连、`??`、重叠、截断；(5) 第 1 轮 `round1_factcheck.md` 全部 9 条 S1 的回归核对。

**没评**：参考文献条目与原文的事实一致性（只核了键、作者数、年份、类型的生成逻辑）；MedAgentBoard / MedicalAgentsBench /
Zhu et al. 先行综述的原文结论（未读 `documents/` 全文）；去重前各库原始命中数（只核 `dedup_summary.json` 与
`search-log.csv` 一致）；`parts/02`–`05`、`08` 的非数字内容；`H1–H4`、对照梯度、δ_base、Pareto/ICAR（未计算，稿件未报告）。

**方法**：宏值 vs 复算值；宏名—含义—计算方式逐段读；正文语义 vs `lib/estimators.py`（`summarise`/`collapse_ties`/
`robustness`）、`lib/selection.py`（`primary_spec`/`highest_baseline`）、`analysis/grade.py`、`design/plan.md` §9.5 比对。
所有重跑在 `/tmp/r2dc/paper/npj-Digital-Medicine/` 内进行，原稿件目录未写入任何文件。

**结论概要**：构建链**完全可复现**——10 个生成文件逐字节一致，PDF 仅时间戳/文档 ID 不同；全部 563 个宏
（42 + 521）复算一致；五处数字一致。S1 共 2 条、S2 共 8 条、S3 共 12 条。要紧的问题：(a) 摘要/讨论/结论把主分析与 S6 的
**点估计写成增益的上下界**，与同段给出的 S6 区间 [−1.00, +4.50] 自相矛盾；(b) `main.tex` 草稿状态框在修复第 1 轮 S2-02 时
**旧句未删**，同一组 6 份补检报告既"已评审未定稿"又"尚未双人评审"；(c) 表 5 与图 1 把 28 项主分析研究一律称为
"peer-reviewed"，而稿件自己的数据是 3 项载体未确认（其中 ST063、ST121 还是 3.1 节所说"未经核实的候选"，表中却无标记）。

---

## 1. 构建链复现（任务第 1 项）

副本：`rsync -a --exclude=.git --exclude=.idea --exclude='documents/*.pdf'` 到 `/tmp/r2dc/`；复制后先核对 10 个生成文件 md5 与
原目录一致，再依次运行。原目录文件在评审前后 md5 不变（`/tmp/r2dc_orig_md5.txt`）。

| 步骤 | 命令（在 `/tmp/r2dc/paper/npj-Digital-Medicine/`） | 结果 | 输出与原目录比较 |
|---|---|---|---|
| 1 | `https_proxy=http://127.0.0.1:9 … python3 emit_included_refs.py`（**用死代理屏蔽网络**，验证离线可跑） | 成功，0.28 s；`28 of 28 primary-analysis studies have a reference entry`；无 `! no Crossref record` 行，即所有 URL 都命中缓存 `refs_included_crossref.json` | `refs_included.bib`、`refs_included_meta.json`、`refs_included_crossref.json` 三个文件 **逐字节一致**（md5 c1787486…/44e72b11…/fc53210e…） |
| 2 | `python3 emit_manuscript_numbers.py` | 成功，3.6 s；`写出 42 个宏 -> numbers.tex`、`写出 521 个补充宏 -> numbers_extra.tex`；调用 `flow_counts.py --json`（只读）与 `benchmark_mention_vs_use.py`（只读，读了 658 份全文） | `numbers.tex`、`numbers_extra.tex`、`numbers_manifest.json`、`numbers_extra_manifest.json`、`tables/tab_primary_studies.tex`、`figures/per_study_tikz.tex`、`figures/per_study_data.csv` 七个文件 **逐字节一致** |
| 3a | `latexmk -pdf -interaction=nonstopmode main.tex`（副本保留了 `.fdb_latexmk`） | `Nothing to do`——latexmk 按校验和判断源文件未变（这本身就是一致性的旁证） | — |
| 3b | 删除 `main.aux/.bbl/.blg/.fdb_latexmk/.fls/.log/.out/.pdf` 后重跑 `latexmk` | 成功（pdflatex ×3 + bibtex），exit 0，41 页；日志 0 个 `undefined`、0 个 `Overfull`、0 个 `??`；bibtex 1 个警告（`wang2511` 同时给 volume 与 number，来自 `refs.bib`） | `main.bbl` **逐字节一致**；`main.pdf` 653 649 字节相同、仅 64 字节不同，全部位于 `/CreationDate`、`/ModDate`（14:46:51 → 14:49:57）和由其派生的文档 `/ID`；`pdftotext -layout` 输出 **逐字节一致** |

结论：**构建链逐字节可复现**；`emit_included_refs.py` 不联网即可重跑（缓存完整）；PDF 的差异只来自编译时间戳。
两个生成脚本对上游目录只读（`flow_counts.py` 与 `benchmark_mention_vs_use.py` 只 `open()` 读取与 `print`；
`emit_numbers.py` 的输出路径被重定向到稿件目录；副本运行后 `analysis/`、`screening/`、`protocol/`、`search/` 无新文件）。

注意事项（不影响复现）：`latexmk` 在源文件未变时不会重编，若要验证必须先删 `.fdb_latexmk` 或用 `-g`；
`numbers.tex` 头部注释仍写"traced in analysis/outputs/numbers_manifest.json"，实际清单是本目录的 `numbers_manifest.json`（S3-11）。

---

## 2. 生成器审计：第 2 轮新增部分（任务第 2 项）

独立复算脚本与输出：`/tmp/r2dc_scripts/recompute_screening.py`、`recompute_extraction.py`、`recompute_misc.py`、
`bench_and_fixcmp.py`、`dump_cells.py`、`check_st087.py`、`arms.py`（输出 `/tmp/r2dc_out_*.txt`；关键数字已摘录在下文）。

### 2.1 按池分开的 A-012 候选数 `\NonPublished{Main,Backlog}` / `\PreprintPubCandidates*` / `\PreprintNoVersion*`

- 生成逻辑（`emit_manuscript_numbers.py:255-263`）：读 `screening/S3/preprint_published_check.csv`，按 `pool` 列过滤，
  `hit == "PUBLISHED?"` 计候选、`hit == "none"` 计无版本。
- 复算：该文件 80 行 = main 73 + backlog 7；main：56 none + 17 PUBLISHED?；backlog：6 + 1。
  交叉核对：main 的 73 个 record_id **恰等于** `S3_final.csv` 中 `include=True` 且 `pub_status != published` 的 73 条
  （69 preprint + 4 空白）；backlog 的 7 个恰等于补检 `S3_merged.csv` 纳入且非 published 的 7 条。
- 宏：`\NonPublishedMain`=73、`\PreprintPubCandidatesMain`=17、`\PreprintNoVersionMain`=56；Backlog 7/1/6。**全部一致**，
  第 1 轮 S1-06 已修复。正文 06:83-86 的用法（73 = 17 + 56；7 = 1 + 6）正确。
- 提醒（见 S2-04）：17 个主池候选中有 4 个属于主分析研究——ST063（R02423）、ST005（R02777，为已发表报告 R00258 的预印本姊妹版）、
  ST115（R04747）、ST121（R04775）。

### 2.2 已裁定 / 待裁定分歧 `\Disagreements{Settled,Pending}`、`\CodeConflicts{Settled,Pending}`

- 生成逻辑（L229-240）：`S3_merged.csv` 中 `RA != RB` 为决策分歧，`RA == RB` 且 `RA_code != RB_code` 为理由码冲突；
  record_id 出现在 `S3_final.csv` 即"已裁定"。
- 复算：决策分歧 24 = 已裁定 21 + 待裁 3（待裁 3 条在批 17、18：R01861、R03328、R04695，均为 exclude/include）；
  理由码冲突 43 = 已统一 20 + 待裁 23（批 17–20：6/6/4/7）。与宏一致。
- **口径是否站得住**：站得住，但要说清楚"由谁裁定"。`S3_final.csv` 的 `settled_by` 字段有四种取值：
  `both reviewers agreed` 494、`adjudication` 21、`A-R5 code fix` 20、`full rule sweep (round 2)` 13。21 条分歧全部
  `settled_by=adjudication`，20 条理由码冲突全部 `A-R5 code fix`，即每条"已裁定"记录都有可追溯的处置路径；
  `screening/S3/adjudication_notes.md` 开头写明"S3 裁定记录（ARB）· 21 条决定分歧；**裁定人：执行代理代行 ARB**；日期 2026-10-02"，
  与 `protocol/decision-log.md` D-016（"ARB 职能在本次执行中由 AI 执行代理代行"）一致。因此稿件 04:53-63
  "21 were settled under these rules … The rules were applied by the AI execution agent under the investigator's
  authorisation (D-016)" 是如实的；3 条待裁与 `execution-log.md` E-042"需 ARB 裁定（新增 3 条决定分歧）"一致。
  13 条 `full rule sweep` 记录不在分歧或冲突集合里（它们是双方一致但被全量规则重扫改码的记录），不影响两个宏。
- 口径冲突在**项目文档而非稿件**：`WRITING_BRIEF.md:140` 与本目录 `README.md:74` 仍写"21 条旧分歧 + 43 条理由码冲突待 ARB"，
  与 `S3_final.csv`/`adjudication_notes.md` 矛盾（S3-01）。研究者若尚未逐条确认这 21 条（D-016：研究者为 guarantor），
  稿件 4.3 的"did not adjudicate item by item"已覆盖这一事实。
- 另：`S3_agreement.json` 的 `decision_disagreements`=24、`code_only_conflicts`=43，与新宏自洽。

### 2.3 报告实践宏与 `filled()` 的新规则

- 生成逻辑（L91、L131-134）：`filled()` 把空串、`na/nr/n/a/none/null/nan/-/?` 以及以
  `n/a|nr|none|null|no\b|not\b|unknown|unclear|unreported|-` 开头（不区分大小写）的单元格视为缺失。
- 复算（`dump_cells.py`，249 行主分析）：新规则与旧的"精确匹配"只在 26 个单元格上不同——`sd_or_ci` 23 个
  （ST034 ×7 "NR for the Table 9 accuracy cells"、ST057 ×5 "NR (this table prints no std)"、ST062 ×1、ST074 ×4、ST090 ×6
  "NR per cell; Table 6 reports t-tests…"）与 `seed` 3 个（ST059 ×3 'NR ("randomly selecting 500 unique questions"; no seed given)'）。
  这些单元格**全部是真缺失**（以 NR 开头并附说明），没有一个是"以 not/no 开头却含真实信息"。
- 逐字段取值抽查：`sd_or_ci` 共 20 种取值模式，FILLED 的 13 种都以数字、"mean ± std"、"MAS … SD"、"SD over three trials"、
  "std given"、"median over configurations…" 开头，missing 的 7 种都以 "NR" 开头；`seed` 4 种（NR ×222、"fixed random seeds
  (value not stated)" ×19、"fixed (value NR)" ×5、ST059 的 NR ×3）；`code_url` 14 种（NR 或 https://github.com/…）；
  `cost_source` 3 种（NR / reported / derived-from-architecture）。**新规则没有误判**。
- 复算值：`\StudUncertainty`=11（107 行；ST005 19、ST008 21、ST048 5、ST056 5、ST057 7、ST059 3、ST063 3、ST065 30、
  ST079 4、ST087 4、ST129 6）、`\StudSeedStated`=2（ST005、ST056）、`\StudMultiRun`=9（81 行；单次 56 行、未报告 112 行）、
  `\StudPredPublic`=2（ST008、ST063；24 行）、`\StudCodeUrl`=13、`\StudCostAny`=12（107 行；比 `\StudR`=10 多出 ST008、ST041
  两项有成本信息但算不出比值）。全部与宏一致，与 06:489-501、07:109-115 的数字一致。
- 两点口径提醒（S3-02）：(i) `\StudUncertainty` 里 ST087 的 4 行写的是 "95% Clopper-Pearson CI for QM-ToT"——只有多代理臂、
  没有基线的区间；ST129 的 6 行是"配置中位数 + 箱线图"，既非 SD 也非 CI。按"任一行"口径它们算入；若要求两臂都有离散度，
  为 9 项。(ii) `\StudUncertainty` 在更严的"过半数行满足"口径下仍是 11 项，所以 06:492 "at least one of its primary
  comparisons" 的说明虽必要，但对该宏不改变数值。

### 2.4 命名未用比例：`\BenchNamed*`（当前测量）与 `\GradePubNamed*`（GRADE 时的旧值）

- 生成逻辑：L539-547 以子进程运行 `analysis/benchmark_mention_vs_use.py`，从标准输出抓"范围内基准名的: N"与"X2…: N"；
  L524-529 用正则从 `grade_reconciled.json` 的中文理由里抓 "占 17.4%" 与 "52/298"。
- 复算（`bench_and_fixcmp.py`，自写循环、同一组基准正则、读同一批全文）：已判且有可读全文 658 份（0 份缺文本）；
  提到 ≥1 个范围内基准名 431；其中以 X2 排除 81；18.8%。与宏 `\BenchNamedMention`=431、`\BenchNamedXTwo`=81、
  `\BenchNamedXTwoPct`=18.8 **一致**。（若只算已定稿的 548 份：376 提到、73 条 X2、19.4%——稿件未用此口径。）
- `grade_reconciled.json`：发表偏倚理由 "…占 17.4% ≥ 10%（取 benchmark_mention_vs_use.py 已报告的 52/298）…相差 4.55 ≥ MID"，
  down=2；宏 `\GradePubNamedPct`=17.4、`\GradePubNamedN`=52、`\GradePubNamedD`=298、`\GradePubGap`=4.55 与之一致。
- **正文是否把两者区分清楚**：3.6 节（06:432-436）给当前测量 431/81/18.8%，并按脚本自己的定义改写为"named but not used
  to score a system"、"consistent with selective reporting"（第 1 轮 S1-07 的三条子问题都已改）；表 11（06:484）给
  "Observed at grading: gap 17.4% (52 of 298)"，有"at grading"限定，manifest 也注明 "measured 2026-10-02"。
  两处都如实，但**没有任何一句告诉读者 17.4% 与 18.8% 是同一指标在两个时点/两个语料上的值**，读者会在同一节里看到
  两个不同的比例而无解释（S2-05）。另外 `\GradePubNamed*` 这三个宏现在只被表 11 使用；若将来 `grade.py` 改为读
  `benchmark_mention_vs_use.json`，正则 `占 (\d+(?:\.\d+)%)` 仍能匹配，但 `(\d+)/(\d+)` 抓的是理由里第一个分数，
  理由文本改格式时会静默抓错（继承自第 1 轮的 S3-08 风险，已有 `need()` 兜底）。

### 2.5 偏倚风险宏 `\RobPrimary*`、`\RobPrimD*`、`\RobAll*`、`\RoBUnratedStudies`、`\GradeRiskHighComp*`

- 生成逻辑：L316-323 把 `protocol/rob_final_batch*.csv` 按 `study_id` 合并（后文件覆盖前文件），`rated_all` 只保留
  `study_groups.csv` 里的研究；L650-669 分别在主分析 28 项与全部已评级纳入研究上按 `overall`/`D1..D6` 计数。
- 复算：三个 RoB 文件、134 个 id；`ST131` 不属于任何纳入研究（R04866 并入 ST080 后空出的旧编号），`ST080` 无评级。
  `\RobAllHigh/Some/Low` = 79/52/2（= 133 项已评级），`\RoBHighPct/SomePct/LowPct` = 59.4/39.1/1.5%，
  `\RoBUnratedStudies`=1（ST080），`\RoBRetiredIds`=1（ST131）；`\RobPrimaryHigh/Some/Low/Rated` = 17/11/0/28；
  18 个逐域宏（D1：主分析 low 16/some 4/high 8，全部 64/26/43；D2：6/12/10，34/50/49；D3：0/10/18，3/39/91；
  D4：1/9/18，9/32/92；D5：3/16/9，21/64/48；D6：8/17/3，23/83/27）**全部一致**。
  表 6 题注"D1, D5 and D6 are critical: any rated high makes the overall judgement high"经数据验证：134 项中违反该蕴含关系的为 0。
- `\GradeRiskHighComp`=129/195 = 66%、`\GradeRiskHighCompPct`=66 复算一致（high 研究的未折叠行 149/249 = 59.8% → 60%，
  与 GRADE 理由一致）。06:156-163 的 79/52/2 + 1 未评级、17/11/0、149/249（60%）、129/195（66%）全部对应。
- 口径提醒：(i) `numbers.tex` 的 `\RoBHigh`=80、`\RoBRated`=134（`emit_numbers.py` 数全部行，含 ST131）与
  `numbers_extra.tex` 的 `\RobAllHigh`=79、`\RoBHighPct`=59.4（分母 133）并存；`parts/` 中没有使用 `\RoBHigh/\RoBSome/
  \RoBLow/\RoBRated`（grep 为空），所以稿件无冲突，但两套宏并存有误用风险（S3-03）。(ii) 上游数据：`ST040`、`ST049`
  两项 overall=low 却有域不为 low（不在主分析内，只影响 `\RobAllLow`=2），稿件未定义 overall 的"low"规则，建议核一下（S3-04）。

### 2.6 方差可得性 `\VarRowsItems` / `\VarRowsRepSD` / `\VarRowsAny` / `\VarEgsEligible`

- 生成逻辑（L599-612）：`per_item_available` 为 TRUE 的行；`n_runs ≥ 3` 且 `sd_or_ci` 已填的行；二者并集；
  按评估组统计"≥5 个这样的比较且来自 ≥3 项研究"的组数。
- 复算：27（ST008、ST121）+ 70 − 21（重叠）= 76；最大评估组只有 10 个可算方差的比较且来自 1 项研究，故 `\VarEgsEligible`=0。
  与宏一致。`per_item_available` 取值：TRUE 27、FALSE 184、unclear 38——`truthy_cell` 只认 TRUE，合理。
- 与 `design/plan.md` §9.5 条件③"方差可得（逐题配对计数或 ≥3 次重复运行 SD）"**一致**：逐题结果 ↔ `per_item_available`，
  ≥3 次重复 + SD ↔ `n_runs ≥ 3` + `sd_or_ci`。与条件①（≥5 行、≥3 项研究）合并即 `\VarEgsEligible` 的判据。
- 正文 05:86-93 的定义（"Per-item results were available for 27 … at least three runs with a dispersion measure for 70 …
  76 rows; no evaluation group reached the five such comparisons from three studies"）与宏的计算**一致**。
  注意它用的是 `\VarRowsItems`（27 行，逐题结果）而不是 `\RowsPredPublic`（24 行，公开预测）；两者在 05 与 07:58-60 各用其所，正确。
- 措辞提醒（S3-05）：结果 06:187-188、06:431 写"the paired comparisons carry almost no variances"，而 76/249 = 31% 的行
  其实可算方差，只是不满足评估组门槛；"almost no" 偏重。

### 2.7 `\GateP*`、`\StudPubUnverified`、`\StudStatusBlank`、`\SensSixDrop*`、`\Study*`

- `\GateP*`（L682-690）：正则抓 `gate/G1_summary.md` 的 P1–P5 行。复算：P1 19/25=0.76、P2 14/25=0.56、P3 18/25=0.72、
  P4 6/25=0.24（划掉的 4/25 已被替换）、P5 14/25=0.56；`\GatePapers`=25。与宏一致；03:52-59 的陈述（"closest to its
  threshold was … 0.24 against 0.20"：差 0.04，确为最小）正确。
- `\StudPubUnverified`（L697）：`refs_included_meta.json` 中 `pub_verified=False` 的研究数 = 3（ST079、ST115、ST129）。
  `\StudStatusBlank`（L702）：主分析研究中全部纳入报告 `pub_status` 皆空者 = 3（ST063、ST115、ST121）。
  两组**只有 ST115 重合**，而 04:122-126 与 06:129-132 把两个"3"并列写出，读者会以为是同一组（S2-03）。
- `$^{a}` 标记：表 5 恰好 ST079、ST115、ST129 三行带 `$^{a}$（`tab_primary_studies.tex`），与 `pub_verified=False` 集合
  一一对应。但 `emit_included_refs.py:169-175` 对经 A-012 题名核查找到的 DOI 把 `found` 写成"…; verification pending"
  却保持 `pub_verified=True`（Crossref 记录没有这个键），于是 ST063（NeurIPS 2025）、ST121（AAAI 2026）在 3.1 节属于
  "none of the candidates had yet been verified"的 17 条，在表 5 里却是无标记的会议论文（S2-04）。
- `\SensSixDropN`=15、`\SensSixDropStudies`=2（ST057 12 行、ST063 3 行缺 `acc_strongest_single_agent`，复算一致）；
  `\StudyMedagentboard{N,Median,InSSix}` = 3 / −2.65 / no；`\StudyMedicalagentsbench{N,Median,SSixN,SSixMedian,InSSix}` =
  30 / +5.00 / 30 / −2.80 / yes。复算一致。讨论 07:62-78 的用法正确。

### 2.8 `\xspace` 追加与例外列表

- `numbers.tex`：42 个宏中 41 个以 `\xspace` 结尾，唯一例外 `\ProvisionalBanner`（在 `NO_XSPACE` 中，且 `main.tex`
  不用它，另定义了英文 `\DraftStatusBox`）。`add_xspace_to_numbers_tex` 的正则匹配全部 `\newcommand` 行，复跑后文件逐字节一致。
- `numbers_extra.tex`：521 个宏全部带 `\xspace`。
- `main.tex` 例外 `\xspaceaddexceptions{\% \ensuremath \_ \$ \{ \} \/}`：扫描 `parts/`、`figures/`、`tables/` 中宏后紧跟的
  非字母字符，出现的只有 `\%`（`\MainPctAtMID\%`、`\RowsEgSplitOrSamplingNRPct\%`）与 `$`（`\SrcOpenAlex$^{a}$`、
  `\CalibSTwoKappa$`），均在例外列表或 xspace 默认例外中；未发现宏后紧跟 `{`、`_`、`^`、`~`、`\ensuremath` 的用法。
  `pdftotext` 全文 0 处数字与单词粘连、0 处正负号与单位粘连、0 处双空格。**例外列表够用**。
- 小瑕疵：`\SensFourShift` 由 `pp(0.0, signed=True)` 生成 "+0.00"（表 9 Shift 列可见带正号的零，S3-06）。

---

## 3. 五处一致性（任务第 3 项）

### 3.1 图 1（`figures/prisma_flow.tex`）与 3.1 节、`flow_counts.py`、补检各文件

| 框 | 图 1 宏 → 值 | 正文 3.1 | 上游复算 | 平衡 |
|---|---|---|---|---|
| 主池识别 | `\SrcMainDatabases` 7996 + `\SrcCitations` 658 = `\FlowIdentified` 8654 | 06:26-28 同 | `dedup_summary.json` records_total 8654；per_source 七库之和 7996 + s2_citations 658；`search-log.csv` 七库 09-25 运行与引文检索 658 | ✓ |
| 去重 / 题名 | `\FlowDuplicates` 3631；`\FlowScreened` 5023；`\FlowSOneExcluded` 1708 | 同 | 8654−3631=5023；S1_merged 5023，advance 3315 | ✓ |
| 摘要筛选 | `\FlowSTwoScreened` 3315（含 `\KappaSTwoBMainN` 349 复筛）；`\FlowSTwoExcluded` 2544 | 同 | S2_final 3315；**S2b 的 349 条是 S2_final 的子集**（复算 overlap 349）；3315−2544=771 | ✓ |
| 全文 | `\FlowSought` 771；`\FlowNotRetrieved` 113；`\FlowAssessed` 658 | 同 | fulltext_index 771；未持有 113 | ✓ |
| 已定稿 / 排除 / 未定稿 | `\FlowDecided` 548；`\FlowExcludedReports` 412（X1 250、X2 153、X7 5、X5 3、X6 1）；`\FlowPendingDecisions` 110 | 06:33-43 同 | S3_final 548 行；排除码 250+153+5+3+1=412；110 = 批 17–20（98 双人排除、9 双人纳入、3 分歧） | 658 = 548 + 110；548 = 136 + 412 ✓ |
| 纳入 | `\FlowIncludedReports` 136；`\FlowIncludedStudies` 134；63/69/4 | 06:77-80 同 | pub_status 63/69/'' 4；study_groups 134 项 | 63+69+4=136 ✓ |
| 补检识别 | `\SuppRouteIdentified` 11540 = `\SrcOpenAlex` 5568 + `\SuppExportedTotal` 5972（Embase 1574 + Scopus 2722 + WoS 1676）；Cochrane 56 | 06:45-62 同 | `summary.json`：embase 1519 + embase_trials 55 = 1574；scopus 2722（日志报告 2734、导出 2722）；wos 1676；openalex_v3 5568 | 5568+5972=11540 ✓ |
| 补检去重 | `\SuppRouteRemoved` 8700；`\BacklogRecords` 2840 | 同 | 11540−2840=8700 | ✓ |
| 补检 S1/S2 | `\BacklogCarriedOver` 42；`\BacklogScreened` 2798；排除 1015；`\BacklogSTwoScreened` 1783；排除 1476 | 同 | `near_matches_decisions.csv` same_report_carry_over 42（另 8 条 screen）；2840−42=2798；S1_merged 2798→1783；S2 1783→307 | ✓ |
| 补检全文 | `\BacklogSought` 307；`\BacklogNotRetrieved` 131；`\BacklogAssessed` 176；`\BacklogDecided` 170；15 纳入 / 155 排除；`\BacklogPendingDecisions` 6 | 06:57-60 同 | fulltext_index：no_open_route 102 + failed 29 = 131；manual 94 + downloaded 80 + already_present 2 = 176；S3_merged 170；排除码 X1 76、X2 40、X7 31、X6 1、X5 1、空 6 = 155 | 307=131+176；176=170+6；170=15+155 ✓ |
| 补检纳入 | 15 = 已发表 8 + 预印本 7 | 同 | S3_merged pub_status | ✓ |

- `pool_summary.json` items_in：supplement 1341 + openalex 2128 = `\BacklogItemsIn` 3469；1341 = new 1109 + openalex_v3_only 232 = `\SuppNewClusters`；2009 = `\SuppAlreadyInPool`；3350 = `\SuppUniqueClusters`；2128 = `\OpenAlexVThreeNew`。全部一致。
- 图 1 末框"Primary analysis: \MainK\ peer-reviewed studies, \MainN\ matched comparisons"——数字对，措辞见 S2-01。
- κ：自算 S1 主池 0.8835、补检 0.8516、S2b 0.9525、补检 S2 0.9191；S3 0.9041（`S3_agreement.json`），批范围 0.472（批 17）–1.00；与 `\Kappa*` 宏一致。

### 3.2 表 5（`tables/tab_primary_studies.tex`）与 `extraction/v2/reconciled/`、`refs_included.bib`、`refs_included_meta.json`

- **每一行**：用自写折叠逻辑复算 28 项研究的 n 与中位数（`recompute_extraction.py` 输出），与表 5 的 n 列、ΔAcc 列**逐行相同**（例：ST059 3/+33.17，ST063 3/−2.65，ST065 30/+5.00，ST121 6/+2.55，ST128 2/−1.05，ST130 1/+10.16）；n 合计 195；负中位数 4 项（ST026、ST063、ST128、ST129）= `\MainNegStudies`。
- RoB 列：High 17 行 = `\RobPrimaryHigh`（ST005、008、022、026、044、048、056、057、059、063、065、074、079、087、090、104、129），Some concerns 11 行 = `\RobPrimarySome`；无 Low。
- R 列：calls 中位数 ST005 5.0、ST057 1.6、ST062 1.6、ST079 1.2；US\$：ST059 0.94、ST063 1.44、ST074 1.41、ST090 1.34；tok：ST115 0.94、ST121 12.27；其余 NR。与复算一致，且与 `\StudRCalls/Usd/Tokens`=4/4/2 对应（第 1 轮 S3-09 已修：有美元/token 数据的研究不再显示 NR）。
- 规模带/代理档/基准族列与复算一致（ST090 的 eg_id 同时含 "MedQA" 与 "medqa" 两种写法，生成器经 `BENCHMARKS` 映射后合并为 MedQA；基准族计数 MedQA 127 = 119 + 8、MedMCQA 33、MMLU-med 35 = 30 + 5，合计 195 ✓）。
- **引用键**：28 行引用 `st001…st130` 共 28 个键；`refs_included.bib` 恰有这 28 个 `@` 条目，键集合相等；`refs_included_meta.json` 的 28 个研究各对应一键（meta 用大写 ST 号、bib 用小写）；`parts/`+`tables/`+`figures/` 引用的全部键均在 `refs.bib` 或 `refs_included.bib` 中（缺失 0 个）；`refs.bib` 有 6 条从未被引用（S3-10）。
- **`$^{a}$ 标记**：恰为 ST079、ST115、ST129 三行 = meta 中 `pub_verified=False` 的集合 ✓。但见 S2-04（ST063、ST121 的问题）。
- 瑕疵：ST087 的 Crossref 记录只有一位作者（Yang, Zongxian），表 5 写成 "Yang et al. (2026)"（S2-06）；ST090/ST097/ST099 的 Crossref 类型是 `book-chapter`（LNCS），`entry_for()` 把它落到 `@article` + `journal={Lecture Notes in Computer Science}`，年份按 published-print 取 2027（在线 2026-07）（S2-07）。

### 3.3 图 2（`figures/per_study_tikz.tex`、`per_study_data.csv`）

- `per_study_data.csv` 28 行的 `median_primary_pp` 与表 5 的 ΔAcc 列为同一数值的 4 位有效数字/两位小数（ST056 2.365 → +2.37；ST104 12.95 → +12.95），**逐行相同**；`n_primary` 同表 5。
- `median_s6_pp` 列：用 `lib.selection.highest_baseline` 取行 + 自写折叠复算，26 项有值、ST057/ST063 为空，逐行相同（例：ST065 −2.8 = `\StudyMedicalagentsbenchSSixMedian` −2.80；ST041 +18.45；ST099 −3.3；ST128 −21.45）；S6 的 180 个比较中位数 = 2.00、研究级中位数 = 2.49，与 `analysis_provisional.json` 的 S6（k=26、n=180、median 2.0、study_median 2.49）一致。
- TikZ：行序按主分析中位数降序（ST059 33.17 … ST063 −2.65；ST002 与 ST065 同为 5 时按编号）✓；轴 −12 至 20；**轴外标注恰两处**——ST059 的 "+33.2"（主分析 33.17 > 20，箭头自 S6 菱形 10.5 向右）与 ST128 的 "−21.4"（S6 −21.45 < −12，箭头自主分析点 −1.05 向左），数值正确；无 S6 的空心圆两处（ST057、ST063）；图例三项（实心圆、浅菱形、空心圆）与题注一致；中位数刻度 "4.7"（深）与 "2.0"（浅）= `\MainMedian` 与 `\SensSixMedian` ✓（S6 刻度与 MID 竖线重合于 2.0，题注未说明，S3-12）。
- 渲染（`pdftoppm` 300 dpi 局部放大）：菱形/圆点/连线/箭头/标注无重叠、无截断；"ST057 Kim 2024"、"ST063 Zhu 2025" 行右缘的空心圆清晰。

### 3.4 表 7、表 9、表 10、表 11 与 `analysis_provisional.json`、`grade_reconciled.json`

- **表 7（亚组）**：22 个水平（规模 5、代理 6、机制 8、难度 3）的 k/n/中位数/CI 全部与 JSON 相同（`bench_and_fixcmp.py`：0 处不符；半进位规则下 3.595→+3.60、3.795→+3.80、3.515→+3.52）；SB5 行为 0/0/--/--（第 1 轮 S3-03 已修）；CI 只在 k≥5 的水平显示，与题注一致；A2 最大 75/15、SB6 132/195、SB1 18.60（k=2）与 06:281-291 一致。
- **表 9（敏感性）**：S1–S9 的 k/n/中位数/CI/Shift/Robust 与 JSON 相同；Shift 为研究级中位数的变化（`robustness()`：|shift|≥MID、方向反转、比较数丢失 >50%），题注定义与代码一致；S5 不稳健的原因是丢失 86% 比较、S6 是 |−2.39| ≥ 2.0，06:393-397 的叙述正确；S4 的 Shift 显示 "+0.00"（S3-06）；`\SensRobustCount/NotRobustCount/ComputableCount` = 6/2/8 ✓。
- **表 10（SoF）**：主分析 +4.70 [+3.00, +6.30]、74%、(28, 195)、Very Low；S6 +2.00 [−1.00, +4.50] (26, 180)；R：calls 4.00（4 项）、tokens 1.16（2 项）、monetary 1.28（4 项）——与宏一致。
- **表 11（GRADE）**：`grade_reconciled.json` start=Moderate、total_down=5、final=Very Low；偏倚风险 149/249=60% → −1；不一致性 4/28=14%、IQR 7.81 > 6.0 → −1；间接性 evidence-map 12% → −1；不精确性 CI 不含 0、宽 3.30 < 8.0、k=28 → −0；发表偏倚 17.4%（52/298）≥10% → −1，+4.70 vs +0.15 相差 4.55 ≥ MID → −1。表 11 每格与 JSON 一致；题注"Three MIDs equal 6.0 pp and four MIDs 8.0 pp"✓；06:448 "Four of the five dimensions" ✓。

### 3.5 摘要、结果、讨论对同一量的表述

| 量 | 摘要 A / B | 结果 | 讨论 / 结论 | 判定 |
|---|---|---|---|---|
| 主分析 +4.70 [+3.00, +6.30]，74%，6/8 稳健 | 01:59-63 / 01:97-98 | 06:213-221 | 07:21-26、07:206-208 | ✓ |
| S6 +2.00 [−1.00, +4.50]，26 项，含零 | 01:64-66 / 01:98-100 | 06:223-232 | 07:27-32、07:209-211 | 数字 ✓；"bound from above and below" 见 S1-01 |
| 4 项研究级中位为负 | — | 06:219-221 | 07:27 | ✓ |
| 成本：10 项任一指标、4 项 calls、中位 4.00 | 01:66-67 / 01:101-102 | 06:344-353 | 07:48-51 | ✓ |
| 报告实践 12/10/11/9/2/13/2 | — | 06:493-499 | 07:109-111（11/9/2）、07:189-190（12/9/2） | ✓ |
| 预印本 69/136；S8 4.00；预印本 +0.15 vs 发表 +4.70 | — | 06:77-78、06:397-398、06:436-438 | 07:169-173 | ✓ |
| 待裁 3 / 23；未定稿 110；补检 170/176 | 01:54-57（110、6、15） | 06:33-38、06:58-60、06:71-75 | 07:140-145 | ✓ |
| 未确认载体 3 项 | — | 06:130-132 | 07:156-157 | ✓（但与图 1/摘要"peer-reviewed"并列，S2-01） |
| ST063 −2.65（3）、ST065 +5.00→−2.80（30） | — | 表 5/图 2 | 07:64-72 | ✓ |
| 113/771 未获取；κ 0.47–1.00；sentinel 12/11；Cochrane 56 | 01:39-40（Cochrane） | 06:31-32、06:68-69、06:61 | 07:132、07:147、07:163-166 | ✓ |

---

## 4. 渲染检查（任务第 4 项）

- `pdftotext`（raw 与 layout）：0 处 "？?"；0 处数字与单词粘连（如 "136reports"）；0 处正负号与单位粘连；0 处双空格；`main.log` 0 个 `undefined`/`multiply defined`、0 个 `Overfull`，41 个 `Underfull \vbox`（页底留白）。
- 逐页渲染检查了 p1（状态框）、p20（图 1）、p21（表 2 边界表）、p23（表 5，200 dpi 分条放大）、p24（图 2，300 dpi 放大图例与下半部）、p25（表 6）、p29（表 9）、p30（表 10/11）：无重叠、无截断、无超出页面；横排表 5 与横排图 1 旋转正确、文字在框内换行。
- 版面（S3-09）：p20 图 1、p24 图 2 各占整页且下半页空白；p30 正文在 "4.1 Principal findings" 第一段后提前结束、下方约 40% 空白，内容转到 p31。

---

## 5. 发现清单

### S1 — 必须改

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S1-01 | S1 | `parts/01_title_abstract.tex:75`、`:100`（摘要 A/B）；`parts/06_results.tex:239-241`；`parts/07_discussion.tex:34-42`、`:211` | "The two estimates **bound the gain from above and below**" / "The gain … therefore **lies between** +2.00 and +4.70 pp"。把两个**点估计**当作真增益的上下界：S6 的区间是 [−1.00, +4.50]（同一段刚说"includes zero"），其点估计 2.00 不是任何意义的下界；两个估计的证据集也不同（28 项/195 比较 vs 26 项/180 比较，S6 剔除了 ST057、ST063）。属过度声明，且与同段给出的区间自相矛盾。 | `numbers_extra.tex:300-310`：SensSixMedian +2.00、SensSixCIlo −1.00、SensSixCIhi +4.50、SensSixK 26、SensSixN 180、SensSixDropStudies 2；`analysis_provisional.json` S6 同；复算同。 | 摘要/结论改为 "the point estimates range from +2.00 (interval −1.00 to +4.50) to +4.70 (3.00 to 6.30) depending on the comparator rule; neither is a statistical bound"；结果/讨论保留"can be read as upper/lower bound"的定性说法，但把"lies between +2.00 and +4.70"改为"the two point estimates fall between …, and the S6 interval does not exclude a loss"。 |
| S1-02 | S1 | `main.tex:39-40`（草稿状态框，PDF 第 1 页） | "(\FlowPendingDecisions\ main-arm and \BacklogPendingDecisions\ supplementary-arm reports **reviewed but not settled**; \BacklogPendingDecisions\ supplementary-arm reports with full text in hand **not yet dual-reviewed**)"——同一组 6 份补检报告既"已评审未定稿"又"尚未双人评审"，自相矛盾；"reviewed but not settled" 对补检 6 份为假。第 1 轮 S2-02 的修复把新句加了进去、旧句未删。 | `emit_manuscript_numbers.py:414-415`（BacklogPendingDecisions = 持有全文 − 已双人评审，"not yet dual-reviewed"）；`backlog_2026-12-06/S3/S3_merged.csv` 170 行、`fulltext_index.csv` 持有 176；`06_results.tex:58-60`、摘要 A `01:56` 写法正确。 | 改为 "(\FlowPendingDecisions\ main-arm reports reviewed but not settled; \BacklogPendingDecisions\ supplementary-arm reports with full text in hand not yet dual-reviewed)"。 |

### S2 — 应改

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S2-01 | S2 | `figures/prisma_flow.tex:58`；`parts/01_title_abstract.tex:59`、`:96`；`parts/06_results.tex:88` | 图 1 末框 "Primary analysis: \MainK\ **peer-reviewed** studies"、摘要 "\MainK\ peer-reviewed studies contributed…"、3.1 "admitted only peer-reviewed studies from the outset"——一律称 28 项为同行评审，而稿件自己的数据是 `\StudPubUnverified`=3（ST079、ST115、ST129，所持全文为 arXiv 版），3.2（06:129-132）与 4.3（07:156-157）也这么说。 | `refs_included_meta.json` pub_verified=False：ST079、ST115、ST129；表 5 三行带 `$^{a}$`；`\StudPubUnverified`=3（`numbers_extra.tex:357`）。 | 图 1 "28 studies recorded as peer-reviewed (3 unverified)"；摘要 "28 studies recorded as peer-reviewed"；06:88 加括注 "(three of them with the venue still unverified, see 3.2)"。 |
| S2-02 | S2 | `parts/01_title_abstract.tex:46` | 摘要 A 的 Methods："Eligible studies … reported a single-agent baseline within the same study, **and were peer-reviewed**"。按冻结方案 IN6/IN7（03:98-99），预印本在证据不可替代时可纳入，主池 136 份纳入中 69 份是预印本（`\IncPreprint`）；A-012 把标准改为仅同行评审但"尚未应用"（摘要自己下一句也说）。该句描述的是未执行的标准。 | `parts/03_methods_a.tex:98-99`（IN6、IN7 表）；`numbers_extra.tex:126` IncPreprint 69。 | 改为 "…reported a single-agent baseline within the same study; publication status was recorded and, under an amendment not yet applied, only peer-reviewed studies are eligible"。 |
| S2-03 | S2 | `parts/04_methods_b.tex:122-126`；`parts/06_results.tex:129-132` | "The publication status is blank in the screening register for \StudStatusBlank\ (3) of the primary studies, and for \StudPubUnverified\ (3) primary studies a peer-reviewed venue could not yet be confirmed"——两个"3"并列，读者会以为是同一组；实际 `\StudStatusBlank`={ST063, ST115, ST121}，`\StudPubUnverified`={ST079, ST115, ST129}，只有 ST115 重合。 | 复算（`recompute_screening.py` §4）；`emit_manuscript_numbers.py:697-703`。 | 加半句 "(one study is in both groups)"，或在表 5 对 status-blank 的 ST063、ST121 加另一标记。 |
| S2-04 | S2 | `tables/tab_primary_studies.tex`（ST063、ST121 行）；`parts/06_results.tex:83-87` vs 表 5；`emit_included_refs.py:169-175`、`:229-230` | 3.1 说 17 个候选 "none of the candidates had yet been verified against the publisher's record"，其中 4 个属主分析研究：ST063（R02423）、ST121（R04775）、ST115（R04747）、ST005（R02777）。ST115 带 `$^{a}$`，但 ST063、ST121 在表 5 被引为 NeurIPS 2025 / AAAI 2026 且无标记——因为经 A-012 题名核查找到 DOI 时 `found` 写成"…; verification pending"而 `pub_verified` 保持默认 True（Crossref 记录无此键）。meta 文件内部不一致（"pending" 但 verified=True）。 | `refs_included_meta.json` ST063/ST121 的 `found` 字段含 "verification pending"，`pub_verified` 为 True；`preprint_published_check.csv` main/PUBLISHED? 的 17 条映射到研究（复算输出）。 | 生成器对 A-012 路径找到的记录设置 `pub_verified=False`（或新增 `a012_candidate=True` 并在表 5 用另一种上标）；或 3.1 改为 "none of the candidates had been verified, although for two a Crossref record of the published version was found (cited in Table 5)"。 |
| S2-05 | S2 | `parts/06_results.tex:432-436`（3.6）与 `:484`（表 11） | 3.6 给当前测量 431/81/18.8%，表 11 给 "Observed at grading: gap 17.4% (52 of 298)"。两处都如实、都有限定词，但没有一句话说明它们是同一指标在 2026-10-02（548 份已定稿时）与现在（658 份）两个时点的值、以及为何降级不变。 | `\GradePubNamed*` 来源注释 "measured 2026-10-02"（`numbers_extra.tex:115-117`）；`\BenchNamedXTwoPct`=18.8（`:44`）；复算 81/431=18.8%、73/376=19.4%（仅 548 份）。 | 表 11 该格改为 "Observed at grading (2 October, 548 settled reports): 17.4%; current measurement 18.8% (Section 3.6); both exceed 10%"。 |
| S2-06 | S2 | `tables/tab_primary_studies.tex:24`（ST087）；`figures/per_study_tikz.tex:46`（"ST087 Yang 2026" 无碍）；`emit_manuscript_numbers.py:744` | ST087 的 Crossref 记录只有一位作者（Yang, Zongxian；`refs_included.bib:193-201`），表 5 却写 "Yang **et al.** (2026)"；生成器对所有研究一律写 "{first} et al."。ST001、ST048 为两位作者，"et al." 亦可商榷（Springer Nature 惯例两位作者写 "A and B"）。 | `refs_included_meta.json` ST087 n_authors=1；ST001、ST048 n_authors=2。 | 生成器按 `n_authors` 分支：1 位写 "Yang (2026)"，2 位写 "A and B (年)"。 |
| S2-07 | S2 | `refs_included.bib:203-232`（st090、st097、st099）；`emit_included_refs.py:124-129`、`:105-110` | 三条 LNCS 章节的 Crossref 类型是 `book-chapter`，`entry_for()` 只识别 `proceedings-article` 与 `posted-content`，其余一律 `@article` + `journal={Lecture Notes in Computer Science}`，参考文献表会把会议/专著章节印成期刊论文；年份取 `published-print` 优先，ST097、ST099 印成 2027（在线 2026-07，稿件写于 2026-12），与筛选登记的 year 2026 不一致。 | `refs_included_crossref.json` 三条 type=book-chapter，online 2026-07-12/19、print 2027。 | `book-chapter` → `@incollection`（booktitle=章节所在卷名，Crossref `container-title` 若只是丛书名则需补卷名）；年份改为优先 `published-online`，或在表 5/图 2 统一注明"年份取出版年版"。 |
| S2-08 | S2 | `parts/03_methods_a.tex:162-164`；表 `tab:sources`（`:195`） | "OpenAlex could not be searched that day because its API quota was exhausted, and **was searched once, on 1 October 2026**"。`search/search-log.csv` 记录 OpenAlex 在 2026-09-25 有两次 dev 运行（openalex_v1：1 273 条；openalex_v2：3 690 条），10-01 的 v3 运行 5 568 条；执行日志说明 09-25 当天额度耗尽、v3 未执行。"searched once" 与日志不符，PRISMA-S 要求报告每个源的每次运行。 | `search/search-log.csv` run_id `openalex_dev_20260925T025126`、`…T025901`、`openalex_dev_20261001T155202`；`protocol/execution-log.md:37,43-44,156,186`。 | 改为 "Two exploratory OpenAlex runs on 25 September (strategies v1/v2, 1 273 and 3 690 records) were superseded before de-duplication; the frozen v3 strategy was run once, on 1 October 2026, after the daily quota had reset"，并在表 1 加脚注。 |

### S3 — 建议

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S3-01 | S3 | `README.md:74`；`WRITING_BRIEF.md:140` | 项目文档仍写"24 条决策分歧 + 43 条理由码冲突待仲裁"/"21 条旧分歧 + 43 条理由码冲突待 ARB"，与 `S3_final.csv`（21 条 adjudication、20 条 A-R5）和 `adjudication_notes.md`（执行代理代行 ARB，2026-10-02）矛盾；稿件已按数据写，文档未更新。 | §2.2。 | 更新两处为"3 条分歧 + 23 条理由码冲突待裁；21 + 20 已由执行代理依 A-R 规则裁定，待研究者作为 guarantor 确认"。 |
| S3-02 | S3 | `emit_manuscript_numbers.py:587-589`；`parts/06_results.tex:495` | `\StudUncertainty` 的"任一行"口径把 ST087（仅 QM-ToT 一臂的 Clopper-Pearson CI，4 行）与 ST129（配置中位数 + 箱线图，6 行）算作"reported a standard deviation or confidence interval"。 | `dump_cells.py` 输出的 sd_or_ci 全部取值。 | 脚注说明 "for ST087 the interval covers the multi-agent arm only; for ST129 only distribution plots are given"，或把这两项排除后报告 9。 |
| S3-03 | S3 | `numbers.tex:42-44` vs `numbers_extra.tex:177-181`、`:200-202` | 两套偏倚风险宏并存：`\RoBHigh`=80/`\RoBRated`=134（`emit_numbers.py`，含已作废的 ST131）与 `\RobAllHigh`=79/`\RoBHighPct`=59.4（分母 133）。稿内只用后者，但误用即矛盾。 | §2.5。 | 在 `numbers.tex` 头部注明"superseded by `\RobAll*`"，或让 `emit_numbers.py` 也按 `study_groups.csv` 过滤。 |
| S3-04 | S3 | 上游 `protocol/rob_final_batch*.csv` | ST040、ST049 的 overall=low 却有域为 some concerns；稿件题注只定义了"critical 域 high ⇒ overall high"，未定义 low 的规则。不影响主分析（`\RobPrimaryLow`=0），只影响 `\RobAllLow`=2。 | `check_st087.py` 输出。 | 核对两项的 overall 判定，或在方法里写出 overall=low 的条件。 |
| S3-05 | S3 | `parts/06_results.tex:187-188`、`:431` | "the paired comparisons carry almost no variances"——实际 76/249 行（31%）可算方差，只是没有评估组达到合并门槛。 | `\VarRowsAny`=76；05:86-93 的精确表述。 | 改为 "too few comparisons per evaluation group carry a variance (Section 2.10)"。 |
| S3-06 | S3 | `emit_manuscript_numbers.py:113-124`；`numbers_extra.tex:268`；表 9 | `pp(0.0, signed=True)` 产生 "+0.00"（S4 的 Shift），表中可见带正号的零。 | 表 9 渲染（p29）。 | `pp()` 对 `d == 0` 返回 "0.00"。 |
| S3-07 | S3 | `parts/06_results.tex:434-435` | "were excluded because they report no medical examination multiple-choice task: the benchmark is named but **not used to score a system**"——X2 的定义是"有医学任务但不是考试式选择题"，脚本注释也说该比例衡量"基准名出现 vs 真正用它做选择题评测"的落差；论文可能以非选择题形式用了该基准。 | `analysis/benchmark_mention_vs_use.py:79-80`。 | 改为 "named but not used as an examination-style multiple-choice evaluation"。 |
| S3-08 | S3 | `figures/prisma_flow.tex:23-26` | 图 1 把七个数据库与引文检索的记录合并后再去重（8654 → 3631 → 5023），与 PRISMA 2020 模板把"其他来源"单列、各自报告去重数的布局不同。去重确实在并集上做的（`dedup_summary.json`），数字无误，但期刊/PRISMA 核对者可能要求按模板分列。 | `search/dedup/dev_v3_no_openalex/dedup_summary.json`。 | 在题注说明 "database and citation-search records were de-duplicated together"。 |
| S3-09 | S3 | PDF p20、p24、p30 | 图 1、图 2 各占整页且下半页空白；p30 正文在 4.1 首段后提前结束。`main.log` 41 个 `Underfull \vbox`。 | 渲染图 `/tmp/r2dc_png/`。 | 图 1 的 TikZ 高度可缩小；图 2 改 `[t]` 让正文跟随；检查 p30 的分页原因。 |
| S3-10 | S3 | `refs.bib`；`main.tex:32` | `refs.bib` 中 elshaer2510、kim2404、martinez2603、shang2505、wang2505、wang2603 六条从未被引用；`numbers.tex` 的 `\ProvisionalBanner` 已被 `\DraftStatusBox` 取代但仍生成。 | 引用扫描（§3.2）。 | 删除或 `\nocite` 决定去留；生成器把 `ProvisionalBanner` 移入 `NO_XSPACE` 时顺手删除。 |
| S3-11 | S3 | `numbers.tex:2`；`README.md:82` | `numbers.tex` 头注释写 "traced in analysis/outputs/numbers_manifest.json"，实际清单是本目录 `numbers_manifest.json`；`README.md:82` 仍写"图 1–5 均为占位框"，而图 1、图 2 已实现。 | 文件内容。 | 改注释与 README。 |
| S3-12 | S3 | `figures/per_study_fig.tex:42-44` | S6 的中位数刻度（2.0）与 MID 竖线重合，图例只说"darker line marks the MID"，读者看不出浅色刻度在哪里。 | `per_study_tikz.tex:126-127`（刻度 x 相同）。 | 题注加 "the S6 tick coincides with the MID line because the S6 median equals 2.0 pp"。 |

---

## 6. 回归核对：第 1 轮 `round1_factcheck.md` 的 S1 条目

| 第 1 轮 ID | 问题（摘要） | 现状（文件:行） | 判定 |
|---|---|---|---|
| S1-01 | 摘要 B 把 `\StudR`=10 说成 call ratio | 摘要 B `01:101-102` "a cost ratio was available for only \StudR\ studies"；摘要 A `01:66-67` "…for \StudR\ studies, expressed in LLM calls for \StudRCalls" | **已修复** |
| S1-02 | 06 报告实践段同上 | `06:493-495` "for \StudR\ of them could a cost ratio be computed (LLM calls for \StudRCalls)"；段首 `06:492-493` 加了"任一行"口径说明 | **已修复** |
| S1-03 | 讨论把 S6 点估计误写为"区间上界接近 MID" | `07:29-31` "That interval includes zero, and it also includes gains above the MID; its point estimate equals the MID"；`06:229` 同 | **已修复**（但新加的"上界/下界"框架引入 S1-01） |
| S1-04 | `\StudUncertainty` 15 → 实际 11（NR 开头单元格误判） | `filled()` 改为前缀规则（`emit_manuscript_numbers.py:131-134`）；宏 11，行 107；`06:495`、`07:110` 用宏；复算 11 | **已修复**（口径残留见 S3-02） |
| S1-05 | `\StudSeedStated` 3 → 实际 2 | 同上修复；宏 2（ST005、ST056）；`06:497`、`07:111`；复算 2 | **已修复** |
| S1-06 | `\NonPublishedIncluded` 80 未按池过滤（主池应为 73） | 宏拆为 `NonPublished{Main,Backlog}` 73/7、`PreprintPubCandidates{Main,Backlog}` 17/1、`PreprintNoVersion{Main,Backlog}` 56/6；`06:83-86` 按池陈述；复算一致 | **已修复** |
| S1-07 | 52/298 分母标签错、数值陈旧、解释过度 | `06:432-436` 改用 `\BenchNamed*` 431/81/18.8%（当前脚本输出），分母描述为"screened main-arm reports with readable full text that name an in-scope benchmark"，解释降为 "consistent with selective reporting"；旧值只在表 11 以 "Observed at grading" 出现 | **已修复**（两值并列未加说明，见 S2-05） |
| S1-08 | "24 + 43 待仲裁"与 S3_final 的已裁定状态矛盾 | 新增 `Disagreements{Settled,Pending}` 21/3、`CodeConflicts{Settled,Pending}` 20/23；`04:58-63`、`06:71-75`、`07:140-142` 三处改写；口径"出现在 S3_final 即已裁定"经 `settled_by` 与 `adjudication_notes.md`（执行代理代行 ARB，2026-10-02）核实站得住 | **已修复**（项目文档未同步，S3-01） |
| S1-09 | 摘要/讨论"with the researcher arbitrating"违反 D-016 | 摘要 A `01:41-43` "settled under written adjudication rules applied by an AI execution agent on the author's authorisation"；`07:126-130` "…by an AI execution agent acting on the investigator's explicit authorisation (D-016); the investigator is arbiter of record and guarantor but did not adjudicate item by item" | **已修复** |

第 1 轮 S2/S3 的顺带核对：S2-01（Matching 行）已加；S2-02（状态框）**修复有误**——新句加入、旧句未删（本轮 S1-02）；S2-03（134/134）
已改为 79/52/2 + 1 未评级；S2-04、S2-05、S2-06、S2-07 已按建议改写；S3-01 文本改用 `ShiftAbs`、S3-02 "Four of the five"、
S3-03 SB5 行、S3-04 `BacklogExclUncoded`=6、S3-05、S3-06、S3-07、S3-08（`need()` 显式报错）、S3-09 均已落实。

---

## 7. 已核对且无误的要点

1. **构建链**：三步在 `/tmp/r2dc` 副本重跑成功；`refs_included.*`（离线）、`numbers.tex`、`numbers_extra.tex`、两个 manifest、
   表 5、图 2 数据与 TikZ 共 10 个文件与原目录逐字节一致；PDF 只有时间戳/文档 ID 不同，`pdftotext` 输出一致。
2. **全部 563 个宏**复算一致：`\Main*`（k 28、n 195、+4.70、+1.72/+9.53、+4.88、[+3.00, +6.30]、30 负行、4 负研究、145=74%）；
   `\SensOne*`–`\SensNine*`（含 Shift、ShiftAbs、Robust，6/2/8）；`\Subg*` 22 个水平；`\ArmA*`/`\ArmB*`（EA 28/186/+5.80/+6.15/3/75%，
   EB 27/160/+2.45/+3.90/7/52%，用 EA/EB 原始批次文件复算）；12 个 κ 与 3 个校准 κ；`\Flow*`、`\Backlog*`、`\Supp*`、`\Src*`、
   `\Cit*`、`\Sentinel*`；`\Inc*` 63/69/4、`\BacklogInc*` 8/7；`\Exdec*`/`\Gate*`（67+19+6+2+4+1+4=103）；成本族 70=16+21+33、
   10=4+2+4、中位 1.28/1.16/4.00、19 条推算行全为 ST005 的 calls；报告实践族；`\Var*` 27/70/76/0；`\Rob*` 全部 30 个；
   `\Grade*`；`\GateP*`；`\Amendments*` 17=11+6；`\Disagree*`/`\CodeConflict*`；`\NonPublished*`/`\Preprint*`；`\BenchNamed*`；
   以及 `numbers.tex` 的 `\Reconciled`=56（`reconciled/ST*.csv` 文件数）、`\ExtractionRows`=7299（EA 4460 + EB 2839）、
   `\ExtractionTarget`=136、`\StudiesTotal`=134、`\MID`=2.0；`\Spot*`（171/235/20/102/148，判定 0）；`\Sentinel*` 12/12/11；
   `\Cit*`（日志 notes）；`\ReviewsFlagged*` 184/87；`\CoiOwnReports`=2、`\IncludedStudyCoi`=10；`\Calib*`（0.81/0.90/1.00，n 60/60/12）；
   `\KappaSTwo` 0.92、`\KappaSThreeBacklog` 1.00。
3. **图 1**：主池 8654−3631=5023；5023−1708=3315；3315−2544=771；771−113=658；658=548+110；548=136+412；412=250+153+5+3+1；
   补检 11540−8700=2840；2840−42=2798；2798−1015=1783；1783−1476=307；307=131+176；176=170+6；170=15+155；S2b 349 ⊂ S2_final；
   结转 42 = `near_matches_decisions.csv` 的 same_report_carry_over。
4. **表 5**：28 行 n 与中位数、RoB、R（按指标）、规模带、代理档、基准族逐行与调和表一致；28 个引用键与 `refs_included.bib`、
   `refs_included_meta.json` 一一对应；`$^{a}$` 恰为 `pub_verified=False` 的三项。
5. **图 2**：`per_study_data.csv` 与表 5 同源同值；S6 列与 `highest_baseline` 结果一致；轴外标注两处（+33.2、−21.4）正确；
   刻度 4.7/2.0、图例、空心圆正确；渲染无缺陷。
6. **表 7/9/10/11** 与 `analysis_provisional.json`、`grade_reconciled.json` 逐格一致；表 9 题注的稳健判据与 `robustness()` 一致。
7. **摘要—结果—讨论**：同一量的数字三处一致（§3.5）；R 三种单位分开表述；"任一行"口径已说明；S6 与主分析对称呈现；
   待裁/已裁分开；A-012 未落地、注册未提交、H4 未检验、ARB 抽查未判均已如实写。
8. **渲染**：0 处粘连、`??`、重叠、截断；`\xspace` 例外列表够用。
9. `benchmark_mention_vs_use.py` 的输出（658/431/81/18.8%）用独立循环复算一致。

## 8. 未能核实的事项

1. **21 条裁定的实质正确性**：只核了处置路径（`settled_by`、`adjudication_notes.md`、规则 A-R1–A-R16 存在），未回全文逐条复核裁定本身。
2. **研究者是否已确认这 21 + 20 条**：`WRITING_BRIEF.md:140`/`README.md:74` 与 `S3_final.csv` 口径相反，无法从文件判定研究者的 sign-off 状态；稿件按数据写法（settled by the AI agent）与 D-016 一致。
3. **MedAgentBoard / MedicalAgentsBench / Zhu et al. 先行综述的原文结论**（07:62-92）：未读全文；本综述提取值（ST063 −2.65、ST065 +5.00/−2.80）已核。
4. **各库原始命中数与去重**：只核了 `dedup_summary.json` 与 `search-log.csv` 一致，未从 `search/raw*` 重数。
5. **Crossref 元数据本身**（题名、作者、年份、类型）：只用缓存，未联网；ST087 的容器名 "Poster Volume 0007 The 2026 …" 直接来自 Crossref，是否应简化未核；LNCS 三条的卷名未查。
6. **ST040、ST049 的 overall=low 判定**是否符合工具规则（上游数据问题，稿件未涉及）。
7. **"evidence-map 占 12%"**（表 11 间接性格）的定义：`grade.py` 里该比例的分母未查，只核了宏与 JSON 理由文本一致。
8. **p30 提前分页的原因**（类文件的 penalty 设置或浮动体），只记录现象。



