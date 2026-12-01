# S3 裁定记录（ARB）· 21 条决定分歧

**裁定人**：执行代理代行 ARB。**日期**：2026-10-02。
**规则来源**：`screening/S3/adjudication_rules_v1.md`（A-R1 … A-R13，全部写定于看到分歧清单之前）与
`screening/fulltext_instructions_v2.md`（IN1–IN7、X1–X10、C-2/C-3/C-4）。
**本轮新增**：A-R14、A-R15（下文第 2 节，先一般性陈述，再列适用记录）。
**结果**：`screening/S3/adjudicated.csv`。include 2 / exclude 19（X1 13、X2 6）。

每条都回到全文核对（`grep -a`），只读系统结构与评测设置，**不记录任何结局数值**。
下面每条的 2–3 句供 PRISMA 条目 16b「看起来合格却被排除」直接引用。

## 1. 口径与记号

- `changed_from` 记的是**完整判定（decision + reason_code）**与哪位评审一致：`RA`/`RB` 表示与该评审
  的判定与码都相同；`neither` 表示我的答案与两位都不同（本轮 2 条：R01340、R02571）。
- 多码同时成立时按 A-R12 取判定说明表格顺序的第一个码，次要失格理由写在 `basis` 或本文件里。
- **A-R11 的新增限定（由用户在本轮补充，适用于全部记录）**：多代理臂在范围内基准上的数值
  必须与多代理臂**出自同一实验**，不能是论文别处另一实验的数字。
  已裁定的 R04787（双方一致 X1）即此例：有 supervisor/sub-agent 体系，但 MedQA 由单个 CodeAct 代理作答，
  多代理实验只跑 travel 与 mortgage 域。本轮两条 include（R01439、R02722）都通过了这条限定。

## 2. 本轮新增的两条规则

### A-R14 · IN2 的判定线：**题目来源**与**作答形式**都必须是考试式选择题

**一般陈述**：IN2 只由两类基准满足——(a) 判定说明 IN2 明确列举的基准；(b) 按 C-3，本身即
**考试量表**的工具：题目是为考核医学知识而撰写、有与具体病人无关的标准答案、客观判分
（例：经三名专科医师效度验证的 Script Concordance Test；已纳入集中的 RxQA 600 题药师题库，R00244/R03086）。
下列三种情形**不**满足 IN2，判 **X2**（即便 IN1 成立）：

1. **病历/登记库派生的选项集**：把真实病历改写成固定标签的分类任务，干扰项从其他病历或同科疾病中抽样，
   或用检索/聚合能力命题。这类题考的是记录理解，不是医学考试知识。
2. **文献问答共享任务**（BioASQ 一类）：题目是研究者针对文献集合提出的，不是考题。
   PubMedQA（选择题形式）之所以可用，依据是 IN2 的**明确列举**与 codebook 约定 C-1，
   不是「封闭式文献问答一律算考试」的一般原则。
3. **考题被改写成别的任务**：源题取自考试，但作答形式换成二元断言核查、抽取、自由文本等，
   被判分的已不是考试作答。

**结构性理由**：codebook v1.0 §5 的评测组（EG）表是冻结的，上述三类都没有对应的 EG，
按此纳入的记录无法进入任何合成。

**与既有一致判定的关系**：本条是**成文化**，不是新划线。双方一致判 X2 的先例已经按同一条线判过：
病历派生类 R00605（MIMIC-III 524 题 EHR QA，明确写「六代理流水线满足 IN1」仍 X2）、R01203（IPDS，R00140 的姊妹 report）、
R02052、R02374、R02770、R02904、R00026；文献问答类 R01719、R04690（双方都写「BioASQ Task B 不是考试 MCQ」）。

**本轮适用**：R00140、R01734、R03285（情形 1）；R02245、R02421（情形 2）；R04807（情形 3）。

### A-R15 · IN1 必须由**产出被报告结果的主路径**满足；残余分支里的裁决不算

**一般陈述**：IN1 要问的是「被报告的那批题目是由什么机制答出来的」。若系统主路径是**无交互**的
（各代理独立作答，由投票或非 LLM 打分器合并），而唯一的内容层面 LLM 裁决只是在**残余子集**上触发的
兜底分支（tie-breaker、fallback judge），则对被报告的题目集 IN1 不成立 → **X1**。
论文若单独报告了该兜底子集，它也不构成评测组（EG 键要求 benchmark × 变体 × split × 抽样方式；
「仅平票题」不是抽样方式，且子集随系统而变，无法与单代理基线同题比较），只能作描述层观察。

**不覆盖的情形**（避免误用）：主路径本身就是审议、只是**达成共识即停**或**仅在分歧时才辩论**的系统，
IN1 照常成立——那是 `m_early_stop`（codebook 约定 C-3），默认路径有内容交换。
本条针对的是相反的形状：默认无交换，交换是例外。

**依据**：与 A-R1 同一套研究设计逻辑（量尺不能同时是被量的对象），以及 codebook 约定 C-2
「无信息交换的投票或集成是对照臂，**与论文自己的称呼无关**」。双方一致判 X1 的先例：
R01570（五角色独立作答后投票）、R02280（四专科独立作答 + 加权投票公式）、R02860（关键词加权投票）。

**本轮适用**：R01881。

## 3. 逐条裁定

### R00140 · MAP / IPDS（npj Health Systems 2025）→ exclude · X2 · A-R14 · RB
MAP 是三个临床代理（分诊→诊断→治疗）的串行链，加一个 chief 代理做批评；按 Methods 末段，
**chief 代理只参与训练期的 expert guidance 模块，推理时不在环内**，被评测的是三个串行代理加
ClinicalBERT 输入筛选与 RAG。决定性的仍是 IN2：IPDS 是 MIMIC-IV 派生的三项分类任务
（9 科室 / 17 疾病 / 16 治疗），论文 Table 1 正是**以「不同于考题式基准」为卖点**提出它的；
那 100 例的选择题格式（Fig 5a）只是为了让三位临床医师能做同一道记录判读题。
与姊妹 report R01203（双方一致 X2）按 A-R13 保持同一判定。
> **遗留缺口**：「多代理结构只存在于训练期、推理期为单代理或无裁决流水线」这一情形目前没有规则覆盖。
> 本条不靠它裁定（靠 A-R14 与 A-R13 即足），但若 ARB 日后重开 R01203，需要补一条规则。

### R00275 · Patient Cognitive Bias（JMIR 2026）→ exclude · X1 · A-R2 · RA
双系统里 System 1 只与模拟病人对话、采集病史，完整对话记录（含它自己的中间回答）交给 System 2（o1-mini），
**最终的 MedQA-USMLE 答案由 System 2 独自产出**；Discussion 自己把这一步描述为「独立评估对话记录」。
多出来的代理（病人代理、问诊代理）构成环境，不是对另一代理答案的裁决，正是 A-R2 所指，
该记录也在 A-R2 的已知成员名单内。**合并后标记 `family = simulated_encounter`，在条目 16b 单独计数。**

### R01133 · MedEvalArena（medRxiv 2026）→ exclude · X1 · A-R3 · RA
六个模型互相出题，再组成 LLM-as-judge 裁判团**只裁定所生成题目的有效性**；
通过效度检验的 300 题随后由每个模型**单独作答**（「multiple LLMs take all questions as examinees」）。
裁判的对象是题目而不是答案，报告的考试表现因此是单代理的——A-R3 已把本记录写为先例。

### R01340 · ED-Triage-Agent（medRxiv 2026）→ exclude · X1 · C-2 · neither
ETA 自己写明选择确定性编排而非辩论式架构，为的是「sequential processing rather than iterative deliberation」；
Orchestrator 只做状态路由与看板汇总，CRA（鉴别诊断）→PAA（暂定 ESI）→TCA（最终 ESI）是一条串行链，
**没有任何代理评价、批评或裁决另一代理的产出**，与双方一致判 X1 的 R00134 同形。
评测工具（ESI Implementation Handbook v4 的 60 例，含 30 例能力考核案例）按 C-3 本来可以 include + INHOUSE，
而且确实只有置信度权重的敏感性分析、没有单代理对照（R-B 的 X6 成立）；按 A-R12 取表格顺序第一个成立的码，故 X1。

### R01345 · MAPLE（arXiv 2026）→ exclude · X1 · A-R1 · RA
一个 policy 模型对同一道题采样 M 条推理轨迹，Med-PRM 给每步打分，
再由 SC+RM 重排与多数投票得到伪标签去更新策略。这是单模型自聚合加一个打分器，
没有第二个有独立上下文的代理去裁决另一代理的产出——A-R1 正是为这种形状写的，
且该文把自己定位在 TTRL / 自一致性谱系内，本综述把这一族作为对照臂。

### R01439 · Agent Hospital / MedAgent-Zero（arXiv 2024）→ **include** · A-R11 · RB
论文自己的系统不满足 IN1：进化后的医生代理用自己的病例库与经验库作 RAG 单独作答，
护士与病人代理只传递病例信息。但附录 C.5 的 Table 4 在**同一实验**里把 MedAgents
（多学科协作、满足 IN1）与 Direct / CoT / Medprompt 单代理臂并排跑在整个 MedQA 数据集上、跨三个底座模型，
数值可提取、题目集可识别 → 按 A-R11 纳入。
> **给提取阶段**：满足 IN1 的是 **MedAgents 基线臂**，不是 MedAgent-Zero；MedAgent-Zero 记为单代理对照。

### R01734 · Tree-of-Reasoning（ACM MM 2025）→ exclude · X2 · A-R14 · RA
四个专科医生代理确实互相交叉验证推理树（IN1 成立，Table 1 还并排跑了 MedAgents 与 MDAgents）。
但 Sec 4.1.4 把任务**定义**为对 952 例真实住院病历的多标签分类：正确标签是该病人的全部确诊疾病，
干扰项从同科室疾病中随机抽取，用 precision / recall / F1 判分。
题目来自病历而非考试，也没有报告选择题准确率，故 IN2 不成立。

### R01881 · Multi-Specialty MoE + DSPy dispatcher（CHASE 2026）→ exclude · X1 · A-R15 · RB
dispatcher 把题路由到专科代理，各代理**独立作答**，决策模块先多数投票、再按自报置信度打破平票；
只有在平票且置信度完全相同时才调用 GIM 代理复核（Sec E 报告这类题共 35 道）。
1,273 题 MedQA 的主路径因此是无交互的集成投票，属判定说明 X1 行所列「只有无交互的多次采样或投票」，
与双方一致判 X1 的 R01570 / R02280 / R02860 同形。平票解析方式的对比有参考价值，但两个子集题目不同、无法同题比较。

### R02245 · Answer-Type-Aware Pipelines for BioASQ 14b（arXiv 2026）→ exclude · X2 · A-R14 · RB
yes/no 分支确有验证代理、list 分支有验证与聚合代理裁决彼此的候选答案，IN1 成立。
但全部评测都在 BioASQ 13b/14b Task B 的 yes/no、factoid、list 题上，按官方 exact-answer 协议判分——
这是针对文献集合提出的问答共享任务，不是考试题集。
双方一致判 X2 的 R01719 与 R04690 已按同一理由处理，本条与之一致。

### R02421 · LLM Ensemble for RAG, BioASQ（CLEF 2025）→ exclude · X2 · A-R14 · RA
Gemini 综合代理在多个模型的候选答案之间消解矛盾并择一，属 C-2 的「选择型」，IN1 成立。
但 Tables 1–4 只报告 BioASQ 13 Phase A+/B 的 yes/no、factoid、list 结果，没有任何考试式选择题基准。
与 R02245 同一条线。

### R02431 · Dynamic Red-Teaming（Nature Health 2025）→ exclude · X1 · A-R3 · RB
orchestrator 带六个变异工具与检测代理，构成的是**审计方**：它改写 MedQA 题干、判定目标模型是否失守。
每一个被 MedQA 打分的臂都是单个目标模型独自作答（Sec 10.1.1 先用原题筛出答对的题作种子集）。
代理团作用于题目与判分而非答案，报告的准确率是单代理的——与 A-R3 同一原理。

### R02571 · MedRAG-Agent（IEEE GCAT 2025）→ exclude · X1 · A-R1 + C-2 · neither
两位评审都把 Verifier 读成独立代理，原文不是：Sec III 写的是
**「Synthesizer and Verifier Agent」一个代理**先生成回答、再把自己的每句话与来源片段交叉核对；
KG Navigator 与 Document Retriever 只提供结构化上下文。这是自我核查加单代理 + RAG，不是对另一代理的裁决。
次要理由：Table I 的主指标是 1–5 分量表的 Accuracy 与 Completeness 加 Faithfulness 百分比，
没有客观选择题判分（A-R12 所说 X4 可达的情形）；但按表格顺序 X1 在先。

### R02575 · ER-MedRAG（J. King Saud Univ. CIS 2026）→ exclude · X1 · C-2 · RB
extractor 把检索到的片段转成 condition–relation–conclusion 三元组，**单向**交给 respondent 作答；
两者各自用 DPO / GRPO 训练，但推理时没有任何一方对另一方的产出做内容层面的裁决。
即判定说明所列「第二个 LLM 只提供检索结果」的单代理 + RAG，与校准轮先例 R02378 同形；
Sec 4 的基线也全是 RAG 与 RL 变体，没有满足 IN1 的系统可援引 A-R11。

### R02722 · From Conflict to Consensus / 多轮 Agentic RAG（arXiv 2026）→ **include** · A-R11 · RB
论文自己的方法不满足 IN1：solver 自采样候选、retrieval 代理供证据、ModernBERT 验证器排序，
Algorithm 1 以 MajorityVote 收尾。但 Table 1 在**同一实验、同一 Qwen3-8B 底座、同一全量测试集**下
把 MDAgents（自适应专家团辩论，满足 IN1）与 CoT / SC 等单代理臂并排跑在
MedQA、MedMCQA、Medbullets、MMLU-Pro、MedXpertQA 上（题数见附录 B），
并另有 MDAgents 的 token 成本——正是 A-R11 所说「本综述最想要的证据之一」。
> **给 study_groups.py 的提醒**：本文把自己的方法缩写为 **MA-RAG**，与 R02794 的 MA-RAG
> （Multi-Agent Retrieval-Augmented Generation，开放域）**是两项不同研究**，不得合并 study_group。

### R02794 · MA-RAG（arXiv 2025）→ exclude · X1 · C-2 · RB
Planner 做任务分解、Step Definer 生成子查询、Extractor 过滤证据，**只有 QA 代理产出答案内容**；
前三者提供的是计划、查询与证据，不是被裁决的答案。属单代理 + RAG（C-2），
与双方一致判 X1 的 R02081（抽取与检索代理只把知识传给一个作答 LLM）同形。
Table 3 的 PubMedQA / MedMCQA 基线是从公开报告引用的单模型 RAG 系统，不构成 A-R11 的多代理臂。

### R02922 · GraphMed-LT（2025）→ exclude · X1 · A-R2 · RB
只有一个可训练的医生代理作答；病人模拟器与三元组代理只提供信息与结构化记忆。
七个基线（MEDIQ、ProMed、MedAgentSim、DDO、MEDDxAgent、UoT、CoD）在本文中统一使用同一个病人代理、
同一候选答案集与同一作答协议，全部是**多轮信息获取**类系统，没有哪一个有对医生代理答案的裁决环节，
因此 A-R11 无可援引之臂。iMedQA / iMedMCQA 的题目本身（MedQA、MedMCQA）在范围内，失格的是系统结构。

### R03285 · MedCache（2026）→ exclude · X2 · A-R14 · RB
路由到的专科代理确实联合推理、由 coordinator 汇总（IN1 成立）。
但 LEMMA-Bench 的 188 道选择题是专家**从 MIMIC-IV v3.1 的证据单元**命制的，
三类题分别考长上下文证据检索、跨时间证据聚合与跨专科推理；外部数据集是 eICU-CRD、EHRNoteQA、LongHealth。
全部是病历理解与记忆能力评测，不是医学考试题集。

### R03530 · MedTrust-RAG（2025）→ exclude · X1 · C-2 · RA
双代理的顺序是 verifier → generator：verifier 判定**检索到的证据**是否足以支撑有引用的推理，
不足时输出 Negative Knowledge Assertions 与 Medical Gap Analysis 去改写查询；
通过后 generator 才被激活并据此作答，**它的答案从不被复核**。
裁决对象是证据而非另一代理的答案，属 RAG 证据门控（C-2），与 R02378 同形；Sec IV 基线也都是单模型 RAG 变体。

### R04726 · CascadeDebate（ACL 2026）→ exclude · X1 · C-2 · RA
标题写的是 Multi-Agent Deliberation，Eq 2 写的是另一回事：
多代理阶段用四个角色提示让模型**各自独立作答**，Consensus 即多数投票，置信度就是一致率；
全文没有任何一轮代理间交换。按 codebook 约定 C-2，无信息交换的投票或集成是**对照臂，与论文自己的称呼无关**；
Table 1 中的「multi-agent」基线就是同一个集成，因此也没有可援引的 IN1 臂。MedQA 与 MedMCQA 各 1,000 题在范围内。

### R04728 · Open, Reliable, and Collective（arXiv 2026）→ exclude · X1 · C-2 · RA
MultiAgent 臂的实际回路是：Planner 分解 → Generator 发起工具调用 → 工具执行并由 Verifier/guardrail
校验后把**工具结果**写入共享记忆 → Composer 据记忆写出最终答案。
被校验与被汇总的是工具输出，不是另一代理的答案；ReAct 与 OctoTools 臂同理（planner–executor 式工具编排）。
属判定说明的「单代理 + 工具」，与双方一致判 X1 的 R03386（Table Reviewer / SQL Writer / Answer Synthesizer）同形。
Table 3 确实给出 MedQA 的分基准结果，但没有满足 IN1 的臂可纳入。

### R04807 · MArgE（arXiv 2025）→ exclude · X2 · A-R14 · RB
三个 LLM 就同一断言生成支持与反对的论证，GPT-4o-mini 评估论证强度后由 QBAF 梯度语义聚合，IN1 成立。
但三个数据集（TruthfulClaim、StrategyClaim、MedClaim）都是把问答对**改写成独立事实断言**、
各 250 真 250 假，判分是 0.5 阈值上的二元断言核查。MedQA 的考题形态已不存在，
得到的数值也无法归入任何 MedQA 评测组（EG 键要求 benchmark × 变体（含选项数）× split × 抽样方式）。
论文把 MedClaim 与源自 TruthfulQA、StrategyQA 的两个集合并列为「binary claim verification datasets」，
自证了任务族属于事实核查而非医学考试。
> **保留 R-B 已标的 `background_candidate = yes`**：结构化论证树与 multi-LLM Debate 的 token 成本对照
> （Table 3）与本综述的成本主旨直接相关，应进 plan §12.5 的方法学背景层。

## 4. 裁定后必须做的事

1. **A-R13 跨 report 一致性核查**：已查本轮 21 条在 pool 中的姊妹 report。只找到一对：
   **R00140（npj Health Systems）↔ R01203（Research Square，双方一致 X2）**，同为 MAP/IPDS 研究，
   本轮对 R00140 判 X2，IN1/IN2 判定与 R01203 一致。其余 20 条未发现同 study 的其他 report。
   `study_groups.py` 跑完后仍需按 A-R13 第 3 款再核一遍全集。
2. **A-R2 族报告**：`family = simulated_encounter` 新增成员 **R00275、R02922**
   （与已知的 R00266、R00387、R00411 合并计数，在条目 16b 单独报告）。
3. **A-R14 的回溯适用**：按 A-R13 附注 (a)，最终规则集须对全部记录统一套用。
   已核的一致判定（R00605、R01203、R02052、R02374、R02770、R02904、R00026、R01719、R04690）
   与 A-R14 相符，无需改判；INHOUSE 纳入的 R00244/R03086（RxQA 药师题库）属 A-R14 的 (b) 正面情形，亦相符。
4. **规则文件更新**：A-R14、A-R15 须补入 `adjudication_rules_v1.md`（或 v2），
   并在论文方法学里与 A-R1 一同交代「多代理」与「考试式基准」两条操作化边界划在哪里、为什么。
5. **study_group 警示**：R02722 与 R02794 都自称 MA-RAG，是两项不同研究，不得合并。

---

# 全量规则重套（第二轮）

**裁定人**：执行代理代行 ARB。**日期**：2026-10-02（第一轮之后）。
**起因**：第一轮只裁了 21 条**决定分歧**。两人一致的判定从未按 A-R1、A-R13、A-R14、A-R15 回套——
而这四条里有三条是在那些记录判完**之后**才写定的。A-R13 附注 (a) 已承诺"裁定阶段对全部记录统一套用最终规则集"，
本轮执行该承诺。
**结果**：`screening/S3/full_sweep.csv`。147 条两人一致的 include 中**改判 11 条**（X1 5 条、X2 6 条），
另对 4 对同 study 候选逐对定性。全程只读系统结构与评测设置，**不记录任何结局数值**。

**三选法**：(1) 规则点名的记录直接回原文；(2) 其余 147 条先按 `basis`／digest triage——
A-R14 用"基准名是否在 IN2 列举内／是否 INHOUSE／是否出现 interactive、dialogue、vignette、MIMIC、BioASQ、derived"，
A-R15 用"vote、tie、fallback、escalate、low-confidence、only when"；(3) 命中者回全文。
命中 A-R14 筛的 27 条、A-R15 筛的 24 条、两筛合并去重后实读 20 条全文。
未命中的记录其 `basis` 都明确写出了列举基准与主路径的内容级裁决环节，规则不咬。

## 1. A-R1 点名但从未裁定的两条：**均判 X1**

### R00942 · Med-PaLM 2（Nature Medicine 2025）→ exclude · X1 · A-R1
Methods"Ensemble refinement"一节自证：ER"builds on other techniques that involve **conditioning an LLM on its own
generations** before producing a final answer, including CoT prompting and self-refine"，
并明言"This can be interpreted as a **generalization of SC**, where the LLM is aggregating over answers from the first
stage instead of a simple vote"；两阶段均为同一实例的温度采样，第二阶段多次采样后**再取多数票**定案。
全文 `multi-agent`／`debate`／`agents discuss` 零命中，无 A-R11 可援引之臂。
A-R1 正是为这一形状而写，且第二阶段以投票收尾，与 A-R15 同向。

### R01015 · EnsReas（JAMIA 2024）→ exclude · X1 · A-R1（A-R15 同向）
"expert panel"是带引号的比喻：Algorithm 1 即 self-consistency，论文自述
"Our approach differs from that described by Wang et al. in that **we do not vary the prompt**"——
10 个"专家"是同一模型、同一提示的 10 次采样，连不同角色都没有，更无独立上下文。
聚合提示词由**同一模型**执行。全文无 `multi-agent`。
另有一处与 A-R15 完全同形：EnsReas **只对 Qinc（答案不一致）子集**重提示，
一致子集沿用 ZS-CoT-SC 多数票，故被评分的全集其主路径是无交互的 SC 投票。A-R1 已足以定案，A-R15 为旁证。

> 两条都属早期批次按"不确定即纳入"暂判 include，正是 A-R13 所说"早期批次是在较薄的规则集下判的"。

## 2. 四对同 study 候选的逐对处置

### 对 1 · R00942 + R03049（Med-PaLM 2）→ **同一 study，统一 X1**
同题（Toward/Towards）、同机构（Google Research + DeepMind）、同作者（Singhal、Azizi、Karthikesalingam、Natarajan）、
同系统、同 ER 机制、同 MultiMedQA 基准。R03049 为 arXiv v1（2023-05），R00942 为期刊版（2025）。
**R00942 改判 X1，R03049 维持 X1**，A-R13 第 1 款的跨 report IN1 一致性达成。

### 对 2 · R00387 + R01606（AgentClinic）→ **同一 study，但失格理由不同且各自正确**
同题同摘要，R01606 为 arXiv v5（Schmidgall 等，Stanford/JHU/ETH），R00387 为期刊版（PMC 2026）。
- **R00387 维持 X1**：期刊版**没有附录**，`MedAgents` 仅出现在 Discussion 的相关工作里（一次），`multi-agent` 一次且在局限段。
  故此 report 内不存在任何满足 IN1 的系统，A-R2 判 X1 正确。
- **R01606 改判 X2 · A-R14**：附录 F.4 确实在同一实验里跑了 Multi-Agent Debate 与 MedAgents，
  但**全部在 AgentClinic-MedQA 的对话设定下**。该设定里医生代理经多轮问诊后给出**非结构化自由文本诊断**，
  由 moderator 代理按附录 L.4 的提示判 Yes/No（"determining if the correct diagnosis and the doctor diagnosis are the same disease"）。
  MedQA 的选项与答案键已不参与判分。F.3 只做信息覆盖率分析，没有多代理臂的静态 MedQA 数值。
  这正是 A-R14 情形 3；同时 A-R11 限定 1（范围内基准）亦不成立。
> **A-R13 未被违反**：两份 report 对 **AgentClinic 系统本身**的 IN1 判定一致（按 A-R2 不成立）。
> 差别来自 arXiv 版多出一个**外部基线臂**（A-R11 情形），这属于 A-R13 第 2 款所允许的 report 级实验差异
> （"期刊版常新增基准"的镜像），不是 study 级系统结构的分歧。IN2 一经 A-R14 否决，两份 report 同为排除。

### 对 3 · R00300 + R00457（neuro-symbolic）→ **两项不同 study（A-R10），但原先的相反判定不成立：两条都是 X1**
**不是同一 study**：同一作者对（M.U. = Mete Ucdal、E.E. = E. Ekingen）、同四家土耳其中心、同研究期（2025-10 至 2026-01），
但疾病不同（急性胆管炎 vs 急性胆囊炎）、量表不同（30 道 ABIM 胃肠专科考题 vs 30 道 TG18 专家组命制自建题）、
对照组不同、符号知识库不同（胆道狭窄/黄疸 vs 胆囊壁厚/Murphy 征）。按 A-R10 分开计 study、不合并 study_group。
**但差异化的判定站不住**：两文的"Consensus arbitration module"段落**近乎逐字相同**——
"When (the dual) agents produce conflicting outputs, a meta-reasoning arbitration layer adjudicates ... four-stage process:
confidence-weighted voting / symbolic constraint checking / Monte Carlo dropout / **a learned arbitration function**"。
R00457 之所以被纳入，靠的是 2.4.10 的 ARBITRATION PROMPT（一个 LLM 读两个代理的答案与推理）；但：
1. **主路径无交互**：2.4.2 与架构图写明两个代理"independently generate candidate answers"，
   自述目的是"redundancy"与"cross-validation, as **agreement** between architecturally distinct models increases confidence"；
   补充 Table S1 记录的是逐题"inter-agent agreement status"。两代理之间**从无**任何一轮交换。
2. **裁决只在冲突时触发**，且其决定性环节是置信度加权投票与符号/学习式打分器（C-2 的"聚合由非 LLM 打分器完成"）。
**故 R00457 改判 X1（A-R15 + C-2），R00300 维持 X1。** 与双方一致判 X1 的 R01570／R02280／R02860／R01881 同形。

### 对 4 · R01224 + R02864 → **相似度 0.82 是 study 身份的假阳性；两条判定各自维持**
共享第一作者 Kaiwen Zuo 与 Yirui Jiang，副标题几乎相同（"A Hierarchical Multi-Agent LLM Framework with Knowledge Graph
Enhancement for ... Medical Diagnosis"），但系统名、合作者群、领域与实验都不同：
R02864（KG4Diagnosis，arXiv 2024，Cambridge 的 Fan Mo／Pietro Liò）覆盖 362 种常见病、**没有任何实验**；
R01224（HEAL-KGGen，bioRxiv 2025，另四位合作者）是多组学遗传生物标记领域、报告了 80 题结果。
按 A-R10 为两项不同 study，**R01224 维持 include、R02864 维持 X5**，差异合法。
R02864 的 X5 已复核："a comprehensive benchmark is currently being developed"、
"Future research will involve conducting experiments on the state-of-the-art MedQA dataset"。
> 两条须登记进 `author_clusters.csv`（本轮已加 AC02）。

## 3. 本轮把两条判定线写死（都是成文化，不新划线）

### A-R14 的"考试作答形式"= **被判分的是不是在考题选项里择一、对照答案键**
这条线在本轮反复用到，必须写明，否则"考试来源"会把一整族对话式评测带进来：
- **不满足**（情形 3）：R01606 的 AgentClinic-MedQA（自由文本诊断 + moderator 判等价）、
  R01690 的 MeDxBench（只保留 case description 与 ground-truth diagnosis label，Judge 做语义匹配，论文自称 open-ended）、
  R03216（MedQA 病例拆解成问诊对话，报 Overall / Top-K 诊断准确率，全文无"multiple choice"）。
- **满足**：R00241 的 iMedQA／iCraftMD——虽是交互式问诊，但 Sec 5.3 明写沿用 MEDIQ 的
  "interactive **multiple-choice** setting"、"prompts ... adapted to match the multiple-choice format"，择一与答案键都在。
> 判据因此是**判分对象**，不是"交互与否"。交互式信息获取本身不否决 IN2；把选项换成自由文本才否决。

### A-R15 的 carve-out 边界 = **主路径上有没有代理之间的内容交换**
A-R15 不覆盖"达成共识即停"与"仅在分歧时才辩论"（`m_early_stop`）。本轮的分界：
- **属 carve-out、维持纳入**：R04865（CAMP，Panel 1 辩论至多三轮、收敛即停，加权多数票只是终止分支）、
  R02006（人格代理每题交换论证，早停仅终止辩论；置信度路由只在讨论里作为未来降本设想）、
  R03242（analyze → discuss → vote，讨论无条件发生，投票是路由规则）。
- **属 A-R15、改判 X1**：R00457（两代理**从不**交换，冲突时由第三层打分器裁）、
  R02488（置信度门控把多数题直接交给主模型单独作答，helper 只接低置信题，且无"全量协作"臂）、
  R04815（Table 7 的 MedQA／PubMedQA 是"zero-shot vs 角色提示**单代理**"的提示有效性验证，
  分层升级实验只跑安全基准；与已裁的 R04787 同形）。
> 分界不是"有没有条件分支"，而是**默认路径上是否存在代理对代理的内容交换**：
> 审议型系统提前收敛仍是审议；集成型系统偶发兜底仍是集成。

## 4. A-R14 改判的另外三条（非"考题改写"类）

- **R01528 · CureAgent / CURE-Bench → X2**：题目取自 FDA 说明书与 ToolUniverse 资源、
  考的是检索与工具使用（错误分类里 65.8% 占比的类别就叫 Reasoning & Retrieval Failure，例题是"Ogivri 输注反应该怎么处理"
  "Stiolto Respimat 剂量指示归零后怎么做"）。既不在 IN2 列举内，也不是考试 → A-R14 情形 1 的"用检索／聚合能力命题"。
  与 R03285（LEMMA-Bench 考长上下文证据检索）同一条线。两位评审加的 `INHOUSE:` 标记用错了：C-3 针对**自建考试量表**，
  不针对由监管文档派生的竞赛基准。
- **R01651 · MedCoAct / DrugCareQA → X2**：论文 Table I 自己把 MedQA／MedMCQA／MedBullets 的 Source Type 标为
  "Examination"，把自家 DrugCareQA 的来源标为中文在线医患对话，并以"mainstream benchmarks ... are primarily based on
  medical examination ... lacking authentic patient-doctor interaction data"为卖点。2,700 例由真实咨询对话改写、
  干扰项由模板生成 → A-R14 情形 1。与 R00605／R01734 同形。
- **R00365 · Agentic GPT-5.0（critical care）→ X2**：全文"multiple choice"零命中。45 道专家组病例为**自由文本作答**，
  由两位盲法评分者按五级部分计分量表（0–4）与 SSC bundle 分项（1／0.5／0 分）评分，报 inter-grader kappa。
  这不是考试式客观判分，与双方一致判 X2 的 R00010（rubric + 专家评分）同形。X4 亦成立，按 A-R12 取表格顺序在先的 X2。

## 5. 维持纳入但 **IN1 归属须改写**（给提取阶段）

两条记录的 include 结论不变，但满足 IN1 的**不是论文自己的方法**，`basis` 已在 `full_sweep.csv` 改写：
- **R01839 · COMED**：COMED 本身按 A-R15 不满足 IN1（Accept／Verify 吞掉多数题）。
  可纳入靠的是 Table 3 的 **AlwaysCollab Top-1** 臂——每题都协作、用 summary-routing resolver 广播同侪推理，
  与 anchor 单模型臂同跑 255 题 MedQA 留出集。提取时 IN1 臂记为 AlwaysCollab Top-1，COMED 记为选择性协作对照。
- **R04775 · iMAD**：iMAD 选择性触发辩论，按 A-R15 不满足 IN1。可纳入靠 Table 1 的 **full MAD**（Liang et al. 2024）臂，
  与单代理 CoT 同实验跑 MEDQA 并给出 token 成本。提取时 IN1 臂记为 MAD 基线。
> 与第一轮 R01439（MedAgents 基线臂）、R02722（MDAgents 基线臂）的处理方式一致。

## 6. **规则未覆盖的缺口**（本轮不自行划线，提请 ARB 立规）

### 缺口 1（最重要）· A-R14(b) 没有任何**效度证据**要求
A-R14(b) 的三个要件是"题目为考核医学知识而撰写／标准答案与具体病人无关／客观判分"，
**没有**要求外部效度证据。于是以下四条都"字面满足"而被维持纳入，但它们的答案键无人复核：
- **R01224**：80 题由 GPT 用提示工程**自动生成**，干扰项亦由模型生成，答案键即生成模型自己的输出，无专家复核。
  更麻烦的是本文对自己题目的来源给了**两种互相矛盾的说法**：4.2 节说 LLM 生成，4.3 节说"derived from authoritative
  Geneturing genomic databases"（后者若成立则落 A-R14 情形 1）。提取阶段必须先解决这处矛盾。
- **R01381**：103 题由作者据 DrugBank 自建，且**刻意对抗**（"historically correct answers now refer to banned substances"），
  测的是监管知识时效性而非考试知识，主指标含 HER 与 Component Fidelity。
- **R04215**：MCQ1 直接取自 Diabetica-7B 的**微调训练集**（用训练集当测试集），MCQ2 为"第三方提供"、来源未述。
- **R03441**：100 题"modeled after USMLE-style"，作者自组，无效度证据。
对比 A-R14(b) 的正面例（R01554 三位肝病专家效度验证、R00244／R03086 执业药师复核、R01935 对照官方答案键、
R00626 真实专科委员会考题、R01186 BoardVitals 题库），这四条明显落在另一侧。
**建议立 A-R16**：自建量表须有外部效度证据（专家命制／专家复核／官方答案键）方可满足 A-R14(b)；
否则即便纳入，`eg_tier` 强制为 `evidence-map`，不得进入任何合成。本轮未按此改判，因为 A-R14 自述是"成文化，不是新划线"。

### 缺口 2 · "对话式评测"该不该整族单独报告
A-R2 为模拟诊室立了 `family = simulated_encounter`。本轮因 A-R14 情形 3 排除的
**R01606、R01690、R03216** 都是"考题来源在范围内、作答形式改成对话/自由诊断"，
结构上与 A-R2 族高度相邻，却被记在 X2 而非 X1 下，PRISMA 条目 16b 会把它们和真正的"非考试任务"混在一起。
**建议**：给这三条加 `family = exam_reframed_interactive`，在 16b 单独计数。

### 缺口 3 · A-R15 对"门控比例"没有证据门槛
R02488（论文自报多数题走高置信路径）与 R01839（Table 3 报了 collaboration rate）都给出了门控比例，
所以能判。但 R01224 的路由"单领域问题交给单个专科代理、仅跨领域问题触发多代理协作"
**从未报告 80 题中各占多少**，A-R15 因此既不能成立也不能排除。本轮按"证据不足不改判"维持纳入并在此留痕。
**建议**：A-R15 补一款——门控系统若不报告主路径占比，该 report 的 IN1 记为 `unverifiable`，
在敏感性分析中单独剔除一次。

### 缺口 4 · R02785 的判分形式无法从可得文本核验
R02785 的 1,000 道 MedQA 题被按 NBME 四个胜任力维度重新分层，但作答提示在 Supplementary Table 15，
本地无该附件；全文"option"零命中。本轮按"没有改写证据即不适用 A-R14 情形 3"维持纳入，提取阶段须核验附件。

## 7. 本轮之后必须做的事

1. **S3_final.csv 未改**（本轮交付物只有 `full_sweep.csv` 与本节）。须由 ARB 据 `full_sweep.csv` 重算
   `S3_final.csv`、`exclusion_table.csv`、`study_groups.csv` 与 `analysis/flow_counts.py` 的 PRISMA 计数：
   include 自 149 降至 **138**，X1 自 243 升至 **248**，X2 自 147 升至 **153**。
2. **A-R13 跨 report 一致性复核须重跑**：本轮新增两组同 study 配对（R00942↔R03049、R00387↔R01606），
   `study_groups.py` 跑完后按 A-R13 第 3 款再核全集。另注意 R00300↔R00457 与 R01224↔R02864 **不得合并**。
3. **author_clusters.csv 已按 A-R10 补登**：AC01 增列 R00300、R00457（同 M. Ucdal／E. Ekingen 群）；
   新增 AC02 = R01224、R02864（Kaiwen Zuo／Yirui Jiang 群）。偏倚评价与聚类稳健推断按非独立性处理。
4. **规则文件**：A-R16 与 A-R15 的门控比例款待 ARB 定夺后补入 `adjudication_rules_v1.md`。
5. **论文局限须加一句**：第一轮只裁分歧、本轮才对一致判定回套最终规则集，
   改判的 11 条全部来自"两人一致却都在旧规则下判的"区间——这正是 A-R13 所预告的缺陷的实际规模，应如实报告。

## 8. 第 7 节之后的落地情况（2026-10-02 结算）

第 7 节写的是「本轮之后必须做的事」，以下记录实际结果，使计数有单一真实来源。

1. **纳入数由 138 进一步降至 136。** 第 7 节的 138 是全量重套（149→138）之后的数。其后两位**提取者**
   在读全文时各自独立提出 R00244 / R03086（AMIE, Nature）不满足 IN1（C-7 流水线无裁决：原文写
   "the Mx agent is invoked **as a tool** by the dialogue agent"；C-8 集成精炼；RxQA 仅由 Mx agent
   单独作答，不满足 A-R11 同一实验限定），按 A-R13 同 study 一并改判 X1。
   **当前权威计数：`screening/S3/S3_final.csv` 共 548 条，include=True **136** 条**，
   与 `extraction/v2/included_reports.csv` 的 136 条逐条一致（已核，无多无缺）。
   凡仍写 138 或 149 的文字均为过期，PRISMA 流程图一律以 `analysis/flow_counts.py` 从 `S3_final.csv` 现算为准。

2. **A-R13 跨 report 一致性已重跑**，并新增**第三条合并通道**。
   `study_groups.py` 原有两条通道（共享标识符；题名/摘要相似度 ≥0.82）查不出
   **R02761（ST075, SeM-Agents, ICASSP）与 R02924（ST080, MDTeamGPT, arXiv）是同一实验的两份报告** ——
   题名相似度 0.58、摘要 Jaccard 0.21，远低于阈值。依据来自**提取值**而非散文：
   MedQA 与 PubMedQA 上 9 对（基准，基线准确率）完全相同，其中 8 对连 `baseline_config` 相同，
   9 对全部为 gpt-4-turbo 自跑、无一引用。登记于 `screening/S3/study_merges_manual.csv`，
   由 `analysis/duplicate_study_check.py` 检出，E-B 先行标记、E-A 独立印证。
   **合并后：136 份 report → 134 项研究**（另一项多 report 研究为 R00258+R02777，题名相似度 0.91）。

3. **编号已对齐，且以提取清单为准。** `study_id` 此前由脚本顺序重编，与清单错位（86/91 不一致）。
   已改为**稳定分配**：每组沿用其成员已有的最小编号，被吸收的编号留空不复用。
   R02924 由 ST080 并入 **ST075**，**ST080 空出**（空号即合并痕迹），R02744（KAMAC）仍为 ST074。
   实测确认错位只是重命名：两套编号在 89 份已提取 report 上诱导的**划分完全相同**，
   唯一差异就是本次合并，聚类稳健推断未被污染。
   **规则**：分析阶段的聚类单元一律由 `report_ids` 连接 `study_groups.csv` 得出，
   不直接采信提取表的 `study_id` 列。

4. **批次清单已按改判后的 `S3_final.csv` 重生成。** 已核：`included_reports.csv` 与
   EA/EB 待做批次（EA 09–11、EB 08–11）均不含任何 `include=False` 记录。
   已排除的 R03086 在 EA/EB 的 batch_07 中各留 **1 行 `eg_tier=background` 说明行、零比较行** ——
   两位提取者独立作出同一处理，该行作为留痕保留，定量合并一律剔除 `eg_tier=background`。
