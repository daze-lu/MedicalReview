# Round 1 编辑评审（处理编辑 + 外审人视角）

> 评审日期：2026-12-15。稿件：`paper/npj-Digital-Medicine/`（main.pdf 编译于 11:45:25；parts/*.tex；数字取值见 numbers.tex / numbers_extra.tex）。

## 0. 评了什么、没评什么、方法

**评了**：这篇工作草稿作为一篇论文的质量——读者第一遍的收获、论证链（引言→方法→结果 RQ1–RQ4→讨论→结论）、客观性与证据强度、贡献是否清楚、可读性与简洁性、图表、对 npj Digital Medicine 读者的适配、16 项质量要求打分；另外从读者角度检查了编译稿（交叉引用、占位框、表格可读性）。

**没评**：数据来源与流水线正确性（另有核查员）；搜索/筛选/提取的事实核对；PRISMA 2020 清单逐条核对（只从读者角度指出影响理解的地方）。按任务要求，**综述本身未完成（未定稿记录、A-012 未落地、H1–H4/梯度/δ_base/Pareto 未算）不扣分**，只审"在已知状态下有没有说清、有没有说过头"。但有两类例外我照常计入：与完成度无关的稿件缺陷（纳入研究未引用、表格加不平、宏口径用错），以及稿件自己声明的规则没有做到（GRADE 表、D-016 措辞）。

**方法**：通读 `REVIEW_BRIEF.md`、`WRITING_BRIEF.md`（§1/§5/§8/§10）、`README.md`、`main.tex`、全部 `parts/*.tex`、两个宏文件；`pdftotext -layout` 通读 35 页编译稿并用 `pdftoppm` 渲染第 18/21/24 页看表格；`main.log`/`main.blg` 查未定义引用与超宽；对可疑数字回到 `numbers_extra.tex`、`emit_manuscript_numbers.py`、`analysis/lib/estimators.py`、`analysis/outputs/exclusion_decomposition.csv` 核实。只读，未改任何文件（临时渲染图写在 /tmp 并已删除）。

**一句话总评**：这是一份诚实到近乎自我否定、方法学自觉很高、但**框架失衡且读者界面粗糙**的草稿。核心信息（增益取决于对照怎么选）是对的、四处基本一致；问题在于主分析结果（+4.70 pp，CI 全部高于 MID，对 8 个可算的敏感性分析中的 6 个稳健）被系统性地压在 S6 之下，多处措辞把"证据分不清"写成了"没有优势"；另有 6 处读者可见的事实/口径错误，以及一批让人读不下去的机械问题（宏后空格被吞、PRISMA 条目号当标题、内部文件路径、S1 三义）。

---

## 1. 读者第一遍读下来的收获

**核心信息能否一两句复述**：能。"LLM 多代理系统在医学考试题上的增益取决于对照：对方案匹配基线中位 +4.70 pp，对同研究最强单代理 +2.00 pp（CI 含 0）；现有证据分不清协作与更多推理预算；GRADE Very Low。"这是摘要 A/B、讨论首段、结论四处共同的信息，**是同一件事**。

**四处说法强弱对比**（由强到弱）：

| 位置 | 说法 | 强度 |
|---|---|---|
| 结论 `07_discussion.tex:169-175` | "multi-agent systems **have not been shown to outperform strong single-agent approaches** for this task" | 最强：把"最强单代理（同研究）"推广为"strong single-agent approaches"，且不提主分析对 6/8 敏感性分析稳健 |
| 摘要 B `01:84-86` | "comparator-dependent and **is not established** against the strongest single agent" | 次强 |
| 摘要 A `01:55-57` | "it is **modest** against a protocol-matched baseline and is not distinguishable from zero against the strongest single agent" | "modest"与数字不符：+4.70 [3.00, 6.30] 整个区间高于 MID 2.0 两倍以上，74% 比较达 MID（`numbers_extra.tex:125-129`） |
| 讨论首段 `07:18-30` | "**apparent** benefit depends on the comparator … a statement about what the available evidence can distinguish, not a demonstration that multi-agent systems cannot help" | 最谨慎、最准确；但"apparent"一词又把主分析结果预判为"表面上的" |
| 标题 `01:15` | "Accuracy gains and inference cost of LLM MAS on medical examination questions" | 中性；但"inference cost"承诺过多（调用口径只有 4/28 项研究），且没有承载全文的核心信息 |

**判断**：四处说的是同一件事，但结论处明显比讨论首段强；"apparent"（讨论）、"decides"（结果 3.5.1 小标题）、"modest"（摘要）三处措辞需要统一到讨论首段那种"证据分不清"的口径。详见 S1-06、S2-11。

---

## 2. 论证链：引言承诺 → 结果兑现 → 讨论回应

| 引言承诺 | 结果兑现 | 讨论/结论回应 | 判断 |
|---|---|---|---|
| 主问题：ΔAcc 与 R 的权衡（`02:78-83`） | ΔAcc 兑现；R 只有 10/28 项研究、调用口径 4 项，无法做 ΔAcc–R 联合分析（`06:333-346`，如实） | 讨论承认"can indicate the order of the cost but cannot present a frontier"（`07:37-43`） | **如实**，但引言 (1) "Paired dual outcomes" 的承诺应降调 |
| 贡献 (2) "comparator-strength gradient: results are organized from the weakest to the strongest comparator"（`02:67-70`，现在时） | 只算了最后一个点（S6），明说"computed only for its last element"（`06:251-254`） | **讨论全文未提"gradient"**，未说明这条贡献尚未兑现 | **承诺未兑现且未交代**（S2-13） |
| 贡献 (3) EG 分层（`02:70-73`） | 40 个 EG，但 33% 行无法确定 split/sampling（`06:139-142`） | 讨论未提这 33% 对分层的削弱 | 部分兑现，局限未回应（S2-13） |
| RQ1（基线/EG/δ_base） | 仅 S6 一格；δ_base 未算 | — | 明确搁置，可接受 |
| RQ2 + H1、H2 | 描述性亚组；H1/H2 未检验，明说"no result claimed"（`06:266-271`） | **讨论与结论完全未提 H1、H2** | 搁置未交代（S2-13） |
| RQ3 + 机制 + 成本 | 机制表只描述；成本分三种单位；ICAR 未算 | 回应 | 如实 |
| H4（最尖锐检验） | 未运行，明说（`06:348-352`） | 讨论首段回应 | **但两版摘要都没提**（S2-09） |
| RQ4 + H3 | 2/28 项分层，降为数据可得性调查（`06:354-364`） | 回应 | 如实，且"absence is itself a finding"写得好 |
| GRADE Very Low | 表 11 | 结论用"With Very Low-certainty evidence" | 相称，但见表 11 缺维度细节（S2-15） |

**结论**：方法→结果一一对应做得好；**引言→讨论有两处断链**（对照梯度、H1/H2），摘要漏 H4。RQ1–RQ4/H1–H4 在引言提出、结果逐条回应，但讨论只回应了 H4 与 RQ4。

---

## 3. 客观性与证据充分性：超出证据强度的句子

稿件**没有**"单调/梯度/证明/显著"类过度声明（已逐词检索，见 §11 已核对项），对零结果与未分析的披露是模范级的。问题集中在**反方向的过度**——把"分不清"写成"没有"。GRADE 为 Very Low，结论措辞总体相称，但下列句子需要改：

| 位置 | 原句 | 问题 |
|---|---|---|
| `07:24-26` | "its upper bound lies close to the minimal important difference (MID) of 2.0 pp" | **事实错误**：S6 上界 +4.50（`numbers_extra.tex:215`），是 MID 的两倍多；是**点估计** +2.00 恰等于 MID（S1-01） |
| `06:229` | "**The comparator decides whether a gain is seen.**" | 因果 + 二元措辞；S6 与主分析还差 2 项研究（26 vs 28） |
| `07:18` | "the **apparent** benefit depends on the comparator" | 预判主分析为"表面" |
| `07:72-74` | "The matched-baseline estimate should accordingly be read as an **upper bound** on what collaboration adds" | 单边：方法 13f 自己说 S6 "imports winner's curse"（`05:145-148`），即 S6 偏向零；两者是上下界，正文只讲一边（S1-06） |
| `01:56` | "it is **modest** against a protocol-matched baseline" | 与 CI 全在 MID 之上、74% 达 MID 不符（S2-11） |
| `07:173-175` | "have not been shown to outperform **strong single-agent approaches**" | 把"同研究最强单代理"推广为一类方法（S2-11） |
| `06:429-431` | "it **indicates** that studies reporting small or negative gains are less likely to reach peer-reviewed publication" | 跨研究的发表状态比较，混杂模型代际、基准、时间；应改"is consistent with"（S2-23） |
| `07:52-55` | "These results **agree in direction** with … MedAgentBoard and MedicalAgentsBench, which … found the frameworks not superior" | Table 6 里 MedicalAgentsBench（ST065）自身在主分析中 ΔAcc = **+5.00**（30 个比较），MedAgentBoard −2.65；读者会问"方向一致？"（S2-14） |
| `07:146` | "a multi-agent system **is justified only where** …" | With Very Low 证据，作为**报告标准**提出可以，作为"justified"的规范性判断偏强；建议改为"should be adopted only where"并限定为 evaluation context |
| `06:382-384` | "S5 … and S6 … both variants fail the robustness rule" | S5 位移 −1.29 < MID、无反向，仅因"比较数减少 86% > 50%"失败，而这是 S5 定义决定的（28/195 永远 < 50%）；与 S6 并列误导（S2-12；`estimators.py:85-97` 已核实） |

亚组表（Table 8/9）措辞是对的（"between-study contrasts, not controlled comparisons"、"hypothesis-generating"），没有把描述性亚组说成发现。

---

## 4. 贡献是否清晰

引言点明的空白（`02:56-61`）：无人同时做 (i) 同研究配对比较 + (ii) 按 evaluation group 分层的显式成本分析。讨论的"What the review adds"（`07:57-59`）：系统样本 + 预设匹配基线 + 对被禁止的对照规则的预设检验（S6）+ 确定性评级。

**判断**：相对于 MedAgentBoard / MedicalAgentsBench 这类受控基准，本文的增量是：(a) 把"对照规则"本身变成可量化的对象（主分析 vs S6 的 −2.39 pp 位移，并触发预设稳健性规则）；(b) 28 项研究的报告实践调查（12 项有任何成本信息、3 项报告种子、2 项公开逐题预测）；(c) 一个可复用的偏倚风险工具与 GRADE 适配。这三点稿子都有素材，但 (a) 被"apparent/decides/upper bound"的框架拖累，(b) 埋在 3.8 节末尾与 4.4 节，(c) 没有被当作贡献来陈述。另外与两篇基准研究的"方向一致"说法自相矛盾（S2-14），必须解释清楚，否则审稿人会认为作者误读了基准研究的结论。

---

## 5. 可读性与简洁性

**术语首现**（多数已定义，例外如下）：
- **S1/S2/S3 三义**：筛选阶段 S1/S2/S2b/S3（`04:22-29`）、敏感性分析 S1–S9（`05:139-151`、Table 10）、规模带 S1–S6（`04:186`、Table 6 表注、Table 8）。读者在 Table 8 看到 "S1 (≤4B)"，翻到 Table 10 看到 "S1 Exclude studies at high risk"，再翻方法看到 "S1 (title)"。（S2-04）
- Type A 在 13a 定义（`05:88-91`），结果再用，可；core3/strict 在 13f 定义，可；MID 引言定义，可；k/n 在 Table 7 表注定义，可；D1–D6 2.8 定义，可；"行级中位数 vs 研究级中位数"在 13d 定义（`05:120-124`），可，但 Results 3.5 开头又重复一遍。
- EG 在引言 (3) 与 2.2 各定义一次，可。
- RRB/CEI/ICAR 定义了但全文没有一个数值——定义可移补充材料。

**句长**：正文 394 句，中位 25 词，p90 = 58 词，p95 = 82 词；>45 词的句子占 17.5%。最差的几处：`03:275-295`（PRESS 段两个约 70 词的句子）、`04:184-204`（一个约 200 词的"句子"列完整个 codebook——应为表）、`05:138-153`（一个 118 词句子列 S1–S9，与 Table 10 重复）、`06:193-198`（准入条件 (i)–(v) 一句）、`06:438-452`（GRADE 五维一句 120 词）。

**重复**（摘要—结果—讨论必要重复除外）：
- D-016（AI 执行代理行使仲裁）披露 **5 次**：`03:45-54`、`04:15-17`、`04:85-88`、`07:92-102`、`08:47-50` + `08:96-99`
- 评审模型更换 **5 次**：`03:68-73`、`04:71-76`、`07:104-107`、`08:42-46`、`08:94-96`
- 抽查"已抽出未判定" **4 次**：`03:53-54`、`04:63-68`、`07:115-116`、`08:100-101`
- ArmA/ArmB 数字 **3 次**：Table 7、`06:238-244`、`07:97-100`
- 报告实践数字（StudCostAny/StudMultiRun/StudPredPublic）**3 次**：`06:472-484`、`07:76-78`、`07:150-152`
- "两个同模型实例不独立" **3 次**：`04:78-81`、`07:94-97`、`08:101-102`
- "113 of 771 未获取" 2 次：`06:34-35`、`07:114-115`

**篇幅**（含表注的粗估）：引言 ~910 词（目标 ~800，可）；方法 **~6,000 词（目标 ~3,000，约两倍）**；结果 ~4,200（目标 ~2,500，含表格文字，实际偏高约 50%）；讨论 ~1,740（目标 ~1,800，达标）；声明 ~1,100（与 Methods 大量重复）。

**段落顺序/删移建议**：
- 移补充材料：PRESS 两轮细节（R1–R11、四类缺陷、byte-reproducible）`03:275-295`；去重脚本实现 `03:329-334`；12 篇文本审计 `04:107-112`；行粒度裁决细节 `04:114-128`；预试第五层删除故事 `04:173-178`；10b 的 codebook 全列 `04:184-204`；IN1–IN7/X1–X11 两张表（Table 1/2）合并为一张进补充；Table 4（5 行）并入流程图；Table 9（重叠亚组）进补充。
- 删：4.4 "For future reviews" 活综述段可压成一句；3.5 开头对 13d 的复述。
- 顺序：3.1 补充检索臂一段（`06:64-81`）17 句"N were X"没有流程图根本读不懂（S2-24）；建议先给两臂并排的紧凑流程表，再给细节。

**内部文件路径当引用**：`protocol/execution-log.md, E-031`（`04:19`）、`design/plan.md §9.4`（`04:116`）、`extraction/row_grain_ruling_v1.md, decision D-017`（`04:118-119`）、`design/plan.md §2.1`（`04:159`）、`design/plan.md §7.3`（`04:182`）、`screening/S3/adjudication_rules_v1.md`（`04:55-56`）、`extraction/schema_v1.6.json`（`04:99-100`）、`protocol/codebook_v1.0.md`（`04:185`）。期刊读者拿不到这些文件；读起来像内部技术报告。应改为"Supplementary S2/S7"并保留标识符（S2-18）。

---

## 6. 图表逐个评估

| 表/图 | 必要？ | 能看懂？ | 更好的呈现 / 缺什么 |
|---|---|---|---|
| Table 1 IN1–IN7（`03:93-110`） | PRISMA 5 需要 | 可 | 与 Table 2 合并进补充材料，正文一句话概括 |
| Table 2 X1–X11（`03:112-133`） | 同上 | 可；X10 是一段解释不是代码 | X10 改为正文；其余进补充 |
| Table 3 来源（`03:209-236`） | 必要（PRISMA-S 6） | 可 | OpenAlex 行应注明"records entered the supplementary arm"（S2-06） |
| Table 4 排除码（`06:45-62`） | 信息量低（5 行） | 可 | 并入流程图或补充 |
| Table 5 16b 边界（`06:112-130`） | **必要且有趣**（134→28 的原因） | 行加不平：67+19+6+4+1+4 = 101，正文说 103；缺 "match_level not core3/strict = 2"（S1-04） | 加缺失行；给准入条件编号 1–7 以示"固定顺序" |
| Table 6 特征表（横排，`06:144-164`；`tables/tab_primary_studies.tex`） | **必要** | 可读，但**不可用**：只有内部编号 STxxx 与截断标题，**无任何引用**；全文 19 条参考文献没有一篇纳入研究（S2-01）；无 RoB 列；R 列只有 4 项有值而正文说 10 项（S2-17）；按 ST 编号排序无意义 | 加"第一作者（年）[参考文献号]"列、RoB 列、对照类型列；R 列注明"calls only; 6 further studies in tokens/USD"；按年份或 ΔAcc 排序 |
| Table 7 主分析/S6/两臂（`06:207-227`） | **必要** | 可；ArmA/ArmB 行属过程透明性，放主表喧宾夺主 | 两臂行移到 4.3 或补充；S6 行补 "≥MID" 列 |
| Table 8 亚组（`06:273-304`） | 描述性 | 可；k=2 的格给出退化 CI [+18.10, +18.60]；难度面板与 RQ4 正文重复 | k<5 不给 CI（难度行已如此）；难度面板删；或整表进补充，正文留两句 |
| Table 9 机制（`06:313-331`） | 低（重叠亚组、不作比较） | 可 | 进补充 |
| Table 10 敏感性（`06:388-420`） | **必要** | 可；Shift/Robust 挤在表注 | 加 Shift、Robust 两列 |
| Table 11 GRADE（`06:456-470`） | **必要** | 不够：Methods 2.12 承诺"每维度给出阈值与观察值"（`05:214-218`），表中只有维度名 | 改为每维度一行：阈值 / 观察值 / 降级（S2-15） |
| Figure 1 流程图（占位，`06:23-27`） | **缺它读者无法理解主要筛选结果** | 占位框清楚（已渲染确认） | 没有它，3.1 节两臂流程段落不可读（S2-24） |
| **缺的图** | | | (i) **逐研究点图**：28 项研究级中位数排序 + 总中位线，每研究两点（主分析 vs S6）连线——这是直接支撑核心信息的那张图，数据已齐全，Supplementary S6 的"ranked dot plot"应上主文；(ii) **RoB 红绿灯 + 汇总条**：60% 研究高偏倚，读者需要知道是 D1 还是 D6 驱动；(iii) ΔAcc–R 散点——数据太稀（4 项调用口径），可不做 |

---

## 7. npj Digital Medicine 的适配

**相关性表达**：引言（`02:12-27`）完全从基准评测角度写，**没有一句告诉临床/数字医疗读者为什么要在意考试题上的多代理增益**（例如：MCQ 基准被广泛用作临床推理能力的替代指标并被厂商用于宣传；多代理框架正被包装为临床决策支持）。GRADE 间接性降级讨论了"考试 ≠ 临床"，但那是防御，不是动机。

**Implications 是否落地**：4.4 "For practice"（`07:143-148`）实际是一条**评估/报告标准**，不是实践指导，且开头就说"不是临床价值证据"——对临床读者这一段等于空转。建议改为 "For evaluation and procurement of clinical LLM systems"：医院/企业在评估以考试增益为卖点的系统时，应要求最强单代理基线、等预算自一致性对照与逐题成本。"For research" 的五条最低报告集（`07:152-160`）是本文对 npj 读者最有用的产出，应提到摘要（已提三条，可）。

**作者指南**：我没有查，也不臆造具体数字。专业估计（**需核对**）：npj 系列摘要通常约 150–200 词、不带小标题（摘要 B 168 词符合；摘要 A 443 词只能作 PRISMA 清单版）；正文一般无硬上限但 Article 多在 3,000–5,000 词；主文展示项通常建议 ≤ 6–8 个（图表合计）；参考文献无硬上限但多在 50–70。按此估计，本稿正文约 13,000 词、11 表 1 图，**方法需压缩约一半，主文图表减到 6 个左右**（Table 3、5、6、7、10、11 + Figure 1）。

**其他期刊适配点**：回顾性注册 + AI 全程评审 + 单人团队——npj 的编辑会要求 OSF 注册号落地、AI 使用声明完整（目前有残句，S2-03）、以及至少一个人类第二评审的抽查结果（目前 0/674 条已判定）。这类"方法学/基准评测系统综述"投 npj Digital Medicine 的合理性需要在 cover letter 里论证（临床 LLM 评估方法学是该刊范围），稿内可通过引言一句 + 4.4 节改写体现。

---

## 8. 16 项质量要求打分（1–5）

| # | 项目 | 分 | 一句理由 |
|---|---|---|---|
| 1 | 逻辑性 | 3 | 方法→结果→讨论链条完整，但引言三条贡献中"对照梯度"与 H1/H2 在讨论中消失；"upper bound"单边解释与 13f 自述的 winner's curse 矛盾 |
| 2 | 完整性 | 2 | 28 项纳入研究无一篇被引用、Table 6 无引用列（与完成度无关）；Results 3.4 是空壳；RoB 缺 28 项子集与维度分布；GRADE 表未按自定规则给阈值/观察值；摘要缺 A-012 与 H4 状态 |
| 3 | 必要性 | 3 | 大量过程细节（PRESS R1–R11、去重实现、12 篇审计、行粒度裁决、预试第五层）属补充材料；声明部分与 Methods 重复 |
| 4 | 可读性 | 3 | 英文总体清楚；但 S1 三义、PRISMA 条目号当小标题、内部文件路径、宏后空格被吞（"8654records"）、两处可见标点错误、多句 >100 词 |
| 5 | 可复现性 | 4 | 协议哈希、种子、bootstrap 规格、裁决规则、宏生成器都写到可复现粒度；扣分：OSF/DOI 占位、H1–H4 未运行、抽查 0 判定 |
| 6 | 简洁性 | 2 | Methods ~6,000 词 vs 目标 ~3,000；D-016 ×5、模型更换 ×5、抽查 ×4、两臂数字 ×3、报告实践数字 ×3 |
| 7 | 一致性 | 3 | 宏驱动使核心数字跨节一致（好）；但 7 vs 8 个来源、"call ratio for 10" vs 4、MedMCQA 研究数宏用错、Table 5 加不平、摘要"15 reports not finalised"、摘要准入标准与 69 份预印本矛盾 |
| 8 | 连贯性 | 3 | M–R–D 基本一一对应；H1/H2 与对照梯度在讨论中断链；MedAgentBoard/MedAgentsBench "方向一致"与 Table 6 的 +5.00 冲突未解释 |
| 9 | 相关性 | 4 | 紧扣 RQ1–RQ4，报告实践节有正当理由；扣分：未对期刊读者说明临床相关性 |
| 10 | 客观性 | 3 | 对未分析与不利事实的披露是模范；但"apparent/decides/upper bound/modest/not shown to outperform strong single-agent approaches"把"分不清"写成"没有"，发表状态比较用了因果措辞 |
| 11 | 准确性 | 3 | 宏驱动数字准确；但"upper bound close to MID"、"call ratio for 10"、MedMCQA 研究数、Table 5 和四处可见错误 |
| 12 | 研究有效性 | 4 | 配对差、研究为推断单位、聚类 bootstrap、预设 MID、禁止计票、S6 预设——方法学选择正确；扣分：S5 在该规则下永远不可能稳健（结构性缺陷未说明）；S6 的解释未按其偏倚方向处理 |
| 13 | 证据充分性 | 3 | 结论大体与 Very Low 相称并明说限制；扣分：核心负面措辞依赖 n=26、CI 宽达 [−1, +4.5] 的 S6；成本结论依赖 4 项研究（已说明） |
| 14 | 贡献清晰性 | 3 | 空白陈述清楚，"what the review adds"一句到位；扣分：与两篇基准研究的增量因"方向一致"说法而模糊；报告实践调查未作为贡献陈述 |
| 15 | 适用边界与透明性 | 4 | 考试≠临床、AI 评审、回顾性注册、预印本代价、模型更换、D-016 全部披露；扣分：摘要与讨论 4.3 又回到"researcher arbitrating" |
| 16 | 引用可靠性 | 3 | 所有 19 个引用键都在 refs.bib、无虚构、占位用 CITATION-TODO；扣分：纳入研究零引用；引言首句与污染声明仍是 CITATION-TODO；PDF 参考文献过期显示占位作者 |

**平均分：50/16 = 3.1**。**最低三项**：完整性（2）、简洁性（2）、以及并列 3 分中我认为最影响稿件的**客观性**（核心信息的措辞方向）——若按纯分数排序，第三低为 3 分组中的任意一项，我按重要性取客观性。

---

## 9. 外审人最可能要求修改的 5 件事（按重要性）与发表最低条件

1. **平衡框架**：主分析 +4.70 [3.00, 6.30]、74% 达 MID、对 6/8 可算敏感性分析稳健，却被"apparent/decides/modest/upper bound/not shown to outperform"层层压低；外审人（尤其做多代理的）会要求把两个估计写成上下界、删掉"apparent"与"modest"、修正"upper bound close to MID"、S5 与 S6 分开说。
2. **引用纳入研究并提供逐研究证据表与图**：Table 6 加引用、RoB、对照类型；主文放逐研究点图（主分析 vs S6 连线）；RoB 红绿灯 + 汇总条；Figure 1 落地。
3. **消除读者可见的内部不一致**：7 vs 8 个来源；"call ratio for 10" vs 4；MedMCQA 研究数；Table 5 加不平；摘要"15 reports not finalised"；摘要准入标准与 136/69 份预印本；S5/S6；MedAgentBoard/MedAgentsBench "+5.00 却说方向一致"。
4. **方法压缩一半、去重、换掉内部报告式的界面**：D-016/模型更换/抽查各保留一处；PRISMA 条目号从标题移到注释；内部文件路径改补充材料引用；解决 S1 三义；修宏后空格。
5. **说清增量和临床相关性**：相对于 MedAgentBoard/MedAgentsBench 到底多了什么（把 S6 位移与报告实践调查作为贡献陈述）；引言加一句面向 npj 读者的动机；4.4 "For practice"改为面向评估/采购的指导。

**可发表的最低条件**：
- 未定稿记录（主池 110、补检 6）与 ARB 分歧处理完毕，或证明其不影响主分析（含/不含的敏感性）；A-012 落地。
- H4 要么算出来，要么明确报告"无任何纳入研究提供等预算对照"（数据可得性调查）；H1–H3 同理。
- 28 项纳入研究全部可被引用；Figure 1、逐研究点图、RoB 汇总在主文。
- 框架按第 1 条平衡；GRADE 表按自定规则补全。
- §3 表中全部 S1 与机械问题修复；OSF 注册号与数据/代码 DOI 落地；AI 使用声明完整（含批次 1–16 模型信息或明示无法追溯）。

---

## 10. 发现清单（按严重度）

### S1 必须改（6 条）

| ID | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|
| S1-01 | `07_discussion.tex:24-26` | "its upper bound lies close to the minimal important difference (MID) of 2.0 pp"——S6 上界是 +4.50，不是"接近"2.0；是点估计 +2.00 恰等于 MID | `numbers_extra.tex:215`（\SensSixCIhi = +4.50）、`:218`（\SensSixMedian = +2.00）、`numbers.tex:37`（\MID = 2.0）；PDF p.28 可见 | 改为："That interval includes zero; its point estimate sits exactly at the MID and its upper bound at more than twice the MID, so the data are compatible both with no advantage and with a gain close to the primary estimate; the shift in the study-level median exceeded the MID, so the primary estimate fails the pre-specified robustness rule." |
| S1-02 | `01_title_abstract.tex:82-83`；`06_results.tex:476-477` | "a **call** ratio was available for only \StudR\ studies" / "for \StudR\ of them could a **call** ratio be obtained"——\StudR 是任一单位的 R 非空（10 项），调用口径是 \StudRCalls = 4 | `emit_manuscript_numbers.py:463-466`（`r_rows = [r for r in p_rows if r.R is not None]`; `put("StudR", len({r.study ...}))`）；`numbers_extra.tex:266-267`；3.5.4（`06:333-339`）与讨论（`07:37`）写法正确 | 摘要 B："…and a cost ratio was available for only \StudR\ studies (expressed in LLM calls in \StudRCalls)." 3.8："…and a cost ratio could be computed for \StudR\ of them (in LLM calls for \StudRCalls\), in \RowsRDerived\ rows only by derivation from the system architecture." |
| S1-03 | `06_results.tex:138-139` | "(\BenchMedMCQAN\ studies)" 渲染为 "33 from MedMCQA (33 studies)"；应为 \BenchMedMCQAStudies = 7 | `numbers_extra.tex:30-31`（N=33，Studies=7）；PDF p.20 | 改为 "and \BenchMedMCQAN\ from MedMCQA (\BenchMedMCQAStudies\ studies)" |
| S1-04 | `06_results.tex:112-130` Table 5 | 各行 67+19+6+4+1+4 = 101，正文说 103（`:107-108`）；缺少绑定门 "match_level not core3/strict" = 2 项 | `numbers_extra.tex:72`（\GateMatchLevel = 2）、`:56`（\ExdecExcludedWithComparator = 103）；`analysis/outputs/exclusion_decomposition.csv` binding_gate 计数已核实：67/19/6/4/4/2/1 | 在 "Evaluation group" 行后加："Match level & No comparison matched on the core three dimensions or strictly & \GateMatchLevel \\" |
| S1-05 | `07_discussion.tex:92-93`；`01_title_abstract.tex:35-36`；`07_discussion.tex:100-102` | "with the researcher arbitrating" / "with the researcher arbitrating disagreements" / "the arbitration of every such decision rests with a single researcher"——违反 D-016 措辞规则（手稿不得表述为由研究者本人裁定）。Methods 2.1（`03:45-54`）与声明（`08:47-50`）写法正确 | `WRITING_BRIEF.md` §10 第 4 条；`REVIEW_BRIEF.md` S1 定义"违反 D-016 等合规要求" | 讨论 4.3："…performed by two AI reviewer instances working blind to each other; disagreements were resolved under written adjudication rules applied by an AI execution agent acting under the researcher's explicit authorisation (decision D-016), with unresolved items awaiting the researcher, who is arbiter of record and guarantor but did not adjudicate item by item." 摘要 A："Two independent AI reviewer instances screened records in duplicate; disagreements were resolved under written adjudication rules applied by an AI execution agent under the researcher's authorisation, with unresolved items awaiting the researcher." `07:100-102` 改："…and responsibility for every such decision rests with a single researcher, who did not adjudicate them in person." |
| S1-06 | `07_discussion.tex:72-74` | "The matched-baseline estimate should accordingly be read as an upper bound on what collaboration adds"——单边解释；方法 13f 自述 S6 选择对照"imports winner's curse"（即 S6 偏向零、是下界）。两估计应写成上下界 | `05_methods_c.tex:145-148`；`06:229-236` | 改为："Because the protocol-matched baseline may still lack the chain-of-thought prompting or sampling budget that the multi-agent condition receives, the primary estimate can be read as an upper bound on what collaboration adds; because S6 selects the comparator on accuracy and so imports winner's curse, S6 is a lower bound. The effect of collaboration on examination accuracy lies somewhere between the two, and the present data cannot locate it more precisely." |

### S2 应改（24 条）

| ID | 位置 | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|
| S2-01 | `06_results.tex:144-164`；`tables/tab_primary_studies.tex`；`main.bbl`（19 条） | 28 项纳入研究**无一被引用**；Table 6 只有内部编号 STxxx 与截断标题；参考文献 19 条全是方法学与引言文献 | `grep -c cite tables/tab_primary_studies.tex` = 0；parts 中引用键 19 个，无一篇纳入研究；PDF p.34-35 | Table 6 加 "Study (first author, year) [ref]" 列并为每项纳入研究生成参考文献条目；16b 表的 103 项至少在补充材料给出引用（正文已承诺） |
| S2-02 | `06_results.tex:29-81, 93-101, 134-142`；宏定义 `numbers_extra.tex` | 宏后接普通空格被 LaTeX 吞掉，读者看到 "8654records"、"3631duplicates"、"5023records"、"1708were"、"658reports"、"2840"、"1015were"、"131could"、"170of"、"15included"、"56records"、"134included"、"195primary"、"2128OpenAlex" 等数十处 | PDF p.18-20（已渲染确认）；原因：计数宏无尾部空格/`\xspace`，而源文件里 `\Macro\ word` 与 `\Macro word` 混用 | 在 `emit_manuscript_numbers.py`（及 `analysis/emit_numbers.py`）的宏定义末尾统一加 `\xspace`，或把所有调用改成 `\Macro\ `；补一个编译后正则检查 `[0-9][a-z]` |
| S2-03 | `08_other_information.tex:94-95`；`:110` | 括号内行尾 `% DATA-TODO` 注释吞掉了右括号与后文：第一处把 TODO 内容渲染成正文 "(name/version for batches 1–16 is not documented in the project logs; …)"；第二处渲染成残句 "(against the source files before inclusion;" 并丢失 "list models/versions…). AI-generated text is checked" | PDF p.33 | 把注释移出括号；第二句改为："Drafting of this manuscript and iterative AI-assisted review of the draft against PRISMA 2020 also used LLM assistants (models and versions to be listed). AI-generated text is checked against the source files before inclusion; …" |
| S2-04 | `04_methods_b.tex:22-29`；`05_methods_c.tex:139-151`；`04_methods_b.tex:186`；Table 6 表注；Table 8 | "S1/S2/S3" 三义：筛选阶段、敏感性分析、规模带 | PDF p.10、p.16、p.21、p.24 | 规模带改为 "B1–B6"（或直接写 "≤4B" 等），敏感性分析保留 S1–S9，筛选阶段改 "title / abstract / full-text stage" |
| S2-05 | `04_methods_b.tex:147, 184`；`05_methods_c.tex:84, 97, 109, 115, 130, 137`；`08:16, 30, 52, 57, 73` | PRISMA 条目号作标题（"10a: outcomes."、"\paragraph{13b: data preparation.}"、"Registration (PRISMA item 24a)"）——违反 WRITING_BRIEF §10 第 6 条，读者看到 "13b" 莫名其妙 | PDF p.12-16、p.31-32 | 改为普通标题（"Outcomes."、"Data preparation."、"Synthesis method."…），条目号进注释或清单 |
| S2-06 | `03_methods_a.tex:190`；`06_results.tex:29-30`；Table 3 `03:222` | Methods 说主检索 "eight sources"，Results 说 "seven sources"；8654 = 1131+1113+1019+3182+501+558+492+658（7 库 + 引文检索，不含 OpenAlex）；OpenAlex 5568 条进入了补充臂（`06:64-67`、`07:124-125`） | 已核算；`numbers_extra.tex:252-259` | Methods 改："Seven databases were searched on 25 September 2026 …; an OpenAlex run (1 October 2026) was not merged into the main pool and entered the supplementary arm (Table 3, note)." Table 3 的 OpenAlex 行加脚注 |
| S2-07 | `01_title_abstract.tex:45-47` | "110 main-arm reports and the 15 reports included in the supplementary arm were not yet finalised"——补充臂 15 份是**已定稿的纳入**（未提取），未定稿的是 6 份（\BacklogPendingDecisions），摘要漏掉 | `numbers_extra.tex:18, 21`；`06:77-79` | 改为："…; \FlowPendingDecisions\ main-arm and \BacklogPendingDecisions\ supplementary-arm reports had been reviewed but not settled, and the \BacklogIncludedReports\ reports included in the supplementary arm had not yet been extracted." |
| S2-08 | `01_title_abstract.tex:38-39, 45-47` | 摘要准入标准写 "were peer-reviewed"，却报 136/134（含 69 份预印本）且不提 A-012 未落地 | `numbers_extra.tex:96-98`；`06:93-104` | Results 加一句："Amendment A-012, which restricts inclusion to peer-reviewed publications, was not yet applied to these counts." |
| S2-09 | `01_title_abstract.tex:55-60`；`:73-86` | 两版摘要均未提 H4/等预算检验未做（WRITING_BRIEF §1 要求摘要提及 H4；源文件 `:90-91` 自己也标了 DATA-TODO） | — | Results 末加："The pre-specified equal-budget comparison with self-consistency sampling (H4) has not been tested." |
| S2-10 | `01_title_abstract.tex:73-86` | 摘要 B 完全不提 AI 评审——这是读者判断可信度最关键的方法学事实 | — | 加："Records were screened in duplicate by two AI reviewer instances under written instructions, with adjudication by written rules." |
| S2-11 | `06:229`；`07:18`；`01:56`；`07:173-175` | 框架性措辞超出证据（见 §3） | — | 小标题改 "**The size of the gain depends on how the comparator is chosen.**"；"apparent benefit" → "the size of the gain"；摘要 "modest" 删除；结论改写（见下方"核心段落改写"） |
| S2-12 | `06:382-384` | S5 与 S6 并列为"fail the robustness rule"；S5 位移 −1.29 < MID、无反向，仅因比较数减少 86% > 50% 失败，而这是 S5 定义决定的 | `analysis/lib/estimators.py:85-97`；`numbers_extra.tex:177-182` | 改为："Restricting the analysis to one comparison per study (S5) moved the study-level median by \SensFiveShift\ pp, below the MID, but by construction retains only \SensFiveN\ of \MainN\ comparisons and therefore fails the retention criterion; selecting the comparator on accuracy (S6) moved it by \SensSixShift\ pp, above the MID, with an interval that includes zero." |
| S2-13 | `07_discussion.tex`（全文）；`02:67-73, 126-141` | 引言三条贡献中的"对照梯度"与 H1/H2 在讨论与结论中消失，未作为"未完成项"交代 | `grep gradient 07_discussion.tex` 无 | 4.1 末加："Two of the analyses that the protocol reserved for the comparator question — the gradient across comparator types and the within-study tests of diminishing returns (H1) and of the scale dependence (H2) — have not been run; the comparator dependence reported here rests on two points only, the protocol-matched and the strongest-single-agent comparators." |
| S2-14 | `07:52-55`；Table 6 | "agree in direction with … MedicalAgentsBench … found the frameworks not superior" vs Table 6 中 ST065 MedicalAgentsBench 主分析 ΔAcc = +5.00（30 个比较）；源注释自承该引用结论未核实（`:56`） | `tables/tab_primary_studies.tex` ST063/ST065 行 | 改为："Two of the included studies are controlled benchmark evaluations, MedAgentBoard and MedicalAgentsBench, which concluded that the frameworks were not superior to the best single-agent configuration~\citep{zhu2505,tang2503}. Their protocol-matched comparisons enter the primary analysis with study-level medians of −2.65 and +5.00 pp respectively (Table~\ref{tab:characteristics}), which is the comparator dependence this review quantifies: their conclusions correspond to the S6 estimand, not to the primary one."（**需先核实两篇的原文结论**） |
| S2-15 | `06:438-454`；Table 11 `06:456-470`；`05:214-218` | (a) Methods 承诺 GRADE 表"每维度给出阈值与观察值"，Table 11 只有维度名；(b) "Five judgements reduced the certainty"但 imprecision = 0；(c) 从 Moderate 起 5 级降级被封底在 Very Low，未说明 | `numbers_extra.tex:77-81, 95` | 开头改为："Starting from \GradeStart, four of the five GRADE dimensions triggered downgrades (five levels in total, floored at \GradeLevel): …"；Table 11 改为每维度一行：Dimension / Pre-specified threshold / Observed / Downgrade |
| S2-16 | `06:166-174` | RoB 只给全部 134 项的分布，没有主分析 28 项的分布；没有维度级汇总与红绿灯图（正文说"will be added"） | `numbers.tex:42-45` | 补 28 项子集的总体与 D1–D6 分布；红绿灯图进补充材料，汇总条进主文 |
| S2-17 | `06:144-164` | Table 6 的 R 列只有 4 项有值（调用口径），正文说 R 可得 10 项；表注未说明 | `numbers_extra.tex:266-267` | 表注改："R, median ratio of LLM calls per question where reported in calls (4 studies); six further studies report R in tokens or US dollars and are shown in Supplementary Table S6." |
| S2-18 | `04:19, 55-56, 99-100, 116, 118-119, 159, 182, 185`；`03:30` | 内部文件路径与决策号直接当引用（`protocol/execution-log.md, E-031`、`design/plan.md §9.4`、`extraction/row_grain_ruling_v1.md, D-017` …） | PDF p.10-13 | 统一改为 "(Supplementary S2)" / "(Supplementary S7)"；D-016、A-012 等标识符首次出现时一句话定义，之后只用标识符 |
| S2-19 | `02:48-50`；`03:244-250`；`07:124-130` | 184+87 篇综述被"flagged/queued for citation chasing"，源注释说未找到执行记录；讨论"Search gaps"未提回溯引用 chasing 未做 | `03:247-250` DATA-TODO | 2.3 改为："…were identified for backward citation chasing, which had not been executed at the time of writing." 4.3 Search gaps 加一句 |
| S2-20 | `02:12-27`；`07:143-148` | 对 npj 读者的临床相关性动机缺失；"For practice"实为评估标准 | 见 §7 | 引言 1.1 首段后加："Although examination accuracy is a surrogate outcome, these benchmarks are widely used — by vendors and by clinical informatics teams alike — as evidence of clinical reasoning ability, so the size of the gain and the comparator against which it is claimed matter for how such systems are evaluated before deployment." 4.4 小标题改 "For evaluation and procurement"；正文改写为对评估者的要求 |
| S2-21 | `03`–`05` 全部；`08` | Methods ~6,000 词（目标 ~3,000）；声明 ~1,100 词与 Methods 重复 | 词数统计见 §5 | 按 §5 "段落顺序/删移建议"压缩；声明只保留注册号、资助、COI、数据 DOI、AI 使用一段 |
| S2-22 | 见 §5 重复清单 | D-016 ×5、模型更换 ×5、抽查 ×4、两臂数字 ×3、报告实践数字 ×3、"同模型不独立" ×3 | — | 每项保留在 Methods（事实）与 Discussion 4.3（局限）各一次，其余改交叉引用 |
| S2-23 | `06:429-432`；`07:137-139` | 发表状态比较用了因果措辞（"indicates that … less likely to reach peer-reviewed publication"、"thus associated"） | — | 改为："…and it is consistent with studies reporting small or negative gains being less likely to reach peer-reviewed publication; it is one reason why excluding preprints (A-012) may inflate the primary estimate." |
| S2-24 | `06:23-27, 29-81` | Figure 1 为占位；3.1 两臂流程段落 17 句 "N were X" 没有图不可读 | 已渲染 p.18 | 不因未完成扣分，但注明：在该图落地前，正文无法独立传达筛选结果；过渡方案是主文放一张两臂并排的紧凑流程表 |

### S3 建议（16 条）

| ID | 位置 | 问题 | 建议修改 |
|---|---|---|---|
| S3-01 | `01:15` | 标题未承载核心信息（对照依赖），且"inference cost"承诺多于兑现（调用口径 4/28） | 考虑源文件备选 "Do multi-agent large language models beat the right single agent? Accuracy and inference cost on medical examination questions: a systematic review"，或保留现标题但在副标题/摘要首句点明对照依赖 |
| S3-02 | `02:12-13`；`03:283`；`04:38`；`04:100-101`；`04:13` | 读者可见的标点/排版：引言首句缺句号（渲染 "examinations In parallel"）；"frozen v3 strategies" 句首小写；"60 and 60 records"；"(136 and 136 respectively)"；"R-A" 在行末被拆成 "R-/A" | 逐处修正；"R-A/R-B" 用 `\mbox{}` |
| S3-03 | `05:70, 79, 100, 45` | 硬编码的节号 "Methods §2.7"、"(13b)"、"(13d)"、"(13f)" | 改 `\ref{}` |
| S3-04 | `08:87`；`08:60-61` | 标题 "(journal requirement)" 是内部备注；"R01364 (IEEE CCWC 2026)" 用内部记录号指研究者本人的论文 | 删括号；改为引用该论文（它就是 Table 6 的 ST022） |
| S3-05 | `06:284`；Table 8 难度面板 | k=2 的格给出退化 CI [+18.10, +18.60]；难度面板与 RQ4 正文重复 | k<5 不给 CI（难度行已如此）；删难度面板 |
| S3-06 | `06:413-419`；`:221` | Table 10 的 Shift/Robust 挤在表注；Table 7 的 S6 行 "≥MID" 为 "–" | 加两列；S6 的 ≥MID 可算则算，不可算注明原因 |
| S3-07 | Table 1/2（`03:93-133`）；Table 4（`06:45-62`） | Table 1/2 可合并进补充；Table 4 五行可并入流程图 | 见 §6 |
| S3-08 | `01:39-41`；`01:32-34` | 摘要 A 缺 PRISMA 摘要条目 9（数据收集/条目）；"eleven databases" 不含已检索但未能导出的 Cochrane（56 条） | 加半句 "Data were extracted in duplicate by two AI extraction agents and reconciled against the source texts."；数据序述描与 Table 3 对齐 |
| S3-09 | `03:275-295`；`04:184-204`；`05:138-153`；`06:193-198`；`06:438-452` | 超长句（70–200 词） | PRESS 段压成三句；10b 改表；13f 改为交叉引用 Table 10；准入条件改 (i)–(v) 列表；GRADE 改表（S2-15） |
| S3-10 | `07:141-165` | "For practice" 小标题名不副实；"For future reviews" 活综述段偏推测 | 见 S2-20；活综述段压成一句 |
| S3-11 | `03:292-300` | "48/51 → 51/51" 的参考集与 "12 sentinels" 是两套东西，未说明 | 加半句区分两者 |
| S3-12 | `refs.bib:153-162`；`main.bbl:50-55` | **PDF 参考文献过期**：refs.bib 修改于 11:45:52，main.bbl 编译于 11:45:24；PDF 中 [6] 显示占位作者 "Authors, S.-D."，refs.bib 里已是真实作者（Crossref 记录） | 重新编译即可（已核实，非源文件错误） |
| S3-13 | `08:16-50` vs `03:32-73` | 声明部分（注册、PROSPERO 理由、D-016、模型更换、抽查）与 Methods 逐句重复 | 声明只保留标识符与 DOI，其余指向 Methods |
| S3-14 | `06:112-130` | Table 5 把 103 项与 3 项 "no paired value" 混在一张表而未说明 | 表注加 "the first six rows sum to \ExdecExcludedWithComparator; the last row is outside that total" |
| S3-15 | `06:89-91` | "all are resolved by pre-written adjudication rules … and the most recent batches were still awaiting" 时态混乱 | 改 "are being resolved … the most recent batches await that decision" |
| S3-16 | `04:78-88`；`05:47-55` | 2.5 "Limitations of AI review" 与 2.8 的 AI 评估者声明与 4.3 重复 | 保留 4.3，2.5 只留一句指向 4.3 |

---

## 11. 核心段落改写（英文，供直接替换）

### 11.1 摘要 A — Results 与 Conclusions（`01:43-60`）

> **Results.** Settled full-text decisions included \FlowIncludedReports\ reports (\FlowIncludedStudies\ studies); \FlowPendingDecisions\ main-arm and \BacklogPendingDecisions\ supplementary-arm reports had been reviewed but not settled, and the \BacklogIncludedReports\ reports included in the supplementary arm had not yet been extracted. Amendment A-012, which restricts inclusion to peer-reviewed publications, was not yet applied to these counts. \MainK\ peer-reviewed studies contributed \MainN\ matched comparisons. Against the protocol-matched baseline the median $\Delta$Acc was \MainMedian\ percentage points (95\% CI \MainCIlo\ to \MainCIhi), and \MainPctAtMID\% of comparisons reached the pre-specified minimally important difference of \MID\ pp. When the comparator was the most accurate single agent reported in the same study (sensitivity analysis S6, \SensSixK\ studies), the median was \SensSixMedian\ pp (95\% CI \SensSixCIlo\ to \SensSixCIhi); the interval includes zero and also a gain of \SensSixCIhi\ pp. A cost ratio was available for \StudR\ studies, expressed in LLM calls for \StudRCalls\ (median \RCallsMedian\ calls per question relative to the baseline). The pre-specified equal-budget comparison with self-consistency sampling (H4) has not been tested. Certainty of evidence for $\Delta$Acc was \GradeLevel.
>
> **Conclusions.** On text-based medical examination questions, the accuracy advantage of LLM multi-agent systems over single-agent baselines depends on how the comparator is chosen: a median gain of \MainMedian\ pp against a protocol-matched baseline, shrinking to \SensSixMedian\ pp, statistically compatible with zero, against the most accurate single agent in the same study. The two estimates bound the gain from above and below, and the available evidence can neither locate it more precisely nor separate collaboration from a larger inference budget. Because the outcome is examination accuracy, the findings do not establish clinical benefit. Studies should report a strongest-single-agent baseline, an equal-budget self-consistency control and per-question inference cost.

### 11.2 摘要 B（约 200 词，`01:73-86`）

> Large language model (LLM) multi-agent systems are widely proposed for medical question answering, but reported gains usually rest on weak single-agent baselines and rarely account for inference cost. In this systematic review of text-based medical examination questions we compared the accuracy of LLM multi-agent systems with that of single-agent baselines in the same studies and examined how the gain depends on the comparator. Eleven databases were searched from 2022 to December 2026; records were screened in duplicate by two AI reviewer instances under written instructions. \MainK\ peer-reviewed studies contributed \MainN\ matched comparisons. Against a protocol-matched baseline the median accuracy gain was \MainMedian\ percentage points (95\% CI \MainCIlo\ to \MainCIhi); against the most accurate single agent reported in the same study it was \SensSixMedian\ percentage points (95\% CI \SensSixCIlo\ to \SensSixCIhi). The two estimates bound the gain from above and below; the evidence cannot separate collaboration from a larger inference budget, and a cost ratio was available for only \StudR\ studies (LLM calls in \StudRCalls). Certainty was \GradeLevel. The gain is comparator-dependent and is not established against the strongest single agent; it does not demonstrate clinical benefit.

### 11.3 讨论 4.1 首段（`07:18-30`）

> First, the size of the gain depends on how the comparator is chosen. Against the protocol-matched baseline, the median gain over \MainN\ comparisons from \MainK\ peer-reviewed studies was \MainMedian\ pp (95\% CI \MainCIlo\ to \MainCIhi) and the median of the study-level medians was \MainStudyMedian\ pp; the study-level median was negative in \MainNegStudies\ studies (Section~\ref{sec:results-primary}) and \MainPctAtMID\% of comparisons reached the MID. When the comparator was replaced by the most accurate single-agent configuration that each study itself reported (sensitivity analysis S6, \SensSixK\ studies), the median gain fell to \SensSixMedian\ pp (95\% CI \SensSixCIlo\ to \SensSixCIhi). That interval includes zero; its point estimate sits at the MID and its upper bound at more than twice the MID, so the data are compatible both with no advantage and with a gain close to the primary estimate. Because the shift in the study-level median exceeded the MID, the primary estimate fails the pre-specified robustness rule. The message of the review is therefore a dependence rather than a single number: a gain that is visible against a protocol-matched baseline is not resolved against the strongest single agent in the same study. This is a statement about what the available evidence can distinguish, not a demonstration that multi-agent systems cannot help.

### 11.4 讨论 4.2 "Comparators are uneven"（`07:69-74`）

> **Comparators are uneven.** A common design evaluates a multi-agent system against a baseline that differs in backbone, prompt, sampling budget or access to retrieval, while the strongest single-agent configuration the authors ran is left out of the headline comparison. The difference between the primary estimate and S6 measures how much the comparator rule matters in the present sample, and the two estimates should be read together as bounds: the protocol-matched baseline may still lack the chain-of-thought prompting or sampling budget that the multi-agent condition receives, so the primary estimate can be read as an upper bound on what collaboration adds; S6 selects the comparator on accuracy and therefore imports winner's curse, so it is a lower bound. The present data do not locate the effect between the two.

### 11.5 结论（`07:169-175`）

> In this systematic review, LLM multi-agent systems gained a median of \MainMedian\ percentage points in accuracy over protocol-matched single-agent baselines on medical examination questions (95\% CI \MainCIlo\ to \MainCIhi), an estimate robust to six of the eight computable pre-specified sensitivity analyses, but \SensSixMedian\ points (95\% CI \SensSixCIlo\ to \SensSixCIhi; point estimate at the MID) when each system was compared with the most accurate single agent reported in the same study. The two estimates bound the gain from above and below, and the available evidence, rated \GradeLevel, could neither locate it more precisely nor separate collaboration between agents from a larger inference budget. Multi-agent systems have therefore not been shown to outperform the strongest single agent in the same study for this task, and a gain over that comparator has not been excluded either. Establishing either requires studies that report strong and budget-matched comparators together with inference cost.

### 11.6 讨论 4.3 首句（`07:92-93`，D-016 合规版）

> **AI screening and extraction.** Screening, data extraction and risk-of-bias appraisal were performed by two AI reviewer instances working blind to each other; disagreements were resolved under written adjudication rules applied by an AI execution agent acting under the researcher's explicit authorisation (decision D-016), with unresolved items awaiting the researcher, who is arbiter of record and guarantor but did not adjudicate item by item.

### 11.7 4.4 "For practice" → "For evaluation and procurement"（`07:143-148`）

> **For evaluation and procurement.** A gain on medical examination items is not evidence of clinical value. For examination-style question answering, the evidence reviewed does not establish an advantage of multi-agent systems over the strongest single agent available in the same study, and its certainty is \GradeLevel. A multi-agent system should therefore be preferred over a strong single agent only where the evaluation demonstrates a gain over that comparator and over an equal-budget self-consistency control, and states the inference cost; benchmark gains measured against weaker comparators should not be accepted as evidence of advantage.

---

## 12. 编译层面（读者可见）检查结果

| 检查 | 结果 |
|---|---|
| 交叉引用 "??" | **0 处**（`pdftotext main.pdf - \| grep -c '??'` = 0）；`main.log` 无 undefined reference/citation |
| 引用键 | parts 中 19 个键全部存在于 `refs.bib`；`main.blg` 0 warning |
| Overfull hbox | 0 处；Underfull vbox 多处（与 `[h]` 浮动与 `\raggedbottom` 有关，排版阶段处理） |
| 状态框 | `\DraftStatusBox` 在标题页下方，红框黄底，内容清楚（含未定稿数、A-012、H1–H4 未算） |
| 占位图 | Figure 1 占位框斜体说明，标注 "placeholder; see text for counts"，清楚 |
| 表格可读性 | 372pt 版心内无溢出；横排 Table 6 可读（p.21 已渲染）；Table 8/9/10/11 可读（p.24 已渲染） |
| **读者可见缺陷** | (a) 宏后空格被吞：p.18-20 数十处 "8654records" 等（S2-02）；(b) 引言首句缺句号、"frozen v3 strategies" 小写（S3-02）；(c) 声明部分残句 "(against the source files before inclusion;" 与 TODO 文字被渲染（S2-03）；(d) 参考文献过期显示 "Authors, S.-D."（S3-12，重编译即除）；(e) Table 5 加不平（S1-04）；(f) "33 from MedMCQA (33 studies)"（S1-03） |
| 页数/结构 | 35 页；Methods 占 p.4-17（约 13 页），Results p.17-27，Discussion p.27-31，Declarations p.31-33 |

---

## 13. 已核对且无误的要点

- 核心数字跨节一致（均由宏驱动）：主分析 k=28, n=195, +4.70 [+3.00, +6.30]，研究级 +4.88，74% 达 MID，30 个负比较，4/28 研究级中位为负；S6 k=26, n=180, +2.00 [−1.00, +4.50]，研究级 +2.49，位移 −2.39；两臂 +6.15 / +3.90；MID 2.0；GRADE Very Low；StudR 10、StudRCalls 4、RCallsMedian 4.00、RowsRDerived 19。
- 流程数字自洽：8654 = 7 库 + 658 引文；Table 4 排除码 250+153+5+3+1 = 412；基准比较数 127+35+33 = 195；两臂 κ 与未定稿数（110/6）与宏一致。
- `\RCostMedian`（混合单位）未在任何正文陈述中使用；R 按单位分开报告（WRITING_BRIEF §10 第 2 条已遵守）。
- `\ArmA*`/`\ArmB*` 只用于透明性说明，Table 7 表注明确标注 "unreconciled … not analyses of record"（§10 第 1 条已遵守）。
- D-016 措辞在 Methods 2.1（`03:45-54`）与声明（`08:47-50`）合规；问题只在摘要与讨论 4.3（S1-05）。
- "尚未分析"的陈述（H1–H4、对照梯度、δ_base、Pareto/ICAR、R 的 GRADE、D5 患病率、维度级 RoB）全部如实写为未算，没有写成结论；没有"单调/梯度"措辞（WRITING_BRIEF §10 第 3 条已遵守）。
- 两路流程图计数均已报告（§10 第 5 条）；修订总数用宏（17 条）。
- 全文无 "prove/monotonic/significant" 类过度声明；亚组表明确标注 "between-study contrasts"、"hypothesis-generating"、"k<5 should not be interpreted"。
- S5 的 "not robust" 已核实由 `estimators.py:85-97` 的三项规则中"比较数减少 > 50%"触发。
- 摘要 B 168 词，适合约 200 词限制；摘要 A 按 PRISMA 摘要清单组织，条目 1–8、10、12 均有。
- 作者指南相关：稿件侧 README 已明示"未核对"，本报告未臆造具体限制。

## 14. 未能核实的事项

- MedAgentBoard（zhu2505）与 MedicalAgentsBench（tang2503）原文是否确实陈述"frameworks not superior to the best single-agent configuration"（源注释 `07:56` 自承未核实；本报告只指出与 Table 6 ST065 +5.00 的表面矛盾，未读原文）。
- 引言首句 "LLMs have progressed from failing to approaching or exceeding passing thresholds" 的文献支撑（源文件为 CITATION-TODO，`02:14-17`）。
- 基准污染声明（`07:84-86`）的文献支撑与"few of the included studies report a check"的计数（DATA-TODO）。
- 回溯引用 chasing（184+87 篇）是否执行（源注释说未找到记录；本报告未查 `search/`）。
- "agree in direction" 一句中两篇基准研究的 MedQA/MedMCQA 具体结论方向。
- npj Digital Medicine 现行作者指南的具体限制（字数、摘要、展示项、参考文献）——未查，§7 为专业估计。
- `\GradePubNamedN/D`（52/298）来自 `grade.py` 的硬编码回退（README 已记），本报告未重跑脚本。
- 第 1–16 批评审模型名称（项目内无记录，稿件已如实说明）。
