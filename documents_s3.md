# S3 全文登记表 documents_s3.md

由 `screening/tools/make_s3_register.py` 生成。登记 **S3 阶段 771 条待全文筛选记录**的全文获取情况。

> 这份表只覆盖正式流程（B 线）的 771 条。试点阶段（A 线）另外下载的 202 篇见 `documents.md`。
> 两者的 PDF 都放在 `documents/`，但证据地位不同 —— 见 `design/steps.md` §0.1。

| 分区 | 内容 | 数量 |
|---|---|---|
| **Part 1** | 已获取 PDF | **486** |
| **Part 2** | 已获取全文文本（PMC XML，无 PDF） | **63** |
| **Part 3** | 无开放获取途径 · 需手动下载 | **174** |
| **Part 4** | 有开放途径但下载失败 · 可重试 | **48** |

**tag**：`#multi-agent` `#debate` `#role-play` `#rag` `#tools` `#ensemble` `#cost` `#adaptive` `#verify` `#benchmark` `#survey` `#diagnosis` `#small-model` `#safety` `#difficulty` `#preprint` + 基准名。`grep -n "#cost" documents_s3.md` 可定位。

**★ 标记**：`★★` 两位评审都判 yes，`★` 一位判 yes（S2 摘要阶段）。

---

## Part 1 · 已获取 PDF

> 可直接读全文。PDF 在 `documents/`，纯文本在 `extraction/text/`（供 `find_tables.py` 定位结果表）。

| # | ID | 发表于 | tags | 标题 |
|---|---|---|---|---|
| 1 | `R00069` | 2026 IEEE 14th International Confe | #debate #medqa #multi-agent #pubmedqa #rag | MediHive: A Decentralized Agent Collective for Medical Reasoni |
| 2 | `R00116` | International Conference on Learni | #benchmark #cost #ensemble #medmcqa #mmlu #multi-agent #rag #verify | Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM C |
| 3 | `R00258` | Journal of the American Medical In | #benchmark #ensemble #headqa #medqa #multi-agent #pubmedqa #rag #small-model #usmle | Let large language models judge each other: multi-agent peer-r |
| 4 | `R00682` | International journal of medical i | #adaptive #benchmark #debate #difficulty #ensemble #medqa #multi-agent #pubmedqa #safety #verify | MedARC: Adaptive multi-agent refinement and collaboration for  |
| 5 | `R00875` | IEEE journal of biomedical and hea | #adaptive #cost #role-play #safety | Adaptive Compressed-Based Privacy-Preserving Large Language Mo |
| 6 | `R01136` | medRxiv | #benchmark #ensemble #medqa #preprint #usmle | Benchmarking Clinical Reasoning in Large Language Models: A Co |
| 7 | `R01193` | Research Square | #benchmark #cost #diagnosis #multi-agent #preprint #rag #role-play #usmle | Neurosymbolic Multi-Agent Large Language Model System Versus S |
| 8 | `R01364` | 2026 IEEE 16th Annual Computing an | #adaptive #debate #ensemble #medmcqa #medqa #multi-agent #rag #role-play #safety | Enhancing Medical Question Answering via a Multi-Agent Debate  |
| 9 | `R01381` | arXiv.org | #benchmark #debate #multi-agent #preprint #safety #verify | Trust but Verify: Mitigating Medical Hallucinations via Post-H |
| 10 | `R01394` | arXiv.org | #cost #ensemble #medmcqa #mmlu #preprint | Don't Always Pick the Highest-Performing Model: An Information |
| 11 | `R01407` | arXiv.org | #benchmark #cost #medqa #multi-agent #preprint #pubmedqa #rag #safety | DrugClaw and DrugAudit: A Primary-Source-Grounded Agent and Au |
| 12 | `R01428` | arXiv.org | #benchmark #ensemble #medqa #preprint #rag #small-model #verify | TR-ICRL: Test-Time Rethinking for In-Context Reinforcement Lea |
| 13 | `R01554` | Journal of Clinical Oncology | #benchmark #cost #multi-agent #rag #role-play #small-model | Tumor board–based multi-agent LLMs with guideline retrieval an |
| 14 | `R01595` | arXiv.org | #benchmark #cost #ensemble #medmcqa #mmlu #multi-agent #preprint #verify | From Talking Words to Sharing Thoughts: Scalable Multi-LLM Agg |
| 15 | `R01675` | 2026 IEEE International Conference | #benchmark #debate #diagnosis #medqa #multi-agent #rag #safety #usmle #verify | Multi-Agent Medical Debate System for Clinical Reasoning |
| 16 | `R01719` |  | #adaptive #cost #debate #preprint #rag | BIT.UA at BioASQ 14B: Modular Retrieval with pg_textsearch and |
| 17 | `R01799` | Computation | #benchmark #cost #medqa #multi-agent #pubmedqa #rag #safety #small-model #verify | GuidelineGuard: An Agentic Retrieval-Augmented Generation Fram |
| 18 | `R01839` |  | #adaptive #benchmark #cost #medqa #multi-agent #preprint #small-model #verify | COMED: The Missing Middle Between Routing and Collaboration in |
| 19 | `R01881` | IEEE/ACM International Conference  | #adaptive #benchmark #ensemble #medqa #small-model #usmle | Evaluating a Multi-Specialty Mixture-of-Experts Framework for  |
| 20 | `R01919` | 2026 1st International Conference  | #debate #ensemble #medmcqa #mmlu #multi-agent #rag #verify | RAG-Induced Failures in Multi-Agent Large Language Model Debat |
| 21 | `R01935` | European Journal of Endocrinology | #adaptive #benchmark #difficulty #multi-agent #rag #role-play #tools #usmle | ER04 Neurosymbolic multi-agent LLM versus unimodal LLM, endocr |
| 22 | `R01973` |  | #benchmark #medmcqa #medqa #preprint #usmle #verify | Agents Catching Agents: Shortcut Cascades and Benchmark Gaming |
| 23 | `R02006` | ICASSP 2026 - 2026 IEEE Internatio | #debate #multi-agent | Game-Theoretic Insights into Multi-Agent LLM Debate for Enhanc |
| 24 | `R02010` |  | #benchmark #diagnosis #difficulty #medxpertqa #mmlu #multi-agent #preprint | Candidate supply and answer selection shape the value of LLM j |
| 25 | `R02061` | arXiv.org | #benchmark #debate #medqa #multi-agent #preprint #safety #usmle #verify | The Consistency Illusion: How Multi-Agent Debate Hides Reasoni |
| 26 | `R02143` | Annual Meeting of the Association  | #cost #diagnosis #medqa #multi-agent #rag #verify | GraphDx: A Cost-Aware Knowledge-Enhanced Multi-Agent Framework |
| 27 | `R02245` | arXiv.org | #benchmark #ensemble #multi-agent #preprint #verify | From Voting to Agent Collaboration: Answer-Type-Aware LLM Pipe |
| 28 | `R02271` | arXiv.org | #benchmark #cost #diagnosis #preprint #role-play #safety #usmle #verify | Same Facts, Different Diagnosis: Measuring and Mitigating Narr |
| 29 | `R02280` | arXiv.org | #benchmark #diagnosis #ensemble #medmcqa #medqa #multi-agent #preprint #role-play #small-model #usmle #verify | Multi-Agent Reasoning with Consistency Verification Improves U |
| 30 | `R02417` | Annual Meeting of the Association  | #adaptive #benchmark #difficulty #multi-agent #rag #role-play #safety | SEMA-RAG: A Self-Evolving Multi-Agent Retrieval-Augmented Gene |
| 31 | `R02575` | Journal of King Saud University: C | #benchmark #difficulty #medmcqa #medqa #medxpertqa #mmlu #multi-agent #pubmedqa #rag #small-model | ER-MedRAG: A multi-agent reinforcement learning framework for  |
| 32 | `R02777` | arXiv.org | #benchmark #ensemble #headqa #medqa #multi-agent #preprint #pubmedqa #rag #small-model #usmle | Let LLMs Judge Each Other: Multi-Agent Peer-Reviewed Reasoning |
| 33 | `R02860` | 2026 IEEE 16th Annual Computing an | #adaptive #benchmark #medmcqa #medqa #multi-agent #rag #safety #small-model #usmle #verify | Quality Outweighs Quantity: Advancing Medical Question Answeri |
| 34 | `R02996` | Proceedings of the 2026 14th Inter | #medmcqa #medqa #multi-agent #pubmedqa #role-play #safety | MAPC: Multi-Agent Planning-Collaboration Framework for Medical |
| 35 | `R03082` |  | #benchmark #cost #medqa #multi-agent #preprint #small-model | When Does Latent Communication Pay? A Causal Audit of Relayed  |
| 36 | `R03216` |  | #diagnosis #medqa #multi-agent #preprint #safety | Examining the Vulnerability of Multi-Agent Medical Systems to  |
| 37 | `R03242` | Mathematics | #benchmark | Collaborative Medical Intelligence: A State-Machine-Based Mult |
| 38 | `R03290` |  | #adaptive #benchmark #difficulty #medmcqa #medqa #multi-agent #preprint #rag | Adaptive Memory and Reflection Multi-Agent System for Medical  |
| 39 | `R03904` | Lecture Notes in Computer Science  | #debate #rag | QAlign-RAG: Causal-Aware Pseudo-Question Generation and Debate |
| 40 | `R04001` | Lecture Notes in Computer Science  | #role-play | MDTace: Agentic Context Engineering for Multi-disciplinary Tea |
| 41 | `R04215` | Computer Engineering | #multi-agent | Research on Key Technologies for Multi-Agent Medical Interacti |
| 42 | `R04690` | arXiv.org | #cost #ensemble #preprint #rag | Cost-Pragmatic Quality Gating and Selection-Fusion Multi-Model |
| 43 | `R04726` | Annual Meeting of the Association  | #adaptive #benchmark #cost #debate #difficulty #ensemble #multi-agent | CascadeDebate: Multi-Agent Deliberation for Cost-Aware LLM Cas |
| 44 | `R04865` | BioNLP@ACL | #benchmark | MedBench: Deliberative Evaluation of Medical Language Models |
| 45 | `R04866` | Annual Meeting of the Association  | #role-play | MDTeamGPT: Mitigating Context Collapse and Enabling Self-Evolu |
| 46 | `R00626` | PLOS digital health | #benchmark #difficulty #medqa #multi-agent #rag | A multi-agent approach to neurological clinical reasoning |
| 47 | `R00794` | Computers in biology and medicine | #benchmark #cost #ensemble #rag #role-play #verify | Refining LLMs outputs with iterative consensus ensemble (ICE) |
| 48 | `R01138` | medRxiv | #benchmark #cost #diagnosis #multi-agent #preprint | Evaluating Large Language Model Diagnostic Performance on JAMA |
| 49 | `R01165` | bioRxiv | #adaptive #benchmark #cost #medqa #mmlu #multi-agent #preprint #pubmedqa #rag #tools #verify | BioLab: End-to-End Autonomous Life Sciences Research with Mult |
| 50 | `R01466` |  | #multi-agent #preprint | Confident-Knowledge Diversity Drives Human-Human and Human-AI  |
| 51 | `R01557` | IEEE Access | #adaptive #difficulty #medbullets #medqa #multi-agent #pubmedqa #rag | An Adaptive Multi-Agent LLM-Based Clinical Decision Support Sy |
| 52 | `R01651` | 2025 IEEE International Conference | #benchmark #diagnosis #multi-agent | MedCoAct: Confidence-Aware Multi-Agent Collaboration for Compl |
| 53 | `R01659` | arXiv.org | #benchmark #diagnosis #difficulty #multi-agent #preprint #rag #safety #verify | Silence is Not Consensus: Disrupting Agreement Bias in Multi-A |
| 54 | `R01737` | arXiv.org | #benchmark #medqa #preprint #pubmedqa #rag #safety | Talk Before You Retrieve: Agent-Led Discussions for Better RAG |
| 55 | `R01837` | arXiv.org | #medqa #mmlu #multi-agent #preprint #rag #tools | OctoTools: An Agentic Framework with Extensible Tools for Comp |
| 56 | `R02016` | Proceedings of the AAAI Conference | #benchmark #multi-agent #verify | MedLA: A Logic-Driven Multi-Agent Framework for Complex Medica |
| 57 | `R02095` | arXiv.org | #adaptive #benchmark #debate #diagnosis #difficulty #mmlu #multi-agent #preprint #rag | Expertise-aware Multi-LLM Recruitment and Collaboration for Me |
| 58 | `R02123` | Proceedings of the AAAI Conference | #benchmark #cost #medmcqa #mmlu #multi-agent | S-DAG: A Subject-Based Directed Acyclic Graph for Multi-Agent  |
| 59 | `R02139` | International Conference on Langua | #ensemble #medqa #pubmedqa #rag | Diverse LLMs or Diverse Question Interpretations? That is the  |
| 60 | `R02265` | IJCNLP-AACL | #benchmark #rag #verify | LLMForum-RAG: A Multilingual, Multi-domain Framework for Factu |
| 61 | `R02315` | 2025 IEEE International Conference | #medqa #safety #verify | Multi-Planners in Plan-and-Solve Prompting for Medical Reasoni |
| 62 | `R02421` | Conference and Labs of the Evaluat | #benchmark #cost #ensemble #rag #safety #verify | LLM Ensemble for RAG: Role of Context Length in Zero-Shot Ques |
| 63 | `R02423` | Neural Information Processing Syst | #benchmark #difficulty #multi-agent #verify | MedAgentBoard: Benchmarking Multi-Agent Collaboration with Con |
| 64 | `R02457` | arXiv.org | #benchmark #cost #difficulty #preprint | MedicalAgentsBench for Complex Medical Reasoning: Comparing In |
| 65 | `R02488` | Big Data and Cognitive Computing | #adaptive #benchmark #cost #ensemble #medmcqa #medqa #pubmedqa #rag | CURE: Confidence-driven Unified Reasoning Ensemble Framework f |
| 66 | `R02571` | 2025 IEEE 6th Global Conference fo | #benchmark #difficulty #medqa #multi-agent #rag #safety #verify | MedRAG-Agent: Medical Query Resolution By Employing A Multi-Ag |
| 67 | `R02585` | 2025 IEEE 13th International Confe | #multi-agent | Collaboration among Multiple Large Language Models for Medical |
| 68 | `R02666` | arXiv.org | #benchmark #cost #medbullets #medqa #multi-agent #preprint #pubmedqa #rag #role-play | Multi-Agent Medical Decision Consensus Matrix System: An Intel |
| 69 | `R02681` | arXiv.org | #adaptive #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #medxpertqa #preprint #role-play #safety | Second Opinion Matters: Towards Adaptive Clinical AI via the C |
| 70 | `R02761` | ICASSP 2025 - 2025 IEEE Internatio | #medqa #multi-agent #pubmedqa #safety | A Self-Evolving Framework for Multi-Agent Medical Consultation |
| 71 | `R02850` | Advances in Neurology and Neurosci | #benchmark #ensemble #rag #safety | Comparison of Domain-Specific and Ensemble Large Language Mode |
| 72 | `R02866` | arXiv.org | #benchmark #ensemble #preprint #rag | Benchmarking the Medical Understanding and Reasoning of Large  |
| 73 | `R02903` |  | #adaptive #benchmark #ensemble #medmcqa #mmlu #multi-agent #preprint #rag | Skill-Based Mixture-of-Experts: Adaptive Routing for Heterogen |
| 74 | `R02924` | arXiv.org | #cost #diagnosis #ensemble #medqa #multi-agent #preprint #pubmedqa #role-play | MDTeamGPT: A Self-Evolving LLM-based Multi-Agent Framework for |
| 75 | `R02977` | 2025 IEEE/CVF International Confer | #diagnosis #medqa #multi-agent #safety | Modeling Cognitive and Implicit Biases in Multi-Agent Medical  |
| 76 | `R02994` | 2025 IEEE International Conference | #medmcqa #medqa #usmle | TRUSS-Med: Medical Question Answering via Transformers, Retrie |
| 77 | `R03441` | 2025 5th International Conference  | #benchmark #cost #diagnosis #multi-agent #rag #role-play #usmle | Facilitating Shared Introspection in Hierarchical Multi-Agent  |
| 78 | `R03820` | Lecture Notes in Computer Science  | #multi-agent | MedConMA: A Confidence-Driven Multi-agent Framework for Medica |
| 79 | `R04765` | bioRxiv | #adaptive #benchmark #difficulty #preprint #rag #verify | Queryome: Orchestrating Retrieval, Reasoning, and Synthesis ac |
| 80 | `R01015` | Journal of the American Medical In | #benchmark #ensemble #usmle #verify | Reasoning with large language models for medical question answ |
| 81 | `R01020` | Scientific Reports | #benchmark #cost #ensemble #medmcqa #medqa #mmlu #pubmedqa #rag #small-model | OpenMedLM: Prompt engineering can out-perform fine-tuning in m |
| 82 | `R01439` | arXiv.org | #benchmark #medqa #preprint #tools #usmle | Agent Hospital: A Simulacrum of Hospital with Evolvable Medica |
| 83 | `R01454` | 2024 IEEE International Conference | #medqa #rag #verify | A Novel RAG Framework with Knowledge-Enhancement for Biomedica |
| 84 | `R01934` | 2025 International Joint Conferenc | #benchmark #cost #medqa #multi-agent #rag #verify | LLM-MedQA: Enhancing Medical Question Answering through Case S |
| 85 | `R02182` | Neural Information Processing Syst | #adaptive #benchmark #cost #diagnosis #difficulty #multi-agent #rag #tools | MDAgents: An Adaptive Collaboration of LLMs for Medical Decisi |
| 86 | `R02831` | medRxiv | #benchmark #medqa #preprint #rag #usmle #verify | VITRUVIUS: A conversational agent for real-time, evidence-base |
| 87 | `R01081` | PLOS digital health | #benchmark #diagnosis #difficulty #rag #safety | GPT-4 can pass the Korean National Licensing Examination for K |
| 88 | `R01838` | Annual Meeting of the Association  | #medmcqa #medqa #mmlu #pubmedqa #rag #role-play #verify | MedAgents: Large Language Models as Collaborators for Zero-sho |
| 89 | `R02567` | Clinical Natural Language Processi | #benchmark #medqa #safety #tools #usmle #verify | DERA: Enhancing Large Language Model Completions with Dialog-E |
| 90 | `R03049` | arXiv.org | #benchmark #debate #ensemble #medmcqa #medqa #mmlu #preprint #pubmedqa #rag #usmle #verify | Towards Expert-Level Medical Question Answering with Large Lan |
| 91 | `R01050` | Patterns (New York, N.Y.) | #benchmark #difficulty #ensemble #medmcqa #medqa #pubmedqa #rag #usmle | Can large language models reason about medical questions? |
| 92 | `R01620` |  | #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #preprint #safety | ECGQuest: Benchmarking and Fine-Tuning Language Models for Ele |
| 93 | `R03357` | Annual Meeting of the Association  | #medqa #multi-agent | LAMP-MedQA: A Lightweight Multi-Agent System for Patient-Orien |
| 94 | `R01665` | Conference and Labs of the Evaluat | #ensemble #rag #small-model | Are Smaller Open-Weight LLMs Closing the Gap to Proprietary Mo |
| 95 | `R02207` | Neural Information Processing Syst | #difficulty #multi-agent #rag #verify | SiriuS: Self-improving Multi-agent Systems via Bootstrapped Re |
| 96 | `R03161` | arXiv.org | #benchmark #cost #diagnosis #medqa #multi-agent #preprint #tools #verify | Diagnose, Localize, Align: A Full-Stack Framework for Reliable |
| 97 | `R00491` | AMIA ... Annual Symposium proceedi | #benchmark #debate #ensemble #medmcqa #medqa #mmlu #rag #safety #verify | Bias Evaluation and Mitigation in Retrieval-Augmented Medical  |
| 98 | `R01700` | arXiv.org | #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #mmlu #preprint #pubmedqa #safety #small-model | Eir: Thai Medical Large Language Models |
| 99 | `R00026` | Nature medicine | #benchmark #diagnosis #safety | On-premise medical AI agents for reliable clinical decision-ma |
| 100 | `R00218` | Journal of the American Medical In | #benchmark #cost #diagnosis #multi-agent #role-play #small-model | Orchestrator multi-agent clinical decision support system for  |
| 101 | `R00241` | AMIA Joint Summits on Translationa | #adaptive #benchmark #diagnosis #multi-agent #role-play | DynamiCare: A Dynamic Multi-Agent Framework for Interactive an |
| 102 | `R00266` | IEEE journal of biomedical and hea | #adaptive #benchmark #cost #difficulty #multi-agent #verify | AutoMedic: An Automated Evaluation Framework for Clinical Conv |
| 103 | `R00435` | NPJ digital medicine | #benchmark #diagnosis #multi-agent #rag #safety #verify | WiseMind: a knowledge-guided multi-agent framework for accurat |
| 104 | `R01117` | arXiv.org | #benchmark #difficulty #medqa #preprint #rag #role-play #safety | DeepER-Med: Advancing Deep Evidence-Based Research in Medicine |
| 105 | `R01131` | medRxiv | #benchmark #diagnosis #multi-agent #preprint #safety #tools | Artificial intelligence-driven virtual tumor board enhances pr |
| 106 | `R01133` | medRxiv | #adaptive #benchmark #cost #ensemble #preprint | MedEvalarena: A Self-Generated, Peer-Judged Benchmark for Medi |
| 107 | `R01143` | medRxiv | #adaptive #benchmark #diagnosis #multi-agent #preprint #rag #verify | Multi-Agent Dynamic Refinement Outperforms Static RAG in Clini |
| 108 | `R01146` | Research Square | #benchmark #diagnosis #multi-agent #preprint #safety #verify | Neurosymbolic Multi-Agent Artificial Intelligence versus Gener |
| 109 | `R01147` | Research Square | #ensemble #multi-agent #preprint #role-play | Role Prompting Modulates Linguistic Style but Not Clinical Dec |
| 110 | `R01156` | medRxiv | #benchmark #cost #ensemble #preprint #safety #verify | Med-ICE: Enhancing Factual Accuracy in Medical AI through Auto |
| 111 | `R01173` | Research Square | #cost #medqa #multi-agent #preprint #tools #verify | The Application Landscape Analysis of Multi-agent Collaboratio |
| 112 | `R01202` | Research Square | #benchmark #cost #multi-agent #preprint #verify | Who Broke the Pipeline? Traceability andAccountability in Mult |
| 113 | `R01248` | Research Square | #adaptive #benchmark #cost #difficulty #mmlu #preprint #rag | AWMF: Agentic Workflow and Multi-Model Fusion for Enhancing Do |
| 114 | `R01340` | medRxiv | #benchmark #multi-agent #preprint #verify | ED-Triage-Agent: A Framework for Human-AI Collaborative Emerge |
| 115 | `R01345` | arXiv.org | #benchmark #ensemble #preprint | MAPLE: Elevating Medical Reasoning from Statistical Consensus  |
| 116 | `R01350` | Advanced International Journal for | #adaptive #benchmark #cost #multi-agent #rag | Orchestrating Intelligence: A Framework for Dynamic Task Decom |
| 117 | `R01369` | Scientific Reports | #adaptive #benchmark #cost #diagnosis #role-play | A benchmark for evaluating diagnostic questioning efficiency o |
| 118 | `R01373` | Patterns | #benchmark #rag | Agentic retrieval-augmented reasoning reshapes collective reli |
| 119 | `R01392` | arXiv.org | #benchmark #cost #multi-agent #preprint | Semantic Cooperative Games for Contribution Attribution in LLM |
| 120 | `R01401` | arXiv.org | #adaptive #multi-agent #preprint #role-play #verify | Why Specialist Models Still Matter: A Heterogeneous Multi-Agen |
| 121 | `R01438` |  | #benchmark #difficulty #ensemble #mmlu #preprint #safety #verify | A Statistical Framework for Auditing Behavioral Dependence and |
| 122 | `R01447` | arXiv.org | #benchmark #diagnosis #ensemble #preprint #rag #verify | Guideline-Grounded Evidence Accumulation for High-Stakes Agent |
| 123 | `R01480` | Annual Meeting of the Association  | #adaptive #benchmark #cost #medqa #mmlu #pubmedqa #rag #verify | PubMed Reasoner: Dynamic Reasoning-based Retrieval for Evidenc |
| 124 | `R01520` |  | #adaptive #benchmark #diagnosis #preprint #rag #tools | EviDx: Evidence-Aware Active Diagnosis with Scaffolded LLM Age |
| 125 | `R01537` | International Journal of Innovativ | #adaptive #benchmark #diagnosis #ensemble #multi-agent #rag #safety #verify | Calibrated Multi-Evidence Fusion Framework for Clinical Decisi |
| 126 | `R01560` | Annual Meeting of the Association  | #benchmark #medmcqa #mmlu | Does Self-Consistency Improve the Recall of Encyclopedic Knowl |
| 127 | `R01563` | Proceedings of the 32nd ACM SIGKDD | #adaptive #benchmark #diagnosis #multi-agent #verify | LingxiDiagBench: A Multi-Agent Framework for Benchmarking LLMs |
| 128 | `R01570` | arXiv.org | #benchmark #debate #difficulty #ensemble #mmlu #multi-agent #preprint #rag #small-model | DiscoUQ: Structured Disagreement Analysis for Uncertainty Quan |
| 129 | `R01602` | arXiv.org | #cost #debate #ensemble #mmlu #multi-agent #preprint #rag #safety | From Debate to Decision: Conformal Social Choice for Safe Mult |
| 130 | `R01609` | arXiv.org | #adaptive #benchmark #multi-agent #preprint #rag | MAGE: Multi-Agent Self-Evolution with Co-Evolutionary Knowledg |
| 131 | `R01617` | Proceedings of the 32nd ACM SIGKDD | #adaptive #benchmark #diagnosis #multi-agent #verify | ClinicalAgents: Multi-Agent Orchestration for Clinical Decisio |
| 132 | `R01619` | Proceedings of the 5th Workshop on | #adaptive #benchmark #cost #ensemble #mmlu #small-model | Beyond Test-Time Compute Strategies: Advocating Energy-per-Tok |
| 133 | `R01622` | Meta-Radiology | #adaptive #diagnosis #multi-agent #role-play #safety | Toward Vibe Medicine: A Self-Evolving Multi-Agent Framework fo |
| 134 | `R01624` | arXiv.org | #benchmark #cost #diagnosis #difficulty #multi-agent #preprint #rag #role-play | Within the MDT Room: Situated in Multidisciplinary Team-Ground |
| 135 | `R01625` | International journal of research  | #benchmark #multi-agent #rag #role-play #safety #verify | Multimodal and Multi-Agent Clinical AI Assistant for Medical P |
| 136 | `R01627` | Annual Meeting of the Association  | #adaptive #cost #ensemble #mmlu #small-model | Less Languages, Less Tokens: An Efficient Unified Logic Cross- |
| 137 | `R01670` | International Journal of Research  |  | LLM-Orchestrated Clinical Decision Platforms Integrating HL7-F |
| 138 | `R01690` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #verify | MeDxAgent: Multi-Agent Consultation for Interactive Medical Di |
| 139 | `R01735` | arXiv.org | #adaptive #cost #difficulty #ensemble #mmlu #preprint #rag #verify | A Communication-Theoretic Framework for LLM Agents: Cost-Aware |
| 140 | `R01750` | arXiv.org | #adaptive #benchmark #cost #debate #mmlu #multi-agent #preprint | GAMMAF: A Common Framework for Graph-Based Anomaly Monitoring  |
| 141 | `R01768` |  | #benchmark #difficulty #multi-agent #preprint #rag #safety #verify | Retrieval-Augmented Agentic Rubric Generation for Reliable Med |
| 142 | `R01774` | arXiv.org | #benchmark #cost #debate #mmlu #multi-agent #preprint #rag | Sequential Consensus for Multi-Agent LLM Debates: A Wald-SPRT  |
| 143 | `R01786` | arXiv.org | #benchmark #multi-agent #preprint #tools | Agentic systems for breast cancer treatment recommendations |
| 144 | `R01787` | arXiv.org | #adaptive #cost #ensemble #mmlu #preprint #rag | When Models Know When They Do Not Know: Calibration, Cascading |
| 145 | `R01789` |  | #adaptive #benchmark #cost #ensemble #mmlu #multi-agent #preprint | MeshHeal: Two-Timescale Self-Healing for Gray Failures in Dece |
| 146 | `R01802` | arXiv.org | #benchmark #diagnosis #preprint #safety | RareLens: Towards End-to-End Rare Disease Care via Aligning Di |
| 147 | `R01808` |  | #benchmark #cost #mmlu #multi-agent #preprint #rag #verify | HELENA:Hierarchical Sparse Coordination over a Union of Comple |
| 148 | `R01820` | arXiv.org | #adaptive #benchmark #multi-agent #preprint | Revision or Re-Solving? Decomposing Second-Pass Gains in Multi |
| 149 | `R01824` |  | #debate #multi-agent #preprint | One Axis, No Brake: Self-Knowledge Limits the Filtering of Har |
| 150 | `R01866` | arXiv.org | #benchmark #cost #mmlu #preprint #rag | Black-Box Reliability Certification for AI Agents via Self-Con |
| 151 | `R01883` | Lecture Notes in Computer Science  | #benchmark #cost #diagnosis #role-play #safety | Can LLMs Accurately Score Medical Diagnoses and Clinical Reaso |
| 152 | `R01893` |  | #mmlu #preprint #rag #small-model | Conformity Mitigations in Large Language Models Lie on a Singl |
| 153 | `R01904` | arXiv.org | #benchmark #cost #mmlu #multi-agent #preprint #rag | Opti-Q: A Constraint-Based Optimization Framework for Multi-LL |
| 154 | `R01914` | arXiv.org | #adaptive #benchmark #cost #ensemble #medmcqa #medqa #mmlu #preprint | Learning When to Sample: Confidence-Aware Selective Sampling f |
| 155 | `R01924` | arXiv.org | #adaptive #benchmark #diagnosis #multi-agent #preprint #safety | MDIA: A Multi-Agent Diagnostic Intelligence Pipeline on Health |
| 156 | `R01928` | arXiv.org | #adaptive #benchmark #cost #ensemble #preprint #rag #small-model | Conformal Cascade: Distribution-Free Accuracy Guarantees for M |
| 157 | `R01943` |  | #benchmark #diagnosis #difficulty #preprint #role-play #safety | MedRoundsQA: A Persona and Difficulty Aware Evaluation for Mul |
| 158 | `R01964` |  | #multi-agent #preprint #rag #small-model | Conformity Breaks Conformal Prediction |
| 159 | `R01966` | arXiv.org | #adaptive #benchmark #cost #preprint | Evaluating Large Language Models in Dynamic Clinical Decision- |
| 160 | `R02009` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #rag #safety | Deliberative multi-agent large language models improve clinica |
| 161 | `R02019` | arXiv.org | #adaptive #benchmark #cost #ensemble #mmlu #preprint #verify | Confidence Geometry Reveals Trace-Level Correctness in Large L |
| 162 | `R02036` | arXiv.org | #diagnosis #preprint | Reflection or Re-Generation? Why LLM Revision Fails Where Huma |
| 163 | `R02037` | Proceedings of the AAAI Conference | #benchmark #cost #debate #difficulty #mmlu #rag | Mixture-of-Trees: Learning to Select and Weigh Reasoning Paths |
| 164 | `R02042` | Genetics and Molecular Research | #diagnosis #multi-agent #rag #safety | A MULTI-AGENT GENERATIVE AI FRAMEWORK FOR HEALTHCARE DECISION  |
| 165 | `R02043` | International Conference on Langua | #cost #difficulty #rag #role-play | Simulating Student Interactions for Virtual Pretesting with In |
| 166 | `R02101` |  | #adaptive #benchmark #ensemble #preprint #rag #verify | CLEAR: Cross-Source Evidence Adjudication for Large Language M |
| 167 | `R02108` | Annual Meeting of the Association  | #adaptive #benchmark #diagnosis #safety #verify | MedEinst: Benchmarking the Einstellung Effect in Medical LLMs  |
| 168 | `R02122` | Annual Meeting of the Association  | #adaptive #benchmark #diagnosis #multi-agent #rag | ClinicalMC: A Benchmark for Multi-Course Clinical Decision-Mak |
| 169 | `R02126` | arXiv.org | #benchmark #debate #diagnosis #preprint | MedDialBench: Benchmarking LLM Diagnostic Robustness under Par |
| 170 | `R02129` | arXiv.org | #debate #mmlu #multi-agent #preprint #safety | Not All Flips Are Conformity: Decomposing Stance Convergence i |
| 171 | `R02167` |  | #benchmark #multi-agent #preprint | MARC v1: An Open-Source Multi-Agent Framework for Clinical AI  |
| 172 | `R02212` |  | #benchmark #debate #diagnosis #preprint #safety #tools #verify | ResidencyRL: Reinforcement Learning in Simulated Clinical Envi |
| 173 | `R02214` | arXiv.org | #benchmark #cost #diagnosis #ensemble #preprint #safety #verify | Toward Zero-Egress Psychiatric AI: On-Device LLM Deployment fo |
| 174 | `R02230` | arXiv.org | #benchmark #cost #diagnosis #preprint #role-play #tools | MedExAgent: Training LLM Agents to Ask, Examine, and Diagnose  |
| 175 | `R02235` | arXiv.org | #mmlu #preprint | Distilling Self-Consistency into Verbal Confidence: A Pre-Regi |
| 176 | `R02278` | arXiv.org | #adaptive #benchmark #cost #mmlu #multi-agent #preprint | SC-MAS: Constructing Cost-Efficient Multi-Agent Systems with E |
| 177 | `R02317` | Annual Meeting of the Association  | #benchmark #cost #debate #ensemble #mmlu #multi-agent #verify | Multi-Agent Reasoning Improves Compute Efficiency: Pareto-Opti |
| 178 | `R02338` | arXiv.org | #adaptive #benchmark #cost #debate #ensemble #mmlu #multi-agent #preprint | ARMOR-MAD: Adaptive Routing for Heterogeneous Multi-Agent Deba |
| 179 | `R02350` | arXiv.org | #adaptive #benchmark #cost #medqa #medxpertqa #preprint #rag #tools #verify | Scaling Medical Reasoning Verification via Tool-Integrated Rei |
| 180 | `R02365` | Proceedings of the ACM Conference  | #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent #rag #safety #small-model #verify | The Cost of Consensus: Isolated Self-Correction Prevails Over  |
| 181 | `R02371` |  | #adaptive #benchmark #ensemble #mmlu #preprint #rag | MIRAGE: Multi-Perspective Creative Language Model Reasoning wi |
| 182 | `R02396` | arXiv.org | #benchmark #cost #multi-agent #preprint #safety #verify | CareGuardAI: Context-Aware Multi-Agent Guardrails for Clinical |
| 183 | `R02407` | arXiv.org | #benchmark #medmcqa #medqa #preprint #rag #small-model #usmle | Domain Fine-Tuning vs. Retrieval-Augmented Generation for Medi |
| 184 | `R02410` | arXiv.org | #adaptive #benchmark #cost #medqa #multi-agent #preprint #rag #safety #verify | Bridging the Post-discharge Gap: A Traceable Multi-agent Frame |
| 185 | `R02413` | arXiv.org | #adaptive #benchmark #cost #debate #mmlu #multi-agent #preprint #small-model #verify | The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling La |
| 186 | `R02448` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #role-play #verify | MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarch |
| 187 | `R02459` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #role-play #verify | Improving Clinical Diagnosis with Counterfactual Multi-Agent R |
| 188 | `R02489` | Proceedings of the 1st Workshop on | #benchmark #diagnosis #multi-agent #rag #safety #verify | Do Mixed-Vendor Multi-Agent LLMs Improve Clinical Diagnosis? |
| 189 | `R02496` | arXiv.org | #adaptive #cost #mmlu #multi-agent #preprint #rag #small-model | Graph Feedback Controls Consensus and Clique Formation in Open |
| 190 | `R02505` |  | #adaptive #ensemble #multi-agent #preprint | Reliable Fusion of Conflicting Experts |
| 191 | `R02509` | arXiv.org | #adaptive #mmlu #multi-agent #preprint #tools #verify | CARD: Towards Conditional Design of Multi-agent Topological St |
| 192 | `R02513` | arXiv.org | #adaptive #benchmark #diagnosis #multi-agent #preprint #rag #verify | RE-MCDF: Closed-Loop Multi-Expert LLM Reasoning for Knowledge- |
| 193 | `R02516` | Proceedings of the 32nd ACM SIGKDD | #benchmark #multi-agent #safety #verify | LiveMedBench: A Contamination-Limited Medical Benchmark for LL |
| 194 | `R02558` | arXiv.org | #benchmark #diagnosis #preprint #rag #verify | Uncertainty-Guided Latent Diagnostic Trajectory Learning for S |
| 195 | `R02589` | arXiv.org | #benchmark #debate #ensemble #mmlu #multi-agent #preprint #role-play #verify | Uncertainty-Aware Trust Estimation for Multi-LLM Systems via S |
| 196 | `R02591` |  | #adaptive #benchmark #multi-agent #preprint | What Confidence Routing Is Actually Doing: Auditing Routing, C |
| 197 | `R02595` |  | #benchmark #multi-agent #preprint #safety #verify | ETHOS: Towards a Modular Ethics Framework for Clinical Multi-A |
| 198 | `R02597` | Proceedings of the 49th Internatio | #adaptive #cost #mmlu #rag | LLM Agents Factory: Retrieval of Domain-Specific LLM Agents |
| 199 | `R02602` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #rag | ChronoMedKG: A Temporally-Grounded Biomedical Knowledge Graph  |
| 200 | `R02605` |  | #benchmark #cost #preprint #rag #verify | ConRub-Med: Reinforcement Learning with Consensus Rubrics for  |
| 201 | `R02608` | arXiv.org | #benchmark #cost #diagnosis #multi-agent #preprint #verify | Agents that Matter: Optimizing Multi-Agent LLMs via Removal-Ba |
| 202 | `R02626` | Trans. Mach. Learn. Res. | #adaptive #benchmark #mmlu #multi-agent #small-model #verify | Disentangling Intrinsic Importance from Emergent Structure in  |
| 203 | `R02629` | arXiv.org | #benchmark #cost #preprint #rag #verify | Small Agent Group is the Future of Digital Health |
| 204 | `R02673` | arXiv.org | #benchmark #difficulty #ensemble #mmlu #preprint | Stochastic Sampling is Epistemically Shallow: The Dimensionali |
| 205 | `R02674` | Essentials of Dentistry | #benchmark #difficulty #ensemble #rag #tools | Prognostic Assessment of Tooth Avulsion Using Conversational A |
| 206 | `R02677` | International Journal of Advanced  | #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent | Interruptible Multi-Agent Debate: Sentence-Level Disclosure an |
| 207 | `R02702` |  | #diagnosis #difficulty #ensemble #preprint | Rewarding Reasoning, Not Answers: Fixing and Bounding Test-Tim |
| 208 | `R02707` | arXiv.org | #benchmark #cost #medqa #mmlu #preprint #rag #usmle | Measuring Black-Box Confidence via Reasoning Trajectories: Geo |
| 209 | `R02716` | arXiv.org | #ensemble #mmlu #preprint | When Does Delegation Beat Majority? A Delegation-Based Aggrega |
| 210 | `R02722` | arXiv.org | #benchmark #cost #preprint #rag #safety #verify | From Conflict to Consensus: Boosting Medical Reasoning via Mul |
| 211 | `R02741` | arXiv.org | #adaptive #benchmark #debate #diagnosis #difficulty #multi-agent #preprint #rag #tools #verify | Evaluating Multi-Agent LLM Architectures for Rare Disease Diag |
| 212 | `R02759` | arXiv.org | #benchmark #debate #multi-agent #preprint #safety | SycoEval-EM: Sycophancy Evaluation of Large Language Models in |
| 213 | `R02770` | arXiv.org | #benchmark #debate #diagnosis #preprint #safety #verify | Thinking Like a Clinician: A Cognitive AI Agent for Clinical D |
| 214 | `R02785` |  | #benchmark #cost #debate #diagnosis #multi-agent #preprint #safety | A Structured Debate-Mixture-of-Agents Framework for Complex Cl |
| 215 | `R02807` | arXiv.org | #benchmark #cost #difficulty #multi-agent #preprint #safety #tools | Meissa: Multi-modal Medical Agentic Intelligence |
| 216 | `R02815` | arXiv.org | #adaptive #benchmark #cost #diagnosis #multi-agent #preprint #safety #verify | Agentic AI-based Framework for Mitigating Premature Diagnostic |
| 217 | `R02829` | arXiv.org | #benchmark #cost #mmlu #multi-agent #preprint #verify | Decision Protocols in Multi-Agent Large Language Model Convers |
| 218 | `R02846` | arXiv.org | #adaptive #benchmark #cost #mmlu #preprint #small-model | Pyramid MoA: A Probabilistic Framework for Cost-Optimized Anyt |
| 219 | `R02851` | arXiv.org | #adaptive #benchmark #diagnosis #preprint | Shared Nature, Unique Nurture: PRISM for Pluralistic Reasoning |
| 220 | `R02865` |  | #adaptive #benchmark #diagnosis #preprint #verify | Asclepius: An Adaptive Harness for Long-Horizon Clinical Agent |
| 221 | `R02875` | arXiv.org | #benchmark #cost #multi-agent #preprint #rag #safety #verify | A Multi-Agent Framework for Medical AI: Leveraging Fine-Tuned  |
| 222 | `R02883` | arXiv.org | #adaptive #benchmark #cost #debate #diagnosis #difficulty #mmlu #multi-agent #preprint | TCP-MCP: Landscape-Guided Co-Evolution of Prompts and Communic |
| 223 | `R02893` | Proceedings of the 25th Internatio | #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent #rag #safety | RUMAD: Reinforcement-Unifying Multi-Agent Debate |
| 224 | `R02904` | arXiv.org | #adaptive #diagnosis #difficulty #multi-agent #preprint #rag #role-play #verify | MedCoRAG: Interpretable Hepatology Diagnosis via Hybrid Eviden |
| 225 | `R02905` |  | #benchmark #diagnosis #preprint #role-play #safety #verify | HealthLoopQA: A Context-Aware Question Answering Benchmark for |
| 226 | `R02912` |  | #adaptive #benchmark #cost #diagnosis #multi-agent #preprint #rag #role-play #verify | Sparse Multi-Stage Expert-Agent Routing for Complex Clinical R |
| 227 | `R02933` | Scientific Reports | #adaptive #benchmark #multi-agent #rag #safety #small-model | Retrieval-augmented multi-agent framework for evidence-centric |
| 228 | `R02967` | arXiv.org | #adaptive #benchmark #diagnosis #preprint #role-play | MyMentorLLM: A psychotherapy GenAI environment with multimodal |
| 229 | `R02976` | arXiv.org | #adaptive #benchmark #cost #medqa #mmlu #multi-agent #preprint #safety | Unsolvability Ceiling in Multi-LLM Routing: An Empirical Study |
| 230 | `R02993` |  | #benchmark #diagnosis #multi-agent #preprint #role-play #verify | EMR: Self-Evolving Medical Multi-Agent System via Experience M |
| 231 | `R03000` | arXiv.org | #benchmark #cost #difficulty #preprint #rag #safety | Safety and accuracy follow different scaling laws in clinical  |
| 232 | `R03002` | arXiv.org | #adaptive #benchmark #diagnosis #difficulty #ensemble #preprint | PACT: Learning Diverse Diagnostic Strategies via Privileged Sy |
| 233 | `R03017` | arXiv.org | #ensemble #mmlu #preprint | Are Diversity Metrics Measuring Diversity? A Capability-Contro |
| 234 | `R03070` | arXiv.org | #benchmark #cost #mmlu #multi-agent #preprint | LEMON: Learning Executable Multi-Agent Orchestration via Count |
| 235 | `R03076` | arXiv.org | #benchmark #diagnosis #preprint #rag #safety #verify | A safety-oriented hypothetico-deductive framework for AI-assis |
| 236 | `R03077` | arXiv.org | #benchmark #multi-agent #preprint #verify | LungCURE: Benchmarking Multimodal Real-World Clinical Reasonin |
| 237 | `R03081` | Annual Meeting of the Association  | #cost #diagnosis #ensemble #mmlu #multi-agent #safety | When KV Cache Reuse Fails in Multi-Agent Systems: Cross-Candid |
| 238 | `R03095` | SIGDIAL Conferences | #adaptive #benchmark #diagnosis #small-model | MTDiag: A Multi-Turn Diagnostic Dataset Towards Clinically Mea |
| 239 | `R03096` | Proceedings of the Language Resour | #benchmark #ensemble #small-model | BIT.UA-AAUBS at ArchEHR-QA 2026: Evaluating Open-Source and Pr |
| 240 | `R03111` | Proceedings of the 17th ACM Intern | #benchmark #rag #safety #small-model | Med-HEAL: Analyzing and Mitigating Hallucinations in Medical L |
| 241 | `R03160` | arXiv.org | #benchmark #diagnosis #difficulty #preprint | ClinEnv: An Interactive Multi-Stage Long Horizon EHR Environme |
| 242 | `R03167` | Lecture Notes in Computer Science  | #benchmark #cost #medqa #rag | AgentFactory: Towards Automated Agentic System Design and Opti |
| 243 | `R03188` |  | #benchmark #debate #medqa #preprint | Same Question, Different Answer? Measuring and Mitigating Prom |
| 244 | `R03218` | arXiv.org | #benchmark #diagnosis #preprint #safety #verify | Doctorina MedBench: A Dialogue-Based Benchmark and Evaluation  |
| 245 | `R03227` | arXiv.org | #benchmark #cost #diagnosis #preprint #rag #role-play | MedEvoEval: Evaluating Continual Evolution of Doctor Agents th |
| 246 | `R03236` | Annual Meeting of the Association  | #multi-agent | Med-SRAF: A Multi-Agent Framework for Medical Reasoning via Se |
| 247 | `R03281` | arXiv.org | #adaptive #benchmark #medqa #preprint #rag #small-model #verify | Process Reward Agents for Steering Knowledge-Intensive Reasoni |
| 248 | `R03285` |  | #adaptive #benchmark #cost #ensemble #multi-agent #preprint #rag #role-play | MedCache: Efficient and Temporally Valid Memory for Longitudin |
| 249 | `R03298` | arXiv.org | #benchmark #difficulty #multi-agent #preprint | BioInsight: Multi-Agent Orchestration for Interactive Biomedic |
| 250 | `R03332` | Annual Meeting of the Association  | #benchmark #difficulty #rag #safety #tools #verify | DEEPMED: Building a Medical DeepResearch Agent via Multi-hop M |
| 251 | `R03333` | arXiv.org | #adaptive #benchmark #diagnosis #multi-agent #preprint #role-play | MedRoute: RL-Based Dynamic Specialist Routing in Multi-Agent M |
| 252 | `R03355` | arXiv.org | #adaptive #benchmark #multi-agent #preprint #rag #safety #tools | Baichuan-M4: A Clinical-Grade Medical Agent System for Continu |
| 253 | `R03373` | Proceedings of the 4th Internation |  | An Agentic Multimodal Framework for Reliable Medical Reasoning |
| 254 | `R03386` | arXiv.org | #adaptive #benchmark #cost #multi-agent #preprint | EHRNavigator: A Multi-Agent System for Patient-Level Clinical  |
| 255 | `R03426` | Матеріали Міжнародної науково-прак |  | The 3–5 agent optimum: convergent empirical evidence from medi |
| 256 | `R03480` | arXiv.org | #benchmark #multi-agent #preprint #tools #verify | CAREAgent: Clinical Agent with Structured Reasoning and Tool-I |
| 257 | `R03504` | arXiv.org | #benchmark #diagnosis #preprint #rag #safety #tools | Mind the Tool Failures: Achieving Synergistic Tool Gains for M |
| 258 | `R03533` |  | #adaptive #benchmark #cost #difficulty #ensemble #mmlu #multi-agent #preprint | ORCH: many analyses, one merge-a deterministic multi-agent orc |
| 259 | `R03556` | ICASSP 2026 - 2026 IEEE Internatio | #multi-agent #rag | DoctorAgent-RL: A Multi-Agent Collaborative Reinforcement Lear |
| 260 | `R03976` | Proceedings of the AAAI Conference | #adaptive #benchmark #rag #verify | MIRAGE: Scaling Test-Time Inference with Parallel Graph-Retrie |
| 261 | `R03979` | Proceedings of the AAAI Conference | #diagnosis #rag #role-play #small-model #tools | RareAgents: Autonomous Multi-disciplinary Team for Rare Diseas |
| 262 | `R04114` | Proceedings of the AAAI Conference | #adaptive #benchmark #cost #rag #verify | MedS³: Towards Medical Slow Thinking with Self-Evolved Soft Du |
| 263 | `R04670` |  | #benchmark #cost #diagnosis #difficulty #multi-agent #preprint #role-play #verify | OpenMAS-GCom. A Diagnostic Benchmark for Graph-enhanced Multi- |
| 264 | `R04673` |  | #adaptive #benchmark #cost #preprint #role-play #safety #small-model | Auditing and Mitigating Privacy Leakage in Cloud-Edge Collabor |
| 265 | `R04675` |  | #adaptive #benchmark #cost #multi-agent #preprint #rag #role-play | One Model, Many Minds: Unlocking Multi-Agent Synergy in a Sing |
| 266 | `R04680` | bioRxiv | #benchmark #difficulty #multi-agent #preprint #rag | An interoperable research agent network for scientific discove |
| 267 | `R04681` |  | #adaptive #benchmark #cost #difficulty #ensemble #preprint | A decodability criterion predicts when hidden-state selection  |
| 268 | `R04682` |  | #benchmark #cost #multi-agent #preprint | StateBridge: Training-free Hidden-state Alignment for Latent C |
| 269 | `R04685` |  | #adaptive #benchmark #cost #multi-agent #preprint #verify | Shared Prefixes, Better Credit: Adaptive Routing for Multi-Age |
| 270 | `R04687` | arXiv.org | #diagnosis #multi-agent #preprint #rag #safety | Before Agents Speak: Pre-hoc Failure Risk Inference in Multi-A |
| 271 | `R04692` | arXiv.org | #benchmark #debate #ensemble #preprint #safety | Can We Trust LLM's Logic? Quantifying Uncertainty, Coherence,  |
| 272 | `R04694` | arXiv.org | #benchmark #preprint #tools | MedCalc-Pro: Solving Complex Medical Calculations with LLM Age |
| 273 | `R04697` | arXiv.org | #benchmark #cost #preprint #verify | When are likely answers right? On Sequence Probability and Cor |
| 274 | `R04698` | arXiv.org | #benchmark #multi-agent #preprint #safety #verify | MedGuards: Multi-Agent System for Reliable Medical Error Detec |
| 275 | `R04699` | arXiv.org | #adaptive #benchmark #multi-agent #preprint | ReM-MoA: Reasoning Memory Sustains Mixture-of-Agents Scaling |
| 276 | `R04701` | arXiv.org | #benchmark #preprint #verify | The Consistency Dilemma in LLMs: Generator-Evaluator Agreement |
| 277 | `R04703` | arXiv.org | #benchmark #cost #difficulty #preprint #small-model | Closing the Loop on Latent Reasoning via Test-Time Reconstruct |
| 278 | `R04704` | arXiv.org | #debate #preprint #rag | Collaborative Disagreement Resolution for Scalable Oversight |
| 279 | `R04707` | arXiv.org | #cost #multi-agent #preprint #verify | HyLaT: Efficient Multi-Agent Communication via Hybrid Latent-T |
| 280 | `R04709` | IEEE Conference on Computer Commun | #cost #multi-agent #rag #role-play | PPAI: Enabling Personalized LLM Agent Interoperability for Col |
| 281 | `R04714` | arXiv.org | #adaptive #cost #diagnosis #preprint | SkillFlow: Flow-Driven Recursive Skill Evolution for Agentic O |
| 282 | `R04719` | arXiv.org | #benchmark #cost #ensemble #preprint #small-model | RadLite: Multi-Task LoRA Fine-Tuning of Small Language Models  |
| 283 | `R04724` | arXiv.org | #adaptive #benchmark #cost #preprint #small-model #tools | Learning to Seek Help: Dynamic Collaboration Between Small and |
| 284 | `R04725` | arXiv.org | #benchmark #cost #multi-agent #preprint | When Less Latent Leads to Better Relay: Information-Preserving |
| 285 | `R04728` | arXiv.org | #benchmark #preprint #safety #tools | Open, Reliable, and Collective: A Community-Driven Framework f |
| 286 | `R04731` | The Web Conference | #adaptive #debate #multi-agent #verify | Belief-Driven Multi-Agent Collaboration via Approximate Perfec |
| 287 | `R04732` | arXiv.org | #adaptive #benchmark #multi-agent #preprint | Graph of States: Solving Abductive Tasks with Large Language M |
| 288 | `R04738` | arXiv.org | #benchmark #debate #ensemble #multi-agent #preprint #safety | Breaking the Martingale Curse: Multi-Agent Debate via Asymmetr |
| 289 | `R04743` | arXiv.org | #adaptive #benchmark #multi-agent #preprint | Information-Theoretic Privacy Control for Sequential Multi-Age |
| 290 | `R04744` | arXiv.org | #adaptive #benchmark #cost #difficulty #preprint #rag #tools | Learning to Configure Agentic AI Systems |
| 291 | `R04747` | arXiv.org | #cost #difficulty #multi-agent #preprint #rag | Agent Primitives: Reusable Latent Building Blocks for Multi-Ag |
| 292 | `R04749` |  | #adaptive #benchmark #cost #multi-agent #preprint #rag | Symphony-Coord: Adaptive Routing for Multi-Agent LLM Systems |
| 293 | `R04750` | arXiv.org | #adaptive #benchmark #cost #preprint #rag #safety #tools | MoCo: A One-Stop Shop for Model Collaboration Research |
| 294 | `R04753` | Annual Meeting of the Association  | #benchmark #diagnosis #rag #verify | Strong Reasoning Isn't Enough: Evaluating Evidence Elicitation |
| 295 | `R04754` | arXiv.org | #cost #multi-agent #preprint #tools | Sponge Tool Attack: Stealthy Denial-of-Efficiency against Tool |
| 296 | `R04757` | Annual Meeting of the Association  | #adaptive #benchmark #cost #ensemble | LLMRouterBench: A Massive Benchmark and Unified Framework for  |
| 297 | `R04758` | arXiv.org | #adaptive #cost #difficulty #multi-agent #preprint | Orchestrating Intelligence: Confidence-Aware Routing for Effic |
| 298 | `R04759` | IEEE Access | #adaptive #benchmark #debate #multi-agent #rag #safety #tools #verify | Tool-MAD: A Multi-Agent Debate Framework for Fact Verification |
| 299 | `R04761` | arXiv.org | #benchmark #cost #multi-agent #preprint | Batch-of-Thought: Cross-Instance Learning for Enhanced LLM Rea |
| 300 | `R04867` | Annual Meeting of the Association  |  | CoTrust: Privacy-Preserving Collaboration Between Large and Sm |
| 301 | `R04868` | Annual Meeting of the Association  | #benchmark #cost #difficulty #multi-agent #rag | CondenseFlow: Scalable Latent Space Collaboration via Semantic |
| 302 | `R04877` | arXiv.org | #adaptive #benchmark #cost #difficulty #ensemble #multi-agent #preprint #rag #safety #verify | Unifying Temporal and Structural Credit Assignment in LLM-Base |
| 303 | `R04884` | arXiv.org | #adaptive #cost #debate #multi-agent #preprint #verify | AgentArk: Distilling Multi-Agent Intelligence into a Single LL |
| 304 | `R04923` | Proceedings of the Language Resour |  | UIC-AIHealth4All at ArchEHR-QA 2026: Answer-First Evidence Gro |
| 305 | `R04927` | arXiv.org | #diagnosis #ensemble #preprint #rag #safety #verify | Enhancing the Reliability of Medical AI through Expert-guided  |
| 306 | `R04930` | arXiv.org | #adaptive #preprint #rag | TextResNet: Decoupling and Routing Optimization Signals in Com |
| 307 | `R04934` | arXiv.org | #benchmark #cost #multi-agent #preprint #safety #tools #verify | Textual Equilibrium Propagation for Deep Compound AI Systems |
| 308 | `R05005` | arXiv.org | #adaptive #benchmark #cost #difficulty #multi-agent #preprint #rag | Recursive Multi-Agent Systems |
| 309 | `R05015` | BioNLP@ACL | #diagnosis | Diagnosing Lower Extremity Arteriovenous Diseases Using Agenti |
| 310 | `R05020` | arXiv.org | #benchmark #debate #ensemble #multi-agent #preprint #role-play #safety | AgentPSO: Evolving Agent Reasoning Skill via Multi-agent Parti |
| 311 | `R00045` | BMJ digital health & AI | #benchmark #cost #medbullets #medqa #rag #verify | MedMobile: a mobile-sized language model with clinical capabil |
| 312 | `R00140` | npj Health Systems | #benchmark #diagnosis #multi-agent #verify | MAP: Evaluation and Multi-Agent Enhancement of Large Language  |
| 313 | `R00447` | Frontiers in artificial intelligen | #diagnosis #ensemble #rag #safety #tools #verify | Leveraging Imperfection with MEDLEY A Multi-Model Approach Har |
| 314 | `R01162` | Research Square | #cost #ensemble #preprint #safety #small-model #usmle #verify | Learning the Phenotype of Medical Hallucinations |
| 315 | `R01168` | medRxiv | #benchmark #cost #difficulty #preprint #rag #role-play | Multidisciplinary large language model agent teams for precisi |
| 316 | `R01175` | medRxiv | #benchmark #preprint | Benchmarking GPT-5 Performance and Repeatability on the Japane |
| 317 | `R01186` | medRxiv | #cost #multi-agent #preprint #rag #safety #verify | ENTAgents: AI Agents for Complex Knowledge Otolaryngology |
| 318 | `R01189` | medRxiv | #adaptive #benchmark #cost #diagnosis #preprint #verify | Towards Metacognitive Clinical Reasoning: Benchmarking MD-PIE  |
| 319 | `R01201` | Research Square | #benchmark #debate #diagnosis #preprint #safety #verify | Med-AgentX: Multimodal Large Language Model Agents with Explai |
| 320 | `R01203` | Research Square | #benchmark #diagnosis #multi-agent #preprint #verify | Evaluation and Enhancement of Large Language Models for In-Pat |
| 321 | `R01224` | bioRxiv | #adaptive #diagnosis #multi-agent #preprint #rag #role-play | HEAL-KGGen: A Hierarchical Multi-Agent LLM Framework with Know |
| 322 | `R01232` | medRxiv | #benchmark #diagnosis #multi-agent #preprint #safety | Toward the Autonomous AI Doctor: Quantitative Benchmarking of  |
| 323 | `R01242` | medRxiv | #adaptive #benchmark #cost #diagnosis #difficulty #multi-agent #preprint #rag #role-play #verify | AI vs Human Performance in Conversational Hospital-Based Neuro |
| 324 | `R01250` | medRxiv | #benchmark #ensemble #preprint | Introducing Answered with Evidence - a framework for evaluatin |
| 325 | `R01354` | arXiv.org | #benchmark #difficulty #mmlu #preprint #verify | Evolving Language Models without Labels: Majority Drives Selec |
| 326 | `R01371` | arXiv.org | #adaptive #benchmark #diagnosis #preprint | Evolving Interactive Diagnostic Agents in a Virtual Clinical E |
| 327 | `R01372` | arXiv.org | #benchmark #cost #ensemble #mmlu #preprint #rag #verify | TraPO: A Semi-Supervised Reinforcement Learning Framework for  |
| 328 | `R01467` | Proceedings of the AAAI Conference | #adaptive #benchmark #cost #mmlu #multi-agent #rag | Cost-Effective Communication: An Auction-based Method for Lang |
| 329 | `R01470` | arXiv.org | #adaptive #benchmark #diagnosis #preprint #safety #verify | Exploring the Inquiry-Diagnosis Relationship with Advanced Pat |
| 330 | `R01501` | International Conference on Medica | #adaptive #benchmark #diagnosis #multi-agent #rag #tools #verify | Self-Evolving Multi-Agent Simulations for Realistic Clinical I |
| 331 | `R01513` | Conference on Empirical Methods in | #benchmark #multi-agent | NurseLLM: The First Specialized Language Model for Nursing |
| 332 | `R01528` | arXiv.org | #cost #diagnosis #ensemble #preprint #rag #tools #verify | CureAgent: A Training-Free Executor-Analyst Framework for Clin |
| 333 | `R01547` | Conference and Labs of the Evaluat | #benchmark #ensemble #rag | Beyond Retrieval: Ensembling Cross-Encoders and GPT Rerankers  |
| 334 | `R01594` | Proceedings of the 33rd ACM Intern | #adaptive #diagnosis | Learning to Be a Doctor: Searching for Effective Medical Agent |
| 335 | `R01608` | arXiv.org | #adaptive #cost #debate #mmlu #multi-agent #preprint | SMAGDi: Socratic Multi Agent Interaction Graph Distillation fo |
| 336 | `R01621` |  | #benchmark #cost #ensemble #medmcqa #medqa #preprint #rag #safety #usmle | MedBayes-Lite: A Clinical Uncertainty Governance Layer for Ris |
| 337 | `R01640` | Conference on Empirical Methods in | #benchmark #cost #debate #mmlu #multi-agent #rag #verify | Uncertainty-Aware Answer Selection for Improved Reasoning in M |
| 338 | `R01699` | arXiv.org | #adaptive #cost #difficulty #mmlu #preprint | HybridFlow: Resource-Adaptive Subtask Routing for Efficient Ed |
| 339 | `R01701` |  | #benchmark #cost #diagnosis #preprint | Uncertainty-Aware Calibrated Clinical Text Classification with |
| 340 | `R01723` | International Conference on Machin | #ensemble #mmlu #rag | VersaPRM: Multi-Domain Process Reward Model via Synthetic Reas |
| 341 | `R01730` | Journal of King Saud University: C | #adaptive #benchmark #debate #ensemble #mmlu #multi-agent #safety #verify | Adaptive heterogeneous multi-agent debate for enhanced educati |
| 342 | `R01734` | Proceedings of the 33rd ACM Intern | #diagnosis #multi-agent | Tree-of-Reasoning: Towards Complex Medical Diagnosis via Multi |
| 343 | `R01766` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #role-play #safety | CataractSurg-80K: Knowledge-Driven Benchmarking for Structured |
| 344 | `R01782` | arXiv.org | #adaptive #benchmark #ensemble #mmlu #preprint | AutoBench: Automating LLM Evaluation through Reciprocal Peer A |
| 345 | `R01836` | Mathematics | #benchmark #rag #safety | Correctness Coverage Evaluation for Medical Multiple-Choice Qu |
| 346 | `R01848` | Proceedings of the AAAI Conference | #benchmark #cost #ensemble #mmlu #rag | Latent Self-Consistency for Reliable Majority-Set Selection in |
| 347 | `R01851` | arXiv.org | #cost #diagnosis #preprint #rag | Improving Interactive Diagnostic Ability of a Large Language M |
| 348 | `R01887` | European Conference on Artificial  | #adaptive #benchmark #multi-agent #role-play #safety #small-model | SOLVE-Med: Specialized Orchestration for Leading Vertical Expe |
| 349 | `R01936` | arXiv.org | #benchmark #multi-agent #preprint #rag #verify | Knowledge-Driven Agentic Scientific Corpus Distillation Framew |
| 350 | `R01949` | arXiv.org | #ensemble #mmlu #preprint #rag #verify | ContextPRM: Leveraging Contextual Coherence for multi-domain T |
| 351 | `R01970` | Conference on Empirical Methods in | #adaptive #benchmark #diagnosis #verify | Ask Patients with Patience: Enabling LLMs for Human-Centric Me |
| 352 | `R01975` | arXiv.org | #adaptive #benchmark #cost #mmlu #multi-agent #preprint | RoBoN: Routed Online Best-of-n for Test-Time Scaling with Mult |
| 353 | `R01998` | arXiv.org | #benchmark #cost #multi-agent #preprint #small-model | TeamMedAgents: Pareto-Efficient Multi-Agent Medical Reasoning  |
| 354 | `R02052` | arXiv.org | #benchmark #diagnosis #multi-agent #preprint #rag #small-model #verify | MACD: Multi-Agent Clinical Diagnosis with Self-Learned Knowled |
| 355 | `R02054` | arXiv.org | #benchmark #mmlu #preprint #rag #safety | Conformal P-Value in Multiple-Choice Question Answering Tasks  |
| 356 | `R02063` |  | #adaptive #cost #ensemble #multi-agent #preprint | MAC: Masked Agent Collaboration Boosts Large Language Model Me |
| 357 | `R02080` | arXiv.org | #benchmark #cost #diagnosis #preprint #verify | CancerGUIDE: Cancer Guideline Understanding via Internal Disag |
| 358 | `R02106` | arXiv.org | #benchmark #cost #ensemble #mmlu #preprint | Sample, Don't Search: Rethinking Test-Time Alignment for Langu |
| 359 | `R02132` | arXiv.org | #benchmark #cost #preprint #rag #tools #verify | MedBrowseComp: Benchmarking Medical Deep Research and Computer |
| 360 | `R02151` | arXiv.org | #adaptive #benchmark #ensemble #medqa #preprint #rag | BanglaMedQA and BanglaMMedBench: Evaluating Retrieval-Augmente |
| 361 | `R02197` | Trans. Mach. Learn. Res. | #benchmark #ensemble #mmlu #rag | Rethinking Mixture-of-Agents: Is Mixing Different Large Langua |
| 362 | `R02374` | arXiv.org | #benchmark #preprint #safety #verify | SCARE: A Benchmark for SQL Correction and Question Answerabili |
| 363 | `R02378` | Conference on Empirical Methods in | #benchmark #rag | s3: You Don't Need That Much Data to Train a Search Agent via  |
| 364 | `R02401` | arXiv.org | #benchmark #diagnosis #ensemble #preprint #rag #verify | Standardization of Psychiatric Diagnoses -- Role of Fine-tuned |
| 365 | `R02419` | arXiv.org | #benchmark #ensemble #mmlu #multi-agent #preprint #rag | Beyond Majority Voting: LLM Aggregation by Leveraging Higher-O |
| 366 | `R02425` | North American Chapter of the Asso | #debate #diagnosis #multi-agent #rag #tools #verify | A Layered Debating Multi-Agent System for Similar Disease Diag |
| 367 | `R02426` |  | #ensemble #preprint | Self-ensemble: Mitigating Confidence Mis-calibration for Large |
| 368 | `R02431` | Nature Health | #adaptive #benchmark #debate #medqa #safety #tools #verify | Addressing Benchmarking Gaps in Large Language Models for Heal |
| 369 | `R02480` | Proceedings of the 34th ACM Intern | #benchmark #diagnosis #multi-agent #tools #verify | Trustworthy AI Psychotherapy: Multi-Agent LLM Workflow for Cou |
| 370 | `R02499` | arXiv.org | #benchmark #multi-agent #preprint #rag #tools | A Novel Architecture for Symbolic Reasoning with Decision Tree |
| 371 | `R02528` | Conference on Empirical Methods in | #benchmark #cost #debate #mmlu #multi-agent #rag #role-play #tools #verify | MALLM: Multi-Agent Large Language Models Framework |
| 372 | `R02560` | arXiv.org | #benchmark #cost #debate #difficulty #mmlu #preprint | Pretraining on the Test Set Is No Longer All You Need: A Debat |
| 373 | `R02583` | arXiv.org | #benchmark #cost #mmlu #preprint | Annotation-Efficient Universal Honesty Alignment |
| 374 | `R02587` | Neural Information Processing Syst | #benchmark #diagnosis #difficulty #multi-agent #safety #tools | MTBBench: A Multimodal Sequential Clinical Decision-Making Ben |
| 375 | `R02633` | arXiv.org | #benchmark #cost #diagnosis #preprint | The Dialogue That Heals: A Comprehensive Evaluation of Doctor  |
| 376 | `R02667` | arXiv.org | #benchmark #cost #diagnosis #difficulty #preprint #rag | Sequential Diagnosis with Language Models |
| 377 | `R02669` |  | #benchmark #diagnosis #multi-agent #preprint #role-play #safety | Auditing medical multi-agent AI reveals risks of false consens |
| 378 | `R02670` |  | #adaptive #debate #mmlu #multi-agent #preprint #rag #safety #verify | Reasoning or Rambling? Exploring the Effect of Thinking on Age |
| 379 | `R02709` | arXiv.org | #cost #debate #diagnosis #ensemble #multi-agent #preprint #rag #safety | Multi-Agent Collaborative Intelligence: Dual-Dial Control for  |
| 380 | `R02717` | AMIA ... Annual Symposium proceedi | #cost #diagnosis #tools #verify | CDR-Agent: Intelligent Selection and Execution of Clinical Dec |
| 381 | `R02727` | Conference on Empirical Methods in | #benchmark #cost #difficulty #medqa #multi-agent #pubmedqa #small-model #verify | ReasonMed: A 370K Multi-Agent Generated Dataset for Advancing  |
| 382 | `R02729` | arXiv.org | #benchmark #ensemble #multi-agent #preprint #rag #safety #verify | Multi-LLM Collaboration for Medication Recommendation |
| 383 | `R02740` | arXiv.org | #benchmark #cost #multi-agent #preprint | Doctor-R1: Mastering Clinical Inquiry with Experiential Agenti |
| 384 | `R02744` | Conference on Empirical Methods in | #adaptive #benchmark #diagnosis #multi-agent #rag #role-play | A Knowledge-driven Adaptive Collaboration of LLMs for Enhancin |
| 385 | `R02758` | Annual Meeting of the Association  | #benchmark #diagnosis #rag #verify | MEDDxAgent: A Unified Modular Agent Framework for Explainable  |
| 386 | `R02784` | arXiv.org | #adaptive #benchmark #cost #diagnosis #preprint #rag #verify | ClinDEF: A Dynamic Evaluation Framework for Large Language Mod |
| 387 | `R02794` | arXiv.org | #benchmark #cost #multi-agent #preprint #rag #small-model #verify | MA-RAG: Multi-Agent Retrieval-Augmented Generation via Collabo |
| 388 | `R02796` | arXiv.org | #ensemble #preprint #rag | LENS: Learning Ensemble Confidence from Neural States for Mult |
| 389 | `R02798` | arXiv.org | #benchmark #cost #ensemble #medqa #preprint #safety #verify | Honesty over Accuracy: Trustworthy Language Models through Rei |
| 390 | `R02802` | arXiv.org | #adaptive #cost #ensemble #preprint | The challenge of uncertainty quantification of large language  |
| 391 | `R02803` | arXiv.org | #benchmark #cost #mmlu #multi-agent #preprint #rag | How to Train a Leader: Hierarchical Reasoning in Multi-Agent L |
| 392 | `R02849` | arXiv.org | #adaptive #benchmark #medqa #mmlu #preprint #role-play #safety | Patient-Zero: Scaling Synthetic Patient Agents to Real-World D |
| 393 | `R02895` | ArabicNLP | #ensemble #rag #role-play #safety | !MSA at AraHealthQA 2025 Shared Task: Enhancing LLM Performanc |
| 394 | `R02922` |  | #benchmark #cost #diagnosis #preprint #rag #verify | GraphMed-LT: Patient-Specific Graph Memory with Latent Clinica |
| 395 | `R02943` | IJCNLP-AACL | #benchmark #cost #ensemble #safety | Quantifying and Mitigating Selection Bias in LLMs: A Transfera |
| 396 | `R02945` | npj Digital Medicine | #adaptive #benchmark #rag | MedKGent: A Large Language Model Agent Framework for Construct |
| 397 | `R02990` | HHAI Workshops | #adaptive #diagnosis #safety #tools #verify | MedSyn: Enhancing Diagnostics with Human-AI Collaboration |
| 398 | `R03016` | arXiv.org | #adaptive #benchmark #diagnosis #multi-agent #preprint | Empowering Medical Multi-Agents with Clinical Consultation Flo |
| 399 | `R03047` | Conference of the European Chapter | #adaptive #benchmark #ensemble #mmlu #rag | DFPE: A Diverse Fingerprint Ensemble for Enhancing LLM Perform |
| 400 | `R03060` | arXiv.org | #adaptive #benchmark #mmlu #multi-agent #preprint #rag #verify | HALO: Hierarchical Autonomous Logic-Oriented Orchestration for |
| 401 | `R03086` | arXiv.org | #benchmark #diagnosis #difficulty #preprint #rag #role-play #tools | Towards Conversational AI for Disease Management |
| 402 | `R03114` | Poster Volume 0007 The 2026 Twenty | #benchmark #difficulty #medqa #small-model #usmle | QM-ToT: A Medical Tree of Thoughts Reasoning Framework for Qua |
| 403 | `R03125` | arXiv.org | #benchmark #diagnosis #ensemble #multi-agent #preprint #safety #verify | MedMMV: A Controllable Multimodal Multi-Agent Framework for Re |
| 404 | `R03151` |  | #benchmark #cost #difficulty #multi-agent #preprint #rag #verify | Bridging Clinical Narratives and ACR Appropriateness Guideline |
| 405 | `R03197` |  | #benchmark #diagnosis #preprint | Teaching large language models to reason like expert diagnosti |
| 406 | `R03207` | International Journal of Scientifi | #adaptive #benchmark #cost #diagnosis #difficulty #rag #role-play | Agentic AI for Clinical Decision Support: Real-Time Diagnosis, |
| 407 | `R03223` | Proceedings of the 24th Workshop o | #cost #rag #verify | Neural at ArchEHR-QA 2025: Agentic Prompt Optimization for Evi |
| 408 | `R03256` | arXiv.org | #benchmark #cost #mmlu #multi-agent #preprint #small-model | MASPRM: Multi-Agent System Process Reward Model |
| 409 | `R03457` | arXiv.org | #benchmark #medqa #multi-agent #preprint #small-model #tools #verify | Fathom-DeepResearch: Unlocking Long Horizon Information Retrie |
| 410 | `R03491` | Neural Information Processing Syst | #benchmark #mmlu #multi-agent | Belief-Calibrated Multi-Agent Consensus Seeking for Complex NL |
| 411 | `R03495` | arXiv.org | #multi-agent #preprint #rag #verify | DoctorRAG: Medical RAG Fusing Knowledge with Patient Analogy t |
| 412 | `R03523` |  | #benchmark #medqa #preprint #rag | CALM: Unleashing the Cross-Lingual Self-Aligning Ability of La |
| 413 | `R03530` |  | #preprint #rag #safety #verify | MedTrust-RAG: Evidence Verification and Trust Alignment for Bi |
| 414 | `R03532` |  | #benchmark #multi-agent #preprint #rag #role-play #safety #tools | First, do NOHARM: a medical safety benchmark and randomized st |
| 415 | `R03666` | 2025 China Automation Congress (CA |  | OrthoTraceGLM: A Knowledge-Traced Large Language Model for Ort |
| 416 | `R04768` | arXiv.org | #adaptive #benchmark #diagnosis #difficulty #preprint #role-play #safety #tools #verify | CP-Env: Evaluating Large Language Models on Clinical Pathways  |
| 417 | `R04772` | arXiv.org | #benchmark #cost #preprint #tools #verify | E-valuator: Reliable Agent Verifiers with Sequential Hypothesi |
| 418 | `R04775` | AAAI Conference on Artificial Inte | #cost #debate #multi-agent #rag | iMAD: Intelligent Multi-Agent Debate for Efficient and Accurat |
| 419 | `R04783` | arXiv.org | #benchmark #multi-agent #preprint #verify | The Geometry of Dialogue: Graphing Language Models to Reveal S |
| 420 | `R04785` |  | #benchmark #preprint #safety | Towards Scalable Oversight via Partitioned Human Supervision |
| 421 | `R04787` | Neural Information Processing Syst | #adaptive #benchmark #cost #multi-agent #rag #tools | Automated Composition of Agents: A Knapsack Approach for Agent |
| 422 | `R04790` | arXiv.org | #adaptive #preprint #rag | Don't Throw Away Your Pretrained Model |
| 423 | `R04791` | arXiv.org | #cost #diagnosis #preprint | CaRT: Teaching LLM Agents to Know When They Know Enough |
| 424 | `R04794` | arXiv.org | #adaptive #benchmark #preprint #rag #small-model #tools #verify | In-the-Flow Agentic System Optimization for Effective Planning |
| 425 | `R04798` | arXiv.org | #adaptive #cost #ensemble #multi-agent #preprint #rag #tools #verify | Eigen-1: Adaptive Multi-Agent Refinement with Monitor-Based RA |
| 426 | `R04807` | arXiv.org | #debate #multi-agent #preprint #rag #safety #small-model #verify | MArgE: Meshing Argumentative Evidence from Multiple Large Lang |
| 427 | `R04811` | Neural Information Processing Syst | #difficulty #rag | Conformal Information Pursuit for Interactively Guiding Large  |
| 428 | `R04812` | arXiv.org | #benchmark #cost #preprint #rag #verify | Read Quietly, Think Aloud: Decoupling Comprehension and Reason |
| 429 | `R04814` | Annual Meeting of the Association  | #benchmark #cost #diagnosis #multi-agent #rag #role-play | MAM: Modular Multi-Agent Framework for Multi-Modal Medical Dia |
| 430 | `R04815` | arXiv.org | #adaptive #benchmark #difficulty #multi-agent #preprint #role-play #safety | Tiered Agentic Oversight: A Hierarchical Multi-Agent System fo |
| 431 | `R04821` | arXiv.org | #benchmark #debate #multi-agent #preprint #role-play #safety #verify | MedSentry: Understanding and Mitigating Safety Risks in Medica |
| 432 | `R04822` | arXiv.org | #ensemble #preprint #rag #small-model | The Avengers: A Simple Recipe for Uniting Smaller Language Mod |
| 433 | `R04823` | arXiv.org | #benchmark #multi-agent #preprint | X-MAS: Towards Building Multi-Agent Systems with Heterogeneous |
| 434 | `R04828` | arXiv.org | #benchmark #preprint #rag | AgentRxiv: Towards Collaborative Autonomous Research |
| 435 | `R04835` |  | #benchmark #difficulty #preprint #rag #verify | Supervising the search process produces reliable and generaliz |
| 436 | `R04889` | arXiv.org | #benchmark #multi-agent #preprint | MASLab: A Unified and Comprehensive Codebase for LLM-based Mul |
| 437 | `R04890` | arXiv.org | #cost #preprint #rag #role-play #safety #verify | MARK: Memory Augmented Refinement of Knowledge |
| 438 | `R04949` | Neural Information Processing Syst | #adaptive #benchmark #cost | DyFlow: Dynamic Workflow Framework for Agentic Reasoning |
| 439 | `R04955` | AAAI Conference on Artificial Inte | #benchmark #cost #rag #safety #tools #verify | HierSearch: A Hierarchical Enterprise Deep Search Framework In |
| 440 | `R04956` | arXiv.org | #benchmark #cost #multi-agent #preprint | Evaluating Large Language Models as Expert Annotators |
| 441 | `R04995` | arXiv.org | #adaptive #cost #multi-agent #preprint #rag | DiSRouter: Distributed Self-Routing for LLM Selections |
| 442 | `R04999` | arXiv.org | #benchmark #preprint #safety #verify | MedBench v4: A Robust and Scalable Benchmark for Evaluating Ch |
| 443 | `R00490` | AMIA ... Annual Symposium proceedi | #cost #diagnosis #multi-agent #rag #role-play #safety #verify | KERAP: A Knowledge-Enhanced Reasoning Approach for Accurate Ze |
| 444 | `R00605` | Communications Medicine | #benchmark #cost #rag #role-play | Simulated patient systems powered by large language model-base |
| 445 | `R00828` | Frontiers in Oncology | #benchmark #ensemble | A recent evaluation on the performance of LLMs on radiation on |
| 446 | `R01406` | arXiv.org | #cost #ensemble #mmlu #preprint #rag | Divide, Reweight, and Conquer: A Logit Arithmetic Approach for |
| 447 | `R01434` | Information Fusion | #adaptive #benchmark #multi-agent #rag #safety | MedAide: Information fusion and anatomy of medical intents via |
| 448 | `R01440` | International Conference on Machin | #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent #rag | G-Designer: Architecting Multi-agent Communication Topologies  |
| 449 | `R01463` | Neural Information Processing Syst | #adaptive #benchmark #rag #role-play | MedChain: Bridging the Gap Between LLM Agents and Clinical Pra |
| 450 | `R01572` | Clinical Natural Language Processi | #benchmark #ensemble #rag | PromptMind Team at MEDIQA-CORR 2024: Improving Clinical Text C |
| 451 | `R01606` | arXiv.org | #adaptive #benchmark #diagnosis #medqa #preprint #rag #safety #tools | AgentClinic: a multimodal agent benchmark to evaluate AI in si |
| 452 | `R01630` | arXiv.org | #adaptive #benchmark #diagnosis #multi-agent #preprint #rag #safety | Enhancing Diagnostic Accuracy through Multi-Agent Conversation |
| 453 | `R01643` | arXiv.org | #adaptive #benchmark #diagnosis #preprint #verify | Adaptive Reasoning and Acting in Medical Language Agents |
| 454 | `R01817` | 2024 IEEE International Conference | #debate #multi-agent | ArgMed-Agents: Explainable Clinical Decision Reasoning with LL |
| 455 | `R01835` | arXiv.org | #benchmark #cost #preprint | From Medprompt to o1: Exploration of Run-Time Strategies for M |
| 456 | `R01874` | arXiv.org | #benchmark #preprint #rag #safety | Accuracy and Consistency of LLMs in the Registered Dietitian E |
| 457 | `R01985` | arXiv.org | #adaptive #cost #diagnosis #difficulty #multi-agent #preprint #tools | A Demonstration of Adaptive Collaboration of Large Language Mo |
| 458 | `R02081` | KNOWLLM | #adaptive #diagnosis #multi-agent #rag #safety | ClinicalRAG: Enhancing Clinical Decision Support through Heter |
| 459 | `R02092` | arXiv.org | #cost #ensemble #preprint #verify | Probabilistic Consensus through Ensemble Validation: A Framewo |
| 460 | `R02100` | Annual Meeting of the Association  | #benchmark #cost #ensemble #mmlu #safety | SelectLLM: Query-Aware Efficient Selection Algorithm for Large |
| 461 | `R02216` | Annual Meeting of the Association  | #benchmark #difficulty #mmlu #rag #safety #small-model | SOTOPIA-π: Interactive Learning of Socially Intelligent Langua |
| 462 | `R02275` | Advances in Artificial Intelligenc | #benchmark #diagnosis #difficulty #multi-agent #rag #role-play #tools #verify | Development of a Large Language Model-based Multi-Agent Clinic |
| 463 | `R02281` | NEJM AI | #diagnosis #ensemble #rag #tools | Combining Insights From Multiple Large Language Models Improve |
| 464 | `R02318` | Neural Information Processing Syst | #medmcqa #rag #small-model #tools | AGILE: A Novel Reinforcement Learning Framework of LLM Agents |
| 465 | `R02354` | arXiv.org | #benchmark #diagnosis #preprint #safety | ClinicalLab: Aligning Agents for Multi-Departmental Clinical D |
| 466 | `R02388` | arXiv.org | #adaptive #benchmark #diagnosis #difficulty #medqa #preprint #pubmedqa #role-play | IMAS: A Comprehensive Agentic Approach to Rural Healthcare Del |
| 467 | `R02536` | 2024 IEEE International Conference | #rag #safety | SurgBox: Agent-Driven Operating Room Sandbox with Surgery Copi |
| 468 | `R02561` | arXiv.org | #adaptive #mmlu #preprint | Input Conditioned Graph Generation for Language Agents |
| 469 | `R02577` | Conference on Empirical Methods in | #benchmark #cost #ensemble #mmlu | LLM-TOPLA: Efficient LLM Ensemble by Maximising Diversity |
| 470 | `R02609` | arXiv.org | #benchmark #ensemble #preprint #role-play #safety | Polaris: A Safety-focused LLM Constellation Architecture for H |
| 471 | `R02719` | International Conference on Comput | #adaptive #benchmark #diagnosis #multi-agent | AI Hospital: Benchmarking Large Language Models in a Multi-age |
| 472 | `R02736` | AAAI Conference on Artificial Inte | #diagnosis #rag #role-play #small-model #tools | RareAgents: Autonomous Multi-disciplinary Team for Rare Diseas |
| 473 | `R02864` | AAAI Bridge Program | #diagnosis #multi-agent #rag | KG4Diagnosis: A Hierarchical Multi-Agent LLM Framework with Kn |
| 474 | `R02952` | Security, Privacy and Trust Manage | #benchmark #multi-agent #role-play | Evaluating Persona Prompting for Question Answering Tasks |
| 475 | `R04842` | International Conference on Machin |  | Model Swarms: Collaborative Search to Adapt LLM Experts via Sw |
| 476 | `R04847` | Conference on Empirical Methods in | #benchmark #cost #rag | ConU: Conformal Uncertainty in Large Language Models with Corr |
| 477 | `R04850` | North American Chapter of the Asso | #difficulty | Language Models are Alignable Decision-Makers: Dataset and App |
| 478 | `R04896` | International Conference on Machin | #multi-agent | On the Resilience of LLM-Based Multi-Agent Collaboration with  |
| 479 | `R04978` | arXiv.org | #adaptive #preprint #tools | Truth or Deceit? A Bayesian Decoding Game Enhances Consistency |
| 480 | `R04994` | arXiv.org | #adaptive #multi-agent #preprint | PolyRouter: A Multi-LLM Querying System |
| 481 | `R01251` | medRxiv | #benchmark #diagnosis #preprint #verify | Guidelines For Rigorous Evaluation of Clinical LLMs For Conver |
| 482 | `R01923` | arXiv.org | #benchmark #diagnosis #difficulty #preprint | Methods to Estimate Large Language Model Confidence |
| 483 | `R02020` | arXiv.org | #adaptive #cost #mmlu #preprint | A Dynamic LLM-Powered Agent Network for Task-Oriented Agent Co |
| 484 | `R04861` | Neurocomputing | #adaptive #debate #multi-agent #rag #role-play | Learning to break: Knowledge-enhanced reasoning in multi-agent |
| 485 | `R04863` | International Conference on Machin | #benchmark #cost #debate #difficulty #multi-agent #role-play | Should we be going MAD? A Look at Multi-Agent Debate Strategie |
| 486 | `R04898` | International Conference on Learni | #adaptive #rag #safety | Chain-of-Knowledge: Grounding Large Language Models via Dynami |

### S1. MediHive: A Decentralized Agent Collective for Medical Reasoning ★★

- **ID** `R00069` · **年份** 2026 · **发表于** 2026 IEEE 14th International Conference on Healthcare Informatics (ICHI) · **DOI** 10.1007/s41666-026-00239-7 · **PMID** 42666549 · **arXiv** 2603.27150
- **文件** `documents/arXiv_2603.27150.pdf` · **文本** `extraction/text/arXiv_2603.27150.txt`
- **链接** https://doi.org/10.1007/s41666-026-00239-7
- **内容** Large language models (LLMs) have revolutionized medical reasoning tasks, yet single-agent systems often falter on complex, interdisciplinary problems requiring robust handling of uncertainty and conflicting evidence.
- **tags** #debate #medqa #multi-agent #pubmedqa #rag

### S2. Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration ★★

- **ID** `R00116` · **年份** 2026 · **发表于** International Conference on Learning Representations · **PMID** 42583150 · **arXiv** 2604.17148
- **文件** `documents/arXiv_2604.17148.pdf` · **文本** `extraction/text/arXiv_2604.17148.txt`
- **链接** https://pubmed.ncbi.nlm.nih.gov/42583150/
- **内容** With an ever-growing zoo of LLMs and benchmarks, the need to orchestrate multiple models for improved task performance has never been more pressing.
- **tags** #benchmark #cost #ensemble #medmcqa #mmlu #multi-agent #rag #verify

### S3. Let large language models judge each other: multi-agent peer-reviewed reasoning for medical question answering ★★

- **ID** `R00258` · **年份** 2026 · **发表于** Journal of the American Medical Informatics Association : JAMIA · **DOI** 10.1093/jamia/ocag042 · **PMID** 42289818
- **文件** `documents/DOI_10_1093_jamia_ocag042.pdf` · **文本** `extraction/text/DOI_10_1093_jamia_ocag042.txt`
- **链接** https://doi.org/10.1093/jamia/ocag042
- **内容** Objective To enhance the accuracy, interpretability, and robustness of large language models (LLMs) in medical question answering (MedQA).
- **tags** #benchmark #ensemble #headqa #medqa #multi-agent #pubmedqa #rag #small-model #usmle

### S4. MedARC: Adaptive multi-agent refinement and collaboration for enhanced medical reasoning in large language models ★★

- **ID** `R00682` · **年份** 2026 · **发表于** International journal of medical informatics · **DOI** 10.1016/j.ijmedinf.2025.106136 · **PMID** 41109093
- **文件** `documents/DOI_10_1016_j_ijmedinf_2025_106136.pdf` · **文本** `extraction/text/DOI_10_1016_j_ijmedinf_2025_106136.txt`
- **链接** https://doi.org/10.1016/j.ijmedinf.2025.106136
- **内容** Background Large Language Models (LLMs) have shown remarkable potential in medical question answering (QA), yet their deployment in clinical settings remains limited by hallucinations, inconsistent reasoning, and difficulties in handling complex biomedical information.
- **tags** #adaptive #benchmark #debate #difficulty #ensemble #medqa #multi-agent #pubmedqa #safety #verify

### S5. Adaptive Compressed-Based Privacy-Preserving Large Language Model for Sensitive Healthcare ★★

- **ID** `R00875` · **年份** 2026 · **发表于** IEEE journal of biomedical and health informatics · **DOI** 10.1109/jbhi.2025.3558935 · **PMID** 40198302
- **文件** `documents/DOI_10_1109_jbhi_2025_3558935.pdf` · **文本** `extraction/text/DOI_10_1109_jbhi_2025_3558935.txt`
- **链接** https://doi.org/10.1109/jbhi.2025.3558935
- **内容** The emergence of large language models (LLMs) has been a key enabler of technological innovation in healthcare. People can conveniently obtain a more accurate medical consultation service by utilizing LLMs' powerful knowledge inference capability.
- **tags** #adaptive #cost #role-play #safety

### S6. Benchmarking Clinical Reasoning in Large Language Models: A Comparative Assessment Study ★★

- **ID** `R01136` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.03.13.26347597
- **文件** `documents/DOI_10_64898_2026_03_13_26347597.pdf` · **文本** `extraction/text/DOI_10_64898_2026_03_13_26347597.txt`
- **链接** https://doi.org/10.64898/2026.03.13.26347597
- **内容** Evaluation of Large Language Models (LLMs) and their clinical competence has mainly focused on conventional multiple-choice (MCQ) formatted medical question answering exams, yielding benchmarks like MedQA-USMLE, where models have already exceeded expert-level performance.
- **tags** #benchmark #ensemble #medqa #preprint #usmle

### S7. Neurosymbolic Multi-Agent Large Language Model System Versus Specialist Physicians in COPD and Asthma Management: A Comparative Performance Evaluation Using Guideline-Based Clinical Vignettes ★★

- **ID** `R01193` · **年份** 2026 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-9262455/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_9262455_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_9262455_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-9262455/v1
- **内容** Abstract Background Chronic obstructive pulmonary disease (COPD) and asthma collectively affect over 500 million individuals worldwide and represent leading causes of respiratory-related morbidity, healthcare utilization, and preventable mortality.
- **tags** #benchmark #cost #diagnosis #multi-agent #preprint #rag #role-play #usmle

### S8. Enhancing Medical Question Answering via a Multi-Agent Debate Framework ★★

- **ID** `R01364` · **年份** 2026 · **发表于** 2026 IEEE 16th Annual Computing and Communication Workshop and Conference (CCWC) · **DOI** 10.1109/ccwc67433.2026.11393824
- **文件** `documents/DOI_10_1109_ccwc67433_2026_11393824.pdf` · **文本** `extraction/text/DOI_10_1109_ccwc67433_2026_11393824.txt`
- **链接** https://doi.org/10.1109/ccwc67433.2026.11393824
- **内容** Despite large language models (LLMs) showing strong capabilities in general medical question answering, they still struggle with multi-domain knowledge coverage, consistent reasoning, and preventing hallucination in complex clinical conditions.
- **tags** #adaptive #debate #ensemble #medmcqa #medqa #multi-agent #rag #role-play #safety

### S9. Trust but Verify: Mitigating Medical Hallucinations via Post-Hoc Adversarial Auditing and Multi-Agent Feedback Loops ★★

- **ID** `R01381` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.14149
- **文件** `documents/arXiv_2606.14149.pdf` · **文本** `extraction/text/arXiv_2606.14149.txt`
- **链接** https://arxiv.org/abs/2606.14149
- **内容** Large Language Models (LLMs) are increasingly deployed in healthcare settings, yet their tendency to hallucinate poses risks when clinical decisions are involved.
- **tags** #benchmark #debate #multi-agent #preprint #safety #verify

### S10. Don't Always Pick the Highest-Performing Model: An Information Theoretic View of LLM Ensemble Selection ★★

- **ID** `R01394` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.08003
- **文件** `documents/arXiv_2602.08003.pdf` · **文本** `extraction/text/arXiv_2602.08003.txt`
- **链接** https://arxiv.org/abs/2602.08003
- **内容** Large language models (LLMs) are often ensembled together to improve overall reliability and robustness, but in practice models are strongly correlated. This raises a fundamental question: which models should be selected when forming an LLM ensemble?
- **tags** #cost #ensemble #medmcqa #mmlu #preprint

### S11. DrugClaw and DrugAudit: A Primary-Source-Grounded Agent and Authority-Aware Benchmark for Drug-Information Question Answering ★★

- **ID** `R01407` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.01434
- **文件** `documents/arXiv_2606.01434.pdf` · **文本** `extraction/text/arXiv_2606.01434.txt`
- **链接** https://arxiv.org/abs/2606.01434
- **内容** Drug-information question answering is a high-stakes setting where hallucinated facts can mislead clinical decision-making and the provenance of each cited fact matters as much as the fact itself.
- **tags** #benchmark #cost #medqa #multi-agent #preprint #pubmedqa #rag #safety

### S12. TR-ICRL: Test-Time Rethinking for In-Context Reinforcement Learning ★★

- **ID** `R01428` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.00438
- **文件** `documents/arXiv_2604.00438.pdf` · **文本** `extraction/text/arXiv_2604.00438.txt`
- **链接** https://arxiv.org/abs/2604.00438
- **内容** In-Context Reinforcement Learning (ICRL) enables Large Language Models (LLMs) to learn online from external rewards directly within the context window.
- **tags** #benchmark #ensemble #medqa #preprint #rag #small-model #verify

### S13. Tumor board–based multi-agent LLMs with guideline retrieval and consensus deliberation: Implications for hepatocellular carcinoma clinical reasoning ★★

- **ID** `R01554` · **年份** 2026 · **发表于** Journal of Clinical Oncology · **DOI** 10.1200/jco.2026.44.16_suppl.e16015
- **文件** `documents/DOI_10_1200_jco_2026_44_16_suppl_e16015.pdf` · **文本** `extraction/text/DOI_10_1200_jco_2026_44_16_suppl_e16015.txt`
- **链接** https://doi.org/10.1200/jco.2026.44.16_suppl.e16015
- **内容** e16015 Background: Hepatocellular carcinoma (HCC), requires multidisciplinary decision-making across specialities. Multidisciplinary team (MDT) care has been associated with improved outcomes in HCC cohorts, yet major care-process gaps persist.
- **tags** #benchmark #cost #multi-agent #rag #role-play #small-model

### S14. From Talking Words to Sharing Thoughts: Scalable Multi-LLM Aggregation via Structured Message Passing ★★

- **ID** `R01595` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.00405
- **文件** `documents/arXiv_2606.00405.pdf` · **文本** `extraction/text/arXiv_2606.00405.txt`
- **链接** https://arxiv.org/abs/2606.00405
- **内容** The emergence of specialized, domain-tuned Large Language Models (LLMs) has demonstrated that smaller models can achieve expert-level performance in specific tasks, while struggling in out-of-domain settings.
- **tags** #benchmark #cost #ensemble #medmcqa #mmlu #multi-agent #preprint #verify

### S15. Multi-Agent Medical Debate System for Clinical Reasoning ★★

- **ID** `R01675` · **年份** 2026 · **发表于** 2026 IEEE International Conference on Industry 4.0, Artificial Intelligence, and Communications Technology (IAICT) · **DOI** 10.1109/iaict71158.2026.11620877
- **文件** `documents/DOI_10_1109_iaict71158_2026_11620877.pdf` · **文本** `extraction/text/DOI_10_1109_iaict71158_2026_11620877.txt`
- **链接** https://doi.org/10.1109/iaict71158.2026.11620877
- **内容** Clinical deployment of large language models (LLMs) for medical question answering faces three primary challenges: (1) models frequently produce unsupported or hallucinated claims because their parametric knowledge is not verified against biomedical evidence; (2) single-pass inference prevents iterative self-correction, leading to incomplete differential diagnoses; and (3) poorly calibrated confidence scores undermine clinician trust.
- **tags** #benchmark #debate #diagnosis #medqa #multi-agent #rag #safety #usmle #verify

### S16. BIT.UA at BioASQ 14B: Modular Retrieval with pg_textsearch and Qdrant, and Agent-Based Answer Generation ★★

- **ID** `R01719` · **年份** 2026 · **发表于** NR · **arXiv** 2609.04999
- **文件** `documents/arXiv_2609.04999.pdf` · **文本** `extraction/text/arXiv_2609.04999.txt`
- **链接** https://arxiv.org/abs/2609.04999
- **内容** This paper describes the participation of the BIT.UA team from the University of Aveiro in the 14th edition of the BioASQ Task B challenge on biomedical question answering.
- **tags** #adaptive #cost #debate #preprint #rag

### S17. GuidelineGuard: An Agentic Retrieval-Augmented Generation Framework with Sentence-Level Citation Auditing for Guideline-Grounded Question Answering ★★

- **ID** `R01799` · **年份** 2026 · **发表于** Computation · **DOI** 10.3390/computation14090210
- **文件** `documents/DOI_10_3390_computation14090210.pdf` · **文本** `extraction/text/DOI_10_3390_computation14090210.txt`
- **链接** https://doi.org/10.3390/computation14090210
- **内容** Background: Large language models (LLMs) can produce clinically plausible recommendations that are not adequately supported by authoritative evidence.
- **tags** #benchmark #cost #medqa #multi-agent #pubmedqa #rag #safety #small-model #verify

### S18. COMED: The Missing Middle Between Routing and Collaboration in Multi-LLM Inference ★★

- **ID** `R01839` · **年份** 2026 · **发表于** NR · **arXiv** 2609.26913
- **文件** `documents/arXiv_2609.26913.pdf` · **文本** `extraction/text/arXiv_2609.26913.txt`
- **链接** https://arxiv.org/abs/2609.26913
- **内容** No single Large Language Model (LLM) is uniformly reliable across queries, motivating multi-model inference systems that either route among models or combine their outputs.
- **tags** #adaptive #benchmark #cost #medqa #multi-agent #preprint #small-model #verify

### S19. Evaluating a Multi-Specialty Mixture-of-Experts Framework for Medical Question Answering Using LLM Agents and a DSPy Dispatcher ★★

- **ID** `R01881` · **年份** 2026 · **发表于** IEEE/ACM International Conference on Connected Health: Applications, Systems and Engineering Technologies · **DOI** 10.1109/chase69719.2026.00063
- **文件** `documents/DOI_10_1109_chase69719_2026_00063.pdf` · **文本** `extraction/text/DOI_10_1109_chase69719_2026_00063.txt`
- **链接** https://doi.org/10.1109/chase69719.2026.00063
- **内容** Large Language Models (LLMs) perform strongly on straightforward medical questions. However, they often struggle with queries that are either highly specialty-specific or span multiple clinical disciplines.
- **tags** #adaptive #benchmark #ensemble #medqa #small-model #usmle

### S20. RAG-Induced Failures in Multi-Agent Large Language Model Debate ★★

- **ID** `R01919` · **年份** 2026 · **发表于** 2026 1st International Conference on Emerging Technologies and Engineering Systems (ICETES) · **DOI** 10.1109/icetes68504.2026.11518808
- **文件** `documents/DOI_10_1109_icetes68504_2026_11518808.pdf` · **文本** `extraction/text/DOI_10_1109_icetes68504_2026_11518808.txt`
- **链接** https://doi.org/10.1109/icetes68504.2026.11518808
- **内容** Multi-agent Large Language Model (LLM) systems based on collaborative debate have been proposed to improve reasoning accuracy and robustness by aggregating diverse reasoning trajectories.
- **tags** #debate #ensemble #medmcqa #mmlu #multi-agent #rag #verify

### S21. ER04 Neurosymbolic multi-agent LLM versus unimodal LLM, endocrinology specialists, and surgeons on a USMLE-style endocrine surgical oncology examination ★★

- **ID** `R01935` · **年份** 2026 · **发表于** European Journal of Endocrinology · **DOI** 10.1093/ejendo/lvag128.043
- **文件** `documents/DOI_10_1093_ejendo_lvag128_043.pdf` · **文本** `extraction/text/DOI_10_1093_ejendo_lvag128_043.txt`
- **链接** https://doi.org/10.1093/ejendo/lvag128.043
- **内容** Surgical oncology decision-making requires integration of guideline knowledge with case-specific reasoning, a setting in which stand-alone large language models (LLMs) remain inconsistent.
- **tags** #adaptive #benchmark #difficulty #multi-agent #rag #role-play #tools #usmle

### S22. Agents Catching Agents: Shortcut Cascades and Benchmark Gaming in Clinical Multi-Agent Systems ★★

- **ID** `R01973` · **年份** 2026 · **发表于** NR · **arXiv** 2608.03744
- **文件** `documents/arXiv_2608.03744.pdf` · **文本** `extraction/text/arXiv_2608.03744.txt`
- **链接** https://arxiv.org/abs/2608.03744
- **内容** Clinical decision support is moving toward committees of language-model agents deliberating on a shared workspace. We ask whether such committees can be gamed by shortcuts, cues a benchmark rewards but a clinician would ignore.
- **tags** #benchmark #medmcqa #medqa #multi-agent #preprint #usmle #verify

### S23. Game-Theoretic Insights into Multi-Agent LLM Debate for Enhanced Clinical Question Answering ★★

- **ID** `R02006` · **年份** 2026 · **发表于** ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · **DOI** 10.1109/icassp55912.2026.11461952
- **文件** `documents/DOI_10_1109_icassp55912_2026_11461952.pdf` · **文本** `extraction/text/DOI_10_1109_icassp55912_2026_11461952.txt`
- **链接** https://doi.org/10.1109/icassp55912.2026.11461952
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #debate #multi-agent

### S24. Candidate supply and answer selection shape the value of LLM judging in multi-agent systems ★★

- **ID** `R02010` · **年份** 2026 · **发表于** NR · **arXiv** 2608.25937
- **文件** `documents/arXiv_2608.25937.pdf` · **文本** `extraction/text/arXiv_2608.25937.txt`
- **链接** https://arxiv.org/abs/2608.25937
- **内容** Multi-agent systems (MAS) sometimes already have the potential to answer correctly, but still report a wrong answer. Explaining this outcome is difficult because generation, communication and final answer-selection rules usually change simultaneously.
- **tags** #benchmark #diagnosis #difficulty #medxpertqa #mmlu #multi-agent #preprint

### S25. The Consistency Illusion: How Multi-Agent Debate Hides Reasoning Misalignment ★★

- **ID** `R02061` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.08457
- **文件** `documents/arXiv_2606.08457.pdf` · **文本** `extraction/text/arXiv_2606.08457.txt`
- **链接** https://arxiv.org/abs/2606.08457
- **内容** Multi-agent LLM systems for medical question answering often treat consensus as a reliability signal: if multiple agents agree on an answer, it is presumed trustworthy. However, answer-level consensus does not entail reasoning-level alignment.
- **tags** #benchmark #debate #medqa #multi-agent #preprint #safety #usmle #verify

### S26. GraphDx: A Cost-Aware Knowledge-Enhanced Multi-Agent Framework for Sequential Diagnosis ★★

- **ID** `R02143` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.1092 · **arXiv** 2607.15280
- **文件** `documents/arXiv_2607.15280.pdf` · **文本** `extraction/text/arXiv_2607.15280.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.1092
- **内容** Sequential diagnosis requires balancing diagnostic accuracy against resource costs through iterative information gathering.
- **tags** #cost #diagnosis #medqa #multi-agent #rag #verify

### S27. From Voting to Agent Collaboration: Answer-Type-Aware LLM Pipelines for BioASQ 14b ★★

- **ID** `R02245` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.06452
- **文件** `documents/arXiv_2607.06452.pdf` · **文本** `extraction/text/arXiv_2607.06452.txt`
- **链接** https://arxiv.org/abs/2607.06452
- **内容** Biomedical question answering requires not only accurate extraction of information from scientific literature but also reliable integration of evidence across multiple documents.
- **tags** #benchmark #ensemble #multi-agent #preprint #verify

### S28. Same Facts, Different Diagnosis: Measuring and Mitigating Narrative Anchoring in Clinical Language Models ★★

- **ID** `R02271` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.27384
- **文件** `documents/arXiv_2607.27384.pdf` · **文本** `extraction/text/arXiv_2607.27384.txt`
- **链接** https://arxiv.org/abs/2607.27384
- **内容** Large language models used for clinical diagnostic reasoning are sensitive to sociolinguistic register, not just clinical content.
- **tags** #benchmark #cost #diagnosis #preprint #role-play #safety #usmle #verify

### S29. Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA ★★

- **ID** `R02280` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.24481
- **文件** `documents/arXiv_2603.24481.pdf` · **文本** `extraction/text/arXiv_2603.24481.txt`
- **链接** https://arxiv.org/abs/2603.24481
- **内容** Miscalibrated confidence scores are a practical obstacle to deploying AI in clinical settings. A model that is always overconfident offers no useful signal for deferral.
- **tags** #benchmark #diagnosis #ensemble #medmcqa #medqa #multi-agent #preprint #role-play #small-model #usmle #verify

### S30. SEMA-RAG: A Self-Evolving Multi-Agent Retrieval-Augmented Generation Framework for Medical Reasoning ★★

- **ID** `R02417` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.917 · **arXiv** 2605.17101
- **文件** `documents/arXiv_2605.17101.pdf` · **文本** `extraction/text/arXiv_2605.17101.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.917
- **内容** Retrieval-Augmented Generation (RAG) is widely employed to mitigate risks such as hallucinations and knowledge obsolescence in medical question answering, yet its predominantly single-round, static retrieval paradigm misaligns with the multi-stage process of clinical reasoning.
- **tags** #adaptive #benchmark #difficulty #multi-agent #rag #role-play #safety

### S31. ER-MedRAG: A multi-agent reinforcement learning framework for reliable clinical retrieval-augmented reasoning ★★

- **ID** `R02575` · **年份** 2026 · **发表于** Journal of King Saud University: Computer and Information Sciences · **DOI** 10.1007/s44443-026-00825-0
- **文件** `documents/DOI_10_1007_s44443_026_00825_0.pdf` · **文本** `extraction/text/DOI_10_1007_s44443_026_00825_0.txt`
- **链接** https://doi.org/10.1007/s44443-026-00825-0
- **内容** Large language models (LLMs) have recently demonstrated impressive advances in complex reasoning, yet their performance in clinical natural language processing (NLP) remains limited.
- **tags** #benchmark #difficulty #medmcqa #medqa #medxpertqa #mmlu #multi-agent #pubmedqa #rag #small-model

### S32. Let LLMs Judge Each Other: Multi-Agent Peer-Reviewed Reasoning for Medical Question Answering ★★

- **ID** `R02777` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.15419
- **文件** `documents/arXiv_2606.15419.pdf` · **文本** `extraction/text/arXiv_2606.15419.txt`
- **链接** https://arxiv.org/abs/2606.15419
- **内容** Objective: To enhance the accuracy, interpretability, and robustness of large language models (LLMs) in medical question answering (MedQA).
- **tags** #benchmark #ensemble #headqa #medqa #multi-agent #preprint #pubmedqa #rag #small-model #usmle

### S33. Quality Outweighs Quantity: Advancing Medical Question Answering with RAG-MCP Muti-Agent LLM Framework and Curated Knowledge Databases ★★

- **ID** `R02860` · **年份** 2026 · **发表于** 2026 IEEE 16th Annual Computing and Communication Workshop and Conference (CCWC) · **DOI** 10.1109/ccwc67433.2026.11393764
- **文件** `documents/DOI_10_1109_ccwc67433_2026_11393764.pdf` · **文本** `extraction/text/DOI_10_1109_ccwc67433_2026_11393764.txt`
- **链接** https://doi.org/10.1109/ccwc67433.2026.11393764
- **内容** Medical multiple-choice question (MCQ) answering requires specialized domain knowledge, multi-step clinical reasoning, and ability to discriminate among closely related distractor options.
- **tags** #adaptive #benchmark #medmcqa #medqa #multi-agent #rag #safety #small-model #usmle #verify

### S34. MAPC: Multi-Agent Planning-Collaboration Framework for Medical Question Answering ★★

- **ID** `R02996` · **年份** 2026 · **发表于** Proceedings of the 2026 14th International Conference on Software and Information Engineering · **DOI** 10.1145/3789595.3789618
- **文件** `documents/DOI_10_1145_3789595_3789618.pdf` · **文本** `extraction/text/DOI_10_1145_3789595_3789618.txt`
- **链接** https://doi.org/10.1145/3789595.3789618
- **内容** Medical question answering systems are increasingly used in health- care and clinical decision support, yet many existing approaches struggle with complex, multi-step medical reasoning.
- **tags** #medmcqa #medqa #multi-agent #pubmedqa #role-play #safety

### S35. When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs ★★

- **ID** `R03082` · **年份** 2026 · **发表于** NR · **arXiv** 2608.04893
- **文件** `documents/arXiv_2608.04893.pdf` · **文本** `extraction/text/arXiv_2608.04893.txt`
- **链接** https://arxiv.org/abs/2608.04893
- **内容** Multi-agent LLM systems relay key-value caches instead of text and credit their gains to exchanged "latent thoughts". That credit is a claim about which example's cache is relayed, not merely that one is.
- **tags** #benchmark #cost #medqa #multi-agent #preprint #small-model

### S36. Examining the Vulnerability of Multi-Agent Medical Systems to Human Interventions for Clinical Reasoning ★★

- **ID** `R03216` · **年份** 2026 · **发表于** NR · **arXiv** 2609.02191
- **文件** `documents/arXiv_2609.02191.pdf` · **文本** `extraction/text/arXiv_2609.02191.txt`
- **链接** https://arxiv.org/abs/2609.02191
- **内容** Human interventions at fault points can alter the diagnostic accuracy of multi-agent medical systems. We defined fault points as moments in AI agent conversations, in which an agent's reasoning became most vulnerable to external influence.
- **tags** #diagnosis #medqa #multi-agent #preprint #safety

### S37. Collaborative Medical Intelligence: A State-Machine-Based Multi-Agent Architecture for Multimodal Diagnostic Reasoning ★★

- **ID** `R03242` · **年份** 2026 · **发表于** Mathematics · **DOI** 10.3390/math14142562
- **文件** `documents/DOI_10_3390_math14142562.pdf` · **文本** `extraction/text/DOI_10_3390_math14142562.txt`
- **链接** https://doi.org/10.3390/math14142562
- **内容** Medical artificial intelligence systems often rely on a single model, which may give inconsistent answers and does not reflect the team-based nature of clinical consultation.
- **tags** #benchmark #diagnosis #multi-agent

### S38. Adaptive Memory and Reflection Multi-Agent System for Medical Question Answering ★★

- **ID** `R03290` · **年份** 2026 · **发表于** NR · **arXiv** 2608.19029
- **文件** `documents/arXiv_2608.19029.pdf` · **文本** `extraction/text/arXiv_2608.19029.txt`
- **链接** https://arxiv.org/abs/2608.19029
- **内容** Accurate and responsible medical question answering (QA) is important in healthcare, where complex cases require factual knowledge and nuanced reasoning.
- **tags** #adaptive #benchmark #difficulty #medmcqa #medqa #multi-agent #preprint #rag

### S39. QAlign-RAG: Causal-Aware Pseudo-Question Generation and Debate-Driven Verification for Medical RAG ★★

- **ID** `R03904` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Knowledge Science, Engineering and Management · **DOI** 10.1007/978-981-92-2852-2_13
- **文件** `documents/DOI_10_1007_978_981_92_2852_2_13.pdf` · **文本** `extraction/text/DOI_10_1007_978_981_92_2852_2_13.txt`
- **链接** https://doi.org/10.1007/978-981-92-2852-2_13
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #debate #rag #verify

### S40. MDTace: Agentic Context Engineering for Multi-disciplinary Team Medical Consultation ★★

- **ID** `R04001` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Advanced Intelligent Computing Technology and Applications · **DOI** 10.1007/978-981-92-3403-5_6
- **文件** `documents/DOI_10_1007_978_981_92_3403_5_6.pdf` · **文本** `extraction/text/DOI_10_1007_978_981_92_3403_5_6.txt`
- **链接** https://doi.org/10.1007/978-981-92-3403-5_6
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #role-play

### S41. Research on Key Technologies for Multi-Agent Medical Interaction Based on Heterogeneous Models ★★

- **ID** `R04215` · **年份** 2026 · **发表于** Computer Engineering
- **文件** `documents/DOI_10_19678_j_issn_1000_3428_0260213.pdf` · **文本** `extraction/text/DOI_10_19678_j_issn_1000_3428_0260213.txt`
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S42. Cost-Pragmatic Quality Gating and Selection-Fusion Multi-Model Combiners for BioASQ Phases A+ and B ★★

- **ID** `R04690` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.13551
- **文件** `documents/arXiv_2607.13551.pdf` · **文本** `extraction/text/arXiv_2607.13551.txt`
- **链接** https://arxiv.org/abs/2607.13551
- **内容** We describe our BioASQ Task 14B 2026 system. The work centers on two design decisions: how aggressively to re-retrieve when first-stage retrieval is weak, and how to combine multiple language-model answers.
- **tags** #cost #ensemble #preprint #rag

### S43. CascadeDebate: Multi-Agent Deliberation for Cost-Aware LLM Cascades ★★

- **ID** `R04726` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2604.12262
- **文件** `documents/arXiv_2604.12262.pdf` · **文本** `extraction/text/arXiv_2604.12262.txt`
- **链接** https://arxiv.org/abs/2604.12262
- **内容** Cascaded LLM systems coordinate models of varying sizes with human experts to balance accuracy, cost, and abstention under uncertainty.
- **tags** #adaptive #benchmark #cost #debate #difficulty #ensemble #multi-agent

### S44. MedBench: Deliberative Evaluation of Medical Language Models ★★

- **ID** `R04865` · **年份** 2026 · **发表于** BioNLP@ACL · **DOI** 10.18653/v1/2026.bionlp-1.79
- **文件** `documents/ACL_2026.bionlp-1.79.pdf` · **文本** `extraction/text/ACL_2026.bionlp-1.79.txt`
- **链接** https://doi.org/10.18653/v1/2026.bionlp-1.79
- **内容** ,
- **tags** #benchmark

### S45. MDTeamGPT: Mitigating Context Collapse and Enabling Self-Evolution in Medical Multi-Agent Reasoning ★★

- **ID** `R04866` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.1427
- **文件** `documents/ACL_2026.findings-acl.1427.pdf` · **文本** `extraction/text/ACL_2026.findings-acl.1427.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.1427
- **内容** ,
- **tags** #multi-agent #role-play

### S46. A multi-agent approach to neurological clinical reasoning ★★

- **ID** `R00626` · **年份** 2025 · **发表于** PLOS digital health · **DOI** 10.1371/journal.pdig.0001106 · **PMID** 41343478 · **arXiv** 2508.14063
- **文件** `documents/arXiv_2508.14063.pdf` · **文本** `extraction/text/arXiv_2508.14063.txt`
- **链接** https://doi.org/10.1371/journal.pdig.0001106
- **内容** Large language models (LLMs) have demonstrated impressive capabilities in medical domains, yet their ability to handle the specialized reasoning patterns required in clinical neurology warrants systematic evaluation.
- **tags** #benchmark #difficulty #medqa #multi-agent #rag

### S47. Refining LLMs outputs with iterative consensus ensemble (ICE) ★★

- **ID** `R00794` · **年份** 2025 · **发表于** Computers in biology and medicine · **DOI** 10.1016/j.compbiomed.2025.110731 · **PMID** 40669284
- **文件** `documents/DOI_10_1016_j_compbiomed_2025_110731.pdf` · **文本** `extraction/text/DOI_10_1016_j_compbiomed_2025_110731.txt`
- **链接** https://doi.org/10.1016/j.compbiomed.2025.110731
- **内容** Large language models (LLMs) show promising accuracy on challenging tasks, including medical question answering. Yet, direct gains from model upgrades can plateau, and reliability issues persist.
- **tags** #benchmark #cost #ensemble #rag #role-play #verify

### S48. Evaluating Large Language Model Diagnostic Performance on JAMA Clinical Challenges via a Multi-Agent Conversational Framework ★★

- **ID** `R01138` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.08.20.25334087
- **文件** `documents/DOI_10_1101_2025_08_20_25334087.pdf` · **文本** `extraction/text/DOI_10_1101_2025_08_20_25334087.txt`
- **链接** https://doi.org/10.1101/2025.08.20.25334087
- **内容** Background & Objective Standard clinical LLM benchmarks use multiple-choice vignettes that present all information up front, unlike real encounters where clinicians iteratively elicit histories and objective data.
- **tags** #benchmark #cost #diagnosis #multi-agent #preprint

### S49. BioLab: End-to-End Autonomous Life Sciences Research with Multi-Agents System Integrating Biological Foundation Models ★★

- **ID** `R01165` · **年份** 2025 · **发表于** bioRxiv · **DOI** 10.1101/2025.09.03.674085
- **文件** `documents/DOI_10_1101_2025_09_03_674085.pdf` · **文本** `extraction/text/DOI_10_1101_2025_09_03_674085.txt`
- **链接** https://doi.org/10.1101/2025.09.03.674085
- **内容** ABSTRACT Scientific discovery in the life sciences remains hindered by fragmented workflows, narrow-scope computational models, and inefficient links between in silico prediction and wet-lab validation.
- **tags** #adaptive #benchmark #cost #medqa #mmlu #multi-agent #preprint #pubmedqa #rag #tools #verify

### S50. Confident-Knowledge Diversity Drives Human-Human and Human-AI Free Discussion Synergy and Reveals Pure-AI Discussion Shortfalls ★★

- **ID** `R01466` · **年份** 2025 · **发表于** NR · **arXiv** 2507.22889
- **文件** `documents/arXiv_2507.22889.pdf` · **文本** `extraction/text/arXiv_2507.22889.txt`
- **链接** https://arxiv.org/abs/2507.22889
- **内容** Conversations transform individual knowledge into collective insight, enabling collaborators to solve problems more accurately than they could alone.
- **tags** #multi-agent #preprint

### S51. An Adaptive Multi-Agent LLM-Based Clinical Decision Support System Integrating Biomedical RAG and Web Intelligence ★★

- **ID** `R01557` · **年份** 2025 · **发表于** IEEE Access · **DOI** 10.1109/access.2025.3613340
- **文件** `documents/DOI_10_1109_access_2025_3613340.pdf` · **文本** `extraction/text/DOI_10_1109_access_2025_3613340.txt`
- **链接** https://doi.org/10.1109/access.2025.3613340
- **内容** Increasing data complexity in clinical decision-making processes hinders physicians’ ability to make rapid and accurate decisions.
- **tags** #adaptive #difficulty #medbullets #medqa #multi-agent #pubmedqa #rag

### S52. MedCoAct: Confidence-Aware Multi-Agent Collaboration for Complete Clinical Decision ★★

- **ID** `R01651` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm66473.2025.11356820 · **arXiv** 2510.10461
- **文件** `documents/arXiv_2510.10461.pdf` · **文本** `extraction/text/arXiv_2510.10461.txt`
- **链接** https://doi.org/10.1109/bibm66473.2025.11356820
- **内容** Autonomous agents utilizing Large Language Models (LLMs) have demonstrated remarkable capabilities in isolated medical tasks like diagnosis and image analysis, but struggle with integrated clinical workflows that connect diagnostic reasoning and medication decisions.
- **tags** #benchmark #diagnosis #multi-agent

### S53. Silence is Not Consensus: Disrupting Agreement Bias in Multi-Agent LLMs via Catfish Agent for Clinical Decision Making ★★

- **ID** `R01659` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.21503
- **文件** `documents/arXiv_2505.21503.pdf` · **文本** `extraction/text/arXiv_2505.21503.txt`
- **链接** https://arxiv.org/abs/2505.21503
- **内容** Large language models (LLMs) have demonstrated strong potential in clinical question answering, with recent multi-agent frameworks further improving diagnostic accuracy via collaborative reasoning.
- **tags** #benchmark #diagnosis #difficulty #multi-agent #preprint #rag #safety #verify

### S54. Talk Before You Retrieve: Agent-Led Discussions for Better RAG in Medical QA ★★

- **ID** `R01737` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2504.21252
- **文件** `documents/arXiv_2504.21252.pdf` · **文本** `extraction/text/arXiv_2504.21252.txt`
- **链接** https://arxiv.org/abs/2504.21252
- **内容** Medical question answering (QA) is a reasoning-intensive task that remains challenging for large language models (LLMs) due to hallucinations and outdated domain knowledge.
- **tags** #benchmark #medqa #preprint #pubmedqa #rag #safety

### S55. OctoTools: An Agentic Framework with Extensible Tools for Complex Reasoning ★★

- **ID** `R01837` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2502.11271
- **文件** `documents/arXiv_2502.11271.pdf` · **文本** `extraction/text/arXiv_2502.11271.txt`
- **链接** https://arxiv.org/abs/2502.11271
- **内容** Solving complex reasoning tasks may involve visual understanding, domain knowledge retrieval, numerical calculation, and multi-step reasoning.
- **tags** #medqa #mmlu #multi-agent #preprint #rag #tools

### S56. MedLA: A Logic-Driven Multi-Agent Framework for Complex Medical Reasoning with Large Language Models ★★

- **ID** `R02016` · **年份** 2025 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i2.37052 · **arXiv** 2509.23725
- **文件** `documents/arXiv_2509.23725.pdf` · **文本** `extraction/text/arXiv_2509.23725.txt`
- **链接** https://doi.org/10.1609/aaai.v40i2.37052
- **内容** Answering complex medical questions requires not only domain expertise and patient-specific information, but also structured and multi-perspective reasoning.
- **tags** #benchmark #multi-agent #verify

### S57. Expertise-aware Multi-LLM Recruitment and Collaboration for Medical Decision-Making ★★

- **ID** `R02095` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.13754
- **文件** `documents/arXiv_2508.13754.pdf` · **文本** `extraction/text/arXiv_2508.13754.txt`
- **链接** https://arxiv.org/abs/2508.13754
- **内容** Medical Decision-Making (MDM) is a complex process requiring substantial domain-specific expertise to effectively synthesize heterogeneous and complicated clinical information.
- **tags** #adaptive #benchmark #debate #diagnosis #difficulty #mmlu #multi-agent #preprint #rag

### S58. S-DAG: A Subject-Based Directed Acyclic Graph for Multi-Agent Heterogeneous Reasoning ★★

- **ID** `R02123` · **年份** 2025 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i35.40180 · **arXiv** 2511.06727
- **文件** `documents/arXiv_2511.06727.pdf` · **文本** `extraction/text/arXiv_2511.06727.txt`
- **链接** https://doi.org/10.1609/aaai.v40i35.40180
- **内容** Large Language Models (LLMs) have achieved impressive performance in complex reasoning problems. Their effectiveness highly depends on the specific nature of the task, especially the required domain knowledge.
- **tags** #benchmark #cost #medmcqa #mmlu #multi-agent

### S59. Diverse LLMs or Diverse Question Interpretations? That is the Ensembling Question ★★

- **ID** `R02139` · **年份** 2025 · **发表于** International Conference on Language Resources and Evaluation · **DOI** 10.63317/43t2yvgid7tw · **arXiv** 2507.21168
- **文件** `documents/arXiv_2507.21168.pdf` · **文本** `extraction/text/arXiv_2507.21168.txt`
- **链接** https://doi.org/10.63317/43t2yvgid7tw
- **内容** Effectively leveraging diversity has been shown to improve performance for various machine learning models, including large language models (LLMs). However, determining the most effective way of using diversity remains a challenge.
- **tags** #ensemble #medqa #pubmedqa #rag

### S60. LLMForum-RAG: A Multilingual, Multi-domain Framework for Factual Reasoning via Weighted Retrieval and LLM Collaboration ★★

- **ID** `R02265` · **年份** 2025 · **发表于** IJCNLP-AACL · **DOI** 10.18653/v1/2025.findings-ijcnlp.88
- **文件** `documents/ACL_2025.findings-ijcnlp.88.pdf` · **文本** `extraction/text/ACL_2025.findings-ijcnlp.88.txt`
- **链接** https://doi.org/10.18653/v1/2025.findings-ijcnlp.88
- **内容** LLMs have emerged as a transformative technology, enabling a wide range of tasks such as text generation, summarization, question answering, and more. The use of RAG with LLM is on the rise to provide deeper knowledge bases of various domains.
- **tags** #benchmark #rag #verify

### S61. Multi-Planners in Plan-and-Solve Prompting for Medical Reasoning ★★

- **ID** `R02315` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Big Data (BigData) · **DOI** 10.1109/bigdata66926.2025.11402280
- **文件** `documents/DOI_10_1109_bigdata66926_2025_11402280.pdf` · **文本** `extraction/text/DOI_10_1109_bigdata66926_2025_11402280.txt`
- **链接** https://doi.org/10.1109/bigdata66926.2025.11402280
- **内容** Recent advancements in large language models (LLMs) have significantly improved their application across various domains; however, their performance in complex med-ical reasoning tasks remains limited.
- **tags** #medqa #safety #verify

### S62. LLM Ensemble for RAG: Role of Context Length in Zero-Shot Question Answering for BioASQ Challenge ★★

- **ID** `R02421` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum · **arXiv** 2509.08596
- **文件** `documents/arXiv_2509.08596.pdf` · **文本** `extraction/text/arXiv_2509.08596.txt`
- **链接** https://arxiv.org/abs/2509.08596
- **内容** Biomedical question answering (QA) poses significant challenges due to the need for precise interpretation of specialized knowledge drawn from a vast, complex, and rapidly evolving corpus.
- **tags** #benchmark #cost #ensemble #rag #safety #verify

### S63. MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks ★★

- **ID** `R02423` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2505.12371
- **文件** `documents/arXiv_2505.12371.pdf` · **文本** `extraction/text/arXiv_2505.12371.txt`
- **链接** https://arxiv.org/abs/2505.12371
- **内容** The rapid advancement of Large Language Models (LLMs) has stimulated interest in multi-agent collaboration for addressing complex medical tasks. However, the practical advantages of multi-agent collaboration approaches remain insufficiently understood.
- **tags** #benchmark #difficulty #multi-agent #verify

### S64. MedicalAgentsBench for Complex Medical Reasoning: Comparing Internalized Reasoning Models versus Externalized Agent-based Frameworks ★★

- **ID** `R02457` · **年份** 2025 · **发表于** arXiv.org · **DOI** 10.1016/j.patter.2026.101610 · **PMID** 42746258 · **arXiv** 2503.07459
- **文件** `documents/arXiv_2503.07459.pdf` · **文本** `extraction/text/arXiv_2503.07459.txt`
- **链接** https://doi.org/10.1016/j.patter.2026.101610
- **内容** Complex medical reasoning requires integrating heterogeneous clinical evidence across multiple inference steps.
- **tags** #benchmark #cost #difficulty #preprint

### S65. CURE: Confidence-driven Unified Reasoning Ensemble Framework for Medical Question Answering ★★

- **ID** `R02488` · **年份** 2025 · **发表于** Big Data and Cognitive Computing · **arXiv** 2510.14353
- **文件** `documents/arXiv_2510.14353.pdf` · **文本** `extraction/text/arXiv_2510.14353.txt`
- **链接** https://arxiv.org/abs/2510.14353
- **内容** High-performing medical Large Language Models (LLMs) typically require extensive fine-tuning with substantial computational resources, limiting accessibility for resource-constrained healthcare institutions.
- **tags** #adaptive #benchmark #cost #ensemble #medmcqa #medqa #pubmedqa #rag

### S66. MedRAG-Agent: Medical Query Resolution By Employing A Multi-Agent, Knowledge Graph-Enhanced RAG-Based AI Framework ★★

- **ID** `R02571` · **年份** 2025 · **发表于** 2025 IEEE 6th Global Conference for Advancement in Technology (GCAT) · **DOI** 10.1109/gcat66372.2025.11368379
- **文件** `documents/DOI_10_1109_gcat66372_2025_11368379.pdf` · **文本** `extraction/text/DOI_10_1109_gcat66372_2025_11368379.txt`
- **链接** https://doi.org/10.1109/gcat66372.2025.11368379
- **内容** The usage of LLMs (Large Language Models) in healthcare is limited by their dependence on static, outdated knowledge, and their tendency for incorrect information (also known as "hallucinations").
- **tags** #benchmark #difficulty #medqa #multi-agent #rag #safety #verify

### S67. Collaboration among Multiple Large Language Models for Medical Question Answering ★★

- **ID** `R02585` · **年份** 2025 · **发表于** 2025 IEEE 13th International Conference on Healthcare Informatics (ICHI) · **DOI** 10.1109/ichi64645.2025.00052 · **arXiv** 2505.16648
- **文件** `documents/arXiv_2505.16648.pdf` · **文本** `extraction/text/arXiv_2505.16648.txt`
- **链接** https://doi.org/10.1109/ichi64645.2025.00052
- **内容** Empowered by vast internal knowledge reservoir, the new generation of large language models (LLMs) demonstrate untapped potential to tackle medical tasks.
- **tags** #multi-agent

### S68. Multi-Agent Medical Decision Consensus Matrix System: An Intelligent Collaborative Framework for Oncology MDT Consultations ★★

- **ID** `R02666` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.14321
- **文件** `documents/arXiv_2512.14321.pdf` · **文本** `extraction/text/arXiv_2512.14321.txt`
- **链接** https://arxiv.org/abs/2512.14321
- **内容** Multidisciplinary team (MDT) consultations are the gold standard for cancer care decision-making, yet current practice lacks structured mechanisms for quantifying consensus and ensuring decision traceability.
- **tags** #benchmark #cost #medbullets #medqa #multi-agent #preprint #pubmedqa #rag #role-play

### S69. Second Opinion Matters: Towards Adaptive Clinical AI via the Consensus of Expert Model Ensemble ★★

- **ID** `R02681` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.23075
- **文件** `documents/arXiv_2505.23075.pdf` · **文本** `extraction/text/arXiv_2505.23075.txt`
- **链接** https://arxiv.org/abs/2505.23075
- **内容** Despite the growing clinical adoption of large language models (LLMs), current approaches heavily rely on single model architectures.
- **tags** #adaptive #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #medxpertqa #preprint #role-play #safety

### S70. A Self-Evolving Framework for Multi-Agent Medical Consultation Based on Large Language Models ★★

- **ID** `R02761` · **年份** 2025 · **发表于** ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · **DOI** 10.1109/icassp49660.2025.10889517
- **文件** `documents/DOI_10_1109_icassp49660_2025_10889517.pdf` · **文本** `extraction/text/DOI_10_1109_icassp49660_2025_10889517.txt`
- **链接** https://doi.org/10.1109/icassp49660.2025.10889517
- **内容** We propose a multi-agent approach (SeM-Agents) based on large language models for medical consultations. This framework incorporates various doctor roles and auxiliary roles, with agents communicating through natural language.
- **tags** #medqa #multi-agent #pubmedqa #safety

### S71. Comparison of Domain-Specific and Ensemble Large Language Models in Surgical Education: A Preliminary Performance Evaluation ★★

- **ID** `R02850` · **年份** 2025 · **发表于** Advances in Neurology and Neuroscience · **DOI** 10.33140/an.08.02.03
- **文件** `documents/DOI_10_33140_an_08_02_03.pdf` · **文本** `extraction/text/DOI_10_33140_an_08_02_03.txt`
- **链接** https://doi.org/10.33140/an.08.02.03
- **内容** Standard Large Language Models (sLLMs) are known for their high accuracy in answering multiple-choice questions from the Self-Assessment Neurosurgery Exam (SANS).
- **tags** #benchmark #ensemble #rag #safety

### S72. Benchmarking the Medical Understanding and Reasoning of Large Language Models in Arabic Healthcare Tasks ★★

- **ID** `R02866` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.15797
- **文件** `documents/arXiv_2508.15797.pdf` · **文本** `extraction/text/arXiv_2508.15797.txt`
- **链接** https://arxiv.org/abs/2508.15797
- **内容** Recent progress in large language models (LLMs) has showcased impressive proficiency in numerous Arabic natural language processing (NLP) applications. Nevertheless, their effectiveness in Arabic medical NLP domains has received limited investigation.
- **tags** #benchmark #ensemble #preprint #rag

### S73. Skill-Based Mixture-of-Experts: Adaptive Routing for Heterogeneous Reasoning via Inferred Skills ★★

- **ID** `R02903` · **年份** 2025 · **发表于** NR · **arXiv** 2503.05641
- **文件** `documents/arXiv_2503.05641.pdf` · **文本** `extraction/text/arXiv_2503.05641.txt`
- **链接** https://arxiv.org/abs/2503.05641
- **内容** Combining existing pre-trained LLMs is a promising approach for diverse reasoning tasks. However, task-level expert selection is often too coarse-grained, since different instances may require different expertise.
- **tags** #adaptive #benchmark #ensemble #medmcqa #mmlu #multi-agent #preprint #rag

### S74. MDTeamGPT: A Self-Evolving LLM-based Multi-Agent Framework for Multi-Disciplinary Team Medical Consultation ★★

- **ID** `R02924` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2503.13856
- **文件** `documents/arXiv_2503.13856.pdf` · **文本** `extraction/text/arXiv_2503.13856.txt`
- **链接** https://arxiv.org/abs/2503.13856
- **内容** Large Language Models (LLMs) have made significant progress in various fields. However, challenges remain in Multi-Disciplinary Team (MDT) medical consultations.
- **tags** #cost #diagnosis #ensemble #medqa #multi-agent #preprint #pubmedqa #role-play

### S75. Modeling Cognitive and Implicit Biases in Multi-Agent Medical Systems for Clinical Diagnoses ★★

- **ID** `R02977` · **年份** 2025 · **发表于** 2025 IEEE/CVF International Conference on Computer Vision Workshops (ICCVW) · **DOI** 10.1109/iccvw69036.2025.00793
- **文件** `documents/DOI_10_1109_iccvw69036_2025_00793.pdf` · **文本** `extraction/text/DOI_10_1109_iccvw69036_2025_00793.txt`
- **链接** https://doi.org/10.1109/iccvw69036.2025.00793
- **内容** Biases in large language models threaten diagnostic equity and patient safety, and their downstream effects on multi-agent medical systems have only recently been explored.
- **tags** #diagnosis #medqa #multi-agent #safety

### S76. TRUSS-Med: Medical Question Answering via Transformers, Retrieval, and Unified State Space Models ★★

- **ID** `R02994` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm66473.2025.11356863
- **文件** `documents/DOI_10_1109_bibm66473_2025_11356863.pdf` · **文本** `extraction/text/DOI_10_1109_bibm66473_2025_11356863.txt`
- **链接** https://doi.org/10.1109/bibm66473.2025.11356863
- **内容** The advent of Large Language Models (LLMs) and other advances in Artificial Intelligence (AI) has revolutionized natural language processing across a wide range of domains.
- **tags** #medmcqa #medqa #rag #usmle

### S77. Facilitating Shared Introspection in Hierarchical Multi-Agent Systems Using the Model Context Protocol ★★

- **ID** `R03441` · **年份** 2025 · **发表于** 2025 5th International Conference on Robotics, Automation, and Artificial Intelligence (RAAI) · **DOI** 10.1109/raai67517.2025.11423310
- **文件** `documents/DOI_10_1109_raai67517_2025_11423310.pdf` · **文本** `extraction/text/DOI_10_1109_raai67517_2025_11423310.txt`
- **链接** https://doi.org/10.1109/raai67517.2025.11423310
- **内容** In high-stakes clinical environments, physicians must make rapid and complex decisions under conditions of uncertainty, fragmented data, and cognitive overload.
- **tags** #benchmark #cost #diagnosis #multi-agent #rag #role-play #usmle

### S78. MedConMA: A Confidence-Driven Multi-agent Framework for Medical Q&amp;A ★★

- **ID** `R03820` · **年份** 2025 · **发表于** Lecture Notes in Computer Science Advances in Knowledge Discovery and Data Mining · **DOI** 10.1007/978-981-96-8180-8_33
- **文件** `documents/DOI_10_1007_978_981_96_8180_8_33.pdf` · **文本** `extraction/text/DOI_10_1007_978_981_96_8180_8_33.txt`
- **链接** https://doi.org/10.1007/978-981-96-8180-8_33
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S79. Queryome: Orchestrating Retrieval, Reasoning, and Synthesis across Biomedical Literature ★★

- **ID** `R04765` · **年份** 2025 · **发表于** bioRxiv · **DOI** 10.64898/2025.12.22.696019 · **PMID** 41497659
- **文件** `documents/DOI_10_64898_2025_12_22_696019.pdf` · **文本** `extraction/text/DOI_10_64898_2025_12_22_696019.txt`
- **链接** https://doi.org/10.64898/2025.12.22.696019
- **内容** The rapid expansion of biomedical literature has made comprehensive manual synthesis increasingly difficult to perform effectively, creating a pressing need for AI systems capable of reasoning across verified evidence rather than merely retrieving it.
- **tags** #adaptive #benchmark #difficulty #preprint #rag #verify

### S80. Reasoning with large language models for medical question answering ★★

- **ID** `R01015` · **年份** 2024 · **发表于** Journal of the American Medical Informatics Association : JAMIA · **DOI** 10.1093/jamia/ocae131 · **PMID** 38960731
- **文件** `documents/DOI_10_1093_jamia_ocae131.pdf` · **文本** `extraction/text/DOI_10_1093_jamia_ocae131.txt`
- **链接** https://doi.org/10.1093/jamia/ocae131
- **内容** Objectives To investigate approaches of reasoning with large language models (LLMs) and to propose a new prompting approach, ensemble reasoning, to improve medical question answering performance with refined reasoning and reduced inconsistency.
- **tags** #benchmark #ensemble #usmle #verify

### S81. OpenMedLM: Prompt engineering can out-perform fine-tuning in medical question-answering with open-source large language models ★★

- **ID** `R01020` · **年份** 2024 · **发表于** Scientific Reports · **DOI** 10.1038/s41598-024-64827-6 · **PMID** 38898116 · **arXiv** 2402.19371
- **文件** `documents/arXiv_2402.19371.pdf` · **文本** `extraction/text/arXiv_2402.19371.txt`
- **链接** https://doi.org/10.1038/s41598-024-64827-6
- **内容** LLMs have become increasingly capable at accomplishing a range of specialized-tasks and can be utilized to expand equitable access to medical knowledge.
- **tags** #benchmark #cost #ensemble #medmcqa #medqa #mmlu #pubmedqa #rag #small-model

### S82. Agent Hospital: A Simulacrum of Hospital with Evolvable Medical Agents ★★

- **ID** `R01439` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2405.02957
- **文件** `documents/arXiv_2405.02957.pdf` · **文本** `extraction/text/arXiv_2405.02957.txt`
- **链接** https://arxiv.org/abs/2405.02957
- **内容** The recent rapid development of large language models (LLMs) has sparked a new wave of technological revolution in medical artificial intelligence (AI).
- **tags** #benchmark #medqa #preprint #tools #usmle

### S83. A Novel RAG Framework with Knowledge-Enhancement for Biomedical Question Answering ★★

- **ID** `R01454` · **年份** 2024 · **发表于** 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm62325.2024.10822837
- **文件** `documents/DOI_10_1109_bibm62325_2024_10822837.pdf` · **文本** `extraction/text/DOI_10_1109_bibm62325_2024_10822837.txt`
- **链接** https://doi.org/10.1109/bibm62325.2024.10822837
- **内容** The biomedical question-answering system usually provide accurate and real-time responses, which is crucial for clinical decision-making and scientific research.
- **tags** #medqa #rag #verify

### S84. LLM-MedQA: Enhancing Medical Question Answering through Case Studies in Large Language Models ★★

- **ID** `R01934` · **年份** 2024 · **发表于** 2025 International Joint Conference on Neural Networks (IJCNN) · **DOI** 10.1109/ijcnn64981.2025.11228647 · **arXiv** 2501.05464
- **文件** `documents/arXiv_2501.05464.pdf` · **文本** `extraction/text/arXiv_2501.05464.txt`
- **链接** https://doi.org/10.1109/ijcnn64981.2025.11228647
- **内容** Accurate and efficient question-answering systems are essential for delivering high-quality patient care in the medical field.
- **tags** #benchmark #cost #medqa #multi-agent #rag #verify

### S85. MDAgents: An Adaptive Collaboration of LLMs for Medical Decision-Making ★★

- **ID** `R02182` · **年份** 2024 · **发表于** Neural Information Processing Systems · **DOI** 10.52202/079017-2522 · **arXiv** 2404.15155
- **文件** `documents/arXiv_2404.15155.pdf` · **文本** `extraction/text/arXiv_2404.15155.txt`
- **链接** https://doi.org/10.52202/079017-2522
- **内容** Foundation models are becoming valuable tools in medicine. Yet despite their promise, the best way to leverage Large Language Models (LLMs) in complex medical tasks remains an open question.
- **tags** #adaptive #benchmark #cost #diagnosis #difficulty #multi-agent #rag #tools

### S86. VITRUVIUS: A conversational agent for real-time, evidence-based medical question-answering ★★

- **ID** `R02831` · **年份** 2024 · **发表于** medRxiv · **DOI** 10.1101/2024.10.03.24314861
- **文件** `documents/DOI_10_1101_2024_10_03_24314861.pdf` · **文本** `extraction/text/DOI_10_1101_2024_10_03_24314861.txt`
- **链接** https://doi.org/10.1101/2024.10.03.24314861
- **内容** Background: The application of Large Language Models (LLMs) to create conversational agents (CAs) that can aid health professionals in their daily practice is increasingly popular, mainly due to their ability to understand and communicate in natural language.
- **tags** #benchmark #medqa #preprint #rag #usmle #verify

### S87. GPT-4 can pass the Korean National Licensing Examination for Korean Medicine Doctors ★★

- **ID** `R01081` · **年份** 2023 · **发表于** PLOS digital health · **DOI** 10.1371/journal.pdig.0000416 · **PMID** 38100393 · **arXiv** 2303.17807
- **文件** `documents/arXiv_2303.17807.pdf` · **文本** `extraction/text/arXiv_2303.17807.txt`
- **链接** https://doi.org/10.1371/journal.pdig.0000416
- **内容** Traditional Korean medicine (TKM) emphasizes individualized diagnosis and treatment. This uniqueness makes AI modeling difficult due to limited data and implicit processes.
- **tags** #benchmark #diagnosis #difficulty #rag #safety

### S88. MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning ★★

- **ID** `R01838` · **年份** 2023 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2311.10537
- **文件** `documents/arXiv_2311.10537.pdf` · **文本** `extraction/text/arXiv_2311.10537.txt`
- **链接** https://arxiv.org/abs/2311.10537
- **内容** Large language models (LLMs), despite their remarkable progress across various general domains, encounter significant barriers in medicine and healthcare.
- **tags** #medmcqa #medqa #mmlu #pubmedqa #rag #role-play #verify

### S89. DERA: Enhancing Large Language Model Completions with Dialog-Enabled Resolving Agents ★★

- **ID** `R02567` · **年份** 2023 · **发表于** Clinical Natural Language Processing Workshop · **arXiv** 2303.17071
- **文件** `documents/arXiv_2303.17071.pdf` · **文本** `extraction/text/arXiv_2303.17071.txt`
- **链接** https://arxiv.org/abs/2303.17071
- **内容** Large language models (LLMs) have emerged as valuable tools for many natural language understanding tasks.
- **tags** #benchmark #medqa #safety #tools #usmle #verify

### S90. Towards Expert-Level Medical Question Answering with Large Language Models ★★

- **ID** `R03049` · **年份** 2023 · **发表于** arXiv.org · **arXiv** 2305.09617
- **文件** `documents/arXiv_2305.09617.pdf` · **文本** `extraction/text/arXiv_2305.09617.txt`
- **链接** https://arxiv.org/abs/2305.09617
- **内容** Recent artificial intelligence (AI) systems have reached milestones in "grand challenges" ranging from Go to protein-folding.
- **tags** #benchmark #debate #ensemble #medmcqa #medqa #mmlu #preprint #pubmedqa #rag #usmle #verify

### S91. Can large language models reason about medical questions? ★★

- **ID** `R01050` · **年份** 2022 · **发表于** Patterns (New York, N.Y.) · **DOI** 10.1016/j.patter.2024.100943 · **PMID** 38487804 · **arXiv** 2207.08143
- **文件** `documents/arXiv_2207.08143.pdf` · **文本** `extraction/text/arXiv_2207.08143.txt`
- **链接** https://doi.org/10.1016/j.patter.2024.100943
- **内容** Summary Although large language models often produce impressive outputs, it remains unclear how they perform in real-world scenarios requiring strong reasoning skills and expert domain knowledge.
- **tags** #benchmark #difficulty #ensemble #medmcqa #medqa #pubmedqa #rag #usmle

### S92. ECGQuest: Benchmarking and Fine-Tuning Language Models for Electrocardiography ★

- **ID** `R01620` · **年份** 2026 · **发表于** NR · **arXiv** 2608.30893
- **文件** `documents/arXiv_2608.30893.pdf` · **文本** `extraction/text/arXiv_2608.30893.txt`
- **链接** https://arxiv.org/abs/2608.30893
- **内容** Electrocardiogram (ECG) interpretation requires knowledge of cardiology, electrophysiology, clinical diagnosis, ECG waveforms, signal acquisition, and instrumentation.
- **tags** #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #preprint #safety

### S93. LAMP-MedQA: A Lightweight Multi-Agent System for Patient-Oriented Medical Question Answering ★

- **ID** `R03357` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.acl-srw.60
- **文件** `documents/ACL_2026.acl-srw.60.pdf` · **文本** `extraction/text/ACL_2026.acl-srw.60.txt`
- **链接** https://doi.org/10.18653/v1/2026.acl-srw.60
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #medqa #multi-agent

### S94. Are Smaller Open-Weight LLMs Closing the Gap to Proprietary Models for Biomedical Question Answering? ★

- **ID** `R01665` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum · **arXiv** 2509.18843
- **文件** `documents/arXiv_2509.18843.pdf` · **文本** `extraction/text/arXiv_2509.18843.txt`
- **链接** https://arxiv.org/abs/2509.18843
- **内容** Open-weight versions of large language models (LLMs) are rapidly advancing, with state-of-the-art models like DeepSeek-V3 now performing comparably to proprietary LLMs.
- **tags** #ensemble #rag #small-model

### S95. SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning ★

- **ID** `R02207` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2502.04780
- **文件** `documents/arXiv_2502.04780.pdf` · **文本** `extraction/text/arXiv_2502.04780.txt`
- **链接** https://arxiv.org/abs/2502.04780
- **内容** Multi-agent AI systems powered by large language models (LLMs) are increasingly applied to solve complex tasks. However, these systems often rely on fragile, manually designed prompts and heuristics, making optimization difficult.
- **tags** #difficulty #multi-agent #rag #verify

### S96. Diagnose, Localize, Align: A Full-Stack Framework for Reliable LLM Multi-Agent Systems under Instruction Conflicts ★

- **ID** `R03161` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.23188
- **文件** `documents/arXiv_2509.23188.pdf` · **文本** `extraction/text/arXiv_2509.23188.txt`
- **链接** https://arxiv.org/abs/2509.23188
- **内容** Large Language Model (LLM)-powered multi-agent systems (MAS) have rapidly advanced collaborative reasoning, tool use, and role-specialized coordination in complex tasks.
- **tags** #benchmark #cost #diagnosis #medqa #multi-agent #preprint #tools #verify

### S97. Bias Evaluation and Mitigation in Retrieval-Augmented Medical Question-Answering Systems ★

- **ID** `R00491` · **年份** 2024 · **发表于** AMIA ... Annual Symposium proceedings. AMIA Symposium · **PMID** 41726427 · **arXiv** 2503.15454
- **文件** `documents/arXiv_2503.15454.pdf` · **文本** `extraction/text/arXiv_2503.15454.txt`
- **链接** https://pubmed.ncbi.nlm.nih.gov/41726427/
- **内容** Medical Question-Answering (QA) systems based on Retrieval-Augmented Generation (RAG) are promising for clinical decision support due to their capability to integrate external knowledge, thus reducing inaccuracies inherent in standalone large language models (LLMs).
- **tags** #benchmark #debate #ensemble #medmcqa #medqa #mmlu #rag #safety #verify

### S98. Eir: Thai Medical Large Language Models ★

- **ID** `R01700` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2409.08523
- **文件** `documents/arXiv_2409.08523.pdf` · **文本** `extraction/text/arXiv_2409.08523.txt`
- **链接** https://arxiv.org/abs/2409.08523
- **内容** We present Eir-8B, a large language model with 8 billion parameters, specifically designed to enhance the accuracy of handling medical tasks in the Thai language.
- **tags** #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #mmlu #preprint #pubmedqa #safety #small-model

### S99. On-premise medical AI agents for reliable clinical decision-making

- **ID** `R00026` · **年份** 2026 · **发表于** Nature medicine · **DOI** 10.1038/s41591-026-04609-x · **PMID** 42744896
- **文件** `documents/DOI_10_1038_s41591_026_04609_x.pdf` · **文本** `extraction/text/DOI_10_1038_s41591_026_04609_x.txt`
- **链接** https://doi.org/10.1038/s41591-026-04609-x
- **内容** Autonomous clinical artificial intelligence (AI) agents powered by large language models (LLMs), meaning systems that can complete a diagnostic workflow without continuous human input, are increasingly capable of supporting complex reasoning and decision-making.
- **tags** #benchmark #diagnosis #safety

### S100. Orchestrator multi-agent clinical decision support system for secondary headache diagnosis in primary care

- **ID** `R00218` · **年份** 2026 · **发表于** Journal of the American Medical Informatics Association : JAMIA · **DOI** 10.1093/jamia/ocag111 · **PMID** 42364078 · **arXiv** 2512.04207
- **文件** `documents/arXiv_2512.04207.pdf` · **文本** `extraction/text/arXiv_2512.04207.txt`
- **链接** https://doi.org/10.1093/jamia/ocag111
- **内容** Objective Secondary headaches require urgent recognition due to potentially devastating consequences if untreated. Despite established clinical "red flag" criteria, identifying patients needing immediate evaluation remains challenging in primary care.
- **tags** #benchmark #cost #diagnosis #multi-agent #role-play #small-model

### S101. DynamiCare: A Dynamic Multi-Agent Framework for Interactive and Open-Ended Medical Decision-Making

- **ID** `R00241` · **年份** 2026 · **发表于** AMIA Joint Summits on Translational Science proceedings. AMIA Joint Summits on Translational Science · **PMID** 42317840 · **arXiv** 2507.02616
- **文件** `documents/arXiv_2507.02616.pdf` · **文本** `extraction/text/arXiv_2507.02616.txt`
- **链接** https://pubmed.ncbi.nlm.nih.gov/42317840/
- **内容** The rise of Large Language Models (LLMs) has enabled the development of specialized AI agents with domain-specific reasoning and interaction capabilities, particularly in healthcare.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #role-play

### S102. AutoMedic: An Automated Evaluation Framework for Clinical Conversational Agents with Medical Dataset Grounding

- **ID** `R00266` · **年份** 2026 · **发表于** IEEE journal of biomedical and health informatics · **DOI** 10.1109/jbhi.2026.3703097 · **PMID** 42284166 · **arXiv** 2512.10195
- **文件** `documents/arXiv_2512.10195.pdf` · **文本** `extraction/text/arXiv_2512.10195.txt`
- **链接** https://doi.org/10.1109/jbhi.2026.3703097
- **内容** Evaluating large language models (LLMs) has recently emerged as a critical issue for safe and trustworthy application of LLMs in the medical domain.
- **tags** #adaptive #benchmark #cost #difficulty #multi-agent #verify

### S103. WiseMind: a knowledge-guided multi-agent framework for accurate and empathetic psychiatric diagnosis

- **ID** `R00435` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-02559-9 · **PMID** 41882314 · **arXiv** 2502.20689
- **文件** `documents/arXiv_2502.20689.pdf` · **文本** `extraction/text/arXiv_2502.20689.txt`
- **链接** https://doi.org/10.1038/s41746-026-02559-9
- **内容** Large Language Models (LLMs) offer promising opportunities to support mental healthcare workflows, yet they often lack the structured clinical reasoning needed for reliable diagnosis and may struggle to provide the emotionally attuned communication essential for patient trust.
- **tags** #benchmark #diagnosis #multi-agent #rag #safety #verify

### S104. DeepER-Med: Advancing Deep Evidence-Based Research in Medicine Through Agentic AI

- **ID** `R01117` · **年份** 2026 · **发表于** arXiv.org · **PMID** 42389244 · **arXiv** 2604.15456
- **文件** `documents/arXiv_2604.15456.pdf` · **文本** `extraction/text/arXiv_2604.15456.txt`
- **链接** https://pubmed.ncbi.nlm.nih.gov/42389244/
- **内容** Trustworthiness and transparency are essential for the clinical adoption of artificial intelligence (AI) in healthcare and biomedical research.
- **tags** #benchmark #difficulty #medqa #preprint #rag #role-play #safety

### S105. Artificial intelligence-driven virtual tumor board enhances precision care in myelodysplastic syndromes

- **ID** `R01131` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.03.26.26349088
- **文件** `documents/DOI_10_64898_2026_03_26_26349088.pdf` · **文本** `extraction/text/DOI_10_64898_2026_03_26_26349088.txt`
- **链接** https://doi.org/10.64898/2026.03.26.26349088
- **内容** Background Large language models (LLMs) perform well on standardized medical exam questions, but their reliability for complex hematology decision making is uncertain.
- **tags** #benchmark #diagnosis #multi-agent #preprint #safety #tools

### S106. MedEvalarena: A Self-Generated, Peer-Judged Benchmark for Medical Reasoning

- **ID** `R01133` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.01.27.26344905
- **文件** `documents/DOI_10_64898_2026_01_27_26344905.pdf` · **文本** `extraction/text/DOI_10_64898_2026_01_27_26344905.txt`
- **链接** https://doi.org/10.64898/2026.01.27.26344905
- **内容** ABSTRACT Large Language Models (LLMs) demonstrate strong performance at medical specialty board multiple-choice question (MCQ) answering, however, underperform in more complex medical reasoning scenarios.
- **tags** #adaptive #benchmark #cost #ensemble #preprint

### S107. Multi-Agent Dynamic Refinement Outperforms Static RAG in Clinical Reasoning for Complex Nephrology Cases

- **ID** `R01143` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.07.15.26358121
- **文件** `documents/DOI_10_64898_2026_07_15_26358121.pdf` · **文本** `extraction/text/DOI_10_64898_2026_07_15_26358121.txt`
- **链接** https://doi.org/10.64898/2026.07.15.26358121
- **内容** Background Large language models (LLMs) struggle with dynamic, longitudinal clinical reasoning.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #preprint #rag #verify

### S108. Neurosymbolic Multi-Agent Artificial Intelligence versus General-Purpose Large Language Models for Clinical Decision Support in Ileus and Volvulus

- **ID** `R01146` · **年份** 2026 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-9045948/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_9045948_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_9045948_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-9045948/v1
- **内容** Abstract Background General-purpose large language models (LLMs) demonstrate variable diagnostic accuracy and residual hallucination when applied to complex surgical emergencies.
- **tags** #benchmark #diagnosis #multi-agent #preprint #safety #verify

### S109. Role Prompting Modulates Linguistic Style but Not Clinical Decision Structure in GPT-5-Based Gastrointestinal Tumour Board Simulation

- **ID** `R01147` · **年份** 2026 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-9677247/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_9677247_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_9677247_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-9677247/v1
- **内容** Abstract Multidisciplinary tumour boards (MDTs) are the standard for gastrointestinal oncological decision-making but remain resource-intensive.
- **tags** #ensemble #multi-agent #preprint #role-play

### S110. Med-ICE: Enhancing Factual Accuracy in Medical AI through Autonomous Multi-Agent Consensus

- **ID** `R01156` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.04.02.26350080
- **文件** `documents/DOI_10_64898_2026_04_02_26350080.pdf` · **文本** `extraction/text/DOI_10_64898_2026_04_02_26350080.txt`
- **链接** https://doi.org/10.64898/2026.04.02.26350080
- **内容** The integration of Large Language Models into high-stakes clinical workflows is critically hampered by their lack of verifiable reliability and tendency to generate hallucinations.
- **tags** #benchmark #cost #ensemble #multi-agent #preprint #safety #verify

### S111. The Application Landscape Analysis of Multi-agent Collaboration Research in the Medical Field

- **ID** `R01173` · **年份** 2026 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-10668337/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_10668337_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_10668337_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-10668337/v1
- **内容** Abstract Background : Multi-agent collaboration systems are increasingly being applied in the medical field, yet a systematic synthesis of the overall research landscape in this area remains lacking.
- **tags** #cost #medqa #multi-agent #preprint #tools #verify

### S112. Who Broke the Pipeline? Traceability andAccountability in Multi-Agent LLM SoftwareEngineering Pipelines

- **ID** `R01202` · **年份** 2026 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-9350097/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_9350097_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_9350097_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-9350097/v1
- **内容** Abstract Large language models are increasingly embedded across the DevOps pipeline, from planning and code generation to testing and deployment, yet multi-agent LLM pipelines remain opaque: errors propagate silently across stages with no systematic method to attribute failures to specific agents.
- **tags** #benchmark #cost #multi-agent #preprint #verify

### S113. AWMF: Agentic Workflow and Multi-Model Fusion for Enhancing Domain-Specific AI

- **ID** `R01248` · **年份** 2026 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-8486988/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_8486988_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_8486988_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-8486988/v1
- **内容** Abstract The increasing complexity of real-world tasks in AI highlights the need for more efficient and adaptable systems that can effectively leverage various specialized models to manage complex, multi-dimensional challenges.
- **tags** #adaptive #benchmark #cost #difficulty #mmlu #preprint #rag

### S114. ED-Triage-Agent: A Framework for Human-AI Collaborative Emergency Triage

- **ID** `R01340` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.02.17.26346501
- **文件** `documents/DOI_10_64898_2026_02_17_26346501.pdf` · **文本** `extraction/text/DOI_10_64898_2026_02_17_26346501.txt`
- **链接** https://doi.org/10.64898/2026.02.17.26346501
- **内容** A bstract Emergency Department triage is a critical decision-making process in which clinicians must rapidly assess patient acuity under high cognitive load and time pressure.
- **tags** #benchmark #multi-agent #preprint #verify

### S115. MAPLE: Elevating Medical Reasoning from Statistical Consensus to Process-Led Alignment

- **ID** `R01345` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.08987
- **文件** `documents/arXiv_2603.08987.pdf` · **文本** `extraction/text/arXiv_2603.08987.txt`
- **链接** https://arxiv.org/abs/2603.08987
- **内容** Recent advances in medical large language models have explored Test-Time Reinforcement Learning (TTRL) to enhance reasoning.
- **tags** #benchmark #ensemble #preprint

### S116. Orchestrating Intelligence: A Framework for Dynamic Task Decomposition and Role Specialization in Multi-Agent Generative AI Systems

- **ID** `R01350` · **年份** 2026 · **发表于** Advanced International Journal for Research · **DOI** 10.63363/aijfr.2026.v07i02.4100
- **文件** `documents/DOI_10_63363_aijfr_2026_v07i02_4100.pdf` · **文本** `extraction/text/DOI_10_63363_aijfr_2026_v07i02_4100.txt`
- **链接** https://doi.org/10.63363/aijfr.2026.v07i02.4100
- **内容** The emergence of large language model (LLM)-based agents has catalyzed a paradigm shift in artificial intelligence, transitioning from monolithic single-model pipelines to collaborative multi-agent generative AI (MAGAI) systems capable of solving complex, open-ended tasks.
- **tags** #adaptive #benchmark #cost #multi-agent #rag

### S117. A benchmark for evaluating diagnostic questioning efficiency of LLMs in patient conversations

- **ID** `R01369` · **年份** 2026 · **发表于** Scientific Reports · **DOI** 10.1038/s41598-026-37022-y · **PMID** 41580557
- **文件** `documents/DOI_10_1038_s41598_026_37022_y.pdf` · **文本** `extraction/text/DOI_10_1038_s41598_026_37022_y.txt`
- **链接** https://doi.org/10.1038/s41598-026-37022-y
- **内容** Physician–patient diagnostic interactions often rely on incomplete, uncertain, and noisy symptom descriptions expressed in non-specialist language.
- **tags** #adaptive #benchmark #cost #diagnosis #role-play

### S118. Agentic retrieval-augmented reasoning reshapes collective reliability under model variability in radiology question answering

- **ID** `R01373` · **年份** 2026 · **发表于** Patterns · **DOI** 10.1016/j.patter.2026.101639 · **arXiv** 2603.06271
- **文件** `documents/arXiv_2603.06271.pdf` · **文本** `extraction/text/arXiv_2603.06271.txt`
- **链接** https://doi.org/10.1016/j.patter.2026.101639
- **内容** Agentic retrieval-augmented reasoning pipelines are increasingly used to structure how large language models (LLMs) incorporate external evidence in clinical decision support.
- **tags** #benchmark #rag

### S119. Semantic Cooperative Games for Contribution Attribution in LLM-Based Multi-Agent Systems

- **ID** `R01392` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.18255
- **文件** `documents/arXiv_2607.18255.pdf` · **文本** `extraction/text/arXiv_2607.18255.txt`
- **链接** https://arxiv.org/abs/2607.18255
- **内容** Contribution attribution has become a central problem in LLM-based multi-agent systems, where final outputs are produced through multiple agents, message exchanges, and ordered workflow dependencies.
- **tags** #benchmark #cost #multi-agent #preprint

### S120. Why Specialist Models Still Matter: A Heterogeneous Multi-Agent Paradigm for Medical Artificial Intelligence

- **ID** `R01401` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.29744
- **文件** `documents/arXiv_2605.29744.pdf` · **文本** `extraction/text/arXiv_2605.29744.txt`
- **链接** https://arxiv.org/abs/2605.29744
- **内容** The impressive performance of generalist large language models (LLMs) such as GPT and Claude in healthcare raises a critical question: will domain-specific medical specialist models become obsolete?
- **tags** #adaptive #multi-agent #preprint #role-play #verify

### S121. A Statistical Framework for Auditing Behavioral Dependence and Induced Bias in LLM Judges

- **ID** `R01438` · **年份** 2026 · **发表于** NR · **arXiv** 2604.07650
- **文件** `documents/arXiv_2604.07650.pdf` · **文本** `extraction/text/arXiv_2604.07650.txt`
- **链接** https://arxiv.org/abs/2604.07650
- **内容** The rapid growth of the large language model (LLM) ecosystem raises a critical question: are seemingly diverse models truly independent?
- **tags** #benchmark #difficulty #ensemble #mmlu #preprint #safety #verify

### S122. Guideline-Grounded Evidence Accumulation for High-Stakes Agent Verification

- **ID** `R01447` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.02798
- **文件** `documents/arXiv_2603.02798.pdf` · **文本** `extraction/text/arXiv_2603.02798.txt`
- **链接** https://arxiv.org/abs/2603.02798
- **内容** As LLM-powered agents have been used for high-stakes decision-making, such as clinical diagnosis, it becomes critical to develop reliable verification of their decisions to facilitate trustworthy deployment.
- **tags** #benchmark #diagnosis #ensemble #preprint #rag #verify

### S123. PubMed Reasoner: Dynamic Reasoning-based Retrieval for Evidence-Grounded Biomedical Question Answering

- **ID** `R01480` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2603.27335
- **文件** `documents/arXiv_2603.27335.pdf` · **文本** `extraction/text/arXiv_2603.27335.txt`
- **链接** https://arxiv.org/abs/2603.27335
- **内容** Trustworthy biomedical question answering (QA) systems must not only provide accurate answers but also justify them with current, verifiable evidence.
- **tags** #adaptive #benchmark #cost #medqa #mmlu #pubmedqa #rag #verify

### S124. EviDx: Evidence-Aware Active Diagnosis with Scaffolded LLM Agents

- **ID** `R01520` · **年份** 2026 · **发表于** NR · **arXiv** 2608.24570
- **文件** `documents/arXiv_2608.24570.pdf` · **文本** `extraction/text/arXiv_2608.24570.txt`
- **链接** https://arxiv.org/abs/2608.24570
- **内容** Clinical diagnosis is an active evidence-seeking process in which clinicians acquire evidence, update competing hypotheses, and decide when the available evidence is sufficient for diagnosis.
- **tags** #adaptive #benchmark #diagnosis #preprint #rag #tools

### S125. Calibrated Multi-Evidence Fusion Framework for Clinical Decision Support Systems

- **ID** `R01537` · **年份** 2026 · **发表于** International Journal of Innovative Research in Engineering · **DOI** 10.59256/ijire.20260703007
- **文件** `documents/DOI_10_59256_ijire_20260703007.pdf` · **文本** `extraction/text/DOI_10_59256_ijire_20260703007.txt`
- **链接** https://doi.org/10.59256/ijire.20260703007
- **内容** Traditional Clinical Decision Support Systems (CDSS) were built on rule-based engines and standard-alone machine learning classifiers.
- **tags** #adaptive #benchmark #diagnosis #ensemble #multi-agent #rag #safety #verify

### S126. Does Self-Consistency Improve the Recall of Encyclopedic Knowledge?

- **ID** `R01560` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2604.19395
- **文件** `documents/arXiv_2604.19395.pdf` · **文本** `extraction/text/arXiv_2604.19395.txt`
- **链接** https://arxiv.org/abs/2604.19395
- **内容** While self-consistency is known to improve performance on symbolic reasoning, its effect on the recall of encyclopedic knowledge is unclear due to a lack of targeted evaluation grounds.
- **tags** #benchmark #medmcqa #mmlu

### S127. LingxiDiagBench: A Multi-Agent Framework for Benchmarking LLMs in Chinese Psychiatric Consultation and Diagnosis

- **ID** `R01563` · **年份** 2026 · **发表于** Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 · **DOI** 10.1145/3770855.3817539 · **arXiv** 2602.09379
- **文件** `documents/arXiv_2602.09379.pdf` · **文本** `extraction/text/arXiv_2602.09379.txt`
- **链接** https://doi.org/10.1145/3770855.3817539
- **内容** Mental disorders are highly prevalent worldwide, but the shortage of psychiatrists and the inherent subjectivity of interview-based diagnosis create substantial barriers to timely and consistent mental-health assessment.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #verify

### S128. DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles

- **ID** `R01570` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.20975
- **文件** `documents/arXiv_2603.20975.pdf` · **文本** `extraction/text/arXiv_2603.20975.txt`
- **链接** https://arxiv.org/abs/2603.20975
- **内容** Multi-agent LLM systems, where multiple prompted instances of a language model independently answer questions, are increasingly used for complex reasoning tasks.
- **tags** #benchmark #debate #difficulty #ensemble #mmlu #multi-agent #preprint #rag #small-model

### S129. From Debate to Decision: Conformal Social Choice for Safe Multi-Agent Deliberation

- **ID** `R01602` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.07667
- **文件** `documents/arXiv_2604.07667.pdf` · **文本** `extraction/text/arXiv_2604.07667.txt`
- **链接** https://arxiv.org/abs/2604.07667
- **内容** Multi-agent debate improves LLM reasoning, yet agreement among agents is not evidence of correctness. When agents converge on a wrong answer through social reinforcement, consensus-based stopping commits that error to an automated action with no recourse.
- **tags** #cost #debate #ensemble #mmlu #multi-agent #preprint #rag #safety

### S130. MAGE: Multi-Agent Self-Evolution with Co-Evolutionary Knowledge Graphs

- **ID** `R01609` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.10064
- **文件** `documents/arXiv_2605.10064.pdf` · **文本** `extraction/text/arXiv_2605.10064.txt`
- **链接** https://arxiv.org/abs/2605.10064
- **内容** Self-evolving language-model agents must decide what to learn next and how to preserve what they have learned across iterations.
- **tags** #adaptive #benchmark #multi-agent #preprint #rag

### S131. ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory

- **ID** `R01617` · **年份** 2026 · **发表于** Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 · **DOI** 10.1145/3770855.3818931 · **arXiv** 2603.26182
- **文件** `documents/arXiv_2603.26182.pdf` · **文本** `extraction/text/arXiv_2603.26182.txt`
- **链接** https://doi.org/10.1145/3770855.3818931
- **内容** While Large Language Models (LLMs) have demonstrated potential in healthcare, they often struggle with the complex, non-linear reasoning required for accurate clinical diagnosis.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #verify

### S132. Beyond Test-Time Compute Strategies: Advocating Energy-per-Token in LLM Inference

- **ID** `R01619` · **年份** 2026 · **发表于** Proceedings of the 5th Workshop on Machine Learning and Systems · **DOI** 10.1145/3721146.3721953 · **arXiv** 2603.20224
- **文件** `documents/arXiv_2603.20224.pdf` · **文本** `extraction/text/arXiv_2603.20224.txt`
- **链接** https://doi.org/10.1145/3721146.3721953
- **内容** Large Language Models (LLMs) demonstrate exceptional performance across diverse tasks but come with substantial energy and computational costs, particularly in request-heavy scenarios.
- **tags** #adaptive #benchmark #cost #ensemble #mmlu #small-model

### S133. Toward Vibe Medicine: A Self-Evolving Multi-Agent Framework for Clinical Decision Support

- **ID** `R01622` · **年份** 2026 · **发表于** Meta-Radiology · **DOI** 10.1016/j.metrad.2026.100223 · **arXiv** 2606.15504
- **文件** `documents/arXiv_2606.15504.pdf` · **文本** `extraction/text/arXiv_2606.15504.txt`
- **链接** https://doi.org/10.1016/j.metrad.2026.100223
- **内容** In recent years, the advances of large language models and autonomous agents have revolutionized the healthcare field, facilitating diagnosis and improving treatment results.
- **tags** #adaptive #diagnosis #multi-agent #role-play #safety

### S134. Within the MDT Room: Situated in Multidisciplinary Team-Grounded Agent Debate for Clinical Diagnosis

- **ID** `R01624` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.28393
- **文件** `documents/arXiv_2603.28393.pdf` · **文本** `extraction/text/arXiv_2603.28393.txt`
- **链接** https://arxiv.org/abs/2603.28393
- **内容** Rare disease diagnosis is inherently challenging due to heterogeneous symptoms, limited clinical familiarity, and fragmented evidence across specialties.
- **tags** #benchmark #cost #debate #diagnosis #difficulty #multi-agent #preprint #rag #role-play

### S135. Multimodal and Multi-Agent Clinical AI Assistant for Medical Personnel Using Rag and Voice Integration (Health Sync)

- **ID** `R01625` · **年份** 2026 · **发表于** International journal of research and innovation in social science · **DOI** 10.47772/ijriss.2026.100800662
- **文件** `documents/DOI_10_47772_ijriss_2026_100800662.pdf` · **文本** `extraction/text/DOI_10_47772_ijriss_2026_100800662.txt`
- **链接** https://doi.org/10.47772/ijriss.2026.100800662
- **内容** The widespread adoption of Electronic Health Records (EHR) has improved how clinical data is stored and shared across medical institutions.
- **tags** #benchmark #multi-agent #rag #role-play #safety #verify

### S136. Less Languages, Less Tokens: An Efficient Unified Logic Cross-lingual Chain-of-Thought Reasoning Framework

- **ID** `R01627` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2604.20090
- **文件** `documents/arXiv_2604.20090.pdf` · **文本** `extraction/text/arXiv_2604.20090.txt`
- **链接** https://arxiv.org/abs/2604.20090
- **内容** Cross-lingual chain-of-thought (XCoT) with self-consistency markedly enhances multilingual reasoning, yet existing methods remain costly due to extensive sampling of full trajectories across languages.
- **tags** #adaptive #cost #ensemble #mmlu #small-model

### S137. LLM-Orchestrated Clinical Decision Platforms Integrating HL7-FHIR Interoperability with Homomorphic Encryption for Distributed Healthcare Analytics Security

- **ID** `R01670` · **年份** 2026 · **发表于** International Journal of Research Publication and Reviews · **DOI** 10.55248/gengpi.07.0526.d13242
- **文件** `documents/DOI_10_55248_gengpi_07_0526_d13242.pdf` · **文本** `extraction/text/DOI_10_55248_gengpi_07_0526_d13242.txt`
- **链接** https://doi.org/10.55248/gengpi.07.0526.d13242
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S138. MeDxAgent: Multi-Agent Consultation for Interactive Medical Diagnosis

- **ID** `R01690` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.03416
- **文件** `documents/arXiv_2606.03416.pdf` · **文本** `extraction/text/arXiv_2606.03416.txt`
- **链接** https://arxiv.org/abs/2606.03416
- **内容** Large language models (LLMs) are increasingly used for health-related decision support. Yet most evaluations treat diagnosis as a single-shot task with complete information provided upfront, often as a multiple-choice selection.
- **tags** #benchmark #diagnosis #multi-agent #preprint #verify

### S139. A Communication-Theoretic Framework for LLM Agents: Cost-Aware Adaptive Reliability

- **ID** `R01735` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.09121
- **文件** `documents/arXiv_2605.09121.pdf` · **文本** `extraction/text/arXiv_2605.09121.txt`
- **链接** https://arxiv.org/abs/2605.09121
- **内容** Agents built on large language models (LLMs) rely on a range of reliability techniques, including retry, majority voting, and self-consistency, that have been developed in parallel rather than within a common analytical framework.
- **tags** #adaptive #cost #difficulty #ensemble #mmlu #preprint #rag #verify

### S140. GAMMAF: A Common Framework for Graph-Based Anomaly Monitoring Benchmarking in LLM Multi-Agent Systems

- **ID** `R01750` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.24477
- **文件** `documents/arXiv_2604.24477.pdf` · **文本** `extraction/text/arXiv_2604.24477.txt`
- **链接** https://arxiv.org/abs/2604.24477
- **内容** The rapid integration of Large Language Models (LLMs) into Multi-Agent Systems (MAS) has significantly enhanced their collaborative problem-solving capabilities, but it has also expanded their attack surfaces, exposing them to vulnerabilities such as prompt infection and compromised inter-agent communication.
- **tags** #adaptive #benchmark #cost #debate #mmlu #multi-agent #preprint

### S141. Retrieval-Augmented Agentic Rubric Generation for Reliable Medical Response Evaluation

- **ID** `R01768` · **年份** 2026 · **发表于** NR · **arXiv** 2601.15161
- **文件** `documents/arXiv_2601.15161.pdf` · **文本** `extraction/text/arXiv_2601.15161.txt`
- **链接** https://arxiv.org/abs/2601.15161
- **内容** Large Language Models (LLMs) are increasingly used for clinical decision support, where hallucinations and unsafe suggestions may pose direct risks to patient safety.
- **tags** #benchmark #difficulty #multi-agent #preprint #rag #safety #verify

### S142. Sequential Consensus for Multi-Agent LLM Debates: A Wald-SPRT compute governor with calibration-based failure detection

- **ID** `R01774` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.19193
- **文件** `documents/arXiv_2605.19193.pdf` · **文本** `extraction/text/arXiv_2605.19193.txt`
- **链接** https://arxiv.org/abs/2605.19193
- **内容** Multi-agent LLM debate improves factuality and reasoning, but most recipes pick a fixed round count, over-spending on easy items and under-spending on hard ones.
- **tags** #benchmark #cost #debate #mmlu #multi-agent #preprint #rag

### S143. Agentic systems for breast cancer treatment recommendations

- **ID** `R01786` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.12051
- **文件** `documents/arXiv_2607.12051.pdf` · **文本** `extraction/text/arXiv_2607.12051.txt`
- **链接** https://arxiv.org/abs/2607.12051
- **内容** Large language models (LLMs) are increasingly being explored for clinical decision support, but their reliability in complex oncology treatment planning remains unclear.
- **tags** #benchmark #multi-agent #preprint #tools

### S144. When Models Know When They Do Not Know: Calibration, Cascading, and Cleaning

- **ID** `R01787` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.07965
- **文件** `documents/arXiv_2601.07965.pdf` · **文本** `extraction/text/arXiv_2601.07965.txt`
- **链接** https://arxiv.org/abs/2601.07965
- **内容** When a model knows when it does not know, many possibilities emerge. The first question is how to enable a model to recognize that it does not know.
- **tags** #adaptive #cost #ensemble #mmlu #preprint #rag

### S145. MeshHeal: Two-Timescale Self-Healing for Gray Failures in Decentralized LLM Agent Networks

- **ID** `R01789` · **年份** 2026 · **发表于** NR · **arXiv** 2609.29015
- **文件** `documents/arXiv_2609.29015.pdf` · **文本** `extraction/text/arXiv_2609.29015.txt`
- **链接** https://arxiv.org/abs/2609.29015
- **内容** Decentralized LLM-based multi-agent systems coordinate through local interactions, but an agent can remain responsive while its task-solving quality persistently degrades.
- **tags** #adaptive #benchmark #cost #ensemble #mmlu #multi-agent #preprint

### S146. RareLens: Towards End-to-End Rare Disease Care via Aligning Divergent Large Language Model Reasoning

- **ID** `R01802` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.23290
- **文件** `documents/arXiv_2607.23290.pdf` · **文本** `extraction/text/arXiv_2607.23290.txt`
- **链接** https://arxiv.org/abs/2607.23290
- **内容** Rare diseases represent one of the most challenging settings for clinical decision-making, where heterogeneous presentations, sparse evidence and limited expertise create persistent uncertainty throughout the care pathway.
- **tags** #benchmark #diagnosis #preprint #safety

### S147. HELENA:Hierarchical Sparse Coordination over a Union of Complementary Topologies for MAS

- **ID** `R01808` · **年份** 2026 · **发表于** NR · **arXiv** 2608.04634
- **文件** `documents/arXiv_2608.04634.pdf` · **文本** `extraction/text/arXiv_2608.04634.txt`
- **链接** https://arxiv.org/abs/2608.04634
- **内容** LLM-based multi-agent systems (MAS) typically optimize a single topology, restricting reasoning to a narrow trajectory and limiting comprehensive analytical capacity.
- **tags** #benchmark #cost #mmlu #multi-agent #preprint #rag #verify

### S148. Revision or Re-Solving? Decomposing Second-Pass Gains in Multi-LLM Pipelines

- **ID** `R01820` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.01029
- **文件** `documents/arXiv_2604.01029.pdf` · **文本** `extraction/text/arXiv_2604.01029.txt`
- **链接** https://arxiv.org/abs/2604.01029
- **内容** Multi-LLM revision pipelines, in which a second model reviews and improves a draft produced by a first, are widely assumed to derive their gains from genuine error correction.
- **tags** #adaptive #benchmark #multi-agent #preprint

### S149. One Axis, No Brake: Self-Knowledge Limits the Filtering of Harmful Peer Conformity in LLMs

- **ID** `R01824` · **年份** 2026 · **发表于** NR · **arXiv** 2609.18998
- **文件** `documents/arXiv_2609.18998.pdf` · **文本** `extraction/text/arXiv_2609.18998.txt`
- **链接** https://arxiv.org/abs/2609.18998
- **内容** Multi-agent LLM systems are expected to be more reliable because agents can catch each other's mistakes. But peer pressure cuts both ways: the same correction that fixes a wrong answer can overturn a right one.
- **tags** #debate #multi-agent #preprint

### S150. Black-Box Reliability Certification for AI Agents via Self-Consistency Sampling and Conformal Calibration

- **ID** `R01866` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.21368
- **文件** `documents/arXiv_2602.21368.pdf` · **文本** `extraction/text/arXiv_2602.21368.txt`
- **链接** https://arxiv.org/abs/2602.21368
- **内容** Given a black-box AI system and a task, at what confidence level can a practitioner trust the system's output?
- **tags** #benchmark #cost #mmlu #preprint #rag

### S151. Can LLMs Accurately Score Medical Diagnoses and Clinical Reasoning?

- **ID** `R01883` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Artificial Intelligence in Medicine · **DOI** 10.1007/978-3-032-30710-1_44 · **arXiv** 2604.14892
- **文件** `documents/arXiv_2604.14892.pdf` · **文本** `extraction/text/arXiv_2604.14892.txt`
- **链接** https://doi.org/10.1007/978-3-032-30710-1_44
- **内容** Evaluating medical AI systems using expert clinician panels is costly and slow, motivating the use of large language models (LLMs) as alternative adjudicators.
- **tags** #benchmark #cost #diagnosis #role-play #safety

### S152. Conformity Mitigations in Large Language Models Lie on a Single Resistance-Receptivity Frontier

- **ID** `R01893` · **年份** 2026 · **发表于** NR · **arXiv** 2608.11247
- **文件** `documents/arXiv_2608.11247.pdf` · **文本** `extraction/text/arXiv_2608.11247.txt`
- **链接** https://arxiv.org/abs/2608.11247
- **内容** Recent advances in language models have enabled collaborative settings in which multiple models leverage one another's capabilities, iteratively improving, transforming, and extending each other's outputs.
- **tags** #mmlu #preprint #rag #small-model

### S153. Opti-Q: A Constraint-Based Optimization Framework for Multi-LLM Question Planning

- **ID** `R01904` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.22621
- **文件** `documents/arXiv_2607.22621.pdf` · **文本** `extraction/text/arXiv_2607.22621.txt`
- **链接** https://arxiv.org/abs/2607.22621
- **内容** While large language models (LLMs) enable strong question answering (QA), budgeted deployment is complicated by nondeterminism and heterogeneous resource profiles (cost, latency, and energy).
- **tags** #benchmark #cost #mmlu #multi-agent #preprint #rag

### S154. Learning When to Sample: Confidence-Aware Selective Sampling for Efficient Chain-of-Thought Reasoning

- **ID** `R01914` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.08999
- **文件** `documents/arXiv_2603.08999.pdf` · **文本** `extraction/text/arXiv_2603.08999.txt`
- **链接** https://arxiv.org/abs/2603.08999
- **内容** Large language models (LLMs) can achieve strong reasoning performance through chain-of-thought (CoT) reasoning, yet they often generate unnecessarily long reasoning paths that incur high inference cost.
- **tags** #adaptive #benchmark #cost #ensemble #medmcqa #medqa #mmlu #preprint

### S155. MDIA: A Multi-Agent Diagnostic Intelligence Pipeline on HealthBench Professional

- **ID** `R01924` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.24699
- **文件** `documents/arXiv_2605.24699.pdf` · **文本** `extraction/text/arXiv_2605.24699.txt`
- **链接** https://arxiv.org/abs/2605.24699
- **内容** Most reported gains on agentic-LLM clinical benchmarks are often attributed to prompt engineering, yet our results suggest that larger improvements can come from architectural and engine-level design.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #preprint #safety

### S156. Conformal Cascade: Distribution-Free Accuracy Guarantees for Multi-Tier LLM Inference

- **ID** `R01928` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.25018
- **文件** `documents/arXiv_2607.25018.pdf` · **文本** `extraction/text/arXiv_2607.25018.txt`
- **链接** https://arxiv.org/abs/2607.25018
- **内容** Large language model (LLM) cascades reduce inference cost by routing easy queries to a small model and deferring hard queries to a larger one.
- **tags** #adaptive #benchmark #cost #ensemble #preprint #rag #small-model

### S157. MedRoundsQA: A Persona and Difficulty Aware Evaluation for Multi-Turn Medical Consultations

- **ID** `R01943` · **年份** 2026 · **发表于** NR · **arXiv** 2609.12851
- **文件** `documents/arXiv_2609.12851.pdf` · **文本** `extraction/text/arXiv_2609.12851.txt`
- **链接** https://arxiv.org/abs/2609.12851
- **内容** Medical benchmarks are dominated by single-turn, multiple-choice clinical cases that poorly reflect real consultations. Practically, clinicians elicit evidence interactively and patient communication varies widely.
- **tags** #benchmark #diagnosis #difficulty #preprint #role-play #safety

### S158. Conformity Breaks Conformal Prediction

- **ID** `R01964` · **年份** 2026 · **发表于** NR · **arXiv** 2609.04445
- **文件** `documents/arXiv_2609.04445.pdf` · **文本** `extraction/text/arXiv_2609.04445.txt`
- **链接** https://arxiv.org/abs/2609.04445
- **内容** A conformal certificate can be valid when an LLM answers alone and invalid when the same LLM sees peers that unanimously assert a wrong answer. The question is unchanged; the model's score for the correct answer changes.
- **tags** #multi-agent #preprint #rag #small-model

### S159. Evaluating Large Language Models in Dynamic Clinical Decision-Making with Standardized Patient Cases

- **ID** `R01966` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.05112
- **文件** `documents/arXiv_2606.05112.pdf` · **文本** `extraction/text/arXiv_2606.05112.txt`
- **链接** https://arxiv.org/abs/2606.05112
- **内容** Large language models (LLMs) are increasingly proposed as clinical agents, yet static, single-turn benchmarks cannot capture how a model dynamically delivers care across an encounter: gathering information, planning treatment, and adapting longitudinal management across successive patient states.
- **tags** #adaptive #benchmark #cost #preprint

### S160. Deliberative multi-agent large language models improve clinical reasoning in ophthalmology

- **ID** `R02009` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.21447
- **文件** `documents/arXiv_2603.21447.pdf` · **文本** `extraction/text/arXiv_2603.21447.txt`
- **链接** https://arxiv.org/abs/2603.21447
- **内容** Large language models (LLMs) show potential for ophthalmic clinical reasoning, yet individual models risk introducing harm. We evaluated whether multi-agent LLM deliberative councils improve diagnostic performance and mitigate harm compared to individual LLMs.
- **tags** #benchmark #diagnosis #multi-agent #preprint #rag #safety

### S161. Confidence Geometry Reveals Trace-Level Correctness in Large Language Model Reasoning

- **ID** `R02019` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.16824
- **文件** `documents/arXiv_2605.16824.pdf` · **文本** `extraction/text/arXiv_2605.16824.txt`
- **链接** https://arxiv.org/abs/2605.16824
- **内容** Large language models (LLMs) generate not only reasoning text, but also token-level confidence trajectories that record how uncertainty evolves during inference. Whether these trajectories are relevant to reasoning correctness remains unclear.
- **tags** #adaptive #benchmark #cost #ensemble #mmlu #preprint #verify

### S162. Reflection or Re-Generation? Why LLM Revision Fails Where Human Revision Succeeds

- **ID** `R02036` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.28908
- **文件** `documents/arXiv_2607.28908.pdf` · **文本** `extraction/text/arXiv_2607.28908.txt`
- **链接** https://arxiv.org/abs/2607.28908
- **内容** Reflection, the ability to revisit and revise prior reasoning, is central to how humans improve their answers. Large language models (LLMs) are increasingly prompted to "reflect," yet whether this resembles human revision remains unclear.
- **tags** #diagnosis #preprint

### S163. Mixture-of-Trees: Learning to Select and Weigh Reasoning Paths for Efficient LLM Inference

- **ID** `R02037` · **年份** 2026 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i40.40677
- **文件** `documents/DOI_10_1609_aaai_v40i40_40677.pdf` · **文本** `extraction/text/DOI_10_1609_aaai_v40i40_40677.txt`
- **链接** https://doi.org/10.1609/aaai.v40i40.40677
- **内容** We introduce Mixture-of-Trees (MoT), a novel framework that integrates sparse expert activation with structured tree-based reasoning for efficient LLM inference.
- **tags** #benchmark #cost #debate #difficulty #mmlu #rag

### S164. A MULTI-AGENT GENERATIVE AI FRAMEWORK FOR HEALTHCARE DECISION SUPPORT

- **ID** `R02042` · **年份** 2026 · **发表于** Genetics and Molecular Research · **DOI** 10.4238/nf6pgw41
- **文件** `documents/DOI_10_4238_nf6pgw41.pdf` · **文本** `extraction/text/DOI_10_4238_nf6pgw41.txt`
- **链接** https://doi.org/10.4238/nf6pgw41
- **内容** With the growing number of electronic health records (EHRs) and medical knowledge databases, there has been an increase in the adoption of Artificial Intelligence (AI) for intelligent healthcare decision support systems.
- **tags** #diagnosis #multi-agent #rag #safety

### S165. Simulating Student Interactions for Virtual Pretesting with In-Context Learning

- **ID** `R02043` · **年份** 2026 · **发表于** International Conference on Language Resources and Evaluation · **DOI** 10.63317/5m57qocfb6ph
- **文件** `documents/DOI_10_63317_5m57qocfb6ph.pdf` · **文本** `extraction/text/DOI_10_63317_5m57qocfb6ph.txt`
- **链接** https://doi.org/10.63317/5m57qocfb6ph
- **内容** Recent research has experimented with using Large Language Models (LLMs) for simulating student responses to exam questions.
- **tags** #cost #difficulty #rag #role-play

### S166. CLEAR: Cross-Source Evidence Adjudication for Large Language Models in Medicine

- **ID** `R02101` · **年份** 2026 · **发表于** NR · **arXiv** 2609.16301
- **文件** `documents/arXiv_2609.16301.pdf` · **文本** `extraction/text/arXiv_2609.16301.txt`
- **链接** https://arxiv.org/abs/2609.16301
- **内容** Medical knowledge evolves continuously, whereas the parametric knowledge encoded in large language models (LLMs) is fixed at training time.
- **tags** #adaptive #benchmark #ensemble #preprint #rag #verify

### S167. MedEinst: Benchmarking the Einstellung Effect in Medical LLMs through Counterfactual Differential Diagnosis

- **ID** `R02108` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2601.06636
- **文件** `documents/arXiv_2601.06636.pdf` · **文本** `extraction/text/arXiv_2601.06636.txt`
- **链接** https://arxiv.org/abs/2601.06636
- **内容** Despite achieving high accuracy on medical benchmarks, LLMs exhibit the Einstellung Effect in clinical diagnosis--relying on statistical shortcuts rather than patient-specific evidence, causing misdiagnosis in atypical cases.
- **tags** #adaptive #benchmark #diagnosis #safety #verify

### S168. ClinicalMC: A Benchmark for Multi-Course Clinical Decision-Making with Large Language Models

- **ID** `R02122` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.943 · **arXiv** 2606.03157
- **文件** `documents/arXiv_2606.03157.pdf` · **文本** `extraction/text/arXiv_2606.03157.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.943
- **内容** Large language models (LLMs) have been widely adopted in healthcare, yet they still encounter significant challenges in complex clinical decision-making scenarios.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #rag

### S169. MedDialBench: Benchmarking LLM Diagnostic Robustness under Parametric Adversarial Patient Behaviors

- **ID** `R02126` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.06846
- **文件** `documents/arXiv_2604.06846.pdf` · **文本** `extraction/text/arXiv_2604.06846.txt`
- **链接** https://arxiv.org/abs/2604.06846
- **内容** Interactive medical dialogue benchmarks have shown that LLM diagnostic accuracy degrades significantly when interacting with non-cooperative patients, yet existing approaches either apply adversarial behaviors without graded severity or case-specific grounding, or reduce patient non-cooperation to a single ungraded axis, and none analyze cross-dimension interactions.
- **tags** #benchmark #debate #diagnosis #preprint

### S170. Not All Flips Are Conformity: Decomposing Stance Convergence in Multi-Agent LLM Debate

- **ID** `R02129` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.00820
- **文件** `documents/arXiv_2606.00820.pdf` · **文本** `extraction/text/arXiv_2606.00820.txt`
- **链接** https://arxiv.org/abs/2606.00820
- **内容** Multi-agent debate (MAD) is a promising strategy for improving LLM reasoning, but when agents converge on a shared answer, it is unclear whether that convergence reflects genuine deliberation or social compliance.
- **tags** #debate #mmlu #multi-agent #preprint #safety

### S171. MARC v1: An Open-Source Multi-Agent Framework for Clinical AI Reasoning and Coordination

- **ID** `R02167` · **年份** 2026 · **发表于** NR · **arXiv** 2608.13476
- **文件** `documents/arXiv_2608.13476.pdf` · **文本** `extraction/text/arXiv_2608.13476.txt`
- **链接** https://arxiv.org/abs/2608.13476
- **内容** We present Multi-Agent Reasoning and Coordination (MARC), an open-source framework that replaces monolithic LLM prompting with deterministic multi-agent orchestration for clinical reasoning.
- **tags** #benchmark #multi-agent #preprint

### S172. ResidencyRL: Reinforcement Learning in Simulated Clinical Environments

- **ID** `R02212` · **年份** 2026 · **发表于** NR · **arXiv** 2608.07418
- **文件** `documents/arXiv_2608.07418.pdf` · **文本** `extraction/text/arXiv_2608.07418.txt`
- **链接** https://arxiv.org/abs/2608.07418
- **内容** In medical education, physicians convert academic knowledge into clinical expertise through residency: years of training across thousands of encounters, with diverse sources of feedback and progressively greater autonomy.
- **tags** #benchmark #debate #diagnosis #preprint #safety #tools #verify

### S173. Toward Zero-Egress Psychiatric AI: On-Device LLM Deployment for Privacy-Preserving Mental Health Decision Support

- **ID** `R02214` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.18302
- **文件** `documents/arXiv_2604.18302.pdf` · **文本** `extraction/text/arXiv_2604.18302.txt`
- **链接** https://arxiv.org/abs/2604.18302
- **内容** Privacy represents one of the most critical yet underaddressed barriers to AI adoption in mental healthcare -- particularly in high-sensitivity operational environments such as military, correctional, and remote healthcare settings, where the risk of patient data exposure can deter help-seeking behavior entirely.
- **tags** #benchmark #cost #diagnosis #ensemble #preprint #safety #verify

### S174. MedExAgent: Training LLM Agents to Ask, Examine, and Diagnose in Noisy Clinical Environments

- **ID** `R02230` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.07058
- **文件** `documents/arXiv_2605.07058.pdf` · **文本** `extraction/text/arXiv_2605.07058.txt`
- **链接** https://arxiv.org/abs/2605.07058
- **内容** Real-world clinical diagnosis is a complex process in which the doctor is required to obtain information from both interaction with the patient and conducting medical exams.
- **tags** #benchmark #cost #diagnosis #preprint #role-play #tools

### S175. Distilling Self-Consistency into Verbal Confidence: A Pre-Registered Negative Result and Post-Hoc Rescue on Gemma 3 4B

- **ID** `R02235` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.24070
- **文件** `documents/arXiv_2604.24070.pdf` · **文本** `extraction/text/arXiv_2604.24070.txt`
- **链接** https://arxiv.org/abs/2604.24070
- **内容** Small instruct-tuned LLMs produce degenerate verbal confidence under minimal elicitation: ceiling rates above 95%, near-chance Type-2 AUROC, and Invalid validity profiles.
- **tags** #mmlu #preprint

### S176. SC-MAS: Constructing Cost-Efficient Multi-Agent Systems with Edge-Level Heterogeneous Collaboration

- **ID** `R02278` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.09434
- **文件** `documents/arXiv_2601.09434.pdf` · **文本** `extraction/text/arXiv_2601.09434.txt`
- **链接** https://arxiv.org/abs/2601.09434
- **内容** Large Language Model (LLM)-based Multi-Agent Systems (MAS) enhance complex problem solving through multi-agent collaboration, but often incur substantially higher costs than single-agent systems.
- **tags** #adaptive #benchmark #cost #mmlu #multi-agent #preprint

### S177. Multi-Agent Reasoning Improves Compute Efficiency: Pareto-Optimal Test-Time Scaling

- **ID** `R02317` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.acl-srw.1 · **arXiv** 2605.01566
- **文件** `documents/arXiv_2605.01566.pdf` · **文本** `extraction/text/arXiv_2605.01566.txt`
- **链接** https://doi.org/10.18653/v1/2026.acl-srw.1
- **内容** Advances in inference methods have enabled language models to improve their predictions without additional training. These methods often prioritize raw performance over cost-effective compute usage.
- **tags** #benchmark #cost #debate #ensemble #mmlu #multi-agent #verify

### S178. ARMOR-MAD: Adaptive Routing for Heterogeneous Multi-Agent Debate in Large Language Model Reasoning

- **ID** `R02338` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.13197
- **文件** `documents/arXiv_2606.13197.pdf` · **文本** `extraction/text/arXiv_2606.13197.txt`
- **链接** https://arxiv.org/abs/2606.13197
- **内容** Multi-agent debate (MAD) can improve large language model reasoning, but fixed debate pipelines often waste computation and can amplify correlated errors among similar agents.
- **tags** #adaptive #benchmark #cost #debate #ensemble #mmlu #multi-agent #preprint

### S179. Scaling Medical Reasoning Verification via Tool-Integrated Reinforcement Learning

- **ID** `R02350` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.20221
- **文件** `documents/arXiv_2601.20221.pdf` · **文本** `extraction/text/arXiv_2601.20221.txt`
- **链接** https://arxiv.org/abs/2601.20221
- **内容** Large language models have achieved strong performance on medical reasoning benchmarks, yet their deployment in clinical settings demands rigorous verification to ensure factual accuracy.
- **tags** #adaptive #benchmark #cost #medqa #medxpertqa #preprint #rag #tools #verify

### S180. The Cost of Consensus: Isolated Self-Correction Prevails Over Unguided Homogeneous Multi-Agent Debate

- **ID** `R02365` · **年份** 2026 · **发表于** Proceedings of the ACM Conference on AI and Agentic Systems · **DOI** 10.1145/3786335.3813137 · **arXiv** 2605.00914
- **文件** `documents/arXiv_2605.00914.pdf` · **文本** `extraction/text/arXiv_2605.00914.txt`
- **链接** https://doi.org/10.1145/3786335.3813137
- **内容** Multi-agent debate, where teams of LLMs iteratively exchange rationales and vote on answers, is widely deployed under the assumption that peer review filters hallucinations.
- **tags** #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent #rag #safety #small-model #verify

### S181. MIRAGE: Multi-Perspective Creative Language Model Reasoning with Reinforcement Learning Guidance

- **ID** `R02371` · **年份** 2026 · **发表于** NR · **arXiv** 2609.21554
- **文件** `documents/arXiv_2609.21554.pdf` · **文本** `extraction/text/arXiv_2609.21554.txt`
- **链接** https://arxiv.org/abs/2609.21554
- **内容** Recent advances in Large Language Models (LLMs) have revolutionized artificial intelligence and how human interact with AIs. Despite impressive advancements, LLMs struggle with complex mathematical, scientific, and logical tasks.
- **tags** #adaptive #benchmark #ensemble #mmlu #preprint #rag

### S182. CareGuardAI: Context-Aware Multi-Agent Guardrails for Clinical Safety & Hallucination Mitigation in Patient-Facing LLMs

- **ID** `R02396` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.26959
- **文件** `documents/arXiv_2604.26959.pdf` · **文本** `extraction/text/arXiv_2604.26959.txt`
- **链接** https://arxiv.org/abs/2604.26959
- **内容** Integrating large language models (LLMs) into patient-facing healthcare systems offers significant potential to improve access to medical information. However, ensuring clinical safety and factual reliability remains a critical challenge.
- **tags** #benchmark #cost #multi-agent #preprint #safety #verify

### S183. Domain Fine-Tuning vs. Retrieval-Augmented Generation for Medical Multiple-Choice Question Answering: A Controlled Comparison at the 4B-Parameter Scale

- **ID** `R02407` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.23801
- **文件** `documents/arXiv_2604.23801.pdf` · **文本** `extraction/text/arXiv_2604.23801.txt`
- **链接** https://arxiv.org/abs/2604.23801
- **内容** Practitioners deploying small open-weight large language models (LLMs) for medical question answering face a recurring design choice: invest in a domain-fine-tuned model, or keep a general-purpose model and inject domain knowledge at inference time via retrieval-augmented generation (RAG).
- **tags** #benchmark #medmcqa #medqa #preprint #rag #small-model #usmle

### S184. Bridging the Post-discharge Gap: A Traceable Multi-agent Framework for Safe and Continuous Care

- **ID** `R02410` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.25334
- **文件** `documents/arXiv_2606.25334.pdf` · **文本** `extraction/text/arXiv_2606.25334.txt`
- **链接** https://arxiv.org/abs/2606.25334
- **内容** Post-discharge clinical follow-up is critical for maintaining continuity of care and mitigating long-term health risks.
- **tags** #adaptive #benchmark #cost #medqa #multi-agent #preprint #rag #safety #verify

### S185. The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size

- **ID** `R02413` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.02646
- **文件** `documents/arXiv_2606.02646.pdf` · **文本** `extraction/text/arXiv_2606.02646.txt`
- **链接** https://arxiv.org/abs/2606.02646
- **内容** Inference-time multi-agent LLM scaling lacks a shared unit: counting nominal agents conflates cost with independent evidence.
- **tags** #adaptive #benchmark #cost #debate #mmlu #multi-agent #preprint #small-model #verify

### S186. MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarchical Disease Relation Chains for Clinical Diagnosis

- **ID** `R02448` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.01131
- **文件** `documents/arXiv_2603.01131.pdf` · **文本** `extraction/text/arXiv_2603.01131.txt`
- **链接** https://arxiv.org/abs/2603.01131
- **内容** Clinical diagnosis is a gradual process of evidence integration, in which physicians move from symptoms and medical history to examinations, competing hypotheses, disease relations, and treatment decisions.
- **tags** #benchmark #diagnosis #multi-agent #preprint #role-play #verify

### S187. Improving Clinical Diagnosis with Counterfactual Multi-Agent Reasoning

- **ID** `R02459` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.27820
- **文件** `documents/arXiv_2603.27820.pdf` · **文本** `extraction/text/arXiv_2603.27820.txt`
- **链接** https://arxiv.org/abs/2603.27820
- **内容** Clinical diagnosis is a complex reasoning process in which clinicians gather evidence, form hypotheses, and test them against alternative explanations.
- **tags** #benchmark #diagnosis #multi-agent #preprint #role-play #verify

### S188. Do Mixed-Vendor Multi-Agent LLMs Improve Clinical Diagnosis?

- **ID** `R02489` · **年份** 2026 · **发表于** Proceedings of the 1st Workshop on Linguistic Analysis for Health (HeaLing 2026) · **DOI** 10.18653/v1/2026.healing-1.1 · **arXiv** 2603.04421
- **文件** `documents/arXiv_2603.04421.pdf` · **文本** `extraction/text/arXiv_2603.04421.txt`
- **链接** https://doi.org/10.18653/v1/2026.healing-1.1
- **内容** Multi-agent large language model (LLM) systems have emerged as a promising approach for clinical diagnosis, leveraging collaboration among agents to refine medical reasoning.
- **tags** #benchmark #diagnosis #multi-agent #rag #safety #verify

### S189. Graph Feedback Controls Consensus and Clique Formation in Open-Weight Language-Model Populations

- **ID** `R02496` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.12077
- **文件** `documents/arXiv_2607.12077.pdf` · **文本** `extraction/text/arXiv_2607.12077.txt`
- **链接** https://arxiv.org/abs/2607.12077
- **内容** Multi-agent language-model (LM) systems often determine which agents communicate, yet routing is usually treated as an implementation detail.
- **tags** #adaptive #cost #mmlu #multi-agent #preprint #rag #small-model

### S190. Reliable Fusion of Conflicting Experts

- **ID** `R02505` · **年份** 2026 · **发表于** NR · **arXiv** 2609.27913
- **文件** `documents/arXiv_2609.27913.pdf` · **文本** `extraction/text/arXiv_2609.27913.txt`
- **链接** https://arxiv.org/abs/2609.27913
- **内容** We study the problem of aggregating opinions from multiple black-box experts in noisy, conflict-prone settings where expert reliability varies across inputs.
- **tags** #adaptive #ensemble #multi-agent #preprint

### S191. CARD: Towards Conditional Design of Multi-agent Topological Structures

- **ID** `R02509` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.01089
- **文件** `documents/arXiv_2603.01089.pdf` · **文本** `extraction/text/arXiv_2603.01089.txt`
- **链接** https://arxiv.org/abs/2603.01089
- **内容** Large language model (LLM)-based multi-agent systems have shown strong capabilities in tasks such as code generation and collaborative reasoning.
- **tags** #adaptive #mmlu #multi-agent #preprint #tools #verify

### S192. RE-MCDF: Closed-Loop Multi-Expert LLM Reasoning for Knowledge-Grounded Clinical Diagnosis

- **ID** `R02513` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.01297
- **文件** `documents/arXiv_2602.01297.pdf` · **文本** `extraction/text/arXiv_2602.01297.txt`
- **链接** https://arxiv.org/abs/2602.01297
- **内容** Electronic medical records (EMRs), particularly in neurology, are inherently heterogeneous, sparse, and noisy, which poses significant challenges for large language models (LLMs) in clinical diagnosis.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #preprint #rag #verify

### S193. LiveMedBench: A Contamination-Limited Medical Benchmark for LLMs with Automated Rubric Evaluation

- **ID** `R02516` · **年份** 2026 · **发表于** Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 · **DOI** 10.1145/3770855.3817579 · **arXiv** 2602.10367
- **文件** `documents/arXiv_2602.10367.pdf` · **文本** `extraction/text/arXiv_2602.10367.txt`
- **链接** https://doi.org/10.1145/3770855.3817579
- **内容** The deployment of Large Language Models (LLMs) in high-stakes clinical settings demands rigorous and reliable evaluation.
- **tags** #benchmark #multi-agent #safety #verify

### S194. Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis

- **ID** `R02558` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.05116
- **文件** `documents/arXiv_2604.05116.pdf` · **文本** `extraction/text/arXiv_2604.05116.txt`
- **链接** https://arxiv.org/abs/2604.05116
- **内容** Clinical diagnosis requires sequential evidence acquisition under uncertainty.
- **tags** #benchmark #diagnosis #preprint #rag #verify

### S195. Uncertainty-Aware Trust Estimation for Multi-LLM Systems via Structured Expert Judgement

- **ID** `R02589` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.20529
- **文件** `documents/arXiv_2607.20529.pdf` · **文本** `extraction/text/arXiv_2607.20529.txt`
- **链接** https://arxiv.org/abs/2607.20529
- **内容** Large Language Model (LLM) ensembles are increasingly used to improve reliability by combining predictions from multiple LLMs.
- **tags** #benchmark #debate #ensemble #mmlu #multi-agent #preprint #role-play #verify

### S196. What Confidence Routing Is Actually Doing: Auditing Routing, Calibration, and Commitment in Multi-Agent Deliberation

- **ID** `R02591` · **年份** 2026 · **发表于** NR · **arXiv** 2609.27822
- **文件** `documents/arXiv_2609.27822.pdf` · **文本** `extraction/text/arXiv_2609.27822.txt`
- **链接** https://arxiv.org/abs/2609.27822
- **内容** A common multi-agent design asks agents to report confidence and lets the highest-scoring agent speak next, implicitly using one scalar both to route the conversation and to estimate uncertainty.
- **tags** #adaptive #benchmark #multi-agent #preprint

### S197. ETHOS: Towards a Modular Ethics Framework for Clinical Multi-Agent Systems

- **ID** `R02595` · **年份** 2026 · **发表于** NR · **arXiv** 2608.15424
- **文件** `documents/arXiv_2608.15424.pdf` · **文本** `extraction/text/arXiv_2608.15424.txt`
- **链接** https://arxiv.org/abs/2608.15424
- **内容** The rapid adoption of large language models has enabled the development of clinical multi-agent systems (MAS) capable of integrating multimodal patient data and supporting increasingly complex clinical decision-making.
- **tags** #benchmark #multi-agent #preprint #safety #verify

### S198. LLM Agents Factory: Retrieval of Domain-Specific LLM Agents

- **ID** `R02597` · **年份** 2026 · **发表于** Proceedings of the 49th International ACM SIGIR Conference on Research and Development in Information Retrieval · **DOI** 10.1145/3805712.3808515 · **arXiv** 2608.09934
- **文件** `documents/arXiv_2608.09934.pdf` · **文本** `extraction/text/arXiv_2608.09934.txt`
- **链接** https://doi.org/10.1145/3805712.3808515
- **内容** Large language model (LLM) agents improve task performance by decomposing problems into role-specialized behaviors.
- **tags** #adaptive #cost #mmlu #rag

### S199. ChronoMedKG: A Temporally-Grounded Biomedical Knowledge Graph and Benchmark for Clinical Reasoning

- **ID** `R02602` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.22734
- **文件** `documents/arXiv_2605.22734.pdf` · **文本** `extraction/text/arXiv_2605.22734.txt`
- **链接** https://arxiv.org/abs/2605.22734
- **内容** Biomedical knowledge graphs (KGs) treat disease associations as static facts, but temporal information is crucial for clinical reasoning, e.g., a symptom diagnostic of one disease at age 3 may imply a different disease at age 13.
- **tags** #benchmark #diagnosis #multi-agent #preprint #rag

### S200. ConRub-Med: Reinforcement Learning with Consensus Rubrics for Open-Ended Medical Question Answering

- **ID** `R02605` · **年份** 2026 · **发表于** NR · **arXiv** 2608.10996
- **文件** `documents/arXiv_2608.10996.pdf` · **文本** `extraction/text/arXiv_2608.10996.txt`
- **链接** https://arxiv.org/abs/2608.10996
- **内容** Reinforcement learning with verifiable rewards has been especially effective in mathematics and coding, where answers can be checked automatically.
- **tags** #benchmark #cost #preprint #rag #verify

### S201. Agents that Matter: Optimizing Multi-Agent LLMs via Removal-Based Attribution

- **ID** `R02608` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.27621
- **文件** `documents/arXiv_2605.27621.pdf` · **文本** `extraction/text/arXiv_2605.27621.txt`
- **链接** https://arxiv.org/abs/2605.27621
- **内容** As multi-agent systems (MAS) become increasingly complex, identifying the contributions of individual agents is critical for system optimization. However, existing approaches lack a rigorous, unified framework for credit assignment.
- **tags** #benchmark #cost #diagnosis #multi-agent #preprint #verify

### S202. Disentangling Intrinsic Importance from Emergent Structure in Multi-Expert Orchestration

- **ID** `R02626` · **年份** 2026 · **发表于** Trans. Mach. Learn. Res. · **arXiv** 2602.04291
- **文件** `documents/arXiv_2602.04291.pdf` · **文本** `extraction/text/arXiv_2602.04291.txt`
- **链接** https://arxiv.org/abs/2602.04291
- **内容** Multi-expert systems, where multiple Large Language Models (LLMs) collaborate to solve complex tasks, are increasingly adopted for high-performance reasoning and generation.
- **tags** #adaptive #benchmark #mmlu #multi-agent #small-model #verify

### S203. Small Agent Group is the Future of Digital Health

- **ID** `R02629` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.08013
- **文件** `documents/arXiv_2602.08013.pdf` · **文本** `extraction/text/arXiv_2602.08013.txt`
- **链接** https://arxiv.org/abs/2602.08013
- **内容** The rapid adoption of large language models (LLMs) in digital health has been driven by a "scaling-first" philosophy, i.e., the assumption that clinical intelligence increases with model size and data.
- **tags** #benchmark #cost #preprint #rag #verify

### S204. Stochastic Sampling is Epistemically Shallow: The Dimensionality Gap Between Temperature Variation and Model Diversity in LLMs

- **ID** `R02673` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.20464
- **文件** `documents/arXiv_2607.20464.pdf` · **文本** `extraction/text/arXiv_2607.20464.txt`
- **链接** https://arxiv.org/abs/2607.20464
- **内容** When a language model gives different answers on repeated runs, does that variation reveal what it does not know? Self-consistency turns the variation into a per-question uncertainty estimate via majority voting.
- **tags** #benchmark #difficulty #ensemble #mmlu #preprint

### S205. Prognostic Assessment of Tooth Avulsion Using Conversational Artificial Intelligence: A Guideline-Based Comparative Evaluation

- **ID** `R02674` · **年份** 2026 · **发表于** Essentials of Dentistry · **DOI** 10.5152/essentdent.2026.25140
- **文件** `documents/DOI_10_5152_essentdent_2026_25140.pdf` · **文本** `extraction/text/DOI_10_5152_essentdent_2026_25140.txt`
- **链接** https://doi.org/10.5152/essentdent.2026.25140
- **内容** Background: Traumatic dental avulsion is a severe dental injury that requires immediate management to preserve the periodontal ligament and ensure tooth survival. Because many clinical factors interact, predicting the prognosis is difficult.
- **tags** #benchmark #difficulty #ensemble #rag #tools

### S206. Interruptible Multi-Agent Debate: Sentence-Level Disclosure and Urgency-Based Turn-Taking for Early Error Correction

- **ID** `R02677` · **年份** 2026 · **发表于** International Journal of Advanced Computer Science and Applications · **DOI** 10.14569/ijacsa.2026.0170403
- **文件** `documents/DOI_10_14569_ijacsa_2026_0170403.pdf` · **文本** `extraction/text/DOI_10_14569_ijacsa_2026_0170403.txt`
- **链接** https://doi.org/10.14569/ijacsa.2026.0170403
- **内容** Multi-agent debate (MAD) has emerged as a promising approach for improving the reasoning ability of large language models (LLMs).
- **tags** #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent

### S207. Rewarding Reasoning, Not Answers: Fixing and Bounding Test-Time Reinforcement Learning on Medical QA

- **ID** `R02702` · **年份** 2026 · **发表于** NR · **arXiv** 2609.16660
- **文件** `documents/arXiv_2609.16660.pdf` · **文本** `extraction/text/arXiv_2609.16660.txt`
- **链接** https://arxiv.org/abs/2609.16660
- **内容** Test-time reinforcement learning adapts a model on its own unlabeled test set using majority-vote pseudo-labels and has shown strong results in mathematics.
- **tags** #diagnosis #difficulty #ensemble #preprint

### S208. Measuring Black-Box Confidence via Reasoning Trajectories: Geometry, Coverage, and Verbalization

- **ID** `R02707` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.06308
- **文件** `documents/arXiv_2605.06308.pdf` · **文本** `extraction/text/arXiv_2605.06308.txt`
- **链接** https://arxiv.org/abs/2605.06308
- **内容** Reliable confidence estimation enables safe deployment of chain-of-thought (CoT) reasoning through text-only APIs. Yet the dominant black-box baseline, self-consistency over K samples, is linearly expensive and ignores the geometry of the trace.
- **tags** #benchmark #cost #medqa #mmlu #preprint #rag #usmle

### S209. When Does Delegation Beat Majority? A Delegation-Based Aggregator for Multi-Sample LLM Inference

- **ID** `R02716` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.08098
- **文件** `documents/arXiv_2606.08098.pdf` · **文本** `extraction/text/arXiv_2606.08098.txt`
- **链接** https://arxiv.org/abs/2606.08098
- **内容** Majority voting is the default unsupervised aggregator for multi-sample LLM inference, but it discards two signals: within-group answer entropy and between-group reasoning geometry.
- **tags** #ensemble #mmlu #preprint

### S210. From Conflict to Consensus: Boosting Medical Reasoning via Multi-Round Agentic RAG

- **ID** `R02722` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.03292
- **文件** `documents/arXiv_2603.03292.pdf` · **文本** `extraction/text/arXiv_2603.03292.txt`
- **链接** https://arxiv.org/abs/2603.03292
- **内容** Large Language Models (LLMs) exhibit high reasoning capacity in medical question-answering, but their tendency to produce hallucinations and outdated knowledge poses critical risks in healthcare fields.
- **tags** #benchmark #cost #preprint #rag #safety #verify

### S211. Evaluating Multi-Agent LLM Architectures for Rare Disease Diagnosis

- **ID** `R02741` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.06856
- **文件** `documents/arXiv_2603.06856.pdf` · **文本** `extraction/text/arXiv_2603.06856.txt`
- **链接** https://arxiv.org/abs/2603.06856
- **内容** While large language models are capable diagnostic tools, the impact of multi-agent topology on diagnostic accuracy remains underexplored.
- **tags** #adaptive #benchmark #debate #diagnosis #difficulty #multi-agent #preprint #rag #tools #verify

### S212. SycoEval-EM: Sycophancy Evaluation of Large Language Models in Simulated Clinical Encounters for Emergency Care

- **ID** `R02759` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.16529
- **文件** `documents/arXiv_2601.16529.pdf` · **文本** `extraction/text/arXiv_2601.16529.txt`
- **链接** https://arxiv.org/abs/2601.16529
- **内容** Large language models (LLMs) deployed in clinical decision support may acquiesce to patient requests for care that conflicts with evidence-based guidelines.
- **tags** #benchmark #debate #multi-agent #preprint #safety

### S213. Thinking Like a Clinician: A Cognitive AI Agent for Clinical Diagnosis via Panoramic Profiling and Adversarial Debate

- **ID** `R02770` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.23605
- **文件** `documents/arXiv_2604.23605.pdf` · **文本** `extraction/text/arXiv_2604.23605.txt`
- **链接** https://arxiv.org/abs/2604.23605
- **内容** The application of large language models (LLMs) in clinical decision support faces significant challenges of "tunnel vision" and diagnostic hallucinations present in their processing unstructured electronic health records (EHRs).
- **tags** #benchmark #debate #diagnosis #preprint #safety #verify

### S214. A Structured Debate-Mixture-of-Agents Framework for Complex Clinical Diagnostic Decision Support

- **ID** `R02785` · **年份** 2026 · **发表于** NR · **arXiv** 2609.05069
- **文件** `documents/arXiv_2609.05069.pdf` · **文本** `extraction/text/arXiv_2609.05069.txt`
- **链接** https://arxiv.org/abs/2609.05069
- **内容** Large language models (LLMs) show potential for medical tasks, but their single-turn question-answer format does not reflect how clinical diagnosis is performed in practice. As a result, they remain limited in complex diagnostic settings.
- **tags** #benchmark #cost #debate #diagnosis #multi-agent #preprint #safety

### S215. Meissa: Multi-modal Medical Agentic Intelligence

- **ID** `R02807` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.09018
- **文件** `documents/arXiv_2603.09018.pdf` · **文本** `extraction/text/arXiv_2603.09018.txt`
- **链接** https://arxiv.org/abs/2603.09018
- **内容** Multi-modal large language models (MM-LLMs) have shown strong performance in medical image understanding and clinical reasoning. Recent medical agent systems extend them with tool use and multi-agent collaboration, enabling complex decision-making.
- **tags** #benchmark #cost #difficulty #multi-agent #preprint #safety #tools

### S216. Agentic AI-based Framework for Mitigating Premature Diagnostic Handoff and Silent Hallucination in Healthcare Applications

- **ID** `R02815` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.18068
- **文件** `documents/arXiv_2606.18068.pdf` · **文本** `extraction/text/arXiv_2606.18068.txt`
- **链接** https://arxiv.org/abs/2606.18068
- **内容** Recent advances in Large Language Models (LLMs) and multi-agent systems have driven the rise of Agentic AI, showing promise for medical reasoning.
- **tags** #adaptive #benchmark #cost #diagnosis #multi-agent #preprint #safety #verify

### S217. Decision Protocols in Multi-Agent Large Language Model Conversations

- **ID** `R02829` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.05477
- **文件** `documents/arXiv_2607.05477.pdf` · **文本** `extraction/text/arXiv_2607.05477.txt`
- **链接** https://arxiv.org/abs/2607.05477
- **内容** Improving the task performance of Large Language Models (LLMs) is essential, yet scaling these models faces significant challenges such as diminishing returns and high costs.
- **tags** #benchmark #cost #mmlu #multi-agent #preprint #verify

### S218. Pyramid MoA: A Probabilistic Framework for Cost-Optimized Anytime Inference

- **ID** `R02846` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.19509
- **文件** `documents/arXiv_2602.19509.pdf` · **文本** `extraction/text/arXiv_2602.19509.txt`
- **链接** https://arxiv.org/abs/2602.19509
- **内容** We observe that LLM cascading and routing implicitly solves an anytime computation problem -- a class of algorithms, well-studied in classical AI, that improve solutions as additional computation is allocated.
- **tags** #adaptive #benchmark #cost #mmlu #preprint #small-model

### S219. Shared Nature, Unique Nurture: PRISM for Pluralistic Reasoning via In-context Structure Modeling

- **ID** `R02851` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.21317
- **文件** `documents/arXiv_2602.21317.pdf` · **文本** `extraction/text/arXiv_2602.21317.txt`
- **链接** https://arxiv.org/abs/2602.21317
- **内容** Large Language Models (LLMs) are converging towards a singular Artificial Hivemind, where shared Nature (pre-training priors) result in a profound collapse of distributional diversity, limiting the distinct perspectives necessary for creative exploration and scientific discovery.
- **tags** #adaptive #benchmark #diagnosis #preprint

### S220. Asclepius: An Adaptive Harness for Long-Horizon Clinical Agents

- **ID** `R02865` · **年份** 2026 · **发表于** NR · **arXiv** 2609.13543
- **文件** `documents/arXiv_2609.13543.pdf` · **文本** `extraction/text/arXiv_2609.13543.txt`
- **链接** https://arxiv.org/abs/2609.13543
- **内容** LLM agents are predominantly benchmarked on short, single-task trajectories, yet real deployments run for hours under contention, surfacing a different class of failures.
- **tags** #adaptive #benchmark #diagnosis #preprint #verify

### S221. A Multi-Agent Framework for Medical AI: Leveraging Fine-Tuned GPT, LLaMA, and DeepSeek R1 for Evidence-Based and Bias-Aware Clinical Query Processing

- **ID** `R02875` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.14158
- **文件** `documents/arXiv_2602.14158.pdf` · **文本** `extraction/text/arXiv_2602.14158.txt`
- **链接** https://arxiv.org/abs/2602.14158
- **内容** Large language models (LLMs) show promise for healthcare question answering, but clinical use is limited by weak verification, insufficient evidence grounding, and unreliable confidence signalling.
- **tags** #benchmark #cost #multi-agent #preprint #rag #safety #verify

### S222. TCP-MCP: Landscape-Guided Co-Evolution of Prompts and Communication Topologies for Multi-Agent Systems

- **ID** `R02883` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.27850
- **文件** `documents/arXiv_2605.27850.pdf` · **文本** `extraction/text/arXiv_2605.27850.txt`
- **链接** https://arxiv.org/abs/2605.27850
- **内容** Effective multi-agent systems cannot be designed by selecting prompts or communication graphs in isolation.
- **tags** #adaptive #benchmark #cost #debate #diagnosis #difficulty #mmlu #multi-agent #preprint

### S223. RUMAD: Reinforcement-Unifying Multi-Agent Debate

- **ID** `R02893` · **年份** 2026 · **发表于** Proceedings of the 25th International Conference on Autonomous Agents and Multiagent Systems · **DOI** 10.65109/cbjo8409 · **arXiv** 2602.23864
- **文件** `documents/arXiv_2602.23864.pdf` · **文本** `extraction/text/arXiv_2602.23864.txt`
- **链接** https://doi.org/10.65109/cbjo8409
- **内容** Multi-agent debate (MAD) systems leverage collective intelligence to enhance reasoning capabilities, yet existing approaches struggle to simultaneously optimize accuracy, consensus formation, and computational efficiency.
- **tags** #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent #rag #safety

### S224. MedCoRAG: Interpretable Hepatology Diagnosis via Hybrid Evidence Retrieval and Multispecialty Consensus

- **ID** `R02904` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.05129
- **文件** `documents/arXiv_2603.05129.pdf` · **文本** `extraction/text/arXiv_2603.05129.txt`
- **链接** https://arxiv.org/abs/2603.05129
- **内容** Diagnosing hepatic diseases accurately and interpretably is critical, yet it remains challenging in real-world clinical settings. Existing AI approaches for clinical diagnosis often lack transparency, structured reasoning, and deployability.
- **tags** #adaptive #diagnosis #difficulty #multi-agent #preprint #rag #role-play #verify

### S225. HealthLoopQA: A Context-Aware Question Answering Benchmark for Interpreting Wearable Monitoring Data in Diabetes Care

- **ID** `R02905` · **年份** 2026 · **发表于** NR · **arXiv** 2609.06976
- **文件** `documents/arXiv_2609.06976.pdf` · **文本** `extraction/text/arXiv_2609.06976.txt`
- **链接** https://arxiv.org/abs/2609.06976
- **内容** As medical wearables become integrated into daily chronic disease care, effectively interpreting longitudinal monitoring data is essential for patients and clinicians to understand health trends, detect safety-critical events, and make informed decisions.
- **tags** #benchmark #diagnosis #preprint #role-play #safety #verify

### S226. Sparse Multi-Stage Expert-Agent Routing for Complex Clinical Reasoning

- **ID** `R02912` · **年份** 2026 · **发表于** NR · **arXiv** 2608.21948
- **文件** `documents/arXiv_2608.21948.pdf` · **文本** `extraction/text/arXiv_2608.21948.txt`
- **链接** https://arxiv.org/abs/2608.21948
- **内容** Complex clinical reasoning requires models to update diagnostic hypotheses as new evidence emerges and to coordinate different medical specialities under limited consultation resources.
- **tags** #adaptive #benchmark #cost #diagnosis #multi-agent #preprint #rag #role-play #verify

### S227. Retrieval-augmented multi-agent framework for evidence-centric medical reasoning

- **ID** `R02933` · **年份** 2026 · **发表于** Scientific Reports · **DOI** 10.1038/s41598-026-72525-8
- **文件** `documents/DOI_10_1038_s41598_026_72525_8.pdf` · **文本** `extraction/text/DOI_10_1038_s41598_026_72525_8.txt`
- **链接** https://doi.org/10.1038/s41598-026-72525-8
- **内容** Although large language models have shown great promise in the medical domain, they still face challenges in complex medical reasoning tasks, including hallucinations and inconsistent reasoning.
- **tags** #adaptive #benchmark #multi-agent #rag #safety #small-model

### S228. MyMentorLLM: A psychotherapy GenAI environment with multimodal voice/text patients, trainees and experts for deliberate practice

- **ID** `R02967` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.25667
- **文件** `documents/arXiv_2607.25667.pdf` · **文本** `extraction/text/arXiv_2607.25667.txt`
- **链接** https://arxiv.org/abs/2607.25667
- **内容** Psychotherapists need repeated training and supervision; however, scalability is problematic. We present MyMentorLLM, a multimodal voice- and text-based deliberate-practice environment with 2,100 complete Cognitive Behavioural Therapy (CBT) sessions.
- **tags** #adaptive #benchmark #diagnosis #preprint #role-play

### S229. Unsolvability Ceiling in Multi-LLM Routing: An Empirical Study of Evaluation Artifacts

- **ID** `R02976` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.07395
- **文件** `documents/arXiv_2605.07395.pdf` · **文本** `extraction/text/arXiv_2605.07395.txt`
- **链接** https://arxiv.org/abs/2605.07395
- **内容** Efficient routing across multiple LLMs enables cost-quality tradeoffs by directing queries to the cheapest capable model. Prior work attributes routing headroom to an "unsolvability ceiling", queries no model in the pool can solve.
- **tags** #adaptive #benchmark #cost #medqa #mmlu #multi-agent #preprint #safety

### S230. EMR: Self-Evolving Medical Multi-Agent System via Experience Mining and Reuse

- **ID** `R02993` · **年份** 2026 · **发表于** NR · **arXiv** 2609.15161
- **文件** `documents/arXiv_2609.15161.pdf` · **文本** `extraction/text/arXiv_2609.15161.txt`
- **链接** https://arxiv.org/abs/2609.15161
- **内容** Large language model (LLM) driven multi-agent systems have shown promise in complex clinical reasoning, yet existing approaches rely on static strategies and lack persistent clinical memory, preventing self-evolving from prior diagnostic successes and failures.
- **tags** #benchmark #diagnosis #multi-agent #preprint #role-play #verify

### S231. Safety and accuracy follow different scaling laws in clinical large language models

- **ID** `R03000` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.04039
- **文件** `documents/arXiv_2605.04039.pdf` · **文本** `extraction/text/arXiv_2605.04039.txt`
- **链接** https://arxiv.org/abs/2605.04039
- **内容** Clinical LLMs are often scaled by increasing model size, context length, retrieval complexity, or inference-time compute, with the implicit expectation that higher accuracy implies safer behavior.
- **tags** #benchmark #cost #difficulty #preprint #rag #safety

### S232. PACT: Learning Diverse Diagnostic Strategies via Privileged Synthesis and Branch Consensus

- **ID** `R03002` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.08938
- **文件** `documents/arXiv_2606.08938.pdf` · **文本** `extraction/text/arXiv_2606.08938.txt`
- **链接** https://arxiv.org/abs/2606.08938
- **内容** Clinical diagnosis requires flexible use of multiple reasoning paradigms under incomplete patient information.
- **tags** #adaptive #benchmark #diagnosis #difficulty #ensemble #preprint

### S233. Are Diversity Metrics Measuring Diversity? A Capability-Controlled Audit of Majority-Vote Gain in LLM Ensembles

- **ID** `R03017` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.20768
- **文件** `documents/arXiv_2607.20768.pdf` · **文本** `extraction/text/arXiv_2607.20768.txt`
- **链接** https://arxiv.org/abs/2607.20768
- **内容** Majority voting over LLMs is widely assumed to benefit from diversity, and diversity measures are used to choose which models to combine.
- **tags** #ensemble #mmlu #preprint

### S234. LEMON: Learning Executable Multi-Agent Orchestration via Counterfactual Reinforcement Learning

- **ID** `R03070` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.14483
- **文件** `documents/arXiv_2605.14483.pdf` · **文本** `extraction/text/arXiv_2605.14483.txt`
- **链接** https://arxiv.org/abs/2605.14483
- **内容** Large language models (LLMs) have become a strong foundation for multi-agent systems, but their effectiveness depends heavily on orchestration design.
- **tags** #benchmark #cost #mmlu #multi-agent #preprint

### S235. A safety-oriented hypothetico-deductive framework for AI-assisted differential diagnosis

- **ID** `R03076` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.08038
- **文件** `documents/arXiv_2607.08038.pdf` · **文本** `extraction/text/arXiv_2607.08038.txt`
- **链接** https://arxiv.org/abs/2607.08038
- **内容** Diagnostic error is a major threat to patient safety, yet current large language model (LLM) systems often treat diagnosis as a one-shot prediction task, lacking safeguards against missed high-risk alternatives or rigorous verification of their reasoning.
- **tags** #benchmark #diagnosis #preprint #rag #safety #verify

### S236. LungCURE: Benchmarking Multimodal Real-World Clinical Reasoning for Precision Lung Cancer Diagnosis and Treatment

- **ID** `R03077` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.06925
- **文件** `documents/arXiv_2604.06925.pdf` · **文本** `extraction/text/arXiv_2604.06925.txt`
- **链接** https://arxiv.org/abs/2604.06925
- **内容** Lung cancer clinical decision support demands precise reasoning across complex, multi-stage oncological workflows. Existing multimodal large language models (MLLMs) fail to handle guideline-constrained staging and treatment reasoning.
- **tags** #benchmark #diagnosis #multi-agent #preprint #verify

### S237. When KV Cache Reuse Fails in Multi-Agent Systems: Cross-Candidate Interaction is Crucial for LLM Judges

- **ID** `R03081` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2601.08343
- **文件** `documents/arXiv_2601.08343.pdf` · **文本** `extraction/text/arXiv_2601.08343.txt`
- **链接** https://arxiv.org/abs/2601.08343
- **内容** Multi-agent LLM systems routinely generate multiple candidate responses that are aggregated by an LLM judge.
- **tags** #cost #diagnosis #ensemble #mmlu #multi-agent #safety

### S238. MTDiag: A Multi-Turn Diagnostic Dataset Towards Clinically Meaningful LLM Evaluation

- **ID** `R03095` · **年份** 2026 · **发表于** SIGDIAL Conferences · **arXiv** 2608.25085
- **文件** `documents/arXiv_2608.25085.pdf` · **文本** `extraction/text/arXiv_2608.25085.txt`
- **链接** https://arxiv.org/abs/2608.25085
- **内容** Clinical diagnosis is fundamentally interactive and incremental, yet the dominant paradigm for evaluating Large Language Models (LLMs) in medicine remains static QA benchmarks or template-based dialogues.
- **tags** #adaptive #benchmark #diagnosis #small-model

### S239. BIT.UA-AAUBS at ArchEHR-QA 2026: Evaluating Open-Source and Proprietary LLMs via Prompting in Low-Resource QA

- **ID** `R03096` · **年份** 2026 · **发表于** Proceedings of the Language Resources and Evaluation Conference · **DOI** 10.63317/4xzogwhepa32 · **arXiv** 2605.03618
- **文件** `documents/arXiv_2605.03618.pdf` · **文本** `extraction/text/arXiv_2605.03618.txt`
- **链接** https://doi.org/10.63317/4xzogwhepa32
- **内容** This paper presents the joint participation of the BIT.UA and AAUBS groups in the ArchEHR-QA 2026 shared task, which focuses on clinical question answering and evidence grounding in a low-resource setting.
- **tags** #benchmark #ensemble #small-model

### S240. Med-HEAL: Analyzing and Mitigating Hallucinations in Medical LLMs with Hallucination-Aware In-Context Learning

- **ID** `R03111` · **年份** 2026 · **发表于** Proceedings of the 17th ACM International Conference on Bioinformatics, Computational Biology and Health Informatics · **DOI** 10.1145/3807503.3819453 · **arXiv** 2606.01301
- **文件** `documents/arXiv_2606.01301.pdf` · **文本** `extraction/text/arXiv_2606.01301.txt`
- **链接** https://doi.org/10.1145/3807503.3819453
- **内容** Hallucinations in medical large language models (LLMs) pose serious risks for clinical decision support, particularly when models must reason over complex electronic health records (EHRs).
- **tags** #benchmark #rag #safety #small-model

### S241. ClinEnv: An Interactive Multi-Stage Long Horizon EHR Environment for Agents

- **ID** `R03160` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.02568
- **文件** `documents/arXiv_2606.02568.pdf` · **文本** `extraction/text/arXiv_2606.02568.txt`
- **链接** https://arxiv.org/abs/2606.02568
- **内容** Clinical practice is not the selection of an answer from enumerated options: a physician gathers heterogeneous information incrementally and commits to sequential, irreversible decisions under uncertainty.
- **tags** #benchmark #diagnosis #difficulty #preprint

### S242. AgentFactory: Towards Automated Agentic System Design and Optimization

- **ID** `R03167` · **年份** 2026 · **发表于** Lecture Notes in Computer Science PRICAI 2025: Trends in Artificial Intelligence · **DOI** 10.1007/978-981-95-7078-2_10 · **arXiv** 2609.01045
- **文件** `documents/arXiv_2609.01045.pdf` · **文本** `extraction/text/arXiv_2609.01045.txt`
- **链接** https://doi.org/10.1007/978-981-95-7078-2_10
- **内容** Large Language Models (LLMs) have demonstrated remarkable capabilities as powerful components in agentic systems, enabling sophisticated reasoning and complex task execution.
- **tags** #benchmark #cost #medqa #rag

### S243. Same Question, Different Answer? Measuring and Mitigating Prompt Privilege for Equitable AI Access

- **ID** `R03188` · **年份** 2026 · **发表于** NR · **arXiv** 2608.08942
- **文件** `documents/arXiv_2608.08942.pdf` · **文本** `extraction/text/arXiv_2608.08942.txt`
- **链接** https://arxiv.org/abs/2608.08942
- **内容** Large language models (LLMs) are increasingly integrated into healthcare, education, public services, and everyday decision making. They should provide comparable assistance regardless of a user's literacy, communication style, or prompt-engineering expertise.
- **tags** #benchmark #debate #medqa #preprint

### S244. Doctorina MedBench: A Dialogue-Based Benchmark and Evaluation Framework for Agent-Based Medical AI

- **ID** `R03218` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.25821
- **文件** `documents/arXiv_2603.25821.pdf` · **文本** `extraction/text/arXiv_2603.25821.txt`
- **链接** https://arxiv.org/abs/2603.25821
- **内容** We present Doctorina MedBench, an evaluation framework for agent-based medical AI based on the simulation of physician-patient interactions.
- **tags** #benchmark #diagnosis #preprint #safety #verify

### S245. MedEvoEval: Evaluating Continual Evolution of Doctor Agents through Simulated Clinical Episodes

- **ID** `R03227` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.28900
- **文件** `documents/arXiv_2606.28900.pdf` · **文本** `extraction/text/arXiv_2606.28900.txt`
- **链接** https://arxiv.org/abs/2606.28900
- **内容** Doctor agents are moving beyond single-turn answer generation toward evolving clinical decision systems.
- **tags** #benchmark #cost #diagnosis #preprint #rag #role-play

### S246. Med-SRAF: A Multi-Agent Framework for Medical Reasoning via Semantic Routing and Agentic Fusion

- **ID** `R03236` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.1895
- **文件** `documents/ACL_2026.findings-acl.1895.pdf` · **文本** `extraction/text/ACL_2026.findings-acl.1895.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.1895
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #adaptive #multi-agent

### S247. Process Reward Agents for Steering Knowledge-Intensive Reasoning

- **ID** `R03281` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.09482
- **文件** `documents/arXiv_2604.09482.pdf` · **文本** `extraction/text/arXiv_2604.09482.txt`
- **链接** https://arxiv.org/abs/2604.09482
- **内容** Reasoning in knowledge-intensive domains remains challenging as intermediate steps are often not locally verifiable: unlike math or code, evaluating step correctness may require synthesizing clues across large external knowledge sources.
- **tags** #adaptive #benchmark #medqa #preprint #rag #small-model #verify

### S248. MedCache: Efficient and Temporally Valid Memory for Longitudinal Clinical Agents

- **ID** `R03285` · **年份** 2026 · **发表于** NR · **arXiv** 2608.29528
- **文件** `documents/arXiv_2608.29528.pdf` · **文本** `extraction/text/arXiv_2608.29528.txt`
- **链接** https://arxiv.org/abs/2608.29528
- **内容** Longitudinal clinical agents must maintain an evolving patient state from evidence distributed across visits, time points, and specialties. However, how agent memory should be designed for this setting remains unclear.
- **tags** #adaptive #benchmark #cost #ensemble #multi-agent #preprint #rag #role-play

### S249. BioInsight: Multi-Agent Orchestration for Interactive Biomedical Knowledge Discovery

- **ID** `R03298` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.20997
- **文件** `documents/arXiv_2606.20997.pdf` · **文本** `extraction/text/arXiv_2606.20997.txt`
- **链接** https://arxiv.org/abs/2606.20997
- **内容** Biomedical deep-research systems increasingly retrieve and synthesize scientific evidence, but their outputs typically collapse heterogeneous evidence into static text, making provenance difficult to inspect and reuse.
- **tags** #benchmark #difficulty #multi-agent #preprint

### S250. DEEPMED: Building a Medical DeepResearch Agent via Multi-hop Med-Search Data and Turn-Controlled Agentic Training & Inference

- **ID** `R03332` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2601.18496
- **文件** `documents/arXiv_2601.18496.pdf` · **文本** `extraction/text/arXiv_2601.18496.txt`
- **链接** https://arxiv.org/abs/2601.18496
- **内容** Medical reasoning models remain constrained by parametric knowledge and are thus susceptible to forgetting and hallucinations.
- **tags** #benchmark #difficulty #rag #safety #tools #verify

### S251. MedRoute: RL-Based Dynamic Specialist Routing in Multi-Agent Medical Diagnosis

- **ID** `R03333` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.06180
- **文件** `documents/arXiv_2604.06180.pdf` · **文本** `extraction/text/arXiv_2604.06180.txt`
- **链接** https://arxiv.org/abs/2604.06180
- **内容** Medical diagnosis using Large Multimodal Models (LMMs) has gained increasing attention due to capability of these models in providing precise diagnoses. These models generally combine medical questions with visual inputs to generate diagnoses or treatments.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #preprint #role-play

### S252. Baichuan-M4: A Clinical-Grade Medical Agent System for Continuous Care

- **ID** `R03355` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.08982
- **文件** `documents/arXiv_2606.08982.pdf` · **文本** `extraction/text/arXiv_2606.08982.txt`
- **链接** https://arxiv.org/abs/2606.08982
- **内容** Baichuan-M4 is Baichuan Intelligence's clinical-grade medical large model, designed for continuous care rather than single-turn medical question answering.
- **tags** #adaptive #benchmark #multi-agent #preprint #rag #safety #tools

### S253. An Agentic Multimodal Framework for Reliable Medical Reasoning under Privacy Constraints

- **ID** `R03373` · **年份** 2026 · **发表于** Proceedings of the 4th International Conference on Image, Algorithms, and Artificial Intelligence, ICIAAI 2026, 22-24 May 2026, Singapore, Singapore · **DOI** 10.4108/eai.22-5-2026.2365100
- **文件** `documents/DOI_10_4108_eai_22_5_2026_2365100.pdf` · **文本** `extraction/text/DOI_10_4108_eai_22_5_2026_2365100.txt`
- **链接** https://doi.org/10.4108/eai.22-5-2026.2365100
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S254. EHRNavigator: A Multi-Agent System for Patient-Level Clinical Question Answering over Heterogeneous Electronic Health Records

- **ID** `R03386` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.10020
- **文件** `documents/arXiv_2601.10020.pdf` · **文本** `extraction/text/arXiv_2601.10020.txt`
- **链接** https://arxiv.org/abs/2601.10020
- **内容** Clinical decision-making increasingly relies on timely and context-aware access to patient information within Electronic Health Records (EHRs), yet most existing natural language question-answering (QA) systems are evaluated solely on benchmark datasets, limiting their practical relevance.
- **tags** #adaptive #benchmark #cost #multi-agent #preprint

### S255. The 3–5 agent optimum: convergent empirical evidence from medical diagnosis benchmarks and formal reasoning tasks

- **ID** `R03426` · **年份** 2026 · **发表于** Матеріали Міжнародної науково-практичної конференції “Актуальні проблеми та перспективи розвитку науки та освіти” · **DOI** 10.64076/ihrc260522.05
- **文件** `documents/DOI_10_64076_ihrc260522_05.pdf` · **文本** `extraction/text/DOI_10_64076_ihrc260522_05.txt`
- **链接** https://doi.org/10.64076/ihrc260522.05
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #diagnosis

### S256. CAREAgent: Clinical Agent with Structured Reasoning and Tool-Integrated for Order Generation

- **ID** `R03480` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.01094
- **文件** `documents/arXiv_2606.01094.pdf` · **文本** `extraction/text/arXiv_2606.01094.txt`
- **链接** https://arxiv.org/abs/2606.01094
- **内容** Clinical order generation serves as a critical bridge between clinical decision-making and real-world practice, translating medical decisions into concrete and executable orders.
- **tags** #benchmark #multi-agent #preprint #tools #verify

### S257. Mind the Tool Failures: Achieving Synergistic Tool Gains for Medical Agents

- **ID** `R03504` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.26691
- **文件** `documents/arXiv_2605.26691.pdf` · **文本** `extraction/text/arXiv_2605.26691.txt`
- **链接** https://arxiv.org/abs/2605.26691
- **内容** Medical AI agents increasingly use external tools for diagnosis, treatment recommendation, and evidence retrieval, yet most existing approaches assume that task-appropriate tools are reliable within their intended scope.
- **tags** #benchmark #diagnosis #preprint #rag #safety #tools

### S258. ORCH: many analyses, one merge-a deterministic multi-agent orchestrator for discrete-choice reasoning with EMA-guided routing

- **ID** `R03533` · **年份** 2026 · **发表于** NR · **DOI** 10.3389/frai.2026.1748735 · **arXiv** 2602.01797
- **文件** `documents/arXiv_2602.01797.pdf` · **文本** `extraction/text/arXiv_2602.01797.txt`
- **链接** https://doi.org/10.3389/frai.2026.1748735
- **内容** Recent advances in large-scale language models (LLMs) have made multi-agent architectures attractive for challenging reasoning tasks.
- **tags** #adaptive #benchmark #cost #difficulty #ensemble #mmlu #multi-agent #preprint

### S259. DoctorAgent-RL: A Multi-Agent Collaborative Reinforcement Learning System for Multi-Turn Clinical Dialogue

- **ID** `R03556` · **年份** 2026 · **发表于** ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · **DOI** 10.1109/icassp55912.2026.11460976
- **文件** `documents/DOI_10_1109_icassp55912_2026_11460976.pdf` · **文本** `extraction/text/DOI_10_1109_icassp55912_2026_11460976.txt`
- **链接** https://doi.org/10.1109/icassp55912.2026.11460976
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #rag

### S260. MIRAGE: Scaling Test-Time Inference with Parallel Graph-Retrieval-Augmented Reasoning Chains

- **ID** `R03976` · **年份** 2026 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i40.40673
- **文件** `documents/DOI_10_1609_aaai_v40i40_40673.pdf` · **文本** `extraction/text/DOI_10_1609_aaai_v40i40_40673.txt`
- **链接** https://doi.org/10.1609/aaai.v40i40.40673
- **内容** Large reasoning models (LRMs) have shown significant progress in test-time scaling through chain-of-thought prompting.
- **tags** #adaptive #benchmark #rag #verify

### S261. RareAgents: Autonomous Multi-disciplinary Team for Rare Disease Diagnosis and Treatment

- **ID** `R03979` · **年份** 2026 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i1.36969
- **文件** `documents/DOI_10_1609_aaai_v40i1_36969.pdf` · **文本** `extraction/text/DOI_10_1609_aaai_v40i1_36969.txt`
- **链接** https://doi.org/10.1609/aaai.v40i1.36969
- **内容** Rare diseases, despite their low individual incidence, collectively impact around 300 million people worldwide due to the vast number of diseases.
- **tags** #diagnosis #rag #role-play #small-model #tools

### S262. MedS³: Towards Medical Slow Thinking with Self-Evolved Soft Dual-sided Process Supervision

- **ID** `R04114` · **年份** 2026 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i37.40395
- **文件** `documents/DOI_10_1609_aaai_v40i37_40395.pdf` · **文本** `extraction/text/DOI_10_1609_aaai_v40i37_40395.txt`
- **链接** https://doi.org/10.1609/aaai.v40i37.40395
- **内容** Medical language models face critical barriers to real-world clinical reasoning applications.
- **tags** #adaptive #benchmark #cost #rag #verify

### S263. OpenMAS-GCom. A Diagnostic Benchmark for Graph-enhanced Multi-Agent Systems

- **ID** `R04670` · **年份** 2026 · **发表于** NR · **arXiv** 2609.21527
- **文件** `documents/arXiv_2609.21527.pdf` · **文本** `extraction/text/arXiv_2609.21527.txt`
- **链接** https://arxiv.org/abs/2609.21527
- **内容** Graph-enhanced multi-agent systems (G-MAS) coordinate large language model agents through communication graphs and role assignments, which determine how agents exchange information and divide responsibilities.
- **tags** #benchmark #cost #diagnosis #difficulty #multi-agent #preprint #role-play #verify

### S264. Auditing and Mitigating Privacy Leakage in Cloud-Edge Collaborative Decoding

- **ID** `R04673` · **年份** 2026 · **发表于** NR · **arXiv** 2608.29111
- **文件** `documents/arXiv_2608.29111.pdf` · **文本** `extraction/text/arXiv_2608.29111.txt`
- **链接** https://arxiv.org/abs/2608.29111
- **内容** Applications such as personalized assistance and proprietary document analysis require large language models (LLMs) to generate outputs from private data.
- **tags** #adaptive #benchmark #cost #preprint #role-play #safety #small-model

### S265. One Model, Many Minds: Unlocking Multi-Agent Synergy in a Single Agent via Mixture of Roles

- **ID** `R04675` · **年份** 2026 · **发表于** NR · **arXiv** 2608.27338
- **文件** `documents/arXiv_2608.27338.pdf` · **文本** `extraction/text/arXiv_2608.27338.txt`
- **链接** https://arxiv.org/abs/2608.27338
- **内容** Specializing Large Language Models (LLMs) toward distinct abilities underpins successes ranging from personalized assistants to multi-agent systems (MAS).
- **tags** #adaptive #benchmark #cost #multi-agent #preprint #rag #role-play

### S266. An interoperable research agent network for scientific discovery

- **ID** `R04680` · **年份** 2026 · **发表于** bioRxiv · **DOI** 10.64898/2026.08.13.744542
- **文件** `documents/DOI_10_64898_2026_08_13_744542.pdf` · **文本** `extraction/text/DOI_10_64898_2026_08_13_744542.txt`
- **链接** https://doi.org/10.64898/2026.08.13.744542
- **内容** Recent advances in agentic systems have enabled the autonomous execution of research tasks across scientific domains.
- **tags** #benchmark #difficulty #multi-agent #preprint #rag

### S267. A decodability criterion predicts when hidden-state selection beats majority voting in large language models

- **ID** `R04681` · **年份** 2026 · **发表于** NR · **arXiv** 2608.17124
- **文件** `documents/arXiv_2608.17124.pdf` · **文本** `extraction/text/arXiv_2608.17124.txt`
- **链接** https://arxiv.org/abs/2608.17124
- **内容** Combining the answers a large language model (LLM) samples for a question into one decision is a test-time information fusion problem, usually solved by majority voting.
- **tags** #adaptive #benchmark #cost #difficulty #ensemble #preprint

### S268. StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems

- **ID** `R04682` · **年份** 2026 · **发表于** NR · **arXiv** 2608.13317
- **文件** `documents/arXiv_2608.13317.pdf` · **文本** `extraction/text/arXiv_2608.13317.txt`
- **链接** https://arxiv.org/abs/2608.13317
- **内容** Large language model based multi-agent systems usually communicate in text, i.e., using discrete tokens. However, text introduces a discrete bottleneck.
- **tags** #benchmark #cost #multi-agent #preprint

### S269. Shared Prefixes, Better Credit: Adaptive Routing for Multi-Agent Reasoning

- **ID** `R04685` · **年份** 2026 · **发表于** NR · **arXiv** 2608.02291
- **文件** `documents/arXiv_2608.02291.pdf` · **文本** `extraction/text/arXiv_2608.02291.txt`
- **链接** https://arxiv.org/abs/2608.02291
- **内容** Multi-agent reasoning (MAR) improves reasoning reliability through iterative solution exchange and refinement.
- **tags** #adaptive #benchmark #cost #multi-agent #preprint #verify

### S270. Before Agents Speak: Pre-hoc Failure Risk Inference in Multi-Agent Systems

- **ID** `R04687` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.26836
- **文件** `documents/arXiv_2607.26836.pdf` · **文本** `extraction/text/arXiv_2607.26836.txt`
- **链接** https://arxiv.org/abs/2607.26836
- **内容** LLM-based multi-agent systems (MAS) have exhibited remarkable capabilities in collaborative reasoning and decision-making, yet their interconnected communications introduce new systemic risk: localized hallucinations can propagate along agent communication chain, amplify through interactions, and ultimately trigger cascading failures.
- **tags** #diagnosis #multi-agent #preprint #rag #safety

### S271. Can We Trust LLM's Logic? Quantifying Uncertainty, Coherence, and Robustness via a Graph-Based Framework

- **ID** `R04692` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.08017
- **文件** `documents/arXiv_2607.08017.pdf` · **文本** `extraction/text/arXiv_2607.08017.txt`
- **链接** https://arxiv.org/abs/2607.08017
- **内容** Large-Language Models (LLMs) can be prone to flawed and unfaithful reasoning that decoding strategies like Self-Consistency (SC) fail to detect as they evaluate only final-answer agreement while ignoring the logical validity of intermediate steps.
- **tags** #benchmark #debate #ensemble #preprint #safety

### S272. MedCalc-Pro: Solving Complex Medical Calculations with LLM Agents

- **ID** `R04694` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.02879
- **文件** `documents/arXiv_2607.02879.pdf` · **文本** `extraction/text/arXiv_2607.02879.txt`
- **链接** https://arxiv.org/abs/2607.02879
- **内容** Current benchmarks for evaluating large language models (LLMs) in medical calculation are largely based on simplified settings, where each patient case corresponds to a single calculator and the required tool is explicitly specified in the query.
- **tags** #benchmark #preprint #tools

### S273. When are likely answers right? On Sequence Probability and Correctness in LLMs

- **ID** `R04697` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.27359
- **文件** `documents/arXiv_2606.27359.pdf` · **文本** `extraction/text/arXiv_2606.27359.txt`
- **链接** https://arxiv.org/abs/2606.27359
- **内容** Many decoding methods for large language models can be understood as shifting probability mass toward outputs that are more likely under the model, either locally at the token level or globally at the sequence level.
- **tags** #benchmark #cost #preprint #verify

### S274. MedGuards: Multi-Agent System for Reliable Medical Error Detection and Correction

- **ID** `R04698` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.25651
- **文件** `documents/arXiv_2606.25651.pdf` · **文本** `extraction/text/arXiv_2606.25651.txt`
- **链接** https://arxiv.org/abs/2606.25651
- **内容** As Large Language Models (LLMs) are increasingly deployed in healthcare settings, accurate error detection and correction in generated or existing text becomes critical, as even minor mistakes can pose risks to patient safety.
- **tags** #benchmark #multi-agent #preprint #safety #verify

### S275. ReM-MoA: Reasoning Memory Sustains Mixture-of-Agents Scaling

- **ID** `R04699` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.24437
- **文件** `documents/arXiv_2606.24437.pdf` · **文本** `extraction/text/arXiv_2606.24437.txt`
- **链接** https://arxiv.org/abs/2606.24437
- **内容** Mixture-of-Agents (MoA) architectures improve inference-time scaling by organizing multiple LLM agents into layered reasoning pipelines.
- **tags** #adaptive #benchmark #multi-agent #preprint

### S276. The Consistency Dilemma in LLMs: Generator-Evaluator Agreement and Vulnerability to Mistakes

- **ID** `R04701` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.30653
- **文件** `documents/arXiv_2606.30653.pdf` · **文本** `extraction/text/arXiv_2606.30653.txt`
- **链接** https://arxiv.org/abs/2606.30653
- **内容** Large language models are increasingly deployed in agentic pipelines that depend on the model evaluating its own outputs without external verification.
- **tags** #benchmark #preprint #verify

### S277. Closing the Loop on Latent Reasoning via Test-Time Reconstruction

- **ID** `R04703` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2606.06252
- **文件** `documents/arXiv_2606.06252.pdf` · **文本** `extraction/text/arXiv_2606.06252.txt`
- **链接** https://arxiv.org/abs/2606.06252
- **内容** Recent work moves intermediate reasoning from natural-language traces into latent or cache-level representations to reduce token overhead and avoid a discrete communication bottleneck.
- **tags** #benchmark #cost #difficulty #preprint #small-model

### S278. Collaborative Disagreement Resolution for Scalable Oversight

- **ID** `R04704` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2607.01251
- **文件** `documents/arXiv_2607.01251.pdf` · **文本** `extraction/text/arXiv_2607.01251.txt`
- **链接** https://arxiv.org/abs/2607.01251
- **内容** Debate, where AI agents argue opposing positions, has emerged as a key approach to scalable oversight. However, debate faces a fundamental tension: models are incentivized to be persuasive to the judge, which may not always align with epistemic honesty.
- **tags** #debate #preprint #rag

### S279. HyLaT: Efficient Multi-Agent Communication via Hybrid Latent-Text Protocol

- **ID** `R04707` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.25421
- **文件** `documents/arXiv_2605.25421.pdf` · **文本** `extraction/text/arXiv_2605.25421.txt`
- **链接** https://arxiv.org/abs/2605.25421
- **内容** Communication protocol design is a central challenge in large language model-based multi-agent systems.
- **tags** #cost #multi-agent #preprint #verify

### S280. PPAI: Enabling Personalized LLM Agent Interoperability for Collaborative Edge Intelligence

- **ID** `R04709` · **年份** 2026 · **发表于** IEEE Conference on Computer Communications · **DOI** 10.1109/infocom59046.2026.11571683 · **arXiv** 2605.18067
- **文件** `documents/arXiv_2605.18067.pdf` · **文本** `extraction/text/arXiv_2605.18067.txt`
- **链接** https://doi.org/10.1109/infocom59046.2026.11571683
- **内容** Deploying large language model (LLM) on edge device enables personalized LLM agents for various users.
- **tags** #cost #multi-agent #rag #role-play

### S281. SkillFlow: Flow-Driven Recursive Skill Evolution for Agentic Orchestration

- **ID** `R04714` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.14089
- **文件** `documents/arXiv_2605.14089.pdf` · **文本** `extraction/text/arXiv_2605.14089.txt`
- **链接** https://arxiv.org/abs/2605.14089
- **内容** In recent years, a variety of powerful LLM-based agentic systems have been applied to automate complex tasks through task orchestration.
- **tags** #adaptive #cost #diagnosis #preprint

### S282. RadLite: Multi-Task LoRA Fine-Tuning of Small Language Models for CPU-Deployable Radiology AI

- **ID** `R04719` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.00421
- **文件** `documents/arXiv_2605.00421.pdf` · **文本** `extraction/text/arXiv_2605.00421.txt`
- **链接** https://arxiv.org/abs/2605.00421
- **内容** Large language models (LLMs) show promise in radiology but their deployment is limited by computational requirements that preclude use in resource-constrained clinical environments.
- **tags** #benchmark #cost #ensemble #preprint #small-model

### S283. Learning to Seek Help: Dynamic Collaboration Between Small and Large Language Models

- **ID** `R04724` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.17827
- **文件** `documents/arXiv_2604.17827.pdf` · **文本** `extraction/text/arXiv_2604.17827.txt`
- **链接** https://arxiv.org/abs/2604.17827
- **内容** Large language models (LLMs) offer strong capabilities but raise cost and privacy concerns, whereas small language models (SLMs) facilitate efficient and private local inference yet suffer from limited capacity.
- **tags** #adaptive #benchmark #cost #preprint #small-model #tools

### S284. When Less Latent Leads to Better Relay: Information-Preserving Compression for Latent Multi-Agent LLM Collaboration

- **ID** `R04725` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.13349
- **文件** `documents/arXiv_2604.13349.pdf` · **文本** `extraction/text/arXiv_2604.13349.txt`
- **链接** https://arxiv.org/abs/2604.13349
- **内容** Multi-agent LLM systems are moving beyond discrete-token messages toward richer relays that preserve internal state. Recent work such as LatentMAS transmits full key-value (KV) caches between agents but pays a high memory and communication cost.
- **tags** #benchmark #cost #multi-agent #preprint

### S285. Open, Reliable, and Collective: A Community-Driven Framework for Tool-Using AI Agents

- **ID** `R04728` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.00137
- **文件** `documents/arXiv_2604.00137.pdf` · **文本** `extraction/text/arXiv_2604.00137.txt`
- **链接** https://arxiv.org/abs/2604.00137
- **内容** Tool-integrated LLMs retrieve information, perform computations, and take real-world actions, but their reliability depends on both tool-use accuracy and intrinsic tool accuracy, including tool correctness, stability, and safety.
- **tags** #benchmark #preprint #safety #tools

### S286. Belief-Driven Multi-Agent Collaboration via Approximate Perfect Bayesian Equilibrium for Social Simulation

- **ID** `R04731` · **年份** 2026 · **发表于** The Web Conference · **DOI** 10.1145/3774904.3792976 · **arXiv** 2603.24973
- **文件** `documents/arXiv_2603.24973.pdf` · **文本** `extraction/text/arXiv_2603.24973.txt`
- **链接** https://doi.org/10.1145/3774904.3792976
- **内容** High-fidelity social simulation is pivotal for addressing complex Web societal challenges, yet it demands agents capable of authentically replicating the dynamic spectrum of human interaction.
- **tags** #adaptive #debate #multi-agent #verify

### S287. Graph of States: Solving Abductive Tasks with Large Language Models

- **ID** `R04732` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.21250
- **文件** `documents/arXiv_2603.21250.pdf` · **文本** `extraction/text/arXiv_2603.21250.txt`
- **链接** https://arxiv.org/abs/2603.21250
- **内容** Logical reasoning encompasses deduction, induction, and abduction. However, while Large Language Models (LLMs) have effectively mastered the former two, abductive reasoning remains significantly underexplored.
- **tags** #adaptive #benchmark #multi-agent #preprint

### S288. Breaking the Martingale Curse: Multi-Agent Debate via Asymmetric Cognitive Potential Energy

- **ID** `R04738` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.06801
- **文件** `documents/arXiv_2603.06801.pdf` · **文本** `extraction/text/arXiv_2603.06801.txt`
- **链接** https://arxiv.org/abs/2603.06801
- **内容** Multi-Agent Debate (MAD) has emerged as a promising paradigm for enhancing large language model reasoning. However, recent work reveals a limitation:standard MAD cannot improve belief correctness beyond majority voting; we refer to this as the Martingale Curse.
- **tags** #benchmark #debate #ensemble #multi-agent #preprint #safety

### S289. Information-Theoretic Privacy Control for Sequential Multi-Agent LLM Systems

- **ID** `R04743` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2603.05520
- **文件** `documents/arXiv_2603.05520.pdf` · **文本** `extraction/text/arXiv_2603.05520.txt`
- **链接** https://arxiv.org/abs/2603.05520
- **内容** Sequential multi-agent large language model (LLM) systems are increasingly deployed in sensitive domains such as healthcare, finance, and enterprise decision-making, where multiple specialized agents collaboratively process a single user request.
- **tags** #adaptive #benchmark #multi-agent #preprint

### S290. Learning to Configure Agentic AI Systems

- **ID** `R04744` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.11574
- **文件** `documents/arXiv_2602.11574.pdf` · **文本** `extraction/text/arXiv_2602.11574.txt`
- **链接** https://arxiv.org/abs/2602.11574
- **内容** Configuring LLM-based agent systems involves choosing workflows, tools, token budgets, and prompts from a large combinatorial design space, and is typically handled today by fixed templates or hand-tuned heuristics that apply the same configuration regardless of query difficulty, leading to brittle behavior and wasted compute.
- **tags** #adaptive #benchmark #cost #difficulty #preprint #rag #tools

### S291. Agent Primitives: Reusable Latent Building Blocks for Multi-Agent Systems

- **ID** `R04747` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.03695
- **文件** `documents/arXiv_2602.03695.pdf` · **文本** `extraction/text/arXiv_2602.03695.txt`
- **链接** https://arxiv.org/abs/2602.03695
- **内容** While existing multi-agent systems (MAS) can handle complex problems by enabling collaboration among multiple agents, they are often highly task-specific, relying on manually crafted agent roles and interaction prompts, which leads to increased architectural complexity and limited reusability across tasks.
- **tags** #cost #difficulty #multi-agent #preprint #rag

### S292. Symphony-Coord: Adaptive Routing for Multi-Agent LLM Systems

- **ID** `R04749` · **年份** 2026 · **发表于** NR · **arXiv** 2602.00966
- **文件** `documents/arXiv_2602.00966.pdf` · **文本** `extraction/text/arXiv_2602.00966.txt`
- **链接** https://arxiv.org/abs/2602.00966
- **内容** Multi-agent large language model systems can tackle complex multi-step tasks by decomposing work and coordinating specialized behaviors. However, current coordination mechanisms typically rely on statically assigned roles and centralized controllers.
- **tags** #adaptive #benchmark #cost #multi-agent #preprint #rag

### S293. MoCo: A One-Stop Shop for Model Collaboration Research

- **ID** `R04750` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.21257
- **文件** `documents/arXiv_2601.21257.pdf` · **文本** `extraction/text/arXiv_2601.21257.txt`
- **链接** https://arxiv.org/abs/2601.21257
- **内容** Advancing beyond single monolithic language models (LMs), recent research increasingly recognizes the importance of model collaboration, where multiple LMs collaborate, compose, and complement each other.
- **tags** #adaptive #benchmark #cost #preprint #rag #safety #tools

### S294. Strong Reasoning Isn't Enough: Evaluating Evidence Elicitation in Interactive Diagnosis

- **ID** `R04753` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2601.19773
- **文件** `documents/arXiv_2601.19773.pdf` · **文本** `extraction/text/arXiv_2601.19773.txt`
- **链接** https://arxiv.org/abs/2601.19773
- **内容** Interactive medical consultation requires an agent to proactively elicit missing clinical evidence under uncertainty. Yet existing evaluations largely remain static or outcome-centric, neglecting the evidence-gathering process.
- **tags** #benchmark #diagnosis #rag #verify

### S295. Sponge Tool Attack: Stealthy Denial-of-Efficiency against Tool-Augmented Agentic Reasoning

- **ID** `R04754` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.17566
- **文件** `documents/arXiv_2601.17566.pdf` · **文本** `extraction/text/arXiv_2601.17566.txt`
- **链接** https://arxiv.org/abs/2601.17566
- **内容** Enabling large language models (LLMs) to solve complex reasoning tasks is a key step toward artificial general intelligence.
- **tags** #cost #multi-agent #preprint #tools

### S296. LLMRouterBench: A Massive Benchmark and Unified Framework for LLM Routing

- **ID** `R04757` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2601.07206
- **文件** `documents/arXiv_2601.07206.pdf` · **文本** `extraction/text/arXiv_2601.07206.txt`
- **链接** https://arxiv.org/abs/2601.07206
- **内容** Large language model (LLM) routing assigns each query to the most suitable model from an ensemble. We introduce LLMRouterBench, a large-scale benchmark and unified framework for LLM routing.
- **tags** #adaptive #benchmark #cost #ensemble

### S297. Orchestrating Intelligence: Confidence-Aware Routing for Efficient Multi-Agent Collaboration across Multi-Scale Models

- **ID** `R04758` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.04861
- **文件** `documents/arXiv_2601.04861.pdf` · **文本** `extraction/text/arXiv_2601.04861.txt`
- **链接** https://arxiv.org/abs/2601.04861
- **内容** While multi-agent systems (MAS) have demonstrated superior performance over single-agent approaches in complex reasoning tasks, they often suffer from significant computational inefficiencies.
- **tags** #adaptive #cost #difficulty #multi-agent #preprint

### S298. Tool-MAD: A Multi-Agent Debate Framework for Fact Verification With Diverse Tool Augmentation and Adaptive Retrieval

- **ID** `R04759` · **年份** 2026 · **发表于** IEEE Access · **DOI** 10.1109/access.2026.3716053 · **arXiv** 2601.04742
- **文件** `documents/arXiv_2601.04742.pdf` · **文本** `extraction/text/arXiv_2601.04742.txt`
- **链接** https://doi.org/10.1109/access.2026.3716053
- **内容** Large Language Models (LLMs) often suffer from hallucinations and factual inaccuracies, particularly in complex reasoning and fact verification tasks.
- **tags** #adaptive #benchmark #debate #multi-agent #rag #safety #tools #verify

### S299. Batch-of-Thought: Cross-Instance Learning for Enhanced LLM Reasoning

- **ID** `R04761` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.02950
- **文件** `documents/arXiv_2601.02950.pdf` · **文本** `extraction/text/arXiv_2601.02950.txt`
- **链接** https://arxiv.org/abs/2601.02950
- **内容** Current Large Language Model reasoning systems process queries independently, discarding valuable cross-instance signals such as shared reasoning patterns and consistency constraints.
- **tags** #benchmark #cost #multi-agent #preprint

### S300. CoTrust: Privacy-Preserving Collaboration Between Large and Small Language Models in Trusted Execution Environments

- **ID** `R04867` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.1078
- **文件** `documents/ACL_2026.findings-acl.1078.pdf` · **文本** `extraction/text/ACL_2026.findings-acl.1078.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.1078
- **内容** ,
- **tags** #small-model

### S301. CondenseFlow: Scalable Latent Space Collaboration via Semantic Compression for Multi-Agent Systems

- **ID** `R04868` · **年份** 2026 · **发表于** Annual Meeting of the Association for Computational Linguistics · **DOI** 10.18653/v1/2026.findings-acl.669
- **文件** `documents/ACL_2026.findings-acl.669.pdf` · **文本** `extraction/text/ACL_2026.findings-acl.669.txt`
- **链接** https://doi.org/10.18653/v1/2026.findings-acl.669
- **内容** Full-state latent communication in LLM-based multi-agent systems offers richer semantics than text but suffers from memory overhead scaling linearly with collaboration rounds.
- **tags** #benchmark #cost #difficulty #multi-agent #rag

### S302. Unifying Temporal and Structural Credit Assignment in LLM-Based Multi-Agent Prompt Optimization

- **ID** `R04877` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.30227
- **文件** `documents/arXiv_2605.30227.pdf` · **文本** `extraction/text/arXiv_2605.30227.txt`
- **链接** https://arxiv.org/abs/2605.30227
- **内容** While Multi-Agent Systems (MAS) empower Large Language Models to tackle complex reasoning tasks through collaborative interaction, optimizing their dynamics remains a formidable challenge due to the discrete, non-differentiable nature of the computation graph and the sparsity of global supervisory signals.
- **tags** #adaptive #benchmark #cost #difficulty #ensemble #multi-agent #preprint #rag #safety #verify

### S303. AgentArk: Distilling Multi-Agent Intelligence into a Single LLM Agent

- **ID** `R04884` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.03955
- **文件** `documents/arXiv_2602.03955.pdf` · **文本** `extraction/text/arXiv_2602.03955.txt`
- **链接** https://arxiv.org/abs/2602.03955
- **内容** While large language model (LLM) multi-agent systems achieve superior reasoning performance through iterative debate, practical deployment is limited by their high computational cost and error propagation.
- **tags** #adaptive #cost #debate #multi-agent #preprint #verify

### S304. UIC-AIHealth4All at ArchEHR-QA 2026: Answer-First Evidence Grounding for Clinical Question Answering

- **ID** `R04923` · **年份** 2026 · **发表于** Proceedings of the Language Resources and Evaluation Conference · **DOI** 10.63317/3skgjregbmtf · **arXiv** 2608.27467
- **文件** `documents/arXiv_2608.27467.pdf` · **文本** `extraction/text/arXiv_2608.27467.txt`
- **链接** https://doi.org/10.63317/3skgjregbmtf
- **内容** We describe the UIC-AIHealth4All system for ArchEHR-QA 2026, a shared task on grounded question answering from electronic health records. We participated in Subtasks 2 (evidence identification), 3 (answer generation), and 4 (answer-evidence alignment).
- **tags** 

### S305. Enhancing the Reliability of Medical AI through Expert-guided Uncertainty Modeling

- **ID** `R04927` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.01898
- **文件** `documents/arXiv_2604.01898.pdf` · **文本** `extraction/text/arXiv_2604.01898.txt`
- **链接** https://arxiv.org/abs/2604.01898
- **内容** Artificial intelligence (AI) systems accelerate medical workflows and improve diagnostic accuracy in healthcare, serving as second-opinion systems.
- **tags** #diagnosis #ensemble #preprint #rag #safety #verify

### S306. TextResNet: Decoupling and Routing Optimization Signals in Compound AI Systems via Deep Residual Tuning

- **ID** `R04930` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2602.08306
- **文件** `documents/arXiv_2602.08306.pdf` · **文本** `extraction/text/arXiv_2602.08306.txt`
- **链接** https://arxiv.org/abs/2602.08306
- **内容** Textual Gradient-style optimizers (TextGrad) enable gradient-like feedback propagation through compound AI systems. However, they do not work well for deep chains.
- **tags** #adaptive #preprint #rag

### S307. Textual Equilibrium Propagation for Deep Compound AI Systems

- **ID** `R04934` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2601.21064
- **文件** `documents/arXiv_2601.21064.pdf` · **文本** `extraction/text/arXiv_2601.21064.txt`
- **链接** https://arxiv.org/abs/2601.21064
- **内容** Large language models (LLMs) are increasingly deployed as part of compound AI systems that coordinate multiple modules (e.g., retrievers, tools, verifiers) over long-horizon workflows.
- **tags** #benchmark #cost #multi-agent #preprint #safety #tools #verify

### S308. Recursive Multi-Agent Systems

- **ID** `R05005` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2604.25917
- **文件** `documents/arXiv_2604.25917.pdf` · **文本** `extraction/text/arXiv_2604.25917.txt`
- **链接** https://arxiv.org/abs/2604.25917
- **内容** Recursive or looped language models have recently emerged as a new scaling axis by iteratively refining the same model computation over latent states to deepen reasoning.
- **tags** #adaptive #benchmark #cost #difficulty #multi-agent #preprint #rag

### S309. Diagnosing Lower Extremity Arteriovenous Diseases Using Agentic LLMs

- **ID** `R05015` · **年份** 2026 · **发表于** BioNLP@ACL · **DOI** 10.18653/v1/2026.bionlp-1.21
- **文件** `documents/ACL_2026.bionlp-1.21.pdf` · **文本** `extraction/text/ACL_2026.bionlp-1.21.txt`
- **链接** https://doi.org/10.18653/v1/2026.bionlp-1.21
- **内容** ,
- **tags** #diagnosis

### S310. AgentPSO: Evolving Agent Reasoning Skill via Multi-agent Particle Swarm Optimization

- **ID** `R05020` · **年份** 2026 · **发表于** arXiv.org · **arXiv** 2605.08704
- **文件** `documents/arXiv_2605.08704.pdf` · **文本** `extraction/text/arXiv_2605.08704.txt`
- **链接** https://arxiv.org/abs/2605.08704
- **内容** Multi-agent reasoning has shown promise for improving the problem-solving ability of large language models by allowing multiple agents to explore diverse reasoning paths.
- **tags** #benchmark #debate #ensemble #multi-agent #preprint #role-play #safety

### S311. MedMobile: a mobile-sized language model with clinical capabilities

- **ID** `R00045` · **年份** 2025 · **发表于** BMJ digital health & AI · **DOI** 10.1136/bmjdhai-2025-000068 · **PMID** 42712308 · **arXiv** 2410.09019
- **文件** `documents/arXiv_2410.09019.pdf` · **文本** `extraction/text/arXiv_2410.09019.txt`
- **链接** https://doi.org/10.1136/bmjdhai-2025-000068
- **内容** Objective Language models (LMs) have demonstrated expert-level reasoning and recall abilities in medicine. However, computational costs and privacy concerns are mounting barriers to wide-scale implementation.
- **tags** #benchmark #cost #medbullets #medqa #rag #verify

### S312. MAP: Evaluation and Multi-Agent Enhancement of Large Language Models for Inpatient Pathways

- **ID** `R00140` · **年份** 2025 · **发表于** npj Health Systems · **DOI** 10.1038/s44401-026-00085-0 · **PMID** 42527484 · **arXiv** 2503.13205
- **文件** `documents/arXiv_2503.13205.pdf` · **文本** `extraction/text/arXiv_2503.13205.txt`
- **链接** https://doi.org/10.1038/s44401-026-00085-0
- **内容** Inpatient pathways demand complex clinical decision-making based on comprehensive patient information, posing critical challenges for clinicians.
- **tags** #benchmark #diagnosis #multi-agent #verify

### S313. Leveraging Imperfection with MEDLEY A Multi-Model Approach Harnessing Bias in Medical AI

- **ID** `R00447` · **年份** 2025 · **发表于** Frontiers in artificial intelligence · **DOI** 10.3389/frai.2026.1701665 · **PMID** 41858846 · **arXiv** 2508.21648
- **文件** `documents/arXiv_2508.21648.pdf` · **文本** `extraction/text/arXiv_2508.21648.txt`
- **链接** https://doi.org/10.3389/frai.2026.1701665
- **内容** Bias in medical artificial intelligence is conventionally viewed as a defect requiring elimination.
- **tags** #diagnosis #ensemble #rag #safety #tools #verify

### S314. Learning the Phenotype of Medical Hallucinations

- **ID** `R01162` · **年份** 2025 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-7475667/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_7475667_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_7475667_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-7475667/v1
- **内容** Abstract The clinical deployment of powerful general-purpose large language models (LLMs) is fundamentally limited by their propensity for unreliable generation ("hallucination"), posing a significant safety risk in high-stakes domains.
- **tags** #cost #ensemble #preprint #safety #small-model #usmle #verify

### S315. Multidisciplinary large language model agent teams for precision oncology enhance complex gynecologic oncology decision support

- **ID** `R01168` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.10.30.25339199
- **文件** `documents/DOI_10_1101_2025_10_30_25339199.pdf` · **文本** `extraction/text/DOI_10_1101_2025_10_30_25339199.txt`
- **链接** https://doi.org/10.1101/2025.10.30.25339199
- **内容** Large language models can help with clinical decision-making tasks. Complex oncology cases are best managed through multidisciplinary tumor boards but are difficult to do so due to their expense.
- **tags** #benchmark #cost #difficulty #preprint #rag #role-play

### S316. Benchmarking GPT-5 Performance and Repeatability on the Japanese National Examination for Radiological Technologists over the Past Decade (2016–2025)

- **ID** `R01175` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.08.20.25333981
- **文件** `documents/DOI_10_1101_2025_08_20_25333981.pdf` · **文本** `extraction/text/DOI_10_1101_2025_08_20_25333981.txt`
- **链接** https://doi.org/10.1101/2025.08.20.25333981
- **内容** Purpose To evaluate GPT-5 against GPT-4o on the Japanese national examination for radiological technologists (2016–2025), assessing accuracy, repeatability, and factors influencing performance differences.
- **tags** #benchmark #preprint

### S317. ENTAgents: AI Agents for Complex Knowledge Otolaryngology

- **ID** `R01186` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.01.01.25319863
- **文件** `documents/DOI_10_1101_2025_01_01_25319863.pdf` · **文本** `extraction/text/DOI_10_1101_2025_01_01_25319863.txt`
- **链接** https://doi.org/10.1101/2025.01.01.25319863
- **内容** Various healthcare applications based on large language models (LLMs) have emerged as LLMs show improved efficiency and error reduction.
- **tags** #cost #multi-agent #preprint #rag #safety #verify

### S318. Towards Metacognitive Clinical Reasoning: Benchmarking MD-PIE Against State-of-the-Art LLMs in Medical Decision-Making

- **ID** `R01189` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.01.28.25321282
- **文件** `documents/DOI_10_1101_2025_01_28_25321282.pdf` · **文本** `extraction/text/DOI_10_1101_2025_01_28_25321282.txt`
- **链接** https://doi.org/10.1101/2025.01.28.25321282
- **内容** The ability of large language models (LLMs) to perform clinical reasoning and cognitive tasks within medicine remains a critical measure of their overall capabilities in decision-making, with significant implications for patient outcomes and healthcare efficiency.
- **tags** #adaptive #benchmark #cost #diagnosis #preprint #verify

### S319. Med-AgentX: Multimodal Large Language Model Agents with Explainable Reinforcement Learning for Trustworthy Biomedical Decision Support

- **ID** `R01201` · **年份** 2025 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-7773686/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_7773686_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_7773686_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-7773686/v1
- **内容** Abstract Biomedical decision support systems face persistent challenges in integrating multimodal patient data and providing clinicians with trustworthy, transparent recommendations.
- **tags** #benchmark #debate #diagnosis #preprint #safety #verify

### S320. Evaluation and Enhancement of Large Language Models for In-Patient Diagnostic Support

- **ID** `R01203` · **年份** 2025 · **发表于** Research Square · **DOI** 10.21203/rs.3.rs-5599195/v1
- **文件** `documents/DOI_10_21203_rs_3_rs_5599195_v1.pdf` · **文本** `extraction/text/DOI_10_21203_rs_3_rs_5599195_v1.txt`
- **链接** https://doi.org/10.21203/rs.3.rs-5599195/v1
- **内容** Abstract In-patient diagnosis demands complex clinical decision-making based on comprehensive patient information, posing critical challenges for clinicians.
- **tags** #benchmark #diagnosis #multi-agent #preprint #verify

### S321. HEAL-KGGen: A Hierarchical Multi-Agent LLM Framework with Knowledge Graph Enhancement for Genetic Biomarker-Based Medical Diagnosis

- **ID** `R01224` · **年份** 2025 · **发表于** bioRxiv · **DOI** 10.1101/2025.06.03.657521
- **文件** `documents/DOI_10_1101_2025_06_03_657521.pdf` · **文本** `extraction/text/DOI_10_1101_2025_06_03_657521.txt`
- **链接** https://doi.org/10.1101/2025.06.03.657521
- **内容** ABSTRACT The discovery and validation of genetic biomarkers across diverse diseases demand intelligent systems capable of integrating complex multi-omics data with clinical relevance.
- **tags** #adaptive #diagnosis #multi-agent #preprint #rag #role-play

### S322. Toward the Autonomous AI Doctor: Quantitative Benchmarking of an Autonomous Agentic AI Versus Board-Certified Clinicians in a Real World Setting

- **ID** `R01232` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.07.14.25331406 · **arXiv** 2507.22902
- **文件** `documents/arXiv_2507.22902.pdf` · **文本** `extraction/text/arXiv_2507.22902.txt`
- **链接** https://doi.org/10.1101/2025.07.14.25331406
- **内容** Background: Globally we face a projected shortage of 11 million healthcare practitioners by 2030, and administrative burden consumes 50% of clinical time. Artificial intelligence (AI) has the potential to help alleviate these problems.
- **tags** #benchmark #diagnosis #multi-agent #preprint #safety

### S323. AI vs Human Performance in Conversational Hospital-Based Neurological Diagnosis

- **ID** `R01242` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.08.13.25333529
- **文件** `documents/DOI_10_1101_2025_08_13_25333529.pdf` · **文本** `extraction/text/DOI_10_1101_2025_08_13_25333529.txt`
- **链接** https://doi.org/10.1101/2025.08.13.25333529
- **内容** Background Most evaluations of artificial intelligence (AI) in medicine rely on static, multiple-choice benchmarks that fail to capture the dynamic, sequential nature of clinical diagnosis.
- **tags** #adaptive #benchmark #cost #diagnosis #difficulty #multi-agent #preprint #rag #role-play #verify

### S324. Introducing Answered with Evidence - a framework for evaluating whether LLM responses to biomedical questions are founded in evidence

- **ID** `R01250` · **年份** 2025 · **发表于** medRxiv · **DOI** 10.1101/2025.07.01.25330655
- **文件** `documents/DOI_10_1101_2025_07_01_25330655.pdf` · **文本** `extraction/text/DOI_10_1101_2025_07_01_25330655.txt`
- **链接** https://doi.org/10.1101/2025.07.01.25330655
- **内容** The growing use of large language models (LLMs) for biomedical question answering raises concerns about the accuracy and evidentiary support of their responses.
- **tags** #benchmark #ensemble #preprint

### S325. Evolving Language Models without Labels: Majority Drives Selection, Novelty Promotes Variation

- **ID** `R01354` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.15194
- **文件** `documents/arXiv_2509.15194.pdf` · **文本** `extraction/text/arXiv_2509.15194.txt`
- **链接** https://arxiv.org/abs/2509.15194
- **内容** Large language models (LLMs) are increasingly trained with reinforcement learning from verifiable rewards (RLVR), yet real-world deployment demands models that can self-improve without labels or external judges.
- **tags** #benchmark #difficulty #mmlu #preprint #verify

### S326. Evolving Interactive Diagnostic Agents in a Virtual Clinical Environment

- **ID** `R01371` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.24654
- **文件** `documents/arXiv_2510.24654.pdf` · **文本** `extraction/text/arXiv_2510.24654.txt`
- **链接** https://arxiv.org/abs/2510.24654
- **内容** We present a framework for training large language models (LLMs) as diagnostic agents with reinforcement learning, enabling them to manage multi-turn interactive diagnostic processes, adaptively select examinations, and commit to final diagnoses.
- **tags** #adaptive #benchmark #diagnosis #preprint

### S327. TraPO: A Semi-Supervised Reinforcement Learning Framework for Boosting LLM Reasoning

- **ID** `R01372` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.13106
- **文件** `documents/arXiv_2512.13106.pdf` · **文本** `extraction/text/arXiv_2512.13106.txt`
- **链接** https://arxiv.org/abs/2512.13106
- **内容** Reinforcement learning with verifiable rewards (RLVR) has proven effective in training large reasoning models (LRMs) by leveraging answer-verifiable signals to guide policy optimization, which, however, suffers from high annotation costs.
- **tags** #benchmark #cost #ensemble #mmlu #preprint #rag #verify

### S328. Cost-Effective Communication: An Auction-based Method for Language Agent Interaction

- **ID** `R01467` · **年份** 2025 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i35.40182 · **arXiv** 2511.13193
- **文件** `documents/arXiv_2511.13193.pdf` · **文本** `extraction/text/arXiv_2511.13193.txt`
- **链接** https://doi.org/10.1609/aaai.v40i35.40182
- **内容** Multi-agent systems (MAS) built on large language models (LLMs) often suffer from inefficient "free-for-all" communication, leading to exponential token costs and low signal-to-noise ratios that hinder their practical deployment.
- **tags** #adaptive #benchmark #cost #mmlu #multi-agent #rag

### S329. Exploring the Inquiry-Diagnosis Relationship with Advanced Patient Simulators

- **ID** `R01470` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2501.09484
- **文件** `documents/arXiv_2501.09484.pdf` · **文本** `extraction/text/arXiv_2501.09484.txt`
- **链接** https://arxiv.org/abs/2501.09484
- **内容** Recently, large language models have shown great potential to transform online medical consultation. Despite this, most research targets improving diagnostic accuracy with ample information, often overlooking the inquiry phase.
- **tags** #adaptive #benchmark #diagnosis #preprint #safety #verify

### S330. Self-Evolving Multi-Agent Simulations for Realistic Clinical Interactions

- **ID** `R01501` · **年份** 2025 · **发表于** International Conference on Medical Image Computing and Computer-Assisted Intervention · **arXiv** 2503.22678
- **文件** `documents/arXiv_2503.22678.pdf` · **文本** `extraction/text/arXiv_2503.22678.txt`
- **链接** https://arxiv.org/abs/2503.22678
- **内容** In this work, we introduce MedAgentSim, an open-source simulated clinical environment with doctor, patient, and measurement agents designed to evaluate and enhance LLM performance in dynamic diagnostic settings.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #rag #tools #verify

### S331. NurseLLM: The First Specialized Language Model for Nursing

- **ID** `R01513` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **DOI** 10.18653/v1/2025.emnlp-industry.50 · **arXiv** 2510.07173
- **文件** `documents/arXiv_2510.07173.pdf` · **文本** `extraction/text/arXiv_2510.07173.txt`
- **链接** https://doi.org/10.18653/v1/2025.emnlp-industry.50
- **内容** Recent advancements in large language models (LLMs) have significantly transformed medical systems. However, their potential within specialized domains such as nursing remains largely underexplored.
- **tags** #benchmark #multi-agent

### S332. CureAgent: A Training-Free Executor-Analyst Framework for Clinical Reasoning

- **ID** `R01528` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.05576
- **文件** `documents/arXiv_2512.05576.pdf` · **文本** `extraction/text/arXiv_2512.05576.txt`
- **链接** https://arxiv.org/abs/2512.05576
- **内容** Current clinical agent built on small LLMs, such as TxAgent suffer from a \textit{Context Utilization Failure}, where models successfully retrieve biomedical evidence due to supervised finetuning but fail to ground their diagnosis in that information.
- **tags** #cost #diagnosis #ensemble #preprint #rag #tools #verify

### S333. Beyond Retrieval: Ensembling Cross-Encoders and GPT Rerankers with LLMs for Biomedical QA

- **ID** `R01547` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum · **arXiv** 2507.05577
- **文件** `documents/arXiv_2507.05577.pdf` · **文本** `extraction/text/arXiv_2507.05577.txt`
- **链接** https://arxiv.org/abs/2507.05577
- **内容** Biomedical semantic question answering rooted in information retrieval can play a crucial role in keeping up to date with vast, rapidly evolving and ever-growing biomedical literature.
- **tags** #benchmark #ensemble #rag

### S334. Learning to Be a Doctor: Searching for Effective Medical Agent Architectures

- **ID** `R01594` · **年份** 2025 · **发表于** Proceedings of the 33rd ACM International Conference on Multimedia · **DOI** 10.1145/3746027.3755559 · **arXiv** 2504.11301
- **文件** `documents/arXiv_2504.11301.pdf` · **文本** `extraction/text/arXiv_2504.11301.txt`
- **链接** https://doi.org/10.1145/3746027.3755559
- **内容** Large Language Model (LLM)-based agents have demonstrated strong capabilities across a wide range of tasks, and their application in the medical domain holds particular promise due to the demand for high generalizability and reliance on interdisciplinary knowledge.
- **tags** #adaptive #diagnosis

### S335. SMAGDi: Socratic Multi Agent Interaction Graph Distillation for Efficient High Accuracy Reasoning

- **ID** `R01608` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2511.05528
- **文件** `documents/arXiv_2511.05528.pdf` · **文本** `extraction/text/arXiv_2511.05528.txt`
- **链接** https://arxiv.org/abs/2511.05528
- **内容** Multi-agent systems (MAS) often achieve higher reasoning accuracy than single models, but their reliance on repeated debates across agents makes them computationally expensive.
- **tags** #adaptive #cost #debate #mmlu #multi-agent #preprint

### S336. MedBayes-Lite: A Clinical Uncertainty Governance Layer for Risk-Aware Medical Decision Support

- **ID** `R01621` · **年份** 2025 · **发表于** NR · **arXiv** 2511.16625
- **文件** `documents/arXiv_2511.16625.pdf` · **文本** `extraction/text/arXiv_2511.16625.txt`
- **链接** https://arxiv.org/abs/2511.16625
- **内容** Clinical language models often assign high confidence to incorrect predictions, particularly in high-severity and out-of-distribution cases. We present MedBayes-Lite, a retraining-free uncertainty governance layer for transformer-based clinical predictors.
- **tags** #benchmark #cost #ensemble #medmcqa #medqa #preprint #rag #safety #usmle

### S337. Uncertainty-Aware Answer Selection for Improved Reasoning in Multi-LLM Systems

- **ID** `R01640` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2510.02377
- **文件** `documents/arXiv_2510.02377.pdf` · **文本** `extraction/text/arXiv_2510.02377.txt`
- **链接** https://arxiv.org/abs/2510.02377
- **内容** Large Language Models (LLMs) have demonstrated exceptional capabilities, yet selecting the most reliable response from multiple LLMs remains a challenge, particularly in resource-constrained settings.
- **tags** #benchmark #cost #debate #mmlu #multi-agent #rag #verify

### S338. HybridFlow: Resource-Adaptive Subtask Routing for Efficient Edge-Cloud LLM Inference

- **ID** `R01699` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.22137
- **文件** `documents/arXiv_2512.22137.pdf` · **文本** `extraction/text/arXiv_2512.22137.txt`
- **链接** https://arxiv.org/abs/2512.22137
- **内容** Edge-cloud collaborative inference is becoming a practical necessity for LLM-powered edge devices: on-device models often cannot afford the required reasoning capability, while cloud-only inference could be prohibitively costly and slow under strict latency and token/API budgets.
- **tags** #adaptive #cost #difficulty #mmlu #preprint

### S339. Uncertainty-Aware Calibrated Clinical Text Classification with Large Language Models

- **ID** `R01701` · **年份** 2025 · **发表于** NR · **arXiv** 2509.19375
- **文件** `documents/arXiv_2509.19375.pdf` · **文本** `extraction/text/arXiv_2509.19375.txt`
- **链接** https://arxiv.org/abs/2509.19375
- **内容** Large language models are increasingly used for clinical text classification, where overconfident misclassifications can directly affect patient care.
- **tags** #benchmark #cost #diagnosis #preprint

### S340. VersaPRM: Multi-Domain Process Reward Model via Synthetic Reasoning Data

- **ID** `R01723` · **年份** 2025 · **发表于** International Conference on Machine Learning · **DOI** 10.5555/3780338.3783311 · **arXiv** 2502.06737
- **文件** `documents/arXiv_2502.06737.pdf` · **文本** `extraction/text/arXiv_2502.06737.txt`
- **链接** https://doi.org/10.5555/3780338.3783311
- **内容** Process Reward Models (PRMs) have proven effective at enhancing mathematical reasoning for Large Language Models (LLMs) by leveraging increased inference-time computation.
- **tags** #ensemble #mmlu #rag

### S341. Adaptive heterogeneous multi-agent debate for enhanced educational and factual reasoning in large language models

- **ID** `R01730` · **年份** 2025 · **发表于** Journal of King Saud University: Computer and Information Sciences · **DOI** 10.1007/s44443-025-00353-3
- **文件** `documents/DOI_10_1007_s44443_025_00353_3.pdf` · **文本** `extraction/text/DOI_10_1007_s44443_025_00353_3.txt`
- **链接** https://doi.org/10.1007/s44443-025-00353-3
- **内容** Large language models (LLMs) have achieved impressive results in complex reasoning and knowledge tasks, yet they often struggle with factual accuracy and logical consistency. Prior works have improved LLM performance using prompt-based techniques (e.g.
- **tags** #adaptive #benchmark #debate #ensemble #mmlu #multi-agent #safety #verify

### S342. Tree-of-Reasoning: Towards Complex Medical Diagnosis via Multi-Agent Reasoning with Evidence Tree

- **ID** `R01734` · **年份** 2025 · **发表于** Proceedings of the 33rd ACM International Conference on Multimedia · **DOI** 10.1145/3746027.3755418 · **arXiv** 2508.03038
- **文件** `documents/arXiv_2508.03038.pdf` · **文本** `extraction/text/arXiv_2508.03038.txt`
- **链接** https://doi.org/10.1145/3746027.3755418
- **内容** Large language models (LLMs) have shown great potential in the medical domain. However, existing models still fall short when faced with complex medical diagnosis task in the real world.
- **tags** #diagnosis #multi-agent

### S343. CataractSurg-80K: Knowledge-Driven Benchmarking for Structured Reasoning in Ophthalmic Surgery Planning

- **ID** `R01766` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.20014
- **文件** `documents/arXiv_2508.20014.pdf` · **文本** `extraction/text/arXiv_2508.20014.txt`
- **链接** https://arxiv.org/abs/2508.20014
- **内容** Cataract surgery remains one of the most widely performed and effective procedures for vision restoration.
- **tags** #benchmark #diagnosis #multi-agent #preprint #role-play #safety

### S344. AutoBench: Automating LLM Evaluation through Reciprocal Peer Assessment

- **ID** `R01782` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.22593
- **文件** `documents/arXiv_2510.22593.pdf` · **文本** `extraction/text/arXiv_2510.22593.txt`
- **链接** https://arxiv.org/abs/2510.22593
- **内容** We present AutoBench, a fully automated and self-sustaining framework for evaluating Large Language Models (LLMs) through reciprocal peer assessment.
- **tags** #adaptive #benchmark #ensemble #mmlu #preprint

### S345. Correctness Coverage Evaluation for Medical Multiple-Choice Question Answering Based on the Enhanced Conformal Prediction Framework

- **ID** `R01836` · **年份** 2025 · **发表于** Mathematics · **DOI** 10.3390/math13091538 · **arXiv** 2503.05505
- **文件** `documents/arXiv_2503.05505.pdf` · **文本** `extraction/text/arXiv_2503.05505.txt`
- **链接** https://doi.org/10.3390/math13091538
- **内容** Large language models (LLMs) are increasingly adopted in medical question answering (QA) scenarios. However, LLMs have been proven to generate hallucinations and nonfactual information, undermining their trustworthiness in high-stakes medical tasks.
- **tags** #benchmark #rag #safety

### S346. Latent Self-Consistency for Reliable Majority-Set Selection in Short- and Long-Answer Reasoning

- **ID** `R01848` · **年份** 2025 · **发表于** Proceedings of the AAAI Conference on Artificial Intelligence · **DOI** 10.1609/aaai.v40i38.40536 · **arXiv** 2508.18395
- **文件** `documents/arXiv_2508.18395.pdf` · **文本** `extraction/text/arXiv_2508.18395.txt`
- **链接** https://doi.org/10.1609/aaai.v40i38.40536
- **内容** Probabilistic decoding in Large Language Models (LLMs) often yields inconsistent outputs, particularly on complex or long-form questions.
- **tags** #benchmark #cost #ensemble #mmlu #rag

### S347. Improving Interactive Diagnostic Ability of a Large Language Model Agent Through Clinical Experience Learning

- **ID** `R01851` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2503.16463
- **文件** `documents/arXiv_2503.16463.pdf` · **文本** `extraction/text/arXiv_2503.16463.txt`
- **链接** https://arxiv.org/abs/2503.16463
- **内容** Recent advances in large language models (LLMs) have shown promising results in medical diagnosis, with some studies indicating superior performance compared to human physicians in specific scenarios.
- **tags** #cost #diagnosis #preprint #rag

### S348. SOLVE-Med: Specialized Orchestration for Leading Vertical Experts across Medical Specialties

- **ID** `R01887` · **年份** 2025 · **发表于** European Conference on Artificial Intelligence · **DOI** 10.3233/faia251438 · **arXiv** 2511.03542
- **文件** `documents/arXiv_2511.03542.pdf` · **文本** `extraction/text/arXiv_2511.03542.txt`
- **链接** https://doi.org/10.3233/faia251438
- **内容** Medical question answering systems face deployment challenges including hallucinations, bias, computational demands, privacy concerns, and the need for specialized expertise across diverse domains.
- **tags** #adaptive #benchmark #multi-agent #role-play #safety #small-model

### S349. Knowledge-Driven Agentic Scientific Corpus Distillation Framework for Biomedical Large Language Models Training

- **ID** `R01936` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2504.19565
- **文件** `documents/arXiv_2504.19565.pdf` · **文本** `extraction/text/arXiv_2504.19565.txt`
- **链接** https://arxiv.org/abs/2504.19565
- **内容** Corpus distillation for biomedical large language models (LLMs) seeks to address the pressing challenge of insufficient quantity and quality in open-source annotated scientific corpora, which remains a bottleneck for effective LLM training in biomedical research.
- **tags** #benchmark #multi-agent #preprint #rag #verify

### S350. ContextPRM: Leveraging Contextual Coherence for multi-domain Test-Time Scaling

- **ID** `R01949` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.24460
- **文件** `documents/arXiv_2509.24460.pdf` · **文本** `extraction/text/arXiv_2509.24460.txt`
- **链接** https://arxiv.org/abs/2509.24460
- **内容** Process reward models (PRMs) have demonstrated significant efficacy in enhancing the mathematical reasoning capabilities of large language models (LLMs) by leveraging test-time scaling (TTS).
- **tags** #ensemble #mmlu #preprint #rag #verify

### S351. Ask Patients with Patience: Enabling LLMs for Human-Centric Medical Dialogue with Grounded Reasoning

- **ID** `R01970` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2502.07143
- **文件** `documents/arXiv_2502.07143.pdf` · **文本** `extraction/text/arXiv_2502.07143.txt`
- **链接** https://arxiv.org/abs/2502.07143
- **内容** The severe shortage of medical doctors limits access to timely and reliable healthcare, leaving millions underserved. Large language models (LLMs) offer a potential solution but struggle in real-world clinical interactions.
- **tags** #adaptive #benchmark #diagnosis #verify

### S352. RoBoN: Routed Online Best-of-n for Test-Time Scaling with Multiple LLMs

- **ID** `R01975` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.05542
- **文件** `documents/arXiv_2512.05542.pdf` · **文本** `extraction/text/arXiv_2512.05542.txt`
- **链接** https://arxiv.org/abs/2512.05542
- **内容** Best-of-$n$ is a widely used test-time scaling approach for LLM inference. Yet despite evidence that LLMs exhibit complementary strengths across tasks, traditionally best-of-$n$ relies on a single model to generate responses.
- **tags** #adaptive #benchmark #cost #mmlu #multi-agent #preprint

### S353. TeamMedAgents: Pareto-Efficient Multi-Agent Medical Reasoning Through Teamwork Theory

- **ID** `R01998` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.08115
- **文件** `documents/arXiv_2508.08115.pdf` · **文本** `extraction/text/arXiv_2508.08115.txt`
- **链接** https://arxiv.org/abs/2508.08115
- **内容** Complex medical reasoning has historically required frontier language models to achieve clinically-acceptable accuracy, creating computational barriers that limit deployment in resource-constrained clinical settings.
- **tags** #benchmark #cost #multi-agent #preprint #small-model

### S354. MACD: Multi-Agent Clinical Diagnosis with Self-Learned Knowledge for LLM

- **ID** `R02052` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.20067
- **文件** `documents/arXiv_2509.20067.pdf` · **文本** `extraction/text/arXiv_2509.20067.txt`
- **链接** https://arxiv.org/abs/2509.20067
- **内容** Large language models (LLMs) have shown promise in supporting medical diagnosis, with prompting-based methods offering a flexible and deployable means of capability enhancement.
- **tags** #benchmark #diagnosis #multi-agent #preprint #rag #small-model #verify

### S355. Conformal P-Value in Multiple-Choice Question Answering Tasks with Provable Risk Control

- **ID** `R02054` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.10022
- **文件** `documents/arXiv_2508.10022.pdf` · **文本** `extraction/text/arXiv_2508.10022.txt`
- **链接** https://arxiv.org/abs/2508.10022
- **内容** This study introduces a significance testing-enhanced conformal prediction (CP) framework to improve trustworthiness of large language models (LLMs) in multiple-choice question answering (MCQA).
- **tags** #benchmark #mmlu #preprint #rag #safety

### S356. MAC: Masked Agent Collaboration Boosts Large Language Model Medical Decision-Making

- **ID** `R02063` · **年份** 2025 · **发表于** NR · **arXiv** 2507.21159
- **文件** `documents/arXiv_2507.21159.pdf` · **文本** `extraction/text/arXiv_2507.21159.txt`
- **链接** https://arxiv.org/abs/2507.21159
- **内容** Large language models (LLMs) have proven effective in artificial intelligence, where the multi-agent system (MAS) holds considerable promise for healthcare development by achieving the collaboration of LLMs.
- **tags** #adaptive #cost #ensemble #multi-agent #preprint

### S357. CancerGUIDE: Cancer Guideline Understanding via Internal Disagreement Estimation

- **ID** `R02080` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.07325
- **文件** `documents/arXiv_2509.07325.pdf` · **文本** `extraction/text/arXiv_2509.07325.txt`
- **链接** https://arxiv.org/abs/2509.07325
- **内容** The National Comprehensive Cancer Network (NCCN) provides evidence-based guidelines for cancer treatment.
- **tags** #benchmark #cost #diagnosis #preprint #verify

### S358. Sample, Don't Search: Rethinking Test-Time Alignment for Language Models

- **ID** `R02106` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2504.03790
- **文件** `documents/arXiv_2504.03790.pdf` · **文本** `extraction/text/arXiv_2504.03790.txt`
- **链接** https://arxiv.org/abs/2504.03790
- **内容** Increasing test-time computation has emerged as a promising direction for improving language model performance, particularly in scenarios where model finetuning is impractical or impossible due to computational constraints or private model weights.
- **tags** #benchmark #cost #ensemble #mmlu #preprint

### S359. MedBrowseComp: Benchmarking Medical Deep Research and Computer Use

- **ID** `R02132` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.14963
- **文件** `documents/arXiv_2505.14963.pdf` · **文本** `extraction/text/arXiv_2505.14963.txt`
- **链接** https://arxiv.org/abs/2505.14963
- **内容** Large language models (LLMs) are increasingly envisioned as decision-support tools in clinical practice, yet safe clinical reasoning demands integrating heterogeneous knowledge bases -- trials, primary studies, regulatory documents, and cost data -- under strict accuracy constraints.
- **tags** #benchmark #cost #preprint #rag #tools #verify

### S360. BanglaMedQA and BanglaMMedBench: Evaluating Retrieval-Augmented Generation Strategies for Bangla Biomedical Question Answering

- **ID** `R02151` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2511.04560
- **文件** `documents/arXiv_2511.04560.pdf` · **文本** `extraction/text/arXiv_2511.04560.txt`
- **链接** https://arxiv.org/abs/2511.04560
- **内容** Developing accurate biomedical Question Answering (QA) systems in low-resource languages remains a major challenge, limiting equitable access to reliable medical knowledge.
- **tags** #adaptive #benchmark #ensemble #medqa #preprint #rag

### S361. Rethinking Mixture-of-Agents: Is Mixing Different Large Language Models Beneficial?

- **ID** `R02197` · **年份** 2025 · **发表于** Trans. Mach. Learn. Res. · **arXiv** 2502.00674
- **文件** `documents/arXiv_2502.00674.pdf` · **文本** `extraction/text/arXiv_2502.00674.txt`
- **链接** https://arxiv.org/abs/2502.00674
- **内容** Ensembling outputs from diverse sources is a straightforward yet effective approach to boost performance. Mixture-of-Agents (MoA) is one such popular ensemble method that aggregates outputs from multiple different Large Language Models (LLMs).
- **tags** #benchmark #ensemble #mmlu #rag

### S362. SCARE: A Benchmark for SQL Correction and Question Answerability Classification for Reliable EHR Question Answering

- **ID** `R02374` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2511.17559
- **文件** `documents/arXiv_2511.17559.pdf` · **文本** `extraction/text/arXiv_2511.17559.txt`
- **链接** https://arxiv.org/abs/2511.17559
- **内容** Recent advances in Large Language Models (LLMs) have enabled the development of text-to-SQL models that allow clinicians to query structured data stored in Electronic Health Records (EHRs) using natural language.
- **tags** #benchmark #preprint #safety #verify

### S363. s3: You Don't Need That Much Data to Train a Search Agent via RL

- **ID** `R02378` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2505.14146
- **文件** `documents/arXiv_2505.14146.pdf` · **文本** `extraction/text/arXiv_2505.14146.txt`
- **链接** https://arxiv.org/abs/2505.14146
- **内容** Retrieval-augmented generation (RAG) systems empower large language models (LLMs) to access external knowledge during inference.
- **tags** #benchmark #rag

### S364. Standardization of Psychiatric Diagnoses -- Role of Fine-tuned LLM Consortium and OpenAI-gpt-oss Reasoning LLM Enabled Decision Support System

- **ID** `R02401` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.25588
- **文件** `documents/arXiv_2510.25588.pdf` · **文本** `extraction/text/arXiv_2510.25588.txt`
- **链接** https://arxiv.org/abs/2510.25588
- **内容** The diagnosis of most mental disorders, including psychiatric evaluations, primarily depends on dialogues between psychiatrists and patients.
- **tags** #benchmark #diagnosis #ensemble #preprint #rag #verify

### S365. Beyond Majority Voting: LLM Aggregation by Leveraging Higher-Order Information

- **ID** `R02419` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.01499
- **文件** `documents/arXiv_2510.01499.pdf` · **文本** `extraction/text/arXiv_2510.01499.txt`
- **链接** https://arxiv.org/abs/2510.01499
- **内容** With the rapid progress of multi-agent large language model (LLM) reasoning, how to effectively aggregate answers from multiple LLMs has emerged as a fundamental challenge.
- **tags** #benchmark #ensemble #mmlu #multi-agent #preprint #rag

### S366. A Layered Debating Multi-Agent System for Similar Disease Diagnosis

- **ID** `R02425` · **年份** 2025 · **发表于** North American Chapter of the Association for Computational Linguistics · **DOI** 10.18653/v1/2025.naacl-short.46
- **文件** `documents/ACL_2025.naacl-short.46.pdf` · **文本** `extraction/text/ACL_2025.naacl-short.46.txt`
- **链接** https://doi.org/10.18653/v1/2025.naacl-short.46
- **内容** Distinguishing between extremely similar diseases is a critical and challenging aspect of clinical decision-making.
- **tags** #debate #diagnosis #multi-agent #rag #tools #verify

### S367. Self-ensemble: Mitigating Confidence Mis-calibration for Large Language Models

- **ID** `R02426` · **年份** 2025 · **发表于** NR · **arXiv** 2506.01951
- **文件** `documents/arXiv_2506.01951.pdf` · **文本** `extraction/text/arXiv_2506.01951.txt`
- **链接** https://arxiv.org/abs/2506.01951
- **内容** Although Large Language Models (LLMs) perform well in general fields, they exhibit a confidence distortion problem on multi-choice question-answering (MCQA), particularly as the number of answer choices increases.
- **tags** #ensemble #preprint

### S368. Addressing Benchmarking Gaps in Large Language Models for Health and Medicine with Dynamic Red-Teaming

- **ID** `R02431` · **年份** 2025 · **发表于** Nature Health · **DOI** 10.1038/s44360-026-00152-8 · **arXiv** 2508.00923
- **文件** `documents/arXiv_2508.00923.pdf` · **文本** `extraction/text/arXiv_2508.00923.txt`
- **链接** https://doi.org/10.1038/s44360-026-00152-8
- **内容** Large language models (LLMs) are increasingly used to answer health-related questions and support healthcare workflows, yet evidence for their safety still relies heavily on static benchmarks that can rapidly become obsolete or be optimized against.
- **tags** #adaptive #benchmark #debate #medqa #safety #tools #verify

### S369. Trustworthy AI Psychotherapy: Multi-Agent LLM Workflow for Counseling and Explainable Mental Disorder Diagnosis

- **ID** `R02480` · **年份** 2025 · **发表于** Proceedings of the 34th ACM International Conference on Information and Knowledge Management · **DOI** 10.1145/3746252.3761164 · **arXiv** 2508.11398
- **文件** `documents/arXiv_2508.11398.pdf` · **文本** `extraction/text/arXiv_2508.11398.txt`
- **链接** https://doi.org/10.1145/3746252.3761164
- **内容** LLM-based agents have emerged as transformative tools capable of executing complex tasks through iterative planning and action, achieving significant advancements in understanding and addressing user needs.
- **tags** #benchmark #diagnosis #multi-agent #tools #verify

### S370. A Novel Architecture for Symbolic Reasoning with Decision Trees and LLM Agents

- **ID** `R02499` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.05311
- **文件** `documents/arXiv_2508.05311.pdf` · **文本** `extraction/text/arXiv_2508.05311.txt`
- **链接** https://arxiv.org/abs/2508.05311
- **内容** We propose a hybrid architecture that integrates decision tree-based symbolic reasoning with the generative capabilities of large language models (LLMs) within a coordinated multi-agent framework.
- **tags** #benchmark #multi-agent #preprint #rag #tools

### S371. MALLM: Multi-Agent Large Language Models Framework

- **ID** `R02528` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2509.11656
- **文件** `documents/arXiv_2509.11656.pdf` · **文本** `extraction/text/arXiv_2509.11656.txt`
- **链接** https://arxiv.org/abs/2509.11656
- **内容** Multi-agent debate (MAD) has demonstrated the ability to augment collective intelligence by scaling test-time compute and leveraging expertise.
- **tags** #benchmark #cost #debate #mmlu #multi-agent #rag #role-play #tools #verify

### S372. Pretraining on the Test Set Is No Longer All You Need: A Debate-Driven Approach to QA Benchmarks

- **ID** `R02560` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2507.17747
- **文件** `documents/arXiv_2507.17747.pdf` · **文本** `extraction/text/arXiv_2507.17747.txt`
- **链接** https://arxiv.org/abs/2507.17747
- **内容** As frontier language models increasingly saturate standard QA benchmarks, concerns about data contamination, memorization, and escalating dataset creation costs persist.
- **tags** #benchmark #cost #debate #difficulty #mmlu #preprint

### S373. Annotation-Efficient Universal Honesty Alignment

- **ID** `R02583` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.17509
- **文件** `documents/arXiv_2510.17509.pdf` · **文本** `extraction/text/arXiv_2510.17509.txt`
- **链接** https://arxiv.org/abs/2510.17509
- **内容** Honesty alignment-the ability of large language models (LLMs) to recognize their knowledge boundaries and express calibrated confidence-is essential for trustworthy deployment.
- **tags** #benchmark #cost #mmlu #preprint

### S374. MTBBench: A Multimodal Sequential Clinical Decision-Making Benchmark in Oncology

- **ID** `R02587` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2511.20490
- **文件** `documents/arXiv_2511.20490.pdf` · **文本** `extraction/text/arXiv_2511.20490.txt`
- **链接** https://arxiv.org/abs/2511.20490
- **内容** Multimodal Large Language Models (LLMs) hold promise for biomedical reasoning, but current benchmarks fail to capture the complexity of real-world clinical workflows.
- **tags** #benchmark #diagnosis #difficulty #multi-agent #safety #tools

### S375. The Dialogue That Heals: A Comprehensive Evaluation of Doctor Agents' Inquiry Capability

- **ID** `R02633` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.24958
- **文件** `documents/arXiv_2509.24958.pdf` · **文本** `extraction/text/arXiv_2509.24958.txt`
- **链接** https://arxiv.org/abs/2509.24958
- **内容** An effective physician should possess a combination of empathy, expertise, patience, and clear communication when treating a patient.
- **tags** #benchmark #cost #diagnosis #preprint

### S376. Sequential Diagnosis with Language Models

- **ID** `R02667` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2506.22405
- **文件** `documents/arXiv_2506.22405.pdf` · **文本** `extraction/text/arXiv_2506.22405.txt`
- **链接** https://arxiv.org/abs/2506.22405
- **内容** Artificial intelligence holds great promise for expanding access to expert medical knowledge and reasoning.
- **tags** #benchmark #cost #diagnosis #difficulty #preprint #rag

### S377. Auditing medical multi-agent AI reveals risks of false consensus

- **ID** `R02669` · **年份** 2025 · **发表于** NR · **arXiv** 2510.10185
- **文件** `documents/arXiv_2510.10185.pdf` · **文本** `extraction/text/arXiv_2510.10185.txt`
- **链接** https://arxiv.org/abs/2510.10185
- **内容** Large language models are increasingly being assembled into medical multi-agent systems that emulate multidisciplinary consultation through specialist roles, peer review and consensus formation.
- **tags** #benchmark #diagnosis #multi-agent #preprint #role-play #safety

### S378. Reasoning or Rambling? Exploring the Effect of Thinking on Agent Persuasion

- **ID** `R02670` · **年份** 2025 · **发表于** NR · **arXiv** 2509.21054
- **文件** `documents/arXiv_2509.21054.pdf` · **文本** `extraction/text/arXiv_2509.21054.txt`
- **链接** https://arxiv.org/abs/2509.21054
- **内容** Understanding persuasion is critical for the safety and reliability of multi-agent systems built on large language models (LLMs).
- **tags** #adaptive #debate #mmlu #multi-agent #preprint #rag #safety #verify

### S379. Multi-Agent Collaborative Intelligence: Dual-Dial Control for Reliable LLM Reasoning

- **ID** `R02709` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.04488
- **文件** `documents/arXiv_2510.04488.pdf` · **文本** `extraction/text/arXiv_2510.04488.txt`
- **链接** https://arxiv.org/abs/2510.04488
- **内容** Multi-agent debate often wastes compute by using a fixed adversarial stance, aggregating without deliberation, or stopping on heuristics.
- **tags** #cost #debate #diagnosis #ensemble #multi-agent #preprint #rag #safety

### S380. CDR-Agent: Intelligent Selection and Execution of Clinical Decision Rules Using Large Language Model Agents

- **ID** `R02717` · **年份** 2025 · **发表于** AMIA ... Annual Symposium proceedings. AMIA Symposium · **PMID** 41726525 · **arXiv** 2505.23055
- **文件** `documents/arXiv_2505.23055.pdf` · **文本** `extraction/text/arXiv_2505.23055.txt`
- **链接** https://pubmed.ncbi.nlm.nih.gov/41726525/
- **内容** Clinical decision-making is inherently complex and fast-paced, particularly in emergency departments (EDs) where critical, rapid and high-stakes decisions are made.
- **tags** #cost #diagnosis #tools #verify

### S381. ReasonMed: A 370K Multi-Agent Generated Dataset for Advancing Medical Reasoning

- **ID** `R02727` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2506.09513
- **文件** `documents/arXiv_2506.09513.pdf` · **文本** `extraction/text/arXiv_2506.09513.txt`
- **链接** https://arxiv.org/abs/2506.09513
- **内容** Reasoning-based large language models have excelled in mathematics and programming, yet their potential in knowledge-intensive medical question answering remains underexplored and insufficiently validated in clinical contexts.
- **tags** #benchmark #cost #difficulty #medqa #multi-agent #pubmedqa #small-model #verify

### S382. Multi-LLM Collaboration for Medication Recommendation

- **ID** `R02729` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.05066
- **文件** `documents/arXiv_2512.05066.pdf` · **文本** `extraction/text/arXiv_2512.05066.txt`
- **链接** https://arxiv.org/abs/2512.05066
- **内容** As healthcare increasingly turns to AI for scalable and trustworthy clinical decision support, ensuring reliability in model reasoning remains a critical challenge.
- **tags** #benchmark #ensemble #multi-agent #preprint #rag #safety #verify

### S383. Doctor-R1: Mastering Clinical Inquiry with Experiential Agentic Reinforcement Learning

- **ID** `R02740` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.04284
- **文件** `documents/arXiv_2510.04284.pdf` · **文本** `extraction/text/arXiv_2510.04284.txt`
- **链接** https://arxiv.org/abs/2510.04284
- **内容** The professionalism of a human doctor in outpatient service depends on two core abilities: the ability to make accurate medical decisions and the medical consultation skill to conduct strategic, empathetic patient inquiry.
- **tags** #benchmark #cost #multi-agent #preprint

### S384. A Knowledge-driven Adaptive Collaboration of LLMs for Enhancing Medical Decision-making

- **ID** `R02744` · **年份** 2025 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2509.14998
- **文件** `documents/arXiv_2509.14998.pdf` · **文本** `extraction/text/arXiv_2509.14998.txt`
- **链接** https://arxiv.org/abs/2509.14998
- **内容** Medical decision-making often involves integrating knowledge from multiple clinical specialties, typically achieved through multidisciplinary teams.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #rag #role-play

### S385. MEDDxAgent: A Unified Modular Agent Framework for Explainable Automatic Differential Diagnosis

- **ID** `R02758` · **年份** 2025 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2502.19175
- **文件** `documents/arXiv_2502.19175.pdf` · **文本** `extraction/text/arXiv_2502.19175.txt`
- **链接** https://arxiv.org/abs/2502.19175
- **内容** Differential Diagnosis (DDx) is a fundamental yet complex aspect of clinical decision-making, in which physicians iteratively refine a ranked list of possible diseases based on symptoms, antecedents, and medical knowledge.
- **tags** #benchmark #diagnosis #rag #verify

### S386. ClinDEF: A Dynamic Evaluation Framework for Large Language Models in Clinical Reasoning

- **ID** `R02784` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.23440
- **文件** `documents/arXiv_2512.23440.pdf` · **文本** `extraction/text/arXiv_2512.23440.txt`
- **链接** https://arxiv.org/abs/2512.23440
- **内容** Clinical diagnosis begins with doctor-patient interaction, during which physicians iteratively gather information, determine examination and refine differential diagnosis through patients' response.
- **tags** #adaptive #benchmark #cost #diagnosis #preprint #rag #verify

### S387. MA-RAG: Multi-Agent Retrieval-Augmented Generation via Collaborative Chain-of-Thought Reasoning

- **ID** `R02794` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.20096
- **文件** `documents/arXiv_2505.20096.pdf` · **文本** `extraction/text/arXiv_2505.20096.txt`
- **链接** https://arxiv.org/abs/2505.20096
- **内容** We present MA-RAG, a Multi-Agent framework for Retrieval-Augmented Generation (RAG) that addresses the inherent ambiguities and reasoning challenges in complex information-seeking tasks.
- **tags** #benchmark #cost #multi-agent #preprint #rag #small-model #verify

### S388. LENS: Learning Ensemble Confidence from Neural States for Multi-LLM Answer Integration

- **ID** `R02796` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2507.23167
- **文件** `documents/arXiv_2507.23167.pdf` · **文本** `extraction/text/arXiv_2507.23167.txt`
- **链接** https://arxiv.org/abs/2507.23167
- **内容** Large Language Models (LLMs) have demonstrated impressive performance across various tasks, with different models excelling in distinct domains and specific abilities.
- **tags** #ensemble #multi-agent #preprint #rag

### S389. Honesty over Accuracy: Trustworthy Language Models through Reinforced Hesitation

- **ID** `R02798` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2511.11500
- **文件** `documents/arXiv_2511.11500.pdf` · **文本** `extraction/text/arXiv_2511.11500.txt`
- **链接** https://arxiv.org/abs/2511.11500
- **内容** Modern language models fail a fundamental requirement of trustworthy intelligence: knowing when not to answer.
- **tags** #benchmark #cost #ensemble #medqa #preprint #safety #verify

### S390. The challenge of uncertainty quantification of large language models in medicine

- **ID** `R02802` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2504.05278
- **文件** `documents/arXiv_2504.05278.pdf` · **文本** `extraction/text/arXiv_2504.05278.txt`
- **链接** https://arxiv.org/abs/2504.05278
- **内容** This study investigates uncertainty quantification in large language models (LLMs) for medical applications, emphasizing both technical innovations and philosophical implications.
- **tags** #adaptive #cost #ensemble #preprint

### S391. How to Train a Leader: Hierarchical Reasoning in Multi-Agent LLMs

- **ID** `R02803` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2507.08960
- **文件** `documents/arXiv_2507.08960.pdf` · **文本** `extraction/text/arXiv_2507.08960.txt`
- **链接** https://arxiv.org/abs/2507.08960
- **内容** Large Language Models (LLMs) have achieved strong performance on a wide range of complex reasoning tasks, yet further gains are often possible by leveraging the complementary strengths of multiple models.
- **tags** #benchmark #cost #mmlu #multi-agent #preprint #rag

### S392. Patient-Zero: Scaling Synthetic Patient Agents to Real-World Distributions without Real Patient Data

- **ID** `R02849` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.11078
- **文件** `documents/arXiv_2509.11078.pdf` · **文本** `extraction/text/arXiv_2509.11078.txt`
- **链接** https://arxiv.org/abs/2509.11078
- **内容** Synthetic data generation with Large Language Models (LLMs) has emerged as a promising solution in the medical domain to mitigate data scarcity and privacy constraints.
- **tags** #adaptive #benchmark #medqa #mmlu #preprint #role-play #safety

### S393. !MSA at AraHealthQA 2025 Shared Task: Enhancing LLM Performance for Arabic Clinical Question Answering through Prompt Engineering and Ensemble Learning

- **ID** `R02895` · **年份** 2025 · **发表于** ArabicNLP · **arXiv** 2509.11365
- **文件** `documents/arXiv_2509.11365.pdf` · **文本** `extraction/text/arXiv_2509.11365.txt`
- **链接** https://arxiv.org/abs/2509.11365
- **内容** We present our systems for Track 2 (General Arabic Health QA, MedArabiQ) of the AraHealthQA-2025 shared task, where our methodology secured 2nd place in both Sub-Task 1 (multiple-choice question answering) and Sub-Task 2 (open-ended question answering) in Arabic clinical contexts.
- **tags** #ensemble #rag #role-play #safety

### S394. GraphMed-LT: Patient-Specific Graph Memory with Latent Clinical Thought Refinement for Multi-Turn Medical Conversations

- **ID** `R02922` · **年份** 2025 · **发表于** NR · **arXiv** 2510.03536
- **文件** `documents/arXiv_2510.03536.pdf` · **文本** `extraction/text/arXiv_2510.03536.txt`
- **链接** https://arxiv.org/abs/2510.03536
- **内容** Multi-turn medical question answering (QA) aims to model realistic clinical diagnosis, where a doctor gathers patient information across multiple turns of conversation.
- **tags** #benchmark #cost #diagnosis #preprint #rag #verify

### S395. Quantifying and Mitigating Selection Bias in LLMs: A Transferable LoRA Fine-Tuning and Efficient Majority Voting Approach

- **ID** `R02943` · **年份** 2025 · **发表于** IJCNLP-AACL · **arXiv** 2511.21709
- **文件** `documents/arXiv_2511.21709.pdf` · **文本** `extraction/text/arXiv_2511.21709.txt`
- **链接** https://arxiv.org/abs/2511.21709
- **内容** Multiple Choice Question (MCQ) answering is a widely used method for evaluating the performance of Large Language Models (LLMs).
- **tags** #benchmark #cost #ensemble #safety

### S396. MedKGent: A Large Language Model Agent Framework for Constructing Temporally Evolving Medical Knowledge Graph

- **ID** `R02945` · **年份** 2025 · **发表于** npj Digital Medicine · **DOI** 10.1038/s41746-026-03058-7 · **arXiv** 2508.12393
- **文件** `documents/arXiv_2508.12393.pdf` · **文本** `extraction/text/arXiv_2508.12393.txt`
- **链接** https://doi.org/10.1038/s41746-026-03058-7
- **内容** The rapid expansion of medical literature challenges the scalable structuring of domain knowledge. Knowledge Graphs (KGs) offer a solution, yet current construction methods lack generalizability and ignore the temporal dynamics of evolving knowledge.
- **tags** #adaptive #benchmark #rag

### S397. MedSyn: Enhancing Diagnostics with Human-AI Collaboration

- **ID** `R02990` · **年份** 2025 · **发表于** HHAI Workshops · **arXiv** 2506.14774
- **文件** `documents/arXiv_2506.14774.pdf` · **文本** `extraction/text/arXiv_2506.14774.txt`
- **链接** https://arxiv.org/abs/2506.14774
- **内容** Clinical decision-making is inherently complex, often influenced by cognitive biases, incomplete information, and case ambiguity.
- **tags** #adaptive #diagnosis #safety #tools #verify

### S398. Empowering Medical Multi-Agents with Clinical Consultation Flow for Dynamic Diagnosis

- **ID** `R03016` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2503.16547
- **文件** `documents/arXiv_2503.16547.pdf` · **文本** `extraction/text/arXiv_2503.16547.txt`
- **链接** https://arxiv.org/abs/2503.16547
- **内容** Traditional AI-based healthcare systems often rely on single-modal data, limiting diagnostic accuracy due to incomplete information.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #preprint

### S399. DFPE: A Diverse Fingerprint Ensemble for Enhancing LLM Performance

- **ID** `R03047` · **年份** 2025 · **发表于** Conference of the European Chapter of the Association for Computational Linguistics · **arXiv** 2501.17479
- **文件** `documents/arXiv_2501.17479.pdf` · **文本** `extraction/text/arXiv_2501.17479.txt`
- **链接** https://arxiv.org/abs/2501.17479
- **内容** Large Language Models (LLMs) have shown remarkable capabilities across various natural language processing tasks but often struggle to excel uniformly in diverse or complex domains.
- **tags** #adaptive #benchmark #ensemble #mmlu #rag

### S400. HALO: Hierarchical Autonomous Logic-Oriented Orchestration for Multi-Agent LLM Systems

- **ID** `R03060` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.13516
- **文件** `documents/arXiv_2505.13516.pdf` · **文本** `extraction/text/arXiv_2505.13516.txt`
- **链接** https://arxiv.org/abs/2505.13516
- **内容** Recent advancements in Multi-Agent Systems (MAS) powered by Large Language Models (LLMs) have demonstrated tremendous potential in diverse task scenarios.
- **tags** #adaptive #benchmark #mmlu #multi-agent #preprint #rag #verify

### S401. Towards Conversational AI for Disease Management

- **ID** `R03086` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2503.06074
- **文件** `documents/arXiv_2503.06074.pdf` · **文本** `extraction/text/arXiv_2503.06074.txt`
- **链接** https://arxiv.org/abs/2503.06074
- **内容** While large language models (LLMs) have shown promise in diagnostic dialogue, their capabilities for effective management reasoning - including disease progression, therapeutic response, and safe medication prescription - remain under-explored.
- **tags** #benchmark #diagnosis #difficulty #preprint #rag #role-play #tools

### S402. QM-ToT: A Medical Tree of Thoughts Reasoning Framework for Quantized Model

- **ID** `R03114` · **年份** 2025 · **发表于** Poster Volume 0007 The 2026 Twenty-Second International Conference on Intelligent Computing July 23-26, 2026 Toronto, Canada · **arXiv** 2504.12334
- **文件** `documents/arXiv_2504.12334.pdf` · **文本** `extraction/text/arXiv_2504.12334.txt`
- **链接** https://arxiv.org/abs/2504.12334
- **内容** Large language models (LLMs) have achieved substantial progress in biomedical question answering.
- **tags** #benchmark #difficulty #medqa #small-model #usmle

### S403. MedMMV: A Controllable Multimodal Multi-Agent Framework for Reliable and Verifiable Clinical Reasoning

- **ID** `R03125` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.24314
- **文件** `documents/arXiv_2509.24314.pdf` · **文本** `extraction/text/arXiv_2509.24314.txt`
- **链接** https://arxiv.org/abs/2509.24314
- **内容** Recent progress in multimodal large language models (MLLMs) has demonstrated promising performance on medical benchmarks and in preliminary trials as clinical assistants.
- **tags** #benchmark #diagnosis #ensemble #multi-agent #preprint #safety #verify

### S404. Bridging Clinical Narratives and ACR Appropriateness Guidelines: A Multi-Agent RAG System for Medical Imaging Decisions

- **ID** `R03151` · **年份** 2025 · **发表于** NR · **arXiv** 2510.04969
- **文件** `documents/arXiv_2510.04969.pdf` · **文本** `extraction/text/arXiv_2510.04969.txt`
- **链接** https://arxiv.org/abs/2510.04969
- **内容** The selection of appropriate medical imaging procedures is a critical and complex clinical decision, guided by extensive evidence-based standards such as the ACR Appropriateness Criteria (ACR-AC).
- **tags** #benchmark #cost #difficulty #multi-agent #preprint #rag #verify

### S405. Teaching large language models to reason like expert diagnosticians

- **ID** `R03197` · **年份** 2025 · **发表于** NR · **arXiv** 2509.12194
- **文件** `documents/arXiv_2509.12194.pdf` · **文本** `extraction/text/arXiv_2509.12194.txt`
- **链接** https://arxiv.org/abs/2509.12194
- **内容** Differential diagnosis is an iterative process that integrates patient information with broader medical knowledge.
- **tags** #benchmark #diagnosis #preprint

### S406. Agentic AI for Clinical Decision Support: Real-Time Diagnosis, Triage, and Treatment Planning

- **ID** `R03207` · **年份** 2025 · **发表于** International Journal of Scientific Research in Science Engineering and Technology · **DOI** 10.32628/ijsrset251265
- **文件** `documents/DOI_10_32628_ijsrset251265.pdf` · **文本** `extraction/text/DOI_10_32628_ijsrset251265.txt`
- **链接** https://doi.org/10.32628/ijsrset251265
- **内容** Clinical decision-making often involves navigating complex data, rapidly changing patient conditions, and the need for precise, context-aware recommendations.
- **tags** #adaptive #benchmark #cost #diagnosis #difficulty #rag #role-play

### S407. Neural at ArchEHR-QA 2025: Agentic Prompt Optimization for Evidence-Grounded Clinical Question Answering

- **ID** `R03223` · **年份** 2025 · **发表于** Proceedings of the 24th Workshop on Biomedical Language Processing (Shared Tasks) · **DOI** 10.18653/v1/2025.bionlp-share.13 · **arXiv** 2506.10751
- **文件** `documents/arXiv_2506.10751.pdf` · **文本** `extraction/text/arXiv_2506.10751.txt`
- **链接** https://doi.org/10.18653/v1/2025.bionlp-share.13
- **内容** Automated question answering (QA) over electronic health records (EHRs) can bridge critical information gaps for clinicians and patients, yet it demands both precise evidence retrieval and faithful answer generation under limited supervision.
- **tags** #cost #rag #verify

### S408. MASPRM: Multi-Agent System Process Reward Model

- **ID** `R03256` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.24803
- **文件** `documents/arXiv_2510.24803.pdf` · **文本** `extraction/text/arXiv_2510.24803.txt`
- **链接** https://arxiv.org/abs/2510.24803
- **内容** Inference-time search over multi-agent systems (MAS) wastes compute when it cannot identify which agent's intermediate message advanced progress.
- **tags** #benchmark #cost #mmlu #multi-agent #preprint #small-model

### S409. Fathom-DeepResearch: Unlocking Long Horizon Information Retrieval and Synthesis for SLMs

- **ID** `R03457` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.24107
- **文件** `documents/arXiv_2509.24107.pdf` · **文本** `extraction/text/arXiv_2509.24107.txt`
- **链接** https://arxiv.org/abs/2509.24107
- **内容** Tool-integrated reasoning has emerged as a key focus for enabling agentic applications. Among these, DeepResearch Agents have gained significant attention for their strong performance on complex, open-ended information-seeking tasks.
- **tags** #benchmark #medqa #multi-agent #preprint #rag #small-model #tools #verify

### S410. Belief-Calibrated Multi-Agent Consensus Seeking for Complex NLP Tasks

- **ID** `R03491` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2510.06307
- **文件** `documents/arXiv_2510.06307.pdf` · **文本** `extraction/text/arXiv_2510.06307.txt`
- **链接** https://arxiv.org/abs/2510.06307
- **内容** A multi-agent system (MAS) enhances its capacity to solve complex natural language processing (NLP) tasks through collaboration among multiple agents, where consensus-seeking serves as a fundamental mechanism.
- **tags** #benchmark #mmlu #multi-agent

### S411. DoctorRAG: Medical RAG Fusing Knowledge with Patient Analogy through Textual Gradients

- **ID** `R03495` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.19538
- **文件** `documents/arXiv_2505.19538.pdf` · **文本** `extraction/text/arXiv_2505.19538.txt`
- **链接** https://arxiv.org/abs/2505.19538
- **内容** Existing medical RAG systems mainly leverage knowledge from medical knowledge bases, neglecting the crucial role of experiential knowledge derived from similar patient cases -- a key component of human clinical reasoning.
- **tags** #multi-agent #preprint #rag #verify

### S412. CALM: Unleashing the Cross-Lingual Self-Aligning Ability of Language Model Question Answering

- **ID** `R03523` · **年份** 2025 · **发表于** NR · **arXiv** 2501.18457
- **文件** `documents/arXiv_2501.18457.pdf` · **文本** `extraction/text/arXiv_2501.18457.txt`
- **链接** https://arxiv.org/abs/2501.18457
- **内容** Large Language Models (LLMs) are pretrained on extensive multilingual corpora to acquire both language-specific cultural knowledge and general knowledge.
- **tags** #benchmark #medqa #preprint #rag

### S413. MedTrust-RAG: Evidence Verification and Trust Alignment for Biomedical Question Answering

- **ID** `R03530` · **年份** 2025 · **发表于** NR · **arXiv** 2510.14400
- **文件** `documents/arXiv_2510.14400.pdf` · **文本** `extraction/text/arXiv_2510.14400.txt`
- **链接** https://arxiv.org/abs/2510.14400
- **内容** Biomedical question answering (QA) requires accurate interpretation of complex medical knowledge.
- **tags** #preprint #rag #safety #verify

### S414. First, do NOHARM: a medical safety benchmark and randomized study of physician and AI teaming on clinical consultations

- **ID** `R03532` · **年份** 2025 · **发表于** NR · **arXiv** 2512.01241
- **文件** `documents/arXiv_2512.01241.pdf` · **文本** `extraction/text/arXiv_2512.01241.txt`
- **链接** https://arxiv.org/abs/2512.01241
- **内容** Large language models (LLMs) and medical AI tools are routinely used by physicians and patients for medical advice, yet their clinical safety profiles remain poorly characterized.
- **tags** #benchmark #multi-agent #preprint #rag #role-play #safety #tools

### S415. OrthoTraceGLM: A Knowledge-Traced Large Language Model for Orthopedic Consultation

- **ID** `R03666` · **年份** 2025 · **发表于** 2025 China Automation Congress (CAC) · **DOI** 10.1109/cac67268.2025.11486713
- **文件** `documents/DOI_10_1109_cac67268_2025_11486713.pdf` · **文本** `extraction/text/DOI_10_1109_cac67268_2025_11486713.txt`
- **链接** https://doi.org/10.1109/cac67268.2025.11486713
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S416. CP-Env: Evaluating Large Language Models on Clinical Pathways in a Controllable Hospital Environment

- **ID** `R04768` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.10206
- **文件** `documents/arXiv_2512.10206.pdf` · **文本** `extraction/text/arXiv_2512.10206.txt`
- **链接** https://arxiv.org/abs/2512.10206
- **内容** Medical care follows complex clinical pathways that extend beyond isolated physician-patient encounters, emphasizing decision-making and transitions between different stages.
- **tags** #adaptive #benchmark #diagnosis #difficulty #preprint #role-play #safety #tools #verify

### S417. E-valuator: Reliable Agent Verifiers with Sequential Hypothesis Testing

- **ID** `R04772` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2512.03109
- **文件** `documents/arXiv_2512.03109.pdf` · **文本** `extraction/text/arXiv_2512.03109.txt`
- **链接** https://arxiv.org/abs/2512.03109
- **内容** Agentic AI systems execute a sequence of actions, such as reasoning steps or tool calls, in response to a user prompt.
- **tags** #benchmark #cost #preprint #tools #verify

### S418. iMAD: Intelligent Multi-Agent Debate for Efficient and Accurate LLM Inference

- **ID** `R04775` · **年份** 2025 · **发表于** AAAI Conference on Artificial Intelligence · **arXiv** 2511.11306
- **文件** `documents/arXiv_2511.11306.pdf` · **文本** `extraction/text/arXiv_2511.11306.txt`
- **链接** https://arxiv.org/abs/2511.11306
- **内容** Large Language Model (LLM) agent systems have advanced rapidly, driven by their strong generalization in zero-shot settings.
- **tags** #cost #debate #multi-agent #rag

### S419. The Geometry of Dialogue: Graphing Language Models to Reveal Synergistic Teams for Multi-Agent Collaboration

- **ID** `R04783` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.26352
- **文件** `documents/arXiv_2510.26352.pdf` · **文本** `extraction/text/arXiv_2510.26352.txt`
- **链接** https://arxiv.org/abs/2510.26352
- **内容** While a multi-agent approach based on large language models (LLMs) represents a promising strategy to surpass the capabilities of single models, its success is critically dependent on synergistic team composition.
- **tags** #benchmark #multi-agent #preprint #verify

### S420. Towards Scalable Oversight via Partitioned Human Supervision

- **ID** `R04785` · **年份** 2025 · **发表于** NR · **arXiv** 2510.22500
- **文件** `documents/arXiv_2510.22500.pdf` · **文本** `extraction/text/arXiv_2510.22500.txt`
- **链接** https://arxiv.org/abs/2510.22500
- **内容** As artificial intelligence (AI) systems approach and surpass expert human performance across a broad range of tasks, obtaining high-quality human supervision for evaluation and training becomes increasingly challenging.
- **tags** #benchmark #preprint #safety

### S421. Automated Composition of Agents: A Knapsack Approach for Agentic Component Selection

- **ID** `R04787` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2510.16499
- **文件** `documents/arXiv_2510.16499.pdf` · **文本** `extraction/text/arXiv_2510.16499.txt`
- **链接** https://arxiv.org/abs/2510.16499
- **内容** Designing effective agentic systems requires the seamless composition and integration of agents, tools, and models within dynamic and uncertain environments. Most existing methods rely on static, semantic retrieval approaches for tool or agent discovery.
- **tags** #adaptive #benchmark #cost #multi-agent #rag #tools

### S422. Don't Throw Away Your Pretrained Model

- **ID** `R04790` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.09913
- **文件** `documents/arXiv_2510.09913.pdf` · **文本** `extraction/text/arXiv_2510.09913.txt`
- **链接** https://arxiv.org/abs/2510.09913
- **内容** Alignment training has tradeoffs: it helps language models (LMs) gain in reasoning and instruction following but might lose out on skills such as creativity and calibration, where unaligned base models are better at.
- **tags** #adaptive #preprint #rag

### S423. CaRT: Teaching LLM Agents to Know When They Know Enough

- **ID** `R04791` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.08517
- **文件** `documents/arXiv_2510.08517.pdf` · **文本** `extraction/text/arXiv_2510.08517.txt`
- **链接** https://arxiv.org/abs/2510.08517
- **内容** Many tasks require learned models to strategically gather relevant information over multiple rounds of interaction before actually acting on a task.
- **tags** #cost #diagnosis #preprint

### S424. In-the-Flow Agentic System Optimization for Effective Planning and Tool Use

- **ID** `R04794` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.05592
- **文件** `documents/arXiv_2510.05592.pdf` · **文本** `extraction/text/arXiv_2510.05592.txt`
- **链接** https://arxiv.org/abs/2510.05592
- **内容** Outcome-driven reinforcement learning has advanced reasoning in large language models (LLMs), but prevailing tool-augmented approaches train a single, monolithic policy that interleaves thoughts and tool calls under full context; this scales poorly with long horizons and diverse tools and generalizes weakly to new scenarios.
- **tags** #adaptive #benchmark #preprint #rag #small-model #tools #verify

### S425. Eigen-1: Adaptive Multi-Agent Refinement with Monitor-Based RAG for Scientific Reasoning

- **ID** `R04798` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.21193
- **文件** `documents/arXiv_2509.21193.pdf` · **文本** `extraction/text/arXiv_2509.21193.txt`
- **链接** https://arxiv.org/abs/2509.21193
- **内容** Large language models (LLMs) have recently shown strong progress on scientific reasoning, yet two major bottlenecks remain. First, explicit retrieval fragments reasoning, imposing a hidden"tool tax"of extra tokens and steps.
- **tags** #adaptive #cost #ensemble #multi-agent #preprint #rag #tools #verify

### S426. MArgE: Meshing Argumentative Evidence from Multiple Large Language Models for Justifiable Claim Verification

- **ID** `R04807` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.02584
- **文件** `documents/arXiv_2508.02584.pdf` · **文本** `extraction/text/arXiv_2508.02584.txt`
- **链接** https://arxiv.org/abs/2508.02584
- **内容** Leveraging outputs from multiple large language models (LLMs) is emerging as a method for harnessing their power across a wide range of tasks while mitigating their capacity for making errors, e.g., hallucinations.
- **tags** #debate #multi-agent #preprint #rag #safety #small-model #verify

### S427. Conformal Information Pursuit for Interactively Guiding Large Language Models

- **ID** `R04811` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2507.03279
- **文件** `documents/arXiv_2507.03279.pdf` · **文本** `extraction/text/arXiv_2507.03279.txt`
- **链接** https://arxiv.org/abs/2507.03279
- **内容** A significant use case of instruction-finetuned Large Language Models (LLMs) is to solve question-answering tasks interactively.
- **tags** #difficulty #rag

### S428. Read Quietly, Think Aloud: Decoupling Comprehension and Reasoning in LLMs

- **ID** `R04812` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2507.03327
- **文件** `documents/arXiv_2507.03327.pdf` · **文本** `extraction/text/arXiv_2507.03327.txt`
- **链接** https://arxiv.org/abs/2507.03327
- **内容** Large Language Models (LLMs) have demonstrated remarkable proficiency in understanding text and generating high-quality responses.
- **tags** #benchmark #cost #preprint #rag #verify

### S429. MAM: Modular Multi-Agent Framework for Multi-Modal Medical Diagnosis via Role-Specialized Collaboration

- **ID** `R04814` · **年份** 2025 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2506.19835
- **文件** `documents/arXiv_2506.19835.pdf` · **文本** `extraction/text/arXiv_2506.19835.txt`
- **链接** https://arxiv.org/abs/2506.19835
- **内容** Recent advancements in medical Large Language Models (LLMs) have showcased their powerful reasoning and diagnostic capabilities.
- **tags** #benchmark #cost #diagnosis #multi-agent #rag #role-play

### S430. Tiered Agentic Oversight: A Hierarchical Multi-Agent System for Healthcare Safety

- **ID** `R04815` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2506.12482
- **文件** `documents/arXiv_2506.12482.pdf` · **文本** `extraction/text/arXiv_2506.12482.txt`
- **链接** https://arxiv.org/abs/2506.12482
- **内容** Large language models (LLMs) deployed as agents introduce significant safety risks in clinical settings due to their potential for error and single points of failure.
- **tags** #adaptive #benchmark #difficulty #multi-agent #preprint #role-play #safety

### S431. MedSentry: Understanding and Mitigating Safety Risks in Medical LLM Multi-Agent Systems

- **ID** `R04821` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.20824
- **文件** `documents/arXiv_2505.20824.pdf` · **文本** `extraction/text/arXiv_2505.20824.txt`
- **链接** https://arxiv.org/abs/2505.20824
- **内容** As large language models (LLMs) are increasingly deployed in healthcare, ensuring their safety, particularly within collaborative multi-agent configurations, is paramount.
- **tags** #benchmark #debate #multi-agent #preprint #role-play #safety #verify

### S432. The Avengers: A Simple Recipe for Uniting Smaller Language Models to Challenge Proprietary Giants

- **ID** `R04822` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.19797
- **文件** `documents/arXiv_2505.19797.pdf` · **文本** `extraction/text/arXiv_2505.19797.txt`
- **链接** https://arxiv.org/abs/2505.19797
- **内容** Proprietary giants are increasingly dominating the race for ever-larger language models. Can open-source, smaller models remain competitive across a broad range of tasks?
- **tags** #ensemble #preprint #rag #small-model

### S433. X-MAS: Towards Building Multi-Agent Systems with Heterogeneous LLMs

- **ID** `R04823` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.16997
- **文件** `documents/arXiv_2505.16997.pdf` · **文本** `extraction/text/arXiv_2505.16997.txt`
- **链接** https://arxiv.org/abs/2505.16997
- **内容** LLM-based multi-agent systems (MAS) extend the capabilities of single LLMs by enabling cooperation among multiple specialized agents.
- **tags** #benchmark #multi-agent #preprint

### S434. AgentRxiv: Towards Collaborative Autonomous Research

- **ID** `R04828` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2503.18102
- **文件** `documents/arXiv_2503.18102.pdf` · **文本** `extraction/text/arXiv_2503.18102.txt`
- **链接** https://arxiv.org/abs/2503.18102
- **内容** Progress in scientific discovery is rarely the result of a single"Eureka"moment, but is rather the product of hundreds of scientists incrementally working together toward a common goal.
- **tags** #benchmark #preprint #rag

### S435. Supervising the search process produces reliable and generalizable information-seeking agents

- **ID** `R04835` · **年份** 2025 · **发表于** NR · **arXiv** 2502.13957
- **文件** `documents/arXiv_2502.13957.pdf` · **文本** `extraction/text/arXiv_2502.13957.txt`
- **链接** https://arxiv.org/abs/2502.13957
- **内容** Large language models (LLMs) are transforming web search by shifting from document ranking to synthesizing answers, and are increasingly deployed as autonomous agentic search systems that iteratively interact with external knowledge sources.
- **tags** #benchmark #difficulty #preprint #rag #verify

### S436. MASLab: A Unified and Comprehensive Codebase for LLM-based Multi-Agent Systems

- **ID** `R04889` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.16988
- **文件** `documents/arXiv_2505.16988.pdf` · **文本** `extraction/text/arXiv_2505.16988.txt`
- **链接** https://arxiv.org/abs/2505.16988
- **内容** LLM-based multi-agent systems (MAS) have demonstrated significant potential in enhancing single LLMs to address complex and diverse tasks in practical applications.
- **tags** #benchmark #multi-agent #preprint

### S437. MARK: Memory Augmented Refinement of Knowledge

- **ID** `R04890` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2505.05177
- **文件** `documents/arXiv_2505.05177.pdf` · **文本** `extraction/text/arXiv_2505.05177.txt`
- **链接** https://arxiv.org/abs/2505.05177
- **内容** Large Language Models (LLMs) assist in specialized tasks but struggle to align with evolving domain knowledge without costly fine-tuning.
- **tags** #cost #preprint #rag #role-play #safety #verify

### S438. DyFlow: Dynamic Workflow Framework for Agentic Reasoning

- **ID** `R04949` · **年份** 2025 · **发表于** Neural Information Processing Systems · **arXiv** 2509.26062
- **文件** `documents/arXiv_2509.26062.pdf` · **文本** `extraction/text/arXiv_2509.26062.txt`
- **链接** https://arxiv.org/abs/2509.26062
- **内容** Agent systems based on large language models (LLMs) have shown great potential in complex reasoning tasks, but building efficient and generalizable workflows remains a major challenge.
- **tags** #adaptive #benchmark #cost

### S439. HierSearch: A Hierarchical Enterprise Deep Search Framework Integrating Local and Web Searches

- **ID** `R04955` · **年份** 2025 · **发表于** AAAI Conference on Artificial Intelligence · **arXiv** 2508.08088
- **文件** `documents/arXiv_2508.08088.pdf` · **文本** `extraction/text/arXiv_2508.08088.txt`
- **链接** https://arxiv.org/abs/2508.08088
- **内容** Recently, large reasoning models have demonstrated strong mathematical and coding abilities, and deep search leverages their reasoning capabilities in challenging information retrieval tasks.
- **tags** #benchmark #cost #rag #safety #tools #verify

### S440. Evaluating Large Language Models as Expert Annotators

- **ID** `R04956` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2508.07827
- **文件** `documents/arXiv_2508.07827.pdf` · **文本** `extraction/text/arXiv_2508.07827.txt`
- **链接** https://arxiv.org/abs/2508.07827
- **内容** Textual data annotation, the process of labeling or tagging text with relevant information, is typically costly, time-consuming, and labor-intensive.
- **tags** #benchmark #cost #multi-agent #preprint

### S441. DiSRouter: Distributed Self-Routing for LLM Selections

- **ID** `R04995` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2510.19208
- **文件** `documents/arXiv_2510.19208.pdf` · **文本** `extraction/text/arXiv_2510.19208.txt`
- **链接** https://arxiv.org/abs/2510.19208
- **内容** The proliferation of Large Language Models (LLMs) has created a diverse ecosystem of models with highly varying performance and costs, necessitating effective query routing to balance performance and expense.
- **tags** #adaptive #cost #multi-agent #preprint #rag

### S442. MedBench v4: A Robust and Scalable Benchmark for Evaluating Chinese Medical Language Models, Multimodal Models, and Intelligent Agents

- **ID** `R04999` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2511.14439
- **文件** `documents/arXiv_2511.14439.pdf` · **文本** `extraction/text/arXiv_2511.14439.txt`
- **链接** https://arxiv.org/abs/2511.14439
- **内容** Recent advances in medical large language models (LLMs), multimodal models, and agents demand evaluation frameworks that reflect real clinical workflows and safety constraints.
- **tags** #benchmark #preprint #safety #verify

### S443. KERAP: A Knowledge-Enhanced Reasoning Approach for Accurate Zero-shot Diagnosis Prediction Using Multi-agent LLMs

- **ID** `R00490` · **年份** 2024 · **发表于** AMIA ... Annual Symposium proceedings. AMIA Symposium · **PMID** 41726540 · **arXiv** 2507.02773
- **文件** `documents/arXiv_2507.02773.pdf` · **文本** `extraction/text/arXiv_2507.02773.txt`
- **链接** https://pubmed.ncbi.nlm.nih.gov/41726540/
- **内容** Medical diagnosis prediction plays a critical role in disease detection and personalized healthcare.
- **tags** #cost #diagnosis #multi-agent #rag #role-play #safety #verify

### S444. Simulated patient systems powered by large language model-based AI agents offer potential for transforming medical education

- **ID** `R00605` · **年份** 2024 · **发表于** Communications Medicine · **DOI** 10.1038/s43856-025-01283-x · **PMID** 41420084 · **arXiv** 2409.18924
- **文件** `documents/arXiv_2409.18924.pdf` · **文本** `extraction/text/arXiv_2409.18924.txt`
- **链接** https://doi.org/10.1038/s43856-025-01283-x
- **内容** Simulated patient systems are vital in medical education and research, providing safe, integrative training environments and supporting clinical decision-making.
- **tags** #benchmark #cost #rag #role-play

### S445. A recent evaluation on the performance of LLMs on radiation oncology physics using questions of randomly shuffled options

- **ID** `R00828` · **年份** 2024 · **发表于** Frontiers in Oncology · **DOI** 10.3389/fonc.2025.1557064 · **PMID** 39801618 · **arXiv** 2412.10622
- **文件** `documents/arXiv_2412.10622.pdf` · **文本** `extraction/text/arXiv_2412.10622.txt`
- **链接** https://doi.org/10.3389/fonc.2025.1557064
- **内容** Purpose: We present an updated study evaluating the performance of large language models (LLMs) in answering radiation oncology physics questions, focusing on the recently released models.
- **tags** #benchmark #ensemble

### S446. Divide, Reweight, and Conquer: A Logit Arithmetic Approach for In-Context Learning

- **ID** `R01406` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2410.10074
- **文件** `documents/arXiv_2410.10074.pdf` · **文本** `extraction/text/arXiv_2410.10074.txt`
- **链接** https://arxiv.org/abs/2410.10074
- **内容** In-Context Learning (ICL) emerges as a key feature for Large Language Models (LLMs), allowing them to adapt to new tasks by leveraging task-specific examples without updating model parameters.
- **tags** #cost #ensemble #mmlu #preprint #rag

### S447. MedAide: Information fusion and anatomy of medical intents via LLM-based agent collaboration

- **ID** `R01434` · **年份** 2024 · **发表于** Information Fusion · **DOI** 10.1016/j.inffus.2025.103743 · **arXiv** 2410.12532
- **文件** `documents/arXiv_2410.12532.pdf` · **文本** `extraction/text/arXiv_2410.12532.txt`
- **链接** https://doi.org/10.1016/j.inffus.2025.103743
- **内容** In healthcare intelligence, the ability to fuse heterogeneous, multi-intent information from diverse clinical sources is fundamental to building reliable decision-making systems.
- **tags** #adaptive #benchmark #multi-agent #rag #safety

### S448. G-Designer: Architecting Multi-agent Communication Topologies via Graph Neural Networks

- **ID** `R01440` · **年份** 2024 · **发表于** International Conference on Machine Learning · **DOI** 10.5555/3780338.3783418 · **arXiv** 2410.11782
- **文件** `documents/arXiv_2410.11782.pdf` · **文本** `extraction/text/arXiv_2410.11782.txt`
- **链接** https://doi.org/10.5555/3780338.3783418
- **内容** Recent advancements in large language model (LLM)-based agents have demonstrated that collective intelligence can significantly surpass the capabilities of individual agents, primarily due to well-crafted inter-agent communication topologies.
- **tags** #adaptive #benchmark #cost #debate #difficulty #mmlu #multi-agent #rag

### S449. MedChain: Bridging the Gap Between LLM Agents and Clinical Practice with Interactive Sequence

- **ID** `R01463` · **年份** 2024 · **发表于** Neural Information Processing Systems · **DOI** 10.52202/085713-2498 · **arXiv** 2412.01605
- **文件** `documents/arXiv_2412.01605.pdf` · **文本** `extraction/text/arXiv_2412.01605.txt`
- **链接** https://doi.org/10.52202/085713-2498
- **内容** Clinical decision making (CDM) is a complex, dynamic process crucial to healthcare delivery, yet it remains a significant challenge for artificial intelligence systems.
- **tags** #adaptive #benchmark #rag #role-play

### S450. PromptMind Team at MEDIQA-CORR 2024: Improving Clinical Text Correction with Error Categorization and LLM Ensembles

- **ID** `R01572` · **年份** 2024 · **发表于** Clinical Natural Language Processing Workshop · **arXiv** 2405.08373
- **文件** `documents/arXiv_2405.08373.pdf` · **文本** `extraction/text/arXiv_2405.08373.txt`
- **链接** https://arxiv.org/abs/2405.08373
- **内容** This paper describes our approach to the MEDIQA-CORR shared task, which involves error detection and correction in clinical notes curated by medical professionals.
- **tags** #benchmark #ensemble #rag

### S451. AgentClinic: a multimodal agent benchmark to evaluate AI in simulated clinical environments

- **ID** `R01606` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2405.07960
- **文件** `documents/arXiv_2405.07960.pdf` · **文本** `extraction/text/arXiv_2405.07960.txt`
- **链接** https://arxiv.org/abs/2405.07960
- **内容** Evaluating large language models (LLM) in clinical scenarios is crucial to assessing their potential clinical utility.
- **tags** #adaptive #benchmark #diagnosis #medqa #preprint #rag #safety #tools

### S452. Enhancing Diagnostic Accuracy through Multi-Agent Conversations: Using Large Language Models to Mitigate Cognitive Bias

- **ID** `R01630` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2401.14589
- **文件** `documents/arXiv_2401.14589.pdf` · **文本** `extraction/text/arXiv_2401.14589.txt`
- **链接** https://arxiv.org/abs/2401.14589
- **内容** Background: Cognitive biases in clinical decision-making significantly contribute to errors in diagnosis and suboptimal patient outcomes. Addressing these biases presents a formidable challenge in the medical field.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #preprint #rag #safety

### S453. Adaptive Reasoning and Acting in Medical Language Agents

- **ID** `R01643` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2410.10020
- **文件** `documents/arXiv_2410.10020.pdf` · **文本** `extraction/text/arXiv_2410.10020.txt`
- **链接** https://arxiv.org/abs/2410.10020
- **内容** This paper presents an innovative large language model (LLM) agent framework for enhancing diagnostic accuracy in simulated clinical environments using the AgentClinic benchmark.
- **tags** #adaptive #benchmark #diagnosis #preprint #verify

### S454. ArgMed-Agents: Explainable Clinical Decision Reasoning with LLM Disscusion via Argumentation Schemes

- **ID** `R01817` · **年份** 2024 · **发表于** 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm62325.2024.10822109 · **arXiv** 2403.06294
- **文件** `documents/arXiv_2403.06294.pdf` · **文本** `extraction/text/arXiv_2403.06294.txt`
- **链接** https://doi.org/10.1109/bibm62325.2024.10822109
- **内容** There are two main barriers to using large language models (LLMs) in clinical reasoning. Firstly, while LLMs exhibit significant promise in Natural Language Processing (NLP) tasks, their performance in complex reasoning and planning falls short of expectations.
- **tags** #debate #multi-agent

### S455. From Medprompt to o1: Exploration of Run-Time Strategies for Medical Challenge Problems and Beyond

- **ID** `R01835` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2411.03590
- **文件** `documents/arXiv_2411.03590.pdf` · **文本** `extraction/text/arXiv_2411.03590.txt`
- **链接** https://arxiv.org/abs/2411.03590
- **内容** Run-time steering strategies like Medprompt are valuable for guiding large language models (LLMs) to top performance on challenging tasks.
- **tags** #benchmark #cost #preprint

### S456. Accuracy and Consistency of LLMs in the Registered Dietitian Exam: The Impact of Prompt Engineering and Knowledge Retrieval

- **ID** `R01874` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2408.02964
- **文件** `documents/arXiv_2408.02964.pdf` · **文本** `extraction/text/arXiv_2408.02964.txt`
- **链接** https://arxiv.org/abs/2408.02964
- **内容** Large language models (LLMs) are fundamentally transforming human-facing applications in the health and well-being domains: boosting patient engagement, accelerating clinical decision-making, and facilitating medical education.
- **tags** #benchmark #preprint #rag #safety

### S457. A Demonstration of Adaptive Collaboration of Large Language Models for Medical Decision-Making

- **ID** `R01985` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2411.00248
- **文件** `documents/arXiv_2411.00248.pdf` · **文本** `extraction/text/arXiv_2411.00248.txt`
- **链接** https://arxiv.org/abs/2411.00248
- **内容** Medical Decision-Making (MDM) is a multi-faceted process that requires clinicians to assess complex multi-modal patient data patient, often collaboratively.
- **tags** #adaptive #cost #diagnosis #difficulty #multi-agent #preprint #tools

### S458. ClinicalRAG: Enhancing Clinical Decision Support through Heterogeneous Knowledge Retrieval

- **ID** `R02081` · **年份** 2024 · **发表于** KNOWLLM · **DOI** 10.18653/v1/2024.knowllm-1.6
- **文件** `documents/ACL_2024.knowllm-1.6.pdf` · **文本** `extraction/text/ACL_2024.knowllm-1.6.txt`
- **链接** https://doi.org/10.18653/v1/2024.knowllm-1.6
- **内容** Large Language Models (LLMs) have revolutionized text generation across diverse domains, showcasing an ability to mimic human-like text with remarkable accuracy.
- **tags** #adaptive #diagnosis #multi-agent #rag #safety

### S459. Probabilistic Consensus through Ensemble Validation: A Framework for LLM Reliability

- **ID** `R02092` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2411.06535
- **文件** `documents/arXiv_2411.06535.pdf` · **文本** `extraction/text/arXiv_2411.06535.txt`
- **链接** https://arxiv.org/abs/2411.06535
- **内容** Large Language Models (LLMs) have shown significant advances in text generation but often lack the reliability needed for autonomous deployment in high-stakes domains like healthcare, law, and finance.
- **tags** #cost #ensemble #preprint #verify

### S460. SelectLLM: Query-Aware Efficient Selection Algorithm for Large Language Models

- **ID** `R02100` · **年份** 2024 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2408.08545
- **文件** `documents/arXiv_2408.08545.pdf` · **文本** `extraction/text/arXiv_2408.08545.txt`
- **链接** https://arxiv.org/abs/2408.08545
- **内容** Large language models (LLMs) have been widely adopted due to their remarkable performance across various applications, driving the accelerated development of a large number of diverse models.
- **tags** #benchmark #cost #ensemble #mmlu #safety

### S461. SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents

- **ID** `R02216` · **年份** 2024 · **发表于** Annual Meeting of the Association for Computational Linguistics · **arXiv** 2403.08715
- **文件** `documents/arXiv_2403.08715.pdf` · **文本** `extraction/text/arXiv_2403.08715.txt`
- **链接** https://arxiv.org/abs/2403.08715
- **内容** Humans learn social skills through both imitation and social interaction. This social learning process is largely understudied by existing research on building language agents.
- **tags** #benchmark #difficulty #mmlu #rag #safety #small-model

### S462. Development of a Large Language Model-based Multi-Agent Clinical Decision Support System for Korean Triage and Acuity Scale (KTAS)-Based Triage and Treatment Planning in Emergency Departments

- **ID** `R02275` · **年份** 2024 · **发表于** Advances in Artificial Intelligence and Machine Learning · **arXiv** 2408.07531
- **文件** `documents/arXiv_2408.07531.pdf` · **文本** `extraction/text/arXiv_2408.07531.txt`
- **链接** https://arxiv.org/abs/2408.07531
- **内容** Emergency department (ED) overcrowding and the complexity of rapid decision-making in critical care settings pose significant challenges to healthcare systems worldwide.
- **tags** #benchmark #diagnosis #difficulty #multi-agent #rag #role-play #tools #verify

### S463. Combining Insights From Multiple Large Language Models Improves Diagnostic Accuracy

- **ID** `R02281` · **年份** 2024 · **发表于** NEJM AI · **DOI** 10.1056/aics2400502 · **arXiv** 2402.08806
- **文件** `documents/arXiv_2402.08806.pdf` · **文本** `extraction/text/arXiv_2402.08806.txt`
- **链接** https://doi.org/10.1056/aics2400502
- **内容** Background: Large language models (LLMs) such as OpenAI's GPT-4 or Google's PaLM 2 are proposed as viable diagnostic support tools or even spoken of as replacements for "curbside consults".
- **tags** #diagnosis #ensemble #rag #tools

### S464. AGILE: A Novel Reinforcement Learning Framework of LLM Agents

- **ID** `R02318` · **年份** 2024 · **发表于** Neural Information Processing Systems · **DOI** 10.52202/079017-0170 · **arXiv** 2405.14751
- **文件** `documents/arXiv_2405.14751.pdf` · **文本** `extraction/text/arXiv_2405.14751.txt`
- **链接** https://doi.org/10.52202/079017-0170
- **内容** We introduce a novel reinforcement learning framework of LLM agents named AGILE (AGent that Interacts and Learns from Environments) designed to perform complex conversational tasks with users, leveraging LLMs, memory, tools, and interactions with experts.
- **tags** #medmcqa #rag #small-model #tools

### S465. ClinicalLab: Aligning Agents for Multi-Departmental Clinical Diagnostics in the Real World

- **ID** `R02354` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2406.13890
- **文件** `documents/arXiv_2406.13890.pdf` · **文本** `extraction/text/arXiv_2406.13890.txt`
- **链接** https://arxiv.org/abs/2406.13890
- **内容** LLMs have achieved significant performance progress in various NLP applications. However, LLMs still struggle to meet the strict requirements for accuracy and reliability in the medical field and face many challenges in clinical applications.
- **tags** #benchmark #diagnosis #preprint #safety

### S466. IMAS: A Comprehensive Agentic Approach to Rural Healthcare Delivery

- **ID** `R02388` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2410.12868
- **文件** `documents/arXiv_2410.12868.pdf` · **文本** `extraction/text/arXiv_2410.12868.txt`
- **链接** https://arxiv.org/abs/2410.12868
- **内容** Since the onset of COVID-19, rural communities worldwide have faced significant challenges in accessing healthcare due to the migration of experienced medical professionals to urban centers.
- **tags** #adaptive #benchmark #diagnosis #difficulty #medqa #preprint #pubmedqa #role-play

### S467. SurgBox: Agent-Driven Operating Room Sandbox with Surgery Copilot

- **ID** `R02536` · **年份** 2024 · **发表于** 2024 IEEE International Conference on Big Data (BigData) · **DOI** 10.1109/bigdata62323.2024.10825748 · **arXiv** 2412.05187
- **文件** `documents/arXiv_2412.05187.pdf` · **文本** `extraction/text/arXiv_2412.05187.txt`
- **链接** https://doi.org/10.1109/bigdata62323.2024.10825748
- **内容** Surgical interventions, particularly in neurology, represent complex and high-stakes scenarios that impose substantial cognitive burdens on surgical teams.
- **tags** #rag #safety

### S468. Input Conditioned Graph Generation for Language Agents

- **ID** `R02561` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2406.11555
- **文件** `documents/arXiv_2406.11555.pdf` · **文本** `extraction/text/arXiv_2406.11555.txt`
- **链接** https://arxiv.org/abs/2406.11555
- **内容** Recent progress in Large Language Models (LLMs) and language agents has demonstrated significant promise for various future applications across multiple disciplines.
- **tags** #adaptive #mmlu #preprint

### S469. LLM-TOPLA: Efficient LLM Ensemble by Maximising Diversity

- **ID** `R02577` · **年份** 2024 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2410.03953
- **文件** `documents/arXiv_2410.03953.pdf` · **文本** `extraction/text/arXiv_2410.03953.txt`
- **链接** https://arxiv.org/abs/2410.03953
- **内容** Combining large language models during training or at inference time has shown substantial performance gain over component LLMs.
- **tags** #benchmark #cost #ensemble #mmlu

### S470. Polaris: A Safety-focused LLM Constellation Architecture for Healthcare

- **ID** `R02609` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2403.13313
- **文件** `documents/arXiv_2403.13313.pdf` · **文本** `extraction/text/arXiv_2403.13313.txt`
- **链接** https://arxiv.org/abs/2403.13313
- **内容** We develop Polaris, the first safety-focused LLM constellation for real-time patient-AI healthcare conversations.
- **tags** #benchmark #ensemble #preprint #role-play #safety

### S471. AI Hospital: Benchmarking Large Language Models in a Multi-agent Medical Interaction Simulator

- **ID** `R02719` · **年份** 2024 · **发表于** International Conference on Computational Linguistics · **arXiv** 2402.09742
- **文件** `documents/arXiv_2402.09742.pdf` · **文本** `extraction/text/arXiv_2402.09742.txt`
- **链接** https://arxiv.org/abs/2402.09742
- **内容** Artificial intelligence has significantly advanced healthcare, particularly through large language models (LLMs) that excel in medical question answering benchmarks.
- **tags** #adaptive #benchmark #diagnosis #multi-agent

### S472. RareAgents: Autonomous Multi-disciplinary Team for Rare Disease Diagnosis and Treatment

- **ID** `R02736` · **年份** 2024 · **发表于** AAAI Conference on Artificial Intelligence · **arXiv** 2412.12475
- **文件** `documents/arXiv_2412.12475.pdf` · **文本** `extraction/text/arXiv_2412.12475.txt`
- **链接** https://arxiv.org/abs/2412.12475
- **内容** Rare diseases, despite their low individual incidence, collectively impact around 300 million people worldwide due to the vast number of diseases.
- **tags** #diagnosis #rag #role-play #small-model #tools

### S473. KG4Diagnosis: A Hierarchical Multi-Agent LLM Framework with Knowledge Graph Enhancement for Medical Diagnosis

- **ID** `R02864` · **年份** 2024 · **发表于** AAAI Bridge Program · **arXiv** 2412.16833
- **文件** `documents/arXiv_2412.16833.pdf` · **文本** `extraction/text/arXiv_2412.16833.txt`
- **链接** https://arxiv.org/abs/2412.16833
- **内容** Integrating Large Language Models (LLMs) in healthcare diagnosis demands systematic frameworks that can handle complex medical scenarios while maintaining specialized expertise.
- **tags** #diagnosis #multi-agent #rag

### S474. Evaluating Persona Prompting for Question Answering Tasks

- **ID** `R02952` · **年份** 2024 · **发表于** Security, Privacy and Trust Management · **DOI** 10.5121/csit.2024.141106
- **文件** `documents/DOI_10_5121_csit_2024_141106.pdf` · **文本** `extraction/text/DOI_10_5121_csit_2024_141106.txt`
- **链接** https://doi.org/10.5121/csit.2024.141106
- **内容** Using large language models (LLMs) effectively by applying prompt engineering is a timely research topic due to the advent of highly performant LLMs, such as ChatGPT-4.
- **tags** #benchmark #multi-agent #role-play

### S475. Model Swarms: Collaborative Search to Adapt LLM Experts via Swarm Intelligence

- **ID** `R04842` · **年份** 2024 · **发表于** International Conference on Machine Learning · **arXiv** 2410.11163
- **文件** `documents/arXiv_2410.11163.pdf` · **文本** `extraction/text/arXiv_2410.11163.txt`
- **链接** https://arxiv.org/abs/2410.11163
- **内容** We propose Model Swarms, a collaborative search algorithm to adapt LLMs via swarm intelligence, the collective behavior guiding individual systems. Specifically, Model Swarms starts with a pool of LLM experts and a utility function.
- **tags** 

### S476. ConU: Conformal Uncertainty in Large Language Models with Correctness Coverage Guarantees

- **ID** `R04847` · **年份** 2024 · **发表于** Conference on Empirical Methods in Natural Language Processing · **arXiv** 2407.00499
- **文件** `documents/arXiv_2407.00499.pdf` · **文本** `extraction/text/arXiv_2407.00499.txt`
- **链接** https://arxiv.org/abs/2407.00499
- **内容** Uncertainty quantification (UQ) in natural language generation (NLG) tasks remains an open challenge, exacerbated by the closed-source nature of the latest large language models (LLMs).
- **tags** #benchmark #cost #rag

### S477. Language Models are Alignable Decision-Makers: Dataset and Application to the Medical Triage Domain

- **ID** `R04850` · **年份** 2024 · **发表于** North American Chapter of the Association for Computational Linguistics · **arXiv** 2406.06435
- **文件** `documents/arXiv_2406.06435.pdf` · **文本** `extraction/text/arXiv_2406.06435.txt`
- **链接** https://arxiv.org/abs/2406.06435
- **内容** In difficult decision-making scenarios, it is common to have conflicting opinions among expert human decision-makers as there may not be a single right answer.
- **tags** #difficulty

### S478. On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents

- **ID** `R04896` · **年份** 2024 · **发表于** International Conference on Machine Learning · **arXiv** 2408.00989
- **文件** `documents/arXiv_2408.00989.pdf` · **文本** `extraction/text/arXiv_2408.00989.txt`
- **链接** https://arxiv.org/abs/2408.00989
- **内容** Large language model-based multi-agent systems have shown great abilities across various tasks due to the collaboration of expert agents, each focusing on a specific domain.
- **tags** #multi-agent

### S479. Truth or Deceit? A Bayesian Decoding Game Enhances Consistency and Reliability

- **ID** `R04978` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2410.01064
- **文件** `documents/arXiv_2410.01064.pdf` · **文本** `extraction/text/arXiv_2410.01064.txt`
- **链接** https://arxiv.org/abs/2410.01064
- **内容** Large Language Models (LLMs) often produce outputs that -- though plausible -- can lack consistency and reliability, particularly in ambiguous or complex scenarios.
- **tags** #adaptive #preprint #tools

### S480. PolyRouter: A Multi-LLM Querying System

- **ID** `R04994` · **年份** 2024 · **发表于** arXiv.org · **arXiv** 2408.12320
- **文件** `documents/arXiv_2408.12320.pdf` · **文本** `extraction/text/arXiv_2408.12320.txt`
- **链接** https://arxiv.org/abs/2408.12320
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #adaptive #multi-agent #preprint

### S481. Guidelines For Rigorous Evaluation of Clinical LLMs For Conversational Reasoning

- **ID** `R01251` · **年份** 2023 · **发表于** medRxiv · **DOI** 10.1101/2023.09.12.23295399
- **文件** `documents/DOI_10_1101_2023_09_12_23295399.pdf` · **文本** `extraction/text/DOI_10_1101_2023_09_12_23295399.txt`
- **链接** https://doi.org/10.1101/2023.09.12.23295399
- **内容** The integration of Large Language Models (LLMs) like GPT-4 and GPT-3.5 into clinical diagnostics has the potential to transform patient-doctor interactions. However, the readiness of these models for real-world clinical application remains inadequately tested.
- **tags** #benchmark #diagnosis #preprint #verify

### S482. Methods to Estimate Large Language Model Confidence

- **ID** `R01923` · **年份** 2023 · **发表于** arXiv.org · **arXiv** 2312.03733
- **文件** `documents/arXiv_2312.03733.pdf` · **文本** `extraction/text/arXiv_2312.03733.txt`
- **链接** https://arxiv.org/abs/2312.03733
- **内容** Large Language Models have difficulty communicating uncertainty, which is a significant obstacle to applying LLMs to complex medical tasks. This study evaluates methods to measure LLM confidence when suggesting a diagnosis for challenging clinical vignettes.
- **tags** #benchmark #diagnosis #difficulty #preprint

### S483. A Dynamic LLM-Powered Agent Network for Task-Oriented Agent Collaboration

- **ID** `R02020` · **年份** 2023 · **发表于** arXiv.org · **arXiv** 2310.02170
- **文件** `documents/arXiv_2310.02170.pdf` · **文本** `extraction/text/arXiv_2310.02170.txt`
- **链接** https://arxiv.org/abs/2310.02170
- **内容** Recent studies show that collaborating multiple large language model (LLM) powered agents is a promising way for task solving. However, current approaches are constrained by using a fixed number of agents and static communication structures.
- **tags** #adaptive #cost #mmlu #preprint

### S484. Learning to break: Knowledge-enhanced reasoning in multi-agent debate system

- **ID** `R04861` · **年份** 2023 · **发表于** Neurocomputing · **DOI** 10.1016/j.neucom.2024.129063 · **arXiv** 2312.04854
- **文件** `documents/arXiv_2312.04854.pdf` · **文本** `extraction/text/arXiv_2312.04854.txt`
- **链接** https://doi.org/10.1016/j.neucom.2024.129063
- **内容** Multi-agent debate system (MAD) imitating the process of human discussion in pursuit of truth, aims to align the correct cognition of different agents for the optimal solution.
- **tags** #adaptive #debate #multi-agent #rag #role-play

### S485. Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs

- **ID** `R04863` · **年份** 2023 · **发表于** International Conference on Machine Learning · **arXiv** 2311.17371
- **文件** `documents/arXiv_2311.17371.pdf` · **文本** `extraction/text/arXiv_2311.17371.txt`
- **链接** https://arxiv.org/abs/2311.17371
- **内容** Recent advancements in large language models (LLMs) underscore their potential for responding to inquiries in various domains. However, ensuring that generative agents provide accurate and reliable answers remains an ongoing challenge.
- **tags** #benchmark #cost #debate #difficulty #multi-agent #role-play

### S486. Chain-of-Knowledge: Grounding Large Language Models via Dynamic Knowledge Adapting over Heterogeneous Sources

- **ID** `R04898` · **年份** 2023 · **发表于** International Conference on Learning Representations · **arXiv** 2305.13269
- **文件** `documents/arXiv_2305.13269.pdf` · **文本** `extraction/text/arXiv_2305.13269.txt`
- **链接** https://arxiv.org/abs/2305.13269
- **内容** We present chain-of-knowledge (CoK), a novel framework that augments large language models (LLMs) by dynamically incorporating grounding information from heterogeneous sources. It results in more factual rationales and reduced hallucination in generation.
- **tags** #adaptive #rag #safety

---

## Part 2 · 已获取全文文本（PMC XML，无 PDF）

> 出版商 PDF 拦截程序化下载，但 Europe PMC 提供全文 XML。XML 与文本都在 `documents/fulltext_pmc/`，足够做全文筛选与数据提取。**如需排版 PDF 请手动下载。**

| # | ID | 发表于 | tags | 标题 |
|---|---|---|---|---|
| 487 | `R00275` | Journal of Medical Internet Resear | #benchmark #diagnosis #safety | Patient Cognitive Bias in Large Language Model-Supported Healt |
| 488 | `R00300` | BMC Medical Informatics and Decisi | #diagnosis #multi-agent #role-play | Performance Comparison of a Neuro-Symbolic Large Language Mode |
| 489 | `R00349` | Frontiers in Artificial Intelligen | #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #pubmedqa | Efficient and accurate medical AI: MediLore and MediOut |
| 490 | `R00411` | Neurosurgery practice | #benchmark #diagnosis #tools | A Multi-AI Agent Framework for Interactive Neurosurgical Educa |
| 491 | `R00580` | Cell reports. Medicine | #benchmark #debate #diagnosis #ensemble #medqa #mmlu #pubmedqa #verify | Model confrontation and collaboration: A debate intelligence f |
| 492 | `R00692` | PLOS Digital Health | #adaptive #benchmark #debate #ensemble #multi-agent #rag #tools #usmle #verify | Collaborative intelligence in AI: Evaluating the performance o |
| 493 | `R00798` | Journal of Medical Internet Resear | #adaptive #benchmark #cost #ensemble #medmcqa #medqa #pubmedqa #rag #usmle | Large Language Model Synergy for Ensemble Learning in Medical  |
| 494 | `R00860` | BMC Medical Education | #benchmark #cost #diagnosis #multi-agent #rag #tools | Performance of single-agent and multi-agent language models in |
| 495 | `R00937` | JMIR Medical Informatics | #benchmark #ensemble #tools #verify | Qwen-2.5 Outperforms Other Large Language Models in the Chines |
| 496 | `R00942` | Nature Medicine | #benchmark #debate #ensemble #medmcqa #medqa #mmlu #pubmedqa #rag #role-play #verify | Toward expert-level medical question answering with large lang |
| 497 | `R01072` | medRxiv : the preprint server for  | #adaptive #cost #ensemble #medmcqa #medqa #preprint #pubmedqa #rag #usmle #verify | One LLM is not Enough: Harnessing the Power of Ensemble Learni |
| 498 | `R00457` | Journal of Clinical Medicine | #benchmark #diagnosis #rag #role-play #tools | Performance Comparison of a Neuro-Symbolic Large Language Mode |
| 499 | `R00498` | NPJ digital medicine | #benchmark #cost #diagnosis #medqa #safety #tools #verify | Benchmarking large language model-based agent systems for clin |
| 500 | `R01115` | NPJ digital medicine | #benchmark #difficulty #multi-agent #tools | HealthFlow: automating electronic health record analysis via a |
| 501 | `R00010` | Journal of Medical Internet Resear | #benchmark #rag #safety #verify | Improving Reliability and Explainability of Medical Question A |
| 502 | `R00025` | Neurosurgical review | #role-play | Inter-Model Variability of ChatGPT, Gemini and Claude in Treat |
| 503 | `R00043` | Frontiers in Medicine | #benchmark #cost #diagnosis #difficulty #multi-agent #rag #role-play #safety #verify | A multi-agent GraphRAG framework for pharmacotherapy safety ve |
| 504 | `R00054` | Frontiers in Medicine | #benchmark #cost #difficulty #role-play | Comparative performance of contemporary multimodal large langu |
| 505 | `R00102` | NPJ digital medicine | #ensemble #multi-agent #role-play | Role prompting modulates linguistic style but not clinical dec |
| 506 | `R00113` | Diagnostics (Basel, Switzerland) | #benchmark #cost #rag #safety #small-model | A Self-Controlled Benchmark of Retrieval-Augmented Generation  |
| 507 | `R00126` | Briefings in Bioinformatics | #adaptive #benchmark #multi-agent #rag #safety #tools | GeneGenie: enhancing biomedical question-answering with agenti |
| 508 | `R00134` | Frontiers in medicine | #benchmark #diagnosis #difficulty #multi-agent #rag #role-play | Retrieval-augmented clinical decision support for structured h |
| 509 | `R00226` | JMIR Formative Research | #benchmark #difficulty #rag #usmle | Evaluating Source-Based Large Language Models for Preclinical  |
| 510 | `R00244` | Nature | #benchmark #diagnosis #difficulty #rag #role-play #tools | Towards conversational artificial intelligence for disease man |
| 511 | `R00252` | Journal of Medical Internet Resear | #benchmark #cost #difficulty #ensemble #rag #tools #verify | Assessing Eligibility for Anticancer Drug Health Insurance Rei |
| 512 | `R00254` | Frontiers in Digital Health | #benchmark #cost #multi-agent #safety #verify | Blinded two-phase evaluation of large language models in compl |
| 513 | `R00271` | Diagnostics (Basel, Switzerland) | #benchmark #diagnosis #ensemble | Consensus-Level and Cluster-Adjusted Evaluation of a Large Lan |
| 514 | `R00312` | Journal of clinical medicine | #survey | Artificial Intelligence for American Society of Anesthesiologi |
| 515 | `R00335` | Healthcare Informatics Research | #benchmark #medqa #multi-agent #rag #safety | Multi-Agent System for Early Sepsis Management Support: A Foll |
| 516 | `R00346` | JMIR Medical Informatics | #benchmark #ensemble #rag #safety #verify | A Multiassessment and Multiprofessional Agents Approach for Me |
| 517 | `R00365` | BMC Medical Informatics and Decisi | #benchmark #role-play #verify | Agentic GPT-5.0 system outperforms standard large language mod |
| 518 | `R00387` | NPJ digital medicine | #adaptive #benchmark #diagnosis #medqa #rag #safety #tools | AgentClinic: a multimodal benchmark for tool-using clinical AI |
| 519 | `R00408` | NPJ digital medicine | #benchmark #rag | The effects of multitype prompt engineering for large language |
| 520 | `R00412` | IEEE journal of translational engi | #diagnosis #multi-agent #rag #safety #small-model #verify | Cardiology-Chat: A Multi-LLMs Powered System for Cardiac Diagn |
| 521 | `R00451` | Frontiers in Medicine | #benchmark #diagnosis #ensemble #rag #tools | Performance of large language models on sleep medicine certifi |
| 522 | `R00489` | International Dental Journal | #benchmark #ensemble #rag | Performance of Enhanced Large Language Models on Prosthodontic |
| 523 | `R00514` | Annals of Surgical Oncology | #cost #rag #role-play | St. Gallen International Breast Cancer Consensus-Based Clinica |
| 524 | `R00531` | BMC nursing | #benchmark #diagnosis | How do dialysis nurses and AI reason clinically? A scenario-ba |
| 525 | `R00558` | Journal of medicinal chemistry | #benchmark #multi-agent #rag #safety #tools #verify | Benchmarking Large Language Models for Drug Combination Alerts |
| 526 | `R00578` | NPJ digital medicine | #adaptive #benchmark #multi-agent #rag #role-play #safety | EvoMDT: a self-evolving multi-agent system for structured clin |
| 527 | `R00015` | PLOS Digital Health | #benchmark #cost #difficulty #rag #small-model | The Economics of Accuracy for Medical Reasoning with Large Lan |
| 528 | `R00589` | Frontiers in Medicine | #adaptive #benchmark #rag #safety #tools #verify | A self-correcting Agentic Graph RAG for clinical decision supp |
| 529 | `R00606` | PLOS digital health | #benchmark #ensemble #rag #safety | AI-assisted assessment of the IFSO consensus on obesity manage |
| 530 | `R00645` | JMIR Formative Research | #benchmark #difficulty #rag #role-play #tools | Teaching Clinical Reasoning in Health Care Professions Learner |
| 531 | `R00652` | JMIR Medical Education | #benchmark #tools | Evaluating the Performance of DeepSeek-R1 and DeepSeek-V3 Vers |
| 532 | `R00679` | Frontiers in Neuroscience | #diagnosis #ensemble #multi-agent | LLM-based multi-agent system for neuro-ophthalmic diagnosis an |
| 533 | `R00718` | Nature Biomedical Engineering | #adaptive #benchmark #safety | A collaborative large language model for drug analysis |
| 534 | `R00746` | World Journal of Gastroenterology | #benchmark #cost #diagnosis #safety #tools | DeepGut: A collaborative multimodal large language model frame |
| 535 | `R00788` | European Heart Journal - Digital H | #benchmark | Improving large language models accuracy for aortic stenosis t |
| 536 | `R00797` | Annals of Nuclear Medicine | #benchmark #diagnosis #difficulty #ensemble | Vision-language model performance on the Japanese Nuclear Medi |
| 537 | `R00817` | JAMIA Open | #cost #diagnosis #rag #role-play | Computerized diagnostic decision support systems-Isabel Pro ve |
| 538 | `R00820` | BioData Mining | #benchmark #cost #rag | Enhancing hepatopathy clinical trial efficiency: a secure, lar |
| 539 | `R00822` | Proceedings of the National Academ | #diagnosis #ensemble #rag #safety | Human-AI collectives most accurately diagnose clinical vignett |
| 540 | `R00867` | Korean Journal of Radiology | #benchmark #ensemble | Performance of GPT-4 Turbo and GPT-4o in Korean Society of Rad |
| 541 | `R00896` | NPJ digital medicine | #benchmark #cost #diagnosis #multi-agent #verify | Enhancing diagnostic capability with multi-agents conversation |
| 542 | `R00934` | Journal of medical Internet resear | #multi-agent | Advantages and Inconveniences of a Multi-Agent Large Language  |
| 543 | `R00938` | Scientific reports | #benchmark #rag #safety | Evaluation of LLMs accuracy and consistency in the registered  |
| 544 | `R00925` | Methods of Information in Medicine | #benchmark #cost #rag #role-play | Leveraging Guideline-Based Clinical Decision Support Systems w |
| 545 | `R00930` | Frontiers in artificial intelligen | #benchmark #diagnosis #rag #small-model #verify | Evaluating accuracy and reproducibility of large language mode |
| 546 | `R00971` | Journal of Medical Internet Resear | #adaptive #benchmark #diagnosis #multi-agent #rag #safety | Mitigating Cognitive Biases in Clinical Decision-Making Throug |
| 547 | `R01059` | JMIR medical education | #benchmark #rag | Evaluating Large Language Models for the National Premedical E |
| 548 | `R01064` | JMIR Medical Education | #benchmark #diagnosis #ensemble #rag #tools | Learning to Make Rare and Complex Diagnoses With Generative AI |
| 549 | `R01086` | JAMA network open | #diagnosis #rag #role-play #tools | Leveraging Large Language Models for Decision Support in Perso |

### S487. Patient Cognitive Bias in Large Language Model-Supported Health Consultations: Simulation-Based Comparative Study ★★

- **ID** `R00275` · **年份** 2026 · **发表于** Journal of Medical Internet Research · **DOI** 10.2196/85770 · **PMID** 42275635
- **文件** `documents/fulltext_pmc/PMC13258194.xml` · **文本** `documents/fulltext_pmc/PMC13258194.txt`
- **链接** https://doi.org/10.2196/85770
- **内容** Background Large language models (LLMs) are increasingly used by patients for health information and preliminary medical advice.
- **tags** #benchmark #diagnosis #safety

### S488. Performance Comparison of a Neuro-Symbolic Large Language Model System Versus Conventional AI Models and Human Experts in Cholangitis Management ★★

- **ID** `R00300` · **年份** 2026 · **发表于** BMC Medical Informatics and Decision Making · **DOI** 10.1186/s12911-026-03593-z · **PMID** 42226236
- **文件** `documents/fulltext_pmc/PMC13445689.xml` · **文本** `documents/fulltext_pmc/PMC13445689.txt`
- **链接** https://doi.org/10.1186/s12911-026-03593-z
- **内容** Abstract Background Large language models (LLMs) have shown promising results in medical decision support; Background: Large language models (LLMs) have demonstrated promising outcomes in medical decision support; however, their efficacy in managing complex hepatobiliary conditions remains insufficiently examined.
- **tags** #diagnosis #multi-agent #role-play

### S489. Efficient and accurate medical AI: MediLore and MediOut ★★

- **ID** `R00349` · **年份** 2026 · **发表于** Frontiers in Artificial Intelligence · **DOI** 10.3389/frai.2026.1807268 · **PMID** 42131692
- **文件** `documents/fulltext_pmc/PMC13161059.xml` · **文本** `documents/fulltext_pmc/PMC13161059.txt`
- **链接** https://doi.org/10.3389/frai.2026.1807268
- **内容** Introduction The integration of artificial intelligence (AI) in medical question-answering (QA) systems requires a careful balance between diagnostic accuracy and computational efficiency.
- **tags** #benchmark #cost #diagnosis #ensemble #medmcqa #medqa #pubmedqa

### S490. A Multi-AI Agent Framework for Interactive Neurosurgical Education and Evaluation: From Vignettes to Virtual Conversations ★★

- **ID** `R00411` · **年份** 2026 · **发表于** Neurosurgery practice · **DOI** 10.1101/2025.08.20.25334084 · **PMID** 41982325
- **文件** `documents/fulltext_pmc/PMC13075903.xml` · **文本** `documents/fulltext_pmc/PMC13075903.txt`
- **链接** https://doi.org/10.1101/2025.08.20.25334084
- **内容** Background and objectives Traditional medical board examinations present clinical information in static vignettes with multiple-choices (MC), fundamentally different from how physicians gather and integrate data in practice.
- **tags** #benchmark #diagnosis #tools

### S491. Model confrontation and collaboration: A debate intelligence framework for enhancing medical reasoning in large language models ★★

- **ID** `R00580` · **年份** 2026 · **发表于** Cell reports. Medicine · **DOI** 10.1016/j.xcrm.2025.102547 · **PMID** 41494532
- **文件** `documents/fulltext_pmc/PMC12866169.xml` · **文本** `documents/fulltext_pmc/PMC12866169.txt`
- **链接** https://doi.org/10.1016/j.xcrm.2025.102547
- **内容** Summary Medical reasoning is fundamental to clinical decision-making, underpinning tasks such as patient communication, diagnosis, and treatment planning.
- **tags** #benchmark #debate #diagnosis #ensemble #medqa #mmlu #pubmedqa #verify

### S492. Collaborative intelligence in AI: Evaluating the performance of a council of AIs on the USMLE ★★

- **ID** `R00692` · **年份** 2025 · **发表于** PLOS Digital Health · **DOI** 10.1101/2025.02.17.25322388 · **PMID** 41066364
- **文件** `documents/fulltext_pmc/PMC12510544.xml` · **文本** `documents/fulltext_pmc/PMC12510544.txt`
- **链接** https://doi.org/10.1101/2025.02.17.25322388
- **内容** The variability in responses generated by Large Language Models (LLMs) like OpenAI’s GPT-4 poses challenges in ensuring consistent accuracy on medical knowledge assessments, such as the United States Medical Licensing Exam (USMLE).
- **tags** #adaptive #benchmark #debate #ensemble #multi-agent #rag #tools #usmle #verify

### S493. Large Language Model Synergy for Ensemble Learning in Medical Question Answering: Design and Evaluation Study ★★

- **ID** `R00798` · **年份** 2025 · **发表于** Journal of Medical Internet Research · **DOI** 10.2196/70080 · **PMID** 40658884
- **文件** `documents/fulltext_pmc/PMC12337233.xml` · **文本** `documents/fulltext_pmc/PMC12337233.txt`
- **链接** https://doi.org/10.2196/70080
- **内容** Background Large language models (LLMs) have demonstrated remarkable capabilities in natural language processing tasks, including medical question-answering (QA). However, individual LLMs often exhibit varying performance across different medical QA datasets.
- **tags** #adaptive #benchmark #cost #ensemble #medmcqa #medqa #pubmedqa #rag #usmle

### S494. Performance of single-agent and multi-agent language models in Spanish language medical competency exams ★★

- **ID** `R00860` · **年份** 2025 · **发表于** BMC Medical Education · **DOI** 10.1186/s12909-025-07250-3 · **PMID** 40336004
- **文件** `documents/fulltext_pmc/PMC12057199.xml` · **文本** `documents/fulltext_pmc/PMC12057199.txt`
- **链接** https://doi.org/10.1186/s12909-025-07250-3
- **内容** Background Large language models (LLMs) like GPT-4o have shown promise in advancing medical decision-making and education. However, their performance in Spanish-language medical contexts remains underexplored.
- **tags** #benchmark #cost #diagnosis #multi-agent #rag #tools

### S495. Qwen-2.5 Outperforms Other Large Language Models in the Chinese National Nursing Licensing Examination: Retrospective Cross-Sectional Comparative Study ★★

- **ID** `R00937` · **年份** 2025 · **发表于** JMIR Medical Informatics · **DOI** 10.2196/63731 · **PMID** 39793017
- **文件** `documents/fulltext_pmc/PMC11759905.xml` · **文本** `documents/fulltext_pmc/PMC11759905.txt`
- **链接** https://doi.org/10.2196/63731
- **内容** Background Large language models (LLMs) have been proposed as valuable tools in medical education and practice.
- **tags** #benchmark #ensemble #tools #verify

### S496. Toward expert-level medical question answering with large language models ★★

- **ID** `R00942` · **年份** 2025 · **发表于** Nature Medicine · **DOI** 10.1038/s41591-024-03423-7 · **PMID** 39779926
- **文件** `documents/fulltext_pmc/PMC11922739.xml` · **文本** `documents/fulltext_pmc/PMC11922739.txt`
- **链接** https://doi.org/10.1038/s41591-024-03423-7
- **内容** Large language models (LLMs) have shown promise in medical question answering, with Med-PaLM being the first to exceed a ‘passing’ score in United States Medical Licensing Examination style questions.
- **tags** #benchmark #debate #ensemble #medmcqa #medqa #mmlu #pubmedqa #rag #role-play #verify

### S497. One LLM is not Enough: Harnessing the Power of Ensemble Learning for Medical Question Answering ★★

- **ID** `R01072` · **年份** 2023 · **发表于** medRxiv : the preprint server for health sciences · **DOI** 10.1101/2023.12.21.23300380 · **PMID** 38196648
- **文件** `documents/fulltext_pmc/PMC10775333.xml` · **文本** `documents/fulltext_pmc/PMC10775333.txt`
- **链接** https://doi.org/10.1101/2023.12.21.23300380
- **内容** ABSTRACT Objective To enhance the accuracy and reliability of diverse medical question-answering (QA) tasks and investigate efficient approaches deploying the Large Language Models (LLM) technologies, We developed a novel ensemble learning pipeline by utilizing state-of-the-art LLMs, focusing on improving performance on diverse medical QA datasets.
- **tags** #adaptive #cost #ensemble #medmcqa #medqa #preprint #pubmedqa #rag #usmle #verify

### S498. Performance Comparison of a Neuro-Symbolic Large Language Model System Versus Human Experts in Acute Cholecystitis Management ★

- **ID** `R00457` · **年份** 2026 · **发表于** Journal of Clinical Medicine · **DOI** 10.3390/jcm15051730 · **PMID** 41827149
- **文件** `documents/fulltext_pmc/PMC12986065.xml` · **文本** `documents/fulltext_pmc/PMC12986065.txt`
- **链接** https://doi.org/10.3390/jcm15051730
- **内容** Background/Objectives: Large language models (LLMs) have shown promising results in medical decision support; however, their effectiveness in managing acute cholecystitis and other gallbladder diseases remains insufficiently examined.
- **tags** #benchmark #diagnosis #rag #role-play #tools

### S499. Benchmarking large language model-based agent systems for clinical decision tasks ★

- **ID** `R00498` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-02443-6 · **PMID** 41708802
- **文件** `documents/fulltext_pmc/PMC13031301.xml` · **文本** `documents/fulltext_pmc/PMC13031301.txt`
- **链接** https://doi.org/10.1038/s41746-026-02443-6
- **内容** Agentic artificial intelligence (AI) systems, designed to autonomously reason, plan, and invoke tools, have shown promise in healthcare, yet systematic benchmarking of their real-world performance remains limited.
- **tags** #benchmark #cost #diagnosis #medqa #safety #tools #verify

### S500. HealthFlow: automating electronic health record analysis via a strategically self-evolving multi-agent framework ★

- **ID** `R01115` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-03097-0 · **PMID** 42660985
- **文件** `documents/fulltext_pmc/PMC13522557.xml` · **文本** `documents/fulltext_pmc/PMC13522557.txt`
- **链接** https://doi.org/10.1038/s41746-026-03097-0
- **内容** Electronic health records (EHRs) are a rich source of real-world clinical data, but turning them into valid analyses remains slow, brittle, and expert-intensive.
- **tags** #benchmark #difficulty #multi-agent #tools

### S501. Improving Reliability and Explainability of Medical Question Answering Through Atomic Fact-Checking in Retrieval-Augmented Large Language Models: Creation and Validation Study

- **ID** `R00010` · **年份** 2026 · **发表于** Journal of Medical Internet Research · **DOI** 10.2196/92090 · **PMID** 42770666
- **文件** `documents/fulltext_pmc/PMC13595421.xml` · **文本** `documents/fulltext_pmc/PMC13595421.txt`
- **链接** https://doi.org/10.2196/92090
- **内容** Background Large language models (LLMs) exhibit extensive medical knowledge but are prone to hallucinations and show low fact-level explainability, limiting clinical adoption and regulatory compliance.
- **tags** #benchmark #rag #safety #verify

### S502. Inter-Model Variability of ChatGPT, Gemini and Claude in Treatment Recommendations for Unruptured Intracranial Aneurysms

- **ID** `R00025` · **年份** 2026 · **发表于** Neurosurgical review · **DOI** 10.1007/s10143-026-04498-1 · **PMID** 42747656
- **文件** `documents/fulltext_pmc/PMC13582248.xml` · **文本** `documents/fulltext_pmc/PMC13582248.txt`
- **链接** https://doi.org/10.1007/s10143-026-04498-1
- **内容** Patients increasingly consult large language models (LLMs) before specialist review, yet whether frontier models agree with one another in nuanced clinical domains such as unruptured intracranial aneurysm (UIA) management remains uncharacterised.
- **tags** #role-play

### S503. A multi-agent GraphRAG framework for pharmacotherapy safety verification in clinical decision support systems

- **ID** `R00043` · **年份** 2026 · **发表于** Frontiers in Medicine · **DOI** 10.3389/fmed.2026.1898857 · **PMID** 42718584
- **文件** `documents/fulltext_pmc/PMC13553227.xml` · **文本** `documents/fulltext_pmc/PMC13553227.txt`
- **链接** https://doi.org/10.3389/fmed.2026.1898857
- **内容** Background The management of pharmacotherapy in patients with multimorbidity and polypharmacy is a difficult task in routine clinical practice.
- **tags** #benchmark #cost #diagnosis #difficulty #multi-agent #rag #role-play #safety #verify

### S504. Comparative performance of contemporary multimodal large language models in retinal imaging question answering

- **ID** `R00054` · **年份** 2026 · **发表于** Frontiers in Medicine · **DOI** 10.3389/fmed.2026.1934968 · **PMID** 42694118
- **文件** `documents/fulltext_pmc/PMC13537951.xml` · **文本** `documents/fulltext_pmc/PMC13537951.txt`
- **链接** https://doi.org/10.3389/fmed.2026.1934968
- **内容** Background Contemporary multimodal large language models (LLMs) can process both clinical text and medical images, but their reliability in retinal imaging-based question answering remains uncertain.
- **tags** #benchmark #cost #difficulty #role-play

### S505. Role prompting modulates linguistic style but not clinical decision structure in GPT-5 tumour board simulation

- **ID** `R00102` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-03069-4 · **PMID** 42595794
- **文件** `documents/fulltext_pmc/PMC13473603.xml` · **文本** `documents/fulltext_pmc/PMC13473603.txt`
- **链接** https://doi.org/10.1038/s41746-026-03069-4
- **内容** Multidisciplinary tumour boards (MDTs) are the standard for gastrointestinal oncological decision-making but remain resource-intensive.
- **tags** #ensemble #multi-agent #role-play

### S506. A Self-Controlled Benchmark of Retrieval-Augmented Generation for Large Language Models on Clinical Guideline Questions

- **ID** `R00113` · **年份** 2026 · **发表于** Diagnostics (Basel, Switzerland) · **DOI** 10.3390/diagnostics16152456 · **PMID** 42587692
- **文件** `documents/fulltext_pmc/PMC13465324.xml` · **文本** `documents/fulltext_pmc/PMC13465324.txt`
- **链接** https://doi.org/10.3390/diagnostics16152456
- **内容** Background/Objectives : Large language models (LLMs) show promise for clinical decision support, yet their accuracy in interpreting specialized medical guidelines remains uncertain.
- **tags** #benchmark #cost #rag #safety #small-model

### S507. GeneGenie: enhancing biomedical question-answering with agentic graphs

- **ID** `R00126` · **年份** 2026 · **发表于** Briefings in Bioinformatics · **DOI** 10.1093/bib/bbag430 · **PMID** 42555501
- **文件** `documents/fulltext_pmc/PMC13440129.xml` · **文本** `documents/fulltext_pmc/PMC13440129.txt`
- **链接** https://doi.org/10.1093/bib/bbag430
- **内容** Abstract Large language models (LLMs) have revolutionized biomedical research, yet they remain prone to hallucinations and struggle with the precise, multi-hop reasoning required for biomedical analysis.
- **tags** #adaptive #benchmark #multi-agent #rag #safety #tools

### S508. Retrieval-augmented clinical decision support for structured hip-joint disease assessment

- **ID** `R00134` · **年份** 2026 · **发表于** Frontiers in medicine · **DOI** 10.3389/fmed.2026.1890014 · **PMID** 42539756
- **文件** `documents/fulltext_pmc/PMC13424293.xml` · **文本** `documents/fulltext_pmc/PMC13424293.txt`
- **链接** https://doi.org/10.3389/fmed.2026.1890014
- **内容** Hip-joint disease assessment requires integration of symptoms, imaging findings, staging criteria, and management context. Clinician-facing decision-support systems may help structure this reasoning but require defined clinical evaluation.
- **tags** #benchmark #diagnosis #difficulty #multi-agent #rag #role-play

### S509. Evaluating Source-Based Large Language Models for Preclinical Dermatology Education: Comparative Study

- **ID** `R00226` · **年份** 2026 · **发表于** JMIR Formative Research · **DOI** 10.2196/88008 · **PMID** 42348732
- **文件** `documents/fulltext_pmc/PMC13298547.xml` · **文本** `documents/fulltext_pmc/PMC13298547.txt`
- **链接** https://doi.org/10.2196/88008
- **内容** Background Large language models (LLMs) have gained increasing popularity in medical education, with evidence supporting their educational value when framed through the lens of cognitive load theory.
- **tags** #benchmark #difficulty #rag #usmle

### S510. Towards conversational artificial intelligence for disease management

- **ID** `R00244` · **年份** 2026 · **发表于** Nature · **DOI** 10.1038/s41586-026-10764-5 · **PMID** 42310463
- **文件** `documents/fulltext_pmc/PMC13421318.xml` · **文本** `documents/fulltext_pmc/PMC13421318.txt`
- **链接** https://doi.org/10.1038/s41586-026-10764-5
- **内容** Although large language models have shown promise in diagnostic dialogue1, their capabilities for effective management reasoning, including disease progression, therapeutic response and safe medication prescription, have remained underexplored.
- **tags** #benchmark #diagnosis #difficulty #rag #role-play #tools

### S511. Assessing Eligibility for Anticancer Drug Health Insurance Reimbursement Using Large Language Models: Benchmark Development and Comparative Study

- **ID** `R00252` · **年份** 2026 · **发表于** Journal of Medical Internet Research · **DOI** 10.2196/95877 · **PMID** 42296399
- **文件** `documents/fulltext_pmc/PMC13268259.xml` · **文本** `documents/fulltext_pmc/PMC13268259.txt`
- **链接** https://doi.org/10.2196/95877
- **内容** Abstract Background Administrative costs in the health care system are driven in part by complex insurance eligibility determinations.
- **tags** #benchmark #cost #difficulty #ensemble #rag #tools #verify

### S512. Blinded two-phase evaluation of large language models in complex cardiac surgery: task-specific performance and human-AI collaboration

- **ID** `R00254` · **年份** 2026 · **发表于** Frontiers in Digital Health · **DOI** 10.3389/fdgth.2026.1769467 · **PMID** 42294049
- **文件** `documents/fulltext_pmc/PMC13260534.xml` · **文本** `documents/fulltext_pmc/PMC13260534.txt`
- **链接** https://doi.org/10.3389/fdgth.2026.1769467
- **内容** Background Large language models (LLMs) have demonstrated strong performance on standardized medical benchmarks. However, their potential in complex surgical decision-making is largely uncharacterized.
- **tags** #benchmark #cost #multi-agent #safety #verify

### S513. Consensus-Level and Cluster-Adjusted Evaluation of a Large Language Model for Diagnostic Extraction from Musculoskeletal Radiology Reports

- **ID** `R00271` · **年份** 2026 · **发表于** Diagnostics (Basel, Switzerland) · **DOI** 10.3390/diagnostics16111590 · **PMID** 42279457
- **文件** `documents/fulltext_pmc/PMC13256454.xml` · **文本** `documents/fulltext_pmc/PMC13256454.txt`
- **链接** https://doi.org/10.3390/diagnostics16111590
- **内容** Purpose: Large language models (LLMs) may reduce administrative workload in radiology by automating structured diagnostic extraction from text reports.
- **tags** #benchmark #diagnosis #ensemble

### S514. Artificial Intelligence for American Society of Anesthesiologists Physical Status Classification: Agreement with Clinician Consensus and Temporal Stability Analysis

- **ID** `R00312` · **年份** 2026 · **发表于** Journal of clinical medicine · **DOI** 10.3390/jcm15103871 · **PMID** 42194832
- **文件** `documents/fulltext_pmc/PMC13206816.xml` · **文本** `documents/fulltext_pmc/PMC13206816.txt`
- **链接** https://doi.org/10.3390/jcm15103871
- **内容** Background: The American Society of Anesthesiologists Physical Status (ASA-PS) classification is widely used for perioperative communication and research with known variation in agreement amongst assessors.
- **tags** #survey

### S515. Multi-Agent System for Early Sepsis Management Support: A Follow-up Evaluation Study

- **ID** `R00335` · **年份** 2026 · **发表于** Healthcare Informatics Research · **DOI** 10.4258/hir.2026.32.2.190 · **PMID** 42167741
- **文件** `documents/fulltext_pmc/PMC13193734.xml` · **文本** `documents/fulltext_pmc/PMC13193734.txt`
- **链接** https://doi.org/10.4258/hir.2026.32.2.190
- **内容** Objectives This study evaluated the feasibility and performance of a multi-agent (MA) system designed to support early sepsis management in intensive care units.
- **tags** #benchmark #medqa #multi-agent #rag #safety

### S516. A Multiassessment and Multiprofessional Agents Approach for Medical Chatbot Risk Estimation: Development and Evaluation Study

- **ID** `R00346` · **年份** 2026 · **发表于** JMIR Medical Informatics · **DOI** 10.2196/80416 · **PMID** 42140617
- **文件** `documents/fulltext_pmc/PMC13221620.xml` · **文本** `documents/fulltext_pmc/PMC13221620.txt`
- **链接** https://doi.org/10.2196/80416
- **内容** Background Assessing chatbot responses across 3 domains-medical, ethical, and legal-is essential to ensuring the safe use of artificial intelligence in health care.
- **tags** #benchmark #ensemble #rag #safety #verify

### S517. Agentic GPT-5.0 system outperforms standard large language models and human experts in critical care clinical decision-making: a simulation study

- **ID** `R00365` · **年份** 2026 · **发表于** BMC Medical Informatics and Decision Making · **DOI** 10.1186/s12911-026-03555-5 · **PMID** 42104391
- **文件** `documents/fulltext_pmc/PMC13321615.xml` · **文本** `documents/fulltext_pmc/PMC13321615.txt`
- **链接** https://doi.org/10.1186/s12911-026-03555-5
- **内容** Background Agentic artificial intelligence (AI) systems employing multi-model architectures with iterative reasoning may surpass standard single-model large language models (LLMs) in complex clinical decision-making.
- **tags** #benchmark #role-play #verify

### S518. AgentClinic: a multimodal benchmark for tool-using clinical AI agents

- **ID** `R00387` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-02674-7 · **PMID** 42045532
- **文件** `documents/fulltext_pmc/PMC13324710.xml` · **文本** `documents/fulltext_pmc/PMC13324710.txt`
- **链接** https://doi.org/10.1038/s41746-026-02674-7
- **内容** Evaluating large language models (LLM) in clinical scenarios is crucial to assessing their potential clinical utility.
- **tags** #adaptive #benchmark #diagnosis #medqa #rag #safety #tools

### S519. The effects of multitype prompt engineering for large language models in hypertension treatment decisions

- **ID** `R00408` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-02645-y · **PMID** 41986562
- **文件** `documents/fulltext_pmc/PMC13346473.xml` · **文本** `documents/fulltext_pmc/PMC13346473.txt`
- **链接** https://doi.org/10.1038/s41746-026-02645-y
- **内容** The effects of various prompt engineering on Large Language Models (LLMs) performance in hypertension decision-making are not yet fully understood.
- **tags** #benchmark #rag

### S520. Cardiology-Chat: A Multi-LLMs Powered System for Cardiac Diagnostic Reasoning and Clinical Support

- **ID** `R00412` · **年份** 2026 · **发表于** IEEE journal of translational engineering in health and medicine · **DOI** 10.1109/jtehm.2026.3668755 · **PMID** 41970942
- **文件** `documents/fulltext_pmc/PMC13068123.xml` · **文本** `documents/fulltext_pmc/PMC13068123.txt`
- **链接** https://doi.org/10.1109/jtehm.2026.3668755
- **内容** Cardiovascular diseases are a leading global cause of death, but their accurate diagnosis remains challenging.
- **tags** #diagnosis #multi-agent #rag #safety #small-model #verify

### S521. Performance of large language models on sleep medicine certification examination: a comprehensive multi-model analysis

- **ID** `R00451` · **年份** 2026 · **发表于** Frontiers in Medicine · **DOI** 10.3389/fmed.2026.1761025 · **PMID** 41846896
- **文件** `documents/fulltext_pmc/PMC12989592.xml` · **文本** `documents/fulltext_pmc/PMC12989592.txt`
- **链接** https://doi.org/10.3389/fmed.2026.1761025
- **内容** Purpose To evaluate and compare the performance of nine contemporary LLM configurations on sleep medicine certification examination-aligned questions, analyzing version differences, pricing tiers, and subdomain competencies.
- **tags** #benchmark #diagnosis #ensemble #rag #tools

### S522. Performance of Enhanced Large Language Models on Prosthodontic Multiple-Choice Questions

- **ID** `R00489` · **年份** 2026 · **发表于** International Dental Journal · **DOI** 10.1016/j.identj.2026.109441 · **PMID** 41734488
- **文件** `documents/fulltext_pmc/PMC13080456.xml` · **文本** `documents/fulltext_pmc/PMC13080456.txt`
- **链接** https://doi.org/10.1016/j.identj.2026.109441
- **内容** Objectives To evaluate the performance of retrieval-augmented generation (RAG), in-context learning (ICL) and majority voting-enhanced large language models (LLMs) on prosthodontic questions.
- **tags** #benchmark #ensemble #rag

### S523. St. Gallen International Breast Cancer Consensus-Based Clinical Decision Validation: Concordance Assessment Between Deep Large Language Model Outputs and Global Expert Panel Recommendations

- **ID** `R00514` · **年份** 2026 · **发表于** Annals of Surgical Oncology · **DOI** 10.1245/s10434-026-19176-1 · **PMID** 41667891
- **文件** `documents/fulltext_pmc/PMC13083474.xml` · **文本** `documents/fulltext_pmc/PMC13083474.txt`
- **链接** https://doi.org/10.1245/s10434-026-19176-1
- **内容** Background The newly developed large language model (LLM) DeepSeek has shown potential for application in other medical fields.
- **tags** #cost #rag #role-play

### S524. How do dialysis nurses and AI reason clinically? A scenario-based comparative study

- **ID** `R00531` · **年份** 2026 · **发表于** BMC nursing · **DOI** 10.1186/s12912-026-04348-x · **PMID** 41620749
- **文件** `documents/fulltext_pmc/PMC12947403.xml` · **文本** `documents/fulltext_pmc/PMC12947403.txt`
- **链接** https://doi.org/10.1186/s12912-026-04348-x
- **内容** BACKGROUND: Dialysis nurses routinely make high-stakes clinical decisions under conditions of uncertainty, balancing protocol-based guidelines with contextual and experiential judgment.
- **tags** #benchmark #diagnosis

### S525. Benchmarking Large Language Models for Drug Combination Alerts: Achieving Expert-Level Reliability via Knowledge Grounding and Contextual Reasoning

- **ID** `R00558` · **年份** 2026 · **发表于** Journal of medicinal chemistry · **DOI** 10.1021/acs.jmedchem.5c03511 · **PMID** 41558819
- **文件** `documents/fulltext_pmc/PMC12910675.xml` · **文本** `documents/fulltext_pmc/PMC12910675.txt`
- **链接** https://doi.org/10.1021/acs.jmedchem.5c03511
- **内容** Large language models (LLMs) have emerged as promising tools in the healthcare sector. However, their reliability in the critical task of identifying risky drug combinations remains unvalidated.
- **tags** #benchmark #multi-agent #rag #safety #tools #verify

### S526. EvoMDT: a self-evolving multi-agent system for structured clinical decision-making in multi-cancer

- **ID** `R00578` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-025-02304-8 · **PMID** 41501128
- **文件** `documents/fulltext_pmc/PMC12873204.xml` · **文本** `documents/fulltext_pmc/PMC12873204.txt`
- **链接** https://doi.org/10.1038/s41746-025-02304-8
- **内容** Multidisciplinary tumor boards (MDTs) are central to cancer care but remain constrained by scarce experts and variable decision quality.
- **tags** #adaptive #benchmark #multi-agent #rag #role-play #safety

### S527. The Economics of Accuracy for Medical Reasoning with Large Language Models

- **ID** `R00015` · **年份** 2025 · **发表于** PLOS Digital Health · **DOI** 10.1371/journal.pdig.0001182 · **PMID** 42758740
- **文件** `documents/fulltext_pmc/PMC13588378.xml` · **文本** `documents/fulltext_pmc/PMC13588378.txt`
- **链接** https://doi.org/10.1371/journal.pdig.0001182
- **内容** Deploying large language models (LLMs) in clinical settings is limited by security, reliability, latency, and accessibility concerns that favor smaller, on-device or on-premise models. However, these smaller models may struggle to meet accuracy requirements.
- **tags** #benchmark #cost #difficulty #rag #small-model

### S528. A self-correcting Agentic Graph RAG for clinical decision support in hepatology

- **ID** `R00589` · **年份** 2025 · **发表于** Frontiers in Medicine · **DOI** 10.3389/fmed.2025.1716327 · **PMID** 41476879
- **文件** `documents/fulltext_pmc/PMC12748213.xml` · **文本** `documents/fulltext_pmc/PMC12748213.txt`
- **链接** https://doi.org/10.3389/fmed.2025.1716327
- **内容** Introduction Clinical decision-making in hepatology is currently challenged by the rapid expansion of medical knowledge and the limitations of Large Language Models (LLMs), specifically their unreliability and tendency to hallucinate.
- **tags** #adaptive #benchmark #rag #safety #tools #verify

### S529. AI-assisted assessment of the IFSO consensus on obesity management medications in the context of metabolic bariatric surgery

- **ID** `R00606` · **年份** 2025 · **发表于** PLOS digital health · **DOI** 10.1371/journal.pdig.0001132 · **PMID** 41417777
- **文件** `documents/fulltext_pmc/PMC12716726.xml` · **文本** `documents/fulltext_pmc/PMC12716726.txt`
- **链接** https://doi.org/10.1371/journal.pdig.0001132
- **内容** Artificial intelligence (AI) and large language models (LLMs), when combined with human expertise in collaborative intelligence (CI), can enhance medical decision-making, reduce bias in guideline development, and support precision care.
- **tags** #benchmark #ensemble #rag #safety

### S530. Teaching Clinical Reasoning in Health Care Professions Learners Using AI-Generated Script Concordance Tests: Mixed Methods Formative Evaluation

- **ID** `R00645` · **年份** 2025 · **发表于** JMIR Formative Research · **DOI** 10.2196/76618 · **PMID** 41264864
- **文件** `documents/fulltext_pmc/PMC12634011.xml` · **文本** `documents/fulltext_pmc/PMC12634011.txt`
- **链接** https://doi.org/10.2196/76618
- **内容** Background The integration of artificial intelligence (AI) in medical education is evolving, offering new tools to enhance teaching and assessment.
- **tags** #benchmark #difficulty #rag #role-play #tools

### S531. Evaluating the Performance of DeepSeek-R1 and DeepSeek-V3 Versus OpenAI Models in the Chinese National Medical Licensing Examination: Cross-Sectional Comparative Study

- **ID** `R00652` · **年份** 2025 · **发表于** JMIR Medical Education · **DOI** 10.2196/73469 · **PMID** 41237388
- **文件** `documents/fulltext_pmc/PMC12663704.xml` · **文本** `documents/fulltext_pmc/PMC12663704.txt`
- **链接** https://doi.org/10.2196/73469
- **内容** Background Deepseek-R1, an open-source large language model (LLM), has generated significant global interest in the past months.
- **tags** #benchmark #tools

### S532. LLM-based multi-agent system for neuro-ophthalmic diagnosis and personalized treatment planning

- **ID** `R00679` · **年份** 2025 · **发表于** Frontiers in Neuroscience · **DOI** 10.3389/fnins.2025.1688509 · **PMID** 41122382
- **文件** `documents/fulltext_pmc/PMC12536030.xml` · **文本** `documents/fulltext_pmc/PMC12536030.txt`
- **链接** https://doi.org/10.3389/fnins.2025.1688509
- **内容** Introduction Ophthalmic findings can non-invasively reflect nervous-system status. We present an LLM-based multi-agent framework that preserves diagnostic uncertainty to support neuro-ophthalmic screening and referral.
- **tags** #diagnosis #ensemble #multi-agent #role-play

### S533. A collaborative large language model for drug analysis

- **ID** `R00718` · **年份** 2025 · **发表于** Nature Biomedical Engineering · **DOI** 10.1038/s41551-025-01471-z · **PMID** 40987953
- **文件** `documents/fulltext_pmc/PMC13190338.xml` · **文本** `documents/fulltext_pmc/PMC13190338.txt`
- **链接** https://doi.org/10.1038/s41551-025-01471-z
- **内容** Large language models (LLMs), such as ChatGPT, have substantially helped in understanding human inquiries and generating textual content with human-level fluency. However, directly using LLMs in healthcare applications faces several problems.
- **tags** #adaptive #benchmark #safety

### S534. DeepGut: A collaborative multimodal large language model framework for digestive disease assisted diagnosis and treatment

- **ID** `R00746` · **年份** 2025 · **发表于** World Journal of Gastroenterology · **DOI** 10.3748/wjg.v31.i31.109948 · **PMID** 40901691
- **文件** `documents/fulltext_pmc/PMC12400200.xml` · **文本** `documents/fulltext_pmc/PMC12400200.txt`
- **链接** https://doi.org/10.3748/wjg.v31.i31.109948
- **内容** Background Gastrointestinal diseases have complex etiologies and clinical presentations. An accurate diagnosis requires physicians to integrate diverse information, including medical history, laboratory test results, and imaging findings.
- **tags** #benchmark #cost #diagnosis #safety #tools

### S535. Improving large language models accuracy for aortic stenosis treatment via Heart Team simulation: a prompt design analysis

- **ID** `R00788` · **年份** 2025 · **发表于** European Heart Journal - Digital Health · **DOI** 10.1093/ehjdh/ztaf068 · **PMID** 40703127
- **文件** `documents/fulltext_pmc/PMC12282391.xml` · **文本** `documents/fulltext_pmc/PMC12282391.txt`
- **链接** https://doi.org/10.1093/ehjdh/ztaf068
- **内容** Aims Large language models (LLMs) have shown potential in clinical decision support, but the influence of prompt design on their performance, particularly in complex cardiology decision-making, is not well understood.
- **tags** #benchmark

### S536. Vision-language model performance on the Japanese Nuclear Medicine Board Examination: high accuracy in text but challenges with image interpretation

- **ID** `R00797` · **年份** 2025 · **发表于** Annals of Nuclear Medicine · **DOI** 10.1007/s12149-025-02084-x · **PMID** 40663225
- **文件** `documents/fulltext_pmc/PMC12559035.xml` · **文本** `documents/fulltext_pmc/PMC12559035.txt`
- **链接** https://doi.org/10.1007/s12149-025-02084-x
- **内容** Objective Vision language models (VLMs) allow visual input to Large Language Models. VLMs have been developing rapidly, and their accuracy is improving rapidly.
- **tags** #benchmark #diagnosis #difficulty #ensemble

### S537. Computerized diagnostic decision support systems-Isabel Pro versus ChatGPT-4 part II

- **ID** `R00817` · **年份** 2025 · **发表于** JAMIA Open · **DOI** 10.1093/jamiaopen/ooaf048 · **PMID** 40524839
- **文件** `documents/fulltext_pmc/PMC12169417.xml` · **文本** `documents/fulltext_pmc/PMC12169417.txt`
- **链接** https://doi.org/10.1093/jamiaopen/ooaf048
- **内容** Objective Does a Tree-of-Thought prompt and reconsideration of Isabel Pro's differential improve ChatGPT-4's accuracy; does increasing expert panel size improve ChatGPT-4's accuracy; does ChatGPT-4 produce consistent outputs in sequential requests; what is the frequency of fabricated references?
- **tags** #cost #diagnosis #rag #role-play

### S538. Enhancing hepatopathy clinical trial efficiency: a secure, large language model-powered pre-screening pipeline

- **ID** `R00820` · **年份** 2025 · **发表于** BioData Mining · **DOI** 10.1186/s13040-025-00458-5 · **PMID** 40517253 · **arXiv** 2502.18531
- **文件** `documents/fulltext_pmc/PMC12167571.xml` · **文本** `documents/fulltext_pmc/PMC12167571.txt`
- **链接** https://doi.org/10.1186/s13040-025-00458-5
- **内容** Background Recruitment for cohorts involving complex liver diseases, such as hepatocellular carcinoma and liver cirrhosis, often requires interpreting semantically complex criteria. Traditional manual screening methods are time-consuming and prone to errors.
- **tags** #benchmark #cost #rag

### S539. Human-AI collectives most accurately diagnose clinical vignettes

- **ID** `R00822` · **年份** 2025 · **发表于** Proceedings of the National Academy of Sciences of the United States of America · **DOI** 10.1073/pnas.2426153122 · **PMID** 40512795
- **文件** `documents/fulltext_pmc/PMC12184336.xml` · **文本** `documents/fulltext_pmc/PMC12184336.txt`
- **链接** https://doi.org/10.1073/pnas.2426153122
- **内容** AI systems, particularly large language models (LLMs), are increasingly being employed in high-stakes decisions that impact both individuals and society at large, often without adequate safeguards to ensure safety, quality, and equity.
- **tags** #diagnosis #ensemble #rag #safety

### S540. Performance of GPT-4 Turbo and GPT-4o in Korean Society of Radiology In-Training Examinations

- **ID** `R00867` · **年份** 2025 · **发表于** Korean Journal of Radiology · **DOI** 10.3348/kjr.2024.1096 · **PMID** 40288896
- **文件** `documents/fulltext_pmc/PMC12123083.xml` · **文本** `documents/fulltext_pmc/PMC12123083.txt`
- **链接** https://doi.org/10.3348/kjr.2024.1096
- **内容** Objective Despite the potential of large language models for radiology training, their ability to handle image-based radiological questions remains poorly understood.
- **tags** #benchmark #ensemble

### S541. Enhancing diagnostic capability with multi-agents conversational large language models

- **ID** `R00896` · **年份** 2025 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-025-01550-0 · **PMID** 40082662
- **文件** `documents/fulltext_pmc/PMC11906805.xml` · **文本** `documents/fulltext_pmc/PMC11906805.txt`
- **链接** https://doi.org/10.1038/s41746-025-01550-0
- **内容** Large Language Models (LLMs) show promise in healthcare tasks but face challenges in complex medical scenarios. We developed a Multi-Agent Conversation (MAC) framework for disease diagnosis, inspired by clinical Multi-Disciplinary Team discussions.
- **tags** #benchmark #cost #diagnosis #multi-agent #verify

### S542. Advantages and Inconveniences of a Multi-Agent Large Language Model System to Mitigate Cognitive Biases in Diagnostic Challenges

- **ID** `R00934` · **年份** 2025 · **发表于** Journal of medical Internet research · **DOI** 10.2196/69742 · **PMID** 39832364
- **文件** `documents/fulltext_pmc/PMC11791434.xml` · **文本** `documents/fulltext_pmc/PMC11791434.txt`
- **链接** https://doi.org/10.2196/69742
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #diagnosis #multi-agent #safety

### S543. Evaluation of LLMs accuracy and consistency in the registered dietitian exam through prompt engineering and knowledge retrieval

- **ID** `R00938` · **年份** 2025 · **发表于** Scientific reports · **DOI** 10.1038/s41598-024-85003-w · **PMID** 39789057
- **文件** `documents/fulltext_pmc/PMC11718202.xml` · **文本** `documents/fulltext_pmc/PMC11718202.txt`
- **链接** https://doi.org/10.1038/s41598-024-85003-w
- **内容** Large language models (LLMs) are fundamentally transforming human-facing applications in the health and well-being domains: boosting patient engagement, accelerating clinical decision-making, and facilitating medical education.
- **tags** #benchmark #rag #safety

### S544. Leveraging Guideline-Based Clinical Decision Support Systems with Large Language Models: A Case Study with Breast Cancer

- **ID** `R00925` · **年份** 2024 · **发表于** Methods of Information in Medicine · **DOI** 10.1055/a-2528-4299 · **PMID** 39880005
- **文件** `documents/fulltext_pmc/PMC12133322.xml` · **文本** `documents/fulltext_pmc/PMC12133322.txt`
- **链接** https://doi.org/10.1055/a-2528-4299
- **内容** Background Multidisciplinary tumor boards (MTBs) have been established in most countries to allow experts collaboratively determine the best treatment decisions for cancer patients.
- **tags** #benchmark #cost #rag #role-play

### S545. Evaluating accuracy and reproducibility of large language model performance on critical care assessments in pharmacy education

- **ID** `R00930` · **年份** 2024 · **发表于** Frontiers in artificial intelligence · **DOI** 10.3389/frai.2024.1514896 · **PMID** 39850846
- **文件** `documents/fulltext_pmc/PMC11754395.xml` · **文本** `documents/fulltext_pmc/PMC11754395.txt`
- **链接** https://doi.org/10.3389/frai.2024.1514896
- **内容** Background Large language models (LLMs) have demonstrated impressive performance on medical licensing and diagnosis-related exams.
- **tags** #benchmark #diagnosis #rag #small-model #verify

### S546. Mitigating Cognitive Biases in Clinical Decision-Making Through Multi-Agent Conversations Using Large Language Models: Simulation Study

- **ID** `R00971` · **年份** 2024 · **发表于** Journal of Medical Internet Research · **DOI** 10.2196/59439 · **PMID** 39561363
- **文件** `documents/fulltext_pmc/PMC11615553.xml` · **文本** `documents/fulltext_pmc/PMC11615553.txt`
- **链接** https://doi.org/10.2196/59439
- **内容** Background Cognitive biases in clinical decision-making significantly contribute to errors in diagnosis and suboptimal patient outcomes. Addressing these biases presents a formidable challenge in the medical field.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #rag #safety

### S547. Evaluating Large Language Models for the National Premedical Exam in India: Comparative Analysis of GPT-3.5, GPT-4, and Bard

- **ID** `R01059` · **年份** 2024 · **发表于** JMIR medical education · **DOI** 10.2196/51523 · **PMID** 38381486
- **文件** `documents/fulltext_pmc/PMC10918540.xml` · **文本** `documents/fulltext_pmc/PMC10918540.txt`
- **链接** https://doi.org/10.2196/51523
- **内容** Large language models (LLMs) have revolutionized natural language processing with their ability to generate human-like text through extensive training on large data sets.
- **tags** #benchmark #rag

### S548. Learning to Make Rare and Complex Diagnoses With Generative AI Assistance: Qualitative Study of Popular Large Language Models

- **ID** `R01064` · **年份** 2024 · **发表于** JMIR Medical Education · **DOI** 10.2196/51391 · **PMID** 38349725
- **文件** `documents/fulltext_pmc/PMC10900078.xml` · **文本** `documents/fulltext_pmc/PMC10900078.txt`
- **链接** https://doi.org/10.2196/51391
- **内容** Background Patients with rare and complex diseases often experience delayed diagnoses and misdiagnoses because comprehensive knowledge about these diseases is limited to only a few medical experts.
- **tags** #benchmark #diagnosis #ensemble #rag #tools

### S549. Leveraging Large Language Models for Decision Support in Personalized Oncology

- **ID** `R01086` · **年份** 2023 · **发表于** JAMA network open · **DOI** 10.1001/jamanetworkopen.2023.43689 · **PMID** 37976064
- **文件** `documents/fulltext_pmc/PMC10656647.xml` · **文本** `documents/fulltext_pmc/PMC10656647.txt`
- **链接** https://doi.org/10.1001/jamanetworkopen.2023.43689
- **内容** Importance Clinical interpretation of complex biomarkers for precision oncology currently requires manual investigations of previous studies and databases.
- **tags** #diagnosis #rag #role-play #tools

---

## Part 3 · 无开放获取途径 · 需手动下载

> **这一部分要你用机构权限手动获取。** 下载后按 `documents/` 既有命名规则存放（`PMID_<pmid>.pdf` / `DOI_<doi 以 _ 代替 . / ->.pdf`），再跑一次 `python3 screening/tools/fetch_documents.py` 让索引认领它们。`★★` = 两位评审都判 yes，`★` = 一位判 yes —— **优先取这些**。

| # | ID | 发表于 | tags | 标题 |
|---|---|---|---|---|
| 550 | `R03832` | Information Fusion | #rag | A novel context-aware retrieval framework for biomedical knowl |
| 551 | `R03847` | Information Fusion | #multi-agent | Magic: AN LLM-based multi-agent activated graph-reasoning inte |
| 552 | `R00653` | JCO Clinical Cancer Informatics | #benchmark #cost #ensemble #rag #role-play #safety #verify | RadOncRAG: A Novel Retrieval-Augmented Generation Framework Im |
| 553 | `R02117` | International Conference on Biomed | #adaptive #cmb #diagnosis #multi-agent #rag #safety | Research and implementation of medical dialogue mechanism base |
| 554 | `R04887` | Applied Soft Computing | #rag | HumanMoD: A multi-RAG collaborative LLM for inclusive urban pu |
| 555 | `R00347` | IEEE journal of biomedical and hea | #benchmark #medqa #rag #verify | CRITIC-RAG: Knowledge-Augmented Large Language Models With Ver |
| 556 | `R04221` | 齐鲁工业大学 |  | 面向复杂医疗问答的大模型多智能体框架研究 |
| 557 | `R02204` | 2023 IEEE International Conference | #cost #medqa #pubmedqa | Low-Resource Efficient Multi-Stage Tuning Strategy for Biomedi |
| 558 | `R00164` | International journal of neural sy | #cost #mmlu #rag #small-model | Toward Efficient and Generalizable Text Dataset Distillation v |
| 559 | `R00047` | Zhonghua wei chang wai ke za zhi = | #multi-agent #rag #role-play #safety #tools | [Development of a multidisciplinary intelligent nexus for deci |
| 560 | `R00079` | Journal of visualized experiments  | #benchmark #multi-agent #rag #safety | Interoperable Web Platform Based on Large Language Models for  |
| 561 | `R00363` | Pediatrics | #benchmark #ensemble #safety | Sociodemographic Variability in Pediatric Emergency Decisions  |
| 562 | `R00388` | General Thoracic and Cardiovascula | #benchmark #ensemble #tools | Performance of large language models on the Japanese cardiovas |
| 563 | `R00398` | Southern medical journal (Birmingh | #diagnosis #ensemble | Performance of Large Language Models on Diagnostic Radiology B |
| 564 | `R00421` | Parkinsonism & related disorders | #adaptive #benchmark #diagnosis #multi-agent #rag #role-play | Collaborative multi-agent conversational artificial intelligen |
| 565 | `R00486` | Annals of surgical oncology |  | ASO Visual Abstract: St. Gallen International Breast Cancer Co |
| 566 | `R00569` | Nurse Education in Practice | #benchmark #difficulty #rag #tools #verify | A large language model-powered reflective AI agent for evidenc |
| 567 | `R00582` | IEEE transactions on computational | #cost #medqa #pubmedqa | Efficient Tuning Framework for Resource- Constrained Biomedica |
| 568 | `R00846` | Journal of cancer education : the  | #benchmark | A Comparative Analysis of GPT-4o and ERNIE Bot in a Chinese Ra |
| 569 | `R01145` | Preprints.org | #adaptive #benchmark #cost #ensemble #preprint #rag #safety | Ensemble Voting of Large Language Models for Multiple-Choice A |
| 570 | `R01164` | medRxiv | #benchmark #difficulty #preprint #safety #verify | Frontier Large Language Models for Comprehensive Medication Re |
| 571 | `R01179` | Preprints.org | #benchmark #cost #ensemble #medmcqa #preprint #small-model | CoDES: A Context-Efficient Framework for Enhancing Small Langu |
| 572 | `R01220` | Authorea Preprints | #benchmark #debate #diagnosis #multi-agent #preprint #safety | Emergent Misinformation Genesis in Multi-Agent LLM Clinical Pi |
| 573 | `R01343` | AI and Ethics |  | Generative AI as a catalyst for next-generation medical educat |
| 574 | `R01541` | 2026 8th International Conference  | #benchmark #safety #tools | QUEST: A Multi-Metric Framework for Analyzing Consensus in LLM |
| 575 | `R01859` | International Conference on Agents |  | Clinical Decision Support System for Pulmonary Embolism Case M |
| 576 | `R01898` | 2026 Systems and Information Engin | #benchmark #multi-agent #rag #role-play #safety #verify | MedAgent: Trustworthy Personalized Consumer Health Search via  |
| 577 | `R01920` | 2026 International Conference on C | #diagnosis #multi-agent #role-play | Multi-Delibration Enables Collaboration and Reasoning Improvem |
| 578 | `R01953` | International Conference on Agents | #benchmark #diagnosis #medqa #pubmedqa #rag #safety #verify | An Agentic Hybrid LLM-RAG Framework for Explainable Clinical D |
| 579 | `R01993` | 2026 7th International Conference  | #adaptive #benchmark #debate #diagnosis #multi-agent #role-play #safety #tools | MedCouncil: A Debate-Enabled Multi-Agent Framework for Second- |
| 580 | `R02011` | IEEE/ACM International Conference  | #diagnosis #multi-agent | Human-Governed Multi-Agent Clinical Reasoning Framework |
| 581 | `R02014` | Clinical Cancer Research | #difficulty #role-play #safety #verify | Abstract PD11-09: The St. Gallen AI Consensus - Should AI have |
| 582 | `R02035` | 2026 International Conference on C | #cost #ensemble #mmlu #multi-agent #safety | Layered Large Language Models in Technical Automation: A Mixtu |
| 583 | `R02041` | Health Information Science and Sys |  | Hierarchical agent reflection for aligning LLM reasoning with  |
| 584 | `R02078` | International Workshop on Evaluati |  | UniTor at PFB: Constrained Agentic Prompting and Self-Consiste |
| 585 | `R02293` | 2026 2nd International Conference  | #adaptive #debate #rag #safety #verify | Leveraging Retrieval-Augmented Generation and Agentic AI for P |
| 586 | `R02366` | 2026 29th International Conference | #rag #safety #verify | Navigator: A Knowledge Graph and Agent-based Framework for Gui |
| 587 | `R02403` | 2026 29th International Conference | #adaptive #diagnosis #multi-agent #rag | KGDAgents: A Knowledge Graph Enhanced Multi-agent Framework Fo |
| 588 | `R02411` | 2026 International Conference on E | #benchmark #rag | Comparative Evaluation of Advanced RAG Architectures for Medic |
| 589 | `R02415` | International Journal of Advances  |  | Agentic Generative AI Framework for Intelligent Disease Predic |
| 590 | `R02441` | 2026 7th International Conference  | #benchmark #diagnosis #multi-agent #rag #tools #verify | Multi-Agent LLM Framework for Preliminary Disease Diagnosis |
| 591 | `R02579` | 2026 29th International Conference | #adaptive #benchmark #diagnosis #difficulty | Large Language Model-Based Collaborative Framework for TCM Rea |
| 592 | `R02599` | 2026 IEEE 50th Annual Computers, S | #benchmark #debate #diagnosis #safety #verify | Two Minds are Safer Than One: Argumentative Llm Agents for Cli |
| 593 | `R02637` | Pattern Recognition | #diagnosis | ATCMD-Bench: Agentic Traditional Chinese Medicine diagnosis be |
| 594 | `R02715` | 2026 International Seminar on Inte | #rag #safety #verify | ContextCheck: A Self-Consistency Framework for Hallucination D |
| 595 | `R02735` | 2026 13th International Conference | #adaptive #benchmark #ensemble #safety #verify | A Multi-Model Approach to Mitigate Hallucinations in Large Lan |
| 596 | `R02752` | Expert systems with applications |  | CDAFlow: Enhancing LLM clinical decision-making through agenti |
| 597 | `R02882` | INTED Proceedings | #multi-agent | EXPLORING MULTI-LLM GENERATION AND AI-BASED QUALITY CONTROL FO |
| 598 | `R02902` | International Workshop on Spoken D | #multi-agent #tools | CoVaPh: A Vision-Language Multi-Agent Dialogue System for Tool |
| 599 | `R02985` | Journal of Clinical Oncology | #benchmark #ensemble #rag #role-play | Personality-driven roles of large language models for axillary |
| 600 | `R03083` | 2026 International Conference on D | #adaptive #cost #multi-agent #rag #safety #verify | Hierarchical Agent Architecture for Clinical Decision Support  |
| 601 | `R03326` | Expert systems with applications |  | MCQsAgent: Towards human-level MCQs generation via collaborati |
| 602 | `R03456` | Proceedings of the 25th Internatio | #cost #mmlu #rag #safety #verify | SCMRAG 2.0: Efficient and Scalable Multi-hop Graph RAG with Mu |
| 603 | `R03619` | 2026 6th Middle East and North Afr | #benchmark #cost #debate #diagnosis #multi-agent #verify | A Supervisor-Coordinated Multi-Agent Architecture with ReAct R |
| 604 | `R03628` | IEEE Transactions on Affective Com |  | Toward Empathetic Care: An LLM-Based Multi-Intention Recogniti |
| 605 | `R03630` | IEEE Transactions on Services Comp | #adaptive #safety | RACE: Risk-Aware Cloud-Edge Orchestration with Online Adaptive |
| 606 | `R03635` | ICASSP 2026 - 2026 IEEE Internatio | #cost | TOKCOINFER: Token-Level Multi-Model Collaboration for Energy-E |
| 607 | `R03714` | 2026 29th International Conference | #benchmark #diagnosis #rag | A Dual-source Fusion Enhancement method for Question Answering |
| 608 | `R03723` | 2026 7th International Conference  | #adaptive #rag #safety #verify | A Book-Verified Retrieval-Augmented Medical Chatbot for Reliab |
| 609 | `R03785` | 2026 5th International Conference  | #benchmark #role-play | Nexoria Framework for Agentic Clinical Intelligence through Ca |
| 610 | `R03838` | Lecture Notes in Computer Science  | #adaptive #cost | BDGAR: Belief Drift-Guided Adaptive Reasoning for Efficient La |
| 611 | `R03865` | Applied Intelligence |  | KG-guided proactive questioning for LLMs in multi-turn interac |
| 612 | `R03900` |  | #preprint | Semantic self-distillation for language model uncertainty |
| 613 | `R03913` | Lecture Notes in Computer Science  | #diagnosis | VAIDYA: Validated Agents for Intelligent Diagnosis and Yielded |
| 614 | `R03955` | Lecture Notes in Computer Science  | #rag | An Agentic RAG-Based LLM System for Medicine Recommendation |
| 615 | `R03963` | Lecture Notes in Computer Science  |  | CREK: Contextualized Reasoning-Graph and Epistemic Knowledge-G |
| 616 | `R03970` | Computers in Biology and Medicine | #benchmark #diagnosis #role-play | Ollama-driven medical insights using LLMs with a federated lea |
| 617 | `R04187` | China Digital Medicine | #multi-agent | Research on an intelligent triage system based on multi-agent  |
| 618 | `R04256` | Acta Electronica Sinica |  | LLM-Guided Inference Driven by Consensus in AI-Model Network |
| 619 | `R04276` | Chinese Master's Theses Full-text  |  | Research on Intelligent Generation Methods of Medical Dialogue |
| 620 | `R04277` | Chinese Master's Theses Full-text  | #multi-agent | Semantic-Driven Multi-agent Collaboration and Multi-source Ret |
| 621 | `R04290` | Chinese Master's Theses Full-text  | #rag | Research on Collaborative Knowledge Graphs and Medical Large L |
| 622 | `R04291` | Research on Library Science | #multi-agent #rag | A Deep Literature Retrieval Method Based on Multi-Agent Collab |
| 623 | `R04292` | Journal of the China Society for S | #benchmark | Construction and Evaluation of Intelligent Medical Q&A System  |
| 624 | `R04324` | Computer Science | #multi-agent | PharCare: Multi-Agent Collaboration Framework for Pharmaceutic |
| 625 | `R04668` | Engineering applications of artifi | #multi-agent | Knowledge-guided multi-agent framework for intelligent acupunc |
| 626 | `R04695` | IEEE Transactions on Dependable an | #benchmark #debate #multi-agent #rag #safety | AgentChain: Blockchain-Empowered Multi-Agent Coordination for  |
| 627 | `R04720` | IEEE Transactions on Dependable an | #multi-agent #safety | Cracks in Collaboration: Threat Models and Attacks on Multi-LL |
| 628 | `R04730` | 2026 International Conference on G | #adaptive #benchmark #cost #difficulty #ensemble | MonoRouter: Enforcing Monotonicity in Item Response Theory for |
| 629 | `R01376` | Nature Reviews Bioengineering |  | Application of large language models in medicine |
| 630 | `R01380` | 2025 5th International Conference  | #benchmark #cost #diagnosis #safety | Med-Guard: LLM-Based Diagnostic System with Safety Guardrails |
| 631 | `R01421` | Blood | #benchmark #diagnosis #role-play #safety #tools | Artificial intelligence‑driven virtual tumor board enhances pr |
| 632 | `R01504` | Conference and Labs of the Evaluat |  | NCU-IISR: Biomedical Question Answering via Gemini and GPT API |
| 633 | `R01679` | 2025 IEEE 7th International Confer | #benchmark #medqa #multi-agent | An Iterative Multi-Agent Analysis for Automated Evaluation in  |
| 634 | `R01726` | 2025 IEEE International Conference | #benchmark #difficulty #rag #tools | Chimera-3X: A Hybrid Cognitive Engine for Retrieval-Augmented  |
| 635 | `R01746` | Conference and Labs of the Evaluat | #rag | Exploring Retrieval-Reranking and LLM-Based Answer Generation  |
| 636 | `R01948` | 2025 Annual Computer Security Appl | #benchmark #difficulty #multi-agent #safety #tools #verify | AI on Trial: LLM-as-a-Judge for Private and Reliable Clinical  |
| 637 | `R02000` | 2025 28th International Symposium  | #diagnosis #difficulty #ensemble #medqa #rag | Distributed Consensus for Uncertainty in Medical Diagnosis |
| 638 | `R02004` | Nature Medicine | #benchmark | An evaluation framework for clinical use of large language mod |
| 639 | `R02018` | Clinical Cancer Research | #benchmark #ensemble #rag #safety #verify | Abstract B017: Check: A hybrid continuous-learning framework f |
| 640 | `R02082` | 2025 3rd International Conference  | #benchmark #cost #mmlu #multi-agent #small-model #tools | From Large to Small Language Models for Balanced Performance a |
| 641 | `R02135` | IberLEF@SEPLN | #multi-agent | JFra-Team at PROFE 2025: A Multi-Agent Zero-Shot System for Sp |
| 642 | `R02205` | SEPLN-PD |  | Behavioural Study of an Intelligent Agent Guided by Local LLM  |
| 643 | `R02283` | BMJ Military Health | #adaptive #benchmark #cost #diagnosis #rag #role-play #safety #small-model #tools #verify | A19 Developing reliable artificially intelligent (AI) agents f |
| 644 | `R02332` | Blood | #benchmark #cost #diagnosis #difficulty #role-play #safety | Artificial intelligence‑driven virtual tumor board enhances pr |
| 645 | `R02746` | Machine Learning in Health Care | #benchmark #multi-agent #role-play | Evaluation of Multi-Agent LLMs in Multidisciplinary Team Decis |
| 646 | `R02804` | Gastroenterology | #multi-agent | Sa1487: USING A MULTI-AGENT LARGE LANGUAGE MODEL FOR CLINICAL  |
| 647 | `R02825` | IEEE Network | #rag | PrismPrompt: Layering Prompt-Enhanced Cloud-Edge Collaborative |
| 648 | `R02841` | 2025 IEEE International Conference | #benchmark #diagnosis #ensemble #rag #safety #verify | A Comparative Analysis of Generative AI Implementation Framewo |
| 649 | `R02891` | 2025 5th International Conference  | #benchmark #diagnosis | MedQuery: A Comprehensive AI-Powered Healthcare Platform with  |
| 650 | `R02919` | Proceedings of the Extended Abstra | #benchmark #cost #diagnosis #rag #role-play | CLONE: Synthetic Guideline-based Clinical Reasoning with Large |
| 651 | `R02955` | 2025 18th International Conference | #cost #difficulty #multi-agent #rag | MAKI-R: A Multi-pathway Agent-Knowledge Integration Framework  |
| 652 | `R02987` | Conference and Labs of the Evaluat |  | Prompting Matters: Snippet-Aware Strategies for Biomedical QA  |
| 653 | `R03065` | 2025 IEEE Annual Congress on Artif | #adaptive #benchmark #cost #ensemble #mmlu | TADEL: Task-Aware Dynamic Ensemble of Lightweight LLMs for Imp |
| 654 | `R03073` | Neural Information Processing Syst | #adaptive #debate #mmlu #multi-agent #small-model #verify | From Self-Check to Consensus: Bayesian Strategic Decoding in L |
| 655 | `R03108` | Blood | #benchmark #diagnosis #difficulty #multi-agent #safety #verify | Artificial intelligence system for delivering interactive and  |
| 656 | `R03174` | 2025 11th International Conference | #adaptive #benchmark #cost #diagnosis #difficulty #multi-agent #rag #verify | A Hierarchical Multi-Agent Framework for Improved Clinical Dia |
| 657 | `R03176` | 2025 IEEE/WIC International Confer | #benchmark #multi-agent #rag #tools | Medical Chat: A Multi-LLM Chatbot for Streamlining Patient Ref |
| 658 | `R03200` | 2025 IEEE International Conference | #diagnosis #difficulty #multi-agent #verify | LAMA-AD: Label-Aware Multi-Agent Alzheimer's Disease Diagnosis |
| 659 | `R03206` | Proceedings of the 2025 CHI Confer | #multi-agent #rag #tools | Accurate Insights, Trustworthy Interactions: Designing a Colla |
| 660 | `R03224` | Critical Care Medicine | #multi-agent | 396: ONE AGENT IS GOOD, IS FIVE BETTER? MULTI-AGENT VERSUS SIN |
| 661 | `R03321` | NORA@NeurIPS | #rag | Biomedical Evidence Retrieval with Agentic RAG and Dual Text E |
| 662 | `R03328` | Neural Information Processing Syst | #multi-agent #rag #verify | Towards Doctor-Like Reasoning: Medical RAG Fusing Knowledge wi |
| 663 | `R03352` | HC@AIxIA+HYDRA | #multi-agent | KaiMed: A Hybrid Multi-Agent AI Platform for Clinical Reasonin |
| 664 | `R03463` | Conference and Labs of the Evaluat | #multi-agent | AQAMS and AQAMS2: Multi Agent Systems for Biomedical Question  |
| 665 | `R03489` | 2025 7th Novel Intelligent and Lea | #benchmark #multi-agent #rag | An Intelligent Virtual Assistant for Symptom Assessment and He |
| 666 | `R03515` | International Conference on Comput | #rag | A Tree-based RAG-Agent Recommendation System: A Case Study in  |
| 667 | `R03594` | 2025 IEEE International Conference | #diagnosis #verify | A Collaborative Agentic AI Framework for Complex Disease Diagn |
| 668 | `R03722` | 2025 IEEE International Conference | #benchmark #cost #safety | From Confidence to Care: Rule-Based Escalation for Trustworthy |
| 669 | `R03856` | Lecture Notes in Computer Science  | #multi-agent | MedAgentSim: Self-evolving Multi-agent Simulations for Realist |
| 670 | `R03877` | Engineering Applications of Artifi |  | Word-Sequence Entropy: Towards uncertainty estimation in free- |
| 671 | `R03953` | 2025 IEEE/ACM 47th International C | #adaptive #benchmark #cost #mmlu | Real-Time Adapting Routing (Rar): Improving Efficiency Through |
| 672 | `R03998` | Lecture Notes in Computer Science  |  | Harmony |
| 673 | `R04367` | Abstracts of the 17th China Nutrit |  | My Nutrition：全科医学知识增强的医疗级轻量化营养大模型 |
| 674 | `R04404` | Chinese Master's Theses Full-text  |  | Inference Enhancement for Large Language Models via Small Expe |
| 675 | `R04446` | Journal of Traditional Chinese Med |  | Construction and Validation of a Large Language Model-Based In |
| 676 | `R04455` | Chinese Master's Theses Full-text  | #rag | Collaborative Reasoning of Graph-Based Knowledge Graph and Lar |
| 677 | `R04471` | Chinese Master's Theses Full-text  | #rag | Research on Retrieval-generation Methods for Knowledge Graph F |
| 678 | `R04504` | 浪潮企业云科技(山东)有限公司; |  | 浪潮云帆数字病人智能体软件项目 |
| 679 | `R04511` | Chinese Master's Theses Full-text  | #role-play | Research on an Intelligent Pre-consultation Method for Persona |
| 680 | `R04513` | Chinese Master's Theses Full-text  |  | Research and Application of Intelligent Triage System Based on |
| 681 | `R04519` | Journal of Frontiers of Computer S |  | Research on Categorical Recognition and Optimization of Halluc |
| 682 | `R01071` | World journal of urology | #benchmark #difficulty #role-play #verify | How does artificial intelligence master urological board exami |
| 683 | `R01273` | medRxiv | #multi-agent #preprint #rag #role-play | The AI Agent in the Room: Informing Objective Decision Making  |
| 684 | `R01417` | 2024 IEEE International Conference | #cost #rag | Collaborating LLMs and PLMs for Medical Tasks |
| 685 | `R01637` | Workshop on Innovative Use of NLP  | #difficulty | ITEC at BEA 2024 Shared Task: Predicting Difficulty and Respon |
| 686 | `R01639` | IEEE International Conference on H | #adaptive #benchmark #medqa #rag #small-model #verify | Beyond the Stethoscope: Operationalizing Interactive Clinical  |
| 687 | `R02279` | 2024 IEEE International Conference | #benchmark #diagnosis #multi-agent #rag #role-play #safety #tools #verify | Autonomous Pharmaceutical Care with Large Language Models |
| 688 | `R03761` | 2024 International Conference on U | #benchmark #diagnosis #rag | A Medical Consultation System Based on Federated Learning Fram |
| 689 | `R03974` |  | #benchmark #preprint | MEDIQ: question-asking LLMs and a benchmark for reliable inter |
| 690 | `R04548` | Chinese Master's Theses Full-text  |  | Research on Medical Question Answering System Based on Entity  |
| 691 | `R01530` | Conference and Labs of the Evaluat |  | Exploring Approaches to Answer Biomedical Questions: From Pre- |
| 692 | `R02892` | European Radiology |  | Transformers, codes and labels: large language modelling for n |
| 693 | `R03187` | 2023 International Conference on C | #debate #diagnosis #safety #verify | SocraHealth: Enhancing Medical Diagnosis and Correcting Histor |
| 694 | `R01370` |  | #multi-agent #preprint | Universal-Adopter LoRA: A Portable Skill Layer for Multi-Agent |
| 695 | `R01374` |  | #multi-agent #preprint | Verbal RL For Multi-Agent Systems |
| 696 | `R01742` |  | #multi-agent #preprint #role-play | Merging ‘Personas’ in Multi-Agent Systems of Language Models |
| 697 | `R01795` |  | #preprint | Triplet-Structured Knowledge Integration for Interactive Medic |
| 698 | `R01823` |  | #preprint | Die Onkologie |
| 699 | `R02050` |  | #preprint | International Journal of Pharmaceutics and Drug Analysis |
| 700 | `R02146` |  | #preprint | Large Language Models in Medicine: Opportunities, Limitations, |
| 701 | `R02225` |  | #diagnosis #preprint | Endoscopy International Open Enhancing Diagnostics: ChatGPT-4‘ |
| 702 | `R02260` |  | #preprint | Designing conversational agents for facilitating patient-physi |
| 703 | `R02304` |  | #preprint | MediGANdist: Improving Smaller Model’s Medical Reasoning via G |
| 704 | `R02362` |  | #preprint | Second Thoughts: Revisable Trailing Context in LLM-Grounded Cl |
| 705 | `R02562` |  | #preprint | HE U SER -C ENTERED I TERATIVE D ESIGN OF AN LLM-P OWERED E DU |
| 706 | `R02572` |  | #preprint | Enhancing Clinical Decision-Making in Oncology with LLM Agents |
| 707 | `R02710` |  | #preprint #small-model | UltimateMedLLM-Llama3-8B: Fine-tuning Llama 3 for Medical Ques |
| 708 | `R02748` |  | #preprint | AI Health Database: Structuring Medical Notes and Imitation Le |
| 709 | `R02751` |  | #benchmark #preprint | B ENCH : Benchmarking Uncertainty in Large Language Models wit |
| 710 | `R02800` |  | #preprint | Medical Question-Generation for Pre-Consultation with LLM In-C |
| 711 | `R02805` |  | #benchmark #preprint | Evaluation of Artificial Intelligence (ChatGPT-5.2) in the Cla |
| 712 | `R02928` |  | #preprint | MedSQLX: Translation of Medical Queries into UDF-Centric SQL |
| 713 | `R02931` |  | #preprint #verify | Minds versus Machines: Rethinking Entailment Verification with |
| 714 | `R02949` |  | #benchmark #preprint | Yesil o1 Pro: Evidence-Based AI Model for Health and Benchmark |
| 715 | `R02997` |  | #preprint | R ETHINKING S ELECTION B IAS IN LLM S : Q UANTIFICATION AND M  |
| 716 | `R03020` |  | #preprint | TỰ ĐỘNG TẠO CÂU HỎI TRẮC NGHIỆM SỬ DỤNG CÁC MÔ HÌNH NGÔN NGỮ L |
| 717 | `R03106` |  | #preprint | Physics in Medicine & Biology |
| 718 | `R03159` |  | #preprint | Hegelian Self-Reflection for Improved Mathematical and Symboli |
| 719 | `R03175` |  | #preprint | Performance of a Novel Medical Artificial Intelligence Large M |
| 720 | `R03264` |  | #debate #preprint #rag | MRCD: Multi-disciplinary RAG-Enhanced Collaborative Debate for |
| 721 | `R03368` |  | #preprint | RIT Digital Institutional Repository RIT Digital Institutional |
| 722 | `R03427` |  | #preprint | of pure for the |
| 723 | `R03458` |  | #preprint | A Systemic View |

### S550. A novel context-aware retrieval framework for biomedical knowledge integration with large language models ★★

- **ID** `R03832` · **年份** 2026 · **发表于** Information Fusion · **DOI** 10.1016/j.inffus.2025.103902
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_inffus_2025_103902.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.inffus.2025.103902
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S551. Magic: AN LLM-based multi-agent activated graph-reasoning intelligent collaboration model for liver disease diagnosis ★★

- **ID** `R03847` · **年份** 2026 · **发表于** Information Fusion · **DOI** 10.1016/j.inffus.2025.103557
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_inffus_2025_103557.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.inffus.2025.103557
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #diagnosis #multi-agent

### S552. RadOncRAG: A Novel Retrieval-Augmented Generation Framework Improves Large Language Model Benchmark Performance in Radiation Oncology ★★

- **ID** `R00653` · **年份** 2025 · **发表于** JCO Clinical Cancer Informatics · **DOI** 10.1200/cci-25-00220 · **PMID** 41237352
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1200_cci_25_00220.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1200/cci-25-00220
- **内容** Purpose Large language models (LLMs) show promise in assisting knowledge-intensive fields such as oncology, where up-to-date information and multidisciplinary expertise are critical.
- **tags** #benchmark #cost #ensemble #rag #role-play #safety #verify

### S553. Research and implementation of medical dialogue mechanism based on LLM and multiagent collaboration ★★

- **ID** `R02117` · **年份** 2025 · **发表于** International Conference on Biomedicine and Intelligent Technology · **DOI** 10.1117/12.3088636
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1117_12_3088636.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1117/12.3088636
- **内容** To address the dual challenges of information overload and misdiagnosis risks in medical decision-making, this paper proposes a three-layer dynamic decision framework (independent layer, interaction layer, and collaboration layer), which is a structured method that integrates large language models (LLMs), multi-agent collaboration, and knowledge graphs for medical decision-making.
- **tags** #adaptive #cmb #diagnosis #multi-agent #rag #safety

### S554. HumanMoD: A multi-RAG collaborative LLM for inclusive urban public healthcare services ★★

- **ID** `R04887` · **年份** 2025 · **发表于** Applied Soft Computing · **DOI** 10.1016/j.asoc.2025.113684
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_asoc_2025_113684.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.asoc.2025.113684
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S555. CRITIC-RAG: Knowledge-Augmented Large Language Models With Verified Retrieval for Improved Medical Reasoning ★

- **ID** `R00347` · **年份** 2026 · **发表于** IEEE journal of biomedical and health informatics · **DOI** 10.1109/jbhi.2026.3687666 · **PMID** 42139130
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_jbhi_2026_3687666.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/jbhi.2026.3687666
- **内容** While retrieval-augmented generation (RAG) presents a promising solution for enhancing large language models (LLMs) in question answering (QA), particularly in knowledge-intensive domains like medicine, it continues to face challenges related to factual consistency and reasoning reliability.
- **tags** #benchmark #medqa #rag #verify

### S556. 面向复杂医疗问答的大模型多智能体框架研究 ★

- **ID** `R04221` · **年份** 2026 · **发表于** 齐鲁工业大学
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S557. Low-Resource Efficient Multi-Stage Tuning Strategy for Biomedical Question Answering Task ★

- **ID** `R02204` · **年份** 2023 · **发表于** 2023 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm58861.2023.10385678
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_bibm58861_2023_10385678.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/bibm58861.2023.10385678
- **内容** The automated question-answering system plays a crucial role in improving the accuracy and efficiency of clinical decision-making.
- **tags** #cost #medqa #pubmedqa

### S558. Toward Efficient and Generalizable Text Dataset Distillation via a Dual-Agent Large Language Model Framework

- **ID** `R00164` · **年份** 2027 · **发表于** International journal of neural systems · **DOI** 10.1142/s0129065727500031 · **PMID** 42459053
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1142_s0129065727500031.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1142/s0129065727500031
- **内容** Large-scale datasets impose substantial training costs on machine learning models. Dataset distillation addresses this issue by synthesizing compact datasets that can achieve performance comparable to that of the original data.
- **tags** #cost #mmlu #rag #small-model

### S559. [Development of a multidisciplinary intelligent nexus for decision support in digestive malignancies and its application to comprehensive perioperative management in older patients]

- **ID** `R00047` · **年份** 2026 · **发表于** Zhonghua wei chang wai ke za zhi = Chinese journal of gastrointestinal surgery · **DOI** 10.3760/cma.j.cn441530-20260529-00214 · **PMID** 42706094
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3760_cma_j_cn441530_20260529_00214.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3760/cma.j.cn441530-20260529-00214
- **内容** We describe the technical architecture of the Huashan Multidisciplinary Intelligent Nexus for Decision Support in Digestive Malignancies (HS-MIND), developed using a reasoning-augmented large language model (ReAG-LLM) and a multi-agent system (MAS).
- **tags** #multi-agent #rag #role-play #safety #tools

### S560. Interoperable Web Platform Based on Large Language Models for Medical Data Analysis: A Protocol for Clinical Decision Support

- **ID** `R00079` · **年份** 2026 · **发表于** Journal of visualized experiments : JoVE · **DOI** 10.3791/72085 · **PMID** 42644472
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3791_72085.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3791/72085
- **内容** Clinical decision-making is frequently hindered by fragmented electronic health records and limited interoperability among heterogeneous healthcare information systems.
- **tags** #benchmark #multi-agent #rag #safety

### S561. Sociodemographic Variability in Pediatric Emergency Decisions by AI

- **ID** `R00363` · **年份** 2026 · **发表于** Pediatrics · **DOI** 10.1542/peds.2025-073479 · **PMID** 42107966
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1542_peds_2025_073479.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1542/peds.2025-073479
- **内容** Background and objectives Large language models (LLMs) have the potential to support clinical decision-making in pediatric settings.
- **tags** #benchmark #ensemble #safety

### S562. Performance of large language models on the Japanese cardiovascular surgery board examination: a comparative analysis of eight contemporary AI models with educational implications

- **ID** `R00388` · **年份** 2026 · **发表于** General Thoracic and Cardiovascular Surgery · **DOI** 10.1007/s11748-026-02304-9 · **PMID** 42043642
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s11748_026_02304_9.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s11748-026-02304-9
- **内容** Objective Large language models (LLMs) have shown strong performance on medical licensing and specialty examinations, but their utility in cardiovascular surgery certification and education remains unknown.
- **tags** #benchmark #ensemble #tools

### S563. Performance of Large Language Models on Diagnostic Radiology Board-Style Questions: A Comparative Evaluation of GPT-4o, Perplexity AI, and OpenEvidence

- **ID** `R00398` · **年份** 2026 · **发表于** Southern medical journal (Birmingham, Ala. Print) · **DOI** 10.14423/smj.0000000000001950 · **PMID** 41999647
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_14423_smj_0000000000001950.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.14423/smj.0000000000001950
- **内容** Objective The objective of this study was to compare the diagnostic accuracy and internal consistency of GPT-4o (Generative Pre-Trained Transformer-4 omni), Perplexity AI (artificial intelligence), and OpenEvidence when applied to text-based, specialty-level radiology board questions.
- **tags** #benchmark #diagnosis #ensemble

### S564. Collaborative multi-agent conversational artificial intelligence for clinical support in Parkinson disease

- **ID** `R00421` · **年份** 2026 · **发表于** Parkinsonism & related disorders · **DOI** 10.1016/j.parkreldis.2026.108292 · **PMID** 41925479
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_parkreldis_2026_108292.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.parkreldis.2026.108292
- **内容** Parkinson disease (PD) is a progressive neurodegenerative disorder that poses significant challenges in diagnosis, treatment planning, and long-term care, as patients and healthcare providers often lack timely and context-specific information.
- **tags** #adaptive #benchmark #diagnosis #multi-agent #rag #role-play

### S565. ASO Visual Abstract: St. Gallen International Breast Cancer Consensus-Based Clinical Decision Validation: Concordance Assessment Between Deep Large Language Model Outputs and Global Expert Panel Recommendations

- **ID** `R00486` · **年份** 2026 · **发表于** Annals of surgical oncology · **DOI** 10.1245/s10434-026-19319-4 · **PMID** 41735724
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1245_s10434_026_19319_4.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1245/s10434-026-19319-4
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #role-play

### S566. A large language model-powered reflective AI agent for evidence-based nursing education: Design and evaluation

- **ID** `R00569` · **年份** 2026 · **发表于** Nurse Education in Practice · **DOI** 10.1016/j.nepr.2026.104710 · **PMID** 41520587
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_nepr_2026_104710.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.nepr.2026.104710
- **内容** Aim To develop and evaluate the Evidence-Based Nursing Expert (EBN-Expert), a domain-specific intelligent agent designed to support reflective learning in evidence-based nursing education.
- **tags** #benchmark #difficulty #rag #tools #verify

### S567. Efficient Tuning Framework for Resource- Constrained Biomedical Question Answering

- **ID** `R00582` · **年份** 2026 · **发表于** IEEE transactions on computational biology and bioinformatics · **DOI** 10.1109/tcbbio.2025.3650547 · **PMID** 41489946
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_tcbbio_2025_3650547.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/tcbbio.2025.3650547
- **内容** Automatic question-answering systems demonstrate valuable utility in the biomedical domain, improving the precision and efficiency of clinical decision-making significantly.
- **tags** #cost #medqa #pubmedqa

### S568. A Comparative Analysis of GPT-4o and ERNIE Bot in a Chinese Radiation Oncology Exam

- **ID** `R00846` · **年份** 2026 · **发表于** Journal of cancer education : the official journal of the American Association for Cancer Education · **DOI** 10.1007/s13187-025-02652-9 · **PMID** 40418520
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s13187_025_02652_9.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s13187-025-02652-9
- **内容** Large language models (LLMs) are increasingly utilized in medical education and practice, yet their application in niche fields such as radiation oncology remains underexplored.
- **tags** #benchmark

### S569. Ensemble Voting of Large Language Models for Multiple-Choice Answer Prediction

- **ID** `R01145` · **年份** 2026 · **发表于** Preprints.org · **DOI** 10.20944/preprints202607.2180.v1
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_20944_preprints202607_2180_v1.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.20944/preprints202607.2180.v1
- **内容** Machine Reading Comprehension (MRC) has become a key benchmark for evaluating natural language processing systems, and multiple-choice question answering is widely adopted for assessing reasoning, comprehension, and commonsense inference capabilities.
- **tags** #adaptive #benchmark #cost #ensemble #preprint #rag #safety

### S570. Frontier Large Language Models for Comprehensive Medication Review in CKD Patients with Polypharmacy: A Trap-Embedded Synthetic Benchmark

- **ID** `R01164` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.05.23.26353939
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_64898_2026_05_23_26353939.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.64898/2026.05.23.26353939
- **内容** Background Patients with CKD and polypharmacy face high rates of drug-related problems, yet comprehensive medication review remains time-intensive and inconsistently performed.
- **tags** #benchmark #difficulty #preprint #safety #verify

### S571. CoDES: A Context-Efficient Framework for Enhancing Small Language Models via Domain-Specific Adaptation and Model Ensembling

- **ID** `R01179` · **年份** 2026 · **发表于** Preprints.org · **DOI** 10.20944/preprints202603.1152.v1
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_20944_preprints202603_1152_v1.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.20944/preprints202603.1152.v1
- **内容** Efficiently adapting large language models (LLMs) to specialized domains remains challenging due to substantial computational and memory requirements.
- **tags** #benchmark #cost #ensemble #medmcqa #preprint #small-model

### S572. Emergent Misinformation Genesis in Multi-Agent LLM Clinical Pipelines

- **ID** `R01220` · **年份** 2026 · **发表于** Authorea Preprints · **DOI** 10.22541/au.177499233.37732392/v1
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_22541_au_177499233_37732392_v1.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.22541/au.177499233.37732392/v1
- **内容** Multi-agent large language model (LLM) pipelines are deployed for clinical decision support under the assumption that collaboration improves safety.
- **tags** #benchmark #debate #diagnosis #multi-agent #preprint #safety

### S573. Generative AI as a catalyst for next-generation medical education: innovation, ethics, and implementation

- **ID** `R01343` · **年份** 2026 · **发表于** AI and Ethics · **DOI** 10.1007/s43681-026-01303-z
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s43681_026_01303_z.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s43681-026-01303-z
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S574. QUEST: A Multi-Metric Framework for Analyzing Consensus in LLM Outputs

- **ID** `R01541` · **年份** 2026 · **发表于** 2026 8th International Conference on Natural Language Processing (ICNLP) · **DOI** 10.1109/icnlp69856.2026.11527644
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icnlp69856_2026_11527644.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icnlp69856.2026.11527644
- **内容** The growing availability of decoder-based Large Language Models (LLMs), both locally hosted and APIaccessible, has intensified the need for systematic comparison of their outputs.
- **tags** #benchmark #safety #tools

### S575. Clinical Decision Support System for Pulmonary Embolism Case Management Using Large Language Model Agents

- **ID** `R01859` · **年份** 2026 · **发表于** International Conference on Agents and Artificial Intelligence · **DOI** 10.5220/0014308700004052
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_5220_0014308700004052.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.5220/0014308700004052
- **内容** .
- **tags** 

### S576. MedAgent: Trustworthy Personalized Consumer Health Search via Multi-Agent Retrieval and Verification

- **ID** `R01898` · **年份** 2026 · **发表于** 2026 Systems and Information Engineering Design Symposium (SIEDS) · **DOI** 10.1109/sieds69358.2026.11540322
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_sieds69358_2026_11540322.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/sieds69358.2026.11540322
- **内容** Access to reliable consumer health information is increasingly challenging as more people seek medical guidance online. Prior studies show that a majority of adults seek health information online, while the quality of search results remains inconsistent.
- **tags** #benchmark #multi-agent #rag #role-play #safety #verify

### S577. Multi-Delibration Enables Collaboration and Reasoning Improvement in Agentic AI Systems for Multimodal Medical Diagnosis

- **ID** `R01920` · **年份** 2026 · **发表于** 2026 International Conference on Circuit, Systems and Communication (ICCSC) · **DOI** 10.1109/iccsc71566.2026.11650471
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iccsc71566_2026_11650471.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iccsc71566.2026.11650471
- **内容** LLM-based multi-agent systems demonstrate potential for medical reasoning through multi-deliberation, yet the specific interaction mechanisms that enable collaborative diagnostic improvement remain poorly understood.
- **tags** #diagnosis #multi-agent #role-play

### S578. An Agentic Hybrid LLM-RAG Framework for Explainable Clinical Decision Support

- **ID** `R01953` · **年份** 2026 · **发表于** International Conference on Agents and Artificial Intelligence · **DOI** 10.5220/0014459100004052
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_5220_0014459100004052.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.5220/0014459100004052
- **内容** : The fast evolution of Large Language Models (LLMs) has provided new opportunities to intelligent Clinical Decision Support Systems (CDSS), but such issues as hallucination, absent interpretability, and poor factual foundation still exist.
- **tags** #benchmark #diagnosis #medqa #pubmedqa #rag #safety #verify

### S579. MedCouncil: A Debate-Enabled Multi-Agent Framework for Second-Opinion Clinical Decision Support in General Internal Medicine

- **ID** `R01993` · **年份** 2026 · **发表于** 2026 7th International Conference on Big Data Analytics and Practices (IBDAP) · **DOI** 10.1109/ibdap69915.2026.11677991
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_ibdap69915_2026_11677991.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/ibdap69915.2026.11677991
- **内容** Large Language Models (LLMs) show promise in healthcare, but single-model systems often suffer from hallucinations, lack transparency, and have limited clinical safety.
- **tags** #adaptive #benchmark #debate #diagnosis #multi-agent #role-play #safety #tools

### S580. Human-Governed Multi-Agent Clinical Reasoning Framework

- **ID** `R02011` · **年份** 2026 · **发表于** IEEE/ACM International Conference on Connected Health: Applications, Systems and Engineering Technologies · **DOI** 10.1109/chase69719.2026.00066
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_chase69719_2026_00066.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/chase69719.2026.00066
- **内容** Large language models (LLMs) show promise in medical reasoning, but their direct deployment in clinical settings faces challenges related to opacity, output instability, and lack of explicit uncertainty control.
- **tags** #diagnosis #multi-agent

### S581. Abstract PD11-09: The St. Gallen AI Consensus - Should AI have a vote?

- **ID** `R02014` · **年份** 2026 · **发表于** Clinical Cancer Research · **DOI** 10.1158/1557-3265.sabcs25-pd11-09
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1158_1557_3265_sabcs25_pd11_09.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1158/1557-3265.sabcs25-pd11-09
- **内容** Early breast cancer treatment requires complex individual risk assessment integrating tumor biology, staging, and patient factors. This complexity creates heterogeneous treatment approaches globally.
- **tags** #difficulty #role-play #safety #verify

### S582. Layered Large Language Models in Technical Automation: A Mixture-of-Agents Approach

- **ID** `R02035` · **年份** 2026 · **发表于** 2026 International Conference on Computing, Sciences and Communications (ICCSC) · **DOI** 10.1109/iccsc67078.2026.11468379
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iccsc67078_2026_11468379.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iccsc67078.2026.11468379
- **内容** The present study brings forth the MoA (Mixture of-Agents) architecture that consolidates multiple Large Language Models (LLMs), such as Claude, Gemini, and GPT4, to automate complex technical workflows more efficiently.
- **tags** #cost #ensemble #mmlu #multi-agent #safety

### S583. Hierarchical agent reflection for aligning LLM reasoning with clinical diagnostic processes

- **ID** `R02041` · **年份** 2026 · **发表于** Health Information Science and Systems · **DOI** 10.1007/s13755-025-00410-1 · **PMID** 41497892
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s13755_025_00410_1.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s13755-025-00410-1
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #diagnosis

### S584. UniTor at PFB: Constrained Agentic Prompting and Self-Consistency for Financial Multi-Choice QA

- **ID** `R02078` · **年份** 2026 · **发表于** International Workshop on Evaluation of Natural Language and Speech Tools for Italian
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S585. Leveraging Retrieval-Augmented Generation and Agentic AI for Patient Report Intelligence

- **ID** `R02293` · **年份** 2026 · **发表于** 2026 2nd International Conference on Cognitive Computing in Engineering, Communications, Sciences and Biomedical Health Informatics (IC3ECSBHI) · **DOI** 10.1109/ic3ecsbhi67834.2026.11468982
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_ic3ecsbhi67834_2026_11468982.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/ic3ecsbhi67834.2026.11468982
- **内容** The emerging unstructured digital health data has increased exponentially to introduce a sense of urgency towards autonomous systems that can provide a high level of accuracy and rigor in clinical interpretation.
- **tags** #adaptive #debate #rag #safety #verify

### S586. Navigator: A Knowledge Graph and Agent-based Framework for Guiding Large Language Models toward Accurate and Reliable Medical Reasoning

- **ID** `R02366` · **年份** 2026 · **发表于** 2026 29th International Conference on Computer Supported Cooperative Work in Design (CSCWD) · **DOI** 10.1109/cscwd68734.2026.11581682
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_cscwd68734_2026_11581682.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/cscwd68734.2026.11581682
- **内容** Large language models (LLMs) have achieved remarkable advances in natural language understanding and medical reasoning. However, hallucinations remain a critical challenge in medical applications.
- **tags** #rag #safety #verify

### S587. KGDAgents: A Knowledge Graph Enhanced Multi-agent Framework For Clinical Diagnosis

- **ID** `R02403` · **年份** 2026 · **发表于** 2026 29th International Conference on Computer Supported Cooperative Work in Design (CSCWD) · **DOI** 10.1109/cscwd68734.2026.11582439
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_cscwd68734_2026_11582439.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/cscwd68734.2026.11582439
- **内容** Clinical diagnosis is a core task in medical practice, as it directly determines whether patients can receive timely and accurate treatment.
- **tags** #adaptive #diagnosis #multi-agent #rag

### S588. Comparative Evaluation of Advanced RAG Architectures for Medical Question Answering

- **ID** `R02411` · **年份** 2026 · **发表于** 2026 International Conference on Emerging Technologies in Computing and Communication (ETCC) · **DOI** 10.1109/etcc69750.2026.11681946
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_etcc69750_2026_11681946.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/etcc69750.2026.11681946
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #rag

### S589. Agentic Generative AI Framework for Intelligent Disease Prediction and Clinical Decision-Making in Smart Healthcare

- **ID** `R02415` · **年份** 2026 · **发表于** International Journal of Advances in Applied Computational Intelligence · **DOI** 10.54216/ijaaci.080105
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_54216_ijaaci_080105.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.54216/ijaaci.080105
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S590. Multi-Agent LLM Framework for Preliminary Disease Diagnosis

- **ID** `R02441` · **年份** 2026 · **发表于** 2026 7th International Conference On Computational Vision and Bio Inspired Computing (ICCVBIC) · **DOI** 10.1109/iccvbic71195.2026.11689038
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iccvbic71195_2026_11689038.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iccvbic71195.2026.11689038
- **内容** Effective healthcare delivery depends on early and precise disease diagnosis.
- **tags** #benchmark #diagnosis #multi-agent #rag #tools #verify

### S591. Large Language Model-Based Collaborative Framework for TCM Reasoning and Aging-Accessible Healthcare

- **ID** `R02579` · **年份** 2026 · **发表于** 2026 29th International Conference on Computer Supported Cooperative Work in Design (CSCWD) · **DOI** 10.1109/cscwd68734.2026.11582045
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_cscwd68734_2026_11582045.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/cscwd68734.2026.11582045
- **内容** Aging societies increasingly require intelligent and accessible technologies that can assist the elderly in daily health management.
- **tags** #adaptive #benchmark #diagnosis #difficulty

### S592. Two Minds are Safer Than One: Argumentative Llm Agents for Clinical Diagnosis

- **ID** `R02599` · **年份** 2026 · **发表于** 2026 IEEE 50th Annual Computers, Software, and Applications Conference (COMPSAC) · **DOI** 10.1109/compsac69091.2026.00028
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_compsac69091_2026_00028.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/compsac69091.2026.00028
- **内容** Large Language Models (LLMs) show strong potential for clinical reasoning, yet their deployment in medical decision support is hindered by hallucinations, overconfidence, and limited transparency.
- **tags** #benchmark #debate #diagnosis #safety #verify

### S593. ATCMD-Bench: Agentic Traditional Chinese Medicine diagnosis benchmark for Large Language Models via multi-agent simulation

- **ID** `R02637` · **年份** 2026 · **发表于** Pattern Recognition · **DOI** 10.1016/j.patcog.2026.113679
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_patcog_2026_113679.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.patcog.2026.113679
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #diagnosis #multi-agent

### S594. ContextCheck: A Self-Consistency Framework for Hallucination Detection in Retrieval-Augmented Generation Systems

- **ID** `R02715` · **年份** 2026 · **发表于** 2026 International Seminar on Intelligent Business and Edge-Computing Research (ISIBER) · **DOI** 10.1109/isiber68248.2026.11470068
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_isiber68248_2026_11470068.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/isiber68248.2026.11470068
- **内容** Retrieval-Augmented Generation (RAG) systems combine large language models with external knowledge retrieval but remain vulnerable to hallucinations, generating plausible but factually incorrect content.
- **tags** #rag #safety #verify

### S595. A Multi-Model Approach to Mitigate Hallucinations in Large Language Models

- **ID** `R02735` · **年份** 2026 · **发表于** 2026 13th International Conference on Computing for Sustainable Global Development (INDIACom) · **DOI** 10.23919/indiacom70271.2026.11526014
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_23919_indiacom70271_2026_11526014.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.23919/indiacom70271.2026.11526014
- **内容** Large Language Models (LLMs) frequently generate realistic output that is factually incorrect or illogical, a phenomenon also referred to as hallucinations.
- **tags** #adaptive #benchmark #ensemble #safety #verify

### S596. CDAFlow: Enhancing LLM clinical decision-making through agentic workflow

- **ID** `R02752` · **年份** 2026 · **发表于** Expert systems with applications · **DOI** 10.1016/j.eswa.2026.131806
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_eswa_2026_131806.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.eswa.2026.131806
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S597. EXPLORING MULTI-LLM GENERATION AND AI-BASED QUALITY CONTROL FOR HIGH-LEVEL BPMN EXAM QUESTIONS

- **ID** `R02882` · **年份** 2026 · **发表于** INTED Proceedings · **DOI** 10.21125/inted.2026.1751
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_21125_inted_2026_1751.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.21125/inted.2026.1751
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S598. CoVaPh: A Vision-Language Multi-Agent Dialogue System for Tool-Augmented Pharmacogenetic Reasoning and Personalized Guidance

- **ID** `R02902` · **年份** 2026 · **发表于** International Workshop on Spoken Dialogue Systems Technology
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #role-play #tools

### S599. Personality-driven roles of large language models for axillary surgery recommendation

- **ID** `R02985` · **年份** 2026 · **发表于** Journal of Clinical Oncology · **DOI** 10.1200/jco.2026.44.16_suppl.e13703
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1200_jco_2026_44_16_suppl_e13703.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1200/jco.2026.44.16_suppl.e13703
- **内容** e13703 Background: Large language models (LLMs) are increasingly evaluated for clinical decision support. Inclinical practice, surgical oncologists vary in decision style, tolerance of uncertainty, and willingness tocommit with incomplete information.
- **tags** #benchmark #ensemble #rag #role-play

### S600. Hierarchical Agent Architecture for Clinical Decision Support in Drug-Drug Interaction (DDI) Analysis

- **ID** `R03083` · **年份** 2026 · **发表于** 2026 International Conference on Data Science, Agents and Artificial Intelligence (ICDSAAI) · **DOI** 10.1109/icdsaai69492.2026.11505194
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icdsaai69492_2026_11505194.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icdsaai69492.2026.11505194
- **内容** Adverse (Drug-Drug Interactions) DDIs are a critical concern for patient safety, and they contribute to a significant proportion of preventable morbidity and hospital admissions.
- **tags** #adaptive #cost #multi-agent #rag #safety #verify

### S601. MCQsAgent: Towards human-level MCQs generation via collaborative multi-agent AI framework

- **ID** `R03326` · **年份** 2026 · **发表于** Expert systems with applications · **DOI** 10.1016/j.eswa.2026.132876
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_eswa_2026_132876.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.eswa.2026.132876
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S602. SCMRAG 2.0: Efficient and Scalable Multi-hop Graph RAG with Multimodal Knowledge-Graphs and Agentic Self-Correction

- **ID** `R03456` · **年份** 2026 · **发表于** Proceedings of the 25th International Conference on Autonomous Agents and Multiagent Systems · **DOI** 10.65109/ayba8976
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_65109_ayba8976.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.65109/ayba8976
- **内容** We present SCMRAG 2.0, a next-generation retrieval-augmented generation framework that unifies text, image, and structured data into a Multimodal Knowledge Graph.
- **tags** #cost #mmlu #rag #safety #verify

### S603. A Supervisor-Coordinated Multi-Agent Architecture with ReAct Reasoning and FHIR Integration, Achieving 41% Diagnostic Time Reduction in Telemedicine Workflows

- **ID** `R03619` · **年份** 2026 · **发表于** 2026 6th Middle East and North Africa Communications Conference (MENACOMM) · **DOI** 10.1109/menacomm69507.2026.11532940
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_menacomm69507_2026_11532940.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/menacomm69507.2026.11532940
- **内容** Telemedicine faces persistent challenges in terms of communication efficiency, triage accuracy, and documentation burden.
- **tags** #benchmark #cost #debate #diagnosis #multi-agent #verify

### S604. Toward Empathetic Care: An LLM-Based Multi-Intention Recognition Framework for Mental Health and Complex Medical Queries

- **ID** `R03628` · **年份** 2026 · **发表于** IEEE Transactions on Affective Computing · **DOI** 10.1109/taffc.2026.3728254
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_taffc_2026_3728254.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/taffc.2026.3728254
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S605. RACE: Risk-Aware Cloud-Edge Orchestration with Online Adaptive Calibration for Trustworthy LLM Services

- **ID** `R03630` · **年份** 2026 · **发表于** IEEE Transactions on Services Computing · **DOI** 10.1109/tsc.2026.3726297
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_tsc_2026_3726297.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/tsc.2026.3726297
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #adaptive #safety

### S606. TOKCOINFER: Token-Level Multi-Model Collaboration for Energy-Efficient LLM Inference

- **ID** `R03635` · **年份** 2026 · **发表于** ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · **DOI** 10.1109/icassp55912.2026.11464816
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icassp55912_2026_11464816.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icassp55912.2026.11464816
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #cost

### S607. A Dual-source Fusion Enhancement method for Question Answering on Acute Mountain Sickness

- **ID** `R03714` · **年份** 2026 · **发表于** 2026 29th International Conference on Computer Supported Cooperative Work in Design (CSCWD) · **DOI** 10.1109/cscwd68734.2026.11582261
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_cscwd68734_2026_11582261.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/cscwd68734.2026.11582261
- **内容** Retrieval-Augmented Generation (RAG) has advanced the capabilities of Large Language Models (LLMs) in domain-specific Question Answering (QA). However, traditional RAG frameworks falter in complex medical domains like Acute Mountain Sickness (AMS).
- **tags** #benchmark #diagnosis #rag

### S608. A Book-Verified Retrieval-Augmented Medical Chatbot for Reliable and Explainable Healthcare Assistance

- **ID** `R03723` · **年份** 2026 · **发表于** 2026 7th International Conference on Intelligent Communication Technologies and Virtual Mobile Networks (ICICV) · **DOI** 10.1109/icicv68925.2026.11554575
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icicv68925_2026_11554575.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icicv68925.2026.11554575
- **内容** Medical chatbots using artificial intelligence are finding more and more application in offering health-related information as well as helping users comprehend their medical conditions.
- **tags** #adaptive #rag #safety #verify

### S609. Nexoria Framework for Agentic Clinical Intelligence through Causal Multimodal Knowledge Learning

- **ID** `R03785` · **年份** 2026 · **发表于** 2026 5th International Conference on Computer Networks, Big Data and IoT (ICCBI) · **DOI** 10.1109/iccbi68589.2026.11619760
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iccbi68589_2026_11619760.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iccbi68589.2026.11619760
- **内容** Rapid advancements in multimodal healthcare data (EHR, medical imaging, genomic repository, wearable, lab reports), have provided great opportunities for intelligent clinical decision support.
- **tags** #benchmark #role-play

### S610. BDGAR: Belief Drift-Guided Adaptive Reasoning for Efficient Large Language Model Inference

- **ID** `R03838` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Advanced Intelligent Computing Technology and Applications · **DOI** 10.1007/978-981-92-3417-2_8
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_981_92_3417_2_8.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-981-92-3417-2_8
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #adaptive #cost

### S611. KG-guided proactive questioning for LLMs in multi-turn interactive medical reasoning

- **ID** `R03865` · **年份** 2026 · **发表于** Applied Intelligence · **DOI** 10.1007/s10489-026-07186-1
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s10489_026_07186_1.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s10489-026-07186-1
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S612. Semantic self-distillation for language model uncertainty

- **ID** `R03900` · **年份** 2026 · **发表于** NR · **DOI** 10.5555/3844975.3845184
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_5555_3844975_3845184.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.5555/3844975.3845184
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S613. VAIDYA: Validated Agents for Intelligent Diagnosis and Yielded Analysis

- **ID** `R03913` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Artificial Intelligence in Medicine · **DOI** 10.1007/978-3-032-30813-9_6
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_3_032_30813_9_6.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-3-032-30813-9_6
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #diagnosis

### S614. An Agentic RAG-Based LLM System for Medicine Recommendation

- **ID** `R03955` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Advances and Trends in Artificial Intelligence. Theory and Applications · **DOI** 10.1007/978-981-92-2888-1_26
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_981_92_2888_1_26.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-981-92-2888-1_26
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S615. CREK: Contextualized Reasoning-Graph and Epistemic Knowledge-Guided Medical Hallucination Detection

- **ID** `R03963` · **年份** 2026 · **发表于** Lecture Notes in Computer Science Advanced Intelligent Computing Technology and Applications · **DOI** 10.1007/978-981-92-3417-2_2
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_981_92_3417_2_2.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-981-92-3417-2_2
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #safety

### S616. Ollama-driven medical insights using LLMs with a federated learning approach

- **ID** `R03970` · **年份** 2026 · **发表于** Computers in Biology and Medicine · **DOI** 10.1016/j.compbiomed.2026.111514
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_compbiomed_2026_111514.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.compbiomed.2026.111514
- **内容** Traditional medical diagnostics often suffer from delays and inconsistencies due to the manual interpretation of unstructured patient data.
- **tags** #benchmark #diagnosis #role-play

### S617. Research on an intelligent triage system based on multi-agent and knowledge graph reinforcement reasoning technology

- **ID** `R04187` · **年份** 2026 · **发表于** China Digital Medicine
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #rag

### S618. LLM-Guided Inference Driven by Consensus in AI-Model Network

- **ID** `R04256` · **年份** 2026 · **发表于** Acta Electronica Sinica
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S619. Research on Intelligent Generation Methods of Medical Dialogue Based on Retrieval-Augmented Generation

- **ID** `R04276` · **年份** 2026 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S620. Semantic-Driven Multi-agent Collaboration and Multi-source Retrieval-Augmented Large Language Models for Complex Reasoning Tasks

- **ID** `R04277` · **年份** 2026 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #rag

### S621. Research on Collaborative Knowledge Graphs and Medical Large Language Models for Clinical Decision Support

- **ID** `R04290` · **年份** 2026 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S622. A Deep Literature Retrieval Method Based on Multi-Agent Collaboration

- **ID** `R04291` · **年份** 2026 · **发表于** Research on Library Science
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #rag

### S623. Construction and Evaluation of Intelligent Medical Q&A System for Chronic Diseases: A Hybrid Modeling Approach Based on GraphRAG and MoE

- **ID** `R04292` · **年份** 2026 · **发表于** Journal of the China Society for Scientific and Technical Information
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #rag

### S624. PharCare: Multi-Agent Collaboration Framework for Pharmaceutical Care

- **ID** `R04324` · **年份** 2026 · **发表于** Computer Science
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S625. Knowledge-guided multi-agent framework for intelligent acupuncture diagnosis and reasoning

- **ID** `R04668` · **年份** 2026 · **发表于** Engineering applications of artificial intelligence · **DOI** 10.1016/j.engappai.2026.116139
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_engappai_2026_116139.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.engappai.2026.116139
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #diagnosis #multi-agent

### S626. AgentChain: Blockchain-Empowered Multi-Agent Coordination for Trustworthy LLM Question-Answering Systems

- **ID** `R04695` · **年份** 2026 · **发表于** IEEE Transactions on Dependable and Secure Computing · **DOI** 10.1109/tdsc.2026.3685256
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_tdsc_2026_3685256.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/tdsc.2026.3685256
- **内容** Multi-agent architectures leveraging Large Language Models (LLMs) have significantly advanced the precision of Question Answering (QA) systems across diverse domains.
- **tags** #benchmark #debate #multi-agent #rag #safety

### S627. Cracks in Collaboration: Threat Models and Attacks on Multi-LLM Collaborative Systems

- **ID** `R04720` · **年份** 2026 · **发表于** IEEE Transactions on Dependable and Secure Computing · **DOI** 10.1109/tdsc.2026.3670889
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_tdsc_2026_3670889.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/tdsc.2026.3670889
- **内容** Multi-LLM collaborative systems have attracted significant attention as a promising solution for complex tasks, enabling multiple large language models (LLMs) with different domains to work together toward a common goal.
- **tags** #multi-agent #safety

### S628. MonoRouter: Enforcing Monotonicity in Item Response Theory for LLM Routing

- **ID** `R04730` · **年份** 2026 · **发表于** 2026 International Conference on Generative Artificial Intelligence and Information Security (GAIIS) · **DOI** 10.1109/gaiis69281.2026.11519177
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_gaiis69281_2026_11519177.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/gaiis69281.2026.11519177
- **内容** The development of large language models(LLMs) has led to the emergence of many small models focused on specific domains, which demonstrate outstanding performance in those areas.
- **tags** #adaptive #benchmark #cost #difficulty #ensemble

### S629. Application of large language models in medicine

- **ID** `R01376` · **年份** 2025 · **发表于** Nature Reviews Bioengineering · **DOI** 10.1038/s44222-025-00279-5
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1038_s44222_025_00279_5.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1038/s44222-025-00279-5
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S630. Med-Guard: LLM-Based Diagnostic System with Safety Guardrails

- **ID** `R01380` · **年份** 2025 · **发表于** 2025 5th International Conference on AI-ML-Systems (AIMLSystems) · **DOI** 10.1109/aimlsystems67835.2025.11331206
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_aimlsystems67835_2025_11331206.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/aimlsystems67835.2025.11331206
- **内容** Recent advances in large language models (LLMs) have significantly enhanced their capabilities across various domains, including coding, mathematical reasoning, and creative writing.
- **tags** #benchmark #cost #diagnosis #safety

### S631. Artificial intelligence‑driven virtual tumor board enhances precision care in Acute Myeloid Leukemia (AML)

- **ID** `R01421` · **年份** 2025 · **发表于** Blood · **DOI** 10.1182/blood-2025-5176
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1182_blood_2025_5176.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1182/blood-2025-5176
- **内容** Background and Aims Acute Myeloid Leukemia (AML) presents significant diagnostic and therapeutic challenges due to rapidly evolving genomic risk classifications and the emergence of novel treatment options.
- **tags** #benchmark #diagnosis #role-play #safety #tools

### S632. NCU-IISR: Biomedical Question Answering via Gemini and GPT APIs in the BioASQ 13b Phase B Challenge

- **ID** `R01504` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S633. An Iterative Multi-Agent Analysis for Automated Evaluation in NLG Tasks

- **ID** `R01679` · **年份** 2025 · **发表于** 2025 IEEE 7th International Conference on Cognitive Machine Intelligence (CogMI) · **DOI** 10.1109/cogmi67134.2025.00012
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_cogmi67134_2025_00012.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/cogmi67134.2025.00012
- **内容** Evaluating the similarity of generated text and reference text in natural language generation (NLG) remains a challenge. Current automatic evaluation methods have limitations and fall short of expectations.
- **tags** #benchmark #medqa #multi-agent

### S634. Chimera-3X: A Hybrid Cognitive Engine for Retrieval-Augmented Biomedical Consulting

- **ID** `R01726` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm66473.2025.11356117
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_bibm66473_2025_11356117.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/bibm66473.2025.11356117
- **内容** Biomedical question answering remains a challenging task due to the complexity of clinical knowledge and the limitations of general-purpose large language models (LLMs) in providing accurate, domain-specific responses.
- **tags** #benchmark #difficulty #rag #tools

### S635. Exploring Retrieval-Reranking and LLM-Based Answer Generation for Biomedical QA

- **ID** `R01746` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S636. AI on Trial: LLM-as-a-Judge for Private and Reliable Clinical Decision-Making

- **ID** `R01948` · **年份** 2025 · **发表于** 2025 Annual Computer Security Applications Conference Workshops (ACSAC Workshops) · **DOI** 10.1109/acsacw69556.2025.00033
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_acsacw69556_2025_00033.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/acsacw69556.2025.00033
- **内容** Artificial Intelligence (AI) is changing the way healthcare works by helping doctors make better decisions.
- **tags** #benchmark #difficulty #multi-agent #safety #tools #verify

### S637. Distributed Consensus for Uncertainty in Medical Diagnosis

- **ID** `R02000` · **年份** 2025 · **发表于** 2025 28th International Symposium on Real-Time Distributed Computing (ISORC) · **DOI** 10.1109/isorc65339.2025.00050
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_isorc65339_2025_00050.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/isorc65339.2025.00050
- **内容** Medical diagnosis using large language models (LLMs) like GPT-4 has shown significant promise with advancements such as MedPrompt, which leverages chain-of-thought (CoT) reasoning and choice-shuffling ensembles.
- **tags** #diagnosis #difficulty #ensemble #medqa #rag

### S638. An evaluation framework for clinical use of large language models in patient interaction tasks

- **ID** `R02004` · **年份** 2025 · **发表于** Nature Medicine · **DOI** 10.1038/s41591-024-03328-5 · **PMID** 39747685
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1038_s41591_024_03328_5.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1038/s41591-024-03328-5
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark

### S639. Abstract B017: Check: A hybrid continuous-learning framework for enhancing factual reliability in clinical language models

- **ID** `R02018` · **年份** 2025 · **发表于** Clinical Cancer Research · **DOI** 10.1158/1557-3265.aimachine-b017
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1158_1557_3265_aimachine_b017.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1158/1557-3265.aimachine-b017
- **内容** Large Language Models (LLMs) possess significant potential across diverse clinical applications. However, their tendency to generate factual inaccuracies, termed hallucinations, presents a major obstacle to their dependable use in healthcare settings.
- **tags** #benchmark #ensemble #rag #safety #verify

### S640. From Large to Small Language Models for Balanced Performance and Benchmarking

- **ID** `R02082` · **年份** 2025 · **发表于** 2025 3rd International Conference on Artificial Intelligence, Blockchain, and Internet of Things (AIBThings) · **DOI** 10.1109/aibthings66987.2025.11296175
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_aibthings66987_2025_11296175.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/aibthings66987.2025.11296175
- **内容** Large Language Models (LLMs) have transformed natural language processing, but their significant computational demands and environmental costs raise concerns.
- **tags** #benchmark #cost #mmlu #multi-agent #small-model #tools

### S641. JFra-Team at PROFE 2025: A Multi-Agent Zero-Shot System for Spanish Language Proficiency Question Answering

- **ID** `R02135` · **年份** 2025 · **发表于** IberLEF@SEPLN
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S642. Behavioural Study of an Intelligent Agent Guided by Local LLM Models in a Doctor-Patient Scenario

- **ID** `R02205` · **年份** 2025 · **发表于** SEPLN-PD
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S643. A19 Developing reliable artificially intelligent (AI) agents for autonomous medical operations

- **ID** `R02283` · **年份** 2025 · **发表于** BMJ Military Health · **DOI** 10.1136/bmjmilitary-2025-nato.19
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1136_bmjmilitary_2025_nato_19.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1136/bmjmilitary-2025-nato.19
- **内容** During exploration missions, astronauts will be away from Earth for extended periods of time. As the distance from Earth increases, real-time communication with flight surgeons and expert medical consultants becomes possible.
- **tags** #adaptive #benchmark #cost #diagnosis #rag #role-play #safety #small-model #tools #verify

### S644. Artificial intelligence‑driven virtual tumor board enhances precision care in myelodysplastic syndromes (MDS)

- **ID** `R02332` · **年份** 2025 · **发表于** Blood · **DOI** 10.1182/blood-2025-7363
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1182_blood_2025_7363.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1182/blood-2025-7363
- **内容** Background and Aims Myelodysplastic syndromes (MDS) present significant diagnostic and therapeutic challenges, often requiring input from multidisciplinary teams and subspecialty-trained leukemia and pathology experts.
- **tags** #benchmark #cost #diagnosis #difficulty #role-play #safety

### S645. Evaluation of Multi-Agent LLMs in Multidisciplinary Team Decision-Making for Challenging Cancer Cases

- **ID** `R02746` · **年份** 2025 · **发表于** Machine Learning in Health Care
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #multi-agent #role-play

### S646. Sa1487: USING A MULTI-AGENT LARGE LANGUAGE MODEL FOR CLINICAL DECISION SUPPORT IN DRUG-INDUCED LIVER INJURY

- **ID** `R02804` · **年份** 2025 · **发表于** Gastroenterology · **DOI** 10.1016/s0016-5085(25)04707-9
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_s0016_5085(25)04707_9.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/s0016-5085(25)04707-9
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S647. PrismPrompt: Layering Prompt-Enhanced Cloud-Edge Collaborative Language Model Toward Healthcare

- **ID** `R02825` · **年份** 2025 · **发表于** IEEE Network · **DOI** 10.1109/mnet.2025.3532857
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_mnet_2025_3532857.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/mnet.2025.3532857
- **内容** The rapid evolution of large language models (LLMs) has opened new avenues for enhancing healthcare delivery, particularly through cloud-edge collaborative frameworks.
- **tags** #rag

### S648. A Comparative Analysis of Generative AI Implementation Frameworks in Clinical Decision Support Systems

- **ID** `R02841` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Innovate for Humanitarian: Tech Solutions for Global Challenge (ICIH) · **DOI** 10.1109/icih67754.2025.11608454
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icih67754_2025_11608454.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icih67754.2025.11608454
- **内容** The integration of generative artificial intelligence (AI) in clinical decision support systems (CDSS) represents a paradigm shift in healthcare technology, offering unprecedented capabilities for diagnostic assistance and treatment recommendations.
- **tags** #benchmark #diagnosis #ensemble #rag #safety #verify

### S649. MedQuery: A Comprehensive AI-Powered Healthcare Platform with Multi-Model Medical Consultation and Integrated Patient Management

- **ID** `R02891` · **年份** 2025 · **发表于** 2025 5th International Conference on Evolutionary Computing and Mobile Sustainable Networks (ICECMSN) · **DOI** 10.1109/icecmsn68058.2025.11382615
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icecmsn68058_2025_11382615.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icecmsn68058.2025.11382615
- **内容** The paper discusses MedQuery, a health AI assistant which employs five open AI models MCP-managed orchestration. It has real-time text, audio, video processing capabilities and operates in a distributed micro-service configuration.
- **tags** #benchmark #diagnosis

### S650. CLONE: Synthetic Guideline-based Clinical Reasoning with Large Language Models for Early Diagnosis of Mild Cognitive Impairment

- **ID** `R02919` · **年份** 2025 · **发表于** Proceedings of the Extended Abstracts of the CHI Conference on Human Factors in Computing Systems · **DOI** 10.1145/3706599.3720111
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3706599_3720111.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3706599.3720111
- **内容** Early diagnosis of mild cognitive impairment (MCI) is essential to prevent its progression to Alzheimer’s disease.
- **tags** #benchmark #cost #diagnosis #rag #role-play

### S651. MAKI-R: A Multi-pathway Agent-Knowledge Integration Framework for Reasoning in Chinese Medical Question Answering

- **ID** `R02955` · **年份** 2025 · **发表于** 2025 18th International Conference on Advanced Computer Theory and Engineering (ICACTE) · **DOI** 10.1109/icacte66284.2025.11411964
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icacte66284_2025_11411964.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icacte66284.2025.11411964
- **内容** Facing the challenges of semantic complexity, long inference chain and knowledge heterogeneity in Chinese medical Q&A scenarios, this paper proposes a structured inference framework, MAKI-R, which integrates multi-pathway knowledge retrieval and multi-agent collaborative control, integrates two types of heterogeneous information sources, namely, structured medical knowledge graph and knowledge base, and realizes the whole process modeling of task decomposition, information recall and answer generation by means of modularized intelligences.
- **tags** #cost #difficulty #multi-agent #rag

### S652. Prompting Matters: Snippet-Aware Strategies for Biomedical QA with LLMs in BioASQ 13b

- **ID** `R02987` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S653. TADEL: Task-Aware Dynamic Ensemble of Lightweight LLMs for Improved Inference Accuracy in Edge AI

- **ID** `R03065` · **年份** 2025 · **发表于** 2025 IEEE Annual Congress on Artificial Intelligence of Things (AIoT) · **DOI** 10.1109/aiot66900.2025.00022
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_aiot66900_2025_00022.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/aiot66900.2025.00022
- **内容** The proliferation of large language models (LLMs) has significantly advanced the capabilities of automated reasoning and language understanding across a wide range of domains.
- **tags** #adaptive #benchmark #cost #ensemble #mmlu

### S654. From Self-Check to Consensus: Bayesian Strategic Decoding in Large Language Models

- **ID** `R03073` · **年份** 2025 · **发表于** Neural Information Processing Systems · **DOI** 10.52202/085713-1704
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_52202_085713_1704.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.52202/085713-1704
- **内容** Large Language Models exhibit logical inconsistency across multi-turn inference processes, undermining correctness in complex inferential tasks. Challenges arise from ensuring that outputs align with both factual correctness and human intent.
- **tags** #adaptive #debate #mmlu #multi-agent #small-model #verify

### S655. Artificial intelligence system for delivering interactive and verifiable guideline-based clinical decision support in hematology

- **ID** `R03108` · **年份** 2025 · **发表于** Blood · **DOI** 10.1182/blood-2025-2578
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1182_blood_2025_2578.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1182/blood-2025-2578
- **内容** Background: Artificial Intelligence (AI) has shown great potential in enhancing clinical practice. Many medical societies, including the American Society of Clinical Oncology, have developed AI-powered platforms to answer guideline-based questions.
- **tags** #benchmark #diagnosis #difficulty #multi-agent #safety #verify

### S656. A Hierarchical Multi-Agent Framework for Improved Clinical Diagnosis

- **ID** `R03174` · **年份** 2025 · **发表于** 2025 11th International Conference on Computer and Communications (ICCC) · **DOI** 10.1109/iccc68654.2025.11437615
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iccc68654_2025_11437615.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iccc68654.2025.11437615
- **内容** This paper presents a hierarchical outpatient-triage multi-agent framework that improves interactive clinical diagnosis by combining structured routing with a lightweight Reflection agent.
- **tags** #adaptive #benchmark #cost #diagnosis #difficulty #multi-agent #rag #verify

### S657. Medical Chat: A Multi-LLM Chatbot for Streamlining Patient Referrals

- **ID** `R03176` · **年份** 2025 · **发表于** 2025 IEEE/WIC International Conference on Web Intelligence and Intelligent Agent Technology (WI-IAT) · **DOI** 10.1109/wi-iat67162.2025.00093
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_wi_iat67162_2025_00093.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/wi-iat67162.2025.00093
- **内容** Cross-institutional patient referrals frequently rely on unstructured reports and voice notes that slow clinical decision-making.
- **tags** #benchmark #multi-agent #rag #tools

### S658. LAMA-AD: Label-Aware Multi-Agent Alzheimer's Disease Diagnosis with Counterfactual Reasoning

- **ID** `R03200` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm66473.2025.11356944
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_bibm66473_2025_11356944.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/bibm66473.2025.11356944
- **内容** The early and accurate diagnosis of Alzheimer's Disease (AD) is essential for effective intervention, yet remains challenging due to the complexity of clinical data.
- **tags** #diagnosis #difficulty #multi-agent #verify

### S659. Accurate Insights, Trustworthy Interactions: Designing a Collaborative AI-Human Multi-Agent System with Knowledge Graph for Diagnosis Prediction

- **ID** `R03206` · **年份** 2025 · **发表于** Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems · **DOI** 10.1145/3706598.3713526
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3706598_3713526.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3706598.3713526
- **内容** Healthcare question-answering (QA) systems can assist physicians in making medical decisions.
- **tags** #diagnosis #multi-agent #rag #tools

### S660. 396: ONE AGENT IS GOOD, IS FIVE BETTER? MULTI-AGENT VERSUS SINGLE AGENT COMPARISON FOR MEDICAL REASONING

- **ID** `R03224` · **年份** 2025 · **发表于** Critical Care Medicine · **DOI** 10.1097/01.ccm.0001100248.33441.cf
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1097_01_ccm_0001100248_33441_cf.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1097/01.ccm.0001100248.33441.cf
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S661. Biomedical Evidence Retrieval with Agentic RAG and Dual Text Encoders

- **ID** `R03321` · **年份** 2025 · **发表于** NORA@NeurIPS
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S662. Towards Doctor-Like Reasoning: Medical RAG Fusing Knowledge with Patient Analogy through Textual Gradients

- **ID** `R03328` · **年份** 2025 · **发表于** Neural Information Processing Systems · **DOI** 10.52202/085713-5027
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_52202_085713_5027.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.52202/085713-5027
- **内容** Existing medical RAG systems mainly leverage knowledge from medical knowledge bases, neglecting the crucial role of experiential knowledge derived from similar patient cases – a key component of human clinical reasoning.
- **tags** #multi-agent #rag #verify

### S663. KaiMed: A Hybrid Multi-Agent AI Platform for Clinical Reasoning and Cross-Specialty Discovery

- **ID** `R03352` · **年份** 2025 · **发表于** HC@AIxIA+HYDRA · **DOI** 10.1007/978-3-032-16708-8_5
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_3_032_16708_8_5.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-3-032-16708-8_5
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S664. AQAMS and AQAMS2: Multi Agent Systems for Biomedical Question Answering

- **ID** `R03463` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S665. An Intelligent Virtual Assistant for Symptom Assessment and Healthcare FAQ Resolution

- **ID** `R03489` · **年份** 2025 · **发表于** 2025 7th Novel Intelligent and Leading Emerging Sciences Conference (NILES) · **DOI** 10.1109/niles68063.2025.11231786
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_niles68063_2025_11231786.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/niles68063.2025.11231786
- **内容** Medical chatbots often face challenges related to answering clinical questions contextualized appropriately, since the medical language is often complex and variable.
- **tags** #benchmark #multi-agent #rag

### S666. A Tree-based RAG-Agent Recommendation System: A Case Study in Medical Test Data

- **ID** `R03515` · **年份** 2025 · **发表于** International Conference on Computing and Artificial Intelligence · **DOI** 10.1109/iccai66501.2025.00106
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iccai66501_2025_00106.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iccai66501.2025.00106
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S667. A Collaborative Agentic AI Framework for Complex Disease Diagnosis

- **ID** `R03594` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Agentic AI (ICA) · **DOI** 10.1109/ica67499.2025.00058
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_ica67499_2025_00058.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/ica67499.2025.00058
- **内容** Diagnosing complex and rare diseases demands extensive medical expertise and comprehensive diagnostic processes. This remains a significant challenge in clinical practice, especially in primary care settings where physicians may lack specialized experience.
- **tags** #diagnosis #verify

### S668. From Confidence to Care: Rule-Based Escalation for Trustworthy Clinical AI

- **ID** `R03722` · **年份** 2025 · **发表于** 2025 IEEE International Conference on Collaborative Advances in Software and COmputiNg (CASCON) · **DOI** 10.1109/cascon66301.2025.00097
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_cascon66301_2025_00097.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/cascon66301.2025.00097
- **内容** Confidence-to-Care is a logic-grounded framework that converts confidence signals from medical LLMs into auditable care actions.
- **tags** #benchmark #cost #safety

### S669. MedAgentSim: Self-evolving Multi-agent Simulations for Realistic Clinical Interactions

- **ID** `R03856` · **年份** 2025 · **发表于** Lecture Notes in Computer Science Medical Image Computing and Computer Assisted Intervention – MICCAI 2025 · **DOI** 10.1007/978-3-032-05114-1_35
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_3_032_05114_1_35.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-3-032-05114-1_35
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S670. Word-Sequence Entropy: Towards uncertainty estimation in free-form medical question answering applications and beyond

- **ID** `R03877` · **年份** 2025 · **发表于** Engineering Applications of Artificial Intelligence · **DOI** 10.1016/j.engappai.2024.109553
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_engappai_2024_109553.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.engappai.2024.109553
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S671. Real-Time Adapting Routing (Rar): Improving Efficiency Through Continuous Learning in Software Powered by Layered Foundation Models

- **ID** `R03953` · **年份** 2025 · **发表于** 2025 IEEE/ACM 47th International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP) · **DOI** 10.1109/icse-seip66354.2025.00014
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_icse_seip66354_2025_00014.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/icse-seip66354.2025.00014
- **内容** To balance the quality and inference cost of a Foundation Model (FM, such as large language models) powered software, people often opt to train a routing model that routes requests to FMs with different sizes and capabilities.
- **tags** #adaptive #benchmark #cost #mmlu

### S672. Harmony

- **ID** `R03998` · **年份** 2025 · **发表于** Lecture Notes in Computer Science AI for Clinical Applications · **DOI** 10.1007/978-3-032-06004-4_10
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_3_032_06004_4_10.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-3-032-06004-4_10
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S673. My Nutrition：全科医学知识增强的医疗级轻量化营养大模型

- **ID** `R04367` · **年份** 2025 · **发表于** Abstracts of the 17th China Nutrition Science Congress
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S674. Inference Enhancement for Large Language Models via Small Expert Models

- **ID** `R04404` · **年份** 2025 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S675. Construction and Validation of a Large Language Model-Based Intelligent Pre-Consultation System for Traditional Chinese Medicine

- **ID** `R04446` · **年份** 2025 · **发表于** Journal of Traditional Chinese Medicine
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S676. Collaborative Reasoning of Graph-Based Knowledge Graph and Large Language Model in Medical Question Answering

- **ID** `R04455` · **年份** 2025 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S677. Research on Retrieval-generation Methods for Knowledge Graph Fusion with Large Language Models in Psychological Counseling

- **ID** `R04471` · **年份** 2025 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S678. 浪潮云帆数字病人智能体软件项目

- **ID** `R04504` · **年份** 2025 · **发表于** 浪潮企业云科技(山东)有限公司;
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S679. Research on an Intelligent Pre-consultation Method for Personalized Medical Recommendations Tailored to Patients

- **ID** `R04511` · **年份** 2025 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #role-play

### S680. Research and Application of Intelligent Triage System Based on Retrieval-Augmented Large Language Models

- **ID** `R04513` · **年份** 2025 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S681. Research on Categorical Recognition and Optimization of Hallucination Phenomenon in Large Language Models

- **ID** `R04519` · **年份** 2025 · **发表于** Journal of Frontiers of Computer Science and Technology
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #safety

### S682. How does artificial intelligence master urological board examinations? A comparative analysis of different Large Language Models' accuracy and reliability in the 2022 In-Service Assessment of the European Board of Urology

- **ID** `R01071` · **年份** 2024 · **发表于** World journal of urology · **DOI** 10.1007/s00345-023-04749-6 · **PMID** 38197996
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s00345_023_04749_6.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s00345-023-04749-6
- **内容** Purpose This study is a comparative analysis of three Large Language Models (LLMs) evaluating their rate of correct answers (RoCA) and the reliability of generated answers on a set of urological knowledge-based questions spanning different levels of complexity.
- **tags** #benchmark #difficulty #role-play #verify

### S683. The AI Agent in the Room: Informing Objective Decision Making at the Transplant Selection Committee

- **ID** `R01273` · **年份** 2024 · **发表于** medRxiv · **DOI** 10.1101/2024.12.06.24318575
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1101_2024_12_06_24318575.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1101/2024.12.06.24318575
- **内容** Importance Transplantation is one of the few areas in medicine where the definitive treatment is rationed. Subjective decision-making pose challenges towards the transplant selection process.
- **tags** #multi-agent #preprint #rag #role-play

### S684. Collaborating LLMs and PLMs for Medical Tasks

- **ID** `R01417` · **年份** 2024 · **发表于** 2024 IEEE International Conference on Knowledge Graph (ICKG) · **DOI** 10.1109/ickg63256.2024.00060
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_ickg63256_2024_00060.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/ickg63256.2024.00060
- **内容** The intelligentization of the medical field not only enhances service quality and efficiency but also reduces costs and meets the growing demand for healthcare.
- **tags** #cost #rag

### S685. ITEC at BEA 2024 Shared Task: Predicting Difficulty and Response Time of Medical Exam Questions with Statistical, Machine Learning, and Language Models

- **ID** `R01637` · **年份** 2024 · **发表于** Workshop on Innovative Use of NLP for Building Educational Applications
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #difficulty

### S686. Beyond the Stethoscope: Operationalizing Interactive Clinical Reasoning in Large Language Models via Proactive Information Seeking

- **ID** `R01639` · **年份** 2024 · **发表于** IEEE International Conference on Healthcare Informatics · **DOI** 10.1109/ichi61247.2024.00090
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_ichi61247_2024_00090.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/ichi61247.2024.00090
- **内容** Assistant agents powered by large language models (LLMs) are adept at answering questions, but they often struggle with asking questions to gather relevant information when required.
- **tags** #adaptive #benchmark #medqa #rag #small-model #verify

### S687. Autonomous Pharmaceutical Care with Large Language Models

- **ID** `R02279` · **年份** 2024 · **发表于** 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) · **DOI** 10.1109/bibm62325.2024.10822302
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_bibm62325_2024_10822302.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/bibm62325.2024.10822302
- **内容** In modern healthcare systems, physicians often diagnose and prescribe within their specific fields of expertise.
- **tags** #benchmark #diagnosis #multi-agent #rag #role-play #safety #tools #verify

### S688. A Medical Consultation System Based on Federated Learning Framework

- **ID** `R03761` · **年份** 2024 · **发表于** 2024 International Conference on Ubiquitous Computing and Communications (IUCC) · **DOI** 10.1109/iucc65928.2024.00027
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_iucc65928_2024_00027.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/iucc65928.2024.00027
- **内容** There exists a widely concerned social phenomenon in recent Chinese society. Chinese doctors and patients have formed a medical conflict relationship.
- **tags** #benchmark #diagnosis #rag

### S689. MEDIQ: question-asking LLMs and a benchmark for reliable interactive clinical reasoning

- **ID** `R03974` · **年份** 2024 · **发表于** NR · **DOI** 10.5555/3737916.3738824
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_5555_3737916_3738824.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.5555/3737916.3738824
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #preprint

### S690. Research on Medical Question Answering System Based on Entity Relationship Extraction and Knowledge Graph

- **ID** `R04548` · **年份** 2024 · **发表于** Chinese Master's Theses Full-text Database
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S691. Exploring Approaches to Answer Biomedical Questions: From Pre-processing to GPT-4

- **ID** `R01530` · **年份** 2023 · **发表于** Conference and Labs of the Evaluation Forum
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S692. Transformers, codes and labels: large language modelling for natural language processing in clinical radiology

- **ID** `R02892` · **年份** 2023 · **发表于** European Radiology · **DOI** 10.1007/s00330-023-09566-4 · **PMID** 37014411
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s00330_023_09566_4.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s00330-023-09566-4
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S693. SocraHealth: Enhancing Medical Diagnosis and Correcting Historical Records

- **ID** `R03187` · **年份** 2023 · **发表于** 2023 International Conference on Computational Science and Computational Intelligence (CSCI) · **DOI** 10.1109/csci62032.2023.00229
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_csci62032_2023_00229.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/csci62032.2023.00229
- **内容** This study introduces SocraHealth, an innovative method using Large Language Models (LLMs) for medical diagnostics.
- **tags** #debate #diagnosis #safety #verify

### S694. Universal-Adopter LoRA: A Portable Skill Layer for Multi-Agent Systems with Heterogeneous Models

- **ID** `R01370` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #preprint

### S695. Verbal RL For Multi-Agent Systems

- **ID** `R01374` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #preprint

### S696. Merging ‘Personas’ in Multi-Agent Systems of Language Models

- **ID** `R01742` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #preprint #role-play

### S697. Triplet-Structured Knowledge Integration for Interactive Medical Question Answering

- **ID** `R01795` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S698. Die Onkologie

- **ID** `R01823` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S699. International Journal of Pharmaceutics and Drug Analysis

- **ID** `R02050` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S700. Large Language Models in Medicine: Opportunities, Limitations, and Future Directions

- **ID** `R02146` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S701. Endoscopy International Open Enhancing Diagnostics: ChatGPT-4‘s Performance in Ulcerative Colitis Endoscopic Assessment

- **ID** `R02225` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #diagnosis #preprint

### S702. Designing conversational agents for facilitating patient-physician communication and clinical consultation

- **ID** `R02260` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S703. MediGANdist: Improving Smaller Model’s Medical Reasoning via GAN-inspired Distillation

- **ID** `R02304` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S704. Second Thoughts: Revisable Trailing Context in LLM-Grounded Clinical Speech

- **ID** `R02362` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S705. HE U SER -C ENTERED I TERATIVE D ESIGN OF AN LLM-P OWERED E DUCATIONAL S CENARIO S IMULATOR FOR C LINICAL R EASONING

- **ID** `R02562` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S706. Enhancing Clinical Decision-Making in Oncology with LLM Agents

- **ID** `R02572` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S707. UltimateMedLLM-Llama3-8B: Fine-tuning Llama 3 for Medical Question-Answering

- **ID** `R02710` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint #small-model

### S708. AI Health Database: Structuring Medical Notes and Imitation Learning for Clinical Decision Support

- **ID** `R02748` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S709. B ENCH : Benchmarking Uncertainty in Large Language Models with Multiple Choice Questions

- **ID** `R02751` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #preprint

### S710. Medical Question-Generation for Pre-Consultation with LLM In-Context Learning

- **ID** `R02800` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S711. Evaluation of Artificial Intelligence (ChatGPT-5.2) in the Classification and Indication for Fixation of Posterior Malleolar Fractures: A Multicenter External Validation Study

- **ID** `R02805` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #preprint

### S712. MedSQLX: Translation of Medical Queries into UDF-Centric SQL

- **ID** `R02928` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S713. Minds versus Machines: Rethinking Entailment Verification with Language Models

- **ID** `R02931` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint #verify

### S714. Yesil o1 Pro: Evidence-Based AI Model for Health and Benchmarking in Clinical Decision Support

- **ID** `R02949` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #benchmark #preprint

### S715. R ETHINKING S ELECTION B IAS IN LLM S : Q UANTIFICATION AND M ITIGATION USING E FFICIENT M AJORITY V OTING

- **ID** `R02997` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S716. TỰ ĐỘNG TẠO CÂU HỎI TRẮC NGHIỆM SỬ DỤNG CÁC MÔ HÌNH NGÔN NGỮ LỚN

- **ID** `R03020` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S717. Physics in Medicine & Biology

- **ID** `R03106` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S718. Hegelian Self-Reflection for Improved Mathematical and Symbolic Reasoning, and Scientific Discovery in Large Language Models

- **ID** `R03159` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S719. Performance of a Novel Medical Artificial Intelligence Large Model (MedGo) on Supporting Decision-Making for Emergency Patients with Suspected Sepsis

- **ID** `R03175` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S720. MRCD: Multi-disciplinary RAG-Enhanced Collaborative Debate for Medical Question Answering

- **ID** `R03264` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #debate #preprint #rag

### S721. RIT Digital Institutional Repository RIT Digital Institutional Repository

- **ID** `R03368` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S722. of pure for the

- **ID** `R03427` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

### S723. A Systemic View

- **ID** `R03458` · **年份**  · **发表于** NR
- **文件** 尚未获取 · 下载后存为 `（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** （无可用链接，需按题名检索）
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #preprint

---

## Part 4 · 有开放途径但下载失败 · 可重试

> 链接存在但抓取未成功（403、超时、返回非 PDF 等）。失败原因逐条记在 `screening/S3/retrieval_log.csv`。多数可用外部浏览器手动打开链接下载。

| # | ID | 发表于 | tags | 标题 |
|---|---|---|---|---|
| 724 | `R00415` | Health Information Science and Sys | #adaptive #benchmark #diagnosis #medqa #mmlu #rag #role-play #tools #verify | Enhancing LLM-based medical decision-making by test-time knowl |
| 725 | `R01448` | Europace | #benchmark #difficulty #safety | Safety-concordant performance of large language models on card |
| 726 | `R01861` | Proceedings of the 2026 6th Intern | #adaptive #benchmark #cost #rag #verify | ICER: A Universal Clinical Dual-Loop Agent for Adaptive Eviden |
| 727 | `R02153` | Journal of King Saud University: C | #benchmark #ensemble #medmcqa #rag #small-model #verify | Structured elimination with self-consistency and verification  |
| 728 | `R02638` | Conference and Labs of the Evaluat | #benchmark #ensemble #rag | Harnessing Collective Intelligence of LLMs for Robust Biomedic |
| 729 | `R02847` | arXiv.org | #adaptive #preprint #rag #safety | KidneyTalk-open: No-code Deployment of a Private Large Languag |
| 730 | `R03051` | IEEE Access | #medqa #multi-agent #pubmedqa #safety | Enhancing LLM Reasoning Capabilities Through Brokered Multi-Ex |
| 731 | `R00158` | NPJ digital medicine | #benchmark #multi-agent #rag #safety #verify | Generating guideline-concordant and safe recommendations for d |
| 732 | `R00292` | Japanese Journal of Radiology | #benchmark #diagnosis #safety | Assessing and mitigating demographic bias in large language mo |
| 733 | `R01235` | bioRxiv | #benchmark #multi-agent #preprint #rag #safety | A Multi-Agent RAG Framework for Biomedical Literature Analysis |
| 734 | `R01237` | medRxiv | #adaptive #cost #diagnosis #multi-agent #preprint #safety | Novel Entropy-Based Framework for Quantifying Dynamic Epistemi |
| 735 | `R01569` | The Journal of the Korea Contents  | #rag | Development and Effectiveness Analysis of RAG-based LLM Agent  |
| 736 | `R01581` | Inf. | #benchmark #cost #rag #small-model #verify | Co-MedGraphRAG: A Collaborative Large-Small Model Medical Ques |
| 737 | `R01584` | Annals of Medicine and Surgery |  | Agentic AI in oncology: autonomous workflows for clinical deci |
| 738 | `R01806` | BMC Medical Education | #multi-agent | A 9 + 1 multi-agent collaborative teaching model for clinical  |
| 739 | `R01897` | Proceedings of the 2026 Australasi | #adaptive #cost #multi-agent #rag | ALIAS: An Open-Ended Adaptively Learnable Intelligent AI Syste |
| 740 | `R02056` | International Journal of Computer  | #debate #diagnosis #ensemble #medqa #multi-agent #rag #role-play #safety #tools #verify | Towards Trustworthy AI-Assisted Healthcare: Review on Studies  |
| 741 | `R02110` | The AI Magazine | #safety #verify | Privacy‐preserving multi‐agent systems for human‐centred inclu |
| 742 | `R02435` | De Computis | #benchmark #ensemble #mmlu #multi-agent #verify | Cognitive Grounding for Perspective Integration in Multi-LLM S |
| 743 | `R02475` | Proceedings of the 2nd Internation | #benchmark #debate #ensemble #multi-agent #small-model #verify | Research on Lightweight Large Model Fine-tuning and Anti-Confo |
| 744 | `R02526` | Symmetry | #debate #medqa #multi-agent #rag #safety | ContextGuard-RAG: Contextual Integrity-Aware Retrieval-Augment |
| 745 | `R02592` | Proceedings of the 41st ACM/SIGAPP | #benchmark #multi-agent #rag #safety #verify | VERITAS: A Multi-Agent Verification-Based Framework for Reliab |
| 746 | `R02610` | Algorithms | #cost #difficulty #medqa #pubmedqa #safety | Agentic Hallucination Risk Scoring for Medical LLMs via Uncert |
| 747 | `R02833` | European Heart Journal - Digital H | #benchmark #cost #multi-agent #safety | Human and AI collaboration failures and model performance gaps |
| 748 | `R03375` | Proceedings of the Genetic and Evo | #cost #difficulty #mmlu #multi-agent #verify | A Genetic Programming Multi-Agent Topology Optimization Method |
| 749 | `R03789` | Proceedings of the 41st ACM/SIGAPP | #benchmark #safety #verify | More Bias, Less Bias: BiasPrompting for Enhanced Multiple-Choi |
| 750 | `R03887` | Procedia Computer Science |  | A Cloud Native Data and Intelligence Framework for Medical Rea |
| 751 | `R04677` | Italian National Conference on Sen | #adaptive #benchmark #multi-agent #small-model | GS-Chaff: Multi-Agent Prompt-Level Semantic Chaffing for Priva |
| 752 | `R00566` | ArXiv | #benchmark #multi-agent #preprint #role-play #safety | First, do NOHARM: towards clinically safe large language model |
| 753 | `R01652` | Electronics | #benchmark #cost #ensemble #rag | Explainable Bilingual Medical-Question-Answering Model Using E |
| 754 | `R01847` | arXiv.org | #adaptive #benchmark #ensemble #mmlu #multi-agent #preprint #verify | Self-reflecting Large Language Models: A Hegelian Dialectical  |
| 755 | `R02504` | Proceedings of the 2025 9th Intern | #benchmark #cost #mmlu #multi-agent #rag #safety | BlkMaC: A Blockchain-based Multi-Agents System with LLM Commun |
| 756 | `R02812` | Digital Health | #benchmark #diagnosis #verify | Reference decisions enhance LLM performance, amplified by sour |
| 757 | `R02872` | Journal of Clinical Rheumatology a | #benchmark #diagnosis #rag | Right Diagnoses with the Wrong Justification: Limitations of C |
| 758 | `R03140` | Future Internet | #benchmark #cost #rag | LLMs in Staging: An Orchestrated LLM Workflow for Structured A |
| 759 | `R03295` | Intelligent Medicine |  | MEDSEARCH: A conversational agent for real-time, evidence-base |
| 760 | `R03429` | International Conference on Agents | #adaptive #benchmark #mmlu #multi-agent #rag | AgentFlow: A Context Aware Multi-Agent Framework for Dynamic A |
| 761 | `R03436` | Softw. Impacts | #usmle | UsmleGPT: An AI application for developing MCQs via multi-agen |
| 762 | `R03677` | IEEE Access | #adaptive #benchmark #cost | PRISM-Med: Parameter-Efficient Robust Interdomain Specialty Mo |
| 763 | `R03794` | Proceedings of the ACM/IEEE Intern | #benchmark #rag | Extracting Causal Relational Rules for Medical Question-Answer |
| 764 | `R03808` | Computers in Biology and Medicine | #benchmark #medmcqa | A comparative evaluation of chain-of-thought-based prompt engi |
| 765 | `R04800` | arXiv.org | #adaptive #debate #preprint #rag #safety #verify | Enhancing Retrieval Augmentation via Adversarial Collaboration |
| 766 | `R04810` | JMIR Medical Informatics | #benchmark #ensemble #rag #verify | A Weighted Voting Approach for Traditional Chinese Medicine Fo |
| 767 | `R01397` | Neuro-Oncology | #benchmark #multi-agent #role-play #tools | P10.06.A AGENT-BASED MODELING FOR PATIENT-CENTERED CLINICAL DE |
| 768 | `R01598` | IEEE journal of biomedical and hea | #benchmark #diagnosis #rag #tools | RDguru: A Conversational Intelligent Agent for Rare Diseases |
| 769 | `R03376` | Journal of Population Therapeutics |  | APPLICATION OF AGENTIC AI AND CLINICAL REASONING MODELS IN CLI |
| 770 | `R03878` | Lecture Notes in Computer Science  |  | A Medical Consultation System for Geriatric Disease Based on M |
| 771 | `R02549` | Indian Journal of Thoracic and Car |  | The role of ChatGPT in cardiothoracic surgery |

### S724. Enhancing LLM-based medical decision-making by test-time knowledge acquisition ★

- **ID** `R00415` · **年份** 2026 · **发表于** Health Information Science and Systems · **DOI** 10.1007/s13755-026-00449-8 · **PMID** 41953846
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s13755_026_00449_8.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s13755-026-00449-8
- **内容** Purpose Medical decision-making (MDM) is a complex clinical reasoning process that requires the systematic integration of multidisciplinary knowledge and evidence.
- **tags** #adaptive #benchmark #diagnosis #medqa #mmlu #rag #role-play #tools #verify

### S725. Safety-concordant performance of large language models on cardiology vignettes ★

- **ID** `R01448` · **年份** 2026 · **发表于** Europace · **DOI** 10.1093/europace/euag105.1229
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1093_europace_euag105_1229.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1093/europace/euag105.1229
- **内容** Abstract Background As LLMs move from demos to decision support, cardiology needs evaluation beyond item-level accuracy: specifically (i) avoidance of guideline-discordant or potentially harmful actions, (ii) stability of recommendations across repeated runs, and (iii) fidelity of rationales to contemporary guidance.
- **tags** #benchmark #difficulty #safety

### S726. ICER: A Universal Clinical Dual-Loop Agent for Adaptive Evidence Refinement in Long-Context EHRs ★

- **ID** `R01861` · **年份** 2026 · **发表于** Proceedings of the 2026 6th International Conference on Bioinformatics and Intelligent Computing · **DOI** 10.1145/3809986.3810046
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3809986_3810046.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3809986.3810046
- **内容** Deploying Large Language Models for longitudinal Electronic Health Records (EHRs) faces a fundamental dilemma: processing full-context records ensures completeness but suffers from the "Lost- in-the-Middle" phenomenon and high redundancy, while standard retrieval often fragments critical narratives.
- **tags** #adaptive #benchmark #cost #rag #verify

### S727. Structured elimination with self-consistency and verification for robust multiple-choice reasoning: a large-scale sports training benchmark and cross-domain evaluation ★

- **ID** `R02153` · **年份** 2026 · **发表于** Journal of King Saud University: Computer and Information Sciences · **DOI** 10.1007/s44443-026-00643-4
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s44443_026_00643_4.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s44443-026-00643-4
- **内容** Large language models (LLMs) excel at many QA tasks but still struggle with multiple-choice question answering (MCQA), especially under strong distractors.
- **tags** #benchmark #ensemble #medmcqa #rag #small-model #verify

### S728. Harnessing Collective Intelligence of LLMs for Robust Biomedical QA: A Multi-Model Approach ★

- **ID** `R02638` · **年份** 2025 · **发表于** Conference and Labs of the Evaluation Forum · **arXiv** 2508.01480
- **文件** 尚未获取 · 下载后存为 `documents/arXiv_2508.01480.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://arxiv.org/abs/2508.01480
- **内容** Biomedical text mining and question-answering are essential yet highly demanding tasks, particularly in the face of the exponential growth of biomedical literature.
- **tags** #benchmark #ensemble #rag

### S729. KidneyTalk-open: No-code Deployment of a Private Large Language Model with Medical Documentation-Enhanced Knowledge Database for Kidney Disease ★

- **ID** `R02847` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2503.04153
- **文件** 尚未获取 · 下载后存为 `documents/arXiv_2503.04153.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://arxiv.org/abs/2503.04153
- **内容** Privacy-preserving medical decision support for kidney disease requires localized deployment of large language models (LLMs) while maintaining clinical reasoning capabilities.
- **tags** #adaptive #preprint #rag #safety

### S730. Enhancing LLM Reasoning Capabilities Through Brokered Multi-Expert Reflection ★

- **ID** `R03051` · **年份** 2025 · **发表于** IEEE Access · **DOI** 10.1109/access.2025.3561693
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_access_2025_3561693.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/access.2025.3561693
- **内容** Large Language Models (LLMs) have found increasing application in tasks requiring multi-step reasoning, yet challenges such as hallucinations and inconsistencies in the generated responses persist.
- **tags** #medqa #multi-agent #pubmedqa #safety

### S731. Generating guideline-concordant and safe recommendations for diabetic kidney disease management via a hierarchical retrieval-augmented large language model

- **ID** `R00158` · **年份** 2026 · **发表于** NPJ digital medicine · **DOI** 10.1038/s41746-026-03035-0 · **PMID** 42477060
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1038_s41746_026_03035_0.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1038/s41746-026-03035-0
- **内容** Managing diabetic kidney disease (DKD) is inherently complex, requiring clinicians to synthesize patient history, fluctuating biomarkers, and evolving treatment guidelines.
- **tags** #benchmark #multi-agent #rag #safety #verify

### S732. Assessing and mitigating demographic bias in large language models for diagnostic radiology

- **ID** `R00292` · **年份** 2026 · **发表于** Japanese Journal of Radiology · **DOI** 10.1007/s11604-026-02021-6 · **PMID** 42247082
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s11604_026_02021_6.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s11604-026-02021-6
- **内容** Purpose Large language models (LLMs) are increasingly integrated into radiology workflows, but their demographic biases have not been evaluated in diagnostic radiology.
- **tags** #benchmark #diagnosis #safety

### S733. A Multi-Agent RAG Framework for Biomedical Literature Analysis

- **ID** `R01235` · **年份** 2026 · **发表于** bioRxiv · **DOI** 10.64898/2026.05.26.727050
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_64898_2026_05_26_727050.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.64898/2026.05.26.727050
- **内容** Background The biomedical literature is expanding at an unprecedented rate, with over 4,000 new articles indexed on PubMed each day. Clinicians and researchers frequently lack the time to review this volume before making decisions.
- **tags** #benchmark #multi-agent #preprint #rag #safety

### S734. Novel Entropy-Based Framework for Quantifying Dynamic Epistemic Uncertainty in Clinical Medicine

- **ID** `R01237` · **年份** 2026 · **发表于** medRxiv · **DOI** 10.64898/2026.08.27.26361497
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_64898_2026_08_27_26361497.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.64898/2026.08.27.26361497
- **内容** The widespread adoption of clinical large language models (LLMs) introduces significant risks of automation bias, premature closure, and clinician deskilling.
- **tags** #adaptive #cost #diagnosis #multi-agent #preprint #safety

### S735. Development and Effectiveness Analysis of RAG-based LLM Agent for Veterinary Clinical Decision Support : Focusing on Cognitive Load and Job Self-Efficacy

- **ID** `R01569` · **年份** 2026 · **发表于** The Journal of the Korea Contents Association · **DOI** 10.5392/jkca.2026.26.08.012
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_5392_jkca_2026_26_08_012.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.5392/jkca.2026.26.08.012
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #rag

### S736. Co-MedGraphRAG: A Collaborative Large-Small Model Medical Question-Answering Framework Enhanced by Knowledge Graph Reasoning

- **ID** `R01581` · **年份** 2026 · **发表于** Inf. · **DOI** 10.3390/info17030247
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_info17030247.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/info17030247
- **内容** Large language models (LLMs) have demonstrated significant capabilities in natural language processing (NLP), but they often encounter challenges in the medical domain.
- **tags** #benchmark #cost #rag #small-model #verify

### S737. Agentic AI in oncology: autonomous workflows for clinical decision support and evidence synthesis

- **ID** `R01584` · **年份** 2026 · **发表于** Annals of Medicine and Surgery · **DOI** 10.1097/ms9.0000000000005336 · **PMID** 42583529
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1097_ms9_0000000000005336.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1097/ms9.0000000000005336
- **内容** The integration of artificial intelligence (AI) into oncology has recently undergone a significant conceptual shift, moving beyond static predictive modeling toward autonomous, goal-directed execution.
- **tags** 

### S738. A 9 + 1 multi-agent collaborative teaching model for clinical reasoning: integrating large language models into medical education

- **ID** `R01806` · **年份** 2026 · **发表于** BMC Medical Education · **DOI** 10.1186/s12909-026-10169-y
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1186_s12909_026_10169_y.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1186/s12909-026-10169-y
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent

### S739. ALIAS: An Open-Ended Adaptively Learnable Intelligent AI System for Efficient Domain Adaptation

- **ID** `R01897` · **年份** 2026 · **发表于** Proceedings of the 2026 Australasian Computer Science Week · **DOI** 10.1145/3793811.3793815
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3793811_3793815.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3793811.3793815
- **内容** Current large language models (LLMs) once-pretrained remain static and require expensive adaptation strategies for effective downstream task-specific performance.
- **tags** #adaptive #cost #multi-agent #rag

### S740. Towards Trustworthy AI-Assisted Healthcare: Review on Studies Integrating LLMs, Multimodal Analysis, and Collaborative Filtering for Personalized Diagnosis

- **ID** `R02056` · **年份** 2026 · **发表于** International Journal of Computer Science and Engineering · **DOI** 10.14445/23488387/ijcse-v13i1p101
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_14445_23488387_ijcse_v13i1p101.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.14445/23488387/ijcse-v13i1p101
- **内容** The accelerated growth of digital health records, multimodal patient data, and unstructured clinical narratives has overburdened the conventional recommendation systems used in healthcare, and they are incapable of working with complex long-term histories, contextual logic, and multimodal integration.
- **tags** #debate #diagnosis #ensemble #medqa #multi-agent #rag #role-play #safety #tools #verify

### S741. Privacy‐preserving multi‐agent systems for human‐centred inclusive healthcare AI

- **ID** `R02110` · **年份** 2026 · **发表于** The AI Magazine · **DOI** 10.1002/aaai.70087
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1002_aaai_70087.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1002/aaai.70087
- **内容** ABSTRACT Healthcare environments present uniquely demanding constraints for the deployment of artificial intelligence (AI).
- **tags** #safety #verify

### S742. Cognitive Grounding for Perspective Integration in Multi-LLM Systems

- **ID** `R02435` · **年份** 2026 · **发表于** De Computis · **DOI** 10.3390/computers15050277
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_computers15050277.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/computers15050277
- **内容** This paper investigates whether structured collaboration between multiple large language models (LLMs), each assigned a distinct cognitive role grounded in psychological theory, produces benefits beyond simple answer aggregation.
- **tags** #benchmark #ensemble #mmlu #multi-agent #verify

### S743. Research on Lightweight Large Model Fine-tuning and Anti-Conformity Heterogeneous Multi-Agent Fusion of Traditional Chinese Medicine Auxiliary Diagnosis Architecture Based on Consumer-grade Hardware

- **ID** `R02475` · **年份** 2026 · **发表于** Proceedings of the 2nd International Conference on Software Engineering and Computer Applications · **DOI** 10.1145/3829641.3829668
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3829641_3829668.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3829641.3829668
- **内容** Large language models (LLMs) excel in medical benchmarks and question-answering tasks, enhancing their utility in healthcare.
- **tags** #benchmark #debate #diagnosis #ensemble #multi-agent #small-model #verify

### S744. ContextGuard-RAG: Contextual Integrity-Aware Retrieval-Augmented Generation with Multi-Agent Privacy Enforcement for Sensitive Document Question Answering

- **ID** `R02526` · **年份** 2026 · **发表于** Symmetry · **DOI** 10.3390/sym18091572
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_sym18091572.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/sym18091572
- **内容** Large language model (LLM)-powered retrieval-augmented generation (RAG) systems significantly reduce factual errors in question answering, but they present a novel and under-investigated attack surface: factual information in retrieved text can be exposed in ways that do not align with the disclosure norms of the information itself.
- **tags** #debate #medqa #multi-agent #rag #safety

### S745. VERITAS: A Multi-Agent Verification-Based Framework for Reliable Intelligent Tutoring Systems

- **ID** `R02592` · **年份** 2026 · **发表于** Proceedings of the 41st ACM/SIGAPP Symposium on Applied Computing · **DOI** 10.1145/3748522.3779997
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3748522_3779997.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3748522.3779997
- **内容** The global expansion of Distance Learning (DL) has broadened access to education but exposes a structural challenge: the need for immediate, high-quality pedagogical support.
- **tags** #benchmark #multi-agent #rag #safety #verify

### S746. Agentic Hallucination Risk Scoring for Medical LLMs via Uncertainty Quantification and Clinical Knowledge Injection

- **ID** `R02610` · **年份** 2026 · **发表于** Algorithms · **DOI** 10.3390/a19040315
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_a19040315.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/a19040315
- **内容** Large Language Models (LLMs) have witnessed significant adoption across numerous domains since 2020, but their proclivity to hallucinate creates unacceptable dangers in high-risk environments like healthcare, where wrong outputs can directly jeopardize human safety.
- **tags** #cost #difficulty #medqa #pubmedqa #safety

### S747. Human and AI collaboration failures and model performance gaps in cardiac surgery: a blinded two-phase evaluation of five large language models

- **ID** `R02833` · **年份** 2026 · **发表于** European Heart Journal - Digital Health · **DOI** 10.1093/ehjdh/ztaf143.002
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1093_ehjdh_ztaf143_002.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1093/ehjdh/ztaf143.002
- **内容** Abstract Background Large language models (LLMs) have demonstrated strong general medical capabilities, but most existing studies rely on simplified scenarios or multiple-choice formats that emphasize factual recall and constrained response structures, rather than the open-ended, multi-step reasoning needed in real clinical care.
- **tags** #benchmark #cost #multi-agent #safety

### S748. A Genetic Programming Multi-Agent Topology Optimization Method under Stability Constraints

- **ID** `R03375` · **年份** 2026 · **发表于** Proceedings of the Genetic and Evolutionary Computation Conference Companion · **DOI** 10.1145/3795101.3805328
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3795101_3805328.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3795101.3805328
- **内容** The communication topology optimization of multi-agent systems (MAS) is a critical evolutionary search problem with high discreteness and structural complexity, which directly affects the system's information sharing and task collaboration efficiency.
- **tags** #cost #difficulty #mmlu #multi-agent #verify

### S749. More Bias, Less Bias: BiasPrompting for Enhanced Multiple-Choice Question Answering

- **ID** `R03789` · **年份** 2026 · **发表于** Proceedings of the 41st ACM/SIGAPP Symposium on Applied Computing · **DOI** 10.1145/3748522.3779721
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3748522_3779721.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3748522.3779721
- **内容** With the advancement of large language models (LLMs), their performance on multiple-choice question (MCQ) tasks has improved significantly.
- **tags** #benchmark #safety #verify

### S750. A Cloud Native Data and Intelligence Framework for Medical Reasoning and Digital Health Analysis

- **ID** `R03887` · **年份** 2026 · **发表于** Procedia Computer Science · **DOI** 10.1016/j.procs.2026.06.356
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_procs_2026_06_356.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.procs.2026.06.356
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S751. GS-Chaff: Multi-Agent Prompt-Level Semantic Chaffing for Privacy-Preserving LLM Inference

- **ID** `R04677` · **年份** 2026 · **发表于** Italian National Conference on Sensors · **DOI** 10.3390/s26175385 · **PMID** 42740005
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_s26175385.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/s26175385
- **内容** Cloud-based large language model (LLM) services are increasingly used to process natural-language queries that may contain private or sensitive information.
- **tags** #adaptive #benchmark #multi-agent #small-model

### S752. First, do NOHARM: towards clinically safe large language models

- **ID** `R00566` · **年份** 2025 · **发表于** ArXiv · **PMID** 41532042
- **文件** 尚未获取 · 下载后存为 `documents/PMID_41532042.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://pubmed.ncbi.nlm.nih.gov/41532042/
- **内容** Large language models (LLMs) are routinely used by physicians and patients for medical advice, yet their clinical safety profiles remain poorly characterized.
- **tags** #benchmark #multi-agent #preprint #role-play #safety

### S753. Explainable Bilingual Medical-Question-Answering Model Using Ensemble Learning Technique

- **ID** `R01652` · **年份** 2025 · **发表于** Electronics · **DOI** 10.3390/electronics14204128
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_electronics14204128.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/electronics14204128
- **内容** Accessing reliable medical information is a major challenge for healthcare professionals due to limited accessibility to real-time medical data sources.
- **tags** #benchmark #cost #ensemble #rag

### S754. Self-reflecting Large Language Models: A Hegelian Dialectical Approach

- **ID** `R01847` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2501.14917
- **文件** 尚未获取 · 下载后存为 `documents/arXiv_2501.14917.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://arxiv.org/abs/2501.14917
- **内容** In this paper, we introduce a self-reflection framework for Large Language Models (LLMs) grounded in the Hegelian Dialectic, a philosophical method in which an initial proposition is challenged by a generated opposition, and both are reconciled into a unified, more comprehensive idea.
- **tags** #adaptive #benchmark #ensemble #mmlu #multi-agent #preprint #verify

### S755. BlkMaC: A Blockchain-based Multi-Agents System with LLM Communication Framework

- **ID** `R02504` · **年份** 2025 · **发表于** Proceedings of the 2025 9th International Conference on Computer Science and Artificial Intelligence · **DOI** 10.1145/3788149.3788229
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3788149_3788229.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3788149.3788229
- **内容** Large Language Models (LLMs) face limitations like hallucinations, poor long-context processing, and insufficient analytical depth, while existing Multi-Agent Systems (MAS) have issues with external agent compatibility, structural vulnerability, and opaque decision-making.
- **tags** #benchmark #cost #mmlu #multi-agent #rag #safety

### S756. Reference decisions enhance LLM performance, amplified by source disclosure

- **ID** `R02812` · **年份** 2025 · **发表于** Digital Health · **DOI** 10.1177/20552076251342078
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1177_20552076251342078.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1177/20552076251342078
- **内容** Objective The rapid integration of large language models (LLMs) has propelled advancements in automated dialog technologies, improving the public's access to healthcare services.
- **tags** #benchmark #diagnosis #verify

### S757. Right Diagnoses with the Wrong Justification: Limitations of Current Large-Language Models for Screening of Rheumatoid Arthritis

- **ID** `R02872` · **年份** 2025 · **发表于** Journal of Clinical Rheumatology and Immunology · **DOI** 10.1142/s2661341725741031
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1142_s2661341725741031.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1142/s2661341725741031
- **内容** Background: Rheumatoid arthritis (RA) is often diagnosed late due to lack of awareness. Artificial Intelligence (AI)-driven Large Language Models (LLMs), accessible via mobile devices, offer potential screening solution.
- **tags** #benchmark #diagnosis #rag

### S758. LLMs in Staging: An Orchestrated LLM Workflow for Structured Augmentation with Fact Scoring

- **ID** `R03140` · **年份** 2025 · **发表于** Future Internet · **DOI** 10.3390/fi17120535
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_3390_fi17120535.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.3390/fi17120535
- **内容** Retrieval-augmented generation (RAG) enriches prompts with external knowledge, but it often relies on additional infrastructure that may be impractical in resource-constrained or offline settings.
- **tags** #benchmark #cost #rag

### S759. MEDSEARCH: A conversational agent for real-time, evidence-based medical question-answering

- **ID** `R03295` · **年份** 2025 · **发表于** Intelligent Medicine · **DOI** 10.1016/j.ibmed.2025.100274
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_ibmed_2025_100274.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.ibmed.2025.100274
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S760. AgentFlow: A Context Aware Multi-Agent Framework for Dynamic Agent Collaboration

- **ID** `R03429` · **年份** 2025 · **发表于** International Conference on Agents and Artificial Intelligence · **DOI** 10.5220/0013375700003890
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_5220_0013375700003890.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.5220/0013375700003890
- **内容** : Multi-agent systems have long been recognized for their potential in solving complex problems. This paper presents a new framework that focuses on context-awareness and adaptability to tasks dynamically.
- **tags** #adaptive #benchmark #mmlu #multi-agent #rag

### S761. UsmleGPT: An AI application for developing MCQs via multi-agent system

- **ID** `R03436` · **年份** 2025 · **发表于** Softw. Impacts · **DOI** 10.1016/j.simpa.2025.100742
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_simpa_2025_100742.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.simpa.2025.100742
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #usmle

### S762. PRISM-Med: Parameter-Efficient Robust Interdomain Specialty Model for Medical Language Tasks

- **ID** `R03677` · **年份** 2025 · **发表于** IEEE Access · **DOI** 10.1109/access.2024.3525041
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_access_2024_3525041.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/access.2024.3525041
- **内容** Language Models (LMs) have shown remarkable potential in healthcare applications, yet their widespread adoption faces challenges in achieving consistent performance across diverse medical specialties while maintaining parameter efficiency.
- **tags** #adaptive #benchmark #cost

### S763. Extracting Causal Relational Rules for Medical Question-Answering Tasks using Large Language Models

- **ID** `R03794` · **年份** 2025 · **发表于** Proceedings of the ACM/IEEE International Conference on Connected Health: Applications, Systems and Engineering Technologies · **DOI** 10.1145/3721201.3725434
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1145_3721201_3725434.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1145/3721201.3725434
- **内容** Large Language Models (LLMs) have demonstrated remarkable capabilities in understanding, summarizing, and extracting various topics from free-form text.
- **tags** #benchmark #rag

### S764. A comparative evaluation of chain-of-thought-based prompt engineering techniques for medical question answering

- **ID** `R03808` · **年份** 2025 · **发表于** Computers in Biology and Medicine · **DOI** 10.1016/j.compbiomed.2025.110614
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1016_j_compbiomed_2025_110614.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1016/j.compbiomed.2025.110614
- **内容** BACKGROUND AND OBJECTIVE Large language models (LLMs) hold transformative potential for clinical decision-making in the rapidly advancing field of AI in medicine.
- **tags** #benchmark #medmcqa

### S765. Enhancing Retrieval Augmentation via Adversarial Collaboration

- **ID** `R04800` · **年份** 2025 · **发表于** arXiv.org · **arXiv** 2509.14750
- **文件** 尚未获取 · 下载后存为 `documents/arXiv_2509.14750.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://arxiv.org/abs/2509.14750
- **内容** Retrieval-augmented Generation (RAG) is a prevalent approach for domain-specific LLMs, yet it is often plagued by"Retrieval Hallucinations"--a phenomenon where fine-tuned models fail to recognize and act upon poor-quality retrieved documents, thus undermining performance.
- **tags** #adaptive #debate #preprint #rag #safety #verify

### S766. A Weighted Voting Approach for Traditional Chinese Medicine Formula Classification Using Large Language Models: Algorithm Development and Validation Study

- **ID** `R04810` · **年份** 2025 · **发表于** JMIR Medical Informatics · **DOI** 10.2196/69286 · **PMID** 40705933
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_2196_69286.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.2196/69286
- **内容** Abstract Background Several clinical cases and experiments have demonstrated the effectiveness of traditional Chinese medicine (TCM) formulas in treating and preventing diseases.
- **tags** #benchmark #ensemble #rag #verify

### S767. P10.06.A AGENT-BASED MODELING FOR PATIENT-CENTERED CLINICAL DECISION SUPPORT IN NEURO-ONCOLOGY

- **ID** `R01397` · **年份** 2024 · **发表于** Neuro-Oncology · **DOI** 10.1093/neuonc/noae144.182
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1093_neuonc_noae144_182.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1093/neuonc/noae144.182
- **内容** Complex clinical decision-making in neuro-oncology is a multifaceted process involving numerous specialties influenced by various objective factors and patient preferences.
- **tags** #benchmark #multi-agent #role-play #tools

### S768. RDguru: A Conversational Intelligent Agent for Rare Diseases

- **ID** `R01598` · **年份** 2024 · **发表于** IEEE journal of biomedical and health informatics · **DOI** 10.1109/jbhi.2024.3464555 · **PMID** 39298307
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1109_jbhi_2024_3464555.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1109/jbhi.2024.3464555
- **内容** Large language models (LLMs) hold significant promise in clinical practice, yet their real-world adoption is constrained by their propensity to produce erroneous and occasionally harmful outputs, particularly in the intricate domain of rare diseases (RDs).
- **tags** #benchmark #diagnosis #rag #tools

### S769. APPLICATION OF AGENTIC AI AND CLINICAL REASONING MODELS IN CLINICAL WORKFLOW: A SYSTEMATIC IMPLEMENTATION STUDY OF DOCTORASSIST.AI

- **ID** `R03376` · **年份** 2024 · **发表于** Journal of Population Therapeutics and Clinical Pharmacology · **DOI** 10.53555/mvmmjg64
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_53555_mvmmjg64.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.53555/mvmmjg64
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

### S770. A Medical Consultation System for Geriatric Disease Based on Multi-agent Architecture and Knowledge Graph

- **ID** `R03878` · **年份** 2024 · **发表于** Lecture Notes in Computer Science Health Information Science · **DOI** 10.1007/978-981-96-5597-7_28
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_978_981_96_5597_7_28.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/978-981-96-5597-7_28
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** #multi-agent #rag

### S771. The role of ChatGPT in cardiothoracic surgery

- **ID** `R02549` · **年份** 2023 · **发表于** Indian Journal of Thoracic and Cardiovascular Surgery · **DOI** 10.1007/s12055-023-01568-7 · **PMID** 37609604
- **文件** 尚未获取 · 下载后存为 `documents/DOI_10_1007_s12055_023_01568_7.pdf`，再跑 `python3 screening/tools/claim_manual.py` 认领
- **链接** https://doi.org/10.1007/s12055-023-01568-7
- **内容** （该来源未提供摘要，需读全文后补写）
- **tags** 

---
