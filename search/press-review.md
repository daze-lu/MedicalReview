# PRESS 2015 检索式同行评议报告（v2 检索式）

| 项 | 内容 |
|---|---|
| 评议对象 | `search/strategies/` 下 `pubmed_v2.txt`、`europepmc_v2.txt`、`openalex_v2.txt`、`s2_v2.txt`、`arxiv_v2.txt`、`ieee_v2.txt`，以及分面定义 `search/formal/build_strategies.py`（FACETS）。另附简评评议开始后新增的 `acm_v2.txt`、`cnki_v2.txt`（§4，只做了文本审阅） |
| 依据 | PRESS 2015 Guideline Statement 的六个要素（McGowan J, et al. *J Clin Epidemiol* 2016;75:40–46） |
| 研究问题与纳排 | `protocol/protocol_v1.0.md` §7–§10；`design/plan.md` §1、§2、§5 |
| 评议人 | 一个独立的 AI 代理，未参与检索式起草（声明见 §10；属方案偏离，A-005 / D-007） |
| 日期 | 2026-09-25。只读实测在本机时间 03:23–03:42 之间进行（时区与 `protocol/failures.md` 相同） |
| **总体结论** | **需要修订（REVISIONS REQUIRED）**。共 4 个阻断项（§7），修正前不应定版 |

---

## 0. 结论摘要

**阻断项（修正前不应定版）**

1. **OpenAlex 中有 4 个截词词干完全失效。** `build_strategies.py` 在生成 OpenAlex 检索式时去掉了 `*`，留下 `deliberat`、`collaborat`、`cooperat`、`orchestrat` 这样的非词。OpenAlex 不能用它们匹配真实词形：`collaborat` 只命中 133 条，`collaboration` 命中 1,396,279 条。改为显式词形后，v2 从 3,690 条增至 4,817 条（**+1,127，+30.5%**）。新增的记录里有 sentinel SN02（MDAgents）的 NeurIPS 正式版，也有一篇试点已提取研究的 IEEE ICHI 版（*Collaboration among Multiple LLMs for Medical QA*）。
2. **分面 B（LLM）造成结构性漏检。** 一部分 MAS 研究在题名和摘要里只写 "agentic system"、"multi-agent framework"、"AI agents"，没有任何 LLM 词。在 45 篇非 sentinel 的试点参考文献中，有 3 篇被四个 API 来源同时漏检，**全部**因为分面 B。其中 arXiv 2608.19029 在 MedQA 和 MedMCQA 上评测了多代理系统。修正办法是增加一条补充检索行 `A_core AND C_core`（不含分面 B），与主检索式取并集。这只增加检索行，不删除分面，符合 plan §5.4。实测增量：OpenAlex +630，S2 +327，Europe PMC +28，PubMed +24。
3. **arXiv 检索式没有实现"题名/摘要"逻辑。** 现在是"三行都限摘要"和"三行都限题名"两次检索取并集。某分面只出现在题名、其余分面只出现在摘要的记录，两次都不会命中。离线模拟显示，符合三分面的 arXiv 记录中有 **5.3%（36/683）**会漏检。另外，arXiv 的结果没有导出，没有记入 `search-log.csv`，也没有做 sentinel 检验。新增的 `acm_v2.txt` 有同样的问题。
4. **IEEE Xplore 检索式未经验证。** "119 个词被接受"只能说明检索式没有被拒绝，不能说明每个词和 8 个通配符都起了作用。年份范围 `2022_2026` 会排除标注为 2027 年的记录。结果同样没有导出和记日志。

**必须修改，但不阻断定版**

- **Semantic Scholar**：`year=2022-` 会静默排除年份为空的记录。去掉 year 参数时共 2,637 条，加上后为 2,542 条；无过滤结果首页的 1,000 条中，12 条年份为空，其中多数是近期文献。
- **过程记录**：v2 召回表中 SN04/OpenAlex 的漏检说明是人工改判的。按现行 `sentinel_check.py` 的判定规则，这一条应判为 `MISS(strategy)`，门禁②应为 FAIL。我核实了改判的实质理由成立（OpenAlex 里该记录的"摘要"确实是代码仓库说明），但这次人工改判应写入 `failures.md`。

**关于 C 分面（任务 4）**

不建议改用宽泛写法 `(medical OR clinical …) AND (benchmark* OR accuracy …)`。修正 A 分面之后，宽泛写法在 OpenAlex 会独有增加 **10,444 条（+217%）**，在 PubMed 增加 1,365 条（+131%）。我从这 10,444 条中随机抽了 100 条，**合格 0 篇**（单侧 95% 上限 2.95%）。在我能找到的漏检里，C 分面造成的那类（通用 MAS 论文，摘要不提医学基准）宽泛写法同样抓不到。建议保留短语级 C 分面，再做三件事：增加少量定向短语（§5 R8）；增加上面的补充检索行；另做一次"基准数据集引文检索"（§5 R7）。

**已核实、无需修改**：PubMed 检索式无 warning 或 error，MeSH 均被识别；PubMed 的 [dp] 日期限制没有漏记录；Europe PMC 的 TITLE_ABS、截词和连字符处理正常；S2 前缀截词有效；OpenAlex 的布尔运算和日期字段正常；不加引号的 `GPT-4` 在 OpenAlex、Europe PMC、S2 中都没有副作用。

---

## 1. 评议方法

### 1.1 读过的材料
- **方案与设计**：`protocol/protocol_v1.0.md`、`design/plan.md` §1–§2、§5、`protocol/amendments.csv`、`protocol/decision-log.md`、`protocol/failures.md`、`protocol/execution-log.md`。
- **检索式与生成、执行代码**：`search/formal/build_strategies.py`、`common.py`、`runners.py`、`sentinel_check.py`，以及 `search/strategies/*_v1.txt`、`*_v2.txt`。
- **sentinel 与召回**：`search/sentinel.md`、`sentinel.json`、`sentinel-recall_v1.csv`、`sentinel-recall_v2.csv`、`search-log.csv`。
- **原始结果**：`search/raw/<db>/*.json`。PubMed 用的是 03:16 的重跑文件，它修正了 DOI 解析错误，见 execution-log E-011。
- **试点材料**：`extraction/data.csv`、`documents.md`、`screening/records.json`、`screening/candidates.json`、`search/scholar_gap_resolved.json`。

### 1.2 离线分析（不联网）
- **相对召回，参考集 1**：试点提取表 `extraction/data.csv` 中的 30 篇来源论文，其中 18 篇不是 sentinel。
- **相对召回，参考集 2**：`documents.md` 里同时带多代理类标签（#multi-agent、#debate、#ensemble、#role-play）和医学基准标签（#medqa、#medmcqa、#pubmedqa、#mmlu、#usmle 等）的 51 篇文献，其中 45 篇不是 sentinel。
- **判定方法**：在 v2 四个 API 来源的原始结果里，按 arXiv 号、DOI、PMID 或规范化题名判断是否检出。对漏检文献，用 FACETS 生成的正则逐个分面判断缺了哪个分面。
- **arXiv 字段拆分模拟**：取 S2 和 OpenAlex 原始结果中带 arXiv 号的记录，分别判断三分面是否能在"只看摘要"或"只看题名"时全部满足。

### 1.3 只读 API 实测
- **请求量**：NCBI E-utilities 35 次（其中 14 次 esummary 用于取题名）、OpenAlex 33 次、Semantic Scholar bulk search 13 次、Europe PMC 8 次，共 89 次成功请求。另有 3 次请求被服务端拒绝：PubMed GET 过长（414）、OpenAlex 的 group_by 与 select 冲突（400）、S2 嵌套并集查询（400）。S2 遇到 429 时的自动退避重试没有计入。
- **请求规范**：User-Agent 固定为 `MedicalReview-SR/1.0`，请求中没有任何个人信息。同一 API 的请求间隔 ≥1.1 秒，S2 ≥1.5 秒。没有向项目写入任何文件，Python 运行时关闭了 .pyc 写入。
- **超出预算**：请求总数超过了任务说明中"几十次"的建议上限，这里如实说明。
- **测试方式**：主要用"边际命中"测试，即 `(新增词 AND 其余分面) NOT (原分面)`；S2 不支持这种嵌套否定，改用两次计数相减。OpenAlex 用 `sample=100&seed=20260925` 抽取随机样本。
- **结果**：每次查询的标签和计数见附录 B。

### 1.4 局限
- **实测范围**：arXiv、IEEE、ACM、CNKI 都是网页界面，我没有实测，只做了文本审阅和离线模拟。
- **"可能合格"的判断**：由我一个 AI 评审根据题名和摘要快速作出，不是正式筛选。
- **参考集的独立性**：两个参考集都来自试点检索，而试点检索用的概念词与 v2 相近，所以相对召回可能偏高。
- **计数时点**：所有计数都是 2026-09-25 当天的结果，之后会变化。

---

## 2. 主要发现与证据

### 2.1 OpenAlex：截词词干失效（阻断）

- **原因**：`build_strategies.openalex()` 对单词直接 `text.rstrip("*")`。策略文件里写着 "OpenAlex stems words; wildcards unsupported (trailing * removed)"，但词干化只会把查询词和索引词都还原成词干，不会把人工截断的非词补全成真实词。
- **机制实测**（title_and_abstract.search）：

| 查询词 | 命中 |
|---|---|
| `collaborat` | 133 |
| `collaboration` | 1,396,279 |
| `collaborative` | 1,308,383 |
| `deliberat` | 119 |
| `deliberation` | 87,019 |

  `collaboration` 与 `collaborative` 的计数不同，说明 OpenAlex 用的是轻度词干化，不会把派生词归并到一起，所以必须逐一列出词形。
- **影响实测**：把 A 分面中的 8 个截词项改为显式词形（附录 A1）后，v2 从 3,690 条增至 4,817 条。用 `NOT` 单独取出的新增部分正好是 1,127 条，与差值一致，同时也验证了 OpenAlex 的 `NOT` 运算正确。
- **新增记录举例**（前 40 条中）：
  - `10.52202/079017-2522`：MDAgents 的 NeurIPS 版。OpenAlex 中该记录没有摘要，A 分面只能靠题名里的 "Collaboration" 命中。
  - `10.1109/ichi64645.2025.00052`：*Collaboration among Multiple Large Language Models for Medical Question Answering*（IEEE ICHI 2025），即试点已提取研究 2505.16648。
- **与漏检的对应**：在参考集 2 中，只被 OpenAlex 漏掉的文献里有 2506.01257，它的 A 分面只有 "collaborative" 一词，与这一机制一致。

### 2.2 分面 B（LLM）的结构性漏检（阻断）

**证据 1：相对召回**（v2 四个 API 来源取并集）

| 参考集 | 全部 | 非 sentinel |
|---|---|---|
| 参考集 1：试点已提取，30 篇 | 28/30（93.3%，95% CI 78.7–98.2） | 16/18（88.9%，67.2–96.9） |
| 参考集 2：多代理且医学基准，51 篇 | 48/51（94.1%，84.1–98.0） | **42/45（93.3%，82.1–97.7）** |

逐篇的漏检原因（前三篇来自参考集 2，后两篇来自参考集 1）：

| 文献 | 缺失分面 | 说明 |
|---|---|---|
| arXiv 2608.19029 *Adaptive Memory and Reflection Multi-Agent System for Medical Question Answering* | **B** | 多代理，在 MedQA、MedMCQA 上与多个基线比较。摘要只写 "agentic system"、"multi-agent framework"，没有 LLM 词 |
| arXiv 2609.02191 *Examining the Vulnerability of Multi-Agent Medical Systems …* | **B** | 使用 MedQA，摘要写的是 "AI agent conversations" |
| arXiv 2604.15456 / PMID 42389244 *DeepER-Med* | **B** | 只写 "AI agents"、"agentic AI system"。是否合格存疑 |
| 2604.08927 *Aegle*（ACL 2026，ClinicalBench） | **B** | 不是选择题基准，很可能不合格 |
| 2506.19835 *MAM*（Findings ACL 2025） | **C** | 以多模态为主，很可能属于 EX1 |

**证据 2：补充检索行找到了四个来源都漏掉的研究。** OpenAlex 中 `A_core AND C_core NOT (修正后主检索式)` 共 630 条。按相关度排序的前 100 条里，下列记录不在 v2 的任何来源中：
  - 2608.19029（同上）；
  - 2609.02191（同上）；
  - arXiv 2604.06180 *MedRoute: RL-Based Dynamic Specialist Routing in Multi-Agent Medical Diagnosis*；
  - `10.13140/rg.2.2.13612.01921` *MedCouncil: Multi-Agent Clinical Reasoning*；
  - `10.1097/01.ccm.0001100248.33441.cf` *ONE AGENT IS GOOD, IS FIVE BETTER? Multi-agent versus single agent comparison for medical reasoning*（Crit Care Med 2025 会议摘要，直接比较多代理与单代理）；
  - `10.52202/085713-3880` *Belief-Calibrated Multi-Agent Consensus Seeking*（NeurIPS 2025，通用框架，涉及 MMLU）。

  另有 LAMP-MedQA（ACL SRW 2026）、*Multi-Agent Medical Debate System for Clinical Reasoning*（IEEE IAICT 2026）、*Human-Governed Multi-Agent Clinical Reasoning Framework*（IEEE CHASE 2026）、MAKI-R（IEEE ICACTE 2025）。这四篇各只被一个来源检出。其中后三篇在 OpenAlex 中没有摘要，LAMP-MedQA 的摘要也只有 223 个字符。补充检索行能让它们在更多来源中被检出。参考集 2 的 3 篇 B 分面漏检也全部被补充检索行找回：2608.19029 和 2609.02191 在 OpenAlex 的新增结果里，PMID 42389244 在 PubMed 的新增结果里。

**证据 3：直接把代理词加入分面 B 噪声过大。** 在 OpenAlex 中，把 agentic、"AI agent*"、"multi-agent" 等加入分面 B 的新增部分为 **6,304 条**，其中大量是 "multi-agent chemotherapy" 这类多药联合化疗文献和泛临床决策文献。所以采用"代理核心词 × 考试核心词"的窄补充行，而不是给 B 直接加词。

**修正办法**：定义 A_core 与 C_core（附录 A2），检索式改为 **(A AND B AND C) OR (A_core AND C_core)**，再加日期限制。
- A_core：`multi-agent*`、`multiagent*`、`"multi agent*"`、`agentic`、`"AI agent*"`、`"LLM agent*"`、`"LLM-based agent*"`、`"agent framework*"`。
- C_core：v2 的 C 分面去掉 8 个泛临床短语（`medical knowledge`、`medical task*`、`diagnostic accuracy`、`clinical diagnosis`、`medical decision*`、`medical decision-making`、`clinical decision*`、`clinical decision-making`）和 MeSH 后剩下的部分。

| 来源 | 补充行新增（NOT 主检索式） |
|---|---|
| OpenAlex | 630（以修正后的 A 为基准） |
| Semantic Scholar | 327（952 − 625） |
| Europe PMC | 28 |
| PubMed | 24 |
| arXiv、IEEE、ACM、CNKI | 未测 |

- **是否合方案**：补充行只增加并集，主检索式的三个分面都保留，所以没有违反 plan §5.4"不得删分面"。但这是结构性改动，应作为 v3 迭代记录理由。
- **S2 实施注意**：把主检索式和补充行写成一个嵌套并集查询时，API 返回 HTTP 400。补充行必须单独检索，再在本地合并。

### 2.3 arXiv：字段拆分不等于题名/摘要检索（阻断，涉及 arXiv 与 ACM 两个文件）

- **问题**：两次检索分别限摘要和限题名，得到的是"三分面都在摘要"或"三分面都在题名"的记录，而方案要求的是每个分面在题名或摘要中出现即可。
- **离线模拟**：
  - S2 中带 arXiv 号、按题名加摘要满足三分面的记录共 683 条，其中 **36 条（5.3%）**两次拆分检索都不会命中。这 36 条里，17 条是 A 分面只出现在题名，11 条是 C 分面只出现在题名，7 条是 B 分面只出现在题名，1 条是 B 和 C 都只出现在题名。
  - OpenAlex 的同类模拟是 25/487（5.1%）。
  - 会漏的例子：*Within the MDT Room: Situated in Multidisciplinary Team-Grounded Agent Debate for Clinical Diagnosis*（2603.28393）、*MAPLE: Elevating Medical Reasoning from Statistical Consensus to Process-Led Alignment*（2603.08987）。
  - 9 篇带 arXiv 号的 sentinel 都能被"摘要行"单独检出，所以这个缺陷在 sentinel 检验里看不出来。
- **修正**：
  - 方案 1（首选）：每个分面分别取 title 或 abstract 字段，共 8 种组合，取并集。原有的两次对应其中 2 种，另外 6 种的命中数很小。
  - 方案 2：用 all 字段，但所有截词都展开成显式词形。failures.md 记录的 502 超时是在带通配符时出现的，不带通配符需要实测是否仍会超时。
  - 补充行（A_core × C_core）同样需要按 4 种字段组合执行。
- **过程**：导出 785 + 31 条的原始结果，记入 `search-log.csv`，并把 arXiv 纳入 sentinel 检验。9/12 篇 sentinel 有 arXiv 版本。

### 2.4 IEEE Xplore：未验证的长检索式和年份上限（阻断，涉及 IEEE 文件）

- **术语与通配符是否全部生效**：IEEE Xplore 对单次检索的检索词数和通配符数有使用限制，具体数值因界面版本而异，我没能核实当前的上限。"119 个词被接受"不能证明全部生效，需要做拆分验证（附录 A6）：
  - 把 C 分面拆成两半，分别与 A、B 相交检索；
  - 两次结果按文献号取并集，应与完整检索结果完全一致；
  - 再对 `collaborat*` 与其显式词形做对照，确认通配符有效。
- **年份范围**：`ranges=2022_2026_Year` 会排除标注为 2027 年的记录。这类记录确实存在：同一检索式在 OpenAlex 中就有 3 条标注为 2027 年。应改为 `2022_2027`，或不设上限。
- **字段说明**：All Metadata 比"题名/摘要"宽，包含 IEEE Terms、INSPEC 受控词、刊名和机构等。这个选择可以接受，但要在 PRISMA-S 第 8 条和第 9 条中写明。
- **过程**：478 条结果需要导出、记日志，并做 sentinel 检验。

### 2.5 Semantic Scholar：year 参数（必改）

- **实测**：同一 v2 检索式不加 year 参数为 2,637 条，加 `year=2022-` 为 2,542 条。无过滤结果首页的 1,000 条中，有 12 条 year 为空，约 1.2%，按比例估计全集约 30 条。
- **这些记录是什么**：年份为空的记录多数是新近记录（少数是期刊名一类的无效条目），例如 *Merging 'Personas' in Multi-Agent Systems of Language Models*、*Triplet-Structured Knowledge Integration for Interactive Medical Question Answering*、*Verbal RL For Multi-Agent Systems*。
- **修正**：去掉 year 参数，在本地保留 `year is None or year >= 2022` 的记录，年份为空的交给筛选阶段判定。

### 2.6 C 分面：v2 短语级扩展与宽泛写法比较（任务 4）

| 证据 | 结果 |
|---|---|
| 规模（以修正后的 A 为基准） | 宽泛写法 A∧B∧C_broad 在 OpenAlex 共 13,641 条，其中不含 v2 C 的独有部分 **10,444 条**。执行记录里的 8,350 条很可能是用同一个生成器、在截词失效的 A 上算出来的，这一点是推测。PubMed 独有部分 1,365 条 |
| 随机样本 | 从 10,444 条中随机抽 100 条（seed 20260925），**可能合格 0 条**，单侧 95% 上限 2.95%，约 308 条。内容主要是软件工程或金融类的代理研究、患者教育、数据集条目，以及 EHR 和分诊应用 |
| 相对召回 | 参考集中没有一篇选择题合格研究是因为 C 分面措辞而漏检的。唯一的 C 分面漏检是 MAM，属多模态诊断，很可能是 EX1 |
| 独立检验：基准数据集引文 | 在 OpenAlex 中，引用 MedQA、PubMedQA、HEAD-QA、MedMCQA、CMExam、MedBullets、MedExQA、CMB、MedXpertQA 数据集论文、且含 A 词的 2022 年以后文献共 196 篇。其中 103 篇被修正后的主检索式检出，79 篇缺 C 分面，4 篇缺 B 分面 |
| 79 篇缺 C 分面的记录 | 人工读题名和摘要后，约 3 篇可能合格：*Learning to break: Knowledge-enhanced reasoning in multi-agent debate system*（Neurocomputing 2024，摘要只写"six datasets"）、RoMa（IEEE CSCWD 2026，无摘要）、Chimera-3X（IEEE BIBM 2025，写的是 "biomedical question answering"）。宽泛写法只能抓到 Chimera-3X，而短语 "biomedical question answering" 也能抓到它。另外两篇的摘要根本不提医学，C 分面怎么写都抓不到，只能靠引文检索 |

**推荐**：
- **保留** v2 的短语级 C 分面，**不采用**宽泛写法。它会让 OpenAlex 的检索量增加约两倍（+217%），而样本中的收益为零；它也补不上已经发现的那类漏洞，即摘要不提医学基准的通用 MAS 论文。
- **增加**三项：定向短语（R8）、A_core × C_core 补充行（R2）、基准数据集引文检索（R7）。后两项不依赖 C 分面的措辞，正好补上宽泛写法补不上的漏洞。
- 执行记录说准备"形式检索后抽样估计宽泛写法独有记录的漏检率"。建议把这一步提前到定版前：用本评议的 n = 100 样本，或者由 R-A 和 R-B 按固定种子再筛 ≥300 条（0 条合格时单侧 95% 上限约 1%）。结果写进 PRISMA-S。如果抽样中发现合格研究，再只在 PubMed 和 Europe PMC 这两个绝对增量小的来源启用宽泛写法。

### 2.7 各库日期限制核查（任务 5）

| 库 | 现行限制 | 核查 | 结论 |
|---|---|---|---|
| PubMed | `("2022/01/01"[dp] : "3000"[dp])` | [dp] 同时包含电子出版日期和印刷出版日期。实测"入库日期 [edat] ≥ 2022 但 [dp] < 2022"的记录为 0 条。上限 3000 会纳入提前标注未来日期的记录 | 无需修改 |
| Europe PMC | `FIRST_PDATE:[2022-01-01 TO 3000-12-31]` | FIRST_PDATE 是最早出版日期，预印本即上线日期，与 IN4"首次公开日期"一致 | 无需修改 |
| OpenAlex | `from_publication_date:2022-01-01` | publication_date 取最早日期，预印本与正式版合并的作品按最早日期计。不加日期过滤时，早于 2022 年的记录共 141 条。我抽看了 2017–2021 年的 50 条，都是无关旧文献，没有发现把 LLM 时代文献标错年份的情况。3 条 2027 年记录被正常纳入。先有预印本、后出期刊版的文献按最早日期计，仍在 2022 年之后，不会被排除 | 无需修改 |
| Semantic Scholar | `year=2022-` | 会排除 year 为空的记录，约 30 条，见 §2.5 | **需修改** |
| arXiv | submitted_date_first，2022-01-01 至检索日 | 按首版提交日期，与 IN4 一致 | 无需修改，但要记录实际截止日 |
| IEEE | `ranges=2022_2026_Year` | 会排除 2027 年记录 | **需修改**：`2022_2027` 或不设上限 |
| ACM（新增） | 2022-01 至 2026-12 | 同 IEEE | **需修改** |

### 2.8 已核实、无需修改的语法点

| 库 | 核查内容 | 结果 |
|---|---|---|
| PubMed | v2 检索式的 esearch 输出 | warninglist 和 errorlist 均为空；querytranslation 中所有短语截词都保留为 `"…*"[Title/Abstract]`；MeSH 均被识别为 [MeSH Terms] |
| PubMed | 连字符 | `"multi-agent"[tiab]` 与 `"multi agent"[tiab]` 都是 3,871 条，两者等价 |
| PubMed | MeSH 独有贡献 | B 分面的 `"Large Language Models"[Mesh]` 独有贡献为 0。C 分面 4 个 MeSH 合计独有 96 条，抽看 10 条都是医学教育类文献，属低产出，不属错误 |
| Europe PMC | 连字符 | `"multi-agent"` 与 `"multi agent"` 都是 5,071 条，两种写法冗余但无害 |
| Europe PMC | 截词 | `collaborat*` 313,123 条，`collaboration` 160,407 条，截词有效 |
| Semantic Scholar | 前缀截词 | `collaborat* + MedQA` 与显式词形组都是 24 条，`debate*` 与显式词形组都是 5 条，截词有效 |
| OpenAlex、Europe PMC、S2 | 不加引号的 `GPT-4`、`GPT-4o`、`GPT-5` | 与单独 `GPT` 计数相同：OpenAlex 72,653，Europe PMC 12,999，S2 70。这些词完全冗余，但没有被解析成否定 |

### 2.9 关于 sentinel 检验过程

- **SN04/OpenAlex 的人工改判**：`sentinel-recall_v2.csv` 中写的是 "MISS(source abstract is not the article abstract: repository README text)"。
  - 现行 `sentinel_check.py` 只会输出 `MISS(no abstract in source)` 或 `MISS(strategy)`。SN04 的 NeurIPS 记录在 OpenAlex 中有"摘要"字段，所以脚本会判为 `MISS(strategy)`，门禁②显示 FAIL。
  - 我实测了该记录（`10.52202/085713-4851`），它的"摘要"是 "Open-sourced all logs and dataset…"，确实是代码仓库说明，所以改判的实质理由成立。
  - 按 Article 5 的要求，应把这次人工改判写入 `failures.md`，或者在脚本中加入可复现的判定规则。
- **sentinel.json 缺正式版 DOI**：SN01、SN04、SN05、SN07 没有登记正式版 DOI。`matches()` 只要任一版本命中就算检出，因此看不出正式版被漏检：v2 OpenAlex 就漏掉了 SN02 的 NeurIPS 版，但检出了它的 arXiv 版。建议补齐正式版 DOI，并按版本分别报告召回（对应 IN6/IN7 的"已发表优先"）。
- **标识符不一致**：SN09 在 `sentinel.json` 里登记了 PMID 42583150，但 `sentinel.md` 只列了 arXiv 2604.17148。v2 召回表把 SN09 判为"PubMed 已收录"，依据就是这个 PMID。建议核实这条 PMID 对应的是哪个版本，并让两份文件保持一致。

---

## 3. 各库 PRESS 2015 评议表

评级说明：**No revision** 为无需修订；**Revision suggested** 为建议修订；**Revision required** 为需修订。附录 A 的语法都是按 v2 的生成规则写出的，可以直接放进 `build_strategies.py`。

### 3.1 PubMed（`pubmed_v2.txt`，命中 1,040）

| PRESS 要素 | 评级 | 理由与修正 |
|---|---|---|
| 1 研究问题的转换 | **Revision required** | 分面 B 造成结构性漏检（§2.2）。增加补充行 `#5 = A_core AND C_core`（附录 A2），最终检索式为 `(#4 OR #5) AND 日期`。实测 +24，其中包括 DeepER-Med（PMID 42389244）、*How to benchmark medical AI agents*、*Multi-Agent Approach for Sepsis Management* |
| 2 布尔与邻近算符 | No revision | 布尔结构正确。可选：PubMed 支持 `"…"[tiab:~N]` 邻近检索，可用于 "multiple … LLMs" 一类表述，但它不能与截词同时使用，不作要求 |
| 3 主题词（MeSH） | Revision suggested | 现有 MeSH 都有效，B 分面 MeSH 独有贡献 0，C 分面独有贡献 96 条且多为医学教育噪声，保留即可。可选：用 `"Licensure"[Mesh]`（展开后包括护理、药学、牙科执照）替代 `"Licensure, Medical"[Mesh]`，增加 `"Specialty Boards"[Mesh]`，这两项未测；可选增加 `"Generative Artificial Intelligence"[Mesh]`，它与其他 B 分面候选词合测时新增 71 条，基本都是噪声 |
| 4 自由词 | Revision suggested | 截词修正：`debate*`→`debat*`（原写法漏 debating），`critique*`→`critiqu*`（漏 critiquing），`ensemble*`→`ensembl*`（漏 ensembling）。A 分面增词见 R9，与截词修正合计 +33。B 分面增 `"generative artificial intelligence"[tiab]`，与 `"artificial intelligence agent*"[tiab]` 合测 +22。C 分面增 R8 词组，+23 |
| 5 拼写、语法、行号 | Revision suggested | 无错误或警告。`"multi agent*"`、`"role play*"`、`"multiple choice question*"` 各重复出现一次，是连字符改空格造成的，应去重。按 PRISMA-S 第 8 条给出 #1–#6 的逐行检索式和逐行命中数；现在的文件没有组合行 |
| 6 限制与过滤 | No revision | [dp] 合适，没有语言或文献类型限制，符合 plan §5.3 |
| **总体** | **REVISIONS REQUIRED** | 原因是要素 1 |

### 3.2 Europe PMC（`europepmc_v2.txt`，命中 1,018）

| PRESS 要素 | 评级 | 理由与修正 |
|---|---|---|
| 1 研究问题的转换 | **Revision required** | 增加补充行（附录 A2），实测 +28 |
| 2 布尔与邻近算符 | No revision | 各分面分别限定 TITLE_ABS，再用 AND 组合，写法正确 |
| 3 主题词 | No revision | MEDLINE 记录的主题词检索由 PubMed 承担。Europe PMC 的命中数比 PubMed 少，主要因为缺少 PubMed 中那 96 条仅靠 MeSH 命中的记录，属正常 |
| 4 自由词 | Revision suggested | 增词同 PubMed（R8–R10）。截词已实测有效 |
| 5 拼写、语法、行号 | No revision | 连字符与空格两种写法冗余但无害；不加引号的 GPT-4 没有副作用 |
| 6 限制与过滤 | No revision | FIRST_PDATE 合适。另需注意：Europe PMC 只收录 7,866 条 arXiv 预印本，不能替代 arXiv，PRISMA-S 第 1 条和第 2 条应写明 |
| **总体** | **REVISIONS REQUIRED** | |

### 3.3 OpenAlex（`openalex_v2.txt`，命中 3,690）

| PRESS 要素 | 评级 | 理由与修正 |
|---|---|---|
| 1 研究问题的转换 | **Revision required** | 增加补充行，实测 +630，找回的研究见 §2.2 |
| 2 布尔与邻近算符 | No revision | AND、OR、NOT 行为已验证 |
| 3 主题词 | 不适用 | 没有使用 OpenAlex 的 topics 或 concepts，这是正确的，它们不够稳定 |
| 4 自由词 | **Revision required** | 截词词干失效（§2.1）。A 分面全部截词项改为显式词形（附录 A1），实测 +1,127。另建议 A 分面增词（+18）、C 分面增词（+362） |
| 5 拼写、语法、行号 | **Revision required** | 根源在生成器：`build_strategies.openalex()` 应改用显式词形表，词形缺失时直接报错（附录 A4）。策略文件里 "OpenAlex stems words … trailing * removed" 的说明应删除或改正 |
| 6 限制与过滤 | No revision | 日期字段合适（§2.7）。需注意：10.2% 的记录（377/3,690）没有摘要，只能按题名匹配，补充行对这类记录尤其重要 |
| **总体** | **REVISIONS REQUIRED**（阻断） | |

### 3.4 Semantic Scholar（`s2_v2.txt`，命中 2,542）

| PRESS 要素 | 评级 | 理由与修正 |
|---|---|---|
| 1 研究问题的转换 | **Revision required** | 补充行作为独立查询执行，在本地合并。实测 +327 |
| 2 布尔与邻近算符 | No revision | `+` 表示 AND，竖线（`\|`）表示 OR，括号使用正确。嵌套并集查询会返回 HTTP 400，所以补充行要分开执行 |
| 3 主题词 | 不适用 | |
| 4 自由词 | Revision suggested | 前缀截词有效，而且 S2 做词干化，所以 `debate*` 已经覆盖 debating。增词见 R8–R10；这里实测的是比 R8 更宽的一组 C 分面词，+386 |
| 5 拼写、语法、行号 | No revision | 不加引号的 GPT-4 没有副作用 |
| 6 限制与过滤 | **Revision required** | year 参数会排除年份为空的记录（§2.5）。去掉该参数，改为本地过滤 |
| **总体** | **REVISIONS REQUIRED** | |

### 3.5 arXiv（`arxiv_v2.txt`，摘要 785 条 + 题名 31 条）

| PRESS 要素 | 评级 | 理由与修正 |
|---|---|---|
| 1 研究问题的转换 | **Revision required** | 补充行按 4 种字段组合执行 |
| 2 布尔与字段逻辑 | **Revision required** | 摘要检索与题名检索取并集，不等于题名/摘要检索，模拟漏检 5.3%。改为 8 种字段组合取并集，或用 all 字段加显式词形（§2.3） |
| 3 主题词 | 不适用 | 没有用学科分类做限制，这是正确的 |
| 4 自由词 | Revision suggested | 增词同上。需在 arXiv 上实测通配符是否作用在词干化索引上，测试方法见附录 A6 |
| 5 拼写、语法、行号 | **Revision required** | 在文件里写明完整的检索 URL 参数（每行的字段、日期类型、分类、是否含 cross-list、排序）。导出原始结果，记入 `search-log.csv`，做 sentinel 检验 |
| 6 限制与过滤 | No revision | submitted_date_first 合适，但要记录实际截止日 |
| **总体** | **REVISIONS REQUIRED**（阻断） | |

### 3.6 IEEE Xplore（`ieee_v2.txt`，命中 478）

| PRESS 要素 | 评级 | 理由与修正 |
|---|---|---|
| 1 研究问题的转换 | **Revision required** | 增加补充行（附录 A2） |
| 2 布尔与邻近算符 | No revision | 结构正确 |
| 3 主题词 | No revision | All Metadata 包含 IEEE Terms 和 INSPEC 受控词，短语 "multi-agent" 能命中受控词 "Multi-agent systems" |
| 4 自由词 | Revision suggested | 增词同上。通配符行为需验证 |
| 5 拼写、语法、行号 | **Revision required** | 用拆分验证确认 119 个词和 8 个通配符全部生效（附录 A6）。导出结果并记日志，做 sentinel 检验 |
| 6 限制与过滤 | **Revision required** | 年份上限改为 2027 或不设。在 PRISMA-S 中写明 All Metadata 比题名/摘要宽 |
| **总体** | **REVISIONS REQUIRED**（阻断） | |

---

## 4. 评议开始后新增的 ACM DL 与 CNKI 检索式（仅文本审阅，未实测）

**`acm_v2.txt`（03:34 新增）**
- 与 arXiv 一样采用摘要和题名两次拆分检索，有同样的字段逻辑缺陷，需要修订。ACM 的检索语法允许在同一查询里组合字段，可以直接写成：
  `(Title:(A) OR Abstract:(A)) AND (Title:(B) OR Abstract:(B)) AND (Title:(C) OR Abstract:(C))`
  需实测确认。
- 年份上限 2026-12 应改为 2027-12 或不设。
- 需要加补充行，导出结果并记日志。
- `expand=all`（ACM Guide）的覆盖范围更宽，这个选择合适。

**`cnki_v2.txt`（03:19 新增，已执行 144 条）**
- **TKA 字段**（题名、关键词、摘要）的选择合适。
- **A 分面建议补充的中文词**：`'多Agent'`、`'多agent'`、`'协同'`（中文计算机文献的常用词）、`'投票'`、`'多模型'`、`'会诊'`、`'多学科'`、`'自洽'`、`'自一致'`。
- **B 分面建议补充的词**：`'大型语言模型'`、`'文心一言'`、`'ERNIE'`、`'GLM'`、`'ChatGLM'`、`'智谱'`、`'讯飞星火'`、`'百川'`、`'Baichuan'`、`'LLaMA'`、`'Kimi'`、`'豆包'`。
- **C 分面建议补充的词**：`'题库'`、`'单选题'`、`'试题'`、`'执业药师'`、`'护士执业'`、`'规培'`、`'住院医师规范化培训'`、`'考研'`、`'西医综合'`、`'中医执业'`、`'医学评测'`、`'基准测试'`、`'MMLU'`、`'PubMedQA'`、`'CMMLU'`、`'MedBench'`。
- **噪声词**：`'集成'` 和 `'CMB'` 噪声较大（在 CNKI 上的实际影响有限，可以保留）。
- **跨语言检索**：关掉"跨语言检索"会降低灵敏度，但提高可复现性，这个取舍可以接受，需在 PRISMA-S 中写明。
- **所用站点**：用的是 CNKI 海外版（oversea.cnki.net），它与 kns.cnki.net 的收录范围可能不同，要写明。
- **补充行**：同样建议增加，即 `('多智能体'+'多代理'+'多Agent'+'智能体') * C_core 的中文词`。
- **匹配方式**：建议在检索式文件里写明 `=` 与 `%` 的匹配语义，并把 `%` 作为模糊匹配的对照测试一次。

**评级**：两个文件均为 **REVISIONS REQUIRED**，ACM 因字段逻辑问题，CNKI 因补充行。这两个来源都需要在修订后再做一次 PRESS 核查。

---

## 5. 汇总修改清单（按优先级）

增量是在单库中实测的"新增部分"，也就是 `NOT 原检索式` 的结果。不同改动之间有重叠，没有扣除，所以只能作上限参考。

| # | 优先级 | 修改（语法见附录 A） | 适用库 | 理由 | 实测影响 |
|---|---|---|---|---|---|
| R1 | **阻断** | OpenAlex：所有截词项改为显式词形；生成器改用显式词形表 | OpenAlex | 截词词干不能匹配真实词形（§2.1） | 3,690 → 4,817（**+1,127**）。新增中含 SN02 的 NeurIPS 版和试点已提取研究的 IEEE ICHI 版 |
| R2 | **阻断** | 增加补充行 `A_core AND C_core`，与主检索式取并集 | 全部来源，包括 ACM 和 CNKI | 分面 B 的结构性漏检（§2.2） | OpenAlex +630，S2 +327，Europe PMC +28，PubMed +24。参考集 2 由 48/51 升至 51/51 |
| R3 | **阻断** | arXiv 改为 8 种字段组合取并集，或 all 字段加显式词形；导出、记日志、做 sentinel 检验；ACM 同样处理 | arXiv、ACM | 字段逻辑错误（§2.3） | 模拟漏检 5.3%（36/683） |
| R4 | **阻断** | IEEE：拆分验证；年份改为 2022–2027；导出、记日志、做 sentinel 检验 | IEEE | 检索式是否全部生效未验证（§2.4） | 未测 |
| R5 | 必改 | S2：去掉 year 参数，本地过滤并保留年份为空的记录 | S2 | 静默排除（§2.5） | 2,637 vs 2,542，其中年份为空约 30 条 |
| R6 | 必改 | 升级为 v3 并重新生成；重跑 sentinel 检验与相对召回（参考集 2 的 45 篇非 sentinel 文献可作固定验证集）；登记 amendments.csv；把 SN04 的人工改判和本评议发现的缺陷写入 failures.md；补齐 sentinel 正式版 DOI | 全部 | 可复现性，Article 5 | — |
| R7 | 建议（高） | 基准数据集引文补充检索：引用 MedQA、MedMCQA、PubMedQA、HEAD-QA、CMExam、CMB、MedBullets、MedExQA、MedXpertQA 的文献与 A 分面（修正后）取交，限 2022 年以后。OpenAlex 用 `cites:` 过滤（附录 A5）；S2 的 citations 接口对 arXiv 的引文链接更全，建议并用，在本地用 A 分面正则过滤 | OpenAlex、S2（补充检索，PRISMA-S 第 5 条） | 能抓到摘要不提医学基准的通用 MAS 研究（§2.6） | OpenAlex 共 196 条，其中 103 条已被主检索式检出，净增约 93 条 |
| R8 | 建议 | C 分面增词：`"biomedical question answering"`、`"biomedical QA"`、`"multiple-choice"`、`"multiple choice"`（不带 question）、`"exam question*"`、`"examination question*"`、`"board-style"`、`MCQA`、`CMExam`、`"HEAD-QA"`、`HeadQA`、`MedExQA`、`MedXpertQA`、`MMedBench`、`"Chinese medical benchmark"`、`"JAMA Clinical Challenge"`。PubMed 只加其中已被收录的词，其余会报 phrasesnotfound。不要加单独的 `CMB`，在 OpenAlex 中它会引入大量"宇宙微波背景"文献 | 全部 | Chimera-3X 等例子（§2.6） | OpenAlex +362，PubMed +23，S2 +386（所测词组较宽） |
| R9 | 建议 | A 分面增词：`"AI agent*"`、`"multi-LLM"`、`"mixture of agents"`、`"mixture-of-agents"`、`"LLM ensemble*"`、`"collective intelligence"`、`"wisdom of crowd*"`、`"wisdom of the crowd"`、`"society of mind"`、`"multi-persona"`。截词修正：`debat*`、`critiqu*`、`ensembl*`。**不建议**加 `"multidisciplinary team"`、`MDT`、`voting`、`"peer review"`、`"multiple LLMs"`：它们主要带来"LLM 与人类 MDT 一致性"研究或单模型比较研究（PubMed 新增 81 条、OpenAlex 新增 137 条，几乎都是噪声），而真正的 MDT 式 MAS 研究都会写 multi-agent | 全部 | 同义词完整性 | OpenAlex +18，PubMed +33 |
| R10 | 建议 | B 分面增 `"generative artificial intelligence"`（生成式 AI 的全称写法）。模型名（Bard、Gemma、Mixtral、HuatuoGPT、BioMistral、MedPaLM、ChatGLM、Baichuan、InternLM）作为可选项 | 全部 | 拼写变体 | PubMed +22；加上模型名和 MeSH 为 +71，主要是噪声 |
| R11 | 建议 | PubMed：去掉重复词，给出逐行命中数；MeSH 的可选调整 | PubMed | PRISMA-S 第 8 条 | 0 |
| R12 | **不建议** | 宽泛 C 写法 | — | 随机 100 条中 0 篇合格（§2.6） | OpenAlex +10,444，PubMed +1,365 |

**预计规模（上限，未扣重叠）**：只做 R1、R2、R5 时，OpenAlex 约 5,450 条，S2 约 2,900 条，PubMed 约 1,060 条，Europe PMC 约 1,050 条。再加上 R7–R10，OpenAlex 约 5,900 条，S2 约 3,280 条，PubMed 约 1,140 条。

---

## 6. 建议的定版流程（v3）

1. **修改生成器**：修改 `build_strategies.py`（附录 A4），把 VERSION 升到 3 后重新生成全部文件。v2 文件保留不改。
2. **重新执行四个 API 来源**：跑 dev 检索，写入 `search/raw/`，并记日志。S2 的补充行要单独执行。
3. **重新执行网页来源**：按 R3、R4 执行 arXiv、IEEE、ACM，导出原始结果，写入 `search/raw/`，并记日志。
4. **sentinel 检验**：`sentinel_check.py 3` 的检验范围扩展到 arXiv、IEEE、ACM；判定规则写进脚本，不再人工改表。
5. **相对召回**：对参考集 2（45 篇非 sentinel 试点文献）报告逐库召回和并集召回，作为 PRISMA-S 的补充验证。这一步不是门禁。
6. **宽泛 C 写法的抽样**：用本评议 §2.6 的样本，或按固定种子扩大到 ≥300 条，把结果写进报告。
7. **登记**：在 amendments.csv 登记 v3（分面没有删除，只增加检索行和同义词，`seen_any_result_data = Y`）；在 failures.md 登记本评议发现的缺陷和 SN04 的人工改判。
8. **复核**：由本评议人或另一个独立代理对 v3 做一次"修订回应核查"（PRESS 的第二轮），只核对 R1–R6 是否落实。

---

## 7. 阻断项声明

以下 4 项在修正之前，**不应冻结检索式**：

| # | 阻断项 | 理由 | 解除条件 |
|---|---|---|---|
| B1 | OpenAlex 截词失效（R1） | 这是语法错误，不是取舍。v2 在 OpenAlex 中有 4 个 A 分面词不起作用，损失 1,127 条记录（+30.5%），其中有 sentinel 的正式发表版和一篇试点已提取研究 | v3 的 OpenAlex 计数重现约 4,817 条的量级；生成器对截词做了自检 |
| B2 | 分面 B 的结构性漏检（R2） | 在独立于 sentinel 的参考集中，已证实有合格或可能合格的研究在全部来源中都检不出（2608.19029、2609.02191，以及 §2.2 的其他例子）。修正代价很低（每库增加 24 到 630 条） | 补充行在全部来源执行，参考集 2 召回达到 51/51 |
| B3 | arXiv 字段逻辑（R3，ACM 同样） | 文件没有实现方案规定的题名/摘要逻辑，模拟漏检 5.3%。S2 和 OpenAlex 能在并集中补回大部分，但冻结一个已知逻辑错误的检索式不符合 PRISMA-S 的可复现要求 | 8 种字段组合（或等效方案）执行完毕，结果导出、记日志、完成 sentinel 检验 |
| B4 | IEEE 未验证（R4） | IEEE 的会议论文（ICHI、BIBM、CHASE 等）是本领域的重要部分，这些记录在 OpenAlex 中常常没有摘要，所以要依赖 IEEE 自身的检索。检索式是否全部生效目前未知 | 拆分验证通过，年份上限修正，结果导出、记日志 |

**不阻断**：R5–R12。R5 和 R6 应在正式检索之前完成。

---

## 8. 附录 A：修正语法

### A1 OpenAlex 的 A 分面（替换 v2 的 A 分面，已实测得 4,817 条）

```
("multi-agent" OR "multi-agents" OR multiagent OR multiagents OR "multi agent" OR "multi agents" OR agentic OR "LLM agent" OR "LLM agents" OR "LLM-based agent" OR "LLM-based agents" OR "agent framework" OR "agent frameworks" OR debate OR debates OR debated OR debating OR deliberation OR deliberations OR deliberative OR deliberate OR deliberated OR deliberating OR collaboration OR collaborations OR collaborative OR collaboratively OR collaborate OR collaborated OR collaborates OR collaborating OR collaborator OR collaborators OR cooperation OR cooperative OR cooperatively OR cooperate OR cooperated OR cooperating OR "role-play" OR "role-playing" OR "role play" OR "role playing" OR "expert panel" OR "expert panels" OR "tumor board" OR "tumor boards" OR "tumour board" OR "tumour boards" OR orchestration OR orchestrate OR orchestrated OR orchestrating OR orchestrator OR orchestrators OR consensus OR "majority vote" OR "majority voting" OR ensemble OR ensembles OR ensembling OR "self-consistency" OR critique OR critiques OR critiqued OR critiquing OR "self-refine" OR "self-refinement")
```

### A2 补充检索行（A_core AND C_core）

C_core 的来源词：v2 的 C 分面去掉 `medical knowledge`、`medical task*`、`diagnostic accuracy`、`clinical diagnosis`、`medical decision*`、`medical decision-making`、`clinical decision*`、`clinical decision-making` 和全部 MeSH 后剩下的词。实测时，OpenAlex 用的 C_core 字符串少了 licencing 和 licensure 的 4 个复数词形，对计数的影响可以忽略。

**PubMed**（新行 #5；最终检索式为 `(#4 OR #5)`，#4 = #1 AND #2 AND #3，外面再套日期限制；实测 +24）

```
("multi agent*"[tiab] OR multiagent*[tiab] OR agentic[tiab] OR "AI agent*"[tiab] OR "LLM agent*"[tiab] OR "LLM based agent*"[tiab] OR "agent framework*"[tiab]) AND ("medical question answering"[tiab] OR "medical QA"[tiab] OR "multiple choice question*"[tiab] OR MCQ[tiab] OR MCQs[tiab] OR "single best answer"[tiab] OR "board exam*"[tiab] OR "licensing exam*"[tiab] OR "licencing exam*"[tiab] OR "licensure exam*"[tiab] OR USMLE[tiab] OR NBME[tiab] OR MedQA[tiab] OR MedMCQA[tiab] OR PubMedQA[tiab] OR MMLU[tiab] OR MedBullets[tiab] OR "clinical vignette*"[tiab] OR "medical benchmark*"[tiab] OR "clinical benchmark*"[tiab] OR "diagnosis benchmark*"[tiab] OR "medical reasoning"[tiab] OR "clinical reasoning"[tiab] OR "medical question*"[tiab] OR "clinical question answering"[tiab] OR "medical exam*"[tiab] OR "medical licensing"[tiab]) AND ("2022/01/01"[dp] : "3000"[dp])
```

**Europe PMC**（实测 +28）

```
TITLE_ABS:("multi-agent" OR "multi-agents" OR multiagent* OR "multi agent" OR "multi agents" OR agentic OR "AI agent" OR "AI agents" OR "LLM agent" OR "LLM agents" OR "LLM-based agent" OR "LLM-based agents" OR "agent framework" OR "agent frameworks") AND TITLE_ABS:("medical question answering" OR "medical QA" OR "multiple-choice question" OR "multiple-choice questions" OR "multiple choice question" OR "multiple choice questions" OR MCQ OR MCQs OR "single best answer" OR "board exam" OR "board exams" OR "board examination" OR "board examinations" OR "licensing exam" OR "licensing exams" OR "licensing examination" OR "licensing examinations" OR "licencing exam" OR "licencing exams" OR "licencing examination" OR "licencing examinations" OR "licensure exam" OR "licensure exams" OR "licensure examination" OR "licensure examinations" OR USMLE OR NBME OR MedQA OR MedMCQA OR PubMedQA OR MMLU OR MedBullets OR "clinical vignette" OR "clinical vignettes" OR "medical benchmark" OR "medical benchmarks" OR "clinical benchmark" OR "clinical benchmarks" OR "diagnosis benchmark" OR "diagnosis benchmarks" OR "medical reasoning" OR "clinical reasoning" OR "medical question" OR "medical questions" OR "clinical question answering" OR "medical exam" OR "medical exams" OR "medical examination" OR "medical examinations" OR "medical licensing") AND FIRST_PDATE:[2022-01-01 TO 3000-12-31]
```

**OpenAlex**：filter 为 `title_and_abstract.search:<下式>,from_publication_date:2022-01-01`，实测 +630。

```
("multi-agent" OR "multi-agents" OR multiagent OR "multi agent" OR "multi agents" OR agentic OR "AI agent" OR "AI agents" OR "LLM agent" OR "LLM agents" OR "LLM-based agent" OR "LLM-based agents" OR "agent framework" OR "agent frameworks") AND (<C_core 的 OpenAlex 写法：与上面 Europe PMC 的 C_core 括号内容相同>)
```

**Semantic Scholar**：作为独立查询执行，在本地合并；实测新增 327 条（952 − 625）。

```
("multi-agent" | "multi-agents" | multiagent* | "multi agent" | "multi agents" | agentic | "AI agent" | "AI agents" | "LLM agent" | "LLM agents" | "LLM-based agent" | "LLM-based agents" | "agent framework" | "agent frameworks") + (<C_core：把 Europe PMC 写法中的 OR 换成 |>)
```

**IEEE**：写法为 `("All Metadata":<A_core 各词> OR …) AND ("All Metadata":<C_core 各词> OR …)`。生成器可以复用 v2 的 IEEE 前缀规则。完整字符串共 14 + 50 个词，写入 v3 时请用生成器输出。

**arXiv**：两行，分别为 A_core 和 C_core，词表同 S2 写法中的 OR 形式。按 4 种字段组合执行：(abstract, abstract)、(title, title)、(title, abstract)、(abstract, title)。

### A3 增词的各库写法

- **PubMed**：
  - A 分面：`"AI agent*"[tiab] OR "multi LLM*"[tiab] OR "mixture of agents"[tiab] OR "LLM ensemble*"[tiab] OR "collective intelligence"[tiab] OR "wisdom of crowd*"[tiab] OR "wisdom of the crowd*"[tiab] OR "multi persona*"[tiab]`；把 `debate*`、`critique*`、`ensemble*` 替换为 `debat*[tiab]`、`critiqu*[tiab]`、`ensembl*[tiab]`。
  - B 分面：`"generative artificial intelligence"[tiab]`。
  - C 分面：`"biomedical question answering"[tiab] OR "biomedical QA"[tiab] OR "multiple choice"[tiab] OR "exam question*"[tiab] OR "examination question*"[tiab] OR "board style"[tiab] OR MCQA[tiab] OR CMExam[tiab] OR HeadQA[tiab] OR MMedBench[tiab]`。PubMed 对未收录的词会报 `phrasesnotfound`，实测 MedExQA、MedXpertQA、IgakuQA、CMMLU、JMedBench 都属这种情况。
- **Europe PMC、S2、arXiv、IEEE**：短语用引号并展开单复数，单词用 `*` 截词（例如 `debat*`、`critiqu*`、`ensembl*`），与 v2 的规则相同。
- **OpenAlex**：一律写显式词形（见 A1、A4），例如 `"AI agent" OR "AI agents" OR "multi-LLM" OR "mixture of agents" OR "mixture-of-agents" OR "LLM ensemble" OR "LLM ensembles" OR "collective intelligence" OR "wisdom of crowds" OR "wisdom of the crowd" OR "society of mind" OR "multi-persona"`（实测 +18）；C 分面增词同 R8（实测 +362）。

### A4 `build_strategies.py` 修改要点（示意）

FACETS 中的 `debate*`、`ensemble*`、`critique*` 要同时改为 `debat*`、`ensembl*`、`critiqu*`，下面词形表的键与之对应。

```python
# 对不支持截词的引擎（OpenAlex）使用显式词形；缺表即报错，防止再次静默生成非词
WORD_VARIANTS = {
    "multiagent*": ["multiagent", "multiagents"],
    "debat*": ["debate", "debates", "debated", "debating"],
    "deliberat*": ["deliberation", "deliberations", "deliberative", "deliberate", "deliberated", "deliberating"],
    "collaborat*": ["collaboration", "collaborations", "collaborative", "collaboratively", "collaborate",
                    "collaborated", "collaborates", "collaborating", "collaborator", "collaborators"],
    "cooperat*": ["cooperation", "cooperative", "cooperatively", "cooperate", "cooperated", "cooperating"],
    "orchestrat*": ["orchestration", "orchestrate", "orchestrated", "orchestrating", "orchestrator", "orchestrators"],
    "ensembl*": ["ensemble", "ensembles", "ensembling"],
    "critiqu*": ["critique", "critiques", "critiqued", "critiquing"],
}

def openalex(term):
    kind, text = term
    if kind == "phrase":
        return [f'"{v}"' for v in _variants(text)]
    if text.endswith("*"):
        if text not in WORD_VARIANTS:
            raise ValueError(f"OpenAlex has no truncation: add explicit variants for {text}")
        return WORD_VARIANTS[text]
    return [text]

# 补充检索行：另生成 QUERY_SUPPL 块，runners 分别执行后在本地合并（S2 不接受嵌套并集，会返回 HTTP 400）
A_CORE = [("phrase", "multi-agent*"), ("word", "multiagent*"), ("phrase", "multi agent*"), ("word", "agentic"),
          ("phrase", "AI agent*"), ("phrase", "LLM agent*"), ("phrase", "LLM-based agent*"), ("phrase", "agent framework*")]
C_BROAD_EXCLUDED = {"medical knowledge", "medical task*", "diagnostic accuracy", "clinical diagnosis",
                    "medical decision*", "medical decision-making", "clinical decision*", "clinical decision-making"}
C_CORE = [t for t in FACETS["C_medexam"] if t[1] not in C_BROAD_EXCLUDED]
```

建议再加一条生成时的自检：对每个截词项，用 OpenAlex 查一次去掉 `*` 后的词干。如果计数不到任一显式词形计数的 1%，就中止生成。本评议实测的例子是 `collaborat` 133 条，`collaboration` 1,396,279 条。

### A5 基准数据集引文补充检索（OpenAlex，已实测）

```
filter=cites:W3162922479|W2970482702|W2949818215|W4221154592|W4379540389|W4392874276|W4399554280|W4386044515|W4407012395,from_publication_date:2022-01-01,title_and_abstract.search:<A1 的 A 分面>
```

- **ID 对照**：MedQA、PubMedQA、HEAD-QA、MedMCQA、CMExam、MedBullets/JAMA Challenge、MedExQA、CMB、MedXpertQA，依次对应上面 9 个 ID。
- **实测**：共 196 条，其中 103 条已被修正后的主检索式检出。
- **需要补充的 ID**：MedMCQA、CMExam 等数据集在 OpenAlex 中是以 arXiv 版为主记录的，引文链接不全，应同时加入它们正式版的 ID。建议再用 S2 的 `/paper/{id}/citations` 接口，对同一组数据集论文取引用文献，在本地用 A 分面正则过滤。
- **报告位置**：PRISMA-S 第 5 条（引文检索）。

### A6 网页来源的验证测试（由执行者在浏览器中完成）

1. **通配符**：对同一字段分别检索 `collaborat*` 和 `(collaboration OR collaborative OR collaborate OR collaborating)`，再对 `debate*` 和 `(debate OR debates OR debating)` 做同样对照。计数应基本一致。如果通配符的计数明显偏小，说明通配符作用在词干化索引上而失效，要改用显式词形。
2. **OR 解析**：`(MedQA OR MedMCQA)` 的计数应不小于两者中较大的一个。
3. **IEEE 拆分验证**：把 C 分面拆成 C1（前半）和 C2（后半），分别执行 `A AND B AND C1` 与 `A AND B AND C2`。两次结果按文献号取并集，应等于完整检索式的结果集。如果完整检索的结果较少，说明有词被截断，需要把检索式拆成多次执行再合并。
4. **记录**：每次检索都要记下完整 URL、日期、命中数和导出文件名，写入 `search-log.csv`。

---

## 9. 附录 B：实测记录

B.1 只列计数。标注"边际"的行是 `NOT 原分面` 的结果。时间为 2026-09-25 本机时间。

| 时间 | API | 查询 | 计数 |
|---|---|---|---|
| 03:23 | OpenAlex | `collaborat`、`collaboration`、`collaborative`、`deliberat`、`deliberation` | 133 / 1,396,279 / 1,308,383 / 119 / 87,019 |
| 03:24 | OpenAlex | v2 基线；截词展开后；展开部分的边际 | 3,690；4,817；1,127 |
| 03:24–03:27 | S2 | `collaborat* + MedQA`；显式词形组；`debate* + MedQA`；显式词形组 | 24；24；5；5 |
| 03:27 | PubMed | v2 基线；C 分面 MeSH 独有；B 分面 MeSH 独有 | 1,040；96；0 |
| 03:28 | PubMed | 边际：B 加代理词；B 加模型名及 MeSH；A 加代理术语；A 加多模型词；A 加集体类词（投票、MDT、同行评议等） | 96；71；40；61；183 |
| 03:29 | OpenAlex | 引用基准数据集的文献；其中含 A；A∧B∧C；A∧B∧¬C；A∧C∧¬B | 1,089；196；103；79；4 |
| 03:31–03:32 | OpenAlex | 边际：B 加代理词；C 加基准名（含 CMB）；C 加考试短语；C 加问答短语；A 加代理术语；A 加其他词 | 6,304；255；510；454；0；572 |
| 03:34 | OpenAlex | 补充行边际；Afix∧B∧C_broad；C_broad 边际（另取随机样本 100 条） | 630；13,641；10,444 |
| 03:35 | OpenAlex | 修正后检索式不加日期（按年分组）；其中 2017–2021 年 | 4,958；59 |
| 03:36 | PubMed | 边际：C 加基准名；C 加考试短语；C 加问答短语；补充行；C_broad | 1；28；57；24；1,365 |
| 03:36 | Europe PMC | `"multi-agent"`；`"multi agent"`；`collaborat*`；`collaboration`；arXiv 预印本数；补充行边际 | 5,071；5,071；313,123；160,407；7,866；28 |
| 03:37–03:38 | S2 | v2 基线（重跑两次）；A_core+C_core；A_core+B+C_core；A+B+C_add；A+B+C_add+C | 2,542；952；625；940；554 |
| 03:38 | PubMed | `"multi-agent"`；`"multi agent"`；[edat] ≥ 2022 且 [dp] < 2022；B 加生成式 AI 全称的边际；A 加 debating 等词形的边际 | 3,871；3,871；0；22；8 |
| 03:39 | OpenAlex、PubMed | A lean 组；C lean 组；A final 组 | OA 137、362、18；PM 81、23、33 |
| 03:40 | S2 | v2 检索式不加 year | 2,637（首页 1,000 条中 year 为空 12 条） |
| 03:40 | OpenAlex | 按 DOI 核对 SN02 和 SN04 的正式版记录 | 已核实 |
| 03:41–03:42 | OpenAlex、Europe PMC、S2 | 不加引号的 GPT-4 等是否有副作用 | 72,653 = 72,653；12,999 = 12,999；70 = 70 |

B.2 离线分析使用的参考集和匹配规则见 §1.2。全部结果都可以用 `search/raw/` 中的 v2 文件（PubMed 取 `pubmed_dev_20260925T031605.json`）加上 `extraction/data.csv` 和 `documents.md` 重现。

---

## 10. 声明

- **评议人身份**：本评议由一个 AI 代理（Anthropic 的 Claude，通过 Claude Code 调用）完成。它没有参与任何检索式的构思或起草，只读取了 §1.1 列出的项目文件，并按 §1.3 做了只读实测。除本报告外，没有修改项目中的任何文件。
- **独立性的范围**：这里的独立是程序上的独立，即单独的会话和上下文，不能看到起草者的推理过程。它不是模型层面的独立：起草检索式的代理可能与本评议人属于同一模型家族。
- **方案偏离**：本评议不能替代信息专家的 PRESS 评议，属于方案偏离（`protocol/amendments.csv` A-005，`protocol/decision-log.md` D-007）。应在 PRISMA-S 第 14 条（同行评议）和论文方法部分如实报告，并说明评议意见的采纳情况（§5 中 R1–R12 逐条回应）。
- **结论的依据**：本报告中关于"可能合格"的判断，都是评议人根据题名和摘要作出的初步判断，不是正式筛选结果，也不构成纳入或排除决定。纳入或排除以 R-A、R-B 的正式筛选和 ARB 的裁定为准。
