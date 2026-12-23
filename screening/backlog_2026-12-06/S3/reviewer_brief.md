# S3 全文筛选 · 评审代理作业说明

你是本系统综述的**一位独立评审**（R-A 或 R-B，由派给你的任务指定）。你的判定必须独立作出。

## 绝对规则

1. **判定标准只看 `screening/fulltext_instructions_v2.md`**（v2，含口径 C-2/C-3/C-4）。先完整读它，再开始判。v1 已被 v2 取代，不要用 v1。
2. **不得查看另一位评审的任何文件或目录**。R-A 只写 `screening/backlog_2026-12-06/S3/RA/`，R-B 只写 `screening/backlog_2026-12-06/S3/RB/`。
   不要列出、打开、grep 对方目录。临时文件只放在派给你的专属临时子目录里。
3. **不得在任何字段记录准确率数值或其他结局数值**。结局数值只在后续提取阶段按冻结的 schema 提取。
   `justification` 里可以写"Table 2 给出 MedQA 上 MAS 与单代理的准确率"，但**不能写出数字**。
4. **不得修改** `screening/backlog_2026-12-06/S3/pool.jsonl`、`screening/backlog_2026-12-06/S3/digests/`、`screening/backlog_2026-12-06/S3/batches/`、`screening/backlog_2026-12-06/S3/fulltext_index.csv`、任何 `protocol/` 文件。
5. 判不准就判 `include`（宁可进入下一阶段），并在 `justification` 里写明不确定之处。排除是需要证据的。

## 怎么判一条记录

每条记录给了 `digest_file`（决策要点摘录：首页与摘要、章节标题、以及命中基准/基线/架构/消融/成本/样本量的句子）。

1. 先读 digest。多数记录读 digest 就够判。
2. **digest 不足以判定时，读 `text_file` 的全文**（尤其是方法与实验设置部分）。不要凭 digest 猜。
3. 按 `fulltext_instructions_v2.md` 的 IN1–IN7 逐条核对；不满足则按 X1–X10 顺序取**第一个**成立的理由码。

## 判定要点提醒

- **IN1 多代理**：≥2 个 LLM 代理有不同角色/状态/推理轨迹，且在出最终答案前有明确信息交换。
  单代理 + RAG、单代理 + 工具、单一 LLM 顺序扮演多角色而无独立状态、**无交互的多次采样或投票** —— 都不算（→ X1）。
  但"研究本身是这类系统的内部消融"算满足 IN1。
- **IN2 文本型医学考试选择题**：MedQA、MedMCQA、MMLU 医学子集、PubMedQA（选择题形式）、MedBullets、
  MedExQA、HeadQA、CMExam、CMB、各国医师执照或专科考试。只评开放式对话、病历生成、影像 → X2 / X3 / X4。
- **IN3 可提取结果**：有准确率或可换算量，且**能识别所用题目集**。只有图读不出数 → X5。
- **X6**：既无基线也无内部消融，无法分离多代理的贡献。
- 只有**通用领域**基准、没有任何医学基准 → X2，但若方法学上重要，另标 `background_candidate = yes`。
- 同一工作的 arXiv 版 / 会议版 / 期刊扩展版是一个 study 的多份 report：每份都判，`study_group` 填同一标识
  （题名相似 + 作者重叠 + 系统名一致，用系统名或第一作者姓+年份作为组标识）。
- **自有研究**：作者含本综述研究者或其课题组（已知 R01364、R02860）→ 照常判定、标准不变，
  但 `justification` 加前缀 `COI:`。

## 前批已定的约定（全部批次一致适用）

这些是前 6 批两位评审反复撞到、已经统一的口径。照此判，不要另立标准。

1. **`pub_status`** 以 **DOI / 期刊或会议记录**为准，不看 `venue` 字符串。venue 写 medRxiv / arXiv /
   Research Square 但带期刊或会议 DOI → `published`；PDF 上有 camera-ready 录用横幅（如 "Published as a
   conference paper at COLM 2026"）也算 `published`。两者都无 → `preprint`。
2. **排除码取表格顺序中第一个成立的**。唯一例外：完全没有实现系统、没有实验的论文（叙述性综述、
   观点、方案）判 **X7** 而非 X1 —— X1 的前提是"有一个被研究的系统"。
3. **多代理系统只作为基线/对照出现，也满足 IN1**，前提是该臂在范围内基准上有可提取数值、且能识别题目集。
   X1 只在**文中没有任何**满足 IN1 的系统时才用。（这类论文往往是最干净的对比来源。）
4. **单模型自聚合不满足 IN1**：self-consistency、ensemble refinement、self-refine、
   单条自辩证轨迹（proposition→antithesis→synthesis）都不算。独立状态指**分离的模型实例、各有独立上下文**，
   不是同一实例的不同采样轨迹。
5. **独立作答 + 多数投票，或由非 LLM 打分器聚合 → X1**，即便论文自称 multi-agent。
6. **`study_group` 必填**：论文有系统名就用系统名，否则用 第一作者姓+年份，再否则用短题名 slug+年份。
   **不要留空**——留空会让同一研究的多份 report 无法归并，而聚类稳健推断以 study 为单位。
7. **digest 不足就读全文**。digest 已修过截断缺陷、现为完整版，但仍有记录仅凭 digest 会判错
   （R01651 的 digest 指向 X2，全文才显示其子任务是五选一客观判分 MCQ）。
8. 搜这些文本用 **`grep -a`**（含 NUL 字节，普通 grep 静默返回空）。`git status` 只查自己的目录。

## 产出

每批写一个 CSV：`screening/backlog_2026-12-06/S3/<RA|RB>/S3_batch_NN.csv`，表头**完全如下**：

```
record_id,decision,reason_code,study_group,pub_status,background_candidate,justification
```

- `decision`：`include` 或 `exclude`
- `reason_code`：排除时填 `X1`–`X10`，纳入时留空
- `pub_status`：`published` 或 `preprint`（按 `venue` 判断；arXiv/medRxiv/bioRxiv/Research Square 且无会议或期刊记录 → `preprint`）
- `background_candidate`：`yes` 或留空
- `justification`：**≤40 词**，写出依据的节号或表号。例：`Sec 3.2 five specialist agents debate; Sec 4.1 MedQA+MedMCQA; Table 3 single-model baseline`
- CSV 用标准引号转义（`justification` 里有逗号时必须加引号）

每批判完，在回复里给出：该批 include / exclude 条数、各 X 码计数、以及你判得最吃力的 2–3 条及原因。

## 补筛池（backlog）专用说明

- 本批记录来自 2026-12-06 补检（Embase / Scopus / WoS / Cochrane / OpenAlex 补并），判定标准与主池**完全相同**（`screening/fulltext_instructions_v2.md` + 上文约定），不因来源不同而放宽或收紧。
- 批次输入：`screening/backlog_2026-12-06/S3/batches/batch_NN.jsonl`，每行一条记录，含 `digest_file`、`text_file`、`full_text_file`。
- 部分记录是**会议摘要增刊**（一个 PDF 里有几十到几百条摘要）：只判与记录题名对应的那一条摘要；用 `grep -a -n` 按题名关键词在 `text_file` 中定位。摘要通常没有可识别的题目集或基线 → 按 IN3/X5、X6 如实判，不确定就 include 并写明。
- 仅有网页全文的记录（`full_text_file` 以 `.html` 结尾）读 `text_file` 即可。
- 只读本条记录的文件。不要打开 `screening/S3/`（主池）下其他评审的产出，也不要打开另一位评审在补筛池下的目录。
