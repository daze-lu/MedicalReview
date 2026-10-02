# Sentinel 文献清单（plan §5.4；修订 A-003）

**状态**：**已确认**（ARB，2026-09-25），12 篇全部生效。
**提出**：R-A（AI），2026-09-25。候选来自试点阶段（D-006）已读全文、确认满足 IN1–IN3 的研究。元数据经 Semantic Scholar、OpenAlex、PubMed 接口于 2026-09-25 核实。
**用途**：定版检索式必须 **100% 召回**这些文献。未命中时只能增加同义词，不得删除分面，每次迭代都要记录（`search/sentinel-recall.csv`）。
**召回判定**：每篇只要求被其**已被收录的来源**中的检索式命中。例如 PubMed 收录的文献必须被 PubMed 检索式命中；只在计算机类来源出现的文献，必须被 arXiv、DBLP、OpenAlex 或 Semantic Scholar 中至少一个检索式命中。

| # | 研究 | 发表处 | 标识符 | 为什么确知应纳入 | 覆盖意图 |
|---|---|---|---|---|---|
| SN01 | MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning | Findings of ACL 2024 | arXiv 2311.10537；正式版 DOI 10.18653/v1/2024.findings-acl.33 | 多学科角色代理讨论并达成共识（IN1）；MedQA、MedMCQA、PubMedQA、MMLU 医学子集准确率（IN2、IN3） | 计算机会议；角色扮演 |
| SN02 | MDAgents: An Adaptive Collaboration of LLMs for Medical Decision-Making | NeurIPS 2024 | arXiv 2404.15155；DOI 10.52202/079017-2522 | 按难度自适应组建单代理或多代理团队；MedQA 等准确率，含调用次数 | 计算机会议；自适应、难度 |
| SN03 | MedicalAgentsBench for Complex Medical Reasoning（MedAgentsBench） | Patterns 2026 | arXiv 2503.07459；DOI 10.1016/j.patter.2026.101610（原登记的 DOI …101658 / PMID 42746258 为该文勘误声明，2026-09-25 更正；正文尚未被 PubMed 收录） | 在难题子集上系统比较多代理框架与单模型，报告成本 | 医学期刊；基准型研究 |
| SN04 | MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks | NeurIPS 2025（Datasets & Benchmarks） | arXiv 2505.12371；正式版 DOI 10.52202/085713-4851 | 同一研究内比较多代理协作与单 LLM，任务含医学选择题 | 计算机会议；基准型研究 |
| SN05 | A Knowledge-driven Adaptive Collaboration of LLMs for Enhancing Medical Decision-making（KAMAC） | EMNLP 2025 | arXiv 2509.14998；正式版 DOI 10.18653/v1/2025.emnlp-main.1699 | 按需招募专家代理；MedQA 准确率与代理数变化 | 计算机会议；代理数阶梯 |
| SN06 | A multi-agent approach to neurological clinical reasoning | PLOS Digital Health 2025 | arXiv 2508.14063；DOI 10.1371/journal.pdig.0001106；PMID 41343478 | 多代理系统在神经科专科考试式选择题上的准确率 | 医学期刊（PubMed）；专科考试 |
| SN07 | S-DAG: A Subject-Based Directed Acyclic Graph for Multi-Agent Heterogeneous Reasoning | AAAI 2026 | arXiv 2511.06727；正式版 DOI 10.1609/aaai.v40i35.40180 | 异质多代理按学科图协作；MedMCQA 准确率，含成本比较 | 计算机会议；拓扑、异质模型 |
| SN08 | ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory | KDD 2026 | arXiv 2603.26182；DOI 10.1145/3770855.3818931 | 多代理编排；MedQA、PubMedQA、MedBullets 准确率 | ACM 数字图书馆 |
| SN09 | Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration | ICLR 2026 | arXiv 2604.17148；PMID 42583150（ICLR 版经 PMC13459884 收录） | 通用多代理框架，含 MedMCQA 结果（满足 IN2） | 通用框架在医学基准上的评测 |
| SN10 | Model confrontation and collaboration: A debate intelligence framework for enhancing medical reasoning in large language models | Cell Reports Medicine 2026 | DOI 10.1016/j.xcrm.2025.102547；PMID 41494532 | 多模型辩论；MedQA、MMLU、PubMedQA 准确率 | 医学期刊（PubMed）；辩论 |
| SN11 | Performance of single-agent and multi-agent language models in Spanish language medical competency exams | BMC Medical Education 2025 | PMID 40336004 | 同一研究内比较单代理与多代理框架在西语医学考试选择题上的准确率 | 医学期刊（PubMed）；非英语考试 |
| SN12 | CAMEC: Complexity-Aware Multi-Expert Collaboration for Reliable Chinese Medical Question Answering | ACL 2026 | DOI 10.18653/v1/2026.acl-long.1781 | 多专家代理 + LLM 评审迭代协作；CMExam 等中文医考准确率 | ACL Anthology；中文医考 |

## ARB 确认记录

| 日期 | 确认人 | 结果 | 替换 / 备注 |
|---|---|---|---|
| 2026-09-25 | 用户（ARB） | 12 篇全部确认 | 无替换 |

> 2026-09-25 补记（PRESS 评议 §2.9）：为 SN01、SN04、SN05、SN07 补登正式版 DOI（经 Crossref 核实），SN09 补登 PMID 42583150（与 `sentinel.json` 一致）；SN03 的 …101658 在 Crossref 中题名与正文相同，作为同一研究的另一记录保留在 `doi_versions` 中。sentinel 清单（12 项研究）本身不变。
