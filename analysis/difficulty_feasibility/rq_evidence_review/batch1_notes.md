# Batch 1 RQ 证据审查笔记（21 项研究）

审查方式：10 项有 reconciled 提取（结构化行解析，batch_helper.py 工作底稿）；
6 项无提取但有本地全文（grep RQ 信号）；5 项无 triage 映射、无本地全文
（ST030/ST051/ST058/ST108/ST122——按 S3 basis 评审级判定，标 extraction pending）。

## 批内 per-RQ 证据计数

### RQ2（成本 / agent 数 / 自洽性）——本批最强
- **agent 数量消融：2/21**
  - ST129（强）：2/3/4 梯 × 4 配置（2/3 轮 × 摘要开关），12 行 Type B，**带 USD 成本与比值 R 1.33–2.02**，方向混合（中位数 0；2/4 配置峰值在 3）
  - ST001（部分）：N∈{3,5,7} 受控阶梯（峰值 5），但调和行不完整（delta NR，值在 Fig 4 图内）
- **自洽性比较：6/21**（ST001 14 行、ST044 1、ST065 80 行、ST079 4、ST087 5、ST129 9）
- **等预算 SC 比较（带成本比值）：1/21** —— 仅 ST079（R 0.8–1.8，H4 直接相关）
- **成本报告：3/21**（ST079、ST115、ST129；ST101 匹配预算但数值未提取）

### RQ3（难度）——本批最弱
- **难度分层：1/21** —— 仅 ST065（hard subset，五级临床医生 rubric levels 4–5，证据级 L1）
- **逐题数据 A 级：1/21** —— ST065（仓库发布逐题输出，已在 rq_analysis 解析 46,676 条）
- ST072 的 body-system/specialty 分层是数据层分层，不是难度分层
- ST101/ST144 有难度分层的迹象（difficulty levels / three subsets）但未验证

### RQ4（协作机制）——本批覆盖面最广
- **机制消融：11/21**：ST001（cot/recruit/confidence，3 机制）、ST016（hierarchy）、
  ST044（backbone）、ST051（critique+peer-importance、优化vs随机）、ST058（actor-judgment-critic vs Self-Correct）、
  ST087（verify/backbone/topology，3 机制 12 行）、ST094（context/MCP）、ST101（critic/specialist 移除+图增强，17 配置匹配预算）、
  ST115（recruitment_scoring/context/backbone，3 机制 14 行）、ST122（debate vs single）、ST129（n_agents+轮次+摘要）
- **机制级成本：2/21**（ST115 35 行带 R；ST129 agent 行带 usd+R）
- 多数机制消融无成本数据 → "机制×成本"证据稀缺

### RQ1（简要）
- 有效应量行/匹配基线：约 15/21（ST065 400 行、ST001 46、ST129 36、ST115 30、ST079 10、ST087 9、ST137 8、ST044 5 + 8 项评审级）
- ST079 有 stronger-model-than-any-MAS-member 基线（3 行）——强基线对照的稀缺证据

## 突出发现
1. **ST129 是本批（也是全 review 目前）最强的 RQ2 证据**：唯一同时有 agent 梯 + 成本的消融。
2. **ST065 的 SC 差值含负值**（PubMedQA −1、MedMCQA −0.3、MMLU-med −3.7、MMLU-Pro-health −4.4）：
   H4 方向证据——MAS 在部分基准上输给自洽性，且该研究无成本数据，等预算判定受限。
3. **ST079 是唯一近等预算 SC 比较**（R 0.8–1.8）：H4 的最直接证据，但仅 4 行、单基准（MedMCQA）。
4. **RQ3 证据几乎空白**：21 项中仅 ST065 有难度分层；batch 整体对 RQ3 贡献弱，需后续批次补齐或依赖外部 IRT 对齐路线（已做 MedQA ASTRAL）。
5. **5 项研究无 triage 映射且无本地全文**（ST030/ST051/ST058/ST108/ST122）：评审级判定，全部标 extraction pending；若需深化须先取全文。

## 与 H1/H4 的关系
- H1（每增一 agent 收益递减）：ST129 支持弱形式（4 配置中 2 个峰值在 3 agents，但 1 个升到 4、1 个从 2 就平）；ST001 峰值在 5（非单调递减）。无研究呈严格单调递减 → H1 只能"候选支持"。
- H4（MAS vs SC 等预算）：ST079 近等预算（R≈1）显示 SC 差值 ±（+3.89/−5.22）；ST065 无成本。等预算窗口内证据 = 1 项研究 4 行，不足以下结论。

## 待办（batch 1 引出）
- ST030/ST051/ST058/ST108/ST122：需获取全文做正式审查（不在 triage，链接缺失）
- ST001：agent 梯行补全（Fig 4 读数）后可升 RQ2 强证据
- ST144：ARB 裁定跨 agent 分歧后补提取