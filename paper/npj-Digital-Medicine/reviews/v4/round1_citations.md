# Round 1 (v4) — citations, figures/tables and supplement reviewer

Reviewed: `main.pdf` and `supplementary.pdf` (both built 2026-12-17 14:53; `pdftotext -layout`), `main.tex`,
`parts/01`–`06`, `figures/*.tex`, `tables/tab_primary_studies.tex`, `refs.bib`, `refs_included.bib`, `main.aux`/`main.bbl`,
`build_supplementary.py`, `numbers_rq.tex`, `tables/si_rq_baselines.csv`, `tables/si_rq_ablations.csv`,
`extraction/v2/reconciled/ST005.csv`, `ST022.csv`, the local full text of Wunderlich et al.
(`extraction/text/arXiv_2605.01566.txt`), and the arXiv HTML of Choi et al. (2508.17536v2, read 2026-12-17).
Build is clean: no undefined citations or references in `main.log`; 58 bibliography entries (29 general + 29 included
studies), all cited; every bracketed reference number in Supplementary Tables 1, 7 and 8 matches `main.aux` (29/29).

**Verdict: not yet ready for the authors' review.** Five must-fix items: one factual error in how the mechanism-ablation
cost data are described, one mis-scoped citation statement (Choi et al. includes a medical benchmark), the
Supplementary-information list in the main text omits Supplementary Tables 7 and 8, Supplementary Table 6 is cited
after Tables 7 and 8, and the headline value for baseline variation comes from a tool-using baseline (visible only in
Supplementary Table 7).

---

## Must fix

**C-01 · 准确性 accuracy / 图表有效性 · `parts/03_results.tex:356-357`; Table 4 RQ4 row (l.395); Supplementary
Table 8 legend ("R, cost ratio …; blank, not reported").**
The text says "Cost was **reported** for \RqMechWithR (15) rows from \RqMechWithRStudies (2) studies". All 15 rows
have cost ratios that the reviewers worked out from each paper's described architecture. The studies did not report them.
Evidence: `extraction/v2/reconciled/ST005.csv` m_topology rows: `cost_source = derived-from-architecture` (33 of 33);
`ST022.csv` m_debate rows with R: `derived-from-architecture` (4 of 4); the other 16 m_debate rows are `NR`. These are
the 11 ST005 rows (R 4.00–6.00) and 4 ST022 rows (R 2.00) in Supplementary Table 8b. Table 1 already flags ST005's
call ratios as "derived by us"; the RQ4 section does not, and Supplementary Table 8 suggests they are reported.
This matters because it makes the paper's main point about RQ4 cost look weaker than it is: in fact no study reported
the cost of any ablation.
Fix: Results: "No ablation reported its cost; for \RqMechWithR rows from \RqMechWithRStudies studies we derived the
call ratio from the described architecture, and in each the reported system used more calls than its ablated
version." Table 4: "cost derived for \RqMechWithR rows, reported for none". Supplementary Table 8 legend: "R, cost ratio
… derived by us from the described architecture (no ablation reported cost)". In `emit_rq_numbers.py`, add a guard that
counts reported vs derived R (`cost_source`) separately. Then check \RqSCWithR the same way. A quick check of
`baseline_config` self-consistency rows found only `cost_source = reported`, so that one looks fine.

**C-02 · 引用可靠性 citation reliability · `parts/02_introduction.tex:114-115`; `parts/04_discussion.tex:99-100`.**
(a) Both sentences put Choi et al. "outside medicine". The arXiv HTML (v2, Table 1) lists seven benchmarks:
Arithmetics, GSM8K, **MMLU (Professional Medicine)**, MMLU (Formal Logic), HellaSwag, CommonSenseQA, HH-RLHF.
Professional Medicine is one of this review's own primary-tier MMLU subsets.
(b) The Discussion groups Huang and Choi under "where comparisons controlled the number of responses or calls". Choi's
Majority Voting baseline votes over the agents' initial round-0 answers ("a special case with T=0", N=5 agents). So
debate used more calls than the vote, and the budget was not controlled. Only Huang et al. compared at an equal number
of responses (bib comment: Section 4, GSM8K).
Fix: Introduction: "In general reasoning benchmarks, one of them a medical MMLU subset, majority voting over the agents'
first answers accounted for most of the gains attributed to debate \citep{choi2025debatevote}". Discussion: "Debate did
not outperform self-consistency with the same number of responses \citep{huang2024selfcorrect}, and majority voting over
the agents' first answers accounted for most of its gains \citep{choi2025debatevote}, whereas one compute-matched
study …". Record the checked wording in both part headers.

**C-03 · 必要性 necessity / 完整性 · `main.tex:83-87` (`\bmhead{Supplementary information}`); PDF p. 28.**
The list reads "Supplementary Tables 1--6", followed by six descriptions. Supplementary Tables 7 and 8 exist, are cited in
Results, Discussion and Methods, and are numbered in the Writing brief, but they are missing from this list.
Fix: "Supplementary Tables 1--8: … PRISMA 2020, PRISMA-S and SWiM checklists; single-agent baselines of the same model
and benchmark across studies; within-study ablations of agent number, rounds and collaboration mechanisms."

**C-04 · 必要性 / 可读性 (numbering by order of first citation) · main text.**
First citations in `main.pdf` come in this order: Suppl. Table 1 (p. 4), 2, 3, 4 (p. 5), 5 (p. 9), **7** (p. 9), **8**
(p. 12), then **6** (p. 17, Methods). Nature Portfolio asks for Supplementary items to be numbered in order of first
citation. Supplementary Note 1 (first cited in Methods) is its own series, so it is fine.
Fix (keeps the brief's fixed numbering): cite the checklists at the first PRISMA mention, in the last paragraph of the
Introduction: "reported according to PRISMA 2020 \citep{page2021prisma} (checklists in Supplementary Table~6)".
Alternatively, renumber (checklists 8, baselines 6, ablations 7). That would mean updating every cross-reference,
`build_supplementary.py` and Supplementary Table 6 itself.

**C-05 · 客观性 objectivity / 准确性; table–text consistency · Abstract (`01:40-41`); Results `03:269-276`;
Discussion `04:62-66`; Table 4 RQ1 row; Supplementary Table 7.**
The abstract says "Same-model, same-benchmark baselines differed between studies by up to \RqBaseRangeMax (32.8)
points". A reader will take that as like-for-like single agents. Supplementary Table 7 (`tables/si_rq_baselines.csv`)
shows otherwise:
- The 32.8 pp range (MedQA × gpt-3.5-turbo) is set by ST059, whose matched baseline is a **single agent with tools**
  scoring 27.7% on 4-option items, close to chance (25%).
- Without ST059 the range is 60.5 − 52.7 = **7.8 pp**. Restricted to zero-shot baselines it is 60.0 − 52.7 = 7.3 pp.
- The qwen3-8b cell (23.6 pp) comes from one **retrieval** baseline (ST097, 76.6%) against two zero-shot values of
  53.0%. Without it, only two studies remain and the cell cannot be estimated.
- The MMLU cell (10.5 pp) sets few-shot (65.5) against zero-shot (74.5, 76.0).

So the conclusion that baselines differ by more than the gain still holds in the one like-for-like cell (7.3–7.8 >
4.8). But the headline number measures a difference in configuration (tools or retrieval versus none), not a spread
among comparable baselines. This is the same kind of comparator confound the paper criticises.
Fixes:
- Abstract: "… differed between studies by 10.5 to 32.8 points, partly because of differing configurations", or report
  the range without tool or retrieval baselines (a new macro).
- Results: add one sentence with that range.
- Discussion l.63-65: change "because item sets, numbers of answer options, and single-agent configurations differed"
  to "and differed in item sets, numbers of answer options, and single-agent configurations". The Results say "these
  sources cannot be separated", so the causal "because" goes beyond them.
- Verify the ST059 value (27.7% for gpt-3.5 with tools) against its source table.

---

## Should fix

**C-06 · 引用可靠性 · `02:63-64`** "Designs evaluated on medical examinations include debate \citep{du2024debate}".
Du et al. evaluated debate on arithmetic, GSM8K, chess, biographies and MMLU overall, not on medical examinations. The
citation supports "debate" but not "evaluated on medical examinations". Fix: "… include debate \citep{du2024debate},
applied to medical examinations by several included studies \citep{st022,st008,st129}". Keep one or two keys; all
three are in `refs_included.bib`.

**C-07 · 引用可靠性 / 准确性 · `02:98-100`** "at equal compute on MMLU-Pro and BBH, debate and mixture-of-agents
exceeded self-consistency by 1.3 and 2.7 percentage points". In the local full text the 1.3 and 2.7 pp are MMLU-Pro
values for the 70B model (abstract l.50-58; Sec. 4.1 "Relative to self-consistency under comparable compute budgets,
debate and MoA gain +1.3 and +2.7"). BBH is used only for robustness (Appendix D). Fix: "at equal compute on MMLU-Pro,
debate and mixture-of-agents exceeded self-consistency by 1.3 and 2.7 percentage points".
Related, and lower confidence (consider): `02:107-108`, "the advantage … over self-consistency persisted on harder
tasks". The difficulty analysis (Sec. 4.2, Table 1) compares the average of all compute-scaling pipelines with CoT by
difficulty bin, not multi-agent systems with self-consistency. Only the abstract sentence ("multi-agent gains persist,
particularly on more complicated tasks") supports the comparative reading. Safer: "and gains from additional compute
were largest on hard items \citep{wunderlich2605}".

**C-08 · 准确性 / 一致性 · `03:352-353`** "none ablated in more than 2 studies (debate 2, network topology 2,
verification 2, and context sharing 2)". Supplementary Table 8b shows **seven** factors in two studies each: answer
aggregation (ST002, ST074), expert recruitment (ST001, ST099) and hierarchy (ST080, ST099) as well as the four named.
The parenthesis reads as if only those four reached the maximum. Fix: "none ablated in more than \RqMechMaxK\ studies
(seven factors, among them debate, topology, verification and context sharing, in two studies each)". A macro for the
count of factors at the maximum is needed. Also use "topology" as Supplementary Table 8 does, not "network topology".

**C-09 · 图表有效性 · Table 1 footnote (`03:107-116`).** The "Study" column (ST IDs) is not defined. The IDs are used
throughout the text (ST005, ST022), in Fig. 2 and in Supplementary Tables 1–8. Fix: begin the footnote "Study, review
identifier (Supplementary Table~1); Report of record, …".

**C-10 · 图表有效性 / 一致性 · Table 4, RQ2 cost row (`03:382-384`).** "Study medians: calls 1.20 to 1.60" leaves out
the largest call ratio (ST005, 5.00, derived), which the text reports (l.290-291), while the k column (10) counts ST005.
Fix: "calls 1.20 to 1.60 reported (3 studies), 5.00 derived (1)". The RQ3 row ("2 vs 27") gives no n, although the column
header is "k; n". Use "2; 35 vs 27; 166" (201 − 35; check with the generator).

**C-11 · 一致性 · Abstract `01:43`** "all \RqMechPairs (19) study-level single-component ablations favored the full
system". There are 19 contrasts from 12 studies, summarized per study × mechanism (Results l.354; Table 5 note b), so
"study-level" is wrong. Fix: "all 19 study-by-component ablation contrasts favored the full system".

**C-12 · 必要性 (locatability) · Supplementary Note 1 intro, Supplementary Table 5 legend vs Data availability
(`06:14-18`).** The supplement names the "execution log" (Note 1: "checked … by SHA-256 … (execution log)"; Table 5:
"recorded in the decision log, the execution log or the analysis code"). The deposit list in Data availability names the
"amendment and decision logs" and the "search strategies and logs" but not the execution log. Fix: add "the execution
log" to the deposit list. Before submission, confirm that every path the SI names (`screening/S3/study_groups.csv`,
`analysis/outputs/exclusion_decomposition.csv`, `protocol/rob_final_batch01--03.csv`, `tables/si_*.csv`,
`search/strategies/*`) is in the deposit.

**C-13 · 必要性 · Supplementary Table 6, PRISMA-S item 15 (Total records): "Fig. 1; Supplementary Note 1".** Note 1
gives a record count only for the citation search ("Records kept: 658"). The per-database counts are in Methods,
Information sources and search (\SrcPubMed …). Fix: "Methods: Information sources and search (records per source);
Fig. 1".

---

## Consider

**C-14 · 引用可靠性 · `refs.bib`.** Five entries are uncited (they do not print): `chen2503` (same paper as `st080`,
MDTeamGPT), `ma2509` (same paper as ST050, MedLA, kept for the TAI draft), `su2509`, `mehrabi2606`, `katz2024gpt`.
Springer Nature takes the .bib with the single-file submission, so drop them from the npj copy to avoid duplicate
records. The comment block above `wei2022cot` still says "verify in the next citation review". The five metadata
records (`wei2022cot`, `wang2023selfconsistency`, `du2024debate`, `pal2022medmcqa`, `hendrycks2021mmlu`) match the
published proceedings as far as I can tell; update the comment once confirmed. `kapoor2024agents` carries year 2025
(TMLR), which is correct; only the key is stale.

**C-15 · 一致性 · Methods `05:299`** lists "chain-of-thought, few-shot, or Medprompt" as the prompting kind. Results
(`03:207`), the Discussion and Table 5 say "chain-of-thought or few-shot". Add Medprompt in Results or drop it from Methods.

**C-16 · 图表有效性 (layout) · `supplementary.log`.** There is an overfull hbox of 90 pt in the Supplementary Table 1
legend: the file name is cut off in the PDF after "exclusion_decomposition.". There are also 25–31 pt overruns in the
Note 1 citation-search paragraph. Break the long `\texttt` paths, for example with `\url` or `\path`.

**C-17 · 必要性 · Supplementary Table 6, PRISMA-S item 11** "(strategies written for this review)". Methods do not say
this. Add "written for this review" to the strategy sentence (`05:144`), or change the location text.

**C-18 · 引用可靠性 · Abstract `01:33`** "reportedly outperform single models on medical examinations". The support (the
prior review, cited in the Introduction) covers medical question answering in general. "on medical question answering"
would match the source exactly. Low priority.

**C-19 · Draft box.** `\DraftStatusBox` names `emit_manuscript_numbers.py` and `emit_derived_numbers.py`, which are
internal file names. It is hidden by `\draftfalse`; make sure that is set for submission.

---

## Checked and found consistent (no action)

- Every `\cite` key resolves. Statements about Bedi, Hager, Nori, Wang (rethinking), Huang (Introduction sentence),
  Smit (st129), Snell, Brown, Kapoor, the TRIPOD-LLM use, zhu2026landscape (30 comparisons, eight studies, OR 2.22
  [1.31–3.74], comparator taken as reported, cost for two studies), MedAgentBoard and MedicalAgentsBench (opposite
  conclusions; values match Table 1: −2.7/−5.3 and +5.0/−2.8) agree with the checked wording in the part headers and in
  earlier review records (`reviews/round1_citations_consistency.md`, `round3_editor.md`).
- Tables 1–6 and Fig. 1–2 are cited in order. The Fig. 1 counts add up in every box (412 exclusions = 250+153+5+3+1;
  548 − 412 = 136; 110 = 98+9+3; 176 = 155+15+6; 7,996 + 658 = 8,654; 5,568 + 5,972 = 11,540). Table 1 R values match
  the text (calls 1.20–1.60 in 3 studies plus ST005 5.00; tokens 0.94–12.27; US$ 0.94–1.44). Table 2 matches Table 5
  (D3 high 19) and Table 6 (D5 high 10). Table 3 S4 n matches the text (201 − 14, 29 − 4).
- Supplementary Table 8a matches the RQ2 text (2 studies better, 2 worse, −7.9 to +2.0; ST074 the only series with
  three or more agent counts; rounds +3.4 to +6.4). Supplementary Table 8b has 12 factors and 67 rows. Supplementary
  Table 3 difficulty note (30 + 5 comparisons) matches RQ3 (35 comparisons, 2 studies). Supplementary Table 5 holds every
  deviation the text refers to, including the item 16b, deduplication and citation-tracking entries that Supplementary
  Table 6 points to. The PRISMA 2020 and SWiM locations point to existing section titles.
