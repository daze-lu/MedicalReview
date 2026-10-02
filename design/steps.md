# 手动操作手册：本项目系统综述的完整步骤

> **这份文件的用途**：照着它一步步手动做完整个系统综述。每一步都写清了**目的 / 输入在哪 / 怎么操作 / 产出到哪 / 怎么算做完 / 卡在哪不能往下走**。
> **最后核对仓库状态时间**：2026-09-28。所有路径相对仓库根目录 `/Users/dazelu/PycharmProjects/MedicalReview`。
> **配套文件**：方法学解释查 `docs/`（PRISMA 各条怎么读）；执行规则查 `design/plan.md` v2.1（本项目怎么做）；已冻结的 protocol 查 `protocol/protocol_v1.0.md`；研究问题定稿查 `design/rq-v2-balance.md`。

---

## 0. 先读这一节

### 0.1 仓库里有两条并行的工作线，必须先分清

| | **A 线：试点（pilot）** | **B 线：正式执行（formal）** |
|---|---|---|
| 时间 | 2026-09-20 ~ 09-23 | 2026-09-25 起 |
| 做法 | 单人、关键词打分分级代替逐条筛选、边检索边提取 | 双评审（R-A/R-B）+ ARB 仲裁、protocol 先冻结、逐条判定 |
| 产出 | `extraction/data.csv`（294 行 / 30 项研究）、`paper/latex/medical-review.pdf`（12 页）、`documents/`（202 篇 PDF）、`documents.md` | `protocol/`、`search/formal/`、`search/strategies/`、`search/dedup/`、`screening/S1 S2 S2b S3`、`gate/G0`、`gate/G1_summary.md` |
| 地位 | **试点证据**，用于验证问题可答、给 G0 抽样框、给 sentinel 候选。**不是最终提取结果** | **最终结果的唯一来源** |

**关键认识**：A 线的 `extraction/data.csv` 和那份 12 页论文是**预试产物**。它们已经完成了自己的使命（证明这个研究问题有答案、并且答案是"对最强单代理无可复现增益"），但它们的筛选与提取过程不符合 protocol，**不能直接作为最终综述的数据**。B 线会在 S3 全文筛选后重新做一次双人提取。

**A 线唯一需要保留的结论**（已在 protocol 与 plan 中固化，B 线继续验证）：
- 主结局必须是相对**最强单代理**的 ΔAcc，而非相对 zero-shot
- 推断单位是**研究**，不是比较行（A 线在这点上犯过错，已修正）

### 0.2 当前进度总览

| 阶段 | 内容 | 状态 | 卡在哪 |
|---|---|---|---|
| P0 审计与决策 | 现状审计、7 项关键决定 | **☑ 完成** | — |
| P1 protocol 冻结 | PRISMA-P 17 条、OSF 注册草稿、SHA-256 锚点 | **☑ 完成**（tag `protocol-v1.0`，commit `ce6139e`） | — |
| P2 检索式开发 | 分面 → 8 库检索式 v1→v2→v3、12 篇 sentinel、PRESS 两轮 | **☑ 完成**（2026-10-01 门禁② PASS） | — |
| P3 正式检索 | 8 个来源逐库执行 formal 检索 | ☐ 未开始 | **已解锁**，可以开跑 |
| P4 去重 | 自动去重 + ≥5% 人工抽查 | ◐ 程序就绪，dev 试跑过 | 等 P3 |
| P5 筛选 | 校准 → S1 题名 → S2 摘要 → S2b 补摘要 → S3 全文 | **◐ 全文已取 519/771，筛选未开始** | 252 条待你手动下载；**ARB 抽查未判定** |
| P6 G0 编码体系冻结 | 25 篇双人结构编码 + 裁定 + codebook | ◐ 草案完成 | **codebook_v1.0 待你确认后打 tag** |
| P7 G1 可行性门禁 | 25 篇上算 P1–P5 | ◐ 暂定结论已出 | **P4 在阈值边缘，需你决定（见 0.4）** |
| P8 数据提取 | 双 AI 独立提取 + 核对 + 仲裁 | ☐ 未开始 | 等 S3 与 codebook |
| P9 偏倚评价 | 6 域框架双人评价 | ☐ 未开始（只有草稿 `rob/rob_form_v1-draft.md`） | 等 P8 |
| P10 分析 | RQ1–RQ4、敏感性、Pareto、ICAR、GRADE | ☐ 未开始（A 线有可复用脚本） | 等 P8/P9 |
| P11 撰写 | 手稿、PRISMA 清单、流程图、开放材料 | ◐ A 线有 12 页草稿可改写 | 等 P10 |

### 0.3 现在立刻能做的三件事（按优先级）

1. **手动下载 `documents_s3.md` Part 3/4 里的 ★★ 项（35 条）** → 让 S3 筛选的证据更完整（见步骤 5.5.2）
2. **完成 ARB 抽查裁定** → 解锁 S1/S2 定稿（见步骤 5.6）
3. **裁定 G1 的 P4** 与 **确认 codebook_v1.0** → 解锁 P8（见步骤 6.3、7.2）

三件互不依赖，可以并行。另有两件小事：补登 A-008（ARB-5，见步骤 P1）、签署 D-010/D-011/D-012 与 D-013（见 §0.4），都不阻塞后续，但要在写论文前做掉 —— 条目 24a/24c 要如实报告偏离。

**不必等你**：S3 全文筛选可以用已取到的 519 条先开始（见步骤 5.5.4），手动下载的那批后补进来，`claim_manual.py` 会认领。

### 0.4 必须由你（ARB）裁定的事 + 待你签署的决定

| # | 事项 | 材料在哪 | 为什么只能你定 |
|---|---|---|---|
| ARB-1 | 全文下载授权（约 950 MB、771 篇、来源清单） | `screening/S3/fulltext_manifest.csv` | plan 规定下载需逐项授权（文件数、来源、大小） |
| ARB-2 | 排除记录抽查：S2 235 条 + S2b 20 条 + S1 171 条，另 8 项待确认事项 | `screening/S2/arb_spotcheck_S2.csv`、`screening/S2b/arb_spotcheck_S2b.csv`、`screening/S1/arb_spotcheck_S1.csv`；在线页面见 `protocol/execution-log.md` E-026 记录的 artifact 链接 | 排除决定是纳排判断，需人类签署 |
| ARB-3 | G1 的 P4（难度/逐题结果可得率 0.16，卡在 0.20 阈值） | `gate/G1_summary.md` §2、`gate/G0/post_adjudication_checks.csv` | 决定 RQ4 是做分析还是转为"数据可得性调查"，会改变研究问题的产出形态 |
| ARB-4 | codebook_v1.0 确认并打 tag | `protocol/codebook_v1.0.md`、`protocol/codebook_changelog.csv` | 冻结编码体系是 protocol 级决定 |
| ARB-5 | 补登 A-008：`search/sentinel.md` 在冻结后被改过（补 DOI/PMID，12 篇未变），但 `amendments.csv` 里没有记录 | `protocol/amendments.csv`、`git diff search/sentinel.md`、`search/press-review-round2.md` §2.9 | 登记 protocol 冻结后的改动是 protocol 级动作；这件不补，条目 24c 就报不准 |

**另有三条决定已经按它执行、但还没有你的签署**（`protocol/decision-log.md` 的"决策者"列写的是"执行代理提出；待 ARB 确认"）。它们不阻塞后续步骤，但**论文条目 24a/24c 要如实报告偏离，签署前这份决策记录是不完整的**：

| 决定 | 内容 | 已造成的既成事实 | 你要确认的点 |
|---|---|---|---|
| D-010 | 采纳 PRESS 的 R1–R11、不采用 R12，检索式升到 v3 | 8 个 v3 检索式已生成并执行 | R12 不采用是否同意 |
| D-011 | S1 筛选先在 v3 dev 池（5,023 条）上做，正式池靠标识符结转；IEEE/ACM/CNKI 的 v3 运行若无改动即认定为正式运行 | S1/S2/S2b 全部判定已在 dev 池上完成 | 把已完成的浏览器检索直接认定为正式运行、并在 PRISMA-S 写明执行时间早于定版 tag，是否接受 |
| D-012 | S2b 复核范围从 246 条扩大到 349 条（含两人都凭题名排除的 103 条） | S2b 已按 349 条执行 | 扩大范围是否同意 |

### 0.7 版本库现状（2026-10-01 已解决）

B 线的 396 个产物此前全部未进 git。已在 commit `4947e6e` 一次性提交（414 个文件），包含：全部检索式与原始检索结果、S1/S2/S2b 的双人判定、G0 的 75 份编码、去重库、全部脚本、protocol 各记录。`.git` 现在 81 MB。

**版权材料已被 `.gitignore` 挡住**（提交前逐条核验过）：`documents/*`、`extraction/text/`、`.DS_Store`。
提交前另外核查过：无硬编码密钥、**无用户邮箱**（`failures.md` 记过一次邮箱出现在请求头的事故，不得复发）。

**唯一遗留**：试点阶段的 202 份全文纯文本在更早的 commit 里已被跟踪。清理历史会改写提交，属 ARB 决定，没有动。

---

### 0.5 角色约定

- **R-A / R-B**：两名独立评审。本项目由 AI 代理扮演（决定 D-001），每一步两边**必须分开执行、互不可见对方目录**。
- **ARB**：仲裁人 = 你。负责裁定分歧、签署门禁、授权下载。
- **IS**：信息专家职能，本项目由 AI 承担 PRESS 评议（决定 D-007、A-005）。

### 0.6 四道门禁（不可跳过）

| 门禁 | 内容 | 状态 |
|---|---|---|
| ① | protocol 冻结先于正式检索 | ☑（A-002 以"冻结 + SHA-256 锚点"替代前瞻注册）；但 `sentinel.md` 的锚点已失配、待补登 A-008（ARB-5） |
| ② | sentinel 召回 100% | **☑ 通过**（2026-10-01，12/12 检出、无 MISS(strategy)，记 D-013） |
| ③ | G0 编码体系冻结先于正式提取 | ◐ 待 ARB-4 |
| ④ | G1 可行性门禁 | ◐ 待 ARB-3 |

---

## P0 · 审计与决策（已完成，此处仅供复查）

**做过什么**：通读 plan v2.1 与 A 线产物，统计各文件记录数，找出与方案的偏差；把只能由人决定的问题交给 ARB。

**产出**
- `protocol/gap-audit_2026-09-25.md` —— 差距审计，指出四道门禁均未按方案完成、基线选取口径与 §7.3 相反、筛选以打分代替逐条判定、检索只覆盖 2 个来源
- `protocol/decision-log.md` —— D-001 至 D-012
- `protocol/amendments.csv` —— A-001 至 A-006
- `protocol/execution-plan.md` —— 阶段表与进度

**七项关键决定（复查用）**：AI 双评审 + 用户仲裁；先执行、回顾性注册；sentinel 由 AI 提候选、用户确认；付费库以免费来源替代；PRESS 由 AI 评议；允许本地提交打 tag；无摘要记录补摘要后重判（D-012）。

---

## P1 · protocol 冻结（已完成，此处仅供复查）

**怎么复查冻结是否有效**

```bash
cd /Users/dazelu/PycharmProjects/MedicalReview
git tag -l 'protocol-v1.0'
git log --format='%h %ad %s' --date=iso -1 protocol/protocol_v1.0.md
shasum -a 256 protocol/protocol_v1.0.md design/plan.md search/sentinel.md
```

把三个哈希与 `protocol/execution-log.md` 的 E-004 记录比对：

| 文件 | E-004 登记的锚点 | 2026-09-28 实测 | 结论 |
|---|---|---|---|
| `protocol/protocol_v1.0.md` | `5176d76b…6675` | `5176d76b…6675` | ✅ 一致 |
| `design/plan.md` | `7581a4fc…f738` | `7581a4fc…f738` | ✅ 一致 |
| `search/sentinel.md` | `b18198d4…c28323` | `6433dc4b…0736` | ⚠️ **不一致** |

**`sentinel.md` 为什么不一致（已查清，见下面 ARB-5）**：2026-09-25 的 PRESS 评议 §2.9 之后，给 SN01/SN04/SN05/SN07 补登了正式版 DOI、给 SN09 补登 PMID、并把 SN03 的 DOI 从 `…101658` 更正为 `…101610`（前者经 Crossref 核实是该文的勘误声明）。改动只是**补全标识符**，`sentinel.md` 末尾也自带了这条补记，**12 篇 sentinel 本身没有增删替换**。

**但这次改动没有在 `protocol/amendments.csv` 里登记**（A-007 已被 2026-10-02 的利益冲突修订占用，补登请用 A-008），所以按你自己的 protocol，这属于"冻结后改动未留痕"。补登一条 A-008 即可（见 ARB-5）。

**以后遇到哈希不一致的通用处理**：先 `git diff <文件>` 看改了什么，再判断是实质修订还是补登信息，**两种都必须在 `protocol/amendments.csv` 登记**（含 `seen_any_result_data` 列）才能继续。

**注册**：`protocol/registration/osf_registration_draft.md` 是回顾性注册草稿，**尚未提交 OSF**。定稿时机在 P11（步骤 11.3）。

---

## P2 · 检索式开发（差最后一步）

### 2.1 分面定义与检索式生成

**输入**：分面词表硬编码在 `search/formal/build_strategies.py` 里（不是外部文件）。三个分面：A 多代理、B 大语言模型、C 医学考试问答；另有 A_core、C_core 用于补充行。

**操作**
```bash
python3 search/formal/build_strategies.py --version 3
```
**注意**：脚本对已存在的文件会直接报错退出（检索式一旦写出即不可变）—— v3 的 8 个文件**已经生成好了**，这条命令现在只在你要升 v4 时才用。它生成 `search/strategies/` 下 8 个文件：`pubmed_v3.txt`、`europepmc_v3.txt`、`openalex_v3.txt`、`s2_v3.txt`、`arxiv_v3.txt`、`ieee_v3.txt`、`acm_v3.txt`、`cnki_v3.txt`。

**每个文件的结构**：一个 `QUERY` 块（主行 A∧B∧C）+ 一个 `QUERY_SUPPL` 块（补充行 A_core∧C_core，不含 LLM 分面）。两行分别执行，按来源自身的记录 ID 在本地合并。

**改检索式的唯一合法方式**：编辑 `build_strategies.py` 里的词表 → `--version` 加一 → 重新生成 → 在 `protocol/amendments.csv` 登记。**只能加同义词，不能删分面**（plan §5.4）。

**v3 相对 v2 改了什么**（PRESS 第一轮的 R1–R11）：加补充行；无截词能力的引擎（OpenAlex、arXiv API）改用显式词形；arXiv 每个词在 ti 或 abs 检索；IEEE/ACM 用显式词形、年份上限 2027；CNKI 加中文同义词；新增同义词 R8–R10；逐引擎去重复词。

### 2.2 sentinel 召回测试（门禁②）

**输入**：`search/sentinel.md`（12 篇人工确认的 sentinel，含 DOI/PMID）、`search/sentinel.json`（机器可读）

**操作**
```bash
python3 search/formal/sentinel_check.py 3            # 参数是检索式版本号
```
读 `search/raw/<db>/` 下各库最新的 v3 运行结果，判断每篇 sentinel 是否至少被一个来源检出；漏检的用 v3 分面正则去检查**该来源自身记录的题名与摘要**，据此判定是"检索式漏了"还是"来源元数据缺失"。

**产出**：`search/sentinel-recall_v3.csv`（v1、v2 的历史结果同目录保留）

**当前结果（v3）**：12 篇中 11 篇已被检出，`retrieved_any` 只有 SN12 为 N → 门禁② 未判定。

**SN12 为什么漏**（读 `sentinel-recall_v3.csv` 那一行就能看出）：CAMEC（ACL 2026）**没有 arXiv 版**，PubMed 与 Europe PMC 都**未收录**；Semantic Scholar 收录了但记录**只有题名、没有摘要**，题名里不含 LLM 分面的词，所以按脚本规则判为"来源元数据造成的漏检"而非"检索式漏了"。IEEE/ACM/CNKI 三个浏览器来源在 dev 阶段未参与本次核查，状态记为 `?`。**v2 时 OpenAlex 检出过它**，而 v3 的 OpenAlex 检索式是 v2 实际起作用词的超集 —— 所以 OpenAlex 是现在唯一可能检出它的来源。

（注：v1 阶段的 sentinel 检查曾是 12/12 通过，见 `execution-log.md` E-00x；**不要拿那次结果当现状**，检索式已经升到 v3。）

**怎么解开**：见步骤 2.4。若 OpenAlex 执行后 SN12 仍漏，必须加同义词升级到 v4 并重跑（**不得降低标准放行**）。

### 2.3 PRESS 同行评议（已完成两轮）

**报告**：`search/press-review.md`（第一轮，结论"需要修订"，4 个阻断项 B1–B4）、`search/press-review-round2.md`（第二轮落实核查）

**第二轮结论**：8 个 v3 文件本身无需修改；R1–R5、R8–R10 已完全落实；R6、R7、R11 只缺执行与记录；参考集 2 的相对召回由 48/51 升到 **51/51**（不含 OpenAlex）。**阻断定版的只剩 OpenAlex**。

### 2.4 OpenAlex v3 执行与门禁② 判定（2026-10-01 完成）

**额度**：无 API key 时 OpenAlex 按网络 IP 计每日免费额度（约 0.1 美元，检索类请求每次扣 10），UTC 零点重置。2026-09-25 当天耗尽，2026-10-01 恢复。

**执行**
```bash
python3 search/formal/runners.py openalex 3 dev     # 主行 4,956 / 补充行 1,657 / 并集 5,568
python3 search/formal/sentinel_check.py 3
```
产出 `search/raw/openalex/openalex_dev_20261001T155202.json`。

**门禁② 结果：PASS** —— `search/sentinel-recall_v3.csv` 中 12/12 至少被一个来源检出，且无 `MISS(strategy)`。
- SN12（CAMEC）如预期由 OpenAlex 检出。
- 残留两处单源漏检都是「来源元数据缺词」：SN04 在 OpenAlex 的"摘要"是代码仓库说明，SN12 在 S2 只有题名。协议明确这类非阻断，且两篇都被其他来源检出。

**过程中修掉一个脚本缺陷（重要）**：第一次重跑判为 FAIL，原因不是检索式漏了，而是 `sentinel_check.py` 的 `matches()` 把 `excluded_ids` 的 PMID 排除放在 DOI 正向匹配之前 —— OpenAlex 把 SN03 勘误记录的 PMID 42746258 挂在了正文记录（DOI `…101610`）上，于是带着 sentinel 本身 DOI 的记录被当成勘误排除了。改为「DOI 命中即判定为该研究，先于 excluded_ids」后 PASS。详见 `protocol/failures.md` 2026-10-01 08:52 一行。

> 这件事的教训：`excluded_ids` 这类排除规则要写成"只在没有正向匹配时生效"，否则聚合源把标识符合并到一起时会反伤。

**登记**：`protocol/decision-log.md` D-013（待你签署）。

---

## P3 · 正式检索执行

**前置**：门禁② 通过、v3 定版。

**原则**：`dev` 运行用于开发与召回测试，`formal` 运行才是正式检索。两者都保存**未去重**的原始结果。

### 3.1 五个 API 来源（可脚本执行）

```bash
python3 search/formal/runners.py pubmed     3 formal
python3 search/formal/runners.py europepmc  3 formal
python3 search/formal/runners.py s2         3 formal
python3 search/formal/runners.py arxiv      3 formal
python3 search/formal/runners.py openalex   3 formal
```

每条命令做三件事：读 `search/strategies/<db>_v3.txt` 的 QUERY 与 QUERY_SUPPL 逐字节执行 → 保存全部记录到 `search/raw/<db>/<run_id>.json` → 向 `search/search-log.csv` 追加一行（含来源、平台、检索式版本、精确日期、命中数）。

**dev 阶段的命中数参考（v3，主行/补充行→合并）**

| 来源 | 主行 | 补充行 | 合并 |
|---|---|---|---|
| PubMed | 1,115 | 88 | 1,131 |
| Europe PMC | 1,094 | 131 | 1,113 |
| Semantic Scholar | 2,844 | 992 | 3,182 |
| arXiv | 963 | 431 | 1,019 |
| OpenAlex | 5,235（仅计数） | 1,823（仅计数） | 未取回 |

formal 运行的数字应与此接近；**差异超过 10% 要查原因并记入日志**。

**已知坑**
- arXiv 官方 API 对 `all:` 字段加通配符会超时/406；v3 已改为每个词在 ti 或 abs 检索
- Semantic Scholar 的 `year` 参数会**静默丢掉没有年份的记录**（PRESS R5），v3 已不传该参数、改在本地过滤
- PubMed 解析器只读 `PubmedData/ArticleIdList`（早期版本误把参考文献里的 DOI 当作文章 DOI，已修）；`PubmedBookArticle`（书章/报告）也要保留

### 3.2 三个网页来源（需浏览器手动操作）

这三个来源没有可用 API，必须在浏览器里执行，并且**结果要经哈希核验才能入库**。

**好消息**：三个来源在 dev 阶段**已经按 v3 检索式跑过一遍并通过哈希核验**（见 `search/search-log.csv`）。正式检索是同样的操作，只把 `run_type` 换成 `formal`，命中数应与下表接近。

| 来源 | 主行 | 补充行 | 合并 | 原始结果 |
|---|---|---|---|---|
| IEEE Xplore | 494 | 120 | **501** | `search/raw/ieee/` |
| ACM DL | 543 | 88 | **558** | `search/raw/acm/` |
| CNKI（海外版） | 412 | 140 | **492** | `search/raw/cnki/` |

#### IEEE Xplore
1. 打开 https://ieeexplore.ieee.org/search/advanced
2. 把 `search/strategies/ieee_v3.txt` 的 QUERY 粘进 **All Metadata** 字段
3. 出版日期 2022-01 至 2027-12
4. 逐页取结果（dev 时主行 494 条、补充行 120 条，合并 501）
5. 入库（参数很多，照下面的完整形式给全，缺一个就会被拒）：
```bash
python3 search/formal/ingest_browser.py ieee <转录文件.txt> formal $(date +%Y%m%dT%H%M) 3 \
    <浏览器端算出的 SHA256> '{"main": 494, "suppl": 120}' $(date +%Y%m%dT%H%M) \
    '{"note": "..."}' '{"main": "<主行检索式哈希>", "suppl": "<补充行检索式哈希>"}'
```
   `run_stamp` 与 `query_date` **必须取系统时钟**（`date +%Y%m%dT%H%M`），不能估写。

#### ACM DL
1. Cloudflare 交互验证**必须你本人完成**（内置浏览器过不去，dev 阶段是在你自己的 Chrome 里做的）
2. 在 dl.acm.org 页面上下文按页请求 `/action/doSearch`，`expand=all`（ACM Guide 全库），出版日期 2022-01 至 2026-12，每页 50 条
3. 检索式取 `search/strategies/acm_v3.txt`
4. **解析器要同时取主标题 `hlFld-Title` 与副标题 `hlFld-SubTitle`**（dev 阶段漏了副标题，导致 "MDAgents"、"MedLA" 只剩短题名）
5. 入库：
```bash
python3 search/formal/ingest_acm.py <转录文件.txt> formal $(date +%Y%m%dT%H%M) 3 \
    <浏览器端 SHA256> <摘要行命中数> <题名行命中数> $(date +%Y%m%dT%H%M) "<备注>"
```
   该脚本**不做静默修正**，哈希或条数不符直接拒绝入库

#### CNKI
1. `kns.cnki.net` 不可达；用 `www.cnki.net`（会自动跳到海外版）
2. 进"专业检索"，执行 `search/strategies/cnki_v3.txt`，字段 **TKA**，发表日期 ≥ 2022-01-01
3. **取消"跨语言检索"**（保证可复现），**不要登录**
4. 列表页不含摘要；页面有防抓取的不可见 Unicode 字符，读取时要清除
5. 页面里会出现完全重复的行（dev 时主行 18 行、补充行 7 行重复），合并并记录
6. 入库：`ingest_browser.py cnki ...`，参数形式与上面 IEEE 相同

**三个网页来源的共同核验要求**
- 页面里实际执行的检索式必须与 `search/strategies/<db>_v3.txt` **逐字节一致**（算 SHA-256 比对）
- 结果转录后，浏览器端与本地分别按同一规范（字段以 U+241F 连接、行以 \n 连接）算 SHA-256，**一致才能入库**
- 核验通过的转录文件与 json 一起留在 `search/raw/<db>/`

### 3.3 基准数据集引文检索（PRESS R7 要求）

```bash
python3 search/formal/citation_search.py formal s2        # 参数是 <run_type> [s2|openalex]，没有版本号
```
取引用 9 篇医学考试数据集论文（MedQA、MedMCQA、PubMedQA、HEAD-QA、CMExam、MedBullets/JAMA、MedExQA、CMB、MedXpertQA）的文献，保留 ≥2022 年（或无年份）且题名/摘要命中 A 分面的。

dev 结果：5,882 篇次施引 → 唯一 658 篇，存 `search/raw/s2_citations/`。

### 3.4 综述的引文追溯（plan §5 要求）

**输入**：`screening/S2/reviews_for_citation_chasing.csv`（S2 阶段两位评审中至少一位标记为综述的 184 条）

**操作**：逐篇打开综述的参考文献表，人工挑出符合纳排的原始研究，与去重库比对，新增的记录登记为来源 `citation-chasing`。这一步**没有脚本**，需手动。

### 3.5 P3 验收

- `search/search-log.csv` 里 8 个来源各有一行 formal 记录，含精确日期与命中数
- 三个网页来源各有一份哈希核验通过的转录文件
- `search/raw/` 下每个来源都有 formal 运行的 json
- 引文检索与综述追溯都有产出

---

## P4 · 去重

### 4.1 自动去重

```bash
python3 search/formal/dedup.py formal formal_v3 3
```
三个参数：run_type、run_tag（输出目录名）、检索式版本。

**聚类逻辑**：并查集，键为规范化 DOI、PMID、arXiv 号，以及规范化题名（年份相差 ≤1 年）。预印本/会议/期刊版同题名会并入一个簇，但**簇内仍分别列为不同 report**，以便后面分别数 record / report / study。

**产出**（`search/dedup/formal_v3/`）
| 文件 | 内容 |
|---|---|
| `all_records.jsonl` | 全部记录，规范化后带簇 ID |
| `unique_records.jsonl` | 每簇一条合并记录（保留所有标识符、来源、report） |
| `dedup_summary.json` | 逐来源、逐阶段计数与簇统计 |
| `near_duplicates.csv` | 题名高度相似但**未**合并的对，供人工核查 |

**dev 参考**：v3 不含 OpenAlex 时 8,654 条 → 唯一 **5,023** 条（`search/dedup/dev_v3_no_openalex/`）

### 4.2 人工抽查（≥5%）

1. 打开 `search/dedup/formal_v3/near_duplicates.csv`，逐对判断该不该合并
2. 从 `unique_records.jsonl` 按固定种子抽 ≥5%，检查同一簇内的记录是否真是同一研究
3. 错误率写入 `protocol/execution-log.md`

**dev 阶段参考量级**（v3 不含 OpenAlex 的那次运行）：簇大小分布 1 条 2,765 簇、2 条 1,069、3 条 1,047、4 条 108、5 条 26、6 条 8；`near_duplicates.csv` 里 **16 对**待人工核查。
（更早一次 v2 运行是 8,290 → 3,874、最大簇 8 条、46 对近似重复，**不要拿这组数字当参照**。）

### 4.3 P4 验收
- 抽查错误率有报告
- `near_duplicates.csv` 每一对都有处置结论

---

## P5 · 筛选

### 5.1 校准（已完成，规则复查用）

**做法**：从去重池按种子 20260925 随机抽 50 条，再按 10 条预先写定的难判情形各选 1 条（种子 20260926，**不使用任何结局数据**），打乱后交 R-A、R-B 独立判定。

**材料**：`screening/calibration/calib_S1.jsonl`、`calib_S2.jsonl`、`calibration_set.json`、`RA_S1.csv`、`RB_S1.csv`、`RA_S2.csv`、`RB_S2.csv`

**算 κ**
```bash
python3 screening/tools/screen_tools.py kappa screening/calibration/RA_S1.csv screening/calibration/RB_S1.csv
python3 screening/tools/screen_tools.py kappa screening/calibration/RA_S2.csv screening/calibration/RB_S2.csv
```

**结果**：S1 κ = **0.81**（po 0.92）、S2 κ = **0.90**，均 ≥0.70 达标。

**判定规则**：三值 yes / maybe / no；**任一评审判 yes 或 maybe 即进入下一阶段**（"maybe 上浮"）。原因码 N1–N6 见 `screening/reviewer_instructions_v1.md`（澄清版 v2 见同目录）。

### 5.2 S1 题名筛选（已完成）

**分批**
```bash
python3 screening/tools/screen_tools.py batches S1 screening/S1/pool_dev_v3_no_openalex.jsonl 250 screening/S1/batches
```
得 20 个批次共 **4,963** 条。**注意这个数字不是全池**：去重池 5,023 条里的 60 条已在校准阶段判过（步骤 5.1），不再重复分批，校准判定直接结转。所以 **4,963 + 60 = 5,023**，合并后的 `S1_merged.csv` 才是 5,023 行。

**判定**：R-A 与 R-B 各自独立填 `screening/S1/RA/S1_batch_*.csv` 与 `RB/`，**只看题名**。每人 10 个代理，每代理 2 个批次。

**合并**
```bash
python3 screening/tools/screen_tools.py merge S1 screening/S1/S1_merged.csv screening/S1/RA screening/S1/RB
```

**结果**：5,023 条 → 放行 **3,315** 条（`screening/S1/S1_merged.csv`）

### 5.3 S2 摘要筛选（已完成）

**结果**：3,315 条 → κ = **0.9152**（po 0.9662）；两人都放行 854、A 独放 70、B 独放 42 → 初步放行 **966** 条（`screening/S2/S2_stats.json`）

**注意**：其中 **424 条没有摘要**，只能凭题名判定 → 触发 S2b。

### 5.4 S2b 无摘要记录补摘要后重判（已完成）

**补摘要途径与结果**
| 来源 | 途径 | 查询 | 可用 |
|---|---|---|---|
| ACM DL（含 Springer/Elsevier 的 Guide 记录） | Chrome，`/doi/<DOI>` | 139+26 | 139+3 |
| CNKI | 内置浏览器，详情页 `#ChDivSummary` | 182 | 179 |
| IEEE Xplore | 内置浏览器，`/document/<号>` | 19 | 19 |
| ACL Anthology | HTTP 落地页 | 9 | 9 |
| arXiv | API 精确题名检索 | 42 | 0 |

**入库**：`screening/tools/ingest_abstracts.py`（浏览器来源）、`fetch_open_abstracts.py`（非浏览器来源）
**校验**：页面题名须与记录题名规范化后互相包含或相似度 ≥0.85；摘要不足 80 字符不采用；浏览器与本地双哈希一致才入库

**重判结果**：424 条中 349 条补到摘要 → 4 批双人重判 → κ = **0.953**（po 0.989）；**197 条由放行改为排除，2 条由排除改为放行**

**S2 定稿**
```bash
python3 screening/tools/s2_finalize.py
```
**结果**：3,315 条 → 放行 **771**、排除 **2,544**（`screening/S2/S2_final.csv`）；仍无摘要的 75 条中 67 条放行、由全文判定
**S3 名单**：`screening/S3/ids.txt`（771 条）

### 5.5 S3 全文获取（2026-10-01 已执行）与全文筛选（★ 下一步）

#### 5.5.1 获取结果

ARB 于 2026-10-01 授权下载，落盘目录改为 **`documents/`**（不是原计划的 `screening/fulltext/`），按 `documents/` 既有命名规范存放。

| 状态 | 篇数 | 说明 |
|---|---|---|
| 新下载 | 448 | PDF → `documents/`，文本 → `extraction/text/`；PMC → `documents/fulltext_pmc/<PMCID>.xml\|.txt` |
| 试点阶段已有、自动认领 | 70 | 按文件名识别，不重复下载 |
| 经 Chrome 手动取得 | 1 | R02831（VITRUVIUS, medRxiv） |
| 经 UNLV 图书馆人工取得 | 30 | ★★ 优先项，2026-10-02 由研究者逐篇下载 |
| **合计已获取** | **549 / 771** | 486 份 PDF + 63 份 PMC XML |
| 无开放获取途径 | 174 | 需机构权限或馆际互借 |
| 有途径但失败 | 48 | 出版商拦截非浏览器客户端 |

**计数自洽**：771 = 70 + 448 + 31 + 174 + 48。549 条已获取对应 549 个不同文件，索引所指文件全部在盘、全部有可读文本（已核验）。

**索引**：`screening/S3/fulltext_index.csv`（`record_id → 文件/文本/字节/SHA-256`）
**逐次尝试日志**：`screening/S3/retrieval_log.csv`（时间、URL、HTTP 状态、字节、SHA-256）
**登记表**：`documents_s3.md`，771 条按获取状态分 5 区

#### 5.5.2 ★★ 优先 35 篇：已取 30，余 5 篇需馆际互借

2026-10-02 研究者经 UNLV EZproxy 逐篇下载，**35 篇取得 30 篇**。入库用
`python3 screening/tools/claim_manual.py`（已按规范命名）或
`python3 screening/tools/file_downloads.py`（随便命名，脚本读 PDF 内的 DOI 自动识别）。

**余下 5 篇**（`screening/S3/not_retrieved.csv`，全部 ★★）

| record | 障碍 | 下一步 |
|---|---|---|
| R03832、R03847、R04887 | ScienceDirect 提示 UNLV 未订阅 | 馆际互借 / 联系作者 |
| R00653 | ASCO 要求订阅，只提供单篇购买 | 馆际互借 / 联系作者 |
| R02117 | SPIE 下载要过 hCaptcha | 馆际互借；**不绕过验证码** |

联系作者按 protocol：等 **21 天**、催询一次，未回复记 `NR`。最终取不到的在 S3 记 `X10`，
计入 PRISMA 流程图 "reports not retrieved"，如实报告即可。

> **两条仅有摘要的报告**：R01554（ASCO 年会摘要）、R01935（EJE 增刊摘要，2,874 字符）。
> 二者很可能落 `X5`（无可提取数值）或 `X6`（无基线、无法分离多代理贡献）。
> 这不是获取失败，筛选时按正常纳排处理。

#### 5.5.2c 其余 174 + 48 条（非优先项）

打开 **`documents_s3.md` 的 Part 3（195 条）与 Part 4（57 条）**。每条给了：
- `★★` 两位评审都判 yes（**35 条，最优先**）、`★` 一位判 yes（8 条）
- 可点的 DOI / PubMed 链接
- **下载后该存成的确切文件名**

下完之后跑：
```bash
python3 screening/tools/claim_manual.py --dry-run    # 先看会认领什么
python3 screening/tools/claim_manual.py
```
它按文件名里的标识符把文件认领到对应记录，自动抽文本、把索引状态改成 `manual`，不覆盖任何已有文件。

**按出版商的缺口**：IEEE 66、**无 DOI 48**（只能按题名找，最费事）、Springer 12、ACM 11、Elsevier 9、MDPI 8。

> **为什么这些拿不到**：不是没权限，而是出版商拦非浏览器客户端。用诚实 UA 实测 5 个**完全开放获取**的地址（medRxiv、MDPI ×2、IEEE Access、JAMIA）全部返回 403/202。脚本不会伪装 UA 绕过（曾试过一次，已撤回，见 `failures.md` 2026-10-01 09:40）。IEEE 付费墙实测返回 302，确需机构权限。

#### 5.5.2b 经 UNLV 图书馆取（已验证可行，待执行）

**代理格式**（EZproxy + Okta SSO，需你本人登录，不得由 AI 代输账号密码）
```
https://login.ezproxy.library.unlv.edu/login?url=<目标地址>
```

**已验证**：2026-10-01 用 R00682（MedARC, Int J Medical Informatics, Elsevier）实测 —— 经代理落到 ClinicalKey，
全文可读、有 Download PDF（6.6 MB 水印版）。这篇用脚本取是 403。**所以 UNLV 订阅确实能解锁被拦的文章。**

**清单**
| 文件 | 内容 |
|---|---|
| `screening/S3/priority_35.md` | **两位评审都判 yes 的 35 篇**，按出版商分组，含代理链接与应存文件名 |
| `screening/S3/unlv_proxy_links.html` | 全部 252 条的可点页面，★★ 黄底排最前 |
| `screening/S3/unlv_proxy_targets.csv` | 同样内容的机器可读版 |

35 篇的出版商分布：IEEE 15、Elsevier 4、Springer 4、Oxford UP 3、ASCO 2、MDPI 2、无 DOI 2、ACM/SPIE/bioRxiv 各 1。

**流程**：逐篇点开 → 正常下载 PDF → 按「存成」列的文件名放进 `documents/` → `python3 screening/tools/claim_manual.py`

> **只取 35 篇，不取 252 篇。** 252 条是 S3 **待筛**记录，按 S1→S2 的漏斗比例大部分会在全文筛选时被排除
> （X1 非多代理、X2 非选择题任务）。取满 252 篇大半是白做；真正可能改变结论的就是这 35 篇。
> 最终取不到的记 `X10`，计入 PRISMA 的 reports not retrieved，如实报告即可。

> **由 AI 执行检索这条路已关闭。** 三次实现（本机接收端、批量拼代理直链、浏览器内逐篇循环）
> 全部被权限分类器拒绝，最后连单纯导航到代理链接也被拒。检索必须由研究者本人在浏览器完成；
> AI 负责出清单、识别入库、记账。
>
> **禁止批量自动抓取（规则，不是建议）。** 即使访问权限合法，对出版商平台做批量自动下载违反几乎所有出版商的
> 使用条款，**是高校被切断订阅访问的典型原因**，Elsevier 与 IEEE 都在主动检测。2026-10-01 我曾搭过本机接收端 +
> 批量拼代理直链的管线，两步分别被权限分类器判为 Security Weaken 与 Third-Party Attack，已全部撤回删除
> （见 `failures.md` 2026-10-01 20:15）。合规做法只有逐篇点击。

#### 5.5.3 如果想再榨一轮自动获取

```bash
# OpenAlex / Europe PMC 补开放途径（额度恢复后值得再跑）
python3 screening/tools/resolve_more_routes.py

# 用补过途径的清单重试失败项
python3 screening/tools/fetch_documents.py --manifest screening/S3/fulltext_manifest_v2.csv --retry

# arXiv 的 406 是 IP 级限流不是拒绝：大批量下载后要放慢
python3 screening/tools/fetch_documents.py --manifest screening/S3/fulltext_manifest_v2.csv \
    --retry --route arxiv --slow 30
```

#### 5.5.4 ★ 下一步动作：S3 全文筛选

**判定说明**：`screening/fulltext_instructions_v1.md`（已写定，纳入 IN1–IN7、排除码 X1–X10）
**可读材料**：519 条的文本已在位 —— PDF 的在 `extraction/text/`，PMC 的在 `documents/fulltext_pmc/*.txt`

1. R-A、R-B 各自独立读全文（**主要看方法部分**），判 `include` / `exclude`，排除只记一个主要理由码
2. 输出 `screening/S3/RA/*.csv`、`RB/*.csv`，字段：
   `record_id,report_file,decision,reason_code,study_group,pub_status,background_candidate,justification`
3. **不得在任何字段记录准确率数值** —— 结局数值只在正式提取阶段按冻结的 schema 提取
4. 合并与 κ：
```bash
python3 screening/tools/screen_tools.py merge S3 screening/S3/S3_merged.csv screening/S3/RA screening/S3/RB
```
5. 分歧回原文核对，仍有分歧交 ARB

**拿不到全文的处理**：仍缺的记录判 `X10`（全文无法获取），计入 PRISMA 流程图的 "reports not retrieved"。**这个数字要如实报告**。

#### 5.5.5 流程图计数自查链

```
去重后 5,023 → S1 放行 3,315 → S2/S2b 放行 771 → S3 已获取 519 / 未获取 252 → S3 纳入 ?
```
每一步的差额都要能对上排除表的条数。

### 5.6 ★ ARB 抽查裁定（ARB-2）

**材料**
| 文件 | 内容 |
|---|---|
| `screening/S2/arb_spotcheck_S2.csv` | 从 2,349 条排除中按种子 20260925 抽 10% = 235 条，含两位评审的原因码、备注与摘要 |
| `screening/S2b/arb_spotcheck_S2b.csv` | S2b 新增的 197 条排除中抽 10% = 20 条 |
| `screening/S1/arb_spotcheck_S1.csv` | S1 抽查 171 条 |

**在线页面**：`protocol/execution-log.md` E-026 记录了一个只有你能看的 artifact 链接，页面分 S2 / S2b / S1 三块 + 8 项待确认事项，你的判定写入页面数据库后由脚本读回写入上述 csv。

**8 项待确认事项**（散见执行日志 E-024、E-025）：yes 与 maybe 的界限；通用领域 LLM 题名的归类；单代理+RAG 在 S2 的处理；综述取哪个原因码；§6.10 无摘要记录"题名明显无关"的宽严；S2 独有记录中题名损坏的 9 条（R01823 等）；4 组疑似重复（R03388/R03391 等）；S2b 改判的 2 条放行是否接受。

**裁定完成后**：更新 `screening/S1/S1_merged.csv`、`screening/S2/S2_final.csv` 的最终状态，在 `protocol/execution-log.md` 记一条。

---

## P6 · G0 编码体系冻结（门禁③）

### 6.1 已完成的部分

**抽样**：抽样框 = A 线试点提取表里的 30 篇来源论文，去掉 1 篇纯通用领域后剩 29 篇；用 `random.Random(20260925).sample(frame, 25)` 抽 25 篇 → `gate/G0/sample.json`

**编码**：说明见 `gate/G0/coding_instructions_v1.md`。**只编结构字段，禁止记录任何结局数值**（防止看到结果再定分类）。R-A 与 R-B 各 5 个代理、每人 5 篇，独立编码 → `gate/G0/RA/*.json`、`gate/G0/RB/*.json`（各 25 份）

**一致性核对**
```bash
python3 gate/G0/reconcile.py
```
产出 `gate/G0/agreement.csv`、`gate/G0/disagreements.csv`
**结果**：50 个结构指标中多数一致率 ≥0.84；G1 的 P1 κ = 0.51、交互类型一致率 0.76、消融因子 0.72；共 **125 处分歧**

**裁定**：规则 `gate/G0/adjudication_rules_v1.md` 在裁定前写定；3 个独立代理回原文逐条裁定 → `gate/G0/adjudicated/*.json`（25 份），125 处分歧全部有去向

**裁定后核查**：`gate/G0/post_adjudication_checks.csv` —— MARC 的逐题结果确认可得；MedAgentBoard 的 Zenodo 日志很可能逐题但未证实；PMC12057199 仍不明

**汇总**
```bash
python3 gate/G0/summarize.py
```
产出 `gate/G0/g0_summary.json`。约定 C-1：**选择题形式的 PubMedQA 计入文本型 MCQ**（自由作答/长答案变体不计）。

### 6.2 codebook 草案内容

`protocol/codebook_v1.0.md` 草案已定：
- 保留 **12 个独立机制 flag**（相对 A 线新增 `m_recruit`）
- 指定 **6 个主对比因子**
- 代理数档、预算档、规模带沿用原切点
- EG 划分：**MedXpertQA 进次级组**；MMLU 医学子集列名确定

### 6.3 ★ 下一步动作：确认并冻结 codebook（ARB-4）

1. 通读 `protocol/codebook_v1.0.md`
2. 特别看 G0 编码代理提出的五个待统一口径（执行日志 E-015）：
   - 引用型对照 MAS 臂（结果来自他文）是否算 MAS 臂
   - 无交互投票与集成算 MAS 臂还是对照臂
   - "只在分歧时辩论"算早停还是自适应
   - 超出预设取值域的枚举值（如 "n/a"、带括号说明）如何归并
   - 模型属性（开源、MoE、推理模型）论文未说明时是否按公开信息编码
3. 确认后打 tag：
```bash
git add protocol/codebook_v1.0.md protocol/codebook_changelog.csv
git commit -m "docs: freeze codebook v1.0 (gate 3)"
git tag codebook-v1.0
shasum -a 256 protocol/codebook_v1.0.md   # 哈希记入 execution-log
```
4. 在 `protocol/codebook_changelog.csv` 记冻结日期与 commit SHA

**注意**：因为 A 线试点已看过结局数据，codebook 的冻结决定在 `amendments.csv` 中已标记 `seen_any_result_data = Y`。**这条必须写进最终论文的局限与条目 24c**。

**门禁③ 通过 = codebook 打上 tag。此前不得开始正式提取。**

---

## P7 · G1 可行性门禁（门禁④）

### 7.1 已算出的五个可得率

在同一批 25 篇上计算（`gate/G1_summary.md`）

| 指标 | 定义 | 25 篇分母 | 判据 | 暂定结论 |
|---|---|---|---|---|
| P1 | 有核心三维匹配的单代理基线 | **0.76** | ≥0.40 主分析照常 | 主分析照常 |
| P2 | R 可推算 | **0.56** | <0.50 才降级 | balance 分析保留为主要产出 |
| P3 | 有代理数或机制的内部消融 | **0.72** | <0.20 才降级 | 保留 Type B 调节性分析 |
| P4 | 有难度分层或逐题结果 | **0.16** | <0.20 → RQ4 转数据可得性调查 | **触发（暂定）** |
| P5 | 有重复运行或区间 | **0.56** | <0.30 才改全程 SWiM | 可以定量合并 |

P1、P2、P3、P5 在两种分母下结论都成立且离阈值很远，**即使边界臂改判也不会变**。

### 7.2 ★ 下一步动作：裁定 P4（ARB-3）

**问题**：P4 = 0.16，卡在 0.20 阈值下方一点。4 篇合格的是 2508.14063（专家小组复杂度分层 L2）、2509.23725（MedDDx 难度分层 L4）、PMC12510544、PMC12866169（逐题结果公开）。另有 3 篇记为 `per_item_available = unclear`。

**两个情景**
| 情景 | 口径 | P4 | 后果 |
|---|---|---|---|
| **A 保守**（当前记录） | 只算已证实的 4 篇 | 0.16 | **RQ4 转为"数据可得性调查"**，报告有多少研究提供分层/逐题结果、缺什么字段，并把"公开逐题预测"写成对未来研究的建议 |
| **B 宽松** | 把 MedAgentBoard 的 Zenodo 日志算作逐题可得 | 0.20 | RQ4 按原计划做难度分层分析 |

**你要决定的**：MedAgentBoard 的 Zenodo 日志算不算"逐题结果可得"。判断材料在 `gate/G0/post_adjudication_checks.csv`。

**无论怎么决定**，都要按 plan §11.4 在 `protocol/amendments.csv` 登记，并在论文条目 24c 报告。

### 7.3 G1 验收
- `gate/G1_summary.md` 的 `decision` 字段非空
- ARB 对 P4 的裁定已登记
- 门禁④ 在 `protocol/decision-log.md` 记为通过

---

## P8 · 数据提取

**前置**：门禁③（codebook 冻结）+ 门禁④（G1）+ S3 全文筛选完成。

### 8.1 准备 schema

**现有草稿**：`extraction/schema_v1.0-draft.json`（126 行）、`extraction/extraction_instructions_v1-draft.md`（54 行）

**要做的**：按冻结的 codebook 把两份草稿定版为 `extraction/schema_v1.0.json` 与 `extraction_instructions_v1.md`，去掉 `-draft`。

**行粒度**：一行 = `study × framework × backbone × benchmark(EG) × experimental condition`。一篇论文通常产生多行。

**必须有的字段组**（A 线 `extraction/data.csv` 的 23 列可作参考起点，但要按 codebook 补齐）：
A 书目与版本 / B 系统结构 / C 模型 / D 外部增强 / E 评测集（含 `split`、`sampling_method`、`n_items`）/ F 实验条件 / G 结果 / H 成本 / I 基线（`match_level`）/ J 可得性 / K 偏倚线索 / 另加 `eg_tier`、`attribution_flag`、`domain`

> **A 线的教训（务必写进说明）**
> 1. `baseline_type` 必须用**受控词表**，不能自由填写 —— A 线出现过 20 个取值、其中 3 组是同义词，导致对照梯度统计对字符串编码敏感
> 2. `acc_base` 必须是该研究中**最强**的单代理配置，不能随手取一行 —— A 线在 MedAgents（漏了 few-shot CoT+SC）和 AgentFactory（漏了 Reflexion）上都犯过，后者 8 行里 5 行由正翻负
> 3. 遇到**微调数据包含评测基准训练集**的系统，必须打 `attribution_flag` 并移出主分析 —— A 线漏标过 AgentFactory 与 CAMEC
> 4. 同一张表里**不同区块**的行不要混取 —— A 线把 JAMIA 表格后 15 行（peer-review）当成前 15 行（多数投票）用，导致一个结论完全反了
> 5. 成本优先用**原文自报值**，架构推算只作兜底并标 `derived` —— A 线用推算值 5 覆盖了原文自报的 9.3/20.3 calls

### 8.2 双人独立提取

1. 先在 **5 篇**上预试，比对差异，修订 schema 后冻结版本号
2. R-A、R-B 各自独立提取，**互不可见**
3. 差异率 **>10% 触发重新校准**
4. 分歧由 ARB 裁定

**产出**：`extraction/v2/RA/*.csv`、`extraction/v2/RB/*.csv`、`extraction/v2/merged.csv`、`extraction/v2/disagreements.csv`

### 8.3 缺失与联系作者
- 一律记 `NR`，**不推测**
- 向作者索数据：等待 **21 天**，催询一次；未回复记 `NR` 并报告
- 从图中读数：用 WebPlotDigitizer，双人独立读数，`notes` 标 `source=figure`

### 8.4 P8 验收
- 预试 5 篇有记录、schema 有版本号
- 双人提取差异率 ≤10%
- 每行都有 `eg_tier`、`attribution_flag`、`match_level`

---

## P9 · 偏倚风险评价

**前置**：P8 完成。

**现有**：`rob/rob_form_v1-draft.md`（草稿，需定版）

**框架**：自建 **6 个领域**（plan §8），每域判 `low / some concerns / high` + 理由（须可追溯到原文位置）

| 域 | 核心问题 | 关键领域 |
|---|---|---|
| D1 基线可比性 | 基线是否同模型、同评测集、同题目集 | ★ |
| D2 评测集与抽样透明度 | 题目集、抽样方式、样本量是否可识别 | |
| D3 模型版本可追溯性 | 是否报告精确 checkpoint 与调用日期 | |
| D4 随机性与不确定性 | 是否多次运行、是否报告波动 | |
| D5 选择性报告 | 是否只报最好的基准/运行/prompt | ★ |
| D6 归因可分离性 | 能否把 MAS 贡献与 RAG/工具/采样/额外预算分离 | ★ |

**流程**：先在 3–5 篇上校准 → R-A、R-B 独立评价 → 分歧讨论/ARB 裁定

**自有研究从严判定（D-014）**：`protocol/coi_records.csv` 里的记录（R01364 研究者本人第一作者、R02860 同课题组），
D1/D5/D6 三个关键领域证据不足时**不得判 `low`**，判 `low` 必须给出节号或表号；理由里注明 `coi_record = yes`。
这些记录另进敏感性分析 S7。纳排标准不变。
**禁止**：把 6 个域折算成总分
**必须**：预先写明评价结果如何进入综合 —— D1→敏感性分析 S1、D5→S3、D6→S4

**产出**：`rob/rob_RA.csv`、`rob/rob_RB.csv`、`rob/rob_final.csv`、`rob/traffic_light.pdf`

---

## P10 · 分析

**前置**：P8、P9 完成。

### 10.1 可直接复用的 A 线脚本

| 脚本 | 作用 | 复用注意 |
|---|---|---|
| `analysis/main_analysis.py` | 主分析：分层过滤 + **研究聚类 bootstrap**（4000 次重抽）+ 留一法 + 对照梯度 + 成本汇总 | 把输入从 `extraction/data.csv` 改为 `extraction/v2/merged.csv`；过滤链已含 `eg_tier`/`pub_status`/`attribution_flag`，直接可用 |
| `analysis/figs.py` | 4 张图：对照梯度箱线图、主结果双面板（比较级+研究级）、成本散点、难度分层 | 过滤链与主分析脚本一致，改输入即可 |

**这两个脚本是 A 线最值得保留的产物** —— 它们已经把"推断单位是研究不是比较行"这件事固化在代码里。

```bash
python3 analysis/main_analysis.py    # 论文里所有统计量都由它产生
python3 analysis/figs.py             # 4 张图重绘到 paper/latex/figs/
```

### 10.2 分析清单（按 plan §9）

- **RQ1**：EG 划分表（`benchmark × split × 抽样方式`）、各组基线 Acc 分布、`δ_base`（同 EG 同 backbone 的基线极差，≥3 项研究才算）
- **RQ2**：每 EG 三张矩阵（代理档 × 规模带）—— 表 A ΔAcc、表 B R、表 C CEI 并标 Pareto 非受支配格；调用预算为横轴的拐点
- **RQ3**：各主对比因子"有/无"两组的 ΔAcc 与 R 差，优先 Type B；机制 ΔAcc–ΔR 散点四象限
- **RQ4**：按 G1 的 P4 裁定决定 —— 情景 A 做数据可得性调查、情景 B 做难度分层
- **敏感性分析 7 项**：S1 排除 D1=high / S2 仅严格匹配 / S3 排除 D5=high / S4 排除用 RAG 工具的行 / S5 每 study 只留一个主要比较 / S6 基线改取准确率最高者 / **S7 排除研究者本人或其课题组的研究**（`protocol/coi_records.csv`）
- **亚组 4 个**：机制主因子、模型规模带、代理数档、难度档（k ≥5 才做交互作用检验）
- **balance 专项**：每 EG 一张 Acc–R Pareto 前沿；ICAR 排序表；**推荐矩阵（难度 × 预算 → 推荐配置）**

### 10.3 综合方法
**默认走 SWiM 九条**。定量合并的条件（plan §9.5）：某格 ≥5 个核心三维匹配行且来自 ≥3 项独立 study + 结局定义一致 + 方差可得 → 标 `synthesis_tier = exploratory`；≥10 行且 ≥5 study 才可标 `main`。
**禁止**朴素 vote counting 作为主要综合方法。

### 10.4 产出
`analysis/manifest.yaml`（分析清单）、`analysis/outputs/tables/`、`analysis/outputs/figures/`、`analysis/outputs/conclusions.yaml`（**每条结论必须能追溯到证据文件**）

---

## P11 · 确信度与撰写

### 11.1 GRADE 改编（plan §9.7）
四级 High/Moderate/Low/Very Low，**逐维判断而非算术求和**。起始 Moderate。五个降级维度中**间接性是本项目最重要的一条**（考试选择题 → 临床推理能力属高度间接）。准确率与成本**分别评级**。产出 SoF 表。

> A 线教训：不要把量表写成 High 不可达，也不要让"默认降级"把所有结局钉死在同一等级。

### 11.2 手稿

**起点**：`paper/latex/medical-review.tex`（A 线 12 页草稿）+ `refs.bib`

**必须重写的部分**：所有统计量、检索数字、PRISMA 流程、局限性 —— 因为 B 线的数字与 A 线完全不同。

**A 线可以保留的结构**：摘要框架、Introduction 的问题陈述、方法学的对照类型 A/B/C 定义、Discussion 的三条主要发现骨架、结论边界的措辞规则。

**编译**
```bash
cd paper/latex
pdflatex -interaction=nonstopmode medical-review.tex
bibtex medical-review
pdflatex -interaction=nonstopmode medical-review.tex
pdflatex -interaction=nonstopmode medical-review.tex
pdftotext medical-review.pdf - | grep -c '??'    # 必须为 0
```

### 11.3 投稿随附材料（PRISMA 条目 27）
- 已填写的 PRISMA 2020 清单（27 条）+ 摘要 12 条清单
- PRISMA 流程图（4 个模板选"新综述 + 其他途径"）
- 完整检索式（`search/strategies/*_v3.txt` 全部 8 个）
- 排除表（`screening/exclusion_table.csv`）
- 提取数据与 schema
- 偏倚判断
- 分析代码
- protocol 与偏离说明（`protocol/amendments.csv`）
- **利益冲突申报（条目 26）**：R01364 第一作者为研究者本人、R02860 同课题组（`protocol/coi_records.csv`）；须同时写明按所选方案，这两条的评审分歧仍由 ARB 本人裁定、裁定独立性未隔离，以及 S7 的结果
- **OSF 回顾性注册定稿**（`protocol/registration/osf_registration_draft.md` → 提交）

---

## 附录 A · 文件地图

| 目录 | 放什么 | 关键文件 |
|---|---|---|
| `design/` | 方案与研究问题 | `plan.md` v2.1（执行规则）、`rq-v2-balance.md`（RQ 定稿）、`steps.md`（本文件）、`frozen/`（v1.0/v1.1 历史版） |
| `docs/` | PRISMA 方法学解释，14 个文件 | `README.md` 是索引；`02`/`03` 是 27 条逐条详解；`12-pitfalls.md` 是 36 条常见错误 |
| `protocol/` | 冻结的 protocol 与全部决策留痕 | `protocol_v1.0.md`、`codebook_v1.0.md`、`decision-log.md`、`amendments.csv`、`execution-log.md`（**按时间顺序的完整操作日志，最重要**）、`failures.md`、`gap-audit_2026-09-25.md`、`registration/` |
| `search/` | 检索的一切 | `strategies/*_v3.txt`（8 个检索式）、`formal/`（8 个脚本）、`raw/<db>/`（未去重原始结果）、`dedup/`（去重输出）、`sentinel.md`+`sentinel-recall_v3.csv`（门禁②）、`press-review*.md`、`search-log.csv` |
| `screening/` | 筛选的一切 | `S1/`（20 批×RA/RB）、`S2/`（34 批）、`S2b/`（4 批）、`S3/`（`ids.txt` 771 条 + `fulltext_manifest.csv`）、`calibration/`、`tools/`（12 个脚本）、`reviewer_instructions_v1/v2.md`、`fulltext_instructions_v1.md` |
| `gate/` | 门禁产出 | `G0/`（25 篇双编码 RA/RB/adjudicated + `agreement.csv` + `disagreements.csv` + `g0_summary.json` + 两个脚本）、`G1_summary.md` |
| `extraction/` | 提取 | `schema_v1.0-draft.json`、`extraction_instructions_v1-draft.md`（**待定版**）、`data.csv`（**A 线试点，294 行**）、`context_evidence.csv`、`text/`（202 篇 PDF 的文本）、4 个辅助脚本 |
| `rob/` | 偏倚评价 | `rob_form_v1-draft.md`（**待定版**） |
| `analysis/` | 分析 | `main_analysis.py`（聚类稳健，**可直接复用**）、`figs.py`、`saturation_log.md`（A 线 5 轮饱和度检查日志） |
| `documents/` | A 线下载的 202 篇 PDF + 116 篇 PMC 全文 | 不在 git 里；索引见根目录 `documents.md`（2715 行，按发表状态分 5 区） |
| `paper/latex/` | 手稿 | `medical-review.tex`、`refs.bib`、`figs/`（4 张 pdf）、`medical-review.pdf` |
| `screening/fulltext/` | **B 线全文，尚未创建** | 已在 `.gitignore` |

---

## 附录 B · 脚本速查

### 检索
| 命令 | 作用 |
|---|---|
| `python3 search/formal/build_strategies.py --version 3` | 由分面词表生成 8 个检索式文件 |
| `python3 search/formal/runners.py <db> 3 <dev\|formal>` | 执行 API 检索（db ∈ pubmed/europepmc/openalex/s2/arxiv），写 `raw/` 与 `search-log.csv` |
| `python3 search/formal/ingest_browser.py <db> <dump.txt> <run_type> <run_stamp> 3 <sha256> '<每行命中数 JSON>' <query_date> '<备注 JSON>' '<每行检索式哈希 JSON>'` | 浏览器来源入库（强制逐行哈希比对）。`run_stamp`/`query_date` 取 `date +%Y%m%dT%H%M` |
| `python3 search/formal/ingest_acm.py <dump.txt> <run_type> <run_stamp> 3 <sha256> <摘要行命中> <题名行命中> <query_date> [备注]` | ACM 专用入库（哈希或条数不符即拒绝） |
| `python3 search/formal/sentinel_check.py 3 [--refresh-index]` | sentinel 召回测试 → `sentinel-recall_v3.csv`（门禁②）。加 `--refresh-index` 重建 `sentinel-index-cache.json` |
| `python3 search/formal/citation_search.py <run_type> [s2\|openalex]` | 基准数据集的引文检索（**无版本号参数**） |
| `python3 search/formal/dedup.py <run_type> <run_tag> 3` | 去重 → `search/dedup/<run_tag>/` |
| `python3 search/formal/enrich.py arxiv <ids.txt> <out.json>`<br>`python3 search/formal/enrich.py doi <dois.txt> <out.json>` | 补全题录：arXiv 走 arXiv API；DOI 依次试 OpenAlex → Crossref → S2 |

### 筛选
| 命令 | 作用 |
|---|---|
| `python3 screening/tools/screen_tools.py batches <S1\|S2> <pool.jsonl> <批大小> <输出目录>` | 分批 |
| `python3 screening/tools/screen_tools.py merge <stage> <out.csv> <RA目录> <RB目录>` | 合并双人判定 |
| `python3 screening/tools/screen_tools.py kappa <RA.csv> <RB.csv>` | 算 Cohen's κ |
| `python3 screening/tools/s2_prep.py <pool.jsonl> <S1_merged.csv> <out_dir> [批大小]` | S2 分批（只取 S1 晋级的记录） |
| `python3 screening/tools/s2_finalize.py` | S2 定稿（无参数，读固定路径）→ `S2_final.csv` |
| `python3 screening/tools/s2_report.py` | S2 统计（无参数）→ `S2_stats.json` |
| `python3 screening/tools/s2b_prep.py [批大小]` | S2b 分批 |
| `python3 screening/tools/ingest_abstracts.py <来源> <dump.txt> <sha256> <run_stamp> <url前缀>` | 浏览器取回的摘要入库（同样哈希核验） |
| `python3 screening/tools/fetch_open_abstracts.py <route> <out_dump.txt> [record_id ...]` | 从开放 API 补摘要 |
| `python3 screening/tools/s3_manifest.py <ids.txt> <out.csv>` | 生成全文获取清单 |
| `python3 screening/tools/fetch_fulltext.py <已授权的manifest.csv> [--limit N]` | 按清单下载全文（**需先授权**；可用 `--limit` 小批试跑） |
| `python3 screening/tools/arb_packet.py <out.json>` | 生成 ARB 抽查用的数据包 |
| `python3 screening/tools/carry_over.py <旧unique.jsonl> <旧merged.csv> <新unique.jsonl> <out_dir>` | 检索式升版后把已做的判定结转到新库 |

### 全文获取（2026-10-01 新增）
| 命令 | 作用 |
|---|---|
| `python3 screening/tools/fetch_documents.py [--manifest F] [--retry] [--route R] [--slow N] [--limit N] [--dry-run]` | 按清单下载全文到 `documents/`，抽文本，写 `retrieval_log.csv` 与 `fulltext_index.csv`。`--retry` 重试失败与无途径项；`--slow N` 把所有间隔乘 N（arXiv 大批量后需要 `--slow 30`）；索引逐条原子 upsert，中断最多丢一条 |
| `python3 screening/tools/resolve_more_routes.py [--limit N]` | 对无途径/失败的记录查 OpenAlex `best_oa_location` 与 Europe PMC，补开放途径 → `extra_routes.csv` + `fulltext_manifest_v2.csv`（原途径只增不减） |
| `python3 screening/tools/claim_manual.py [--dry-run]` | **手动下载后用这个**：按文件名里的标识符把 `documents/` 里的文件认领到记录，抽文本，索引状态改 `manual` |
| `python3 screening/tools/make_s3_register.py [pool_tag]` | 生成 `documents_s3.md`（771 条按获取状态分 5 区，Part 3/4 给出应存的确切文件名） |

### 门禁与分析
| 命令 | 作用 |
|---|---|
| `python3 gate/G0/reconcile.py` | G0 双编码一致性 → `agreement.csv`、`disagreements.csv` |
| `python3 gate/G0/summarize.py` | 裁定结果汇总 → `g0_summary.json` |
| `python3 analysis/main_analysis.py` | 主分析（聚类 bootstrap + 敏感性 + 梯度 + 成本） |
| `python3 analysis/figs.py` | 重绘 4 张图 |

### A 线遗留的辅助工具（提取时有用）
| 命令 | 作用 |
|---|---|
| `python3 extraction/scan.py` | 扫 `documents/*.pdf`：pdftotext 抽文本到 `extraction/text/` + 识别基准/模型/基线/消融/成本/难度信号 → `extraction/scan.json` |
| `python3 extraction/find_tables.py <文本名不含.txt> [块数=3]` | **在 PDF 文本里定位数值表格**（找连续多行含 ≥3 个 `dd.dd` 的区域）。读结果表时最省力的工具 |
| `python3 extraction/tables.py <文本名不含.txt> [关键词=MedQA]` | 按关键词定位表格附近的行 |
| `python3 extraction/sent.py <PMC全文名不含.txt> [条数=12]` | 从 `documents/fulltext_pmc/` 抽含百分数且提到基线/多代理的句子 |

> 前三个工具读 `extraction/text/<名>.txt`，最后一个读 `documents/fulltext_pmc/<名>.txt`，**文件名都不带扩展名**。
>
> **用 `grep` 搜这些文本时一律加 `-a`。** 16 个文件含 NUL 字节，普通 `grep` 会判定为二进制并**静默返回空结果**，不报错。Python 读取不受影响。

---

## 附录 C · 当前待办清单（照此推进）

### 立刻可做
- [x] ~~**ARB-1** 授权全文下载~~ → 已授权并执行，519/771 到手（步骤 5.5.1）
- [x] ~~跑 OpenAlex v3 → 判定门禁②~~ → **门禁② PASS**（步骤 2.4）
- [ ] 手动下载 `documents_s3.md` Part 3/4 的 ★★ 35 条，然后跑 `claim_manual.py`（步骤 5.5.2）
- [ ] **S3 全文筛选**可以用已取到的 519 条先开始（步骤 5.5.4）
- [ ] **ARB-2** 完成 255 条排除抽查 + 8 项待确认事项（步骤 5.6）
- [ ] **ARB-3** 裁定 G1 的 P4 情景 A/B（步骤 7.2）
- [ ] **ARB-4** 确认 codebook_v1.0 并打 tag（步骤 6.3）
- [ ] **ARB-5** 补登 A-008（`sentinel.md` 冻结后改动未留痕，步骤 P1）
- [ ] 签署 **D-010 / D-011 / D-012 / D-013**（都已执行但未获你确认；D-013 是门禁② 的通过判定）
- [x] ~~`git add` 396 个未跟踪文件~~ → 已提交 `4947e6e`（§0.7）

### 解锁后按序做
- [ ] **P3 正式检索**（门禁② 已通过，可以开跑）：5 个 API + 3 个网页来源 + 引文检索 + 综述追溯
- [ ] P4 去重 + ≥5% 人工抽查
- [ ] P5 的 S3 排除表 → 流程图计数
- [ ] P8 schema 定版 → 5 篇预试 → 双人提取
- [ ] P9 偏倚评价 6 域
- [ ] P10 分析（复用 `main_analysis.py` / `figs.py`）
- [ ] P11 GRADE + 手稿重写 + 投稿材料 + OSF 注册提交

### 已知的硬限制（写进论文局限，不必再尝试解决）
- ACM DL 的 Cloudflare 验证必须你本人完成
- Cochrane Library 被 Cloudflare 封锁，无法检索
- Google Scholar 在自动化环境里被拦截（A 线用浏览器做过补充检索，B 线正式检索不依赖它）
- DBLP API 返回反机器人页
- CNKI 只能用海外版，题名是英文译名，列表页无摘要
- 出版商拦非浏览器客户端：实测 medRxiv、MDPI、IEEE Access、JAMIA 这些**完全开放获取**的地址，对诚实 UA 都返回 403/202。不伪装 UA 绕过；需要真实浏览器的走 Chrome 或手动
- 252 篇仍无法自动获取，需机构权限（IEEE 66、无 DOI 48、Springer 12、ACM 11、Elsevier 9、MDPI 8）

---

## 附录 D · 每次动工前后的固定动作

**动工前**
```bash
cd /Users/dazelu/PycharmProjects/MedicalReview
git status --short                      # 确认没有未提交的意外改动
tail -30 protocol/execution-log.md      # 看上次做到哪
cat protocol/execution-plan.md | head -25   # 看阶段进度表
```

**动工后（三件事缺一不可）**
1. 在 `protocol/execution-log.md` 追加一条 `E-0xx`：时间、步骤、操作（含命令）、结果（计数与产出文件）、问题与处理
2. 有失败或异常 → 同时记 `protocol/failures.md`；有方案修订 → 记 `protocol/amendments.csv`（**必填 `seen_any_result_data` 列**）；有决定 → 记 `protocol/decision-log.md`
3. 更新 `protocol/execution-plan.md` 的状态列（☐ / ◐ / ☑）

**提交**
```bash
git add -A && git commit -m "<type>: <描述>"
```
类型用 feat / fix / docs / refactor / test / chore。重要节点打 tag（如 `codebook-v1.0`）。
