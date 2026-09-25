# 执行计划与进度（plan v2.1 正式执行，2026-09-25 起）

状态记号：☐ 未开始　◐ 进行中　☑ 完成　⏸ 等待人工（ARB/用户）

每一步的操作、命令、计数与产出文件，按时间顺序记在 `protocol/execution-log.md`。

| 阶段 | 步骤 | 产出 | 门禁 / 验收 | 状态 |
|---|---|---|---|---|
| P0 审计与决策 | 现状审计；关键决定 | `protocol/gap-audit_2026-09-25.md`、`decision-log.md`、`amendments.csv` | — | ☑ |
| P1 protocol 冻结 | 按 PRISMA-P 17 条写 protocol v1.0；起草 OSF 回顾性注册文本；记录 SHA-256 | `protocol/protocol_v1.0.md`、`protocol/registration/osf_registration_draft.md` | 正式检索前冻结（替代门禁①，A-002） | ☐ |
| P2 检索式开发 | 分面表 → 逐库检索式；sentinel 候选 → ARB 确认 → 召回测试；PRESS（AI 评议，A-005） | `search/strategies/*.txt`、`search/sentinel.md`、`search/sentinel-recall.csv`、`search/press-review.md` | **门禁② sentinel 100% 召回** | ☐ |
| P3 正式检索 | 逐库执行，保存未去重原始结果，写检索日志 | `search/raw/`、`search/search-log.csv` | 每个来源都有日期、检索式原文与命中数 | ☐ |
| P4 去重 | 自动去重 + ≥5% 人工（AI + ARB）抽查；报告与研究归组 | `search/dedup/` | 抽查错误率报告 | ☐ |
| P5 筛选 | 校准（≥50 + 10 条，κ ≥ 0.70）→ S1 标题 → S2 摘要 → 全文获取 → S3 全文 → 流程图 | `screening/calibration/`、`screening/s1_s2_decisions.csv`、`screening/s3_fulltext.csv`、`screening/flow_counts.csv`、`screening/exclusion_table.csv` | κ ≥ 0.70；每层 in − out = 下一层 in | ☐ |
| P6 G0 | 25 篇只编结构字段 → codebook 冻结 | `protocol/codebook_v1.0.md`、`protocol/codebook_changelog.csv` | **门禁③** | ☐ |
| P7 G1 | 在同一批 25 篇上计算 P1–P5，按决策表定分析路径 | `gate/G1_summary.md` | **门禁④** | ☐ |
| P8 提取 | 按 schema 双 AI 独立提取 → 核对 → 仲裁 | `extraction/schema_v1.0.json`、`extraction/v2/` | 差异率 ≤ 10%，否则重校准 | ☐ |
| P9 偏倚评价 | 6 域框架，双 AI 独立 → 核对 → ARB | `rob/` | — | ☐ |
| P10 分析 | 分析清单 → RQ1–RQ4、S1–S6、亚组、SWiM / 条件合并、Pareto、ICAR、推荐矩阵、报告偏倚、GRADE 改编 | `analysis/manifest.yaml`、`analysis/outputs/`、`analysis/outputs/conclusions.yaml` | 每条结论可追溯到证据文件 | ☐ |
| P11 撰写 | 手稿更新、PRISMA 2020 清单与摘要清单、流程图、补充材料、开放材料包、OSF 注册文本定稿 | `paper/latex/`、`manuscript/` | 验收清单 | ☐ |

## 需要 ARB（用户）完成的事项

| 事项 | 何时需要 | 状态 |
|---|---|---|
| 确认 sentinel 清单 | P2，定版检索式之前 | ⏸ |
| 确认 D-007（PRESS 由 AI 评议） | P2 | ⏸ |
| 各阶段约 10% 抽查 | P4、P5、P8、P9 结束时 | ☐ |
| 仲裁全文筛选、提取、偏倚评价中无法由证据解决的分歧 | P5、P8、P9 | ☐ |
| 在 OSF 提交回顾性注册 | P1 之后任何时间，最迟投稿前 | ☐ |
| 向原作者索取数据（发邮件需本人同意） | P8 | ☐ |
