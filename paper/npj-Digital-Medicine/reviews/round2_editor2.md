# Round 2 编辑评审（处理编辑 + 外审人视角，独立复审）

> 评审日期：2026-12-15。稿件：`paper/npj-Digital-Medicine/`（main.pdf 编译于 14:46:51，41 页；parts/*.tex 14:28–14:46 版本；numbers.tex 42 宏 + numbers_extra.tex 525 宏）。本文件是第 2 轮的**第二份编辑报告**（独立于 `round2_statistics.md`，但按协调人要求对"上界/下界"问题作了独立判断，见 §1.3）。

## 0. 评了什么、没评什么、方法

**评了**：第 2 轮任务书第 1–9 项——核心信息与平衡（含上界/下界框架）、论证链（引言→方法→结果→讨论→结论，含对 MedAgentBoard、MedicalAgentsBench、Zhu et al. 的概括是否与原文相符）、客观性与证据相称性、读者界面（术语、句长、重复、内部编号）、图 1–2 与表 1–11 逐个评估、npj Digital Medicine 适配、16 项打分并与第 1 轮逐项对比、外审人最可能要求的 5 件事与发表最低条件、第 1 轮编辑报告全部 S1 与主要 S2 的回归核对。

**没评**：检索/筛选/提取过程事实（第 1 轮已有核查员）、PRISMA 2020 清单逐条核对、作者指南具体限制（仍未核对，只说明需核对）。按规则，**综述未完成（未定稿记录、A-012 未落地、H1–H4 等未算）不扣分**；但两类例外照常计入：与完成度无关的稿件缺陷（参考文献重复、状态框口径），以及稿件自己声明的规则没有做到（"预设"敏感性分析、主分析准入条件 (v)）。

**方法**：通读 `REVIEW_BRIEF.md`（含第 2 轮说明）、`WRITING_BRIEF.md` §1/§5/§8/§10、`README.md`、`main.tex`、全部 `parts/*.tex`、两个宏文件、`figures/*.tex`、`tables/tab_primary_studies.tex`、`refs.bib`、`refs_included.bib`、`refs_included_meta.json`；`pdftotext -layout` 通读 41 页编译稿，`pdftoppm` 渲染第 19、20、23、24、25、26、27、29、30 页（图 1、图 2、表 5–11）；`main.log` 查未定义引用与超宽。**来源核对**：到 `extraction/text/arXiv_2505.12371.txt`（MedAgentBoard）、`extraction/text/arXiv_2503.07459.txt`（MedicalAgentsBench）、`extraction/text/DOI_10_21203_rs_3_rs_10668337_v1.txt`（Zhu et al.）逐句核对讨论与引言的概括；用 Crossref（请求只含 DOI）核对两篇基准研究与 Zhu et al. 的书目记录；读 `analysis/lib/selection.py`、`dataset.py`、`protocol/amendments.csv`、`design/plan.md` §9.4 核对"预设敏感性分析"与 S4 实现；只读脚本统计 `extraction/v2/reconciled/ST*.csv` 的 `rag_used` 取值与 ST041/ST008/ST022 的 `acc_strongest_single_agent` 字段。临时渲染图写在 `/tmp/r2review`，评审结束前删除；未改任何项目文件。

**一句话总评**：第 1 轮指出的"把主分析压得过低"已经纠正，标题、两版摘要、结果 3.5.1、讨论首段、结论现在说的是**同一件事**，对三篇参照文献的概括经原文核对**全部准确**，读者界面的大头问题（宏后空格、PRISMA 条目号当标题、内部文件路径、规模带改名、纳入研究全部有引用）已修复。但纠正**过了头**：稿件把主分析与 S6 写成"协作增益的上界/下界"，这个说法在逻辑上与稿件自己的 H4 立场相矛盾、在数据上被图 2 自己显示的两项研究（ST041、ST008，S6 高于主分析）否定、在集合上忽略了两分析相差 2 项研究；"对 8 项可算的预设敏感性分析中的 6 项稳健"把一个空操作（S4）和两项看到结果后新增的分析（S8、S9）算了进去。另有 5 篇纳入研究在参考文献表中出现两次，其中 MedicalAgentsBench 的那条是勘误记录。这些都是外审人会抓的硬伤，但都是措辞与书目层面的修复，核心数据与论证结构不需要推倒。

---

## 1. 核心信息与平衡

### 1.1 五处是否说同一件事

| 位置 | 现在的说法（PDF 页码） | 判断 |
|---|---|---|
| 标题 `01:18`（p.1） | "Accuracy gains and inference cost of large language model multi-agent systems on medical examination questions: a systematic review" | 中性，不承载对照信息；"inference cost" 仍承诺多于兑现（调用口径 4/28 项研究）。作者保留中性标题可以接受，源文件已备两个替代标题（`01:12-16`）。 |
| 摘要 A 结论 `01:71-79`（p.2） | "the accuracy advantage … depends on how the comparator is chosen: +4.70 pp against a protocol-matched baseline, and +2.00 pp, compatible with no advantage, against the most accurate single agent … The two estimates bound the gain from above and below; the evidence can neither locate it more precisely nor separate collaboration from a larger inference budget." | 与讨论、结论一致。"advantage" 预设了优势存在；"bound … from above and below" 是全文最强的断言（见 §1.3）。 |
| 摘要 B `01:100-103` | "The two estimates bound the gain from above and below. The evidence, rated Very Low, cannot separate collaboration from a larger inference budget, and a cost ratio was available for only 10 studies. The gain … is comparator-dependent and is not established against the strongest single agent" | 同一件事；"not established" 是证据层面的说法，恰当。"bound" 同上。 |
| 结果 3.5.1 `06:213-241`（p.25） | 小标题 "Against the protocol-matched baseline, multi-agent systems gained accuracy." / "Against the most accurate single agent reported in the same study, a gain is not resolved." / "Reading the two estimates together." | 对称、准确；"lies somewhere between +2.00 and +4.70 pp" 把点估计当边界（见 §1.3）。 |
| 讨论首段 `07:21-42`（p.31） | "The size of the gain depends on how the comparator is chosen." + 边界段 | 第 1 轮的 "apparent" 已删。边界段同上。 |
| 结论 `07:206-214`（p.35） | "…robust to 6 of the 8 computable pre-specified sensitivity analyses. Against the most accurate single agent … +2.00 points … compatible with no advantage. The two estimates bound the gain from above and below…" | 与摘要一致；"pre-specified" 与 "bound" 两处需改。 |

**判断**：五处说的是同一件事，第 1 轮的"结论比讨论首段强"的不平衡已消除。剩下的不平衡不是强弱不一，而是**一个共同的方向性过度**（§1.3）和一句共同的稳健性过度陈述（§3）。

### 1.2 仍然偏强或偏弱的句子

| 位置 | 原句 | 偏强/偏弱 | 建议英文改写 |
|---|---|---|---|
| `01:72`（摘要 A 结论） | "the accuracy **advantage** … depends on how the comparator is chosen" | 偏强：S6 区间含零，"advantage" 预设优势存在 | "the accuracy **gain** of LLM multi-agent systems over single-agent baselines depends on how the comparator is chosen" |
| `06:213`（结果小标题） | "Against the protocol-matched baseline, multi-agent systems **gained accuracy**." | 偏强：GRADE Very Low 下用陈述句式；数字本身可支撑"中位增益" | "Against the protocol-matched baseline, multi-agent systems **showed a median accuracy gain**." |
| `06:234`；`07:34` | "The two analyses differ **only** in the comparator rule" | **已核实有误**：S6 少 2 项研究、15 个比较（`06:227-229` 自己写了；`numbers_extra.tex:303-306`：k 26 vs 28，n 180 vs 195） | 见 §1.3 整段改写 |
| `06:239-241`；`07:39-40` | "The gain … **lies somewhere between** +2.00 and +4.70 pp" | 偏强：把两个点估计当硬边界，而 S6 的 CI 是 [−1.00, +4.50]、主分析 [3.00, 6.30]，两者在 [3.0, 4.5] 重叠；"lie between" 预设存在单一被界定的量 | 删去，改为"quantify how far the reported gain moves when the comparator rule alone is changed" |
| `01:75`；`01:100`；`07:211` | "The two estimates **bound** the gain from above and below" | 偏强：结论与摘要去掉了结果/讨论里的 "can be read as"，把启发式说成事实 | 删去或改为 "The two estimates show how sensitive the reported gain is to the comparator rule; they are not bounds on the gain attributable to collaboration." |
| `01:63`；`06:217`；`07:25-26`；`07:208` | "robust to 6 of the 8 computable **pre-specified** sensitivity analyses" | 偏强：见 §3（S4 空操作；S7–S9 非预设） | 见 §3 改写 |
| `07:41-42` | "it neither establishes an advantage of multi-agent systems over the strongest single-agent practice nor rules one out" | 恰当，保留 | — |
| `07:179-186`（For evaluation and procurement） | "A multi-agent system should therefore be preferred over a strong single agent only where the evaluation demonstrates a gain over that comparator and over an equal-budget self-consistency control" | 作为评估标准恰当；"therefore" 从 Very Low 证据推出规范结论略重 | "In the absence of such a demonstration, a gain measured against a weaker comparator should not be accepted as evidence of advantage."（把 "therefore" 句改为条件句） |

### 1.3 对"上界/下界"框架的独立判断（协调人指定）

**我的结论：这是过度声明，应当撤回；但它不是"回到第 1 轮之前"，而是换成"对照规则的敏感度"框架。** 统计审稿人（`round2_statistics.md` S1-1、S1-2、S1-5）已提出四条理由；我独立核对后全部成立，并补两条读者层面的理由：

1. **逻辑上自相矛盾**。稿件在 `06:359-363` 与 `07:44-47` 明确说，区分"协作"与"更多推理预算"的检验是 H4，而 H4 尚未运行；`07:106` 又说 "Neither estimate is the effect of collaboration as such"。既然界定协作贡献的检验没做，就不能宣称 S6 是"协作所增加内容的下界"——S6 的对照（研究内最准的单代理）**并不按预算匹配**，若 MAS 的额外预算本身带来准确率，S6 仍会**高估**协作贡献。因此 S6 至多是"对研究内所报告单代理的增益"的偏低估计，不是"协作增益"的下界。
2. **集合不同**。主分析 28 项研究/195 比较，S6 26 项/180 比较；"只差对照规则"不成立（统计审稿人复算：被丢的 ST057、ST063 若按主分析基线保留，S6 中位数不变、CI 下限 −1.0→−0.76，故对**数值**影响小，但**表述**必须如实）。
3. **数据上方向不一**。`figures/per_study_data.csv`：26 项共有研究里，两项研究级中位数**相等**的 8 项（ST022、ST048、ST074、ST079、ST090、ST104、ST115、ST121），**S6 高于主分析**的 2 项（ST041 +5.40→+18.45；ST008 +3.90→+4.30），其余 16 项 S6 较低。图 2 上 ST041 的浅色菱形落在深色圆点右侧，与 "S6 … favours the baseline" 当页可见地矛盾。我进一步核对了核对后提取表：ST041 全部 152 行的 `acc_strongest_single_agent` 都是同一个值 62.1，且在 101/152 个比较里**低于**该比较的匹配基线准确率（例：基线 67.6、75.7，"最强单代理" 62.1）；ST008 33/72 行、ST022 29/52 行同样"最强 < 匹配基线"。"最准确的单代理"不可能比同研究的一个匹配基线更不准——这是提取错误，稿件未披露（统计审稿人 S1-5；我独立核实其存在与范围）。
4. **把点估计当边界**。"lies between 2.0 and 4.7" 忽略了 S6 自身区间 [−1.0, 4.5]；一个区间跨零的估计不能充当任何量的"下界"。
5. **存在第三种可能**。稿件只对 S6 的对照提 winner's curse；但主分析里 MAS 配置同样常是作者在基准上调出来的（D5、D6 正是为此而设），所以两个数**都可能偏高**。"上界"的论证要求所有非协作成分都只朝有利于 MAS 的方向起作用，这未被检验。
6. **读者层面**："上界/下界"会让临床读者记成"多代理至少有 2 个点"，这正是稿件自己用 H4 未检验所否认的结论；而 Very Low 证据等级也不支持任何"界"的语言。

**合适的框架**：两个中位数回答的是"**仅改变对照规则，文献报告的增益会移动多少**"（研究级中位数移动 2.39 pp，超过 MID，触发预设稳健性规则）——这是一个干净的、已计算出来的、与 S6 集合差异无关的结果。至于"协作本身增加多少"，本综述**没有定位**，定位它需要等预算对照（H4）。这样写既保留了核心信息（对照依赖是结果而非假设），又不越过 H4 未检验这条线。

**建议改写（英文，可直接替换）**：

- 结果 3.5.1 "Reading the two estimates together"（`06:234-241`）与讨论首段第二段（`07:34-42`）合并为：

> The two analyses differ in the comparator rule and, because two studies report no most accurate single agent, in the comparison set (180 of 195 comparisons). Changing the rule alone moved the median of study-level medians by 2.39 pp, more than the MID, and the median over comparisons from +4.70 to +2.00 pp. Each rule is biased in a known direction. The protocol-matched baseline may lack the chain-of-thought prompting or sampling budget that the multi-agent condition receives, which inflates the primary median. The S6 comparator is the highest of several single-agent accuracies measured with sampling noise (winner's curse) and is not budget-matched by construction, so S6 deflates the median and still does not measure the gain over an equally resourced single agent, which is the comparison that hypothesis H4 specifies and that has not been tested. Neither median is therefore a bound on the gain attributable to collaboration: in 8 of the 26 studies that enter both analyses the protocol-matched baseline was itself the most accurate single agent reported, and the two medians coincide; the multi-agent configurations may themselves have been selected on accuracy, in which case both medians are inflated. What the two analyses establish is that the reported gain is sensitive to the comparator rule; they do not locate the gain attributable to collaboration, and the evidence at hand neither establishes an advantage over the strongest single agent reported in the same study nor rules one out.

- 摘要 A 结论（`01:71-79`）中 "The two estimates bound the gain from above and below; the evidence can neither locate it more precisely nor separate collaboration from a larger inference budget." → "The two estimates show how far the reported gain depends on the comparator rule alone; they do not locate the gain attributable to collaboration, which the evidence can neither separate from a larger inference budget nor establish against the most accurate single agent."

- 摘要 B（`01:100`）"The two estimates bound the gain from above and below." → "Changing only the comparator rule moved the median by 2.4 points, more than the pre-specified minimally important difference."

- 结论（`07:211-213`）"The two estimates bound the gain from above and below, and the available evidence, rated Very Low, could neither locate it more precisely nor separate collaboration between agents from a larger inference budget." → "The two estimates quantify how sensitive the reported gain is to the comparator rule; the available evidence, rated Very Low, neither locates the gain attributable to collaboration nor separates collaboration between agents from a larger inference budget."

- 讨论 4.2 "Comparators are uneven"（`07:102-107`）中 "The difference between the primary estimate and S6 measures how much the comparator rule matters in the present sample. Neither estimate is the effect of collaboration as such, and the reader should keep both in view (Principal findings)." → 保留，并把 "(Principal findings)" 改为 `Section~\ref{sec:disc-findings}`。这句本来是对的，它与边界段的矛盾说明边界段该改。

---

## 2. 论证链：引言承诺 → 结果兑现 → 讨论回应

| 引言承诺 | 结果兑现 | 讨论/结论回应 | 判断 |
|---|---|---|---|
| 主问题：ΔAcc 与 R 的权衡（`02:59-61`，"reported jointly with an inference-cost ratio"） | ΔAcc 兑现；R 可得 10/28 项、调用口径 4 项（`06:344-354`），联合分析未做（如实） | `07:48-53` 如实 | 如实；引言 "reported jointly" 仍应降调为 "reported alongside where available" |
| 贡献 (2) 对照规则 + S6 作为结果（`02:61-65`） | 兑现（3.5.1） | 兑现（4.1）——但边界论证过度（§1.3） | 兑现，措辞需改 |
| 贡献 (3) EG 分层（`02:66-68`） | 40 个 EG；33% 行 split/sampling 未报告（`06:126-128`） | **讨论仍未提这 33%**（`grep` 无） | 部分兑现，局限未回应（S2） |
| 贡献 (4) RoB 工具 + GRADE + 报告实践调查（`02:68-70`） | 3.3、3.7、3.8 兑现 | 4.4 "For research" 把报告实践变成最低报告集 | 兑现，好 |
| RQ1 "how does the gain change as the comparator becomes stronger?"（`02:100-102`） | 仅算最后一点（`06:273-276`） | `07:199-200` "For future reviews" 交代 | 已交代（第 1 轮断链已修复） |
| RQ2 + H1、H2 | 未检验，明说（`06:287-291`） | `07:199-200` 一句交代 | 已交代 |
| RQ3 机制 + 成本 | 描述性；成本太稀（如实） | 回应 | 如实 |
| H4（`02:120-124`，"critical test"） | 未运行（`06:359-363`） | `07:44-47` 回应；摘要 A 提、摘要 B 以"cannot separate … budget"概括 | 如实 |
| RQ4 + H3 | 降为数据可得性调查（`06:367-375`） | `07:55-60` 回应，"The absence is itself a finding" | 如实 |
| 与先行综述的空白（`02:46-56`） | — | `07:80-92` 比较 | 准确（见 2.1） |
| 临床/数字医疗读者的动机（第 1 轮缺） | — | — | 引言 `02:23-26` 已加一句；摘要 B 仍无 | 引言已补 |

**结论**：引言→结果→讨论的链条在第 2 轮基本闭合（第 1 轮的三处断链——对照梯度、H1/H2、与两篇基准研究的"方向一致"——都已处理）。剩余两处：EG 分层的 33% 局限没有进入讨论；主问题"jointly"的措辞与成本数据的实际可得性不匹配。

### 2.1 讨论对三篇参照文献的概括——逐篇原文核对

**MedAgentBoard（`02:33-35`；`07:64-67`；引用 `zhu2505`）**。原文 `extraction/text/arXiv_2505.12371.txt:363-367`："While multi-agent collaboration frameworks like MedAgents show competitiveness (e.g., 83.85% on PubMedQA multiple-choice), they do not consistently surpass the best single LLM configurations." 表 3（`:380-399`）：MedQA MC 最佳单代理配置为 CoT-SC 89.90，多代理 MedAgents 85.25、ColaCare 84.65；LLM 方法统一用 DeepSeek-V3-0324 作骨干（`:405-406`）。结论 `:668-671`："it does not universally outperform advanced single LLMs"。**稿件概括 "do not consistently surpass the best single-LLM configuration run on the same backbone" 准确**。一处小偏差：引言 `02:34-35` 的从句 "where that configuration used self-consistency sampling" 对 MedQA 多选题成立，但 MedAgentBoard 中 PubMedQA 自由问答的最佳单代理是 zero-shot DeepSeek-V3（91.23，`:363-364`），从句应限定到 MedQA 多选题。另：稿件说 MedAgentBoard "does not enter S6"（`07:73-75`），核对 `numbers_extra.tex:367`（`\StudyMedagentboardInSSix = no`）一致；其 3 个匹配比较中位 −2.65 与表 5 一致。

**MedicalAgentsBench（`02:35-37`、`02:40-41`；`07:67-73`；引用 `tang2503`）**。原文 `extraction/text/arXiv_2503.07459.txt:178-186`："The central finding … is that externalized and internalized reasoning are complementary. … layering agent workflows on top of reasoning models yields further gains: o3-mini + MDAgents achieves the highest overall accuracy (35.1%) … all surpassing bare o3-mini by 5–7 percentage points. This indicates that agents add value even when the underlying model is already strong"。成本–性能前沿：`:252-310`，图 4、图 5。污染：`:239-243` "several open-source models (DeepSeek-R1, QwQ-32B, Llama-3.3-70B) exhibit substantially higher scores, with some reproducing question texts at over 95% character-level accuracy on MMLU and MMLU-Pro"。**稿件三处概括均准确**。两处措辞可更准：(i) `02:36-37` "added several points of accuracy even to a strong reasoning model when the backbone was matched"——原文是 o3-mini 上 +5–7 pp，"several points" 偏轻，可写 "five to seven points"；(ii) `07:117-118` "several open-weight models reproduce large fractions of public benchmark items verbatim"——原文说的是"题目文本的 >95% 字符级相似"，不是"很大比例的题目"，应改为 "reproduce the text of public benchmark items at high character-level similarity (over 95% on MMLU and MMLU-Pro for some models)"。稿件对其在主分析 +5.00、S6 −2.80（30 个比较）的陈述与 `numbers_extra.tex:371-374` 一致，且 `07:72-73` "MedicalAgentsBench thus shows, within one study, the comparator dependence that this review quantifies across the literature" 是公平的。

**Zhu et al. 先行综述（`02:48-56`；`07:80-92`；引用 `zhu2026landscape`）**。原文 `extraction/text/DOI_10_21203_rs_3_rs_10668337_v1.txt`：`:218` "Meta-analysis of 30 comparisons from 8 studies"；`:1329` "The pooled OR was 2.22 (95% CI: 1.31–3.74)"；`:1331-1334` I² = 97.1%；`:223` "Multi-agent collaboration significantly improves MedQA accuracy"；`:221` "Cost-effectiveness varied by architecture"；`:1029` "We replicated their study"（Sun et al.），`:1653-1654` 两项研究结果相反；全文无 GRADE/证据确定性（`grep` 无命中）；提取只记录 "the comparator single-LLM model"（`:543`），无对照规则；敏感性分析为 leave-one-out、方差–协方差、配对亚组（`:757-808`），无按对照类型的调节分析；定量合并仅 MedQA。**稿件六点概括（30 个比较/8 项研究、OR 2.22 [1.31, 3.74]、高异质、成本取决于架构、仅 MedQA、未评级、无对照规则且未检验合并结果对对照的依赖）全部准确**；`07:84-86` "Our results do not contradict that finding" 是恰当的承接。

**一个稿件没处理的对照点**：该先行综述在 PROSPERO **前瞻性注册**（原文 `:365`，CRD420261370231；稿件自己的参考文献条目 [13] 也印出了这个号），而本稿在 `03:28-30` 与 `08:25-29` 说 "PROSPERO was not used because it registers reviews of health interventions and outcomes, whereas this review addresses a methodological question with surrogate outcomes"。审稿人会问：同一问题的先行综述为何能在 PROSPERO 注册？建议改为如实的理由（如：PROSPERO 可注册，但选择 OSF 是因为数据、代码与修订日志同库；回顾性注册是局限），不要断言 PROSPERO 不适用。

---

## 3. 客观性与证据充分性

### 3.1 超出证据强度的句子（经核实）

**(a) "robust to 6 of the 8 computable pre-specified sensitivity analyses"**（`01:63`、`06:217`、`07:25-26`、`07:208`；表 9 注 `06:403` "Pre-specified sensitivity analyses"）。这句是核心信息的一半，经核实有三处不实：

- **S4 是空操作**。`analysis/lib/selection.py:197-201` 用 `r.rag_used.upper().startswith("Y")` 判断是否使用检索/工具，而核对后提取表的取值是 TRUE/FALSE/true/false/NA/unclear（我只读统计 `extraction/v2/reconciled/ST*.csv` 3285 行：FALSE 2441、TRUE 504、false 149、NA 133、true 36、unclear 22），`.upper()` 后没有以 "Y" 开头的值，过滤器命中 0 行。因此 S4 ≡ 主分析（表 9：k=28、n=195、位移 +0.00），"稳健"是空洞的。同一缺陷使主分析准入条件 (v) "give the baseline the same access to retrieval"（`06:209-210`；`05:83`）在代码里不触发（`selection.py:177` 同一写法）。代码库自己有能识别 "true" 的 `truthy()`（`dataset.py:62-63`）。与 `round2_statistics.md` S1-4 一致；我独立核实了取值分布与代码行。
- **"pre-specified" 对 S7–S9 不成立**。冻结方案 `design/plan.md:386-391` 列 S1–S6；`protocol/amendments.csv:8` A-007（2026-10-02，`seen_any_result_data = Y`）新增 S7；`:13` AM-09 新增 S8，理由栏直接引用实测结果（"研究级中位由 +6.15 降至 +3.37"）；`:16` AM-12 新增 S9。`05:122` "Nine sensitivity analyses were pre-specified" 与 `06:389` "the nine pre-specified sensitivity analyses" 与修订记录不符。与 `round2_statistics.md` S1-6 一致。
- 因此 8 项"可算"里真正**预设且非空洞且稳健**的只有 S1、S3；S5 只触发无信息的保留判据（已如实说明）；S6 不稳健。

**建议改写**（摘要 A `01:63`、讨论 `07:25-26`、结论 `07:208`）：

> The estimate was unchanged when studies at high risk of bias for baseline comparability (S1) or selective reporting (S3) were excluded, when the investigator's own study was removed (S7) and when secondary-tier evaluation groups were admitted (S9); it fell to +4.00 pp when preprint-only studies were admitted (S8). S1–S6 were pre-specified in the protocol and S7–S9 were added by amendment (S8 and S9 after provisional results had been seen). The retrieval/tool restriction (S4) excluded no comparison as implemented and is being corrected.

方法 `05:122` 改为："Six sensitivity analyses were pre-specified in the frozen protocol (S1–S6); S7 was added by amendment A-007 before extraction, and S8 and S9 by amendments AM-09 and AM-12 after provisional results had been seen. All nine are reported." 表 9 注与 `06:389` 同步。

**(b) "The two analyses differ only in the comparator rule" / "bound the gain from above and below"**——见 §1.3。

**(c) S6 的数据问题未披露**。`06:226-229` 只说丢了 2 项研究/15 个比较，没说**谁的字段错了、方向如何**。ST041 的 S6 中位数 +18.45（图 2 浅色菱形在 +18 处）由提取错误造成（§1.3 第 3 点）。在重新提取之前，S6 段落至少应加一句：

> In two of the 26 studies (ST041, ST008) the recorded accuracy of the most accurate single agent is a single value repeated across benchmarks and backbones and lies below the matched baseline in most comparisons; the S6 median of these studies therefore exceeds the primary median. Excluding them gives an S6 median of 1.5 pp (95% CI −1.5 to +3.85) [数字待重算后以宏替换].

**建议**：重新提取 ST041、ST008（以及 ST022 的 29 行"最强 < 匹配基线"）的最强单代理准确率后重跑 S6，更新宏；图 2 说明注明 ST041 的情况。

### 3.2 GRADE Very Low 下结论措辞是否相称

大体相称：结论用 "rated Very Low"、"could neither locate … nor separate"，摘要 A/B 都说 "does not demonstrate clinical benefit"，4.2 首段把"考试 ≠ 临床"写成结论边界而非道歉。不相称的两处就是 §3.1 的 (a)(b)：Very Low 证据不支持"界"，也不支持"6 of 8 pre-specified"。另一处小的：表 11 发表偏倚一栏写 "Observed at grading: gap 17.4% (52 of 298)"，而同一页（p.29）结果 3.6 写 "81 (18.8%) of 431"——同一指标两个数，GRADE 用的是 2026-10-02 的旧测量（宏注 `numbers_extra.tex:115-117`；README 记 52/298 为写死的回退值）。两者都 ≥10%，降级不变，但表 11 应改用当前测量或在注中说明"graded on 2 October with the then-measured value"。

### 3.3 "尚未分析"的交代是否清楚而不啰嗦

H1–H4、对照梯度、δ_base、Pareto/ICAR、按结局 R 的 GRADE、D5 患病率、机制对比——每项都写了"未算/未检验"，没有写成结论（已逐词检索 "monoton/gradient/prove"：仅在"未算"语境出现）。交代次数：H4 共 8 处（摘要 A、引言 ×2、方法、结果、讨论 ×3），略多但每处角度不同，可接受；"A-012 未落地"正文出现 17 次，偏多，建议集中在方法 2.1、结果 3.1（Publication status 段）与讨论 4.3 三处，其余用 "see Publication status" 交叉引用。

---

## 4. 读者界面

### 4.1 术语首现与一致性

| 术语 | 首次出现 | 定义 | 判断 |
|---|---|---|---|
| MAS | `02:16` "\emph{multi-agent systems} (MAS)" | 有 | 定义后全文只在 `05:62` 用了一次，其余都写全称——缩写基本无用，可删 |
| EG | `02:66` "Evaluation-group stratification"（引言拼写全称）；`03:142-143` "(EGs)" | 有 | 一致 |
| Type A/B/C | `04:172-174`（数据项）；`05:76-78` 再释 | 有 | 一致；表 5 用 "Type A" 在定义之后 |
| core-three / strict | "three core dimensions" `02:62`、`02:89-90`（给出三维）；"core-three-matched" `03:55`；**"strict" 在 `04:172` 先用**，其定义（prompt/解码对等 + 预算对等）到 `05:125-126` 才给 | 部分 | 把 strict 的定义前移到 `04:172` |
| MID | `01:61`（摘要）、`02:94-95`（引言）、`05:65` | 有 | 一致；`06:201` 在结果里又定义一次，可删 |
| S1–S9（敏感性分析） | `05:122-138` | 有 | **与 "Supplementary File S1/S2"、"Supplementary Table S3–S6" 撞名**：`03:76`、`03:237`、`03:239`、`05:98`、`06:43`、`06:95`、`06:122`、`06:164`、`06:190`、`08:38`、`main.tex:77-80`。最要命的是 `06:190` "Supplementary Table S6 will report every comparison" 与同段的 "sensitivity analysis S6"。规模带已改 SB1–SB6、筛选阶段已改 "title/abstract/full-text stage"（第 1 轮 S2-04 的另两义已除），但这一义没除 |
| SB1–SB6 | `04:161-163` | 有 | 一致（表 5、表 8 注均重述） |
| D1–D6 | `05:19-32` | 有 | 一致 |
| 主分析 / S6 | `04:159` 先出现 "sensitivity analysis S6"（定义在 `05:128-131`），但该句自带说明 | 可 | — |
| 行 vs 比较 | `03:153-155` "each row of the extraction table is one such comparison"；`04:89-91` | 有 | 但 `05:104-105`/`06:210-211`/表 5 注对"折叠"的描述与代码不符（折叠的是 2–6 个**不同**合格基线的平局组、取中位数，不是"identical comparisons"；`round2_statistics.md` S1-3，`analysis/lib/estimators.py:25-38`）——读者会以为数据里有重复行 |
| 研究 vs 报告 | `03:153-157` "Units" 段 | 有 | 一致；摘要 "136 reports (134 studies)" 正确 |
| k、n | 表 7 注 `06:246` "$k$ studies, $n$ comparisons" | 有 | 引言 `02:43` 的 "$k$" 是自一致性抽样次数，与表中的 k（研究数）异义，改写为 "self-consistency at an equal number of samples" |
| RRB/CEI/ICAR | `04:141-144` | 有 | 全文无数值；定义可移补充材料 |
| "main analysis" | `03:99`（表 1 IN7）唯一一处；其余 16 处均 "primary analysis" | — | 统一为 primary analysis |
| "the team" | `03:34`、`03:38` "The research team comprises a single investigator" | — | 单人团队自称 "the team" 别扭，改 "the investigator" |
| "the author" vs "the investigator" | `01:43` "on the author's authorisation"；方法用 "the investigator's" | — | 摘要统一为 investigator |
| "independent" | `01:41` "Two **independent** AI reviewer instances" | — | 与 `04:78`、`07:130`、`08:97` "not independent raters/reviewers/judges" 直接冲突；改 "Two AI reviewer instances working blind to each other" |

### 4.2 句长（正文，不含表格与注释）

| 文件 | 词数 | 句数 | 中位 | p90 | p95 | 最长 | >45 词 |
|---|---|---|---|---|---|---|---|
| 01 标题/摘要 | 819（A 583 + B 164） | 30 | 26 | 49 | 51 | 61 | 6（20%） |
| 02 引言 | 1,139 | 34 | 29 | 53 | 64 | 167 | 6（18%） |
| 03 方法 a | 1,798 | 62 | 27 | 47 | 57 | 87 | 7（11%） |
| 04 方法 b | 1,848 | 69 | 21 | 48 | 50 | 177 | 8（12%） |
| 05 方法 c | 1,951 | 70 | 26 | 46 | 54 | 111 | 7（10%） |
| 06 结果 | 2,993 | 113 | 24 | 43 | 56 | 82 | 9（8%） |
| 07 讨论 | 2,229 | 80 | 26 | 51 | 62 | 74 | 12（15%） |
| 08 声明 | 956 | 32 | 29 | 58 | 58 | 78 | 5（16%） |

与第 1 轮相比（中位 25、p90 58、>45 词占 17.5%），结果部分的句长明显改善（p90 43）；引言与讨论因为新增比较段落变长。仍须拆的句子：`04:161-176`（177 词，把整个 codebook 列成一句——应为表）、`02:58-70`（167 词的四点贡献，可接受为列举但应改成 itemize）、`05:122-138`（111 词列 S1–S9，应改为交叉引用表 9）、`03:127-137`（87 词的六条"不算 MAS"）、`06:205-210`（82 词的准入条件 (i)–(v)）。

### 4.3 篇幅

引言 ~1,140 词（目标 ~800；第 1 轮 ~910）；**方法 ~5,600 词（目标 ~3,000，约 1.9 倍；第 1 轮 ~6,000）**；结果 ~3,000（目标 ~2,500；第 1 轮 ~4,200，已达标）；讨论 ~2,230（目标 ~1,800；第 1 轮 ~1,740，新增两段比较所致）；声明 ~950（第 1 轮 ~1,100）。正文合计约 13,700 词。

### 4.4 重复（只数正文，不含注释）

| 披露项 | 第 1 轮 | 第 2 轮 | 位置 |
|---|---|---|---|
| D-016（AI 执行代理行使仲裁） | 5 | **6** | `03:41-49`、`04:62-63`、`04:112`、`07:126-130`、`08:42-46`、`08:92-94` |
| 评审模型更换 | 5 | 4 | `03:70-73`、`04:71-75`、`07:145-146`、`08:39-41` |
| 抽查"已抽出未判定" | 4 | 4 | `03:46-48`、`04:65-69`、`07:144-145`、`08:95-96` |
| 两臂数字（ArmA/ArmB） | 3 | 2 | `06:260-266`、`07:133-136` |
| 报告实践数字（StudCostAny/StudMultiRun/StudPredPublic） | 3 | 3 | `06:489-501`、`07:109-112`、`07:188-190` |
| "同模型实例不独立" | 3 | 3 | `04:77-81`、`07:130-133`、`08:96-97` |
| "113 of 771 未获取" | 2 | 2 | `06:31-32`、`07:146-148` |
| A-012 未落地 | — | **17** | 见 §3.3 |

**判断**：重复问题基本未处理。建议每项保留 Methods（事实）与 Discussion 4.3（局限）各一次；Declarations 只保留标识符并指向 Methods（第 1 轮 S3-13 未做）；2.5 "Limits of AI review"（`04:77-81`）整段可压成一句指向 4.3（第 1 轮 S3-16 未做）。

### 4.5 内部路径与内部编号

- 内部文件路径：正文 **0 处**（第 1 轮 S2-18 已修复，核对了 `protocol/`、`design/`、`extraction/`、`screening/`、`analysis/`、`search/`、`gate/` 七类前缀）。
- 内部编号仍读者可见：(i) **表 5 "Study" 列全部是 ST001…ST130，图 2 每行标签以 "ST059 Wang 2025" 开头**（`tables/tab_primary_studies.tex`、`figures/per_study_tikz.tex`，生成文件），"ST" 从未对读者定义；表 5 已有参考文献号 [23]–[50]，Study 列可改为序号或删去，图 2 标签改 "Wang 2025 [35]"。(ii) 决策号 D-011、D-013、D-016、D-017、D-021、D-032，修订号 A-001…A-012、AM-07…AM-12，裁决规则 A-R1…A-R16，校准标准 C-2/C-3/C-4，门 G0/G1——多数首次出现时有一句说明，可接受；但 D-021（`04:151`）与 AM-07/AM-10/AM-11（`05:48-51`）是裸编号，读者无需知道，删去编号保留事实即可。(iii) 评审者代号 R-A/R-B、E-A/E-B 已定义，可。

### 4.6 段落顺序

- 结果 3.1 现在有图 1 托底，两臂流程段落可读性比第 1 轮好得多；但 "Agreement between reviewer sides" 段与 Methods 2.5 "Calibration and agreement" 逐句重复（κ 值全套出现两次，`04:39-51` 与 `06:64-75`），建议结果只保留一句并引用方法。
- 结果 3.1 "Publication status (A-012)" 段放在 "Agreement" 之后、"16b" 之前，合理。
- 结果 3.5.1 的 "Dependence on the extractor" 段仍夹在主估计与 RQ1 之间，打断"主分析 → S6 → 一起读"的节奏；建议移到 3.7 或讨论 4.3（那里已经重复了一次）。
- 讨论 4.1 现在有 7 段（首段、对照、H4/成本、难度、两篇基准、先行综述），"Relation to …" 两段放在 "Limitations" 之前是对的，但 4.1 已 ~900 词，可把 "Item difficulty" 并入 "Collaboration and inference budget" 段。
- 讨论 4.4 "For future reviews" 把"本综述还没算的东西"（对照梯度、H1–H4、δ_base）写成对**未来综述**的建议，其实是对**本综述待办**的交代，位置 misleading；建议改名为 "Analyses still open in this review" 放到 4.3 "Work still open"。

---

## 5. 图表逐个评估

| 编号（PDF 页） | 必要？ | 能否独立看懂？ | 问题 / 更好的呈现 |
|---|---|---|---|
| 表 1 IN1–IN7（p.7） | PRISMA 5 需要 | 可 | IN7 一格里写了"冻结版"与"A-012 修订版"两种规则，读者要读两遍。建议与表 2 合并为一张进补充材料，正文一句话概括，只保留 IN1 的判据段（`03:127-140`，这段写得好） |
| 表 2 X1–X11（p.8） | 同上 | 可；X10 是一段说明 | 进补充材料 |
| 表 3 来源（p.10） | 必要（PRISMA-S） | 可；OpenAlex 脚注 a、Scopus 截断脚注 b、Cochrane 脚注 c 都有了 | 好。唯一小问题：脚注 a 写 "screened in the supplementary arm"，与 `03:162-165` 一致 ✓ |
| 表 4 16b 边界（p.21） | **必要且有趣**（134→28 的原因） | 可；行加平 67+19+6+2+4+1+4 = 103 ✓（第 1 轮 S1-04 已修）；表注说明最后一行在外 ✓ | "Publication status 67" 这一行其实就是 A-012 将要排除的预印本；可在行内注明 "(X11 under A-012)"，已有。好 |
| 表 5 特征表（横排，p.23） | **必要** | 可读；引用列 [23]–[50] 已加 ✓；RoB 列已加 ✓；R 列注已说明 US$/tok ✓ | (i) Study 列的 ST 编号是内部编号（§4.5）；(ii) 没有 S6 列——图 2 有、表 5 没有，读者无法从表 5 查到任一研究的 S6 值，建议加一列 "S6 ΔAcc"；(iii) 没有"对照类型"列（14 值词表已提取），而这正是全文的主题变量；(iv) 按 ST 编号排序无意义，按主分析 ΔAcc 排序与图 2 对应 |
| 表 6 RoB 逐域（p.25） | **必要**（第 1 轮要求的维度分布） | 可；各列加和 28 ✓ | D3、D4 两列 high 18/18 而 overall high 17——读者会问为何 D3 高不拉高 overall；表注已说 D1/D5/D6 为 critical 域 ✓，可再加半句 "D2–D4 high yields some concerns unless a critical domain is high" |
| 表 7 主分析/S6（p.26） | **必要** | 可 | S6 行 "≥MID" 仍是 "–"，可算（S6 比较中 ≥2.0 pp 的比例）或注明原因；两行表可并入表 9 作为前两行，减少一个展示项 |
| 表 8 亚组（p.27） | 描述性 | 可；k<5 不给 CI ✓（第 1 轮 S3-05 已修）；"NR" 档（k=8）给了 CI，读者不知 "NR" 是什么代理数 | 进补充材料，正文保留两句（规模带 SB1、代理档 A2）；或至少删 NR 行的 CI |
| 表 9 敏感性（p.29） | **必要** | 可；Shift/Robust 两列已加 ✓ | S5 "Robust = no" 与正文"保留判据对其无信息"矛盾（`06:393-396`），应标 "n/a†" 并脚注；S4 行需按 §3.1 处理 |
| 表 10 SoF（p.30） | 必要 | 可 | 只有 3 行、与表 11 同页；**与表 11 合并**为一张 "Summary of findings with GRADE detail"，减少一个展示项 |
| 表 11 GRADE 逐维（p.30） | **必要**（第 1 轮 S2-15 已修） | 可；阈值/观察值/降级三列齐 ✓ | 发表偏倚行 "17.4% (52 of 298)" 与同页正文 "81 (18.8%) of 431" 冲突（§3.2）；"Imprecision −0" 配 "interval excludes zero, width 3.30, k=28" 清楚 |
| 图 1 PRISMA 流程（p.19–20） | **必要**（第 1 轮占位已落地） | 可读；两臂并排，数字全部与正文一致（我逐步核过：主臂 7996+658=8654；−3631=5023；−1708=3315；−2544=771；−113=658；412+136=548；548+110=658 ✓。补检臂 11540−8700=2840；2798−1015=1783；−1476=307；−131=176；155+15=170；170+6=176 ✓） | 整张图占一个横排页，字号偏小；PRISMA 2020 原版是竖版，两臂可以上下排（主臂在上、补检臂在下）改成竖版放普通页，省一页。Included 框里 "Primary analysis: 28 peer-reviewed studies, 195 matched comparisons" 是好的桥接 |
| 图 2 逐研究哑铃图（p.24） | **必要**（直接支撑核心信息） | 可读；图注自足（轴范围、轴外箭头、空心圆、两条参考线都解释了） | (i) 行标签的 ST 编号（§4.5）；(ii) 顶部刻度 4.7 / 2.0 是**比较级**中位数，而点是**研究级**中位数（其中位数 4.88 / 2.49），读者会发现刻度不在点的中位处——改为标注 "median of study medians 4.88 / 2.49" 或两种都标；(iii) ST041 的浅色菱形在 +18.45，与图注/正文"S6 偏向基线"相反，图注需说明是提取问题（§3.1(c)）；(iv) 颜色/形状双通道 ✓ |

**展示项数量**：主文 2 图 + 11 表 = 13 项。建议：表 1+2 合并进补充；表 7 并入表 9；表 10 并入表 11；表 8 进补充。主文变为 2 图 + 6 表（3、4、5、6、9、11）。npj Digital Medicine 的展示项上限**需核对作者指南**（仍未核对，见 §6），但 13 项对任何npj 系列文章都偏多。

---

## 6. 对 npj Digital Medicine 读者的适配

**动机**：引言 `02:23-26` 新增的一句（"these benchmarks are what vendors and evaluators cite when an LLM system is put forward as clinically capable, so the size of the gain, and the comparator against which it is claimed, matter to anyone who has to appraise such a claim"）把考试基准与临床能力声明联系起来，方向对；但它紧跟在 "Examination accuracy is of course a surrogate for clinical reasoning" 之后，先退一步再进一步，力度弱。建议把它单独成句并放在段落开头。摘要 B 仍没有一句面向临床读者的话（只有 "widely proposed for medical question answering"）。

**Implications 是否落地**：4.4 现在三段——"For evaluation and procurement"（对评估者的要求：最强单代理基线 + 等预算自一致性对照 + 逐题成本）、"For research"（五条最低报告集）、"For future reviews"。第一段是实用的，但读者对象仍是评估者而不是医院/企业；对 npj 读者更落地的一句是："A hospital or procurement team appraising a vendor claim of 'multi-agent gains' should ask for the strongest single-agent baseline on the same backbone and the per-question call count."第二段是全文对 npj 读者最有用的产出 ✓。第三段位置错（§4.6）。

**作者指南**：仍未核对（README 已记）。需核对的项目：摘要字数与是否允许小标题（摘要 A 583 词、摘要 B 164 词）；正文词数上限（现约 13,700 词，方法约两倍于目标）；主文展示项上限（现 13 项）；参考文献上限（现 50 条，含 5 条重复）；是否要求 PRISMA 2020 清单作为补充文件（已列 S7）；AI 使用声明的格式要求（现有声明完整，但第 1–16 批模型名缺）；回顾性注册是否可接受（现未注册）。本报告不臆造具体数字。

**其他**：npj 编辑会对"AI 做了全部筛选与提取、研究者未逐条裁定、抽查 0 判定"要求至少一个人类第二评审的抽样验证结果——稿件已如实写 0 判定，这是对的，但提交前需要把抽查做出来。cover letter 需要论证"基准评测方法学系统综述"在该刊范围内，稿内可通过引言首段体现。

---

## 7. 16 项质量要求打分（1–5）与第 1 轮对比

| # | 项目 | 第 1 轮 | 第 2 轮 | 升降原因 |
|---|---|---|---|---|
| 1 | 逻辑性 | 3 | **3** | 持平。引言→结果→讨论链条闭合（梯度、H1/H2、两篇基准研究的"方向一致"矛盾已处理）；但"上界/下界"论证与稿件自己的 H4 立场和 `07:106` 矛盾，"只差对照规则"为假（§1.3）。降的和升的相抵 |
| 2 | 完整性 | 2 | **4** | 升。纳入研究全部有引用、RoB 逐域表、GRADE 逐维表、图 1/图 2 落地、先行综述比较、摘要含 H4 与 A-012 状态、摘要 B 含 AI 评审。扣分：S6 字段错误未披露；对照类型分布（已提取）未报告；EG 33% 局限未入讨论 |
| 3 | 必要性 | 3 | **3** | 持平。PRESS 两轮细节、G0/G1 门禁、文本转换时间线、行粒度裁决、校准 κ 两套、抽查样本数仍在正文；表 1/2 仍占主文 |
| 4 | 可读性 | 3 | **4** | 升。宏后空格、PRISMA 条目号标题、内部路径、规模带改名、硬编码节号全部修复；结果句长 p90 从 58 降到 43。扣分：ST 编号在表 5/图 2；"Supplementary S1–S6" 与敏感性 S1–S9 撞名；`04:161-176` 177 词句 |
| 5 | 可复现性 | 4 | **3** | **降**。描述的方法与实现不符：主分析准入条件 (v) 与 S4 的过滤器在代码里不触发（`selection.py:177,199-200`），按稿件描述复现将得到不同的主分析集；"折叠重复比较"的描述与 `collapse_ties` 不符；S6 对照字段在 ≥2 项研究里提取错误。其余（协议哈希、bootstrap 规格、裁决规则、宏生成器）仍到位 |
| 6 | 简洁性 | 2 | **3** | 升。结果从 ~4,200 词降到 ~3,000；表 4（排除码）并入正文。扣分：方法仍 ~5,600 词；D-016 ×6、抽查 ×4、报告实践 ×3、A-012 ×17；声明与方法重复（S3-13/S3-16 未做） |
| 7 | 一致性 | 3 | **3** | 持平。核心数字宏驱动、跨节一致；对三篇参照文献的概括与原文一致（好）。新的不一致：17.4% vs 18.8%；"nine pre-specified" vs 修订记录；状态框"6 份 reviewed but not settled" vs 摘要；参考文献 5 篇重复且 MedicalAgentsBench 两条卷期页码不同；"independent" vs "not independent" |
| 8 | 连贯性 | 3 | **4** | 升。M–R–D 一一对应；H1–H4、梯度在讨论有交代；与先行综述、与两篇基准研究的关系写清了。扣分：EG 33% 局限断链；"For future reviews" 位置错 |
| 9 | 相关性 | 4 | **4** | 持平。紧扣 RQ1–RQ4；引言加了临床动机一句。摘要 B 仍缺 |
| 10 | 客观性 | 3 | **3** | 持平但方向反转。第 1 轮是"把分不清写成没有"（apparent/decides/modest），本轮是"把敏感度写成边界"（bound/upper bound/lower bound/"lies between"）与"把空操作与事后新增写成预设稳健"（6 of 8 pre-specified）。零结果与未分析的披露仍是模范 |
| 11 | 准确性 | 3 | **3** | 持平。宏数字准确；对 Zhu et al.、MedAgentBoard、MedicalAgentsBench 的概括经原文核对准确（第 1 轮未核实项全部核实为准确）。扣分：参考文献重复与勘误条目；17.4% vs 18.8%；"differ only in comparator rule"；状态框；"nine pre-specified" |
| 12 | 研究有效性 | 4 | **3** | **降**。方法学选择（配对差、研究为推断单位、聚类 bootstrap、预设 MID、禁止计票、S6 预设）仍正确；但"界"的推理不成立（§1.3），S4 与条件 (v) 未实现，S6 对照字段有错，"identical comparisons collapsed"描述错误——这些让所述方法与实际分析之间出现裂缝 |
| 13 | 证据充分性 | 3 | **3** | 持平。结论大体与 Very Low 相称；"bound" 与 "6 of 8" 两处超出证据；成本结论仍靠 4 项研究（已说明） |
| 14 | 贡献清晰性 | 3 | **4** | 升。相对 Zhu et al.（对照规则、配对差、三基准家族、GRADE）与相对两篇基准研究（系统样本、预设规则、预设检验、确定性评级）的增量现在明确且准确；报告实践调查提升为最低报告集。扣分："对照规则的敏感度"这一贡献被"界"的过度声明拖累 |
| 15 | 适用边界与透明性 | 4 | **4** | 持平。D-016 全文一致；注册"尚未提交"；预试阶段披露；模型更换；预印本代价；未获取全文。扣分：S7–S9 的修订身份、S4 空操作、S6 字段问题未透明 |
| 16 | 引用可靠性 | 3 | **4** | 升。28 项纳入研究全部有 Crossref 核实条目；引言与讨论对三篇文献的陈述与原文一致；无虚构。扣分：**5 篇纳入研究在参考文献表出现两次**（[3]=[30]、[8]=[33]、[9]=[24]、[10]=[37]、[11]=[38]），且 [11] 指向 Patterns 的勘误记录（DOI 10.1016/j.patter.2026.101658，Crossref `update-to` 指向原文 10.1016/j.patter.2026.101610）；[10] 与 [37] 作者表不一致（"Wang, Zixiang" vs Crossref 的 "Wang, Wang"）；两处 CITATION-TODO 仍在 |

**平均分：55/16 = 3.4**（第 1 轮 50/16 = 3.1，**+0.3**）。

**最低三项**：多个项目并列 3 分；按对稿件的影响我取——**客观性**（核心信息的方向从"过低"变成"过高"，外审人第一眼就会抓）、**研究有效性**（所述方法与实现之间出现裂缝：条件 (v)、S4、S6 字段）、**简洁性**（方法仍两倍于目标，披露项重复未减）。升幅最大的是完整性（2→4）与引用可靠性（3→4）——这两项是第 1 轮最低的两项，说明第 2 轮修订把力气用在了对的地方；降幅的两项（可复现性、研究有效性）都是本轮**新发现**的实现层面问题，不是修订引入的，但稿件必须如实反映它们。

---

## 8. 外审人现在最可能要求修改的 5 件事（按重要性）与发表最低条件

1. **撤回"上界/下界"框架，改为"对照规则敏感度"，并披露 S6 的数据问题。** 主分析与 S6 不是同一集合（26 vs 28 项研究），8 项研究两估计相等、2 项 S6 反高（ST041、ST008，图 2 可见，由 `acc_strongest_single_agent` 字段错误造成），S6 对照不按预算匹配而 H4 未检验——因此 S6 不是"协作增益"的下界。重写摘要 A/B、结果 3.5.1、讨论 4.1、结论（§1.3 给了英文）；重新提取 ST041/ST008/ST022 的最强单代理准确率后重跑 S6；在此之前在 S6 段与图 2 注中披露。
2. **修正稳健性陈述。** "robust to 6 of the 8 computable pre-specified sensitivity analyses" 把空操作的 S4 和看到结果后新增的 S8、S9 算了进去；主分析准入条件 (v) 在代码里未执行。修 `selection.py` 的 `startswith("Y")`（数据取值 TRUE/FALSE）、重跑 S4 与条件 (v)、按修订记录标注 S7–S9，把 "6 of 8" 改成点名陈述（§3.1 给了英文）。
3. **参考文献表去重并修正勘误条目。** 五篇纳入研究各出现两次（MedAgents、S-DAG、Graph-of-Agents、MedAgentBoard、MedicalAgentsBench）；引言与讨论引用的 MedicalAgentsBench 条目 `tang2503` 是 Patterns 的勘误记录（101658），表 5 引用的是原文（101610）。统一用 `refs_included.bib` 的条目，删 `refs.bib` 里的重复键；MedAgentBoard 作者表以 Crossref 为准。
4. **读者界面收尾。** 表 5/图 2 去掉 ST 编号（表 5 加 S6 列与对照类型列）；"Supplementary File/Table S1–S6" 与敏感性分析 S1–S9 撞名，改补充材料编号（如 Supplementary Appendix 1–7）；表 11 的 17.4% 与正文 18.8% 统一；状态框的"6 份 reviewed but not settled"改正；摘要 "independent" 改掉；方法压缩约 40%（PRESS 细节、门禁、文本转换、校准 κ 重复、codebook 长句进补充材料或表格），D-016/模型更换/抽查各留两处。
5. **期刊适配与论证补强。** 主文展示项从 13 减到约 7（表 1+2、表 8 进补充，表 7 并入表 9，表 10 并入表 11；图 1 改竖版）；用已提取的 baseline_type 字段给出 195 个比较的对照类型分布，以支撑"增益通常建立在弱基线上"这一前提（否则在摘要与引言里把它写成待检验的动机而非事实）；EG 的 33% 局限写进讨论 4.2；PROSPERO 的理由改为如实（先行综述已在该平台注册）；引言的临床动机一句移到段首并进摘要 B；作者指南核对（摘要、字数、展示项、参考文献、AI 声明格式）。

**可发表的最低条件**：
- 上述 1–3 全部完成（它们是外审人一定会抓的事实层面问题）。
- 第 4 项中影响理解的子项完成（ST 编号、S 撞名、17.4/18.8、状态框、"independent"）；方法压缩可在revision阶段做。
- 已知的流水线事项：未定稿记录（主池 110、补检 6）与 ARB 分歧处理完毕或证明不影响主分析；A-012 落地；S6 字段重新提取；S4/条件 (v) 修复重跑；OSF 注册号、数据/代码 DOI、资助、作者信息落地；抽查样本判定完成（至少报告结果）；第 1–16 批评审模型信息或明示无法追溯。
- H4：要么算出来，要么明确报告"无任何纳入研究提供等预算对照"的数据可得性调查（现在只写了"未运行"）。

---

## 9. 回归核对：第 1 轮编辑报告的 S1 与主要 S2 条目

### 9.1 第 1 轮 S1（6 条）

| 第 1 轮 ID | 问题 | 状态 | 证据 / 备注 |
|---|---|---|---|
| S1-01 | 讨论 "upper bound lies close to the MID" | **已修复** | `07:29-32` 现为 "That interval includes zero, and it also includes gains above the MID; its point estimate equals the MID."（+2.00 = MID，+4.50 > 2×MID，准确） |
| S1-02 | 摘要 B / 3.8 把 \StudR 写成 call ratio | **已修复** | `01:67` "A cost ratio was available for \StudR\ studies, expressed in LLM calls for \StudRCalls"；`01:102` 无 "call"；`06:494-495` 同 |
| S1-03 | "33 from MedMCQA (33 studies)" | **已修复** | `06:125` 用 \BenchMedMCQAStudies（7）；PDF p.22 应为 "(7 studies)" |
| S1-04 | 表 5 加不平、缺 match-level 行 | **已修复** | `06:109` 新增 "Matching … \GateMatchLevel"；67+19+6+2+4+1+4 = 103 ✓ |
| S1-05 | 摘要 A / 讨论 4.3 / 声明的 D-016 措辞 | **已修复** | `01:41-43`、`07:126-130`、`08:42-46` 均为"AI 执行代理在研究者授权下执行；研究者为仲裁人与担保人但未逐条裁定"。**新引入的小问题**：摘要 `01:41` "Two **independent** AI reviewer instances" 与非独立性声明冲突（本轮 S2） |
| S1-06 | "upper bound" 单边解释 | **修复有误（过度矫正）** | 第 1 轮建议写成上下界；稿件照做，但本轮统计审稿人与我独立判断都认为"上界/下界"本身是过度声明（§1.3）。第 1 轮建议中 "can be read as" 的限定在结论与摘要里被丢掉了，且"只差对照规则"在集合上不成立。应改为"对照规则敏感度"框架 |

### 9.2 第 1 轮 S2（24 条）

| 第 1 轮 ID | 问题 | 状态 | 证据 / 备注 |
|---|---|---|---|
| S2-01 | 28 项纳入研究无一被引用 | **已修复**（引入新错误） | `refs_included.bib` 28 条、表 5 引用 [23]–[50]；但 5 篇在 `refs.bib` 里另有重复键（本轮 S1） |
| S2-02 | 宏后空格被吞 | **已修复** | 全部宏以 `\xspace` 结尾（`main.tex:20-24`）；PDF p.19 "7996 records"、"3631 duplicates" 正常 |
| S2-03 | 声明中括号内 TODO 吞掉正文 | **已修复** | PDF p.36–37 "Use of artificial intelligence" 两段渲染完整 |
| S2-04 | S1 三义 | **部分修复** | 规模带改 SB1–SB6 ✓、筛选阶段改 title/abstract/full-text stage ✓；**"Supplementary File/Table S1–S6" 与敏感性 S1–S9 仍撞名**（本轮 S2） |
| S2-05 | PRISMA 条目号当标题 | **已修复** | 标题全部为普通标题（"Outcomes."、"Data preparation."、"Registration"），条目号在注释 |
| S2-06 | 7 vs 8 个来源 | **已修复** | `03:161` "Seven databases were searched on 25 September 2026"；OpenAlex 脚注 a |
| S2-07 | 摘要 "15 reports not finalised" | **已修复**（状态框漏改） | `01:55-57` 正确；`main.tex:37-38` 状态框仍把 6 份写成 "reviewed but not settled"（本轮 S2） |
| S2-08 | 摘要准入标准与 A-012 | **已修复** | `01:57-58` |
| S2-09 | 摘要未提 H4 | **已修复** | 摘要 A `01:67-68`；摘要 B 以 "cannot separate collaboration from a larger inference budget" 概括，可接受 |
| S2-10 | 摘要 B 不提 AI 评审 | **已修复** | `01:95-96` |
| S2-11 | apparent/decides/modest/"not shown to outperform strong single-agent approaches" | **已修复**（方向反转） | 四处措辞全部删除；但新的 "bound/upper bound/lower bound" 过强（本轮 S1） |
| S2-12 | S5 与 S6 并列 "fail" | **已修复**（表格残留） | `06:393-396`、`05:136-138` 已解释；表 9 S5 行仍印 "no"（本轮 S2） |
| S2-13 | 梯度与 H1/H2 在讨论中消失 | **部分修复** | `07:199-202` 已交代（放在 "For future reviews" 下，位置可议）；**EG 33% 局限仍未入讨论** |
| S2-14 | 与两篇基准研究"方向一致"自相矛盾 | **已修复** | `07:62-78` 重写，经原文核对准确（§2.1）；引用重复问题见本轮 S1 |
| S2-15 | GRADE 表缺维度细节；"five judgements" | **已修复** | 表 11 三列齐；`06:448` "Four of the five dimensions … 5 points in all"；封底说明 ✓ |
| S2-16 | RoB 缺 28 项分布与维度表 | **已修复** | `06:156-165` + 表 6；表 5 RoB 列 |
| S2-17 | 表 6 R 列只有 4 项 | **已修复** | 表 5 注说明 US$/tok |
| S2-18 | 内部文件路径当引用 | **已修复** | 正文 0 处；ST 编号残留在表 5/图 2（本轮 S2） |
| S2-19 | 引文追溯未执行未交代 | **已修复** | `03:213-215`、`07:164-165` |
| S2-20 | 临床动机缺失；"For practice" 名不副实 | **已修复** | `02:23-26`；`07:179` "For evaluation and procurement" |
| S2-21 | 方法 ~6,000 词；声明重复 | **部分修复** | 方法 ~5,600 词（目标 3,000）；声明 ~950 词仍重复 D-016/模型更换/抽查 |
| S2-22 | 披露项重复 | **未修复** | D-016 5→6，抽查 4→4，报告实践 3→3，模型更换 5→4，两臂 3→2（§4.4） |
| S2-23 | 发表状态比较的因果措辞 | **已修复** | `06:438-441` "is consistent with" |
| S2-24 | 图 1 占位 | **已修复** | TikZ 流程图落地，数字全部核平（§5） |

**汇总**：S1 6 条中 5 条已修复、1 条修复有误；S2 24 条中 17 条已修复、4 条部分修复、1 条未修复、（S2-01 修复时引入新错误）。另有本轮新引入的问题：参考文献重复/勘误条目、"independent" 措辞、状态框口径。

### 9.3 第 1 轮 S3（16 条，简表）

已修复 9 条：S3-02（引言首句句号、"frozen v3" 小写）、S3-03（硬编码节号）、S3-04（"(journal requirement)"、R01364 → `\cite{st022}`）、S3-05（k<5 不给 CI、难度面板删）、S3-06（表 9 加 Shift/Robust 列）、S3-07（表 4 排除码并入正文；表 1/2 仍在主文）、S3-08（摘要条目 9、Cochrane）、S3-10（"For practice" 改名、活综述段压缩）、S3-12（bbl 已重编译，作者显示正常）、S3-14（表 4 注）、S3-15（时态）。部分修复 2 条：S3-02（"60 and 60 records"、"(136 and 136 respectively)" 仍在）、S3-06（表 7 S6 的 ≥MID 仍 "–"）。未修复 5 条：S3-01（标题，作者选择）、S3-09（长句）、S3-11（48/51 与 12 sentinels 未区分）、S3-13（声明重复）、S3-16（2.5 "Limits of AI review" 重复 4.3）。

---

## 10. 发现清单（按严重度）

### S1 必须改（6 条）

| ID | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|
| R2-S1-01 | `01:75`、`01:100`；`06:234-241`；`07:34-42`；`07:211` | 把主分析/S6 写成协作增益的"上界/下界"、"lies between +2.00 and +4.70"、"differ only in the comparator rule"——过度声明（逻辑、集合、数据、区间四方面，§1.3） | 集合：`numbers_extra.tex:155,157,304,306`（28/195 vs 26/180）；数据：`figures/per_study_data.csv`（8 项相等、ST041 5.4→18.45、ST008 3.9→4.3）；核对表 ST041 101/152 行 "最强" < 匹配基线；逻辑：`06:359-363`、`07:44-47`（H4 未检验）与 `07:106`（"Neither estimate is the effect of collaboration as such"）；与 `round2_statistics.md` S1-1/S1-2 一致 | 按 §1.3 英文改写：改为"对照规则敏感度"框架，删 "bound/upper bound/lower bound/lies between"，如实写集合差异与 8 项相等 |
| R2-S1-02 | `01:63`；`06:217`；`07:25-26`；`07:208`；`06:209-210`；`05:83`；表 9 `06:419` | "robust to 6 of the 8 computable pre-specified sensitivity analyses"——S4 是空操作（过滤器 `.startswith("Y")` 对 TRUE/FALSE 取值命中 0 行），主分析准入条件 (v) 同样未执行；"6 of 8" 把空洞通过算作稳健 | `analysis/lib/selection.py:177,197-201`；`extraction/v2/reconciled/ST*.csv` `rag_used` 取值 FALSE 2441/TRUE 504/false 149/NA 133/true 36/unclear 22（只读统计）；`dataset.py:62-63` 有 `truthy()`；表 9 S4 行 k=28、n=195、位移 +0.00；与 `round2_statistics.md` S1-4 一致 | 修代码重跑（S4 与条件 (v)）；改写为点名陈述（§3.1 英文）；条件 (v) 如实描述 |
| R2-S1-03 | `05:122`；`06:389`；表 9 注 `06:403`；`07:208` | "Nine sensitivity analyses were pre-specified"——冻结方案只有 S1–S6；S7 由 A-007（方案冻结后）、S8/S9 由 AM-09/AM-12（看到结果后）新增 | `design/plan.md:386-391`；`protocol/amendments.csv:8,13,16`（AM-09 理由栏引用实测结果）；与 `round2_statistics.md` S1-6 一致 | "Six sensitivity analyses were pre-specified in the frozen protocol (S1–S6); S7 was added by amendment A-007 before extraction, and S8 and S9 by amendments AM-09 and AM-12 after provisional results had been seen. All nine are reported." |
| R2-S1-04 | `06:226-232`；图 2 及其注 `figures/per_study_fig.tex:35-44`；`01:64-66` | S6 的"最准确单代理"字段在 ST041（152 行同一值 62.1，101 行低于匹配基线）、ST008（33/72）、ST022（29/52）为提取错误；ST041 的 S6 中位 +18.45 高于主分析 +5.40，图 2 可见，与"S6 偏向基线"叙事矛盾；稿件只报"丢了 2 项研究"，未报字段问题 | 只读核对 `extraction/v2/reconciled/ST041.csv`、`ST008.csv`、`ST022.csv`（§1.3 第 3 点）；`figures/per_study_tikz.tex:59-61`（ST041 菱形在右）；与 `round2_statistics.md` S1-5 一致（其复算：剔除两项 S6 中位 1.49，CI −1.5 至 3.85） | 回原文按 backbone × benchmark 重新提取三项研究的最强单代理准确率，重跑 S6 更新宏；在此之前 S6 段加披露句（§3.1(c)），图 2 注注明 ST041 |
| R2-S1-05 | `refs.bib`（`tang2311`、`wang2511`、`yun2604`、`zhu2505`、`tang2503`）vs `refs_included.bib`（`st041`、`st056`、`st002`、`st063`、`st065`）；PDF p.38–41 [3]/[30]、[8]/[33]、[9]/[24]、[10]/[37]、[11]/[38] | 5 篇纳入研究在参考文献表各出现两次；`tang2503`（引言、讨论引用 4 次）是 Patterns **勘误**记录（10.1016/j.patter.2026.101658，卷 7 期 9，101658），表 5 引用的 `st065` 是原文（10.1016/j.patter.2026.101610，卷 7 期 10，101610）；`zhu2505` 作者表（"Wang, Zixiang"）与 Crossref（"Wang, Wang"）及 `st063` 不一致 | Crossref（DOI-only 请求）：101658 的 `update-to` 指向 101610、type "erratum"，创建于 2026-08-25；101610 创建于 2026-07-08、`updated-by` 101658；10.52202/085713-4851 作者表 9 人含 "Wang, Wang"；`refs_included_meta.json` ST063/ST065 | 引言与讨论改引 `st063`、`st065`（及 `st041`、`st056`、`st002`），删除 `refs.bib` 中五个重复键；参考文献表应为 45 条 |
| R2-S1-06 | `05:104-105`；`06:210-211`；表 5 注 `06:136-137` | "identical comparisons reported more than once were collapsed to one" / "after collapsing duplicates"——与代码不符：折叠的是同一 MAS 臂下 2–6 个**不同**合格基线的平局组，取其 ΔAcc 中位数；`04:156-157` 的描述才是对的 | `analysis/lib/estimators.py:25-38`（`collapse_ties`：按 (study, tie_group_id) 分组取 `st.median`）；与 `round2_statistics.md` S1-3 一致 | `05:104-105`："with each tie set—several equally eligible baselines for the same multi-agent arm under the outcome-independent hierarchy—contributing one value equal to the median of its members' ΔAcc"；`06:210-211` 与表 5 注同步改；建议报告平局组内 ΔAcc 极差 |

### S2 应改（13 条）

| ID | 位置（文件:行） | 问题 | 证据 | 建议修改 |
|---|---|---|---|---|
| R2-S2-01 | `03:76`、`03:237`、`03:239`、`05:98`、`06:43`、`06:95`、`06:122`、`06:164`、`06:190`、`08:38`、`main.tex:77-80` | "Supplementary File S1/S2"、"Supplementary Table S3–S6" 与敏感性分析 S1–S9 撞名（最刺眼：`06:190` "Supplementary Table S6" 紧邻 "sensitivity analysis S6"） | PDF p.11、16、21、22、25、36 | 补充材料改编号（Supplementary Appendix 1–7 / Supplementary Table S1–S4 重编），或敏感性分析改 SA1–SA9；全文替换 |
| R2-S2-02 | `tables/tab_primary_studies.tex`（Study 列）；`figures/per_study_tikz.tex`（行标签）；图 2 注 `figures/per_study_fig.tex:36-37` | 内部研究编号 ST001…ST130 印在主文表 5 与图 2，"ST" 从未定义 | PDF p.23、p.24 | 表 5 Study 列改为文献序号或删去；图 2 标签 "Wang 2025 [35]" |
| R2-S2-03 | `06:432-435` vs 表 11 `06:484` | 同一指标（命名基准但未使用的比例）两处数字不同：正文 81/431 = 18.8%，表 11 "Observed at grading" 52/298 = 17.4%；GRADE 用的是 2026-10-02 的旧测量 | `numbers_extra.tex:42-44,115-117`（宏注 "as entered in the rationale; measured 2026-10-02"）；README 记 52/298 为写死回退值；PDF p.29–30 同页 | 用当前测量重跑 GRADE（降级不变）或在表 11 注明 "graded on 2 October 2026 with the then-measured value (52 of 298); the current measurement is 81 of 431 (18.8%)" |
| R2-S2-04 | `06:126-128`；`07`（无） | 33% 的主分析行 split/sampling 未报告、EG 无法完全定义——引言贡献 (3) 承诺的 EG 分层因此被削弱，讨论未提 | `numbers_extra.tex:227-228`；`grep` 07 无 "split" | 讨论 4.2 加："A third of the primary comparisons could not be assigned a fully specified evaluation group because the split or sampling scheme was not reported, so the stratification promised in the protocol is partly descriptive." |
| R2-S2-05 | `03:28-30`；`08:25-29`；`refs.bib:280-289` | "PROSPERO was not used because it registers reviews of health interventions and outcomes"——先行综述 Zhu et al.（同题）已在 PROSPERO 前瞻性注册，且稿件自己的参考文献 [13] 印出了注册号 | 原文 `DOI_10_21203_rs_3_rs_10668337_v1.txt:365` "prospectively registered with PROSPERO (CRD420261370231)"；PDF p.39 [13] | 改为如实的理由，如："PROSPERO accepts registrations of reviews of this kind (the prior review of Zhu et al. is registered there); we chose OSF Registries because the data, code and amendment log are deposited on the same platform, and the registration is retrospective." |
| R2-S2-06 | `01:31`、`01:92`；`02:28-31` | 综述的前提"reported gains usually rest on weak single-agent baselines"在结果里没有检验，尽管 baseline type（14 值词表）已提取（`04:171-172`）；结果只报了匹配程度，没报基线类型分布 | `06` 全文无 baseline type 分布 | 在 3.2 或 3.5.2 加一行 195 个比较的基线类型分布（zero-shot / few-shot / CoT / self-consistency / 其他），否则把前提改写为待检验的动机（"are often claimed against …; whether that is so is one of the questions this review can answer from its extraction"） |
| R2-S2-07 | 方法全部；`08` | 方法 ~5,600 词仍为目标的 1.9 倍；D-016 ×6、抽查 ×4、报告实践 ×3、A-012 ×17；声明重复方法（第 1 轮 S2-21/S2-22/S3-13/S3-16 未处理） | §4.3–4.4 | PRESS 两轮细节、G0/G1 门禁、文本转换时间线、行粒度裁决细节、校准 κ（结果里删）进补充材料；D-016/模型更换/抽查各留 Methods + 4.3；声明只留标识符并指向 Methods |
| R2-S2-08 | `main.tex:36-39`（PDF p.2 状态框） | "110 main-arm and 6 supplementary-arm reports reviewed but not settled; 6 supplementary-arm reports with full text in hand not yet dual-reviewed"——把 6 份补检臂"有全文未评审"写成"已评审未定稿"，与摘要、图 1 矛盾 | `numbers_extra.tex:29`（BacklogPendingDecisions = "not yet dual-reviewed"）；PDF p.2 vs p.2 摘要、p.20 图 1 | 改为 "(110 main-arm reports reviewed but not settled; 6 supplementary-arm reports with full text in hand not yet dual-reviewed)" |
| R2-S2-09 | `01:41` | 摘要 A "Two independent AI reviewer instances" 与 `04:78`、`07:130`、`08:97` "not independent raters/reviewers/judges" 直接冲突 | PDF p.1 vs p.12、p.33、p.37 | "Two AI reviewer instances working blind to each other screened records in duplicate …"；同时把 `01:43` "the author's authorisation" 统一为 "the investigator's" |
| R2-S2-10 | 表 9 `06:420`；表 7 `06:255` | 表 9 S5 行 "Robust: no" 与正文"保留判据对其无信息、只有位移可解释"矛盾；表 7 S6 行 "≥MID" 仍 "–"（可算） | PDF p.26、p.29 | S5 标 "n/a$^{d}$" 并脚注；S6 的 ≥MID 比例以宏给出或注明原因 |
| R2-S2-11 | `figures/per_study_fig.tex:43-44`；`figures/per_study_tikz.tex:124-127` | 图 2 顶部刻度 4.7 / 2.0 是比较级中位数，点是研究级中位数（其中位 4.88 / 2.49），读者会发现刻度不在点的中位处 | `numbers_extra.tex:156,163,305,310` | 刻度改标研究级中位数，或两种都标并在注中说明 |
| R2-S2-12 | `tables/tab_primary_studies.tex`（生成） | 表 5 缺 S6 列与对照类型列：图 2 有 S6，表 5 没有；对照类型是全文主题变量 | PDF p.23 | 加 "S6 ΔAcc" 与 "Baseline type(s)" 两列；按主分析 ΔAcc 排序与图 2 对应 |
| R2-S2-13 | 主文 2 图 + 11 表 | 展示项 13 个，偏多；npj 系列上限需核对（未核对） | §5 | 表 1+2 进补充；表 7 并入表 9；表 10 并入表 11；表 8 进补充；图 1 改竖版 |

### S3 建议（14 条）

| ID | 位置 | 问题 | 建议修改 |
|---|---|---|---|
| R2-S3-01 | `01:72`；`06:213` | "accuracy advantage" / "gained accuracy" 在 Very Low 证据下偏陈述 | "accuracy gain" / "showed a median accuracy gain" |
| R2-S3-02 | `02:34-35` | MedAgentBoard 从句 "where that configuration used self-consistency sampling" 对 PubMedQA 自由问答不成立（最佳单代理是 zero-shot DeepSeek-V3） | "…the best single-LLM configuration run on the same backbone—on MedQA multiple-choice, chain-of-thought with self-consistency sampling" |
| R2-S3-03 | `02:36-37`；`07:117-118` | MedicalAgentsBench "several points"（原文 o3-mini 上 +5–7 pp）；"reproduce large fractions of public benchmark items verbatim"（原文是题目文本的 >95% 字符级相似，不是题目比例） | "five to seven points"；"reproduce the text of public benchmark items at over 95% character-level similarity (MMLU and MMLU-Pro, some open-weight models)" |
| R2-S3-04 | `04:161-176`（177 词）；`05:122-138`（111 词）；`03:127-137`（87 词）；`06:205-210`（82 词）；`02:58-70`（167 词） | 超长句 | codebook 改表；S1–S9 改交叉引用表 9；六条"不算 MAS"改 itemize；准入条件改列表；四点贡献改 itemize |
| R2-S3-05 | `04:41`、`04:88-89` | "60 and 60 records"、"(136 and 136 respectively)" 别扭 | "60 records each"、"136 reports each"；并说明 7,299 行含两臂与证据地图 |
| R2-S3-06 | `03:228-233` | "48/51 → 51/51" 的参考集与 "12 sentinel papers" 未区分（第 1 轮 S3-11 未改） | 加半句：前者是 PRESS 用的留出集，后者是冻结门禁的哨兵集 |
| R2-S3-07 | `04:77-81` | 2.5 "Limits of AI review" 整段与 4.3 重复（第 1 轮 S3-16 未改） | 压成一句指向 4.3 |
| R2-S3-08 | `07:199-202` | "For future reviews" 写的是本综述待办的未算分析，位置误导 | 改名 "Analyses still open in this review"，移入 4.3 "Work still open"；对未来综述的建议保留一句 |
| R2-S3-09 | `03:59`、`05:65`、`07:107` | 文字交叉引用 "(Principal findings)"、"(Synthesis methods)"、"(Data items)" 未用 `\ref` | 改 `Section~\ref{...}` |
| R2-S3-10 | `02:43`；`02:16`；`03:34,38`；`03:99` | "$k$" 在引言是抽样次数、在表中是研究数；MAS 缩写定义后只用一次；单人团队自称 "the team"；"main analysis" 与 "primary analysis" 混用（各 1 处） | 引言改 "an equal number of samples"；删 MAS 缩写；改 "the investigator"；统一 primary analysis |
| R2-S3-11 | `04:172` vs `05:125` | "strict" 在 2.7 先用、2.10 才定义 | 把 "strict = core-three plus prompt and decoding parity and equal budget" 前移到 2.7 |
| R2-S3-12 | `02:20`、`02:46-49` | "The rhetorical structure of this literature is uniform" 过强且无引用（CITATION-TODO 仍在 `02:26`）；"One prior systematic review" 依赖未定稿的筛选，应加 "identified so far" | "commonly follows a pattern"；"One prior systematic review … has been identified so far" |
| R2-S3-13 | `01:59-60`、`01:102`；`02:59-61` | 摘要 A "reported jointly" 与引言 "reported jointly with an inference-cost ratio" 承诺多于兑现；摘要 B 缺 "(LLM calls in 4)" 与一句面向临床读者的话 | 引言改 "reported alongside an inference-cost ratio where available"；摘要 B 补 "（LLM calls in 4）" 与 "…matter to anyone who appraises vendor claims of clinical capability" |
| R2-S3-14 | `06:201`；`06:64-75` vs `04:39-51`；`06:260-266` | 结果里重复定义 MID；两套 κ 值在方法与结果各出现一次；"Dependence on the extractor" 段打断 3.5.1 节奏 | 删 `06:201` 定义；结果只留一句 "Agreement is reported in Methods (Selection process)"；两臂段移到 3.7 或 4.3 |

---

## 11. 核心段落改写（英文，供直接替换；与 §1.3、§3.1 合并使用）

### 11.1 摘要 A — Results（`01:52-69`）

> **Results.** Settled full-text decisions included \FlowIncludedReports\ reports (\FlowIncludedStudies\ studies) in the main arm; \FlowPendingDecisions\ main-arm reports had been reviewed but not settled, \BacklogPendingDecisions\ reports of the supplementary arm had full text but were not yet reviewed, and the \BacklogIncludedReports\ reports included in that arm had not been extracted. Amendment A-012, which restricts inclusion to peer-reviewed publications, was not yet applied to these counts. \MainK\ peer-reviewed studies contributed \MainN\ matched comparisons. Against the protocol-matched baseline the median $\Delta$Acc was \MainMedian\ percentage points (95\% confidence interval, CI, \MainCIlo\ to \MainCIhi), and \MainPctAtMID\% of comparisons reached the minimal important difference of \MID\ percentage points; the median of study-level medians moved by less than the MID under the pre-specified analyses that excluded studies at high risk of bias for baseline comparability or selective reporting (S1, S3). When the comparator was the most accurate single agent reported in the same study (sensitivity analysis S6, \SensSixK\ studies), the median was \SensSixMedian\ percentage points (95\% CI \SensSixCIlo\ to \SensSixCIhi), an interval that includes zero. A cost ratio was available for \StudR\ studies, expressed in LLM calls for \StudRCalls. The pre-specified comparison with self-consistency sampling at an equal call budget (H4) has not been tested. Certainty of evidence for $\Delta$Acc was \GradeLevel.

### 11.2 摘要 A — Methods 首句与 Conclusions（`01:41`、`01:71-79`）

> …Two AI reviewer instances working blind to each other screened records in duplicate under written instructions, with disagreements settled under written adjudication rules applied by an AI execution agent on the investigator's authorisation. …

> **Conclusions.** On text-based medical examination questions, the accuracy gain of LLM multi-agent systems over single-agent baselines depends on how the comparator is chosen: a median gain of \MainMedian\ percentage points against a protocol-matched baseline, and \SensSixMedian\ percentage points, compatible with no advantage, against the most accurate single agent in the same study. The two estimates show how far the reported gain depends on the comparator rule alone; they do not locate the gain attributable to collaboration, which the evidence can neither separate from a larger inference budget nor establish against the most accurate single agent. Because the outcome is examination accuracy, the findings do not establish clinical benefit. Studies should report a strongest-single-agent baseline, an equal-budget self-consistency control and per-question inference cost.

### 11.3 摘要 B（约 190 词，`01:90-103`）

> Large language model (LLM) multi-agent systems are widely proposed for medical question answering, but the comparators against which their gains are claimed are seldom the strongest single-agent alternative, and inference cost is rarely reported. In this systematic review of text-based medical examination questions we compared the accuracy of LLM multi-agent systems with that of single-agent baselines in the same studies and examined how the gain depends on the comparator. Eleven databases were searched from 2022 to December 2026 and records were screened in duplicate by two AI reviewer instances working blind to each other. \MainK\ peer-reviewed studies contributed \MainN\ matched comparisons. Against a protocol-matched baseline the median accuracy gain was \MainMedian\ percentage points (95\% CI \MainCIlo\ to \MainCIhi); against the most accurate single agent reported in the same study it was \SensSixMedian\ percentage points (95\% CI \SensSixCIlo\ to \SensSixCIhi), compatible with no advantage. Changing only the comparator rule moved the median by \SensSixShiftAbs\ points, more than the pre-specified minimally important difference. The evidence, rated \GradeLevel, cannot separate collaboration from a larger inference budget, and a cost ratio was available for only \StudR\ studies (LLM calls in \StudRCalls). The gain is not established against the strongest single agent and does not demonstrate clinical benefit; anyone appraising a claim of multi-agent advantage should ask for that comparator and for the per-question call count.

### 11.4 结果 3.5.1（`06:223-241`）

> **Against the most accurate single agent reported in the same study, a gain is not resolved.** Sensitivity analysis S6 replaces the protocol-matched baseline with the most accurate single-agent configuration each study reports, the rule that the protocol forbids for the primary estimate because it selects the comparator on accuracy. The median gain then was \SensSixMedian\ pp (95\% CI \SensSixCIlo\ to \SensSixCIhi; \SensSixK\ studies, \SensSixN\ comparisons; \SensSixDropStudies\ studies with \SensSixDropN\ comparisons were dropped because the study reports no most accurate single agent). This interval includes zero, and it also includes gains above the MID; its point estimate equals the MID. The median of study-level medians moved by \SensSixShiftAbs\ pp, from \MainStudyMedian\ to \SensSixStudyMedian\ pp, more than the MID, so the primary estimate fails the pre-specified robustness rule. In two of the \SensSixK\ studies the recorded accuracy of the most accurate single agent is a single value repeated across benchmarks and backbones and lies below the matched baseline in most comparisons; their S6 medians therefore exceed the primary medians, and the field is being re-extracted. [宏待重算后替换；若重提取先于投稿则删此句]
>
> **What the two analyses show.** [§1.3 的整段]

### 11.5 讨论 4.1 第二段（`07:34-42`）

> [§1.3 的整段，把 "in 8 of the 26 studies…" 之后加 "（Figure~\ref{fig:perstudy}）"]

### 11.6 结论（`07:206-214`）

> On text-based medical examination questions, LLM multi-agent systems showed a median accuracy gain of \MainMedian\ percentage points over protocol-matched single-agent baselines (95\% CI \MainCIlo\ to \MainCIhi); the median of study-level medians moved by less than the MID under the pre-specified analyses that excluded studies at high risk of bias for baseline comparability or selective reporting. When each system was compared with the most accurate single agent reported in the same study, the median gain was \SensSixMedian\ points (95\% CI \SensSixCIlo\ to \SensSixCIhi), compatible with no advantage, and the shift exceeded the MID. The two analyses quantify how sensitive the reported gain is to the comparator rule; the available evidence, rated \GradeLevel, neither locates the gain attributable to collaboration nor separates collaboration between agents from a larger inference budget. Establishing either requires studies that report strong and budget-matched comparators together with inference cost.

### 11.7 "弱基线"前提（`01:31-32`、`01:92-93`、`02:28-31`）

> 摘要： "…are widely proposed to improve performance on medical examination questions, yet the comparators against which those gains are claimed are seldom the strongest single-agent alternative, and inference cost is seldom accounted for."
>
> 引言： "First, the comparator may be weak or mismatched: … Whether this is so across the literature is one of the questions this review answers from its extraction (Section~\ref{sec:results-synthesis})."——并在 3.5.2 加基线类型分布（S2-06）。

### 11.8 图 2 注补充（`figures/per_study_fig.tex` 末尾）

> In two studies the recorded accuracy of the most accurate single agent was a single value repeated across benchmarks and lies below the matched baseline in most comparisons; their S6 points are shown for completeness and are being re-extracted.

### 11.9 PROSPERO（`03:28-30`、`08:25-29`）

> PROSPERO accepts registrations of reviews of this kind (the prior review of Zhu et al. is registered there); OSF Registries was chosen because the data, code and amendment log will be deposited on the same platform. The registration is retrospective.

---

## 12. 已核对且无误的要点

- **核心数字跨节一致**（宏驱动）：主分析 k=28、n=195、+4.70 [+3.00, +6.30]、研究级 +4.88、74% 达 MID（145/195）、30 个负比较、4/28 研究级中位为负；S6 k=26、n=180、+2.00 [−1.00, +4.50]、研究级 +2.49、位移 −2.39；两臂 +6.15 / +3.90；MID 2.0；GRADE Very Low；StudR 10 = 调用 4 + token 2 + 美元 4；RCallsMedian 4.00；RowsRDerived 19；摘要、结果、讨论、结论、表 5–11、图 1–2 全部一致。
- **流程数字自洽**：主臂 7996 + 658 = 8654；−3631 = 5023；−1708 = 3315；−2544 = 771；−113 = 658；412 + 136 = 548；548 + 110 = 658。补检臂 11540 − 8700 = 2840；2840 − 42 = 2798；−1015 = 1783；−1476 = 307；−131 = 176；155 + 15 = 170；170 + 6 = 176。表 4 边界 67+19+6+2+4+1+4 = 103；28 + 103 + 3 = 134。基准 127 + 35 + 33 = 195。表 5 n 列加和 195；High 17 / Some 11 / Low 0 = 28。表 6 各域列加和 28。
- **GRADE 阈值实现与表 11 一致**：偏倚风险 60%（>50%，≤75% → −1）；不一致性 IQR 7.81 > 3 MID=6.0 → −1（负研究 14% < 25%）；间接性固定 −1（证据地图 12% < 25%）；不精确性 0（区间不含零、宽 3.3 < 8.0、k=28）；发表偏倚 −2（差距 ≥10%、差 4.55 ≥ MID）；共 5，Moderate 封底至 Very Low。
- **对三篇参照文献的概括与原文一致**（§2.1）：MedAgentBoard（不同骨干上 CoT-SC 89.90 vs 多代理 85.25/84.65；"not consistently surpass"）；MedicalAgentsBench（"complementary"、o3-mini 上 +5–7 pp、Pareto 分析、污染分析）；Zhu et al.（30 比较/8 研究、OR 2.22 [1.31, 3.74]、I² 97.1%、成本依架构、仅 MedQA、无 GRADE、无对照规则、PROSPERO 注册）。
- **参考文献书目**：28 条纳入研究条目与 Crossref 一致（抽查 ST001、ST002、ST005、ST022、ST041、ST057、ST063、ST065、ST079、ST115、ST129）；问题只在重复与勘误（S1-05）。
- **编译层面**：`??` 0 处；`main.log` 无 undefined reference/citation、Overfull 0（Underfull 63，排版阶段处理）；PDF 中无泄漏的 TODO/注释文字；参考文献已重编译（第 1 轮 S3-12 已除）。
- **宏后空格**：全部宏以 `\xspace` 结尾；PDF 中未再出现 "8654records" 类错误。
- **D-016 措辞**：摘要 A、Methods 2.1、2.5、2.6、Discussion 4.3、Declarations、AI 声明共 6 处，措辞一致且合规（研究者为仲裁人与担保人、未逐条裁定、未决待研究者、抽查已抽出未判定）。
- **"尚未分析"的陈述**：H1–H4、对照梯度、δ_base、Pareto/ICAR、RRB/CEI、按结局 R 的 GRADE、D5 患病率、机制对比全部如实写为未算/未检验，无结论性措辞；全文无 "monotonic/prove/significant" 类过度声明（"significantly" 仅在转述 Zhu et al. 处）。
- **bootstrap 种子**：`05:107` "fixed in the analysis code but was not pre-registered" 正确——种子 20260923 在 `protocol_v1.0.md`、`plan.md`、`grade_framework_v1.md` 中均无（代码注释 "registered in the protocol" 是代码侧的错，不是稿件的错）。
- **第 1 轮 S1 六条中五条**（S1-01、02、03、04、05）修复正确；第 1 轮 S2 中 17 条修复正确（§9）。
- **S5 的结构性问题**（第 1 轮 S2-12）：正文与 Methods 已如实说明"保留判据对其无信息"。
- **作者指南**：README 已明示未核对；本报告未臆造具体限制。

## 13. 未能核实的事项

- npj Digital Medicine 现行作者指南（摘要字数与小标题、正文上限、展示项上限、参考文献上限、AI 声明格式、回顾性注册政策）——未查。
- ST041、ST008、ST022 原文中按 backbone × benchmark 的最强单代理准确率——我只核实了提取表里"最强 < 匹配基线"这一内部矛盾（§1.3），没有回原文读出正确值；正确的 S6 重算值也未做（§11.4 的 "1.5 pp" 引自统计审稿人的复算，须以重跑结果替换）。
- 被丢的 ST057、ST063 在 S6 中"按主分析基线保留后中位数不变"——统计审稿人的复算，我未重跑。
- 主分析中"26 个使用检索/工具的原始行、10 个基线无同等访问"——统计审稿人的计数；我只核实了过滤器命中 0 行与全表取值分布。
- 回溯引用追溯（184 + 87 篇）此后是否已执行；OSF 注册此后是否已提交；第 1–16 批评审模型名——项目内仍无记录（稿件已如实写）。
- 引言首句 "LLMs have progressed from scores well below those of human examinees to scores that approach or exceed passing thresholds" 的文献支撑（CITATION-TODO 仍在 `02:26`，针对的是下一句）。
- `figures/per_study_tikz.tex` 的颜色/形状双通道是否符合该刊无障碍要求——图注已自足，未查期刊要求。

---

*临时文件：/tmp/r2review 已在报告写完后删除。*
