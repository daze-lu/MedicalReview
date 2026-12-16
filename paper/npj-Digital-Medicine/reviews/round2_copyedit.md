# 第 2 轮评审报告：终审校对与合规审稿（round2_copyedit）

评审日期：2026-12-15。评审对象：`paper/npj-Digital-Medicine/` 工作草稿——`main.tex` + `parts/01–08`（去注释后正文）、`figures/`、`tables/`、`refs.bib`、`refs_included.bib`、`main.bbl`、编译稿 `main.pdf`（41 页，14:46 编译；`refs.bib`/`refs_included.bib` 12:08，`numbers*.tex` 14:43，产物与源同步）。

**评了什么**：(A) parts/01–08 逐句英文校对；(B) 术语与格式一致性；(C) 13 个图表（表 1–11、图 1–2）的表注/图注自足性、与表内内容的一致性、编号与正文引用；(D) 参考文献表 50 条逐条对照两个 .bib 与 Crossref、正文引用编号、重复条目、作者名指代、3 条 `pub_verified=false` 条目的标记、DOI 是否印出；(E) `parts/08` 声明逐句对照 `protocol/registration/`、协议 SHA-256 与 git tag、`amendments.csv`、`coi_records.csv`、`rob_calibration_set.csv`、`S3_final.csv`、`decision-log.md`，并核时态；(F) D-016 全文清扫；(G) 41 页全部渲染通看、关键页高分辨率细看（p.1–2、7、8、10–11、20–27、29–30、37–38）；(H) 第 1 轮四份报告中与校对、引用、声明、版面有关的 S1 与主要 S2 条目回归核对。

**没评什么**：数字宏生成逻辑的整体审计（只核了与校对/一致性有关的宏：表 4、表 5、表 6、表 8、图 1、图 2 的加总与口径）；npj Digital Medicine 现行作者指南（DOI 格式、摘要字数、参考文献数上限均未核对）；两篇受控基准研究与先行综述的原文内容（第 1 轮已核，本轮只核表述与引用条目是否一致）；`search/search-log.csv` 之外的检索原始记录。

**方法**：只读。去注释用"仅删除未转义 `%` 之后的内容"（第一版脚本误把 `95\%` 当注释，已修正后重跑全部检查）。可疑模式用脚本查找（重复词、`the the`、双空格、标点前空格、括号配对（逐段平衡）、`\todo`、`??`、TODO 被渲染、英式/美式拼写、缩写首现、数字小数位、`$k$` 复用、"pre-specified/pre-registered"用法），再通读确认。版面用 `pdftoppm` 渲染 + `pdftotext -bbox` 量每页最后一行文字位置（该模板版心底边在 y≈625pt，页高 842pt；以此为准判断是否提前分页）。外部请求只发 Crossref `api.crossref.org/works/<DOI>`（35 个 DOI，通用 User-Agent，不含任何个人信息；未做题名检索）。临时文件在 `/tmp/r2copy`，结束前删除。

严重度按 REVIEW_BRIEF：**S1 必须改**（事实错误、与来源不符、过度声明、违反 D-016 等合规要求、数字口径错误）；**S2 应改**（内容缺失、前后不一致、表述不清）；**S3 建议**（措辞、结构、版面）。

---

## 1. 发现清单（按严重度）

### S1 — 必须改（2 条）

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S1-01 | S1 | `refs.bib` + `refs_included.bib` → `main.bbl` / PDF [3]=[30]、[8]=[33]、[9]=[24]、[10]=[37]、[11]=[38] | **参考文献表有 5 对重复条目**：同一篇文献在引言/讨论用 `refs.bib` 的键、在表 5 用 `refs_included.bib` 的键，各占一个编号。50 条中只有 45 篇不同文献。其中 MedicalAgentsBench 两条**DOI 与文章号不同**（`tang2503` = 101658，Patterns 7(9)；`st065` = 101610，Patterns 7(10)），读者按编号会找到两条"不同"的记录。第 1 轮 S1-07 要求"只保留一个 DOI"，现在的处理是把两个 DOI 分别留在两个 bib 里——修复有误。 | `main.bbl:24–28` vs `:240–244`（MedAgents）；`:65–72` vs `:261–268`（S-DAG）；`:74–79` vs `:195–200`（Graph-of-Agents）；`:81–87` vs `:291–296`（MedAgentBoard）；`:89–95` vs `:298–304`（MedicalAgentsBench）。Crossref：101658 的 `update_to` 指向 101610、类型 erratum；101610 的 `updated_by` 列出 101658（erratum，2026-08-25/09-11）——即 101658 是 101610 的更正记录，文章记录是 101610。 | 合并为每篇一个键。建议**保留 `refs_included.bib` 的 `st*` 键**（表 5 与生成器以它为准），把正文引用改为：`02_introduction.tex:19` 的 `tang2311→st041`、`wang2511→st056`、`yun2604→st002`；`02:35` 与 `07:65` 的 `zhu2505→st063`；`02:37`、`02:41`、`07:69`、`07:118` 的 `tang2503→st065`；然后从 `refs.bib` 删除这 5 条（`wang2511` 同时消除 BibTeX 警告"can't use both volume and number"，`main.blg`）。保留 `st065`（101610，文章记录）而弃 `tang2503`（101658，更正记录），但**须到出版社页面确认**两者关系（Crossref 只能看出注册关系）。`st063` 第 6 作者 Crossref 记为 "Wang, Wang"，`zhu2505`（arXiv）记为 "Wang, Zixiang"——印刷为 "et al." 不受影响，但入库前请按 NeurIPS 论文集页面核对。明细见 §3。 |
| S1-02 | S1 | `05_methods_c.tex:122–132`；`06_results.tex:217、389、403`（表 9 注）；`07_discussion.tex:208–209`；`08_other_information.tex:62` | **"Nine sensitivity analyses were pre-specified" 过度声明**：冻结协议只预设 S1–S6；S7（A-007）、S8（AM-09）、S9（AM-12）是 2026-10-02 以修订形式新增的，且新增时提取臂结局已见（AM-09 原文引用 E-A 的 k=28→56、+6.15→+3.37）。稿件对 A-012 用了严格标准（"after provisional results had been seen, and is reported as a post-hoc change"，`03:61–62`），对 S7–S9 却称 pre-specified，双标。 | `protocol/protocol_v1.0.md:122`："六项敏感性分析 S1–S6"；`protocol/amendments.csv`：A-007 before 栏"敏感性分析 6 项（S1–S6）"、after 栏"新增 S7"；AM-09 "新增 S8"、AM-12 "新增 S9"，三条 `seen_any_result_data=Y`；git：`88c1e7e`（2026-10-02，含 amendments.csv）早于 `90c023c`（2026-12-01，调和后分析与 GRADE）。 | 改为事实陈述："Six sensitivity analyses (S1–S6) were pre-specified in the frozen protocol; three (S7–S9) were added by amendment on 2 October 2026 during extraction, after extraction-arm estimates had been seen but before the reconciled analysis was computed." 全文相应位置（05:122、06:217、06:389、表 9 注、07:208、08:62）把 "pre-specified" 改为 "pre-specified or amended before analysis" 或直接去掉形容词；08:62 "the pre-specified sensitivity analysis S7" 改为 "sensitivity analysis S7 (added by amendment A-007 before the reconciled analysis)"。 |

### S2 — 应改（7 条）

| ID | 严重度 | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|---|
| S2-01 | S2 | `08_other_information.tex:24–25`；`07_discussion.tex:151–152` | **注册理由与 Methods 及时间线矛盾**："the registration is retrospective because **the searches had been run** and a pilot analysis had been seen **before the protocol was frozen**"。正式检索在冻结**之后**执行（同一天，晚 4.5 分钟），冻结前跑的是**预试**检索；Methods 自己写的是 "frozen ... before the search runs reported here were executed"（`03:23–24`）。 | `search/search-log.csv` 第一行 `pubmed_dev_20260925T025112`（02:51:12）；`git log -1 protocol-v1.0`：commit `ce6139e` 2026-09-25 02:46:35 -0700；`protocol/decision-log.md:14`（D-006，预试 09-20 至 09-23）。 | 两处改为："...retrospective because the registration will be submitted after the formal searches were run; pilot searches and a pilot analysis had additionally been seen before the protocol was frozen." |
| S2-02 | S2 | `06_results.tex:483`（表 11 Imprecision 行）→ PDF p.30 | **表 11 印出 "−0"**：`$-$\GradeDownImprecision`，宏值为 0，渲染为带负号的零。 | PDF p.30 已放大核对（"Imprecision ... −0"）；`numbers_extra.tex:104` `\GradeDownImprecision{0}`。 | 生成器对 0 发 `0` 或 `none`，或表中写 `\ifnum\GradeDownImprecision>0 $-$\fi`；简单起见把该列改为 "Downgrade (levels)" 并印 "0"。 |
| S2-03 | S2 | `06_results.tex:432–434` vs `:484`（表 11）；`numbers_extra.tex:116–117` | **同一指标两个值**：正文"81 (18.8%) of 431"（当前测量），表 11 "Observed at grading: gap 17.4% (52 of 298)"（10-02 旧值）。表注已写 "at grading"，但读者在同一小节看到两个数且无解释。 | `numbers_extra_manifest.json`：`GradePubNamedN/D/Pct` 源 "grade_reconciled.json (as entered in the rationale; measured 2026-10-02)"；`BenchNamed*` 源 `analysis/benchmark_mention_vs_use.py`。 | 表 11 加脚注："Measured at grading on 2 October 2026 (52 of 298); the current measurement is 81 of 431 (18.8%), which does not change the downgrade." 或重跑 GRADE 后统一。 |
| S2-04 | S2 | `05_methods_c.tex:49` | **"D4 is high in nearly every study" 与自己的数据不符**：主分析 28 项中 D4 high 18（64%），全部已评级研究中 92/133（69%）。 | `numbers_extra.tex:206–208`（RobPrimDFourHigh 18 / Some 9 / Low 1）、`:185–187`（RobAllDFourHigh 92）；表 6。 | 改为 "D4 is rated high in about two thirds of studies (18 of 28 primary studies)"；后半句 "the overall low category is almost empty" 属实（2/133、0/28），保留。 |
| S2-05 | S2 | `05_methods_c.tex:75` | **"the pre-registered floor"**：本综述未注册；全文其余处一律用 "pre-specified"/"frozen protocol"（第 1 轮 S3-1 同类问题已改，此处漏网）。 | `protocol/registration/osf_registration_draft.md:27`（OSF DOI 待填）；`03:27`、`08:22`。 | 改为 "the floor specified in the frozen protocol" 或 "pre-specified floor"。 |
| S2-06 | S2 | `05_methods_c.tex:98`；`06_results.tex:164` vs `06:43、95、122、190`；`main.tex:77–81` | **补充材料时态不一致**：S5、S6 用现在时 "are given"，S3、S4 用将来时 "will be listed/will give/will report"，而 `main.tex` 说全部补充文件 "to be assembled ... before submission"。 | 上述各行。 | 统一为将来时（或统一为 "are provided in the deposited materials" 并真的随稿提供）。 |
| S2-07 | S2 | `05_methods_c.tex:166–174` vs `06_results.tex:481、483`（表 11） | **GRADE 预设规则在 Methods 与表 11 的表述不一致**：不一致性一栏 Methods 用 "and" 连接两条触发线（读作须同时满足），表 11 用 "or"；不精确性一栏的 "−1 each" 只在表 11 出现，Methods 只列三条问题而不给降级量。实际按 "or" 执行（14% 未达 25%，IQR 7.81 > 6.0 触发 −1）。 | 两处原文；`analysis/outputs/grade_reconciled.json` `/dims/不一致性/why`。 | Methods 改为 "...(25% or more: one level) or an interquartile range wider than three MIDs (one level); both: two levels"，不精确性加 "each criterion: one level"。 |

### S3 — 建议（措辞、格式、版面；共 48 条，校对错误按文件列在 §2，图表注在 §4，版面在 §7）

| ID | 严重度 | 位置 | 问题 | 建议修改 |
|---|---|---|---|---|
| S3-01 | S3 | `05_methods_c.tex:173–174` | 不精确性三条判据未写降级量（见 S2-07）。 | 补 "one level each"。 |
| S3-02 | S3 | `06_results.tex:482`（表 11） | "evidence-map share 12%" 未写分母（主分析不含 evidence-map 组，12% 的分母只能是全部提取比较）。`grade_reconciled.json` 的理由同样没写分母。 | 写明 "evidence-map share of all extracted comparisons: 12%"。 |
| S3-03 | S3 | `06_results.tex:210–211` | "28 studies contributed **249 such comparisons** (195 after ... collapsed)"：249 是折叠前**行**数，与表 5 注 "n = comparisons after collapsing"、与 06:126/345/368/498 的 "rows" 用法不一致（第 1 轮 S3-05 部分未改）。 | "contributed 249 primary rows, of which 195 comparisons remained after identical comparisons ... were collapsed"。 |
| S3-04 | S3 | `06_results.tex:52` | "formed 3469 records, which were clustered into 2840." 宏后缺名词。 | "...into \BacklogRecords\ records." |
| S3-05 | S3 | `06_results.tex:187–188、431` | "the paired comparisons carry almost no variances"（搭配不当）。 | "have almost no computable within-study variance"。 |
| S3-06 | S3 | `07_discussion.tex:23–25` | 讨论首段第三次定义 "pp"、"CI"、"MID"（摘要、Methods 已定义）。 | 删除括注，直接用缩写。 |
| S3-07 | S3 | `06_results.tex:214、226` | "CI" 在正文（结果 3.5.1）首次使用时未在正文展开（摘要展开不算；讨论 07:23 才展开）——第 1 轮 S3-02 残留。 | 在 06:198（"a 95\% confidence interval"）处加 "(CI)"。 |
| S3-08 | S3 | `02_introduction.tex:69`；`03_methods_a.tex:27`；`03:162`；`01:43` | 缩写正文首现未展开：GRADE（02:69）、OSF（03:27）、CNKI（03:162）、AI（01:41，摘要与正文均未展开）。 | 各在首现处展开一次。 |
| S3-09 | S3 | `07_discussion.tex:210` | "\SensSixMedian\ points" —全文其他处均用 "percentage points"/"pp"。 | 改 "pp"。 |
| S3-10 | S3 | `figures/per_study_tikz.tex:16、115、126–127` vs 正文/表 5 | 图 2 的刻度与越界标签只有 1 位小数（"4.7"、"2.0"、"+33.2"、"−21.4"），正文与表 5 为 2 位（"+4.70"、"+2.00"、"+33.17"）；表 5 的 R 列调用口径 1 位（"5.0"、"1.6"）而美元/token 2 位（"0.94"、"12.27"）；百分比多为整数但 18.8%、17.4% 带 1 位。 | 生成器统一格式（建议 ΔAcc 2 位、R 2 位、百分比整数或全 1 位）。 |
| S3-11 | S3 | `03_methods_a.tex:27–28`；`07:150`；`08:22` | 注册状态三种时态："had not been registered at the time of writing" / "has not yet been registered" / "is not yet registered"。 | 统一为 "is not yet registered (at the time of writing)"。 |
| S3-12 | S3 | `02_introduction.tex:47`；`03_methods_a.tex:164、203、256`；`06:48–51`；`07:159`；`08:55` | "title-and-abstract pool"、"the main screening pool"、"the screened pool" 与 "main arm" 混用（第 1 轮 S3-04 部分残留）。 | "the screened pool" 作为概念可保留；表 3 脚注 a 的 "main screening pool" 改 "main arm"。 |
| S3-13 | S3 | `main.tex:77–81` vs 正文 | `main.tex` 把 S1–S7 统称 "Supplementary Files"，正文把 S3–S6 称 "Supplementary Table"、S1–S2 称 "Supplementary File"（REVIEW_BRIEF 记为约定），但 `03:239` 又写 "Supplementary S1"（无 File）。 | `03:239` 改 "Supplementary File S1"；`main.tex` 写 "Supplementary Files S1–S7 (S3–S6 contain Tables S3–S6)"。 |
| S3-14 | S3 | `06_results.tex:97–99`（表 4 注） | "(fixed order)" 未说明顺序，且表 4 行序（发表状态→EG→Type A→匹配→归因→对照选择→组合）与 Methods 05:74–84 列出的门序不同。 | 表注写 "order as in the analysis code (Supplementary File S2)"，或让 Methods 的列举顺序与表一致。 |
| S3-15 | S3 | `06_results.tex:243–247`（表 7 注） | "Study medians"（研究级中位数的中位数）与 "≥MID" 两列未在表注定义；S6 行 "≥MID" 为 "–" 无说明（第 1 轮 S3-06 部分未改）。 | 表注补两列定义；S6 的 "–" 加注（可算则算）。 |
| S3-16 | S3 | `06_results.tex:135–142`（表 5 注） | "MMLU-med" 未定义（正文用 "MMLU medical subsets"）；NR 定义两次且含义不同（"not available"/"not reported"）；脚注 "ᵃPeer-reviewed" 上标后无空格（PDF p.23 显示 "aPeer-reviewed"）。 | 注中定义 "MMLU-med, the medical subsets of MMLU"；上标后加 `\ `。 |
| S3-17 | S3 | `03_methods_a.tex:195、197、199`（表 3） | `\SrcOpenAlex$^{a}$`：xspace 宏后接 `$` 会插空格，PDF p.10 显示 "5568 ᵃ"（Scopus、Cochrane 同）。 | 改 `\mbox{\SrcOpenAlex}$^{a}$`（xspace 对 `\egroup` 不加空格）。 |
| S3-18 | S3 | `03_methods_a.tex:94` vs `:212` | "HeadQA"（表 1）与 "HEAD-QA"（引文检索段）指同一基准。 | 统一为 "Head-QA"（数据集官方写法）。 |
| S3-19 | S3 | `03_methods_a.tex:72–73` | "repeated with the earlier model"——前一批次的模型名按 04:23–24 并无记录，无法"用早先模型重跑"。 | "repeated with the original reviewer configuration"。 |
| S3-20 | S3 | `03_methods_a.tex:59` | "it, and the availability of repeated runs on which pooling depends, were revisited"（主语笨重）。 | "The latter indicator, and the availability ..., were revisited"。 |
| S3-21 | S3 | `02_introduction.tex:33–35` vs `07:64–65` | 同一结论引言用过去时 "did not consistently surpass"，讨论用现在时 "do not consistently surpass"；"where that configuration used self-consistency sampling" 指代不清。 | 统一时态；改 "the best single-LLM configuration on the same backbone (in MedAgentBoard, a self-consistency-sampled configuration)"。 |
| S3-22 | S3 | `02_introduction.tex:43、121` | "$k$" 在全文表格中恒为研究数，此处用作自一致性采样次数（第 1 轮 S2-17 同类）。 | 改 "self-consistency with the same number of samples (self-consistency@n)" 或加脚注说明。 |
| S3-23 | S3 | `04_methods_b.tex:40–41`、`:88–89` | "each contained 60 and 60 records"、"(136 and 136 respectively)"——第 1 轮编辑 S3-02 指出后**未改**。 | "each contained \CalibSOneN\ records (κ = … and …, respectively)"；"Both processed all \ExtractionTarget\ included reports, producing …"。 |
| S3-24 | S3 | `04_methods_b.tex:80` | 正式方法段中以 "And the arbitral work was done…" 起句。 | "Finally, the arbitral work…"。 |
| S3-25 | S3 | `04_methods_b.tex:103–104` | 45.9%、97% 为手写过程统计，无 `% PROVISIONAL` 或来源注释（WRITING_BRIEF §2.4 要求）。 | 行尾加来源与 PROVISIONAL 标记。 |
| S3-26 | S3 | `04_methods_b.tex:20`；`03:39`；`01:41` | "AI review agents" / "AI reviewer agents" / "AI reviewer instances" 三种写法。 | 统一 "AI reviewer agents"。 |
| S3-27 | S3 | `01_title_abstract.tex:43` | "the author's authorisation"；正文一律 "the investigator's authorisation"。 | 统一。 |
| S3-28 | S3 | `01_title_abstract.tex:37–39` | "for records first published from 1 January 2022, the last search on 6 December 2026"（同位语松散）。 | "(last search 6 December 2026)"。 |
| S3-29 | S3 | `01_title_abstract.tex:90–103`（摘要 B） | 摘要 B 未提 H4 未检验（摘要 A 已提；第 1 轮 S2-09 部分未改）。 | 若字数允许加半句。 |
| S3-30 | S3 | `02_introduction.tex:18` | "have been proposed at remarkable pace" 缺冠词。 | "at a remarkable pace"。 |
| S3-31 | S3 | `02_introduction.tex:123–124` | "reflects spending more inference budget rather than collaboration"（搭配）。 | "reflects a larger inference budget rather than collaboration"。 |
| S3-32 | S3 | `07_discussion.tex:58–60` | "the analyses needed to answer the question cannot be reconstructed from the published record"——2/28 项研究有逐题预测，说法过强。 | "…cannot be reconstructed from the published record for most studies"。 |
| S3-33 | S3 | `07_discussion.tex:159–161` | "the supplementary arm (2840 records) corrected this"——补检臂本身未完成（176/307）。 | "addressed this"。 |
| S3-34 | S3 | `07_discussion.tex:173` | "is thus associated with"——"thus" 略强（第 1 轮 S2-23 残留）。 | "is associated with"。 |
| S3-35 | S3 | `06_results.tex:36–37` | "awaited settlement by the arbiter"——D-016 下未决事项待研究者处理，"the arbiter" 可指执行代理也可指研究者。 | "by the investigator"。 |
| S3-36 | S3 | `refs_included.bib:193–200`（st087） | 会议名 "Poster Volume 0007 The 2026 Twenty-Second International Conference on Intelligent Computing July 23-26, 2026 Toronto, Canada" 照搬 Crossref，过长。 | 改 "Proc. 22nd Int. Conf. on Intelligent Computing (ICIC 2026), Poster Volume, 4632–4656"。 |
| S3-37 | S3 | `refs_included.bib:203–230`（st090、st097、st099） | Crossref 类型为 book-chapter，这里作 `@article` 且 journal = "Lecture Notes in Computer Science"，印出 "Lecture Notes in Computer Science, 142–157 (2026)" 无卷名。 | 改 `@incollection`，booktitle 写 LNCS 卷名/卷号。 |
| S3-38 | S3 | `refs.bib:30–44、91–97`（mehrabi2606、su2509）vs `refs_included.bib`（st079、st115、st129、st002、st104） | 预印本两种印法：[6] "…(2026). arXiv:2606.00405."（eprint 字段、带链接、小写 arXiv）与 [40] "…arXiv (2025). ArXiv:2503.05641."（howpublished+note）。 | 统一一种（建议全部用 `howpublished={arXiv}` + `note={arXiv:…}` 或全部用 eprint）。 |
| S3-39 | S3 | `main.bbl` 全表 | sn-nature.bst 对 `@article` 静默丢弃 `number`（issue）：[1] 11(14)、[2] 1(5)、[25] 33(9) 等只印卷。模板如此，非稿件错误；仅提示投稿时按期刊要求决定是否改 bst。 | 不改或按作者指南处理。 |
| S3-40 | S3 | `main.out`；`main.log:1262、1418、1422` | PDF 书签：Declarations 的各小节与 References 无书签；"Acknowledgements" 被嵌套在 "Supplementary information" 之下（hyperref 三条 level 警告）。 | 对 `\section*`/`\bmhead` 加 `\addcontentsline` 或 `\pdfbookmark`；投稿前可不处理。 |
| S3-41 | S3 | 版面 p.1–3 | 模板版心只占页高约 66%（底部留白 ≈ 27%）；摘要在 p.1–2 跨页（Results 段整体在 p.2）；p.2 草稿框后仅余 3 行，"1 Introduction" 标题按常规移到 p.3。均为模板/正常断页行为，无需处理。 | 投稿时由期刊排版。 |
| S3-42 | S3 | 版面 p.4→5 | 引导句 "Four research questions organise the synthesis." 落在 p.4 页底，RQ1–RQ4 列表在 p.5。 | 引导句后加 `\nopagebreak`/`\needspace{5\baselineskip}`。 |
| S3-43 | S3 | 版面 p.10→11 | PubMed 检索式 verbatim 块跨页断开。 | 用 `minipage`/`figure` 包成不可分页块。 |
| S3-44 | S3 | 版面 p.20（图 1） | 字号 `\scriptsize`；图在旋转页上只占约 64%×55%，上方（竖排时左）留白 9%、下方 27%，整体偏上；可读但偏小。 | 改 `\footnotesize` 或 `\resizebox` 充满版心；居中。 |
| S3-45 | S3 | 版面 p.21、25、29、30（表 4、7、9、10、11） | 文字列用 `p{}` 两端对齐，产生 "compari-son"、"selec-tion"、"compa-risons" 等难看的断词与拉开的词距。 | 列格式加 `>{\raggedright\arraybackslash}`。 |
| S3-46 | S3 | 版面 p.22–25 | 因横排浮动（表 5 p.23、图 2 p.24）介入，3.2–3.5.1 五个标题挤在 p.22，3.5.1 正文从 p.25 才开始。 | 可接受；若改双栏或期刊排版自然消失。 |
| S3-47 | S3 | 版面 p.23（表 5） | R 列 `l` 对齐，"NR" 与 "0.94 (US$)" 不成列。 | 改 `c` 或 `r`。 |
| S3-48 | S3 | `figures/per_study_fig.tex:40–42`、`per_study_tikz.tex:71、122` | "hollow circle at the right margin" 画在 x≈19.2 pp 处，易被读成数据点。 | 把空心圆放到轴外（如 x=21）或只在行标签旁标记。 |

---

## 2. 校对错误（按文件分组；行号为源文件行，去注释后核对）

严重度：★S2、☆S3。每条给原句片段与修改建议。括号配对、重复词、`the the`、标点前空格、`??`、`\todo`、渲染出的 TODO 均已脚本查过：**无**（`/tmp` 临时输出已删，命令见附）。

### parts/01_title_abstract.tex（5 条）
1. ☆ L37–39 "for records first published from 1 January 2022, the last search on 6 December 2026, and traced…" → "(last search 6 December 2026)"。同位语插入后主句 "We searched … and traced" 被隔断。
2. ☆ L41 "Two independent AI reviewer instances" → "AI" 全文未展开；首次出现处写 "artificial intelligence (AI) reviewer instances"。
3. ☆ L43 "on the author's authorisation" → 正文一律 "the investigator's authorisation"（03:42、04:62、04:112、08:93）；摘要可写 "the investigator's authorisation"。
4. ☆ L60 "（95\% confidence interval, CI, …)"：摘要里定义了 CI，但正文首次用缩写在 `06:214`，正文展开却迟到 `07:23`——应在 `06:198` 展开（见 S3-07）。
5. ☆ L90–103 摘要 B 无 H4 一句（摘要 A L68 有）。

### parts/02_introduction.tex（6 条）
1. ☆ L18 "have been proposed at remarkable pace" → "at a remarkable pace"（缺冠词）。
2. ☆ L33–35 "did not consistently surpass the best single-LLM configuration run on the same backbone, where that configuration used self-consistency sampling" → "…the best single-LLM configuration on the same backbone (in MedAgentBoard, a self-consistency-sampled configuration) \citep{zhu2505}"。"where that configuration" 指代不清。
3. ☆ L33 "did not … surpass"（过去时）vs `07:64` "do not … surpass"（现在时）：同一结论两处时态不同，统一。
4. ☆ L43 "self-consistency at equal $k$" 与 L121 "self-consistency@$k$"：$k$ 在全文表格恒为研究数；改 "with the same number of samples" 或 "self-consistency@n"。
5. ☆ L69 "an adapted GRADE rating"：GRADE 正文首现未展开（只有摘要展开）→ "an adapted Grading of Recommendations Assessment, Development and Evaluation (GRADE) rating"。
6. ☆ L123–124 "much of the reported gain … reflects spending more inference budget rather than collaboration" → "reflects a larger inference budget rather than collaboration"。

### parts/03_methods_a.tex（10 条）
1. ☆ L27–28 "The review had not been registered at the time of writing" vs `07:150` "has not yet been registered" vs `08:22` "is not yet registered"：统一。
2. ☆ L27 "OSF Registries"：OSF 正文首现未展开 → "Open Science Framework (OSF) Registries"。
3. ☆ L59 "it, and the availability of repeated runs on which pooling depends, were revisited after extraction" → "The latter indicator, and the availability of repeated runs on which pooling depends, were revisited after extraction"。
4. ☆ L72–73 "Whether those batches are repeated with the earlier model is an open decision" → "with the original reviewer configuration"（早先模型名无记录，04:23–24）。
5. ☆ L94 "HeadQA" vs L212 "HEAD-QA"：统一为 "Head-QA"。
6. ☆ L162 "CNKI"：正文首现未展开（摘要展开了，表 3 也只写 CNKI）→ L162 或表 3 写全称。
7. ☆ L195/197/199 `\SrcOpenAlex$^{a}$`、`\SuppScopusExported$^{b}$`、`\SuppCochraneHits$^{c}$`：xspace 在 `$` 前加空格，PDF p.10 为 "5568 ᵃ"。改 `\mbox{\SrcOpenAlex}$^{a}$`。
8. ☆ L183–200 表 3 "Platform / interface" 列两端对齐："overseas professional search (browser)" 被拉开成两行；改 `>{\raggedright\arraybackslash}p{4.4cm}`。
9. ☆ L237 "Supplementary File S1" vs L239（verbatim 内）"Supplementary S1"：统一。
10. ☆ L238–251 verbatim 块跨 p.10–11 断开：包成不可分页块。

### parts/04_methods_b.tex（5 条）
1. ☆ L40–41 "The title and abstract sets each contained \CalibSOneN\ and \CalibSTwoN\ records ($\kappa$ = …)" → 渲染 "each contained 60 and 60 records"（第 1 轮编辑 S3-02 未改）。改 "each contained \CalibSOneN\ records ($\kappa$ = \CalibSOneKappa\ and \CalibSTwoKappa, respectively)"。
2. ☆ L88–89 "Both processed all \ExtractionTarget\ included reports (\ExtractedEA\ and \ExtractedEB\ respectively), producing …" → 渲染 "(136 and 136 respectively)"（同上未改）。删括号或改为行数。
3. ☆ L20 "two AI review agents" / `03:39` "AI reviewer agents" / `01:41` "AI reviewer instances"：统一。
4. ☆ L80 "And the arbitral work was done by an AI execution agent …"：正式段落以 And 起句 → "Finally, …"。
5. ☆ L103–104 "45.9\% of cases" / "97\% of the rows"：手写数字，无 `% PROVISIONAL`/来源注释（WRITING_BRIEF §2.4）。

### parts/05_methods_c.tex（4 条，另 S2-04、S2-05、S2-07 已列）
1. ☆ L98 "Per-comparison data are given in Supplementary Table S6" → "will be given"（见 S2-06）。
2. ☆ L166–168 不一致性判据 "…(25% or more: one level) **and** the width … (more than three MIDs: one level; both …: two levels)"：与表 11 的 "or" 不一致（见 S2-07）。
3. ☆ L173–174 不精确性三条未写降级量。
4. ☆ L75 "pre-registered floor"（见 S2-05）。

### parts/06_results.tex（12 条）
1. ★ L483 表 11 "$-$\GradeDownImprecision" → PDF 印 "−0"（S2-02）。
2. ★ L432–434 vs L484：基准命名缺口 81/431（18.8%）与表 11 的 52/298（17.4%）并存（S2-03）。
3. ☆ L52 "which were clustered into \BacklogRecords." → "into \BacklogRecords\ records"（宏后缺名词）。
4. ☆ L164 "Study-level judgements with their reasons are given in Supplementary Table S5" → "will be given"（S2-06）。
5. ☆ L187–188 "because the paired comparisons carry almost no variances (see Methods)" → "have almost no computable within-study variance"；L431 同。
6. ☆ L210–211 "contributed \RowsPrimary\ such comparisons (\MainN\ after … collapsed)" → "249 primary rows, of which 195 comparisons remained"。
7. ☆ L36–37 "awaited settlement by the arbiter" → "by the investigator"。
8. ☆ 表 4（L96–117）首列 `p{2.9cm}` 两端对齐 → "compari-son"、"selec-tion"、"cri-teria"；表注 "(fixed order)" 未给顺序。
9. ☆ 表 5 注（L135–142）："MMLU-med" 未定义；NR 两义；"ᵃPeer-reviewed" 上标后无空格；R 列 1/2 位小数混用、左对齐。
10. ☆ 表 7 注（L243–247）："Study medians"、"≥MID" 未定义；S6 行 "≥MID" 为 "–" 无说明。
11. ☆ 表 9 注（L403）"Pre-specified sensitivity analyses" → 见 S1-02。
12. ☆ 表 11（L482）"evidence-map share 12%" 无分母。

### parts/07_discussion.tex（5 条）
1. ★ L151–152 "since the searches had already been run and a pilot analysis had been seen before the protocol was frozen"（S2-01）。
2. ☆ L23–25 "（pp; 95\% confidence interval, CI, …)"、"minimal important difference (MID)"：讨论首段重复定义缩写。
3. ☆ L58–60 "cannot be reconstructed from the published record" → "…for most studies"。
4. ☆ L159–161 "the supplementary arm (\BacklogRecords\ records) corrected this" → "addressed this"。
5. ☆ L173 "is thus associated with" → "is associated with"；L210 "\SensSixMedian\ points" → "pp"。

### parts/08_other_information.tex（2 条，其余逐句核对见 §5）
1. ★ L24–25 注册理由（S2-01）。
2. ☆ L62 "the pre-specified sensitivity analysis S7"（S1-02）。
3. ☆ L55 "have an author-level relationship with the author" → "…with the investigator"（词重复，且全文称 investigator）。

### figures/、tables/、main.tex（4 条）
1. ☆ `figures/per_study_tikz.tex:16、115、126–127` 小数位 1 位 vs 正文 2 位；`tables/tab_primary_studies.tex` R 列 1/2 位混用。
2. ☆ `figures/per_study_fig.tex:40–42` 空心圆在轴内 x≈19 pp 处易误读。
3. ☆ `figures/prisma_flow.tex:8` `\scriptsize` 偏小；图偏页面上方。
4. ☆ `main.tex:77` "Supplementary Files S1–S7" 与正文 "Supplementary Table S3–S6" 的 File/Table 称法；`main.out` 书签缺 Declarations/References、Acknowledgements 嵌套错位。

**校对错误合计**：54 条——★S2 4 条（表 11 "−0"；基准命名缺口双值；注册理由句 ×2）、属 S1-02 的 "pre-specified" 2 条、☆S3 48 条（与 §1 S2/S3 表为同一批问题，以 §1 编号为准）。按文件：01 = 5，02 = 6，03 = 10，04 = 5，05 = 4，06 = 12，07 = 5，08 = 3，figures/tables/main.tex = 4。语法/拼写/冠词/主谓一致类硬错误仅 1 条（02:18 缺冠词）；其余为搭配、指代、时态、术语与版式。

---

## 3. 重复参考文献条目明细（S1-01）

| 文献 | refs.bib 键 → PDF 编号 | 被引位置 | refs_included.bib 键 → PDF 编号 | 被引位置 | 建议保留 |
|---|---|---|---|---|---|
| MedAgents（Tang et al., Findings of ACL 2024） | `tang2311` → [3] | `02_introduction.tex:19` | `st041` → [30] | `tables/tab_primary_studies.tex:13`（ST041） | **st041**（可把 `tang2311` 的 `note={arXiv:2311.10537}` 并入） |
| S-DAG（Dong et al., AAAI 2026） | `wang2511` → [8]（@inproceedings，触发 BibTeX 卷/期警告） | `02:19` | `st056` → [33]（@article 40(35)） | `tab_primary_studies.tex:16`（ST056） | **st056** |
| Graph-of-Agents（Yun et al., ICLR 2026） | `yun2604` → [9] | `02:19` | `st002` → [24] | `tab_primary_studies.tex:7`（ST002） | **st002**（booktitle 带 "(ICLR)"） |
| MedAgentBoard（Zhu et al., NeurIPS 2025） | `zhu2505` → [10]（第 6 作者 Wang, Zixiang；note 含 Datasets and Benchmarks Track） | `02:35`；`07:65` | `st063` → [37]（第 6 作者 Crossref 为 Wang, Wang） | `tab_primary_studies.tex:20`（ST063） | **st063**，并入 `zhu2505` 的 note；作者名按论文集页面核对 |
| MedicalAgentsBench（Shao et al., Patterns 2026） | `tang2503` → [11]（DOI 10.1016/j.patter.2026.**101658**，7(9)） | `02:37`、`02:41`、`07:69`、`07:118` | `st065` → [38]（DOI 10.1016/j.patter.2026.**101610**，7(10)） | `tab_primary_studies.tex:21`（ST065） | **st065**（101610 为文章记录；101658 在 Crossref 登记为对其的 erratum 型更正，`update_to`/`updated_by` 互指；须出版社页面确认） |

合并后参考文献应为 45 条。`refs.bib` 另有 6 条未被引用（shang2505、wang2505、elshaer2510、martinez2603、wang2603、kim2404），不印出，无害；其中 `wang2603`（MediHive 会议版）与 `st001` 的期刊版是同一工作的两个 DOI，不要在正文引用。

---

## 4. 图表注核对（C）

| 图表 | 页 | 自足 | 与表内一致 | 正文引用 | 问题 |
|---|---|---|---|---|---|
| 表 1 IN1–IN7 | 7 | ✓ | ✓ | ✓ 03:80 | — |
| 表 2 X1–X11 | 8 | ✓（X10 为说明性长条目，可接受） | ✓ | ✓ 03:67、81；图 1 | — |
| 表 3 来源 | 10 | ✓（覆盖期、Cochrane 无日期限制、脚注 a/b/c 均有解释） | ✓（1574+2722+1676=5972；2722 of 2734） | ✓ | 脚注标记前有空格（S3-17）；Platform 列两端对齐（§2） |
| 表 4 16b 边界 | 21 | ✓（"first seven rows sum to 103; last row outside"） | ✓ 67+19+6+2+4+1+4=103；28+3+103=134 | ✓ 06:93 | "(fixed order)" 未给顺序；首列断词 |
| 表 5 研究特征（横排） | 23 | ✓（n、ΔAcc、RoB、R、US$/tok、SB 指 表 8、A1–A5、NR、ᵃ 均有） | ✓ n 列和 =195；RoB High 17/Some 11 = 表 6；R 列 10 项 = \StudR（calls 4、US$ 4、tok 2）；3 个 ᵃ = ST079/ST115/ST129 = `pub_verified=false`，与 06:130–132 "marked in the table" 一致 | ✓ | "MMLU-med" 未定义；NR 两义；R 列对齐与小数位；上标后无空格 |
| 表 6 RoB 逐域 | 25 | ✓ D1–D6 有定义，关键域规则 | ✓ 各列和 =28；Overall 17/11/0 | ✓ | — |
| 表 7 主分析/S6 | 26 | 部分 | ✓ | ✓ | "Study medians"、"≥MID" 未定义；S6 ≥MID "–" 无说明 |
| 表 8 亚组 | 27 | ✓ | ✓ CI 只在 k≥5 时给出（SB1/SB3/A1/A4 无 CI，其余有）；SB 与 A 列计数与表 5 逐项核对一致（SB2 8、SB4 7、A2 15、A5 7、NR 8…） | ✓ 06:281；表 5 注 | — |
| 表 9 敏感性 | 29 | ✓ Shift/Robust 有定义 | ✓ S2 全 "–"；S5 Robust=no；S8 yes | ✓ | 标题 "Pre-specified"（S1-02）；定义列断词 |
| 表 10 SoF | 30 | ✓ | ✓ | ✓ | Effect 列断词 |
| 表 11 GRADE | 30 | ✓（"Three MIDs equal 6.0 pp…"） | ✓ 1+1+1+0+2=5 | ✓ | "−0"；52/298 vs 正文 81/431；"evidence-map share" 无分母 |
| 图 1 PRISMA | 20 | ✓（两臂、未定稿与未评审均说明、A-012 未反映） | ✓ 主臂 8654−3631=5023；−1708=3315；−2544=771；−113=658；548=136+412；63+69+4=136；补检臂 11540=5568+5972；−8700=2840；−42=2798；−1015=1783；−1476=307；−131=176；176−155−15=6 | ✓ 06:21 | 字号小、偏上 |
| 图 2 逐研究哑铃 | 24 | ✓（排序、圆/菱、越界箭头、空心圆、MID 线、顶部刻度均有解释） | ✓ 28 行按主分析中位数降序；ST059 +33.2、ST128 −21.4 越界值与 `per_study_data.csv` 一致；行标签首作者/年份与表 5 一致 | ✓ 06:188；表 5 注 | 小数位 1 vs 2；空心圆在轴内 |

编号连续（表 1–11、图 1–2），13 个浮动体全部被正文引用，无未被引用者，无引用不存在者。

---

## 5. 声明部分逐句对照（E）

| 声明 | 稿件 | 项目记录 | 结论 |
|---|---|---|---|
| 注册状态 | "not yet registered … has been drafted and will be submitted"（08:22–23）；"is in preparation"（01:83、07:150） | `protocol/registration/osf_registration_draft.md:27` OSF DOI/提交日期"待填"，目录仅此一文件（09-25） | ✓ 属实 |
| 注册理由 | "because the searches had been run and a pilot analysis had been seen before the protocol was frozen"（08:24–25；07:151–152 同） | 正式检索首 run 02:51:12，tag 02:46:35（同日、冻结后）；预试检索 09-20–23 | ✗ S2-01 |
| PROSPERO 不适用理由 | 08:25–29 | 与 03:28–30 一致 | ✓ |
| 协议哈希 | 08:33–35 全串 `5176d76b…dff6675`；03:25–26 缩写 | `shasum -a 256 protocol/protocol_v1.0.md` = `5176d76b3ae2225ced77c1936fe6965d83e8a88e1d3a241aef46cef84dff6675`；`git show protocol-v1.0:protocol/protocol_v1.0.md \| shasum -a 256` 同值；annotated tag → commit `ce6139e4`（2026-09-25 02:46:35 -0700）；工作区与 tag 无差异 | ✓ |
| 修订条数 | "All 17 (11 A series and 6 AM series)"（08:37–38；03:74–76） | `protocol/amendments.csv` 17 行：A-001–A-007、A-009–A-012（11，**无 A-008**）、AM-07–AM-12（6） | ✓（提示：补充文件 S2 将出现 A-008 空号，可在 S2 加一句说明） |
| 评审模型更换未登记 | 08:39–41；03:70–73；04:71–74；07:145–146 | `amendments.csv` 无此条；模型名仅见稿件 `README.md:76`，protocol/ 日志无记录 | ✓ 属实（批次号本身项目内无法核实，见 §10） |
| D-016 | "most arbitral functions … discharged … by an AI execution agent under the investigator's explicit authorisation, with every decision logged … investigator is arbiter of record and guarantor but does not claim to have adjudicated those items in person"（08:42–46；08:92–94） | `decision-log.md:24`（D-016）列举：门禁②（D-013）、校准放行与 C-2/C-3/C-4、G1 P4、A-R1–15、11 条改判、COI 口径（D-014） | ✓ 强度（"most"）与 Methods 03:41、04:80、07:127 一致 |
| 资助 | "to be confirmed by the author" | 无记录 | ✓ 诚实占位 |
| 利益冲突—本人研究 | "In one \cite{st022} the author is the first author … entered the primary analysis (1 of 28) … S7 (27 instead of 28)"（08:55–62） | `coi_records.csv` R01364 relation=author, first_author Daze Lu；`S3_final.csv:118` include=True；ST022 在表 5（8 比较）；`\SensSevenK`=27 | ✓ |
| 利益冲突—同组研究 | "the other shares a co-author … excluded at full-text screening by agreement of both reviewers"（08:56–58） | `coi_records.csv` R02860 relation=same_group, shared_author Ming Zhu；`S3_final.csv:375` include=False, X1, settled_by "both reviewers agreed" | ✓ |
| D-014 残留披露 | "a reviewer disagreement on either report would have been arbitrated by the author, who is not independent of them; no such disagreement arose, and the gap is disclosed rather than resolved"（08:63–65） | `decision-log.md:22`（D-014）残留条 | ✓ 已写 |
| 校准集含本人论文 | 08:65–66 | `rob_calibration_set.csv` 5 行，首行 ST022/R01364 | ✓ |
| 被纳研究作者 COI | "10 included studies … routed to the corresponding risk-of-bias domains … not removed by S7"（08:66–70） | `included_study_coi.csv` 10 行；D-022 | ✓ |
| 数据可用性 | 全部将来时 "will be deposited … will be recorded" | 文件均在项目内；尚未存放 | ✓ 时态正确（第 1 轮 S2-14 已改） |
| AI 使用 | 08:86–108 | 模型名缺、抽查未判、文本核对未完——均如实写为未完成 | ✓ 无"未做写成已做" |
| S7 "pre-specified" | 08:61–62 | A-007（2026-10-02）新增 | ✗ 见 S1-02 |

---

## 6. D-016 全文清扫（F）

逐条检索所有涉及研究者/执行代理动作的句子（investigator、author、arbiter、guarantor、AI execution agent、confirmed、judged、adjudicated、checked、verified、settled、drawn、awaiting）：

| 位置 | 表述 | 判断 |
|---|---|---|
| 01:41–43（摘要） | "disagreements settled under written adjudication rules applied by an AI execution agent on the author's authorisation" | ✓ 合规 |
| 03:38–49 | "Who did the work" 段：列出门禁、校准、口径、规则、分歧、提取分歧、自有研究处理均由执行代理代行；"We therefore do not describe arbitration as having been performed in person by the investigator" | ✓ |
| 03:229–231 | sentinel 清单 "proposed by the AI agents and confirmed item by item by the investigator (A-003)" | ✓ 属实：D-008 记用户（ARB）确认 12 篇生效 |
| 03:232–234 | "The gate decision (D-013) was taken by the AI execution agent and awaits the investigator's confirmation" | ✓ |
| 03:234–236 | D-011 "likewise awaits confirmation" | ✓ |
| 03:255–256 | "checked pair by pair by the AI execution agent" | ✓（第 1 轮 "manually" 已改） |
| 04:39–42 | 校准 "progression required κ ≥ 0.70"——未写谁放行；03:42–44 已把"calibration stages 的 pass decisions"列入执行代理代行事项 | ✓ |
| 04:53–63 | "The rules were applied by the AI execution agent under the investigator's authorisation (D-016); matters that the rules do not settle go to the investigator" | ✓ |
| 04:65–69 | "The samples were drawn; none had been judged at the time of writing" | ✓ |
| 04:102–112 | "Settlement was carried out by the AI execution agent … (D-016)" | ✓ |
| 04:77–81 | "the arbitral work was done by an AI execution agent under authorisation, not by the investigator item by item" | ✓ |
| 05:40–46 | "every such premise must be verified by the co-ordinating agent (D-032)"；RoB "disagreements … settled under written rules by the AI execution agent" | ✓（co-ordinating agent = 执行代理，D-032 日志由其撰写） |
| 05:54–55 | 自有研究 "appraised under a stricter standard"（被动） | ✓；注：D-014 记处理方案由用户选定，D-016 却把 "COI 处理口径（D-014）"列入代行事项——项目记录内部不一致，稿件按 D-016 写，见 §10 |
| 06:36–37 | "awaited settlement by the arbiter" | 可接受，建议改 "by the investigator"（S3-35） |
| 06:52–53 | "On a pair-by-pair check by the AI execution agent" | ✓ |
| 07:126–130 | "…by an AI execution agent acting on the investigator's explicit authorisation (D-016); the investigator is arbiter of record and guarantor but did not adjudicate item by item" | ✓ |
| 07:140–148 | "spot-checks … drawn but not judged" | ✓ |
| 08:42–46、08:92–96 | 同上，"most arbitral functions" | ✓ |

**结论：未发现任何"研究者本人裁定/本人核对/本人完成抽查"的违规表述。** 全文 "researcher" 一词已不出现（0 处），统一为 investigator。

---

## 7. 版面检查（G）

渲染：41 页全部 45 dpi 通看；p.1–3、7–8、10–11、20–27、29–30、37–38 以 80–220 dpi 细看（含表 5、表 11 局部裁切）。`main.log`：Overfull hbox 0 处；Underfull vbox 63 处（模板底部留白所致，版心底边 y≈625pt）。

| 页 | 现象 | 严重度 |
|---|---|---|
| 1–3 | p.1 满版；摘要 Results 段整体在 p.2；p.2 草稿框后余 3 行，Introduction 标题移至 p.3（正常）。底部大留白为模板版心所致（每页相同） | S3-41 |
| 4→5 | 引导句 "Four research questions organise the synthesis." 在 p.4 页底，列表在 p.5 | S3-42 |
| 8 | Table 2 内 X10 长条目可读；页面满 | — |
| 10 | Table 3 脚注标记 "5568 ᵃ" 有空隙；"overseas professional search (browser)" 被拉开；verbatim 开始 | S3-17、§2 |
| 10→11 | 检索式 verbatim 块跨页断开 | S3-43 |
| 18 | 比版心短约 4.5 行（"3 Results" 整体移到下页） | 可接受 |
| 20 | 图 1（横排）：两臂四行结构正确、箭头正确、与正文/宏一致；`\scriptsize` 偏小；图占旋转页约 64%×55%，竖排时上方留白 9%、下方 27% | S3-44 |
| 21 | 表 4 首列 "compari-son / selec-tion / cri-teria" 断词 | S3-45 |
| 22–25 | 五个标题（3.2、3.3、3.4、3.5、3.5.1）集中在 p.22；3.5.1 正文到 p.25 才开始（横排浮动介入） | S3-46 |
| 23 | 表 5（横排）：不超边；列对齐正常，R 列左对齐；三个 ᵃ 标记可见；脚注 "aPeer-reviewed" 无空格 | S3-16、S3-47 |
| 24 | 图 2：清晰可读；刻度/越界标签 1 位小数；空心圆在 x≈19 pp | S3-10、S3-48 |
| 25–30 | 表 6–11 均在版心内；表 7、9、10、11 文字列两端对齐致断词与拉开；表 11 "−0" | S2-02、S3-45 |
| 29 | 表 9 S2 行全 "–"（与正文一致） | — |
| 35–37 | Declarations 标题无编号（模板 \section*），可读；References 从 p.37 起 | — |
| 37–41 | 参考文献 [1]–[50]；**不印 DOI**（全文 "doi" 仅 3 处，均为正文）；5 对重复 | S1-01 |
| 书签 | Declarations 各小节与 References 无书签；Acknowledgements 嵌套于 Supplementary information 之下（hyperref 3 条 level 警告） | S3-40 |
| 空白页 / ?? / 未展开占位 | 无 / 无 / 无（作者信息、资助、注册号为有意占位） | — |
| 标题落页底 / 图表与注分离 / 表格跨页断裂 | 无 / 无 / 无（全部为浮动体） | — |

**DOI 说明**：本地 `sn-nature.bst:674` 定义了 `FUNCTION {format.doi}`，但全文件唯一的调用点是 `article` 函数内的 `%%  format.doi output`（第 1327 行，已注释），`inproceedings`、`misc` 等函数从不调用它（它们只调 `format.eprint`/`format.url`）；与模板原件 `bst/sn-nature.bst` 的差异只有 `format.in.ed.booktitle` 的一处修正（本地副本头部有说明）。因此 50 条参考文献一条 DOI 都不印，arXiv 预印本只印 "ArXiv:xxxx"。是否启用 `format.doi` 取决于 npj Digital Medicine 现行作者指南（本稿 README 已列为待核对）。

---

## 8. 回归核对（H）

### round1_citations_consistency.md
| 条目 | 状态 | 说明 |
|---|---|---|
| S1-01 MedicalAgentsBench/MedAgentBoard 表述 | 已修复 | 02:33–37、07:62–78 按各自原文结论分别表述 |
| S1-02 D-016（摘要、讨论） | 已修复 | 01:41–43、07:126–130 |
| S1-03 注册时态 | 已修复（新引入 S2-01） | 不再用过去时；但"检索在冻结前已跑"一句不准确 |
| S1-04 `\StudR` 口径 | 已修复 | 01:66–67、01:101–102、06:494–495 |
| S1-05 zhu2505 年份 | 已修复 | 2025、doi、Datasets and Benchmarks Track |
| S1-06 tang2311 出处 | 已修复 | Findings of ACL 2024、doi |
| S1-07 tang2503 作者/双 DOI | **修复有误** | 作者已改为 Shao 第一 13 人；但两个 DOI 分别留在 `tang2503`（101658）与 `st065`（101610）且都被引用 → S1-01 |
| S1-08 chen2503 发表版 | 已修复 | Findings of ACL 2026、doi |
| S1-09 pm* 虚构条目、elshaer2510 类型 | 已修复 | pm* 已删；elshaer2510 为 @article（未被引用） |
| S1-10 bbl 过期、DOI 不印 | 已修复 / 确认 | bbl 14:46 晚于 bib 12:08；DOI 不印为模板行为（§7） |
| S2-01 D-016 相邻（门禁、manually、被动语态） | 已修复 | 03:232–236、03:255–256、04:62、04:111、07:126 |
| S2-02 披露强度 most/part/certain | 已修复 | 全文统一 "most"（03:41、08:42、08:92）；04:80、07:127 不带量词但一致 |
| S2-03 D-014 残留 | 已修复 | 08:63–65 |
| S2-04 过时 CITATION-TODO | 已修复 | 04:17–18 引 page2021prisma |
| S2-05 CITATION-TODO 清单 | 已修复 | 02:14–16、07:117–119 已有引用；02:26 仍留一条 CITATION-TODO（厂商宣传支撑，标注意愿可接受） |
| S2-06 wunderlich 语境 | 已修复 | "Outside medicine" |
| S2-07 来源数 | 已修复 | 11（摘要）/7+OpenAlex+3（方法）/7（结果）；表 3 脚注 a |
| S2-08 NonPublished 混池 | 已修复 | 73 = 17 + 56；补检 1/7 |
| S2-09 状态框补检待定 | 已修复 | main.tex:36–39 |
| S2-10 S 编号四义 | 已修复 | SB1–SB6、阶段用文字、Supplementary File/Table |
| S2-11 匹配术语 | 已修复 | core-three matched / strict(ly) / protocol-matched |
| S2-12 minimal/minimum | 已修复 | 全文 minimal |
| S2-13 英式/美式拼写 | 已修复 | 全文英式（organised、normalised、linearised、authorisation、labelled、towards）；无 -ize/-ization 残留 |
| S2-14 声明承诺时态 | 已修复 | 08:74–82 将来时 |
| S2-15 COI 记录号 | 已修复 | 08:56 引 st022；"shares a co-author" |
| S2-16 "Five judgements" | 已修复 | 06:448 |
| S2-17 $k$ 作臂数 | 已修复（新残留 S3-22） | 04 已删；02:43、02:121 以 $k$ 指自一致性采样数 |
| S2-18 表 5 年份口径 | 已修复 | 表 5 用报告记录年份（Tang 2024、Dong 2026、Shao 2026） |
| S3-02 缩写首现 | 部分修复 | GRADE/PRISMA/SWiM/PRESS/PICO/USMLE/MMLU/CNKI/OSF：PRISMA、SWiM、PRESS、PICO、USMLE、MMLU 已展开；GRADE、OSF、CNKI、AI、CI 正文未展开（S3-07、S3-08） |
| S3-03 MAS 缩写 | 已修复 | 正文不再用 MAS（仅公式下标） |
| S3-04 main pool | 部分修复 | 剩 "main screening pool"（表 3 脚注）、"title-and-abstract pool"（S3-12） |
| S3-05 249 rows / 195 comparisons | 部分修复 | 06:210–211 仍称 "249 such comparisons"（S3-03） |
| S3-06 Supplementary File/Table | 已修复 | 按 REVIEW_BRIEF 约定 |
| S3-07 摘要待定状态 | 已修复 | 01:54–58 |
| S3-08 "not consistently" | 已修复 | 02:33、07:64 |
| S3-09 "+4.70" 正号 | 未修复（保留） | 宏仍带正号；期刊排版阶段决定 |
| S3-10 注释漏 ACM | 未核（注释） | 不影响正文 |

### round1_editor.md
| 条目 | 状态 | 说明 |
|---|---|---|
| S1-01 上界接近 MID | 已修复 | 07:29–31 |
| S1-02 call ratio | 已修复 | 同上 |
| S1-03 MedMCQA 33 studies | 已修复 | 06:125–126 用 \BenchMedMCQAStudies |
| S1-04 表 5 加不平 | 已修复 | 表 4 加 Matching 行，七行和 103 |
| S1-05 researcher arbitrating | 已修复 | — |
| S1-06 单边 upper bound | 已修复 | 06:234–241、07:34–42 |
| S2-01 纳入研究无引用 | 已修复（引入 S1-01） | refs_included + 表 5 |
| S2-02 宏后空格 | 已修复 | PDF 无 "8654records" 类拼接 |
| S2-03 声明残句 | 已修复 | 08:100–104 渲染完整 |
| S2-04 S1/S2/S3 三义 | 已修复 | — |
| S2-05 标题含 PRISMA 号 | 已修复 | 标题干净 |
| S2-06 seven/eight | 已修复 | — |
| S2-07 摘要 "15 not finalised" | 已修复 | 01:56 |
| S2-08 摘要准入与 A-012 | 已修复 | 01:57–58 |
| S2-09 摘要 H4 | 部分修复 | 摘要 A 有（01:68），摘要 B 无（S3-29） |
| S2-10 摘要 B 无 AI 评审 | 已修复 | 01:95–96 |
| S2-11 框架措辞 | 已修复 | — |
| S2-12 S5/S6 并列 | 已修复 | 06:393–397 |
| S2-13 梯度/H1-H2 在讨论消失 | 已修复 | 07:199–202 |
| S2-14 agree in direction | 已修复 | 07:62–78 |
| S2-15 GRADE 表 | 已修复 | 表 11 逐维度（但引入 S2-02、S2-03、S2-07） |
| S2-16 RoB 28 项子集 | 已修复 | 06:158–163、表 6（引入 S2-04 的 "nearly every"） |
| S2-17 表 5 R 列注 | 已修复 | US$/tok 说明 |
| S2-18 内部文件路径 | 已修复 | 正文 0 处 |
| S2-19 引文追溯未执行 | 已修复 | 03:215、07:164 |
| S2-20 临床相关性/For practice | 已修复 | 02:23–26；07:179 |
| S2-23 发表状态因果措辞 | 部分修复 | 06:438–440 已改 "consistent with"；07:173 仍 "thus associated"（S3-34） |
| S2-24 图 1 占位 | 已修复 | TikZ 图 |
| S3-02 可见标点 | 部分修复 | 首句句号、小写 v3、R-/A 断行已无；"60 and 60"、"(136 and 136 respectively)" 未改（S3-23） |
| S3-03 硬编码节号 | 已修复 | 无 § |
| S3-04 (journal requirement)/R01364 | 已修复 | — |
| S3-05 k=2 格 CI、难度面板 | 已修复 | 表 8 无难度面板，k<5 不给 CI |
| S3-06 Shift/Robust 列、S6 ≥MID | 部分修复 | 两列已加；S6 ≥MID 仍 "–" 无说明（S3-15） |
| S3-08 摘要条目 9、Cochrane | 已修复 | 01:43–44、01:39–40 |
| S3-11 48/51 与 sentinels | 部分修复 | 分别称 "held-out set" 与 "sentinel papers"，仍未说明是两套集合 |
| S3-12 bbl 过期 | 已修复 | — |
| S3-14 表 4 注 | 已修复 | — |
| S3-15 时态 | 已修复 | 06:71–75 |

### round1_factcheck.md（与本报告范围相关）
| 条目 | 状态 |
|---|---|
| S1-01/02 StudR | 已修复 |
| S1-03 上界/MID | 已修复 |
| S1-04 StudUncertainty 15→11 | 已修复（宏 11） |
| S1-05 StudSeedStated 3→2 | 已修复（宏 2） |
| S1-06 NonPublished 混池 | 已修复 |
| S1-07 52/298 陈旧、"direct evidence"、"in-scope" | 部分修复：正文改用 81/431 与 "consistent with selective reporting"；表 11 仍印 52/298（S2-03） |
| S1-08 24/43 待裁 | 已修复（21/3、20/23） |
| S1-09 D-016 | 已修复 |
| S2-01 表 4 缺行 | 已修复 |
| S2-02 状态框 | 已修复 |
| S2-03 RoB 134/133 | 已修复（"1 study … had no rating"） |
| S2-05 摘要 "15 not finalised" | 已修复 |
| S2-06 S6 少 2 项 | 已修复（06:227–229） |
| S2-07 研究级"任一行"口径 | 已修复（06:491–493） |
| S3-01 带符号 shift | 已修复（ShiftAbs 宏） |
| S3-02 Five judgements | 已修复 |
| S3-03 S5 行 | 已修复 |
| S3-05 19 行推算 | 已修复（06:351–354） |
| S3-06 66% | 已修复 |
| S3-09 R 列 NR | 已修复（显示 US$ 值） |

### round1_methods_prisma.md（与本报告范围相关）
| 条目 | 状态 |
|---|---|
| S1-1 预试中位数 | 已修复（04:152–155 "in one study"） |
| S1-2 发表版已用于提取 | 已修复（03:68–70） |
| S1-3 先行综述 | 已修复（02:48–56、07:80–92） |
| S1-4 bootstrap 种子 | 已修复（05:107） |
| S1-5 A-R1–16 冻结 | 已修复（04:54–57） |
| S2-1 至 S2-20（EG 四键、五类抽样、MedXpertQA、四层成本、A-012 口径、DBLP/GS、门禁、RoB 修订、时态、D-014、门禁决定人、X10、文本转换、预试、五篇校准、OpenAlex 首跑、提取模型、方差比例、环境） | 全部已修复（逐条核对位置见 §5、§6 与各段；S2-21 D6→S4 已写为 OPEN DECISION 注释，正文 05:80–84 区分行级 flag 与 D6） |
| S3-1 "pre-registered" instrument | 部分修复（05:16 已改 "specified in the frozen protocol"；05:75 "pre-registered floor" 漏网，S2-05） |
| S3-2、3、4、5、6、7、9、10、12–18 | 已修复（抽核：13f "median of study-level medians"；"predicate … or deterministic re-selection"；SWiM 句；"another independent AI agent"；"excluding OpenAlex"；"All exported searches"；dev/formal runs；"investigator"；SB 边界；D-021；D3 定义；"one row, or one tie set"；表 3 覆盖期） |

**回归小结**：第 1 轮四份报告的 S1 共 30 条（citations 10、editor 6、factcheck 9、methods 5；同一问题在多份报告重复出现者按各报告分别计），29 条已正确修复，1 条修复有误（citations S1-07 → 本轮 S1-01）；主要 S2 条目绝大多数已修复，部分修复 7 条（citations S3-02/S3-04/S3-05、editor S2-09/S2-23/S3-02/S3-06/S3-11、factcheck S1-07、methods S3-1），未修复 1 条（citations S3-09 正号，属风格选择）。本轮新发现的问题集中在：合并引用键引入的重复条目、"pre-specified" 对 S7–S9 的用法、声明中的注册理由句、表 11 的 "−0" 与双值。

---

## 9. 已核对且无误的要点

- 参考文献 50 条中 45 篇不同文献的作者、题名、年份、卷/期/页与 Crossref（按 DOI）逐字段一致：28 条纳入研究 + 17 条 refs.bib 被引条目（方法学 9 条、两篇基准、MedAgents 等）全部相符；差异只有 "and others" 截断、Crossref 题名中的不间断空格、LaTeX 重音转义。`yun2604`/`st002`（ICLR）与 `st104`（COLM）无 DOI，Crossref 不可查，按题名/年份与项目记录一致。
- 正文所有引用键均在 .bib 中；`main.blg` 只有一条卷/期警告（wang2511）；无 undefined citation/reference；PDF 无 "？?"。
- 正文以作者名指代文献处只有表 5 的 "Xxx et al. (year)"，与 bbl 第一作者、年份一致（Tang 2024、Shao 2026、Zhu 2025、Dong 2026、Yun 2026…）；"MedAgentBoard"、"MedicalAgentsBench" 作为系统名出现，与条目题名一致。
- 3 条 `pub_verified=false`（st079、st115、st129）：表 5 带上标 ᵃ、表注有解释、正文 06:130–132 说 "marked in the table"、bbl 均为 arXiv 条目——三处一致。
- 参考文献不印 DOI：确认（§7）。
- 协议 SHA-256、tag commit、17 条修订（11+6）、A-012 日期、A-011 日期、COI 两记录状态与 S7 计数、校准集 5 篇含本人论文、被纳研究 COI 10 项——均与项目记录一致（§5）。
- 注册"尚未提交"属实；声明中所有承诺均为将来时，未发现把未做写成已做。
- D-016：全文 18 处相关表述逐一核对，无违规（§6）。
- 数字自洽：流程两臂各步加减（图 1 与正文一致）；表 4、表 5（n 列和 195）、表 6（各列和 28；Overall 17/11/0）、表 8（SB/A 计数与表 5 逐项一致；CI 仅 k≥5）、表 9（Shift/Robust 与正文一致）、表 11（1+1+1+0+2=5）；R 分单位 33+21+16=70 行、4+2+4=10 项；81/249=33%；149/249=60%；129/195=66%；4.70−0.15=4.55；4.88−2.49=2.39。
- 英式拼写统一；无 e.g./i.e./etc.；引号用 ``` `` ```/`''`；破折号 `---`、范围 `--`；百分号前无空格；括号逐段平衡；无重复词。
- 章节交叉引用：13 个 `\ref` 标签全部存在且唯一；"Section 2/3.5.1/3.7" 指向与语境相符；文字式引用 "(Synthesis methods)"、"(Data items)"、"(Principal findings)"、"(see Study characteristics)" 均有对应标题。
- 图表编号连续、全部被引用、无未被引用者。

## 10. 未能核实的事项

1. MedicalAgentsBench 应引 101610 还是 101658：Crossref 只显示二者为 article/erratum 型互指关系；须出版社页面确认（本轮只允许 DOI 请求，未做题名检索）。
2. `st063` 第 6 作者 "Wang, Wang"（Crossref）与 "Wang, Zixiang"（arXiv/`zhu2505`）孰是：须 NeurIPS 论文集页面。
3. st079、st115、st129 是否已有同行评审版（是否仍应为 `pub_verified=false`）：只能题名检索，本轮未做；项目侧 A-012 候选核实亦未完成（REVIEW_BRIEF 已列为未决）。
4. 第 17–20 批评审模型更换：`protocol/` 日志无记录，模型名与批次号只见于稿件 `README.md:76`；稿件已如实标注未登记。
5. D-014 处理方案由用户选定（D-014）还是执行代理代行（D-016 列举）——项目记录内部不一致；稿件按 D-016 写，无法从记录判定孰是。
6. GRADE "evidence-map 12%" 的分母：`grade_reconciled.json` 理由与脚本正则均未记录分母。
7. npj Digital Medicine 作者指南对 DOI、摘要字数、参考文献数的要求：未核对（README 已列待办）。
8. 模板底部大面积留白（版心仅占页高 66%）与摘要跨页行为是否为 sn-jnl 在 A4 下的预期：未与模板示例 `sn-article.tex` 比较编译（不在稿件目录运行 latexmk）。

---

## 附：本报告使用的可复现命令

- 去注释（保留 `\%`）：`python3 -I` 脚本对每行 `re.search(r'(?<!\\)%')` 之前的部分保留；随后 `re.finditer(r'\b([A-Za-z]{2,})\s+\1\b')`、`\S  +\S`、`\w\s+[,.;:]`、`??`/`\todo`/`TODO`；括号平衡按空行分段逐段计数。
- 拼写：`grep -o -i -E '\b[a-z]+(is|ys)(e|es|ed|ing|ation)\b|\b[a-z]+our(s|ed)?\b|…'` 与 `\b(iz|yz)…` 两组对照。
- 宏与加总：`grep -n '^\\newcommand{\\…}' numbers_extra.tex`；表 5 n 列 `awk -F'&'` 求和。
- 版面：`pdfinfo main.pdf`（41 页）；`pdftoppm -r 45/80/110/220 -png [-x -y -W -H]`；`pdftotext -bbox` 取每页最后文字 y 坐标；`grep -n 'Overfull\|Underfull' main.log`；`cat main.out`。
- 参考文献：`cat main.blg`；`grep -n format.doi sn-nature.bst`；`diff sn-nature.bst bst/sn-nature.bst`；Crossref：`urllib.request` GET `https://api.crossref.org/works/<DOI>`，`User-Agent: citation-checker/1.0`，只含 DOI。
- 协议与修订：`shasum -a 256 protocol/protocol_v1.0.md`；`git show protocol-v1.0:protocol/protocol_v1.0.md | shasum -a 256`；`git log -1 --format='%H %ci' protocol-v1.0`；`git cat-file -t protocol-v1.0`；`cat protocol/amendments.csv`。
- 检索时间：`head search/search-log.csv`（`pubmed_dev_20260925T025112`）。
- 修订与分析时序：`git log --format='%h %ci %s' -- protocol/amendments.csv analysis/outputs/analysis_provisional.json`。
