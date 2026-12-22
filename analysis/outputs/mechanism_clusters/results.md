# RQ4 grouped by mechanism

Each row groups a mechanism type. First take the median of ablation differences within each study and mechanism, then summarize those study effects. Positive values favor the reported system over its ablated version. The mechanism median is descriptive, not a meta-analytic effect or a ranking.

| Mechanism | Studies | Ablation rows | Median of study effects (pp) | Study effects (pp; review IDs) |
|---|---:|---:|---:|---|
| Debate / discussion | 2 | 21 | +3.35 | ST022: +0.60; ST080: +6.10 |
| Role division | 1 | 1 | +4.50 | ST062: +4.50 |
| External knowledge retrieval (RAG) | 0 | 0 | NA | No eligible quantitative ablation |
| Heterogeneous model teams | 0 | 0 | NA | No eligible quantitative ablation |
| Verification / critique | 2 | 5 | +4.68 | ST062: +3.50; ST087: +5.85 |
| Hierarchical coordination | 2 | 2 | +7.00 | ST080: +7.40; ST099: +6.60 |
| Context sharing | 2 | 12 | +12.73 | ST104: +2.95; ST115: +22.50 |
| Adaptive routing | 1 | 8 | +0.85 | ST022: +0.85 |
| Answer aggregation | 2 | 2 | +1.45 | ST002: +2.10; ST074: +0.80 |
| Expert recruitment | 2 | 2 | +3.90 | ST001: +2.80; ST099: +5.00 |
| Recruitment scoring | 1 | 4 | +6.05 | ST115: +6.05 |
| Communication topology | 2 | 15 | +1.90 | ST005: +0.30; ST087: +3.50 |
| Self-refinement | 1 | 1 | +4.20 | ST050: +4.20 |
| Memory | 1 | 1 | +1.80 | ST099: +1.80 |
| Confidence use | 1 | 1 | +1.90 | ST001: +1.90 |
| Early stopping | 0 | 0 | NA | No eligible quantitative ablation |
| Parallel generation | 0 | 0 | NA | No eligible quantitative ablation |

Study counts overlap across mechanisms. A framework can use debate, specialized roles, retrieval and heterogeneous models simultaneously. These labels represent different design dimensions, not mutually exclusive system classes.

External retrieval is not interchangeable with context sharing or memory. The current RQ4 table has no eligible quantitative retrieval or model-heterogeneity ablation. ST008 has a model-heterogeneity configuration entry in the reconciled extraction, but its numerical delta is NR (supplementary table not retrieved); this is not evidence of zero effect or proof that no study examined it.

Overall MAS-minus-single-agent gains among systems containing a mechanism answer a different question from the ablation effect of that component. They must be shown separately. Existing manuscript descriptive subgroup summaries are in tables/si_subgroups.tex and numbers_extra.tex. Retrieval is not summarized there, and external-knowledge access must be matched or explicitly described as a bundled system advantage.

No study reported the cost of the mechanism ablations in the current table. Derived call ratios exist for 15 rows across two studies and all exceed one. No equal-cost component comparison is established. At most two studies contribute to any mechanism category.

Source: paper/npj-Digital-Medicine/tables/si_rq_ablations.csv. Re-run: python analysis/difficulty_feasibility/group_mechanism_evidence.py. No manuscript, extraction or existing analysis output is modified.
