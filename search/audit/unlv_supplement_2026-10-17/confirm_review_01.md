# 独立核查：第 1 轮（执行前与访问状态）

日期：2026-10-17。核查者：独立 AI agent `search_confirm`。
核查对象：`search/supplement/unlv_2026-10-17/protocol.md`、`prepare_strategies.py`、`strategies/candidates.json` 和四份 `*_candidate_v3.txt`，以及 `evidence/` 下已保存的四张截图。

## 已通过的部分

- 本轮方法文件准确说明恢复 D-005/A-004 取消的来源，以及本轮不代表全来源已更新至今日。
- 四份候选的主行均逐项包含既有 `FACETS` 的 A、B、C 词表；补充行均逐项包含 `A_CORE`、`C_CORE`，没有查到漏词。
- 四份候选主行/补充行括号和双引号平衡，AND/OR 分组结构符合 A-006。
- Cochrane 的 `:ti,ab,kw` 是该平台合法字段结构，但这不等于整个候选可以直接运行。
- 候选全部标记 `candidate_not_executed`，没有把准备好的策略当成已执行检索。
- 未强行加入 RAG、成本、参数量等检索限制。

## 已发现且须在正式运行前修复的事项

### Cochrane：双引号内截词失效

候选里存在 `"LLM agent*"`、`"large language model*"`、`"medical question*"` 等写法。Cochrane 官方语法指南说明，双引号短语检索不支持通配符/截词，须用 NEXT。该平台可能仍接受并运行检索，因此“无报错”不能排除此问题。

建议转换为 `(LLM NEXT agent*)`、`(large NEXT language NEXT model*)`、`(medical NEXT question*)` 等有序相邻结构；连字符短语需采用显式变体或在界面核实分词，不应留下引号内的 `*`。也可按已有显式词形函数展开，但要注意展开是有限词形，范围可能小于截词。

依据：Cochrane EPOC 官方语法指南（本轮查阅）：https://epoc.cochrane.org/sites/epoc.cochrane.org/files/uploads/Resources-for-authors2017/database_syntax_guide.pdf

### Cochrane：日期字段不可混淆

官网 Advanced Search 把 “Date published on the Cochrane Library” 与 “CENTRAL Trials only — Original publication year” 分开。前者不能不加说明地当成原始论文发表年。实际运行必须记录用了哪个字段；可不在检索端限日期、完整导出后按原始发表年份保留 >=2022 或年未知记录，再核实首次公开日期。

依据：Cochrane 官方 Advanced Search（本轮查阅）：https://onlinelibrary.wiley.com/cochranelibrary/search

### 其余三库：候选不等于已验证语法

Scopus `TITLE-ABS-KEY`、WoS `TS` 和 Embase `:ti,ab,kw` 候选保留了词表与分面结构，但尚无登录后的界面接受、警告、字段和日期范围证据。Embase 仍需核实实际平台（Embase.com / Ovid）后采用对应语法；不能直接把 Embase.com 候选用于 Ovid。WoS 仍需记录所选具体索引，不能只有笼统 “Web of Science” 标签。

## 截图证据的独立判读

| 证据 | 能确认 | 不能据此确认 |
|---|---|---|
| `unlv_wos_directory.png` | UNLV A–Z 目录的 Web of Science 名称检索显示 Web of Science 官方条目；还显示另有 MEDLINE via WoS 条目 | 当前用户已认证；Core Collection 中实际可用索引；已经执行任何正式式 |
| `unlv_sinomed_directory.png` | UNLV A–Z 目录以 SinoMed 名称查询为 0 条目录匹配 | SinoMed 文献检索为 0；UNLV 绝无其他名称或渠道；已完成全词表检索 |
| `unlv_login_required.png` | 当前证据为 UNLV ACE 登录、连接 EZproxy 的界面 | Embase/Scopus/WoS 各自是否订阅或成功进入；没有结果不能写成零命中 |
| `sinomed_login_required.png` | SinoMed 官方系统登录页 | 此截图本身没有查询词和跳转前页面，不能单独证明提交的探测词；应与执行日志配合 |

Embase、Scopus、Cochrane 的目录状态目前为主执行者提供的访问观察；第 1 轮保存截图未逐库展示这些条目，因此本报告不把它们称为已由独立截图完全确认。

## 本轮结论

**初检部分通过，发现一个明确的运行前阻断点；该点随后已修复，见下。** 行为与状态表述总体诚实，认证受阻和名称目录零匹配均不能记为检索零命中。尚无完整检索结果或原始导出供独立核查，不能给出检索完成结论。

## 第 1 轮内的修订复核

主执行者收到本报告意见后，将 Cochrane 截词短语统一改为 NEXT 链。独立检查结果：主行和补充行的预期翻译词项无缺失；引号内通配符为零；括号平衡；引号成对；JSON 所记策略 SHA-256 与当前文本相符。主行长度 2,072 字符，补充行 928 字符。此项运行前阻断已解除，可进入平台实际接受和执行验证。

主执行者决定改用无日期限制完整导出、再按原始发表年本地保留 >=2022 或年份未知记录。候选策略头部的日期说明仍需同步这一决定。该提醒已发给主执行者。此时尚未独立确认任何正式检索命中数。
