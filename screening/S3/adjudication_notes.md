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
