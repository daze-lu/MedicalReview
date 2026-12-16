# Round 1 — factcheck (Methods, Results, Discussion, captions)

## Verdict
Almost every macro matches its source. I recomputed the \Tai* macros from the reconciled CSVs with the project's own `lib`, and the rest from `analysis_provisional.json`, `grade_reconciled.json`, `rob_final_batch*.csv`, `S3_agreement.json` and `search-log.csv`. The analysis numbers are in good shape. The errors are in hand-written statements. Two Discussion sentences about specific studies are wrong: the ST038 sentence gets the study's risk-of-bias rating and its result pattern wrong, and the st129 sentence calls it non-medical. Methods lists X10/X11 as exclusion reasons, but the flow and Results do not apply them. Several definitions are imprecise: SB6, the "eight mechanisms" and S9's scope.

## Findings

1. **Major — 05_discussion.tex:55-57.** The sentence says the tier rule excluded "at least one study at low risk of bias in which the multi-agent system was less accurate than all its single-agent baselines". That study is ST038 (GuidelineGuard; AM-12, `selection.py` docstring). Its overall rating is **some concerns**, not low (`rob_final_batch*.csv`: D1 L, D2 L, D3 SC, D4 SC, D5 SC, D6 L). The MAS lost to all four baselines only on Llama-3.1-8B (GG-bench-60, −8.3 to −13.3 pp). On Llama-3.3-70B it beat zero-shot direct (+1.6) and CoT (+5.0) (`reconciled/ST038.csv`). The only two studies rated low overall, ST040 and ST049, were removed by the **preprint** gate, not the tier rule (`exclusion_decomposition.csv`). **Fix:** "…including one study rated low risk on all three critical domains (overall: some concerns) in which, on its 8B backbone, the multi-agent system was less accurate than all four single-agent baselines". You could also note that both studies rated low overall were preprint-only.

2. **Major — 05_discussion.tex:40-43 (and 02_background.tex:27-32).** st129 is cited as matched-budget evidence from "outside medicine". In fact st129 (Smit et al., ICML 2024) is one of the 28 primary studies (Table I: MMLU-med, MedQA). Its headline results are on MedQA ("achieving 61% on MedQA"), and it compares strategies along a cost axis without matching budgets. Its rows include CoT-self-consistency baselines (`reconciled/ST129.csv`), which also sits awkwardly with "no such comparison was coded in the medical studies reviewed here". **Fix:** cite only wunderlich2605 and choi2025debatevote as outside-medicine matched-budget evidence. Then add: "Within the reviewed studies, one benchmark study [st129] found that debate did not reliably outperform self-consistency, but budgets were not matched."

3. **Major — 03_methods.tex:51-54 vs 04_results.tex:9-23 and the Fig. 1 caption.** Methods lists "full text not available (X10) or preprint only (X11)" as exclusion reasons. But D-041 says X10 "计入 … reports not retrieved，不算排除", and Results counts these reports as not retrieved. On X11, A-012 and D-040 (researcher confirmation, 2026-12-13) say preprint-only studies "不计入纳入研究（PRISMA 记 X11）". The flow, however, counts them as included (134 studies, of which 67 are "preprint only"). execution-log.md:537 shows X11 has not yet been written to `S3_final.csv`, pending checks for published versions (18 of 80 candidates found, D-040). **Fix:** remove X10 from the exclusion list. For X11, either apply it in the flow, or say plainly in Methods that X11 had not been applied at the time of writing and that preprint-only studies are counted as included until their publication status is verified.

4. **Minor — 04_results.tex:33 and the Table I caption (line 57).** "Most comparisons used closed-source or undisclosed models (132 of 195)" and "SB6 closed-source or undisclosed" leave out schema v1.6 `scale_band_heterogeneous_refinement`, under which heterogeneous arms whose members fall in different bands are also coded S6. At least 20 of the 132 SB6 comparisons come from all-open-weight mixed-band ensembles: ST005 15 (e.g. DeepSeek-7B/Qwen2.5-7B/GPT-oss-20B), ST087 4 and ST130 1 (recomputed with `collapse_ties`). **Fix:** use "closed-source, undisclosed or mixed-band ensembles" in both places.

5. **Minor, uncertain — Table I, ST022 "SB3".** Plan §3.2 assigns bands by *active* parameters for MoE models. gpt-oss-20b has about 3.6B active parameters (model card; this figure is not in the project records), which would put it in SB1, and arms that pair it with qwen3-32b in SB6. The same model is coded within S6 combinations in ST005 and ST130. Please check.

6. **Minor — 03_methods.tex:157.** The text says "eight collaboration mechanisms", but extraction recorded 12 retained mechanism/control flags (codebook_v1.0 §1; schema `flags`) plus topology, context and aggregation. Eight is the number analysed as mechanism subgroups (`analysis_provisional.json`, 机制主因子). **Fix:** "collaboration-mechanism flags (eight analysed as subgroups, e.g. …)".

7. **Minor — 03_methods.tex:48-50.** The non-qualifying list leaves out A-R1, "单模型自聚合不算多代理（最重要）": a single model aggregating its own sampled outputs, as in ensemble refinement. The rule file says it must appear in the methods ("要写进论文方法学"). **Fix:** add "or if one model aggregated its own sampled outputs".

8. **Minor — 03_methods.tex:173-175.** "Initial agreement was 64% across domains": AM-11 measured 64% on the **first 45 studies** under instrument v2 (D5 only 24%). Those 45 were then re-rated by both assessors under v3, not adjudicated item by item. **Fix:** "…their agreement on the first 45 studies was 64% across domains; explicit definitions of a low rating were then added and those studies re-rated".

9. **Minor — 03_methods.tex:80-82.** Two problems:
   - **Not-run list.** Protocol §9 names forward *and* backward citation tracking. The list of methods not carried out mentions only backward tracking. The benchmark citation search tracks citations to benchmark papers, not to included studies.
   - **Date limits.** "All searches were limited to records from 1 January 2022" is not quite right. The Semantic Scholar searches kept records with no year ("≥2022 or null year", search-log.csv:21 and A-006), and the Cochrane query had no date limit (search-log.csv:26).
   - **Fix:** add forward tracking to the not-run list, and qualify the date limit.

10. **Minor — 03_methods.tex:135-137.** The metric order "monetary cost, tokens, calls with context length, and calls" matches plan §3.6 and the schema. Protocol §13 and plan §1.2, however, name LLM calls per question as the main metric (主口径). The protocol contradicts itself here, and the manuscript says nothing about it. Add one clause or a Table S1 entry.

11. **Minor — 04_results.tex:124; 05_discussion.tex:57-58; 03_methods.tex:216.** S9 admits secondary-tier **and evidence-map** groups (Table III note; `primary_spec_all_tiers`). Results ("admitting secondary-tier groups"), Discussion ("reconciled secondary-tier evidence") and Methods ("5 to 6 further studies with secondary-tier groups", computed with `primary_spec_all_tiers`) all name only the secondary tier. Use the full definition in all three places.

12. **Minor — provenance of S6.** D-042 is marked "待研究者（ARB）确认". The corrected `reconciled/ST008…ST128.csv`, `analysis_provisional.json` and `s6_comparator_fix_D042.py` are uncommitted (git status). Every S6 number in the paper depends on these changes. Commit them, and record ARB confirmation, before submission.

13. **Outside my remit; flagged for the editor.** The author-overlap study can be narrowed down. S7 removes 1 study and 8 comparisons (Table III), Table I gives n = 8 only for ST022 and ST090, and the supplement (line 249) prints ST022's title and its CCWC 2026 DOI.

## Checked and correct
- **\Tai\* macros.** All recomputed and identical:
  - R study medians: calls ST079 1.20, ST057 1.55, ST062 1.60, ST005 5.00 (derived); tokens ST115 0.94, ST121 12.27; US$ ST059 0.94, ST090 1.34, ST074 1.41, ST063 1.44.
  - Reconciliation coverage: arm union 33, kept 28, unreconciled 0.
  - Unreconciled studies meeting S8: 23–26; meeting S9: 5–6.
  - Sentinels: 12 / 11 / 12 (only SN12 was found by OpenAlex alone).
- **Main and sensitivity results.** Main estimate and S1–S9 values in Table III match `analysis_provisional.json`. S4-corrected and tie-set macros match the emitter logic. The ST034 retrieval mismatch is 7 rows from 1 study.
- **Risk of bias.** Table II counts and 80/52/2 overall match `rob_final`. The COI "cannot be rated low" rule matches rob_instrument_v2 §6, and calibration used 5 papers.
- **GRADE.** Table IV thresholds match grade_framework_v1. Observed values match `grade_reconciled.json`, and 52/298 = 17.4%.
- **Screening κ.** Calibration κ 0.81/0.90/1.00 on 60/60/12; batch κ 0.47 (b17) to 1.00. There are 24 disagreements, of which 21 are settled; the 3 open ones are in b17–18, and the 110 pending records are batches 17–20.
- **Adjudication rules.** A-R1–A-R13 were committed before screening was complete; A-R14–A-R16 were added afterwards.
- **Extraction and baseline rules.** 45.9% and 97% (reconciliation_brief). The matched-baseline hierarchy and removal of level 5 ("34 of 100" ≈ a third) are in the schema. The D-042 S6 rule, the seven studies and their categories match. The ST063 S6 value of 89.9 matches the CoT-SC entry in MedAgentBoard Table 3.
- **Analysis code and amendments.** 4,000 resamples and the seed 20260923 were already in the code at the `protocol-v1.0` tag, and there are 10 alternative seeds. The robustness rule matches `estimators.robustness`. There are 17 amendments; A-001–A-005 are merged into v1.0.
- **Protocol and search facts.** The pilot ran 20–23 Sep with 13 studies. Eligibility (1)–(7), the X1–X9 codes, the A1–A5 and SB1–SB5 bands, the six RoB domains and the overall rule all match plan §2, §3 and §8. All search counts and dates match, as do the nine citation-search seeds (MMLU excluded).
- **Prior review.** zhu2026landscape: OR 2.22 (1.31–3.74), 30 comparisons, 8 studies. "Xinti Sun et al." = st008.
- **st065.** It reports contamination in open-source models.
- **Fig. 2 caption.** Markers and the axis-edge rule (ST059 +33.2) are correct.
