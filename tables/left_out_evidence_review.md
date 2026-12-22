# Evidence for RQ2-RQ4 in studies outside the primary analysis

Scope: the 108 extracted studies not in the 29-study primary analysis. The 10 studies awaiting extraction are not covered.
Source: EA/EB extraction tables, plus the papers where stated. Except where marked "reconciled", values are provisional.
The manuscript and extraction files were not changed.

## RQ2: cost, agent count, self-consistency

| Study | Status | Usable evidence | Check |
|---|---|---|---|
| ST049 | preprint | Near-equal budget: evidence board vs 5-answer voting +0.83 pp at 1.22x tokens; open committee +1.14 at 2.16x (MedXpertQA) | paper read |
| ST107 | preprint | Layers 1-9 on MedQA: 44.8, 51.0, 54.0, 56.2, 57.8, 59.0, 59.8, 60.2, 60.5; calls per question 4L+1 (5 to 37) | paper read; varies layers, not agents |
| ST081 | published | Iterations 1-4 on MedQA: 67.15, 70.26, 71.38, 71.46; total tokens 14.8k, 19.4k, 22.6k, 25.1k | digest quote; paper not accessible |
| ST054 | preprint | Agents 1-5, MMLU-Pro health: 70.78, 71.88, 73.47, 74.45, 73.10 (peak at 4) | EA only |
| ST069 | preprint | Agents 6/10/15, MedQA: 88.1/90.3/91.8 and 89.2/91.4/92.5 (trained agents) | EA only |
| ST011 | published | Council vs self-consistency +1.7 to +3.2 pp at about 1.5-2.1x calls (USMLE samples, n = 94-122) | EA+EB; calls derived |
| ST060 | preprint | Verifier system vs self-consistency +8.9 pp at 2.0x calls (MedQA) | EB; calls derived; tools only in the system |
| ST031 | preprint | Debate and MoA below self-consistency (-2.7, -0.8 pp) while using 12 and 19 calls (MedMCQA) | EA+EB |
| ST105 | preprint | MedQA gains over self-consistency, with tokens | paper read: tokens are averages over six benchmarks, so no MedQA cost ratio |
| ST006, ST013, ST047, ST083, ST109 | mixed | Reported cost ratios vs a plain single agent: 100-121x, 6.4-21x, 14x, 6-9.5x, 0.4-17x | extraction only |

Self-consistency at any cost: 20 left-out studies have it. Unweighted median of study medians about +0.6 pp, 13 of 20 positive.
ST053, ST054 and ST116 show +22 to +29 pp, which is implausibly large and needs checking. ST075 and ST131 overlap with ST080.

## RQ3: item difficulty

| Study | Status | Usable evidence | Check |
|---|---|---|---|
| ST009 | published | Expert-rated complexity, 305 neurology board questions, Llama 3.3-70B; see below | paper read; other-item gains derived |
| ST081 | published | Hard vs full set, gain over CoT: MedQA +15.0 vs +9.6; MedMCQA +16.0 vs +5.5 (100 hard items each) | EB only; paper not accessible; CoT has no retrieval |
| ST112 | preprint | Hard items only (items a single agent usually fails) | no full-set comparison for MedQA; baseline values conflict between its Tables 1 and 2 |
| ST035 | preprint, reconciled | Hard items only (MedAgentsBench) | no other-item comparison |
| ST092 | preprint | Accuracy by complexity only in a figure, for the system alone | not usable |
| ST052, ST071, ST006, ST120 | mixed | Extraction says per-question outputs or logs are public; could be joined to difficulty scores | links not tested |

ST009 gains, level 3 vs levels 1-2 (pp):

| Dimension | n level 3 / other | vs single agent with retrieval | vs plain model |
|---|---|---|---|
| Factual depth | 40 / 265 | +17.5 vs +15.5 | +30.0 vs +18.1 |
| Concept integration | 104 / 201 | +20.2 vs +13.4 | +24.0 vs +17.4 |
| Reasoning | 41 / 264 | +19.5 vs +15.2 | +31.7 vs +17.8 |

The paper gives overall accuracy (69.5 plain, 73.4 retrieval, 89.2 multi-agent) and level-3 accuracy. The level counts are inferred
from the percentages and the levels 1-2 gains are derived. One GPT-4o value (75.7) does not fit the inferred concept-integration count.
The three dimensions overlap, there is one model, and the multi-agent system also has multi-round retrieval.

## RQ4: mechanisms (accuracy)

| Mechanism | Reconciled studies | Left-out studies that could be added | Overlap or coding problem |
|---|---|---|---|
| Retrieval | 0 | ST030, ST055, ST069, ST081, ST092, ST124 | ST075 |
| Heterogeneous models | 0 | ST058, ST112, ST117, ST127 | |
| Debate | 2 | ST032, ST124 | ST075, ST131 |
| Role division | 1 | ST069, ST081, ST112, ST124 | |
| Verification | 2 | ST054, ST069, ST081 | ST113 |
| Hierarchy | 2 | ST014, ST030, ST069 | ST131 |
| Memory | 1 | ST083, ST092 | ST075, ST131 |
| Expert recruitment | 2 | ST054, ST093 | |
| Confidence use | 1 | ST030, ST054, ST117 | |

Cost by mechanism: see Table 3 of `rq4_mechanism_tables.pdf`. Also ST032 (debate +1.4 pp at 12x calls, derived)
and ST136 (latent vs text messages, MedQA: 79.3 vs about 77 at 0.28x tokens; EA+EB).

## Suggested order for reconciliation

1. ST081, ST069, ST009: each serves two questions or fills the RQ3 gap.
2. ST117, ST042, ST049, ST107: cost evidence.
3. ST124, ST092, ST112, ST127, ST032: both extractors already agree on most ablations.
4. ST054, ST055, ST058, ST083, ST093, ST014, ST011, ST060, ST031, ST136.
