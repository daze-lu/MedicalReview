# Round 2 — datachain (reproducibility audit), 2026-12-16

## 1. Overall verdict

D-043 is justified and does exactly what it says. It changes only `pub_status`, `venue_type`, `year` and `recon_note` on all 44 ST080 rows. Every numeric field is unchanged, and the main rows take their values from the ACL 2026 Table 1/2. I checked those values against the ACL text: single agent 77.4, Medprompt 89.6, and EoT 80.1, LLM Discussion 80.4, Triageagent 84.0, MedAgents 83.9, MDAgents 89.7, SeM-Agents 89.2.

I recomputed all generated quantities in a scratch script with my own tie-collapse and S6 logic, and every one matches. That covers k 29, n 201, rows 255, tie sets 20 (74 rows), the medians and CIs for proposed and competitor arms, near-budget rows, the cost ratios by unit, ensemble tie sets, the per-study medians and S6 values, and the late-screened counts. Table I, Fig. 2, Table S3 and Table S5 agree with each other after D-043.

There are two real problems. First, the claim behind D-043 that only ST080 had this problem holds only for DOIs listed in `study_groups.csv`. Two of the three preprint-only studies that produce the 6.40 pp publication-bias gap have candidate peer-reviewed versions that were never checked. Second, the proposed-versus-competitor sentence misdescribes the data.

## 2. Findings

**1. Major — the preprint status of other studies was never checked; the GRADE publication-bias gap rests on it.**
Location: D-043 rationale; 04_results.tex:206–207; Table IV; 05_discussion.tex:59–61; Table S2.
- **Problem.** D-043 says that of the 67 preprint-gated studies, only ST080 had a non-preprint DOI in its group. That check covered `study_groups.csv` only. `screening/S3/preprint_published_check.csv` (E-039) lists OpenAlex matches to peer-reviewed versions. Its to-do, "逐条核实 18 条发表版", has no record of being done.
- **Reconciled studies affected.**
  - ST052 (R02061): EMNLP 2026 main, similarity 1.0.
  - ST119 (R04761): EMNLP 2026 main, similarity 1.0.
  - These two, with ST089, are the only studies behind `\PreprintSSixK` = 3, the preprint median −1.60 (22 comparisons) and the gap 6.40. I recomputed which studies enter S8: ST052, ST089, ST119. ST089 alone supplies 12 of the 22 comparisons, with a study median of −10.4.
  - If ST052 and ST119 are confirmed, primary k becomes 31, since both pass every other gate under `primary_spec_ignoring_pubstatus`. The second publication-bias downgrade would then rest on one study.
- **Unreconciled studies with proceedings-DOI matches:** ST024, ST032, ST040, ST066 (DERA, ClinicalNLP 2024), ST092, ST109, ST120 and ST124. ST069 and ST073 matched only to arXiv DOIs. If confirmed, these lower `\GatePreprint` (66).
- **ST095 (DoctorRAG).** R03328, the NeurIPS 2025 version (10.52202/085713-5027), is in the pool and is one of the `\TaiLatePending` 3. It is being adjudicated as a new record instead of being grouped with ST095. The analysis is unaffected because ST095 is evidence-map tier, but its status and the gate counts are not.
- **Uncertain.** Several of the EMNLP DOIs lack the "v1/" segment, so the OpenAlex records may be malformed. Each match needs checking on the proceedings page.
- **Fix.** Verify these matches with the D-043 procedure before submission, and link R03328 to ST095. Until then, state in IV-I and V-C: "two of the three preprint-only studies have candidate peer-reviewed versions under verification". Narrow D-043's rationale to "within study_groups.csv".

**2. Major — the proposed-versus-competitor contrast is not within the same studies.**
Location: 04_results.tex:104–107 ("competing systems that the same studies re-ran"); 05_discussion.tex:22–24.
- **Problem.** The two sets overlap in only 10 studies.
  - Eight of the 18 competitor studies have no proposed-system comparison: ST026, ST063, ST065, ST080, ST099, ST121, ST128 and ST129.
  - ST080's own MDTeamGPT rows fail on the attribution flag (gold labels feed memory), so ST080 enters the primary analysis only through 6 re-run competitors.
  - 11 of the 21 proposed-system studies have no competitor comparison.
- **Evidence.** The two CIs overlap: +4.30 to +8.72 against +0.90 to +5.15. Within the 10 studies that have both, the median within-study difference is +1.90 pp, and 9 of 10 are positive.
- **Fix.** Replace "that the same studies re-ran" with "that study authors re-ran (18 studies, 10 of which also reported a proposed system)". Add the within-study result: "within those 10 studies, median difference \TaiArmPairedMedian pp, positive in 9" (a new macro). In the Discussion, change "re-run in the same studies" to "re-run by study authors".

**3. Minor — the "before correction" S6 values also predate D-043.**
Location: 04_results.tex:122–124.
- **Problem.** The `\TaiSSixPre*` values come from commit a26bcb8. That analysis had 28 primary studies (ST080 excluded), main median +4.70, and S6 n 180, k 26. The sentence reads as if only D-042 differs.
- **Evidence.** I applied the a26bcb8 `acc_strongest_single_agent` values of the 7 D-042 studies to the current 29-study set (approximate; matched by cond_id). The result is about +1.92 (−1.10 to +4.30; 27 studies, n 186). The verdict is unchanged.
- **Fix.** Recompute on the current study set, or add "(analysis before D-042 and D-043, 28 primary studies)".

**4. Minor — the wrong macro is used for the token claim.**
Location: 00_abstract.tex, Impact Statement, "up to \TaiROtherStudyMax times as many tokens".
- **Problem.** `\TaiROtherStudyMax` is the maximum over tokens *or* US$. It equals the token maximum (12.27, ST121) only by coincidence. It is also a study-level median, not an upper bound.
- **Fix.** Use `\TaiRTokensStudyMax` and write "a study-level median of up to".

**5. Minor — the robustness verdict and the displayed shift are computed differently.**
Location: Table IV "Robust" column; build_tai.py comment "as analysis code does"; 03_methods.tex:226–228.
- **Problem.** The `\Sens*Robust` macros come from `analysis/lib/estimators.py:89`, which uses the shift in the *study-level* median. The Shift column and the Methods text use the comparison-level median. The build comment is therefore wrong. All verdicts agree at present (study-level shifts: S1 +0.20, S5 −1.75, S6 −3.50, S8 −0.675, and 0 for the others), but nothing guards this.
- **Fix.** Correct the comment, and either compute Robust from the comparison-level shift or assert that both give the same verdicts.

**6. Minor — several comparative sentences are not asserted at build time.**
Location: build_tai.py.
- **Problem.** These sentences are true with the current values, but no assertion checks them:
  - "Apart from S6, no sensitivity analysis moved … by the MID" (largest other: S5, 1.55);
  - "fell by \TaiShiftSixAbs, more than the MID";
  - "the largest from the one study whose ratios we derived" (`\TaiRCallsStudyMax` equals ST005's 5.00);
  - "Proposed systems gained more";
  - "preprint-only studies reported smaller gains";
  - the "robustness verdict was the same" before D-042;
  - the token claim in finding 4.
- **Fix.** Add assertions for each.

**7. Minor — the IQR does not match the printed quartiles.**
Location: 04_results.tex:101–102 and Table VI.
- **Problem.** The text gives quartiles +1.90 and +9.67. Their difference is 7.77, but `\GradeIncIqr` prints 7.76: unrounded, q3 = 9.665 and the IQR is 7.765.
- **Fix.** Print the IQR as the difference of the rounded quartiles, or give q3 to three digits.

**8. Minor — Table S2 lists ST080 under its superseded preprint.**
Location: supplementary.tex:317.
- **Problem.** The row shows "A Self-Evolving LLM-based …", 2025, with no DOI, and the status "Primary analysis". Under D-043 the report of record is R04866 (ACL 2026, 10.18653/v1/2026.findings-acl.1427), and the main text cites that version. As printed, a reader sees an arXiv title in the primary analysis.
- **Fix.** List the report of record for multi-report studies, or add the second report and its DOI.

**9. Minor — the year convention is inconsistent.**
Location: extraction/v2/reconciled.
- **Problem.** D-043 sets `year` to 2026, the year of the report of record. Other studies keep the earlier year:
  - ST129: 2023, although D-042 confirms ICML 2024;
  - ST044: 2024, against a DOI ijcnn…2025;
  - ST050 and ST056: 2025, against AAAI v40;
  - ST065: 2025, against Patterns 2026 DOIs.
- **Impact.** None on the analysis: `year` and `venue_type` are not read by the analysis code.
- **Fix.** Harmonise the field, or note in D-043 that it is not used.

**10. Minor — Table S4 defines SB6 more narrowly than Table I.**
Location: Table S4 caption.
- **Problem.** The caption defines SB6 as "closed-source or undisclosed". The Table I note and the text (04_results.tex:36–37) also include systems built from models of different bands.
- **Fix.** Align the caption with the Table I note.

**11. Minor — the H4 wording says calls, but one study's ratio is in tokens.**
Location: 05_discussion.tex:27–29.
- **Problem.** Of the 2 near-budget self-consistency studies, ST079 has call ratios (0.8 and 1.2). ST121's ratio is in tokens (1.16).
- **Fix.** Write "at a similar cost (calls or tokens)".

## 3. Checked and correct

- **D-043 file change.** Only 4 fields changed on 44/44 rows, with line endings preserved. The `report_ids` field reads "R02924; R04866". The two rows located in the arXiv version are non-main (600-round) conditions. `exclusion_decomposition` now places ST080 in the primary analysis. Table S1 has the D-043 deviation row.
- **Status fields.** No other reconciled study has a peer-reviewed DOI in its group while marked preprint. ST017 and ST103 (prefix 10.64898) are openRxiv preprints, correctly marked. Rows marked preprint inside peer-reviewed studies are non-primary documentation rows (4 in ST063, 1 in ST115).
- **\TaiArm\*.** Proposed: 88 comparisons, 21 studies, +6.00 (+4.30, +8.72). Competitor: 113, 18, +3.53 (+0.90, +5.15). 88 + 113 = 201. No tie set mixes arm classes.
- **Near budget.** 18 rows, all untied, so 18 comparisons, from ST059, ST063, ST074, ST079, ST090, ST115 and ST121. Self-consistency: 4 rows from ST079 and ST121.
- **Cost ratios.**
  - Calls: ST005 5.00 (derived), ST057 1.55, ST062 1.60, ST079 1.20; reported-only range 1.20–1.60, 3 studies.
  - US$: 0.94–1.44, 4 studies. Tokens: 0.94–12.27, 2 studies.
  - "Six other studies" checked: no study appears under two units. The 10 studies match `\StudR`.
- **Tie sets.** 20 sets. 15 are ensemble sets from ST002, ST005, ST008 and ST130. The median range is 7.35, matching `\TieRangeMedian`.
- **\TaiShift\*.** All equal the comparison-level differences: S1, S3, S4corr and S7 +0.10; S5 −1.55; S6 −3.50; S8 −0.80; S9 −0.20. "At most \TaiShiftNineAbs" holds.
- **Other generated counts.**
  - `\TaiSSixPre*` match the a26bcb8 JSON.
  - Late screening: 110 = 98 + 9 + 3, which equals 658 − 548.
  - S8 and S9 counts outside the reconciled studies: 23/26 and 5/6.
  - Extraction-arm union: 33 studies, 0 unreconciled, 29 kept.
  - Sentinel papers: 12, of which the main search retrieved 11.
- **Primary and S6 summaries.** Positive and negative study counts are 25 and 4. S6: lower in 22 studies, equal in 7; 11 studies negative; 76 negative comparisons; 39% at or above the MID; study median 1.50. Comparisons at or above the MID: 75%. Of 255 rows, 155 (61%) come from the 18 high-risk studies.
- **Tables and figure.** Table I and Fig. 2 per-study n and medians match my recomputation for all 29 studies, including ST080 (6, +6.55, −5.65, H, NR). The n values sum to 201. Table S3 has 29 rows (18 High overall), with ST080 present. Table S5 has 255 rows, including ST080's 6. Table S2 has 29 primary studies and 66 preprint-only. Table S4 SB6 shows k 19, n 138.
- **Build-time assertions** in build_tai.py hold with the current values. Both PDFs were rebuilt after the macros, with no undefined references.

Scratch scripts are in /private/tmp/claude-501/s/974219759817/scratchpad/ (recompute.py, perstudy.py, status_audit.py).
