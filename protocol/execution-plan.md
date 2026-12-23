# 执行计划与进度（plan v2.1 正式执行，2026-09-25 起）

状态记号：☐ 未开始　◐ 进行中　☑ 完成　⏸ 等待人工（ARB/用户）

每一步的操作、命令、计数与产出文件，按时间顺序记在 `protocol/execution-log.md`。

| 阶段 | 步骤 | 产出 | 门禁 / 验收 | 状态 |
|---|---|---|---|---|
| P0 审计与决策 | 现状审计；关键决定 | `protocol/gap-audit_2026-09-25.md`、`decision-log.md`、`amendments.csv` | — | ☑ |
| P1 protocol 冻结 | 按 PRISMA-P 17 条写 protocol v1.0；起草 OSF 回顾性注册文本；记录 SHA-256 | `protocol/protocol_v1.0.md`、`protocol/registration/osf_registration_draft.md` | 正式检索前冻结（替代门禁①，A-002） | ☑（tag `protocol-v1.0`） |
| P2 检索式开发 | 分面表 → 逐库检索式；sentinel 候选 → ARB 确认 → 召回测试；PRESS（AI 评议，A-005） | `search/strategies/*.txt`、`search/sentinel.md`、`search/sentinel-recall.csv`、`search/press-review.md` | **门禁② sentinel 100% 召回** | ◐ v3 已生成并完成 dev 检索（E-018）；PRESS 第二轮进行中；门禁② 待 OpenAlex 额度恢复后判定（E-019） |
| P3 正式检索 | 逐库执行，保存未去重原始结果，写检索日志 | `search/raw/`、`search/search-log.csv` | 每个来源都有日期、检索式原文与命中数 | ☐（v3 定版后执行） |
| P4 去重 | 自动去重 + ≥5% 人工（AI + ARB）抽查；报告与研究归组 | `search/dedup/` | 抽查错误率报告 | ◐ 程序就绪（按版本取数，纳入引文检索）；dev 试跑 5,023 条唯一记录 |
| P5 筛选 | 校准（≥50 + 10 条，κ ≥ 0.70）→ S1 标题 → S2 摘要 → 全文获取 → S3 全文 → 流程图 | `screening/calibration/`、`screening/s1_s2_decisions.csv`、`screening/s3_fulltext.csv`、`screening/flow_counts.csv`、`screening/exclusion_table.csv` | κ ≥ 0.70；每层 in − out = 下一层 in | ◐ 校准 κ S1 0.81、S2 0.90（E-021、E-022）；S1 完成（E-023，放行 3,315）；S2 完成（E-024，κ = 0.915，放行 966）；S2b 补摘要复核进行中（E-025，349 条）；S3 待全文获取 |
| P6 G0 | 25 篇只编结构字段 → codebook 冻结 | `protocol/codebook_v1.0.md`、`protocol/codebook_changelog.csv` | **门禁③** | ◐ 双编码、裁定、汇总完成；codebook 草案待 ARB 确认（E-017） |
| P7 G1 | 在同一批 25 篇上计算 P1–P5，按决策表定分析路径 | `gate/G1_summary.md` | **门禁④** | ◐ 暂定结论已出（`gate/G1_summary.md`），P4 待 ARB 决定 |
| P8 提取 | 按 schema 双 AI 独立提取 → 核对 → 仲裁 | `extraction/schema_v1.0.json`、`extraction/v2/` | 差异率 ≤ 10%，否则重校准 | ☐ |
| P9 偏倚评价 | 6 域框架，双 AI 独立 → 核对 → ARB | `rob/` | — | ☐ |
| P10 分析 | 分析清单 → RQ1–RQ4、S1–S6、亚组、SWiM / 条件合并、Pareto、ICAR、推荐矩阵、报告偏倚、GRADE 改编 | `analysis/manifest.yaml`、`analysis/outputs/`、`analysis/outputs/conclusions.yaml` | 每条结论可追溯到证据文件 | ☐ |
| P11 撰写 | 手稿更新、PRISMA 2020 清单与摘要清单、流程图、补充材料、开放材料包、OSF 注册文本定稿 | `paper/latex/`、`manuscript/` | 验收清单 | ☐ |

## 需要 ARB（用户）完成的事项

| 事项 | 何时需要 | 状态 |
|---|---|---|
| 确认 sentinel 清单 | P2，定版检索式之前 | ☑（D-008） |
| 确认 D-007（PRESS 由 AI 评议） | P2 | ☑ |
| 各阶段约 10% 抽查 | P4、P5、P8、P9 结束时 | ☐ |
| 仲裁全文筛选、提取、偏倚评价中无法由证据解决的分歧 | P5、P8、P9 | ☐ |
| 在 OSF 提交回顾性注册 | P1 之后任何时间，最迟投稿前 | ☐ |
| 向原作者索取数据（发邮件需本人同意） | P8 | ☐ |
| 确认 D-010（采纳 PRESS R1–R11，检索式升级 v3） | P2，定版之前 | ⏸ |
| G0：确认 codebook 草案（flags、6 个主对比因子、EG 划分、约定 C-7） | P6 | ⏸ |
| G1：P4 情景决定（是否接受 MedAgentBoard 日志为逐题可得；或授权下载 2 GB 日志核实） | P7 | ⏸ |
| OpenAlex：是否提供免费 API key（环境变量 OPENALEX_API_KEY），否则等 UTC 零点额度重置 | P2/P3 | ⏸ |
| S1 排除记录 10% 抽查（171 条，`screening/S1/arb_spotcheck_S1.csv`） | P5 | ⏸ |
| S2 排除记录 10% 抽查（235 条，`screening/S2/arb_spotcheck_S2.csv`） | P5 | ⏸ |
| S2 第 3–4 批（独立性事故）：κ = 0.917，与其他批次无差异；是否要求重筛 | P5 | ⏸ |
| 确认 D-011（dev 池先筛、正式池沿用判定） | P5 | ⏸ |
| 确认 D-012（S2b 范围扩大到所有补到摘要的题名判定记录） | P5 | ⏸ |
| 确认 v2 §6.10 的执行口径（两位评审把"题名明显无关"理解得比举例更宽，E-024） | P5 | ⏸ |
