# UNLV 补充来源检索（2026-10-17）

## 授权与范围

研究者本轮明确要求经 UNLV 官方渠道检索此前未检索的来源，并由独立 agent 确认行为正确性，最终提交检索结果表。本次恢复 Embase、Scopus、Web of Science、SinoMed；补查原方案中受阻的 Cochrane Library。

此项前瞻修订取代 D-005 / A-004 对上述四库“不检索”的执行安排；旧运行、筛选及提取文件保留原样。研究团队已经接触既有结局数据，本次改变来源范围的依据是研究者要求及机构入口重新核实，不是任何效应的方向或大小。

## 检索方法

- 沿用 v3 / A-006 的概念与同义词：主行 A AND B AND C；补充行 A_core AND C_core；逐库取并集。
- 起点为 2022-01-01，不在检索端限制语言、文献类型、开放获取、人体研究或成本。若界面只能按刊年限制，须记录差异；保留当前已经索引的未来刊年记录，在筛选时核实首次公开日期。
- 新平台采用原 v3 词表的语法翻译；Emtree、SinoMed 主题词或自动映射只有在实际界面核实后才作为执行策略的一部分。尚未获得平台接受与核查的文件标为候选，不能称为已执行。
- WoS 须记具体数据库和索引；Embase 须记平台及 MEDLINE 混搜情况；SinoMed 须记具体子库。UNLV 目录收录或 EZproxy 全文成功均不单独证明当前数据库检索权限。
- 各行命中数、并集数、导出数及相对既有池的新增数分别记录。认证失败、访问受阻、未运行全部记为相应状态，数值留空，不能当作零命中。
- 原始导出与界面证据保存在本目录；新记录后续进入独立双评审筛选。本轮补检不代表此前所有来源已统一更新至本日。

## 独立核查

独立 AI agent `search_confirm` 对方案一致性、平台语法、字段、限制、主/补充行、证据、完整导出与计数对账进行核查。执行前标准在 `search/audit/unlv_supplement_2026-10-17/confirm_criteria.md`。这不是人工信息专家评议。

## 当前阶段

已核实 UNLV 目录列有 Embase、Scopus、Web of Science、Cochrane Library；SinoMed 名称查询为目录零匹配，不能据此断言没有任何机构访问渠道。订阅库的安全代理入口转到 ACE/Okta 登录页，等待研究者完成登录。SinoMed 官方 CBM 界面可打开，但单词权限探测提交后转到登录页；这不是正式策略检索，也不是零结果。

## 执行结果（2026-12-06）

检索由研究者本人在 Chrome 完成机构登录后，AI 经 Claude in Chrome 键入策略文件中的 QUERY_MAIN / QUERY_SUPPL 原文；每条提交前在页面内核对文本 SHA-256 与文件行一致。时间为 PST（America/Los_Angeles）。策略文件头部仍写 "candidate, NOT executed"，未改动，以保持文件 SHA-256 与运行记录一致；执行状态以本节和 `search/search-log.csv`（run_type = `supplement`）为准。

| 库 | 状态 | 入口 / 平台与范围 | 时间 | 日期限制 | 主行 | 补充行 | 并集 | 导出 | 相对已筛池新增 | 证据 |
|---|---|---|---|---|---|---|---|---|---|---|
| Embase | 完成 | Embase.com，UNLV EZproxy 机构访问；四项 mapping 关闭；未限来源集合（含 MEDLINE 收录记录） | 11:55 | `[2022-2027]/py` | 1,550 | 144 | 1,574 | 1,574（文章 1,519 + 临床试验 55） | 490 簇（其中 91 仅见于 OpenAlex v3） | `evidence/embase_history_20261206.txt` |
| Scopus | 完成，导出差 12 | www.scopus.com，UNLV 机构授权 + 研究者本人 Elsevier 登录；Documents 标签 | 12:15 | `PUBYEAR > 2021` | 2,678 | 398 | 2,734 | **2,722** | 928 簇（166） | `evidence/scopus_run_20261206.txt` |
| Web of Science | 完成 | Core Collection，10 个索引全选，UNLV EZproxy；`TS=` | 12:20 | `PY=(2022-2027)` | 1,642 | 226 | 1,676 | 1,676（两段） | 324 簇（93） | `evidence/wos_run_20261206.txt` |
| Cochrane Library | 已检索，**未导出** | 开放站点 Search manager，未登录；`:ti,ab,kw`，NEXT 链 | 12:30–12:45 | 无 | 54 | 7 | 56（全部 CENTRAL Trials） | — | NA | `evidence/cochrane_run_20261206.txt` |
| SinoMed | **未检索** | UNLV A–Z 目录零匹配；官方 CBM 需登录，无机构途径 | — | — | — | — | — | — | NA | 2026-10-17 截图 |

「相对已筛池新增」= 该库参与的补检簇中，按 DOI / PMID / arXiv 号 / 规范化题名（年份差 ≤1）与 `search/dedup/dev_v3_no_openalex/all_records.jsonl` 均不对应者；一簇可属多库，所以各行不可相加。

### 去重（`dedup_supplement.py` → `results/`）

- 导出记录 5,972 条（Embase 1,519 + 55、Scopus 2,722、WoS 1,676）→ 补检内唯一簇 **3,350**。
- 来源组合：仅 Scopus 1,031；三库共有 839；Scopus+WoS 683；仅 Embase 452；Embase+Scopus 138；仅 WoS 131；Embase 临床试验 55；Embase+WoS 21。
- 相对已筛池：**已在池 2,009 簇**（对应 2,011 个 record_id）；**仅见于 OpenAlex v3 的 232 簇**；**全新 1,109 簇**。
- 题名相似度 ≥0.92 但未自动合并的 10 对列于 `results/near_matches.csv`，筛选前人工核对。
- 年份（记录级）：2022 18 / 2023 124 / 2024 585 / 2025 1,677 / 2026 3,454 / 2027 114；无缺年记录。

### sentinel（`results/sentinel_recall.csv`）

12 篇中 11 篇被至少一库检出（Scopus 10、WoS 8、Embase 2）；SN09（Graph-of-Agents）四库均未检出。本轮未逐库核实 sentinel 是否被收录，所以未检出只能记为「检出 N / 收录未知」，不能判为策略漏检。SN09 已由原有来源检出，不影响门禁②结论。

### 发现的既有缺口（不在本轮修复范围）

对照时发现 OpenAlex v3 dev 运行（2026-10-01，5,568 条）**从未并入已筛池**：已筛池仍是 `dev_v3_no_openalex`，D-011 计划的正式去重与判定结转没有执行。其中 **2,128 条**与已筛池无任何对应，即从未被筛选（248 条又被本次补检检出）。见 `protocol/failures.md` 2026-12-06 与 D-038。

### 尚未完成

1. 待筛：补检全新 1,109 簇 + OpenAlex v3 未筛 2,128 条，进入独立双评审 S1/S2/S3（需 ARB 决定）。
2. 独立核查第 2 轮（`search_confirm`，执行后核查）尚未进行。
3. Cochrane 导出与 SinoMed 检索如要补，需研究者另找授权途径。
