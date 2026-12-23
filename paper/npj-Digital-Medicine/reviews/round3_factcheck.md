# Round 3 fact-check: data chain, reproducibility, consistency, accuracy (criteria 5, 7, 11)

**Verdict (5 lines)**
1. The data chain reproduces. Re-running `emit_manuscript_numbers.py` and `build_supplementary.py` in a scratch copy of the repository gives byte-identical `numbers*.tex`, both manifests, `tab_primary_studies.tex`, `si_primary_comparisons.csv`, the Fig. 2 files and `supplementary.tex`. `main.pdf` (20 pp.) matches the macros, and neither log has an undefined reference.
2. Almost every macro value matches its source, and the flow, tie-set, benchmark, RoB-domain, GRADE and S6 arithmetic all add up.
3. Five must-fix problems: S8, S9 and the preprint gap use only the 56 reconciled studies, which the text never says; the call ratio "4.00" comes mostly from one study whose ratios we derived ourselves; the whole-review RoB counts cover 133 studies, not 134; one Table 4 threshold misstates the pre-specified rule; and decision or log IDs are cited that the submission never defines.
4. Most of the remaining findings are wording that does not match what a number measures ("peer-reviewed", "closed-source", "every study reconciled", "exportable", "single value rather than one per benchmark", S1/S3 scope), plus gaps in how faithfully Supplementary Table 1 reports the amendment log.
5. I recomputed every hand-typed fact I could trace to protocol/, analysis/, extraction/, screening/ or search/. Only the reviewer-model change for batches 17–20 has no record in any of them.

Method: I set up a scratch repository root in the session scratchpad. `analysis/` and the paper folder are copies; screening/, search/, protocol/, extraction/ and design/ are symlinks (read only). There I re-ran both generators and diffed their output against the folder. I recomputed the key values with `analysis/lib` (`load_reconciled`, `load_rows`, `primary_spec*`) and read every cited source file. I edited no manuscript file.

---

## Must-fix

### F1. S8, S9 and the published-vs-preprint gap use only the 56 reconciled studies, and the text does not say so (criteria 5, 11, 15)
- **Location:** `parts/03_results.tex:25-27` ("Studies available only as preprints … enter only sensitivity analysis S8"), `:142-143`, `:169-170` (Table 3, rows S8 and S9), `:204-206`; `parts/04_discussion.tex:53-56`; `parts/05_methods.tex:112-113`, `:176-177`; `main.tex:42-44` (draft box).
- **Evidence:**
  - `lib.dataset.load_reconciled()` reads only `extraction/v2/reconciled/ST*.csv` (56 studies). `main_analysis.py` computes S8 and S9 on those rows. Its own comment says that "on the full two-arm data it doubles the study count while on a partial reconciled subset it may change nothing".
  - Recomputed with `primary_spec_ignoring_pubstatus`:
    - Reconciled data: 32 studies, i.e. 4 preprint-only studies are added.
    - Unreconciled arm data: 56 studies (E-A) and 57 (E-B). Of these, **23 (E-A) and 26 (E-B) are not reconciled** and so are absent from S8.
    - AM-09 reports the same arm-level result: k 28→56.
  - S9 (`primary_spec_all_tiers`) has the same problem: 5 (E-A) and 6 (E-B) eligible studies are unreconciled and absent.
  - Effect on the text: "\PreprintSSixK (4) studies", the gap of +4.70 vs +0.15 pp (\GradePubGap 4.55), "admitting preprints lowered the primary median to +4.00" and the second publication-bias downgrade all rest on 4 of roughly 25–30 eligible preprint-only studies. The direction agrees with the arm-level measure in AM-09 (+5.80 vs +1.00), so the downgrade itself stands.
  - Methods says only "\Reconciled of the \StudiesTotal included studies had been reconciled, including all \MainK primary studies". The draft box does not list reconciliation as unfinished.
- **Fix:**
  - Methods, after `:113`, add: "Sensitivity analyses S8 and S9 and the comparison of peer-reviewed with preprint-only studies use reconciled studies only; at the time of writing 23–26 further preprint-only studies and 5–6 further studies with secondary-tier groups met their criteria in the unreconciled extraction and are not yet included."
  - Results `:26`: "and enter only sensitivity analysis S8 (at present the \PreprintSSixK of them that have been reconciled)".
  - Add "reconciliation of \the-remaining studies (S8, S9)" to the draft box.
  - To pay for it, cut "the flow counts do not yet reflect this amendment, but" (`:26-27`); the draft box and the Fig. 1 caption already say this.

### F2. The call ratio "median 4.00" mostly reflects one study whose ratios we derived ourselves (criteria 7, 11)
- **Location:** `parts/04_discussion.tex:25-27` ("multi-agent systems used a median of \RCallsMedian times as many calls"); `parts/03_results.tex:183-186`; Table 1 R column (`tables/tab_primary_studies.tex:14`, ST005 "5.00").
- **Evidence:**
  - \RCallsMedian = 4.00 is the median over 33 rows. 19 of those rows are ST005, and they are exactly the \RowsRDerived = 19 rows with `cost_source = derived-from-architecture`.
  - Per-study medians in Table 1: ST079 1.20, ST057 1.55, ST062 1.60, ST005 5.00. Their median is **1.58**.
  - For tokens the row median is 1.16 while the study medians are 0.94 and 12.27. So a reader comparing the text with Table 1 cannot reconcile the figures.
  - Table 1 does not mark ST005's R as derived.
- **Fix:**
  - Discussion: "Where a call ratio could be computed (\StudRCalls studies), study-level medians ranged from 1.20 to 5.00; the largest came from the one study whose ratios we derived from its architecture." Alternatively, emit a study-median macro.
  - Results `:185-186`: add "(…median over rows, dominated by that study)".
  - Table 1: add footnote $^{c}$ "derived by us from the architecture" on ST005's R.

### F3. Whole-review RoB counts cover 133 studies, but the text says 134 (criteria 7, 11)
- **Location:** `parts/03_results.tex:75-76`.
- **Evidence:**
  - The text reads "Of the \StudiesTotal (134) included main-arm studies, \RobAllHigh (79) … \RobAllSome (52) … \RobAllLow (2)". These sum to 133.
  - `protocol/rob_final_batch*.csv` rates 134 IDs, including **ST131**. ST131 is the retired ID of R04866, which `screening/S3/study_groups.csv:131` now groups into **ST080**. ST080 itself has no rating.
  - \RoBHigh = 80 in `numbers.tex` still counts ST131. Round 2 (§2.5) recorded "+1 unrated", but the 20-page rewrite dropped that clause.
- **Fix:** Either re-key ST131's rating to ST080 in the RoB files and regenerate, or write "Of the 133 rated main-arm studies (one study, ST080, awaits re-keying of its rating), …".

### F4. Table 4 misstates the pre-specified inconsistency rule (criterion 11)
- **Location:** `parts/03_results.tex:228`. The row reads "≥25% of studies with a negative median, or interquartile range >3 MIDs (−1 each)".
- **Evidence:** `protocol/grade_framework_v1.md` §2 says the two conditions are "与上条取最多 −1，不叠加" (at most −1 together, not additive). It gives −2 only when "为负占比 ≥ 40% **且** IQR > 3 × MID". The observed −1 is unaffected, but the caption claims each row gives "the pre-specified threshold".
- **Fix:** "≥25% of studies with a negative median or interquartile range >3 MIDs (−1; −2 if ≥40% negative and IQR >3 MIDs)".

### F5. Decision and log IDs cited that do not resolve in the submission (criterion 3, with 5)
- **Location and evidence:**
  - `parts/05_methods.tex:110`: "decision D-017". Not in the main text or SI.
  - `parts/05_methods.tex:124`: "decision D-021". Not in the main text or SI.
  - `supplementary.tex:14`: "(execution log E-029)".
  - `supplementary.tex` (Supplementary Table 1 caption): "\texttt{protocol/amendments.csv} … decision log".
  - Supplementary Tables 2, 3 and 5 cite repository paths such as `screening/S3/study_groups.csv`, `analysis/outputs/exclusion_decomposition.csv` and `protocol/rob_final_batch01--03.csv`.
  - D-016 and D-041 do resolve, through the deviation rows of Supplementary Table 1. A-005, A-011, A-012 and AM-11 also resolve.
- **Fix:**
  - Delete "(decision D-017)" and "(decision D-021)". The sentences already state the rule.
  - Replace "(execution log E-029)" with "(project log, deposited with the data)". Do the same for repository paths: name them once in Data availability as "the deposited repository", or keep them but say they refer to the deposit.

---

## Should-fix

### F6. "peer-reviewed studies" overstates what was verified (criteria 7, 11)
- **Location:** `parts/01_title_abstract.tex:19`; `parts/04_discussion.tex:9`.
- **Evidence:** "\MainK peer-reviewed studies contributed…" and "Across \MainK peer-reviewed studies…". But Results `:50`, Table 1 note $a$ and Fig. 1 (`prisma_flow.tex:63`) say a peer-reviewed venue is unconfirmed for \StudPubUnverified = 3 studies (ST079, ST115, ST129; `refs_included_meta.json`, `pub_verified=False`). Fig. 1 already says "recorded as peer-reviewed".
- **Fix:** Use "\MainK studies recorded as peer-reviewed" in both places.

### F7. The abstract's search scope and dates do not describe the analysed evidence (criterion 11)
- **Location:** `parts/01_title_abstract.tex:16-17`: "We searched eleven databases … (2022 to December 2026)".
- **Evidence:**
  - Twelve sources were searched; Cochrane CENTRAL returned 56 records that could not be exported (`search/search-log.csv`, cochrane_supplement_20261206T1230).
  - Only the seven sources searched on 25 September 2026, plus the citation search, feed the analyses. The December searches (supplementary arm) "do not enter the analyses below" (`03_results.tex:22`).
- **Fix:** "We searched twelve databases (one could not be exported) and the citations of benchmark papers; the analyses use the searches of September 2026 (records from 2022)". Alternatively, keep "eleven" with "(eleven exported)". This adds about 8 words; it can be paid for by cutting "AI agents screened and extracted in duplicate" to "AI agents screened and extracted".

### F8. "every study was reconciled" contradicts 56 of 134 (criteria 7, 11)
- **Location:** `parts/04_discussion.tex:63-65`.
- **Evidence:** "which is why every study was reconciled against its source text before analysis", against `05_methods.tex:112-113` (\Reconciled = 56 of \StudiesTotal = 134). Also, `extraction/reconciliation_brief.md` gives the reason for reconciliation as the 45.9% row-formation discrepancy, not the arm medians.
- **Fix:** "…which is why every study in the analyses was reconciled against its source text".

### F9. S1 and S3 remove rows within the scope of a high rating; Table 2 counts whole studies (criterion 7)
- **Location:** `parts/03_results.tex:140-141`, `:162`, `:164`; `05_methods.tex:172-173`.
- **Evidence:**
  - Table 2 reports D1 high in 8 primary studies and D5 high in 9. Yet S1 has k = 25 and S3 has k = 20.
  - The reason: `D{n}_scope` in `rob_final_batch*.csv` restricts a high rating to some arms, groups or conditions (D-023).
  - For D1 only ST065, ST056 and ST090 have scope `study`. ST104's D1 high applies to GPQA and AIME groups that are outside the review.
  - Without an explanation, Table 2 and Table 3 look inconsistent.
- **Fix:** Methods `:173`: "(rows within the scope of the high rating; a study rated high may be high for some arms or groups only)". Shorten the Table 3 labels to "Exclude rows rated high, D1" and "… D5".

### F10. "a single study-level value rather than one per benchmark" misdescribes \StudStrongestSingle (criterion 11)
- **Location:** `parts/03_results.tex:131-133`.
- **Evidence:** The macro counts studies with one distinct `acc_strongest` value across all their comparisons (`emit_manuscript_numbers.py:755`). Of the 13 studies, 11 use a single benchmark family (for example ST044, ST062 and ST099, with 1–2 rows each), so one value is expected. Only ST008 and ST041 span several benchmarks, and those two are already \StudStrongestCopied.
- **Fix:** Delete the sentence (it saves 2 lines). Otherwise write "in \StudStrongestSingle of the \StudStrongest studies a single value was recorded for all comparisons, as expected when a study uses one benchmark".

### F11. Fig. 2 caption: "no more accurate than … so that the two estimates coincide" (criterion 11)
- **Location:** `figures/per_study_fig.tex:44-45`.
- **Evidence:** \SSixEqualStudies counts studies whose S6 median equals the primary median, meaning the most accurate single agent is the matched baseline. When the recorded value is less accurate (ST008, ST041), S6 is higher, not equal. Results `:120-121` words this correctly.
- **Fix:** "In \SSixEqualStudies studies the most accurate single agent is the protocol-matched baseline itself, so the two estimates coincide."

### F12. SB6 is "closed-source or undisclosed", not "closed-source" (criterion 7)
- **Location:** `parts/03_results.tex:44-45`.
- **Evidence:** "Systems built on closed-source models accounted for \SubgScaleSixN" against the Table 1 and Supplementary Table 4 definition "SB6 closed-source or undisclosed".
- **Fix:** "built on closed-source or undisclosed models".

### F13. Sentinel recall in the main arm is 11 of 12; the twelfth was found only by OpenAlex (criteria 7, 11)
- **Location:** `parts/05_methods.tex:74-76`.
- **Evidence:** `search/sentinel-recall_v3.csv`: SN12 is retrieved only by OpenAlex, and D-013 says "SN12（CAMEC）由 OpenAlex 检出". OpenAlex is part of the supplementary arm in this manuscript. \SentinelMainRetrieved = 12 counts `retrieved_any`. Also, \SentinelN's manifest source names the supplementary `summary.json`, not the sentinel list.
- **Fix:** "it retrieved all \SentinelN, one only through OpenAlex". In the generator, take \SentinelN from `search/sentinel-recall_v3.csv`.

### F14. Scopus "of 2,734 exportable" is wrong (criterion 11)
- **Location:** `parts/05_methods.tex:64`.
- **Evidence:** `search-log.csv` (scopus_supplement_20261206T1215) says "export 12 short of display … dropped by the platform"; E-029 says "平台少导出 12 条". 2,734 is the number of hits shown, not the number exportable.
- **Fix:** "Scopus (\SuppScopusExported of \SuppScopusReported hits; the platform dropped 12 on export)".

### F15. Supplementary Table 1 is not a faithful summary of `protocol/amendments.csv` on four points (criteria 11, 15)
- **Location:** `si_amendments_en.csv`; `parts/05_methods.tex:23-24`.
- **Evidence:**
  - (a) Methods says the table gives each amendment's "date, reason and whether outcome data had been seen". The table has no reason column; for most rows (A-007, AM-09, AM-12, A-011, A-012) the CSV `reason` field is absent from the table.
  - (b) AM-08's "seen" cell reads "Extraction data seen". The CSV records a directional check on ΔAcc ("可恢复的 145 行中位 ΔAcc 为 +1.42 pp…"), so outcome data were seen.
  - (c) AM-12 reads "Yes (extraction-arm estimates)". The CSV quotes the primary estimate ("primary 层 +4.88 pp（CI [+3.00, +6.30], k=28）").
  - (d) The D-016 deviation is dated "2026-09-25 onwards". D-016 is dated 2026-10-02 (it covers decisions from D-013, 2026-10-01).
  - Also, the ID gap at A-008 is unexplained. `design/steps.md:61,134` reserves A-008 for an unregistered post-freeze edit of `search/sentinel.md` (identifiers added, the 12 papers unchanged).
- **Fix:**
  - Methods: "with their date, a summary of the change and whether outcome data had been seen".
  - AM-08: "Yes (ΔAcc of recoded rows checked for direction)".
  - AM-12: "Yes (primary estimate)".
  - D-016 row: "2026-10-02".
  - Add a deviation row: "2026-09/10 — sentinel list file edited after the freeze (identifiers added; the 12 papers unchanged); A-008 reserved but not entered."

### F16. Deviations from the plan or framework that are missing from Supplementary Table 1 (criteria 15, 5)
- **Evidence and location:**
  - (a) Tie-breaking: plan §7.3 (`design/plan.md:335`) ends the baseline hierarchy with "⑤ `cond_id` 升序" (cond_id ascending). The analysis instead keeps tie sets and takes their median (D-018, D-020; `05_methods.tex:126-127`).
  - (b) Cost grading: `grade_framework_v1.md` requires R to be graded separately, with an extra −1 when derived rows exceed 50%. The text says "The cost ratio was not graded" (`03_results.tex:214-215`).
  - (c) Supplementary search methods: `protocol_v1.0.md:76` lists backward citation tracking, other work by included authors, and the first 200 Google Scholar results. Only Google Scholar is reported as not done (`05_methods.tex:67-68`).
- **Fix:** Add one deviation row each for (a) and (b), and add backward citation and author searches to the not-done sentence at `05_methods.tex:67-68`. About 3 table lines in the SI; nothing is added to the main text.

### F17. SinoMed was not "named in the protocol" as a source (criterion 11)
- **Location:** `parts/05_methods.tex:67-68`.
- **Evidence:** `protocol_v1.0.md:78` lists SinoMed under "未检索" (not searched). DBLP (`:71`) and Google Scholar (`:76`) are the sources it names.
- **Fix:** "DBLP and Google Scholar, named in the protocol, and SinoMed could not be searched."

### F18. "Missing values … never inferred" contradicts the derived cost ratios (criterion 7)
- **Location:** `parts/05_methods.tex:111-112` against `:119-120` and Results `:185-186`.
- **Evidence:** ST005's call ratios (19 rows) were derived from the architecture.
- **Fix:** "Missing values were recorded as not reported and not imputed (cost ratios derived from a described architecture were flagged); authors were not contacted."

### F19. "allowed a call-based cost ratio" (criterion 11)
- **Location:** `parts/01_title_abstract.tex:23`; `parts/04_discussion.tex:25-26`.
- **Evidence:** R takes the first metric available for both arms, in the order US\$, tokens, calls. A study with cost in US\$ is counted under US\$ even if it also reports calls; ST059, ST063 and ST074 have `n_calls_per_q` filled. So "only 4 allowed" a call ratio is not established. What is established is that R was expressed in calls for 4 studies.
- **Fix:** Abstract: "A cost ratio could be computed for only \StudR studies, in three different units." Discussion: "only \StudRCalls studies had a cost ratio expressed in calls".

### F20. The reviewer-model change for batches 17–20 has no repository record (criterion 5)
- **Location:** `parts/05_methods.tex:96-97`; `parts/04_discussion.tex:65-66`; Supplementary Table 1 deviation dated 2026-12-14.
- **Evidence:** E-042 (`protocol/execution-log.md:557-568`) describes batches 17–20 in detail but not the model, and nothing in protocol/, screening/S3/ or the decision log mentions a model change. The statement is plausible and honest, but it cannot be reproduced from the repository.
- **Fix:** Add an execution-log entry (which models were used, which batches, and the date) before deposit.

### F21. Table 1 and Fig. 2 name the authors of ST048 differently (criterion 7)
- **Location:** `tables/tab_primary_studies.tex:16`, "Sweekar and Sagar Sudhakara (2026)", against `per_study_tikz.tex`, "ST048 Sudhakara 2026".
- **Evidence:** `refs_included.bib:101` gives "Sudhakara, Sweekar and Sudhakara, Sagar". The two-author branch of the generator prints a given name.
- **Fix:** The generator should print "Sudhakara and Sudhakara (2026)".

### F22. The Supplementary Information list misdescribes Supplementary Table 2 (criterion 7)
- **Location:** `main.tex:74-75`, "included studies not in the primary analysis".
- **Evidence:** Supplementary Table 2 lists all 134 included studies with their status, 28 of them "Primary analysis".
- **Fix:** "included studies and their status in the primary analysis".

---

## Optional

- **O1** (criterion 5). The paper folder, including both generators and `si_amendments_en.csv`, is untracked in git (`?? paper/npj-Digital-Medicine/`). D-041 and E-043 are uncommitted edits, and `screening/S3/x10_register.csv` is untracked. Commit them before deposit. The generators do not read these uncommitted inputs.
- **O2** (criterion 7). `03_results.tex:142`, "admitting secondary-tier benchmarks (S9)". Table 3 and Methods say "secondary-tier and evidence-map". Use the same words in all three places.
- **O3** (criterion 5). `03_results.tex:142` writes "at most \SensOneShiftAbs". This is correct now (S1, S3, S7 and S9 are all +0.13), but it is fragile. Emit a max-of-four macro instead.
- **O4** (criterion 11). `03_results.tex:229`, "evidence-map comparisons >25%; observed \GradeEvidenceMapPct%". The 12% is computed over all reconciled rows of all tiers (`grade.py:71-73`), not over the primary set, which contains no evidence-map rows. Add "(of all extracted comparisons)".
- **O5** (criterion 11). `05_methods.tex:156-157`, "too few for the pre-specified pooling condition". More exactly: no evaluation group had ≥5 comparisons with a variance from ≥3 studies (\VarEgsEligible = 0; `plan.md:402`).
- **O6** (criterion 11). `05_methods.tex:154`, retrieval-access condition "coded but not applied". The text could give its size: applied, it would remove \RowsRagToolNoAccess = 7 rows from \StudRagToolNoAccess = 1 study.
- **O7** (criterion 7). `03_results.tex:21`, "added \BacklogRecords records not in the main pool". 42 of them are near-duplicates that kept the main-pool decision (Fig. 1). Write "\BacklogScreened new records".
- **O8** (criterion 11). Discussion `:69`, "\FlowNotRetrieved main-arm reports could not be retrieved". 46 main-pool records are still `pending_manual` in `x10_register.csv` (D-041). Write "had not been retrieved at the time of writing".
- **O9** (criterion 5). `numbers.tex:3` still says "traced in analysis/outputs/numbers_manifest.json", and `figures/prisma_flow.tex:2` says "Included from parts/06_results.tex". Both are stale comments.
- **O10** (criterion 7). MedAgentBoard (ST063) is said to compare against "the best single-LLM configuration" (`02_introduction.tex:25-27`, `04_discussion.tex:32-33`), yet our extraction records no most accurate single agent for it (dropped from S6). Worth one check of `extraction/v2/reconciled/ST063.csv`.
- **O11** (criterion 7). Citation search: "nine medical examination benchmarks" (`05_methods.tex:62`). The nine (`search-log.csv` notes) include PubMedQA, which is not an examination benchmark. Write "nine medical question-answering benchmarks".

---

## Verified as correct (no action)

- **Flow, main arm:**
  - Identification: 8,654 = 7,996 (the seven sources sum: 1,131 + 1,113 + 1,019 + 3,182 + 501 + 558 + 492) + 658.
  - Screening: −3,631 → 5,023; −1,708 → 3,315; −2,544 → 771.
  - Retrieval and decisions: −113 → 658 = 548 settled + 110 pending; 548 = 412 excluded + 136 included.
  - Exclusion reasons: 250 + 153 + 5 + 3 + 1 = 412.
  - Disagreements: 24 = 21 settled + 3 pending (all 3 pending are in batches 17–20).
  - Calibration: κ 0.81, 0.90 and 1.00 on 60, 60 and 12 records; per-batch κ 0.47 (batch 17) to 1.00.
- **Flow, supplementary arm:** 11,540 = 5,568 + 5,972; 5,972 = 1,574 + 2,722 + 1,676; −8,700 → 2,840; 2,798 + 42; −1,015 → 1,783; −1,476 → 307; −131 → 176 = 170 + 6; 155 + 15 = 170; 76 + 40 + 31 + 1 + 1 + 6 = 155.
- **Comparisons and study decomposition:**
  - 249 − 74 + 20 = 195; MedQA, MMLU-med and MedMCQA comparisons 127 + 35 + 33 = 195; studies per benchmark (23, 7, 7) match Table 1; Table 1 n sums to 195.
  - Scale bands and agent bins each sum to 195.
  - 81/249 = 33%; 70/249 = 28%; 149/249 = 60%.
  - Studies: 28 + 3 + 103 = 134; gates 67 + 19 + 6 + 2 + 4 + 1 + 4 = 103. Supplementary Table 2 status counts match.
- **RoB:** Domain counts in Table 2 match Supplementary Table 3 row by row. Overall RoB in Table 1 matches Supplementary Table 3. The overall rule (any critical high → high) holds for all 28 primary studies.
- **Primary and S6 results:**
  - Primary: 24 + 4 = 28 study medians; 163 + 30 + 2 = 195 comparisons.
  - Shifts and widths: 4.88 − 2.49 = 2.39; IQR width 7.81; CI width 3.30.
  - S6: 16 lower + 8 equal + 2 higher = 26; 9 negative S6 medians in Table 1; 195 − 12 (ST057) − 3 (ST063) = 180.
  - Seed-spread and S4-corrected values recomputed.
- **GRADE:** 1 + 1 + 1 + 0 + 2 = 5 levels (`grade_reconciled.json`); 52/298 = 17.4%; 81/431 = 18.8%; 4.70 − 0.15 = 4.55.
- **Hand-typed facts confirmed against their sources:**
  - Protocol freeze 25 Sep 2026, commit `ce6139e`, tag `protocol-v1.0` (git; E-004 says "此后执行的所有检索都晚于该锚点", i.e. all searches ran after the freeze).
  - Pilot of 20–23 Sep with PubMed and arXiv and 13 studies (D-006, execution log).
  - 13 + 3 adjudication rules (`adjudication_rules_v1.md`: A-R1…A-R13 before the list; A-R14–A-R16 "裁定阶段新增", i.e. added during adjudication).
  - 45.9% and 97% (`reconciliation_brief.md`, 14/469); 64% (AM-11).
  - Bootstrap ITERATIONS = 4000 (`lib/estimators.py:21`).
  - 12 sentinels (D-008); nine benchmarks in the citation search.
  - κ ≥ 0.70 (`protocol_v1.0.md:95`); MID 2.0 (`plan.md:41`).
  - H1–H4 and Holm (`plan.md:56-61`); S1–S6 (`plan.md:386-391`); S7, S8 and S9 from A-007, AM-09 and AM-12.
  - Fewer than 3 studies stratified by difficulty (`plan.md:380`).
  - Fifteen mechanism flags (`schema_v1.6.json`); six MMLU subsets (`codebook_v1.0.md:78`).
  - Exclusion codes X1–X10 (`fulltext_instructions_v2.md`), plus X11 (A-012).
  - D-016, D-017, D-021 and D-041 have the meanings the text gives them.
  - Declarations: R01364 (ST022) is the investigator's own study; R02860 is from the same group and was excluded X1 by both reviewers.
  - The four retrieval and S4 statements (TRUE/FALSE codes against `.startswith("Y")`) were confirmed in code.
- **Cross-references:** Figs. 1–2, Tables 1–4, Supplementary Note 1 and Supplementary Tables 1–6 all exist. The Supplementary Table 6 locations match the section and paragraph structure (Introduction 4 paragraphs; Discussion 6; Synthesis 4).

## Could not verify

- The reviewer-model change (F20).
- The prior review's figures (30 comparisons, eight studies, OR 2.22, 1.31–3.74). They are attributed to the paper and were checked in round 1; I did not re-read the source.
- Search-log timestamps carry no time zone. E-004 asserts that every search came after the freeze anchor, which I accepted.
