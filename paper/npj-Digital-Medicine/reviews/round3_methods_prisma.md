# Round 3: methods and PRISMA 2020 review (20-page version, 2026-12-16)

Role: systematic-review methodologist (PRISMA 2020, PRISMA-S, SWiM, GRADE). Focus: criteria 2, 12, 13, 15 and PRISMA 2020 compliance.
Sources compared: `protocol/protocol_v1.0.md`, `design/plan.md` (v2.1), `protocol/amendments.csv`, `protocol/decision-log.md` (working copy), `protocol/execution-log.md`, `gate/G1_summary.md`, `extraction/schema_v1.6.json`, `analysis/` code and outputs, `search/`, `screening/`.

## Verdict (5 lines)

1. The Methods are compact and mostly reproducible, and the key process limitations (AI reviewers, D-016, A-012, D-041, reviewer model change, S4 filter, empty S2) are stated in Methods, Discussion and Supplementary Table 1 without contradiction between them.
2. Four statements are inaccurate or misleading. The sentinel check reports 12 of 12 sentinels retrieved, but the main arm retrieved 11; the abstract presents eleven databases searched up to December 2026, but the analysed evidence comes from seven databases searched in September; the Methods give a retrieval-access condition that contradicts itself; and the hierarchy, GRADE thresholds and protocol status are described as more pre-specified than the records show.
3. Two results that carry the headline conclusions rest on weaker ground than the text says. The S6 comparator ("most accurate single agent") is not defined, and the extraction mixes other backbones, single agents with retrieval and the strongest member of a heterogeneous ensemble. S8 and the peer-reviewed versus preprint gap rest on 4 of about 30 eligible preprint-only studies, because the others were never reconciled.
4. The protocol's main question (the performance–cost balance: RRB, CEI, ICAR, Pareto fronts, recommendation matrix, δ_base) was not answered, and the manuscript does not say so. Several deviations are also missing from Supplementary Table 1, although the text says all amendments are listed (PRISMA 24c).
5. PRISMA items 13b, 16b and 24b are mislocated or not reported. The repository's `.gitignore` excludes `analysis/lib/` and `parts/`, so the code and text behind every number cannot currently be deposited. With about 10 must-fix edits, most of them one sentence plus a Supplementary Table 1 row, the methods would be sound for submission.

---

## Must-fix

### M1. Sentinel recall overstated; the OpenAlex move and the search acceptance date are not reported
- **Criteria:** 11, 15; PRISMA 7, 8; PRISMA-S.
- **Location:** `parts/05_methods.tex:73-76`; `parts/05_methods.tex:63-66`; `si_amendments_en.csv` (Supplementary Table 1).
- **Problem:** the text says "Before it was accepted, the search had to retrieve each of \SentinelN\ sentinel papers … it retrieved \SentinelMainRetrieved" (12 of 12). The evidence says otherwise:
  - In `search/sentinel-recall_v3.csv`, SN12 (CAMEC) is retrieved only by OpenAlex (`openalex_retrieved = Y`). It is retrieved by no main-arm source: PubMed N, Europe PMC N, Semantic Scholar "MISS", arXiv N, and IEEE/ACM/CNKI "not retrieved".
  - The macro counts `retrieved_any` across all columns, OpenAlex included (`emit_manuscript_numbers.py:354-356`).
  - OpenAlex is in the supplementary arm (`03_results.tex:20-21`). D-038 records "OpenAlex v3 未并入已筛池（2,128 条未筛）" (OpenAlex v3 not merged into the screened pool; 2,128 records unscreened).
  - CAMEC appears only in `screening/backlog_2026-12-06/…` and not in the main pool.
  - Gate ② was passed on 2026-10-01 (D-013, E-027), on the strength of the OpenAlex run of that day. Title and abstract screening of the main pool had already been completed on 2026-09-25 (E-024 to E-026, D-011).
  - So the main arm, whose records are the only ones analysed, retrieved 11 of 12 sentinels. The search was "accepted" after screening of the main pool, and only by counting a source that was not screened until December.
- **Fix:**
  - Methods: "Before the strategies were accepted, the combined searches had to retrieve each of 12 sentinel papers known to be eligible …; all 12 were retrieved, 11 by the main-arm sources and one (CAMEC) only by OpenAlex. The OpenAlex records (searched 1 October 2026) were not merged into the main pool, whose screening had begun on 25 September (decision D-011); they were screened with the supplementary arm."
  - Add a macro for main-arm-only recall that excludes the OpenAlex columns.
  - Add a Supplementary Table 1 deviation row: "2026-10-01 · OpenAlex records not merged into the screened pool; screened in the supplementary arm in December · Outcome data seen: pilot".
  - Cost: about 2 lines. Pay for it by cutting `03_results.tex:131-133` ("Finally, in … study-level value"), which is better handled by M4.

### M2. The abstract misstates the sources and dates of the evidence analysed
- **Criteria:** 7, 10, 15; PRISMA-A item 4 (information sources).
- **Location:** `parts/01_title_abstract.tex:16-17`.
- **Problem:** the abstract says "We searched eleven databases and the citations of benchmark papers (2022 to December 2026)". However:
  - Every analysed study comes from the main arm: seven databases and the citation search, all run on 25 September 2026 (`05_methods.tex:59-62`; Fig. 1).
  - The four other databases (OpenAlex, Embase, Scopus, Web of Science) feed the supplementary arm, whose \BacklogIncludedReports (15) included reports "had not been extracted and do not enter the analyses below" (`03_results.tex:20-22`).
  - A reader of the abstract will assume the estimates are current to December 2026.
- **Fix** (same length, about 144 words now): "We searched seven databases and the citations of benchmark papers (January 2022 to September 2026; a December update of four further databases awaits extraction) for studies …". If words are short, drop "and the citations of benchmark papers".

### M3. The registered primary question and its outputs are not reported, and the aims were reframed without disclosure
- **Criteria:** 2, 12, 15; PRISMA 10a, 13d, 24c.
- **Location:** `02_introduction.tex:40-46`; `05_methods.tex:115-120`; `03_results.tex:181-187`; Supplementary Table 1.
- **Problem:**
  - The protocol's main question is the trade-off: "准确率增益与成本代价如何权衡" (how accuracy gain trades off against cost; protocol §7; plan §1.1). Its outcome is the pair (ΔAcc, R) plus RRB, CEI and ICAR (plan §1.2).
  - The "main conclusion outputs" are a Pareto front per evaluation group, an ICAR ranking and a recommendation matrix (plan §9.6: "这是全文的主结论产出", this is the paper's main conclusion output). RQ1, including δ_base, is marked "必答" (must answer; plan §1.3).
  - G1 kept the balance analysis as a main output ("balance 分析保留为主要产出", P2 = 0.56; `gate/G1_summary.md` §1).
  - The plan states that R "可由架构描述推算 … 不依赖论文是否报告成本" (can be derived from the architecture, independent of whether cost is reported; §1.2). Yet only one study's R was derived (`03_results.tex:185-186`). The extractor brief made derivation optional ("一律不推测", never infer; `extraction/extractor_brief.md:65`).
  - The manuscript instead gives three aims. The second promotes the pre-specified sensitivity analysis S6 to an aim. R becomes a secondary "cost outcome", and the sparse cost data appear as a fact about the literature ("These data are too sparse", `03_results.tex:186`; abstract "Only … studies allowed a call-based cost ratio"). Some of that sparseness comes from the review's own decision not to derive R.
  - None of RRB, CEI, ICAR, δ_base, the evidence map or the Pareto/recommendation outputs is mentioned. This is outcome reporting the review would itself rate as a D5 concern.
- **Fix:**
  - Methods (Protocol subsection, one sentence): "The protocol's main question was the trade-off between accuracy gain and inference cost; because a cost ratio was available for only 28% of primary rows, the derived cost-efficiency measures, Pareto fronts and recommendation matrix were not computed, the between-study baseline spread (δ_base) and evidence map are not reported, and this report is organised around the accuracy gain and its dependence on the comparator, which the protocol pre-specified as sensitivity analysis S6."
  - Results `03_results.tex:186`: replace "These data are too sparse for the planned joint analysis of accuracy and cost" with "The protocol planned to derive R from the architecture for every study; this was done for one study, so the planned joint analysis of accuracy and cost was not performed."
  - Add the three omissions as Supplementary Table 1 deviation rows.
  - Cost: about 3 lines. Pay for it by cutting the repeated reporting-practice figures in `04_discussion.tex:47-50`, which are already in Results `03_results.tex:199-201`.

### M4. The S6 comparator is undefined, and in the data it is not a matched single agent
- **Criteria:** 2, 12, 13.
- **Location:** `05_methods.tex:126-127`; `02_introduction.tex:43-44`; `03_results.tex:112-133`; `04_discussion.tex:11-15, 19-21`; abstract.
- **Problem:**
  - S6 underpins the second aim, the abstract's main contrast and the Discussion's main claim. The Methods say only "The most accurate single-agent configuration reported in the study was recorded separately".
  - The schema does not restrict it by backbone, evaluation group or items: "The accuracy of the strongest single-agent arm in this study" (`extraction/schema_v1.6.json`, `acc_strongest_single_agent`).
  - `strongest_single_agent_config` in the reconciled primary rows (read with `analysis/lib/dataset.load_reconciled`) shows a mixed comparator:
    - ST056: "stronger-model-than-any-MAS-member (CoT on Qwen2.5-72B, not a pool member)", a different and larger model;
    - ST005 and ST008: "strongest member of this combination run alone" or "strongest of the three constituent LLMs";
    - ST097: "single-agent-RAG", a comparator with retrieval;
    - ST062 and ST065: "highest single-agent value in this column".
  - Together with the three studies where the "most accurate" agent is less accurate than the matched baseline (`03_results.tex:128-131`), this means S6 sometimes changes the model, sometimes adds retrieval, and sometimes changes only the configuration. "Dependence on the comparator" is therefore partly dependence on the backbone. The Discussion (`04_discussion.tex:19-21`) names only sampling error and call budget as caveats.
- **Fix:**
  - Methods: "The most accurate single-agent result reported in the study for the same evaluation group was recorded separately (used only in S6); it was not required to use the multi-agent system's backbone or retrieval access, and in N studies it used a different model or retrieval."
  - Add the count as a macro, generated from `strongest_single_agent_config`.
  - Add to `04_discussion.tex:19-21`: "…and in some studies it is a different or larger model, or a single agent with retrieval, so S6 also changes what is being compared."
  - Ideally, also report S6 restricted to same-backbone, no-retrieval comparators (one row in Table 3). If that cannot be done before submission, state that it was not done.

### M5. S8 and the "peer-reviewed vs preprint" gap rest on 4 of about 30 eligible preprint-only studies
- **Criteria:** 11, 13, 15.
- **Location:** `03_results.tex:142-143, 204-206`; `04_discussion.tex:52-56`; Table 4 publication-bias row (`03_results.tex:231`); `05_methods.tex:187-188`.
- **Problem:**
  - S8 has k = \SensEightK (32), so it admits 4 preprint-only studies (\PreprintSSixK = 4).
  - Only 56 of 134 studies were reconciled (`05_methods.tex:112-113`). Running `primary_spec_ignoring_pubstatus` on the extraction-arm tables gives 28 (EA) and 31 (EB) preprint-only studies meeting the S8 criteria, against 4 in the reconciled table.
  - AM-09 reported the arm-level S8 as k = 28 → 56.
  - So S8, the publication-bias comparison (\GradePubPreprintMedian on 4 studies) and the Discussion's inference ("admitting preprints lowered the primary median … restricting … may therefore inflate") are computed on a small, non-random subset. Which preprint studies happened to be reconciled is not stated. The text says only "\PreprintSSixK studies" in parentheses.
- **Fix:**
  - Either reconcile the preprint-only studies before submission, or state in Results: "S8 admitted only the 4 preprint-only studies that had been reconciled; in each unreconciled extraction-agent table 28–31 preprint-only studies met the criteria (arm-level gap 4.80 pp, amendment AM-09), so S8 is incomplete."
  - In Discussion, soften "lowered the primary median to …" to "in the reconciled subset, admitting four preprint-only studies lowered …".
  - The GRADE −1 holds on both data sets, so say so in the Table 4 footnote.

### M6. The retrieval-access condition contradicts itself, and its consequence is not reported
- **Criteria:** 7, 11, 15.
- **Location:** `05_methods.tex:150-154`; `03_results.tex:145-148`; Supplementary Table 1 (`si_amendments_en.csv`, last deviation).
- **Problem:**
  - Line 152 lists "retrieval or tools available only to the multi-agent arm" as an example of a flag that excludes a comparison. Line 154 says "A condition requiring equal retrieval access was coded but not applied".
  - What actually happened: `analysis/lib/selection.py:177` tests `rag_used.startswith("Y")` against codes `TRUE/FALSE` (`emit_manuscript_numbers.py:772-774`), so the test is never true.
  - Rows flagged `rag-not-in-baseline` in `attribution_flag` were excluded. Rows coded only through `rag_used`/`baseline_same_access` were not: \RowsRagToolNoAccess = 7 primary rows from \StudRagToolNoAccess = 1 study have retrieval or tools that the baseline lacked.
  - The reader is not told how many comparisons the pre-specified rule (plan §4.2 rule 3) would have removed, or that the corrected S4 bounds the effect.
- **Fix:** replace line 154 with: "Because of a coding mismatch, the analysis code did not apply this condition where unequal access was recorded only in the retrieval fields; 7 primary rows from one study were affected, and removing all 26 rows with retrieval or tools (S4, corrected) left the median unchanged." Delete "coded but not applied by the analysis code". Use the same wording in Supplementary Table 1.

### M7. The pre-specified comparator hierarchy was changed after outcome data were seen, and this is not listed
- **Criteria:** 15; PRISMA 24c.
- **Location:** `05_methods.tex:122-126`; Supplementary Table 1.
- **Problem:**
  - Plan §7.3 ends the hierarchy with "⑤ `cond_id` 升序" (lowest condition identifier).
  - Schema v1.6 removed level 5 and replaced it with tie sets reduced to their median. The changelog reason quotes an outcome: "34 of 100 primary rows in a pilot batch resolved there … in one study the choice moved ΔAcc by 8 pp" (`extraction/schema_v1.6.json` changelog; `analysis/main_analysis.py:49`).
  - The change is outcome-independent in intent, but it alters the primary estimand. It affects \TieRows (74) rows in \TieSets (20) tie sets, with a median within-set range of \TieRangeMedian (7.35) pp. It was made with outcome data seen, and it appears neither in `amendments.csv` nor in Supplementary Table 1.
  - The Methods present the tie-set median as part of the pre-specified hierarchy. Schema versions 1.3–1.6 are not described as amendments at all; only A-010 (v1.2) is.
- **Fix:**
  - Methods: "Baselines still tied formed a tie set that contributed its median (schema version 1.6, replacing the protocol's final tie-break by lowest condition identifier after pilot extraction showed that the identifier decided a third of primary rows)."
  - Add a Supplementary Table 1 row dated to schema v1.6: "Outcome data seen: Yes (pilot extraction)".

### M8. GRADE thresholds and the protocol status are described as more pre-specified than the records show
- **Criteria:** 15; PRISMA 15, 24c.
- **Location:** `05_methods.tex:190-191` ("thresholds fixed before the analysis"); Table 4 caption `03_results.tex:220` ("pre-specified threshold"); `05_methods.tex:23` ("All \AmendmentsTotal amendments after version 1.0").
- **Problem:**
  - The thresholds are in `protocol/grade_framework_v1.md`, which is not part of protocol v1.0. Protocol §17 fixes only the start level and the domains. The framework, `grade.py` and `main_analysis.py` were first committed together with the provisional results (commit `90c023c`, 2026-12-01). AM-09 (2026-10-02) shows the framework existed after the extraction-arm estimates had been seen.
  - "Before the analysis" can therefore not be verified, and "pre-specified" overstates the case.
  - A-001 to A-005 were incorporated into v1.0 ("本版已合入 A-001 至 A-005", protocol header), so they are not "after version 1.0".
- **Fix:**
  - Methods: "…downgraded by thresholds written into a framework document during the review, before the grading script was first run but after extraction-arm estimates had been seen (Table 4)."
  - Table 4 caption: change "pre-specified threshold" to "threshold set before grading".
  - Line 23: "All 17 amendments (five incorporated into version 1.0) and the known deviations are listed …".
  - Add a Supplementary Table 1 row for the GRADE framework.

### M9. Deviations missing from Supplementary Table 1, which the text says is complete
- **Criteria:** 3, 15; PRISMA 24c, 8, 9.
- **Location:** `05_methods.tex:23-25`; `si_amendments_en.csv`.
- **Problem:** each of the following departs from protocol v1.0 or plan v2.1 and is absent from Supplementary Table 1. Some are also absent from the Methods.
  1. **Investigator spot checks** (about 10% per stage; A-001, D-002, protocol 11b). Samples were drawn (171 at S1, 255 at S2/S2b; E-024, E-026, E-029) but not judged ("待用户判定", awaiting the investigator). The Methods do not mention spot checks. Only the Discussion does (`04_discussion.tex:61`).
  2. **Author contact** (protocol 11c: 21-day window). "authors were not contacted" (`05_methods.tex:112`). D-041 covers full-text retrieval, not missing data.
  3. **Full-text calibration on 12 records** (\CalibSThreeN), against "≥50 条 + ≥10 条困难样本" (at least 50 random plus 10 hard records; plan §6.2). The supplementary arm was not recalibrated (D-039).
  4. **Other protocol sources not used:** backward and forward citation tracking of included studies, searches of included authors' other work, Google Scholar top 200 and DBLP (protocol §9 table). The Methods name SinoMed, DBLP and Google Scholar without a reason (`05_methods.tex:67-68`). DBLP is free, so "could not be searched" needs a reason.
  5. **Scope of D-016.** Beyond adjudicating disagreements, the execution agent also passed gate ②, released S3 calibration, wrote C-2 to C-4, decided the G1 P4 ruling (0.16 → 0.24), wrote rules A-R1 to A-R15 and set the COI handling. D-016 itself requires the paper to say so: "最终手稿必须在条目 23c 与 26 中如实写明" (the final manuscript must state this truthfully under items 23c and 26). Methods `05_methods.tex:92-95` and the Supplementary Table 1 row mention arbitration only.
  6. **Risk-of-bias instrument changes after ratings were seen.** Versions v3.1–v3.4 (`protocol/rob_instrument_v3_2…v3_4.md`) and rulings D-023 to D-037 came after ratings were seen, and some changed ratings (D-027: ST009 and ST029, D1 low → high). Only AM-11 is reported.
  7. **Decision IDs cited but not locatable:** D-017 (`05_methods.tex:110`) and D-021 (`05_methods.tex:124`) are cited in the Methods but appear nowhere in the submission (criterion 3). Either add them to Supplementary Table 1 or drop the IDs.
  8. **Numbering gap:** A-008 is missing from both `amendments.csv` and Supplementary Table 1. Add a note ("A-008 not used") so readers do not suspect a deleted amendment.
- **Fix:**
  - Add rows to `si_amendments_en.csv` for items 1–6 (each one line).
  - Add one Methods sentence to Selection process: "The investigator's planned spot checks of about 10% of exclusions at each stage were sampled but had not been judged at the time of writing." Then delete the clause in `04_discussion.tex:60-61`, which leaves the space unchanged.
  - Change `05_methods.tex:93-94` to: "…in practice an AI execution agent applied the rules, and also took the gate and calibration decisions that the protocol assigns to the investigator, under the investigator's authorisation (decision D-016)…".

### M10. PRISMA items 24b, 16b and 13b are not reported or are mislocated in Supplementary Table 6
- **Criteria:** 2, 3; PRISMA 24b, 16b, 13b.
- **Location:** `supplementary.tex:755, 740, 732` (generated by `build_supplementary.py`); `05_methods.tex:17-22`; `06_declarations.tex:8-11`.
- **Problem:**
  - **24b** ("Indicate where the review protocol can be accessed"): the Methods give the tag, commit and SHA-256 but no access location. The Data availability statement lists logs but not the protocol.
  - **16b** is labelled "Studies excluded from synthesis" and points to Supplementary Table 2, which lists included studies not in the primary analysis. PRISMA 16b asks for studies that appear to meet the criteria but were excluded, with reasons. The plan requires this explicitly: "X1–X6 中判为'看似合格却被排除'的研究须逐篇引用并说明理由（PRISMA 条目 16b）" (studies excluded under X1–X6 that appear eligible must each be cited with the reason; plan §6.3). No such list exists. Candidates are full-text decision disagreements settled as exclusions, A-R1/A-R13 cases such as Med-PaLM 2 (R00942/R03049), and the second COI record R02860.
  - **13b** points to "Synthesis, paragraph 2", which has no data-preparation content. Tie-set reduction, missing-value handling and derived R are in "Data collection and data items", paragraphs 1–3.
- **Fix:**
  - 24b: Methods: "The protocol, amendment and decision logs are available at [OSF/repository DOI]". Add "protocol, screening and adjudication instructions, risk-of-bias instrument and GRADE framework" to Data availability.
  - 16b: add a short Supplementary Table of near-miss full-text exclusions (study, reason code, one-line reason), generated from `screening/S3/adjudicated.csv`. Relabel the 16b row "Excluded studies that appeared eligible".
  - 13b: point to "Methods: Data collection and data items, paragraphs 1–3".
  - 13c: optionally add "Methods: Synthesis" once a display sentence is added (O7).

### M11. Code and manuscript sources are ignored by git, so the reproducibility and code-availability claims cannot be met
- **Criteria:** 5; PRISMA 27.
- **Location:** repository `.gitignore:17, 19`; `06_declarations.tex:15-17`; `05_methods.tex:198-199`.
- **Problem:**
  - `git check-ignore -v` gives `.gitignore:17:lib/ analysis/lib/selection.py` and `.gitignore:19:parts/ paper/npj-Digital-Medicine/parts/05_methods.tex`. These come from the Python template's `lib/` and `parts/` lines.
  - The admission criteria (`selection.py`), the bootstrap and robustness rule (`estimators.py`) and the data loader (`dataset.py`) are therefore untracked. `git log` on `analysis/lib/estimators.py` returns nothing. The manuscript parts will not be committed either.
  - "Every number in the manuscript is generated from the analysis outputs by a script" and the Code availability statement cannot be honoured from the repository as it stands.
- **Fix:** add `!analysis/lib/` and `!paper/**/parts/` (or anchor the template lines as `/lib/` and `/parts/`), then commit. This is a repository fix, not a manuscript edit, but it must be done before deposit.

---

## Should-fix

### S1. Which summary statistic is primary
- **Criteria:** 7, 12.
- **Location:** `05_methods.tex:158-161, 178-179`; abstract; Table 4.
- **Problem:** the headline (abstract, Table 4, GRADE imprecision) is the median over comparisons with a cluster-bootstrap CI. The robustness criterion and Table 3 "Shift" use the median of study-level medians (`analysis/lib/estimators.py`, `robustness()`). The CI for the study-level median is computed only in the manuscript emitter (`emit_manuscript_numbers.py:715-727`), not in the analysis code, and the Methods do not describe it.
- **Fix:** one sentence: "The median over comparisons is the primary summary; the median of study-level medians, with an interval from the same study bootstrap, gives each study equal weight and is the quantity used to judge robustness." Move the study-level CI code into `analysis/`.

### S2. MID rationale
- **Criteria:** 2, 12.
- **Location:** `05_methods.tex:160-161`.
- **Problem:** the 2.0 pp MID drives the share-at-MID figures, the robustness verdicts, the GRADE imprecision and inconsistency rules, and the abstract's "exceeding the MID". The plan sets it as an interpretive convention ("解释阈值", interpretive threshold; plan §1.2) with no empirical anchor. The manuscript gives no rationale.
- **Fix:** "…the MID of 2.0 pp, an interpretive threshold set in the protocol without an empirical anchor."

### S3. State the pooling condition precisely
- **Criteria:** 2, 5.
- **Location:** `05_methods.tex:156-158`.
- **Problem:** "too few for the pre-specified pooling condition" is not checkable. The condition is per evaluation group: at least 5 matched comparisons with variance from at least 3 studies (plan §9.5). \VarEgsEligible = 0 is already generated.
- **Fix:** "…available for 76 of the 249 primary rows, and no evaluation group had five such comparisons from three studies, the protocol's condition for pooling."

### S4. Eligibility list lacks the comparator criterion
- **Criteria:** 2, 7.
- **Location:** `05_methods.tex:30-33` versus `:44` (code X6).
- **Problem:** exclusion code X6 ("no baseline or ablation", protocol EX3) has no matching eligibility criterion.
- **Fix:** add "(7) compared the system with a single-agent baseline or an internal ablation".

### S5. The empty S2 is a coding gap, not an absence of evidence
- **Criteria:** 12, 13.
- **Location:** `03_results.tex:144-146`; `04_discussion.tex:24-25`.
- **Problem:**
  - \RowsStrict = 0 of \RowsReconciled (3,285) reconciled rows are coded `strict`.
  - Meanwhile \BaseCotSelfConsistencyPct (12)% of primary comparisons have a CoT self-consistency baseline, and ST057's strongest single agent is "the highest-budget Solo arm, 6.0 calls per question".
  - Some evidence on equal-budget comparisons exists, but the coding never captured budget parity. "no primary comparison was coded as matched" is accurate but invites the reading that no such data exist.
- **Fix:** "…none was coded as strictly matched, although \BaseCotSelfConsistencyPct\% of comparisons used a self-consistency baseline; the coding did not record budget parity for them." Optionally report the median against self-consistency baselines as one descriptive figure (Supplementary Table 4).

### S6. Reconciliation coverage rule
- **Criteria:** 2, 12.
- **Location:** `05_methods.tex:112-113`.
- **Problem:**
  - "56 of the 134 … reconciled, including all 28 primary studies" does not say how the 56 were chosen. Readers will suspect the primary set depends on which studies were reconciled.
  - I checked that every one of the 33 studies placed in the primary analysis by either extraction agent was reconciled: the union of arm-level `primary_spec` studies minus the reconciled set is empty. This reassurance belongs in the text.
- **Fix:** "Every study that either extraction agent placed in the primary analysis was reconciled (33 studies, of which 28 met the criteria after reconciliation)."

### S7. Unverified peer-reviewed versions of preprint-only records
- **Criteria:** 15.
- **Location:** `03_results.tex:24-28`.
- **Problem:**
  - `screening/S3/preprint_published_check.csv` lists 18 preprint records with a possible peer-reviewed version: 15 conference and 3 journal versions, 14 with title similarity 1.0. They are unverified (D-040: "须逐条核实"; E-039: "须在核实 … 之后重跑主分析与 GRADE", the main analysis and GRADE must be rerun after verification).
  - Confirmed versions would enter the primary analysis. This is not said.
- **Fix:** add to Results line 28: "Possible peer-reviewed versions of 18 preprint-only records are being verified; confirmed versions will enter the primary analysis." Add it to the DraftStatusBox.

### S8. Results: "from the outset" versus protocol IN7
- **Criteria:** 7, 15.
- **Location:** `03_results.tex:26-28`.
- **Problem:** protocol IN7 admitted preprints whose evidence could not be replaced by published work. AM-09 records that this per-record judgement "从未做过" (was never made), and the code admitted only peer-reviewed rows. "the primary analysis has admitted only peer-reviewed studies from the outset" is true of the code, but it hides a pre-A-012 deviation from IN7.
- **Fix:** "…the analysis code admitted only peer-reviewed studies from the outset, so the protocol's case-by-case admission of irreplaceable preprints (criterion IN7) was never applied; A-012 formalised this." Add a Supplementary Table 1 row.

### S9. Citation search not reproducible
- **Criteria:** 5; PRISMA 7, PRISMA-S 5.
- **Location:** `05_methods.tex:61-63`; Supplementary Note 1.
- **Problem:** "publications citing the source papers of nine medical examination benchmarks" does not name the nine benchmarks or mention the filter. According to `search/formal/citation_search.py`:
  - the nine are MedQA, MedMCQA, PubMedQA, HEAD-QA, CMExam, MedBullets/JAMA Clinical Challenge, MedExQA, CMB and MedXpertQA;
  - MMLU was deliberately excluded, although MMLU medical subsets are a primary tier;
  - citing works were kept only when the title or abstract matched the multi-agent concept and the year was 2022 or later or unknown.
- **Fix:** add four lines to Supplementary Note 1 with the nine papers, the platform, the date and the filter. In Methods, add "(MMLU excluded; citing works filtered by the multi-agent concept)".

### S10. Variables used in subgroups are undefined in the main file
- **Criteria:** 2, 5; npj rule that all methods are in the main file.
- **Location:** `05_methods.tex:127-130`.
- **Problem:** "fifteen mechanism flags", "call budget" and "item difficulty" are not defined. Supplementary Table 4 shows eight mechanisms. Difficulty evidence levels L1–L4 (plan §3.5) and the budget bins B1–B4 appear nowhere.
- **Fix:** one clause each, e.g. "item difficulty (dataset labels, examinee statistics or pre-specified quantiles of independent baseline accuracy)". Change "fifteen" to the eight analysed, or list them in Supplementary Table 4.

### S11. Limitations missing from the Discussion
- **Criteria:** 15; PRISMA 23b, 23c.
- **Location:** `04_discussion.tex:58-72`.
- **Problem:** three limitations recorded in the project are missing.
  - (a) The supplementary arm's 15 included reports (8 peer-reviewed) are not in any analysis. The Results say so; the Discussion does not.
  - (b) The tier rule kept a well-reported study in which the multi-agent system lost, GuidelineGuard (ST038: multi-agent 0.850 against four same-backbone baselines 0.933–0.983), out of the primary estimate. AM-12 requires: "须在局限中写明：被层级规则排除的证据不是随机一批" (the limitations must state that the evidence excluded by the tier rule is not a random batch).
  - (c) Screening criteria were refined during screening (A-R1 was written after batches 1–3). The rules note says "必须如实报告" (must be reported truthfully; `screening/S3/adjudication_rules_v1.md`, A-R13 note).
- **Fix:** about 3 lines in paragraph 5: "Fifteen reports included from the December searches have not been extracted. The tier rule excluded from the primary estimate one of the best-reported studies, in which the multi-agent system was less accurate than all four matched baselines (S9 admits it). Screening rules were refined during screening and then re-applied to all records." Pay for it by cutting `04_discussion.tex:77-79` ("Only … released per-item predictions, which is why …"), which repeats `03_results.tex:193-195, 201`.

### S12. Competing interests omit a residual issue that D-014 requires
- **Criteria:** 15; PRISMA 26.
- **Location:** `06_declarations.tex:29-32`.
- **Problem:** D-014 records that disagreements on the investigator's own records are adjudicated by the investigator, "裁定独立性未隔离 —— 此点须在条目 26 中如实写明" (independence of adjudication not isolated; this must be stated under item 26). In addition, "stricter standard" (`05_methods.tex:144-145`) is not operationalised.
- **Fix:** "…Adjudication of this study was not separated from the investigator; its risk of bias was rated high whenever a critical domain was in doubt." Use whatever the stricter rule actually was.

### S13. Reviewer model change: recalibration and instances
- **Criteria:** 15; PRISMA 8.
- **Location:** `05_methods.tex:85-97`.
- **Problem:**
  - The change is stated consistently in Methods, Discussion and Supplementary Table 1. It is not stated that no recalibration followed, or that the lowest batch κ (\KappaSThreeBatchMin, 0.47, batch 17; E-042) comes from a batch after the change.
  - The supplementary arm ran each reviewer role as six parallel agent instances without recalibration (D-039).
  - The change is not recorded in `decision-log.md`. The preface of Supplementary Table 1 says deviations are "recorded in the decision log or the analysis code".
- **Fix:** "…changed for the last four full-text batches without recalibration (κ 0.47–1.00 in those batches)." Add a decision-log entry, which is a repository fix.

### S14. Data collection: whether all results were sought (PRISMA 10a)
- **Criteria:** 2.
- **Location:** `05_methods.tex:106-107`.
- **Fix:** add "…one row for every reported comparison of a multi-agent arm with a single-agent configuration, by backbone, evaluation group and condition (decision D-017)…". This also makes D-017 interpretable.

---

## Optional

- **O1.** The bootstrap seed (20260923) and 4,000 resamples were already in `analysis/main_analysis.py` at the `protocol-v1.0` commit `ce6139e` (`random.seed(20260923)`, `range(4000)`). The Methods could say "fixed in the analysis code at the protocol freeze" instead of only "not pre-registered". Separately, the comment in `analysis/lib/estimators.py:20` ("registered in the protocol") is false and should be corrected.
- **O2.** The pilot analysis seen before the freeze compared against the most accurate single agent (`analysis/pilot/README.md`). One clause in `05_methods.tex:20-22` ("…a provisional analysis of 13 studies against the most accurate single agent…") would make the S6 contrast's history transparent.
- **O3.** `analysis/lib/estimators.py` `cost_efficiency()` sets `out["RRB"] = R`. RRB is defined as ΔAcc/(100 − Acc_baseline) (plan §1.2). It is unused now but would be wrong if M3 leads to computing it.
- **O4.** For PRISMA 9 and 13d, name the layout-preserving conversion tool and the software (Python version, standard-library `statistics`/`random`).
- **O5.** The first reporting-bias measure (X2 exclusions among reports naming a benchmark) mixes task mismatch, such as MedQA used as a retrieval corpus, with selective non-reporting. It drives a GRADE −1, so it would help to note that it is an upper bound.
- **O6.** The protocol is internally inconsistent on the primary cost metric. Protocol §13 and plan §1.2 make calls primary; plan §3.6 orders USD, tokens, calls × context, calls. The manuscript follows §3.6 and should say so in a clause.
- **O7.** For PRISMA 13c, add one Methods sentence on displays: studies ordered by median gain in Table 1 and Fig. 2, with S6 overlaid.
- **O8.** Abstract (PRISMA-A): registration and funding are absent. Add the registration ID when available, within the 150 words.

---

## PRISMA 2020 item-by-item check against Supplementary Table 6

Legend: ✓ reported where stated; ~ partial (see finding); ✗ not reported or wrong location.

| Item | Supplementary Table 6 location | Status | Note |
|---|---|---|---|
| 1 Title | Title | ✓ | "A systematic review of …" |
| 2 Abstract | Abstract | ~ | M2: sources and dates misstated. O8: registration, risk-of-bias method and funding absent (150-word limit) |
| 3 Rationale | Intro ¶1–3 | ✓ | |
| 4 Objectives | Intro last ¶ | ~ | M3: aims differ from the registered main question without disclosure |
| 5 Eligibility | Methods: Eligibility | ~ | S4: comparator criterion missing. Tiers and evaluation groups ✓ |
| 6 Information sources | Methods: Information sources | ~ | Dates ✓. M1: OpenAlex move. M9.4: citation tracking of included studies, author searches, Google Scholar and DBLP not reported as deviations |
| 7 Search strategy | Methods + Supplementary Note 1 | ~ | Database strings ✓ (verbatim). S9: citation search filter and seeds missing. M1: sentinel claim |
| 8 Selection process | Methods: Selection | ~ | Reviewers, independence, κ ✓. Spot checks missing (M9.1). Full-text calibration size (M9.3). Recalibration (S13) |
| 9 Data collection | Methods: Data collection | ~ | Duplicate and independent ✓, no author contact ✓ (but a deviation, M9.2). Model names are a placeholder (accepted). Tool unnamed (O4) |
| 10a Outcomes | Methods: Data collection | ~ | ΔAcc and R ✓. "All results sought" (S14). Derived measures RRB/CEI/ICAR omitted (M3) |
| 10b Other variables | Methods: Data collection | ~ | Listed. Difficulty, budget and mechanism flags undefined (S10). Missing-data rule ✓ |
| 11 Risk of bias methods | Methods: Risk of bias | ~ | Domains, rule and calibration ✓. Changes v3.1–3.4 (M9.6). "Stricter standard" not operationalised (S12) |
| 12 Effect measures | Methods: Data collection; Synthesis | ✓ | MID rationale (S2) |
| 13a Eligibility for synthesis | Synthesis ¶1 | ~ | Contradiction on retrieval access (M6) |
| 13b Data preparation | Synthesis ¶2 | ✗ | Wrong location; content is in Data collection ¶1–3 (M10). Tie-set rule is a deviation (M7) |
| 13c Tabulation and display | Results: Tables 1–4, Figs 1–2 | ~ | No Methods description (O7) |
| 13d Synthesis methods | Synthesis ¶2 | ~ | Primary statistic ambiguous (S1). Pooling condition imprecise (S3). Software (O4) |
| 13e Heterogeneity | Synthesis ¶3 | ✓ | Descriptive subgroups. Tests not run (accepted) |
| 13f Sensitivity | Synthesis ¶4 | ~ | S6 comparator undefined (M4). S8 incomplete (M5) |
| 14 Reporting bias methods | Methods: Reporting bias and certainty | ✓ | O5 |
| 15 Certainty methods | Methods: Reporting bias and certainty | ~ | "Fixed before the analysis" not verifiable (M8) |
| 16a Study selection | Results: Study selection; Fig. 1 | ✓ | Flow arithmetic checks out: 8654 − 3631 = 5023; 5023 − 1708 = 3315; 3315 − 2544 = 771; 771 − 113 = 658 = 548 + 110; 548 − 412 = 136; exclusions 250 + 153 + 5 + 3 + 1 = 412 |
| 16b Excluded studies that appear eligible | Results; Supplementary Table 2 | ✗ | Mislabelled; no near-miss list (M10) |
| 17 Study characteristics | Results; Table 1 | ✓ | |
| 18 Risk of bias in studies | Results; Table 2; Supplementary Table 3 | ✓ | 17 + 11 + 0 = 28 ✓ |
| 19 Individual studies | Table 1; Fig. 2; Supplementary Table 5 | ✓ | No precision per study (unavailable; stated) |
| 20a Syntheses: characteristics | Results: Characteristics | ✓ | |
| 20b Syntheses: results | Results: Accuracy gain; Comparator | ✓ | M4 caveat |
| 20c Syntheses: heterogeneity | Results; Supplementary Table 4 | ✓ | |
| 20d Syntheses: sensitivity | Results: Sensitivity; Table 3 | ~ | M5, M6 |
| 21 Reporting biases | Results: Reporting practice | ~ | M5 (4 preprint studies) |
| 22 Certainty | Results: Certainty; Table 4 | ✓ | 1 + 1 + 1 + 0 + 2 = 5 levels, from Moderate to Very Low ✓. M8 wording |
| 23a Interpretation | Discussion ¶1–3 | ✓ | Paragraph mapping verified (6 paragraphs) |
| 23b Limitations of evidence | Discussion ¶4 | ~ | S11b |
| 23c Limitations of process | Discussion ¶5 | ~ | S11a, S11c; D-016 scope (M9.5) |
| 23d Implications | Discussion ¶6 | ✓ | |
| 24a Registration | Methods: Protocol | ~ | Placeholder (accepted state) |
| 24b Protocol | Methods: Protocol | ✗ | Access location absent (M10) |
| 24c Amendments | Methods; Supplementary Table 1 | ~ | Incomplete (M7, M8, M9, M3, S8) |
| 25 Support | Acknowledgements | ~ | Placeholder (accepted) |
| 26 Competing interests | Competing interests | ~ | S12 |
| 27 Data, code, materials | Data and Code availability | ✗ | Placeholders accepted. M11: code and parts are untracked. Protocol and instruments not listed (M10) |

## Consistency of the stated limitations across sections

| Limitation | Methods | Results | Discussion | Supplementary Table 1 | Verdict |
|---|---|---|---|---|---|
| AI reviewers (A-001) | ✓ 05:82-84, 106, 141 | – | ✓ 04:58-63 | ✓ A-001 | Consistent; spot-check status missing in Methods and Supplementary Table 1 (M9.1) |
| D-016 | ✓ 05:92-95 (arbitration only) | – | ✓ 04:59-61 | ✓ | Consistent but narrower than D-016 itself (M9.5) |
| A-012 post hoc | ✓ 05:24-25, 34 | ✓ 03:25-28 | ✓ 04:53-56, 68 | ✓ "Yes (provisional results)" | Consistent; IN7 nuance (S8); S8 basis (M5) |
| D-041 stopping rule | ✓ 05:100-102 | ✓ 03:15 | ✓ 04:69-70 | ✓ (outcome seen: Yes) | Consistent; Methods could add "adopted on 16 December 2026, after results" |
| Reviewer model change | ✓ 05:96-97 | – | ✓ 04:65-66 | ✓ batches 17–20 | Consistent; recalibration not mentioned (S13) |
| Retrieval-access condition | ✗ self-contradictory 05:152 vs 05:154 | silent | silent | ✓ | M6 |
| S4 filter | ✓ 05:179-181 | ✓ 03:146-148, Table 3 note a | – | ✓ | Consistent |
| Empty S2 | listed as run | ✓ 03:144-146 | ✓ 04:24-25 | – | Consistent; interpretation (S5) |
| Retrospective registration and pilot before freeze | ✓ 05:20-22 | – | ✓ 04:66-68 | ✓ A-002 | Consistent |

## Page budget

The must-fix and should-fix additions come to about 14–16 lines of main text. They can be paid for by these cuts:

| Cut | Lines saved |
|---|---|
| `03_results.tex:131-133` (superseded by M4) | ~2 |
| `04_discussion.tex:47-50`, repeated reporting figures (keep "so within-study sampling error could not be propagated …") | ~2 |
| `04_discussion.tex:60-61` spot-check clause (moved to Methods) | ~1 |
| `04_discussion.tex:77-79`, repeat of Results | ~2 |
| `02_introduction.tex:25-28`, MedAgentBoard/MedicalAgentsBench contrast (repeated in `04_discussion.tex:31-37`); keep one sentence in the Introduction | ~3 |
| `05_methods.tex:134-135`: shorten the RoB 2/ROBINS-I sentence to "Existing tools assume human participants, so we used …" | ~1 |
| `03_results.tex:199-201`: compress the reporting-practice list into Table 1 or Supplementary Table 2 columns | ~2–3 |

Supplementary Table 1 rows, the near-miss table and the citation-search details go to the Supplementary Information and cost no main-text space.
