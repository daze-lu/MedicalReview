# 补筛 S3 全文获取清单（待研究者授权）

生成：`s3_manifest_backlog.py`（2026-12-10），明细 `fulltext_manifest.csv`。只查询了元数据，**未下载任何文件**。

优先级：★★ = 两位评审都判 yes；★ = 一位判 yes；其余为 maybe。

## A. 有开放获取途径（可用脚本下载）

| 途径 | 篇数 | 估计大小 |
|---|---|---|
| openalex_oa | 81 | 122 MB |
| pmc | 19 | 6 MB |
| s2_oa | 16 | 24 MB |
| acl | 6 | 4 MB |
| arxiv | 5 | 10 MB |
| osf | 4 | 4 MB |
| zenodo | 3 | 3 MB |
| **合计** | **134** | **约 172 MB** |

其中 ★★/★ 18 篇。落盘按 E-027 的规范：PDF → `documents/`，PMC → `documents/fulltext_pmc/`，文本 → `extraction/text/`（均不进 git）。

## B. 暂无开放途径

| 类别 | 篇数 | 其中 ★★/★ |
|---|---|---|
| SSRN 预印本 | 33 | 1 |
| Springer | 29 | 3 |
| Elsevier | 21 | 0 |
| 其他出版方 | 21 | 2 |
| Zenodo（存档无 PDF） | 21 | 1 |
| 无标识符（只有题名） | 16 | 0 |
| IEEE | 9 | 4 |
| JMIR Preprints | 9 | 5 |
| Wiley | 4 | 0 |
| Wolters Kluwer | 3 | 0 |
| ResearchGate | 3 | 0 |
| figshare（无 PDF） | 2 | 0 |
| Mendeley Data | 2 | 0 |
| **合计** | **173** | **16** |

### 暂无开放途径的 ★★/★ 记录

| record | 优先级 | 类别 | 题名 |
|---|---|---|---|
| R05091 | ★★ | SSRN 预印本 | pNEN Navigator: A Disease-Specific Multi-Agent Clinical Decision Support System For Multid |
| R05271 | ★★ | IEEE | KGR-MAS: Knowledge Graph-Enhanced Multi-Agent LLM Framework for Evidence-Based Medical Dia |
| R05515 | ★★ | Springer | When Facts Mislead: Defeating Search-Augmented Multi-agent Debate via Factual Persuasion |
| R05596 | ★★ | Springer | CURA: Calibrated Uncertainty with Retrieval and Agents for Trustworthy Multimodal Medical  |
| R05749 | ★★ | IEEE | Enhancing Medical Question Answering in Open LLMs Via Inference-Time Ensembles |
| R05848 | ★★ | IEEE | Hierarchical Domain Routing for Hallucination-Aware Multi-Agent Retrieval-Augmented Genera |
| R05934 | ★ | IEEE | Translation guided Retrieval-Augmented Generation Evaluation for Turkish Medical Question  |
| R06244 | ★★ | Springer | Medical Knowledge Q&A Evaluation Based on ChatGPT Ensemble Learning |
| R07008 | ★★ | JMIR Preprints | Occam’s Razor in AI-assisted complex diagnosis: a comparative effectiveness study of singl |
| R07021 | ★★ | 其他出版方 | 322 - MedLA: A Logic-Driven Multi-Agent Framework for Complex Medical Reasoning with Large |
| R07076 | ★★ | JMIR Preprints | Neurosymbolic Multi-LLM Reasoning Versus Board-Certified Specialists and Uni-LLM Architect |
| R07441 | ★★ | JMIR Preprints | Multi-Agent Cross-Review of Large Language Models for Medical Question Answering Under Noi |
| R07617 | ★★ | 其他出版方 | When Agents Disagree |
| R07668 | ★★ | JMIR Preprints | Answer Disagreement Detects Unreliable Large Language Model Responses in Medical Question  |
| R07752 | ★★ | JMIR Preprints | A multi-component retrieval-augmented framework for pediatric knowledge construction and q |
| R07787 | ★★ | Zenodo（存档无 PDF） | MA-RAG + Evidence-Discussion Routing (EDR): Code, Results, and Reasoning Traces |
