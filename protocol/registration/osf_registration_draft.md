# OSF 回顾性注册草稿（Generalized Systematic Review Registration 模板）

> 由主要研究者在 OSF Registries 提交（需要本人账号）。提交后把 DOI 填入本文件末尾和论文条目 24a。
> 下列字段按模板顺序排列；方括号内由作者填写。每个字段的详细内容以 `protocol/protocol_v1.0.md` 为准。

| 字段 | 填写内容 |
|---|---|
| Title | Performance–cost balance of large language model multi-agent systems in medical examination question answering: a systematic review with evidence mapping |
| Authors / affiliations | [作者与单位] |
| Type of review | Systematic review with evidence mapping；主要综合路径为 SWiM 结构化综合，满足门槛时做探索性定量合并 |
| Review stage at registration（如实勾选） | **Retrospective registration.** protocol v1.0 于 2026-09-25 冻结（git tag `protocol-v1.0`，SHA-256 见执行日志），正式检索在冻结之后进行。试点检索与试点提取（2026-09-20 至 09-23）早于 protocol 冻结，只用于检索式开发与 codebook 试编码 |
| Research questions | 主问题与 RQ1–RQ4（protocol §7）；预设假设 H1–H4（plan §1.4） |
| Eligibility | IN1–IN7、EX1–EX3（protocol §8） |
| Information sources | PubMed、Europe PMC（含 medRxiv）、Cochrane Library、IEEE Xplore、ACM DL、DBLP、ACL Anthology（经 DBLP 与 OpenAlex）、OpenAlex、Semantic Scholar、arXiv、CNKI；引文追溯；Google Scholar 前 200 条（protocol §9）。未检索 Embase、Scopus、WoS、SinoMed（无机构权限） |
| Search strategy | 分面 A × B × C，时间 ≥ 2022-01-01；12 篇 sentinel 100% 召回；PRESS 评议由 AI 代理执行（protocol §10）。完整检索式见补充材料 |
| Screening | 三阶段，两个独立 AI 评审 + 人工仲裁与约 10% 抽查；κ ≥ 0.70 校准（protocol §11b） |
| Data extraction | G0 codebook 冻结 → 试提取 → schema 冻结 → 双份提取（protocol §11c、§12） |
| Outcomes | 配对 ΔAcc 与成本比 R 成对报告；派生量 RRB、CEI、ICAR；MID = 2.0 pp（protocol §13） |
| Risk of bias | 自建 6 域框架（D1、D5、D6 为关键领域）（protocol §14） |
| Synthesis | SWiM；条件性随机效应合并；研究层面推断；亚组、敏感性分析 S1–S6；Pareto、ICAR、推荐矩阵；G1 可行性门禁（protocol §15） |
| Meta-bias | 漏斗图与 Egger 只在 ≥10 个 study 且方差可得行占比 ≥70% 时进行（protocol §16） |
| Certainty | GRADE 改编，准确率与成本分别评级（protocol §17） |
| Deviations disclosed | A-001（AI 双评审）、A-002（回顾性注册）、A-003（sentinel 由 AI 提候选、人工确认）、A-004（数据库替代）、A-005（AI 执行 PRESS） |
| Funding / conflicts | [填写] |
| Attached files | protocol_v1.0.md、plan.md v2.1、amendments.csv、decision-log.md |

**提交记录**：OSF DOI：`[待填]`　提交日期：`[待填]`
