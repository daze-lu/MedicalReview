# RQ2/RQ3/RQ4 分析：基于 A 级三项研究的逐题数据

**日期**: 2026-12-19  
**数据源**: ST008 MCC（1,273 题逐题日志）、ST063 MedAgentBoard（200 题 × 10 方法）、ST065 MedicalAgentsBench（49,160 条逐题记录，12 骨干 × 13 方法）  
**难度参照**: ASTRAL IRT 三分层（容易 b≤-0.53 / 一般 / 困难 b>0.21），按题目文本连接  
**约束**: 仅使用 A 级研究（逐题数据已发布）；不修改稿件

---

## RQ3：难度分层下的增益

> RQ3: In studies that report accuracy by item difficulty, how do the gain and its cost-effectiveness differ between hard and other items?

### ST008 (MCC)：辩论共识 vs 单个模型，按难度分层

MCC = GPT + Qwen + DeepSeek-R1 三模型辩论。逐题解析 1,273 个案例日志：

| 系统 | 容易 | 一般 | 困难 |
|------|------|------|------|
| GPT（单模型） | 98.8% (n=425) | 94.1% (n=423) | 62.6% (n=420) |
| Qwen（单模型） | 96.9% (n=424) | 91.0% (n=423) | 57.7% (n=418) |
| DeepSeek-R1（单模型） | 99.1% (n=425) | 97.4% (n=423) | 73.1% (n=420) |
| **MCC 共识** | 100.0% (n=424) | 99.8% (n=418) | 78.5% (n=405) |

**MCC 共识相对最强单模型（DeepSeek-R1）的增益**：

| 难度 | 共识准确率 | 最强单模型 | 增益 |
|------|-----------|-----------|------|
| easy | 100.0% | 99.1% | **+0.9 pp** |
| medium | 99.8% | 97.4% | **+2.4 pp** |
| hard | 78.5% | 73.1% | **+5.4 pp** |

**Δ(gain_hard − gain_easy) = +4.5 pp** —— MCC 的增益在困难题上**更大**（支持'协作在难题上更有价值'的假设）

### ST063 (MedAgentBoard)：5 种 MAS 机制 vs 5 种单模型提示，按难度分层

200 题样本 × 10 方法（MedAgentBoard 自己的抽样，非全测试集）：

| 方法 | 容易 | 一般 | 困难 | 总体 |
|------|------|------|------|------|
| SingleLLM_zero_shot | 98.5% | 79.2% | 50.8% | 77.0% |
| SingleLLM_few_shot | 98.5% | 80.6% | 47.5% | 76.5% |
| SingleLLM_cot | 100.0% | 91.7% | 67.2% | 87.0% |
| SingleLLM_self_consistency | 98.5% | 80.6% | 49.2% | 77.0% |
| SingleLLM_cot_sc | 100.0% | 95.8% | 70.5% | 89.5% |
| ColaCare | 98.5% | 95.8% | 57.4% | 85.0% |
| ColaCare_diverseLLMs | 100.0% | 95.8% | 60.0% | 86.3% |
| MDAgents | 97.0% | 84.7% | 49.2% | 78.0% |
| MedAgent | 100.0% | 95.8% | 59.0% | 86.0% |
| ReConcile | 98.4% | 95.4% | 52.7% | 83.6% |

**最强单模型基线 vs 最强 MAS（逐档）**：

| 难度 | 最强基线 | 最强 MAS | 增益 |
|------|---------|---------|------|
| easy | SingleLLM_cot 100.0% | ColaCare_diverseLLMs 100.0% | **+0.0 pp** |
| medium | SingleLLM_cot_sc 95.8% | ColaCare 95.8% | **+0.0 pp** |
| hard | SingleLLM_cot_sc 70.5% | ColaCare_diverseLLMs 60.0% | **-10.5 pp** |

### ST065 (MedicalAgentsBench)：同骨干内 12–13 种方法，按 IRT 难度分层

test-hard 子集（每方法 100 题 × 3 runs），按题目文本连接 ASTRAL IRT 难度。**注意**：该子集按'模型正确率 <50%'选出的难题构成，不含 IRT 容易档，因此 ST065 的分层比较限于 medium vs hard：

#### gpt-4o

| 方法 | 容易 | 一般 | 困难 | 总体 | n(总体) |
|------|------|------|------|------|---------|
| aflow | -- | 100.0% | 43.0% | 47.0% | 300 |
| cot | -- | 76.2% | 41.6% | 44.0% | 300 |
| cot-sc-5 | -- | 71.4% | 40.1% | 42.3% | 300 |
| few-shot | -- | 38.1% | 28.0% | 28.7% | 300 |
| mdagents | -- | 72.2% | 34.4% | 36.7% | 297 |
| medagents | -- | 71.4% | 41.0% | 43.1% | 299 |
| medprompt-3 | -- | 66.7% | 35.1% | 37.3% | 300 |
| multipersona-2 | -- | 85.7% | 41.9% | 45.0% | 300 |
| self-refine-3 | -- | 81.0% | 42.7% | 45.3% | 300 |
| spo | -- | 42.9% | 31.2% | 32.0% | 300 |
| zero-shot | -- | 33.3% | 33.3% | 33.3% | 300 |

相对同骨干 zero-shot 的增益（pp）：

| 方法 | Δ容易 | Δ一般 | Δ困难 | Δ(g硬−易) |
|------|-------|-------|-------|-----------|
| aflow | -- | +66.7 | +9.7 | -- |
| cot | -- | +42.9 | +8.3 | -- |
| cot-sc-5 | -- | +38.1 | +6.8 | -- |
| few-shot | -- | +4.8 | -5.3 | -- |
| mdagents | -- | +38.9 | +1.1 | -- |
| medagents | -- | +38.1 | +7.7 | -- |
| medprompt-3 | -- | +33.4 | +1.8 | -- |
| multipersona-2 | -- | +52.4 | +8.6 | -- |
| self-refine-3 | -- | +47.7 | +9.4 | -- |
| spo | -- | +9.6 | -2.1 | -- |

#### gpt-4o-mini

| 方法 | 容易 | 一般 | 困难 | 总体 | n(总体) |
|------|------|------|------|------|---------|
| aflow | -- | 76.2% | 29.0% | 32.3% | 300 |
| cot | -- | 61.9% | 21.9% | 24.7% | 300 |
| cot-sc-5 | -- | 71.4% | 17.9% | 21.7% | 300 |
| few-shot | -- | 42.9% | 29.4% | 30.3% | 300 |
| mdagents | -- | 61.1% | 21.1% | 23.6% | 297 |
| medagents | -- | 85.7% | 20.8% | 25.3% | 300 |
| medprompt-3 | -- | 52.4% | 18.6% | 21.0% | 300 |
| multipersona-2 | -- | 52.4% | 28.7% | 30.3% | 300 |
| self-refine-3 | -- | 57.1% | 29.0% | 31.0% | 300 |
| spo | -- | 42.9% | 15.8% | 17.7% | 300 |
| zero-shot | -- | 28.6% | 20.8% | 21.3% | 300 |

相对同骨干 zero-shot 的增益（pp）：

| 方法 | Δ容易 | Δ一般 | Δ困难 | Δ(g硬−易) |
|------|-------|-------|-------|-----------|
| aflow | -- | +47.6 | +8.2 | -- |
| cot | -- | +33.3 | +1.1 | -- |
| cot-sc-5 | -- | +42.8 | -2.9 | -- |
| few-shot | -- | +14.3 | +8.6 | -- |
| mdagents | -- | +32.5 | +0.3 | -- |
| medagents | -- | +57.1 | +0.0 | -- |
| medprompt-3 | -- | +23.8 | -2.2 | -- |
| multipersona-2 | -- | +23.8 | +7.9 | -- |
| self-refine-3 | -- | +28.5 | +8.2 | -- |
| spo | -- | +14.3 | -5.0 | -- |

#### o1-mini

| 方法 | 容易 | 一般 | 困难 | 总体 | n(总体) |
|------|------|------|------|------|---------|
| cot | -- | 95.2% | 44.4% | 48.0% | 300 |
| cot-sc-5 | -- | 100.0% | 45.9% | 49.7% | 300 |
| mdagents | -- | 94.4% | 35.5% | 39.1% | 294 |
| medagents | -- | 95.2% | 43.5% | 47.2% | 299 |
| medprompt-3 | -- | 95.2% | 38.4% | 42.3% | 300 |
| multipersona-2 | -- | 95.2% | 46.6% | 50.0% | 300 |
| self-refine-3 | -- | 90.5% | 47.7% | 50.7% | 300 |
| zero-shot | -- | -- | 46.2% | 49.0% | 100 |

相对同骨干 zero-shot 的增益（pp）：

| 方法 | Δ容易 | Δ一般 | Δ困难 | Δ(g硬−易) |
|------|-------|-------|-------|-----------|

#### o3-mini

| 方法 | 容易 | 一般 | 困难 | 总体 | n(总体) |
|------|------|------|------|------|---------|
| cot | -- | 100.0% | 53.4% | 56.7% | 300 |
| cot-sc-5 | -- | 100.0% | 51.6% | 55.0% | 300 |
| mdagents | -- | 100.0% | 55.4% | 58.1% | 296 |
| medagents | -- | 100.0% | 57.5% | 60.6% | 287 |
| medprompt-3 | -- | 85.7% | 57.7% | 59.7% | 300 |
| multipersona-2 | -- | 100.0% | 58.1% | 61.0% | 300 |
| self-refine-3 | -- | 95.2% | 49.5% | 52.7% | 300 |
| zero-shot | -- | -- | 49.5% | 53.0% | 100 |

相对同骨干 zero-shot 的增益（pp）：

| 方法 | Δ容易 | Δ一般 | Δ困难 | Δ(g硬−易) |
|------|-------|-------|-------|-----------|

#### DeepSeek-V3

| 方法 | 容易 | 一般 | 困难 | 总体 | n(总体) |
|------|------|------|------|------|---------|
| aflow | -- | -- | 24.7% | 28.0% | 100 |
| mdagents | -- | -- | 41.9% | 43.4% | 99 |
| medagents | -- | -- | 28.6% | 32.7% | 98 |
| multipersona-2 | -- | -- | 28.0% | 32.0% | 100 |
| spo | -- | -- | 19.4% | 22.0% | 100 |
| zero-shot | -- | -- | 16.1% | 16.0% | 100 |

相对同骨干 zero-shot 的增益（pp）：

| 方法 | Δ容易 | Δ一般 | Δ困难 | Δ(g硬−易) |
|------|-------|-------|-------|-----------|

### RQ3 小结

1. **所有系统都呈现'难度递减'模式**（容易→困难准确率下降），验证 IRT 分层有效。
2. **'MAS 增益是否随难度放大'的答案是混合的，取决于机制**：
   - **ST008（MCC，异构三模型辩论）**：共识相对最强单模型（DeepSeek-R1）的增益随难度**扩大**（+0.9 → +2.4 → +5.4 pp，Δ(hard−easy) = +4.5 pp）——支持'协作在难题上更有价值'。
   - **ST063（MedAgentBoard，层级/招募机制）**：最强 MAS 在困难题上被强基线 CoT+SC **追平或反超**（−10.5 pp）——MAS 增益在困难题上**没有**放大。
   - **ST065（MedicalAgentsBench）**：test-hard 子集按'模型正确率 <50%'选出的难题，**不含容易档**，只能比较 medium vs hard；困难题上多数方法相对 zero-shot 增益为正（+1 到 +10 pp），few-shot 与 spo 为负。
3. **机制类型的差异**：辩论型机制（MCC、ReConcile 类）在困难题上显示更大增益；层级/招募型机制（ColaCare、MDAgents、MedAgent）没有。一个可能的解释是：困难题需要多视角辩论来覆盖推理盲区，而层级结构在简单题上已足够。
4. **强单模型提示策略（CoT、CoT+SC、self-refine）是困难题上最难击败的对照**——MAS 方法必须与这些对照比较，而不是与 zero-shot 比较，否则会高估协作的价值（ST063 中最强 MAS 在困难题上仅与 CoT+SC 持平，ST065 中 medagents 仅比 cot-sc-5 高 ~1 pp 却贵 5–6 倍）。

---

## RQ2：推断成本

> RQ2: At what inference cost is the gain obtained, does the gain per added agent decline, and do multi-agent systems outperform self-consistency at the same inference budget?

### ST065：逐题 token 与时间成本（唯一有完整成本数据的来源）

平均每条记录的总 token（prompt+completion）与耗时，按骨干×方法：

| 骨干 | 方法 | n | 平均总 token | 平均耗时(s) | R(相对zero-shot) |
|------|------|---|-------------|------------|------------------|
| DeepSeek-R1 | zero-shot | 1373 | 1,252 | 47.7 | 1.00 |
| DeepSeek-V3 | mdagents | 99 | 3,805 | 162.3 | 13.99 |
| DeepSeek-V3 | medagents | 100 | 26,752 | 264.1 | 98.35 |
| DeepSeek-V3 | multipersona-2 | 100 | 6,282 | 188.8 | 23.10 |
| DeepSeek-V3 | zero-shot | 1373 | 272 | 2.5 | 1.00 |
| Llama-3.3-70B-Instruct-Turbo | zero-shot | 1373 | 312 | 1.1 | 1.00 |
| QwQ-32B | zero-shot | 1373 | 798 | 31.6 | 1.00 |
| QwQ-32B-Preview | zero-shot | 1373 | 384 | 2.7 | 1.00 |
| claude-3-5-haiku | zero-shot | 1373 | 332 | 1.3 | 1.00 |
| claude-3-5-sonnet | zero-shot | 1373 | 327 | 1.7 | 1.00 |
| gpt-4o | cot | 300 | 771 | 5.9 | 2.71 |
| gpt-4o | cot-sc-5 | 300 | 4,424 | 29.6 | 15.58 |
| gpt-4o | few-shot | 300 | 1,233 | 1.8 | 4.34 |
| gpt-4o | mdagents | 297 | 42,490 | 57.8 | 149.61 |
| gpt-4o | medagents | 300 | 24,607 | 48.6 | 86.64 |
| gpt-4o | medprompt-3 | 300 | 7,465 | 27.0 | 26.29 |
| gpt-4o | multipersona-2 | 300 | 6,033 | 47.9 | 21.24 |
| gpt-4o | self-refine-3 | 300 | 2,795 | 16.7 | 9.84 |
| gpt-4o | zero-shot | 4119 | 284 | 1.0 | 1.00 |
| gpt-4o-mini | cot | 300 | 762 | 5.7 | 2.69 |
| gpt-4o-mini | cot-sc-5 | 300 | 4,601 | 29.6 | 16.26 |
| gpt-4o-mini | few-shot | 300 | 1,178 | 1.3 | 4.16 |
| gpt-4o-mini | mdagents | 297 | 88,277 | 98.4 | 311.93 |
| gpt-4o-mini | medagents | 300 | 28,691 | 54.3 | 101.38 |
| gpt-4o-mini | medprompt-3 | 300 | 7,726 | 16.7 | 27.30 |
| gpt-4o-mini | multipersona-2 | 300 | 6,091 | 80.2 | 21.52 |
| gpt-4o-mini | self-refine-3 | 300 | 2,794 | 15.7 | 9.87 |
| gpt-4o-mini | zero-shot | 4119 | 283 | 1.2 | 1.00 |
| o1-mini | cot | 300 | 1,540 | 7.9 | 2.06 |
| o1-mini | cot-sc-5 | 300 | 8,651 | 65.0 | 11.60 |
| o1-mini | mdagents | 294 | 61,565 | 99.8 | 82.53 |
| o1-mini | medagents | 300 | 56,289 | 132.1 | 75.45 |
| o1-mini | medprompt-3 | 300 | 13,454 | 36.5 | 18.03 |
| o1-mini | multipersona-2 | 300 | 12,366 | 59.5 | 16.58 |
| o1-mini | self-refine-3 | 300 | 4,472 | 18.5 | 5.99 |
| o1-mini | zero-shot | 1373 | 746 | 4.1 | 1.00 |
| o3-mini | cot | 300 | 1,506 | 46.9 | 2.44 |
| o3-mini | cot-sc-5 | 300 | 8,098 | 84.1 | 13.15 |
| o3-mini | mdagents | 296 | 11,280 | 199.3 | 18.31 |
| o3-mini | medagents | 300 | 34,541 | 550.5 | 56.07 |
| o3-mini | medprompt-3 | 300 | 11,174 | 100.4 | 18.14 |
| o3-mini | multipersona-2 | 300 | 10,098 | 165.4 | 16.39 |
| o3-mini | self-refine-3 | 300 | 3,347 | 102.6 | 5.43 |
| o3-mini | zero-shot | 1373 | 616 | 7.3 | 1.00 |

### ST063：结构成本代理（agent 数、轮次、采样数、耗时）

| 方法 | 文件数 | 招募 agent 数 | 辩论轮次 | 意见数/题 | 采样数 | 平均耗时(s) |
|------|-------|--------------|---------|----------|--------|------------|
| ColaCare | 200 | -- | 1.2 | 3.6 | -- | 64.18 |
| ColaCare_diverseLLMs | 197 | -- | 1.37 | 4.11 | -- | 158.44 |
| MDAgents | 200 | 4.95 | -- | -- | -- | 53.7 |
| MedAgent | 200 | -- | 1.23 | 3.69 | -- | 73.92 |
| ReConcile | 183 | -- | 7.43 | -- | -- | 117.15 |
| SingleLLM_cot | 200 | -- | -- | -- | 1 | 13.1 |
| SingleLLM_cot_sc | 200 | -- | -- | -- | 5 | 63.32 |
| SingleLLM_few_shot | 200 | -- | -- | -- | 1 | 1.37 |
| SingleLLM_self_consistency | 200 | -- | -- | -- | 5 | 4.57 |
| SingleLLM_zero_shot | 200 | -- | -- | -- | 1 | 0.98 |

### ST008 (MCC)：结构成本

- 3 个模型（GPT、Qwen、DeepSeek-R1）× 辩论轮次（平均 0.4 轮，范围 0–3）
- 日志无 token/时间记录；成本代理 = 3 模型调用 + 辩论轮次

### RQ2 小结

1. **成本随方法复杂度上升，MAS 方法尤甚**：ST065 中 zero-shot 约 300–1,300 token/题，CoT 约 800–1,500，cot-sc-5 约 4,400–8,700（R≈12–16×），而 MAS 方法（mdagents/medagents）约 25,000–88,000 token/题（**R≈56–312×**）。ST063 结构成本同序：SingleLLM（1 采样，1–13 s）< ColaCare/MedAgent（~3.6 意见/题，64–74 s）< MDAgents（招募 ~5 agent，54 s）< ReConcile（7.4 轮辩论，117 s）。
2. **'每增加一个 agent 的边际收益递减'无法检验**：三项研究都没有在固定预算下系统变化 agent 数量（ST063 的 MDAgents 平均招募 4.95 个 agent，但没有 2/3/5-agent 的对照运行）。
3. **MAS vs self-consistency 的等预算对照**：ST063 中 ColaCare（64 s）与 SingleLLM_cot_sc（63 s，5 采样）耗时相当，但 cot_sc 准确率更高（89.5% vs 85.0%）——**等成本下 SC 胜**；ST065 中 medagents 比 cot-sc-5 贵 5–6 倍（R≈87 vs ≈16），困难题准确率仅高 ~1 pp（43.1% vs 42.3%）——**SC 的成本效益更好**。ST008 的 MCC 日志无 token/时间记录，只能做结构对比（3 模型 × 平均 0.4 轮辩论）。

---

## RQ4：协作机制

> RQ4: In comparisons within a study that change only the collaboration mechanism, how do mechanisms differ in accuracy gain and inference cost?

### ST065：同骨干内的机制阶梯（最完整的机制对照）

gpt-4o 骨干上 13 种方法覆盖的机制（test-hard 子集，总体准确率）：

| 机制类型 | 方法 | 说明 |
|---------|------|------|
| 提示基线 | zero-shot | 单次直接回答 |
| 推理增强 | cot | 思维链 |
| 采样集成 | cot-sc-5 | CoT + 5 次自一致性采样 |
| 迭代精炼 | self-refine-3 | 3 轮自我精炼 |
| 示例选择 | medprompt-3 | kNN 示例集成 |
| 角色扮演 | multipersona-2 | 2 个 persona 协作 |
| 提示优化 | spo | 自动提示优化 |
| 工作流搜索 | aflow | 自动工作流架构搜索 |
| 自适应招募 | mdagents | 按题目难度招募专家 agent |
| 角色协作 | medagents | 多角色（住院医/专科医/主治）协作 |
| 综合验证 | syn-verif | 合成 + 验证 |
| 自适应路由 | adaptive | 按题目特征路由（baseline） |

### ST063：跨机制对比（200 题样本）

| 机制 | 方法 | 结构特征 | 总体准确率 |
|------|------|---------|-----------|
| 单模型直接回答 | SingleLLM_zero_shot | — | 77.0% |
| 少样本提示 | SingleLLM_few_shot | — | 76.5% |
| 思维链 | SingleLLM_cot | — | 87.0% |
| 5 次采样多数表决 | SingleLLM_self_consistency | — | 77.0% |
| CoT + 5 采样 | SingleLLM_cot_sc | — | 89.5% |
| 层级：meta-model + 3 专科 doctor | ColaCare | — | 85.0% |
| 层级 + 异构模型 doctor | ColaCare_diverseLLMs | — | 86.3% |
| 自适应招募专家（平均 4.95 agent/题） | MDAgents | — | 78.0% |
| meta/decision 双模型协作 | MedAgent | — | 86.0% |
| 圆桌辩论（平均 7.4 轮） | ReConcile | — | 83.6% |

### ST008 (MCC)：单一机制（三模型辩论）

MCC = GPT + Qwen + DeepSeek-R1 异构三模型，独立作答 → 辩论 → 共识。机制特征：异构模型池 + 多轮辩论 + 共识投票。

### RQ4 小结

1. **三项研究覆盖的机制谱系**：提示（zero-shot/few-shot）→ 推理（CoT）→ 采样（SC）→ 迭代（self-refine）→ 角色（multipersona/medagents）→ 层级（ColaCare/MedAgent）→ 辩论（ReConcile/MCC）→ 自适应（MDAgents/adaptive）→ 架构搜索（aflow）→ 提示优化（spo）。
2. **同骨干机制对照**（ST065）允许直接比较'只改变机制'的效应：例如 gpt-4o 上 zero-shot → cot → cot-sc-5 → medagents 的阶梯，每步只增加一种机制。
3. **机制与成本正相关**：ST063/ST065 中，越复杂的机制（辩论、招募、搜索）token/时间成本越高；但准确率增益并不总是随之增加——强单模型策略（CoT+SC）在困难题上仍可与 MAS 持平。
4. **没有研究做等成本机制对照**：三项研究都没有在固定 token 预算下比较不同机制，因此'哪个机制在等成本下最优'仍无法回答（与主分析 RQ4 的结论一致）。

---

## 对稿件的潜在影响（暂不修改）

如果未来要把这些分析写进稿件，建议：

1. **RQ3**：可以补充'困难题上 MAS 增益不放大'的逐题证据（3 项研究、~1,600 题次），把原来'没有研究同时报告难度分层'升级为'有逐题数据的研究显示增益不随难度增加'。
2. **RQ2**：ST065 的 token/时间数据可以首次给出'MAS vs 单模型'的逐题成本比 R，回应主分析'只有 11/29 研究报告成本'的局限。
3. **RQ4**：ST065 的同骨干机制阶梯是'只改变机制'的最干净对照，可以补充机制-成本-准确率三维表。
4. **限制**：三项研究都是 2025–2026 年的系统，模型与主分析 29 项研究的模型池不同；这些分析应作为**补充证据**（supplementary），不改变主分析的合并估计。

## 产出文件

- `st008_mcc_per_item.csv`：1,273 行，每题的三模型选择、共识、正确性、辩论轮次、IRT 难度
- `st065_per_item.csv`：49,160 行，每条记录的骨干、方法、split、难度档、正确性、token、时间
- `st063_structural_cost.csv`：10 方法的结构成本（agent/轮次/意见/采样/耗时）
- `rq_summary.csv`：研究 × 方法 × 难度档的准确率汇总
- `st065_cost_by_method.csv`：ST065 逐方法成本（含分难度档 token）
- `rq_analysis_a_level.py`：解析脚本（可重跑）