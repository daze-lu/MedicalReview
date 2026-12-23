# Round 3 review: citations, figures and tables (criteria 16 and 17)

Reviewer role: citation reliability (16) and figures and tables (17), with accuracy (11) where a table or citation is involved.
Files reviewed: `parts/01`–`06`, `refs.bib`, `refs_included.bib`, `main.bbl`/`main.pdf` (20 pp.), `figures/prisma_flow.tex`, `figures/per_study_fig.tex` + `per_study_tikz.tex` + `per_study_data.csv`, `tables/tab_primary_studies.tex`, `supplementary.tex`/`.pdf`, `main.log`. Rendered pages 4, 5, 6, 7 checked as PNG (pdftoppm).

## Verdict (5 lines)

1. Most citations support their claims. The prior-review comparison does not: in Zhu et al., "MedQA" means *medical question answering in general*, not the MedQA benchmark. The claim that its study list "was not available" is also too strong (must-fix).
2. The Discussion's "median of 4.00 times as many calls" is a row-weighted median. 19 of the rows come from ST005, whose ratios we derived ourselves. Table 1's four per-study call ratios (1.20, 1.55, 1.60, 5.00) contradict it (must-fix).
3. Fig. 2 is too tall for its page: LaTeX reports "Float too large by 29 pt", and the last line of the caption collides with the page number. Fig. 1 departs from the PRISMA 2020 template: it uses the 2009 "Eligibility" stage, puts pending reports inside the "Excluded" boxes and mislabels one count (must-fix).
4. The five background entries added on 2026-12-16 match their authoritative records. Two "unverified" primary studies can now be given venues: Smit et al. is ICML 2024 (PMLR 235) and ST079 is ICML 2026. Three LNCS entries render malformed in the reference list.
5. Directly relevant equal-budget evidence is not cited: Wunderlich et al. (already cited, but not for this finding), Smit et al. (an included study), and Choi et al. (NeurIPS 2025). Adding it costs 2 sentences and 1 to 3 references (48 of 60 used).

---

## Must-fix

### C3-01 — Prior review: "MedQA" means something else there, and its overlap can partly be established (criteria 16, 11, 7)
**Location:** `parts/02_introduction.tex:34-38`; `parts/04_discussion.tex:37-43`.

**Problem.** The manuscript says the prior review "pooled MedQA comparisons from eight studies … and concluded that multi-agent collaboration improves MedQA accuracy". Throughout this manuscript, MedQA means the Jin et al. benchmark. Zhu et al. define the term differently. Their abbreviation list (full text `extraction/text/DOI_10_21203_rs_3_rs_10668337_v1.txt:200`) has "MedQA: medical question answering", and their abstract describes "quantitative effects in medical question answering (MedQA) tasks". Their pooled studies include work outside examination benchmarks: they discuss Mukhtar et al. (a Parkinson-disease conversational system) and Wang J. et al. (JCO Clinical Cancer Informatics) in the same section (lines 1426, 1507). A reader of our paper would therefore wrongly take the 30 comparisons as MedQA-benchmark comparisons.

The Discussion also says "How far its eight studies overlap with ours could not be established, because its study list was not available to us." The prior review's main text names several of its pooled studies. One of them, Sun et al., *Cell Rep. Med.* 7, 102547 (its ref. 25; lines 1018, 2909), is our ST008, a primary study. Others are Shaikh et al. (its ref. 26; our ST011, included but not in the primary analysis), Wang J. et al. (ref. 32) and Peng Q. et al. (ref. 51). Overlap is therefore partly establishable.

The other figures attributed to the review are correct: 30 comparisons, 8 studies, OR 2.22 (95% CI 1.31–3.74) (line 1329). "Did not rate certainty" is also correct, since no GRADE appears and the review assessed risk of bias with ROBINS-I V2. The metadata are correct too: 11 authors, posted 12 August 2026, DOI, and PROSPERO CRD420261370231.

**Fix.**
- Introduction: "…It pooled 30 comparisons from eight studies of medical question answering in general (which it abbreviates as MedQA), as odds ratios, and concluded that multi-agent collaboration improves accuracy on such tasks."
- Discussion, replacing the last sentence: "Its pooled studies were not restricted to examination benchmarks. Of those it names, one (Sun et al., ST008) is in our primary analysis; its full study list (its Supplementary Table 2) was not available to us."
- These changes are length-neutral.

### C3-02 — Call-ratio median in the text disagrees with Table 1 and rests on our own derived values (criteria 17, 11, 10)
**Location:** `parts/04_discussion.tex:25-27` ("multi-agent systems used a median of \RCallsMedian [=4.00] times as many calls"); `parts/03_results.tex:183-186`; Table 1 column R; `numbers_extra.tex:203, 270`.

**Problem.**
- `\RCallsMedian` is the median over rows. Of the call-metric rows, 19 come from ST005 and are `cost_source = derived-from-architecture` (`tables/si_primary_comparisons.csv`: ST005 R = 3–12).
- Table 1 gives the four per-study call ratios as ST079 1.20, ST057 1.55, ST062 1.60 and ST005 5.00. Their median is about 1.6.
- A reader comparing Table 1 with the Discussion sees 4.00 against values that are mostly below 2.
- Table 1 also does not mark ST005's ratio as derived by us.

**Fix.**
- Report the study-level median (or the four values) and flag the derived study. Results: "…LLM calls per question (\StudRCalls studies; ratios 1.20 to 5.00, the highest derived by us from the system architecture)…".
- Discussion: "Where it could be computed, multi-agent systems used 1.2 to 5 times as many calls as their baseline (four studies)." Generate these values as macros.
- Add footnote ^c to the ST005 R cell in Table 1: "derived by us from the architecture".
- Aside for the data-chain reviewer: most of ST005's matched baselines are `multi-model-vote-no-exchange`, a non-interacting vote over several models. Check that the text's description of matched baselines (zero-shot direct, CoT, CoT-SC percentages) covers this type.

### C3-03 — Fig. 2 overflows its page; caption collides with the page number (criterion 17)
**Location:** `figures/per_study_fig.tex`; `main.log`: "Overfull \hbox (19.46pt too wide) … lines 35--51" and "Float too large for page by 29.33664pt on input line 53". Rendered p. 7: the last caption line, "quoted in the text are +4.70 and +2.00 pp.", shares a line with the folio "7".

**Fix.**
- Reduce the row pitch in the generator from 0.42 to 0.38 cm. Over 28 rows this saves about 1.1 cm, which is more than the 29 pt overflow.
- Or shorten the caption by about 3 lines: delete "The axis runs from −12 to 20 pp;" and merge the two median sentences into "Ticks above the panel mark the median of study-level medians (primary \MainStudyMedian, S6 \SensSixStudyMedian pp)". The over-all-comparisons medians are already in the text.
- Fix the 19 pt overwidth by shrinking the label column or the legend.

### C3-04 — Fig. 1 departs from the PRISMA 2020 template in ways a reviewer will flag (criteria 17, 15)
**Location:** `figures/prisma_flow.tex:44-58, 81-84`; rendered p. 4.

**Problems.**
1. **Stage labels.** "Eligibility" (line 83) belongs to the PRISMA 2009 diagram. The PRISMA 2020 template has three stages, Identification, Screening and Included, and puts "Reports sought / not retrieved / assessed / excluded" under Screening.
2. **Pending reports drawn as exclusions.** "Reviewed, not yet settled: n = 110" (main) and "Full text in hand, not yet reviewed: n = 6" (supplementary) sit inside the grey **Excluded** boxes. A reader sees 412 + 110 and 155 + 6 as exclusions. The arithmetic (658 − 412 − 110 = 136; 176 − 155 − 6 = 15) is correct, but the drawing is misleading.
3. **Mislabelled count.** The supplementary-arm box says "full text assessed (n = 176)". Six of those 176 have *not* been reviewed (`\BacklogPendingDecisions`; the round-2 finding S2-09 established that these are not yet dual-reviewed). The label should read "full texts obtained (n = 176)", or the box should show 170 assessed.
4. **Excluded records and not-retrieved reports.** Records excluded at title and abstract screening (1708, 2544; 1015, 1476) and reports not retrieved (113, 131) are written inside the flow boxes. The template puts them in side boxes. This is acceptable for space, but say so in the caption.
5. **Slanted arrows.** The arrows to the exclusion boxes are diagonal (`m1.east -- e1.west`, `m3.east -- e3.west`) because the boxes differ in height. Use `(m3.east) -- (m3.east -| e3.west)` so they are horizontal.
6. **Primary-analysis count lacks a reference.** The Included box reports "28 studies … 195 matched comparisons" with no route from 134 studies to 28. Add "(reasons: Supplementary Table 2)".

Arithmetic otherwise checked and correct: 8654 − 3631 = 5023; 5023 − 1708 = 3315; 3315 − 2544 = 771; 771 − 113 = 658; reasons sum to 412. Supplementary arm: 5568 + 5972 = 11540; 11540 − 8700 = 2840; 2840 − 42 = 2798; 2798 − 1015 = 1783; 1783 − 1476 = 307; 307 − 131 = 176; reasons sum to 155. Main-arm 63 + 69 + 4 = 136.

**Fix.**
- Relabel the stages Identification / Screening / Included, with the Screening band spanning the two middle rows.
- Move "Reviewed, not yet settled (n = 110)" and "not yet reviewed (n = 6)" into separate white boxes labelled "Awaiting decision", between the assessed box and the Included box.
- Rename "full text assessed" to "full texts obtained".
- Make the arrows horizontal.
- Add one caption sentence: "Records excluded at screening and reports not retrieved are given within the flow boxes."
- No page cost: the figure already has its own page, with about one third of it empty.

---

## Should-fix

### C3-05 — Two primary studies flagged "peer-reviewed venue not yet confirmed" can be confirmed (criteria 16, 11)
**Location:** `refs_included.bib` st129, st079; `tables/tab_primary_studies.tex:26, 33` (^a); `\StudPubUnverified` = 3; Results l. 50; Fig. 1 box.

**Evidence and fix.**
- **ST129, Smit et al.** The PMLR page `proceedings.mlr.press/v235/smit24a.html` lists "Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs", Andries Petrus Smit, Nathan Grinsztajn, Paul Duckworth, Thomas D Barrett, Arnu Pretorius, *Proceedings of the 41st ICML*, PMLR 235: 45883–45905, 2024. Change it to `@inproceedings`, `year=2024` (Table 1 currently shows "Smit et al. (2023)") and drop ^a.
- **ST079, Chen et al.** The arXiv 2503.05641 Comments field reads "ICML 2026 (Camera-Ready)". Enter it as ICML 2026, citing the arXiv version until the PMLR volume is out, and drop ^a, or keep ^a with "accepted at ICML 2026".
- **ST115, Jin et al.** arXiv 2602.03695 has no venue in its Comments field, so it stays unconfirmed.
- After these changes `\StudPubUnverified` becomes 1 or 2. Regenerate `refs_included_meta.json`.

### C3-06 — Equal-budget evidence against or for collaboration is not cited (criteria 16, 10, 13)
**Location:** `parts/02_introduction.tex:28-32`; `parts/04_discussion.tex:17-29`.

**Problem.** The paper's central point is that gains cannot be separated from extra inference. It says the separating comparison "could not yet be made" and that a reader "cannot tell from the published record". Published equal-budget comparisons outside medicine exist, and one is in our own primary set:
- **Wunderlich et al.** (cited only for "cost seldom reported") is an equal-budget study. Its abstract states that at equal compute, debate and mixture-of-agents beat self-consistency by 1.3 and 2.7 points on MMLU-Pro.
- **Smit et al.** (ST129, an included primary study) evaluates multi-agent debate protocols against self-consistency and ensembling.
- **Choi et al.**, "Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?", NeurIPS 2025 Spotlight (arXiv 2508.17536, Comments field), reports that majority voting accounts for most of the gains attributed to debate. It is in the project's triage file (`screening/triage.csv`, AX2508.17536).
- Optional extras: Wang Q. et al., "Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key?" (arXiv 2402.18272; published at ACL 2024, venue to confirm on the ACL Anthology). Its abstract says a single LLM with strong prompts nearly matches the best multi-agent discussion. Huang et al., "Large Language Models Cannot Self-Correct Reasoning Yet", ICLR 2024 (arXiv 2310.01798); check the debate-versus-self-consistency comparison against its body text, since the abstract does not state it.

**Fix.** Add to Discussion paragraph 2, after "…could not yet be made":

> "Outside medicine, equal-budget comparisons disagree: debate and mixture-of-agents exceeded self-consistency by 1–3 points at matched compute on MMLU-Pro \citep{wunderlich2605}, whereas majority voting accounted for most of the gain attributed to debate in other evaluations \citep{st129,choi2025debatevote}."

This costs about 45 words and 1 reference. To pay for it, cut the Discussion sentence "A reader therefore cannot tell … several attempts", which the new sentence makes redundant.

### C3-07 — Opening claim cited to dataset papers that cannot support it (criteria 16, 10)
**Location:** `parts/02_introduction.tex:9-12`.

**Problem.** "Multiple-choice questions modelled on medical licensing examinations are **the most common** benchmark … \citep{jin2021medqa,pal2022medmcqa,hendrycks2021mmlu}". Dataset papers cannot show that their datasets are the most common benchmark. MedMCQA is built from "AIIMS & NEET PG entrance exam MCQs" (PMLR 174 abstract), not licensing examinations. The next clause, "moved from scores well below the pass mark to scores near or above it \citep{katz2024gpt}", rests on Israeli specialty board examinations. The NEJM AI page returned 403, so this could not be re-read here; round 1 accepted it.

**Fix.** "Multiple-choice questions from medical licensing and entrance examinations, such as MedQA, MedMCQA and the medical subsets of MMLU, are widely used benchmarks of … \citep{…}, and LLMs have moved from scores below the pass mark to scores near or above it on such examinations \citep{katz2024gpt}." This is length-neutral. Optionally add a USMLE-style source (e.g., Singhal et al. 2023, *Nature*, Med-PaLM on MedQA) if a reference slot allows.

### C3-08 — Table 3 mixes two statistics in one row; one cell is empty (criterion 17)
**Location:** `parts/03_results.tex:150-177`; rendered p. 8.

**Problem.**
- "Median" is the median over comparisons, but "Shift" is the change in the median of *study-level* medians. Readers will subtract: S1 gives 4.75 − 4.70 = 0.05, yet Shift = +0.13; S4 gives 4.90 − 4.70, yet Shift = 0.00.
- The S5 "Robust" cell contains only a superscript b, which renders on its own line above the row.

**Fix.** Add a column "Study median" (`\Sens*StudyMedian`; the S6 value 2.49 already exists) so that Shift can be checked. Alternatively rename the columns "Median (comparisons)" and "Shift (study medians)". Put "no$^{b}$" in the S5 cell. The column costs nothing, because the "Analysis" column can shrink from 4.6 to 4.0 cm.

### C3-09 — Fig. 2 encodings that can mislead (criterion 17)
**Location:** `figures/per_study_fig.tex`, `per_study_tikz.tex`; rendered p. 7.

1. **Hollow circles look like data points.** The "no S6" hollow circles for ST057 and ST063 sit at x ≈ +21 pp inside the plotting frame. Replace them with a dagger after the row label ("ST057 Kim 2024†") and a legend line "† no most accurate single agent reported".
2. **Low contrast.** The light S6 diamonds (#86B6EF) have 2.11:1 contrast on white, below the 3:1 guideline for graphical objects, and at 6.6 pt they are hard to see on print. Use a mid-blue (about #3D7FD0) or make the markers larger.
3. **Ambiguous axis title.** "Median accuracy gain over the baseline" is ambiguous when there are two comparators. Use "Median accuracy gain over the comparator (percentage points)".
4. **Unexplained reference lines and ticks.** The zero line is not described. The 2.49 / 4.88 ticks carry no in-figure key. Add "grey line, zero" to the caption sentence about the MID, and label the ticks "S6" and "primary".
5. **No uncertainty or sample sizes.** Points are per-study medians with no intervals, and the number of comparisons per study is not shown. Add one caption clause: "Points are medians without intervals (within-study variances were rarely reported); numbers of comparisons are in Table 1."
6. **Wording mismatch.** The caption says "no more accurate than the protocol-matched baseline"; Results l. 120-121 say "the matched baseline was itself the most accurate single agent". Use one wording.

The legend is 241 words (≤350). Items 4 and 5 add about 25 words; C3-03's cut pays for them.

### C3-10 — Malformed and inconsistent reference-list entries (criterion 16)
**Location:** `refs_included.bib` st090, st097, st099 (`@incollection`); `main.blg` warnings "missing publisher"; rendered refs [20], [34], [36].
- **LNCS entries.** They render as "Chen, K. & Gao, Y. **in** MDTace: … Advanced Intelligent Computing Technology and Applications Lecture Notes in Computer Science, 81–92 (2026)." Title and book title run together. Fix: use `@inproceedings` with `booktitle`, `series={Lecture Notes in Computer Science}`, `volume`, `publisher={Springer}`.
- **Duplicated note.** Ref [14] (wunderlich2605) prints "Student Research Workshop" twice, in the booktitle and the note. Fix: remove `; Student Research Workshop` from the note (`refs.bib:26`).
- **Inconsistent author label.** Table 1 renders ST048 as "Sweekar and Sagar Sudhakara (2026)", from the same-surname branch at `emit_manuscript_numbers.py:923`. Fig. 2 has "Sudhakara 2026" and ref [26] has "Sudhakara, S. & Sudhakara, S.". Fix: use "Sudhakara and Sudhakara (2026)".
- **Mixed title case.** Background entries are in sentence case and included-study entries in Title Case. sn-nature does not normalise case. Optional: unify to sentence case.

### C3-11 — Supplementary tables: identifiability, readability and non-executed strategies (criteria 17, 3, 5)
- **Supplementary Table 2** (`supplementary.tex:215-358`): 77 of 134 rows have no DOI and no author or arXiv identifier, so these included studies cannot be located. The ST008 title is truncated ("…in large language (").
  - Fix: add first author and DOI or arXiv ID to each row.
  - PRISMA 2020 item 16b asks for studies that *appear* to meet the criteria but were excluded, with reasons. Supplementary Table 6 maps 16b to Supplementary Table 2, which lists *included* studies. Add 5–10 near-miss exclusions with reasons to Supplementary Table 2. Examples: Wunderlich et al. (X2); Chen X. et al., *npj Digit. Med.* 2025, MAC (R00896, X2).
- **Supplementary Table 5** (`:448-451`): raw extraction codes ("us_en_opt_nr", "dev_per_codebook", "pool6_7to8b_hetero", "core3") are not defined. Fix: add a key to the caption, or map the codes to plain labels in `build_supplementary.py`.
- **Supplementary Tables 1, 2, 3 and 5 captions** cite repository paths (`protocol/amendments.csv`, `screening/S3/study_groups.csv`, `analysis/outputs/…`). The submission does not include these files. Fix: prefix "in the deposited data (DOI)", or remove the paths (criterion 3).
- **Supplementary Note 1** (`supplementary.tex:130, 144, 158, 172`): Embase, Scopus, WoS and Cochrane are printed under "run 6 December 2026", but each file says "# Status: candidate, NOT executed". The executed sessions are logged in `search/supplement/unlv_2026-10-17/evidence/*_run_20261206.txt` and `embase_history_20261206.txt`. PRISMA-S needs the strategy as run. Fix: print the executed query strings from those logs and drop the status lines. Raised here because it is a supplementary-content accuracy issue; the search reviewer should confirm.

---

## Optional

- **C3-12 (criteria 17, 6): Table 1 and Fig. 2 duplicate the per-study ΔAcc and S6 values.** If a page is needed, drop the ΔAcc and S6 columns from Table 1 and order it by study ID. Fig. 2 then carries the effect sizes; Supplementary Table 5 has the exact values. Alternatively move Table 2 to the SI, since Supplementary Table 3 already has per-study judgements and the text gives the D3 and D4 counts. Table 2 is consistent with Supplementary Table 3: all domain counts recomputed and matching, and the overall rule holds for all 28 rows.
- **C3-13: Table 1 housekeeping.** The tabular preamble declares 12 columns but 10 are used (`03_results.tex:64`). Table 4 prints "Very Low" while the text has "very low".
- **C3-14 (criterion 16): `chen2503` (ST080) and `ma2509` (ST050) are included studies cited under non-st keys.** This conflicts with the rule in the refs.bib comment that included studies are cited by st-keys. Harmless, but either switch them to st-keys or note it in the comment.
- **C3-15: the comment at `refs.bib:190` says "verify in the next citation review".** Update it to record the verification below.
- **C3-16 (criterion 16): Methods says RoB 2 and ROBINS-I "do not fit".** The prior review applied ROBINS-I V2 to the same kind of comparisons. Optional half-sentence: "(a prior review applied ROBINS-I \citep{zhu2026landscape})".
- **C3-17: candidate reference on cost-aware evaluation of agents.** Kapoor et al., "AI Agents That Matter" (arXiv 2407.01502; the arXiv page shows no venue, so check before use) supports the "minimum standard" paragraph's call for cost reporting. Add it only if references remain after C3-06.

---

## Verification of the five entries added on 2026-12-16 (refs.bib, end)

DBLP returned an Anubis bot-protection page and OpenReview a browser check. Neither was bypassed; proceedings pages or arXiv abstract pages were used instead.

| Key | Source checked | Result |
|---|---|---|
| wei2022cot | NeurIPS proceedings page, NeurIPS 35 (2022) | Title, 9 authors in order, venue, volume match. Pages 24824–24837 are not shown on the page (only via the BibTeX link) and are consistent with the standard record. The page gives DOI 10.52202/068431-1800, which could be added. |
| wang2023selfconsistency | arXiv 2203.11171 (Comments: "Published at ICLR 2023 … camera ready version at ICLR 2023") | 8 authors in order, title and ICLR 2023 match. |
| du2024debate | PMLR v235 du24e | Title, 5 authors, ICML 2024, PMLR 235, pp. 11733–11763 match exactly. |
| pal2022medmcqa | PMLR v174 pal22a | Title, 3 authors, CHIL 2022, PMLR 174, pp. 248–260 match. |
| hendrycks2021mmlu | arXiv 2009.03300 (Comments: "ICLR 2021") | 7 authors in order, title and ICLR 2021 match. |

The other references are consistent with the round-1 Crossref check. Total cited: 48 (≤60). Also verified this round: zhu2026landscape (front matter of the full text), st129 (PMLR, see C3-05) and st079 (arXiv Comments).

## Claim-by-claim check of in-text citations

| Location | Claim | Source checked | Verdict |
|---|---|---|---|
| intro:9-11 | exam MCQs most common benchmark [jin, pal, hendrycks] | dataset papers | Overstated; see C3-07 |
| intro:11-12 | below pass mark → near or above [katz] | NEJM AI page 403; round-1 accepted | Partly supported; see C3-07 |
| intro:15-18 | panels, debates, generator–critic, hierarchical [du, st041, chen2503, ma2509, st056, st002] | round-1 full-text check; du PMLR | Supported |
| intro:24 | CoT [wei2022cot] | — | Supported (cited for the technique only) |
| intro:25-28; disc:31-37 | MedAgentBoard: MAS do not consistently surpass the best single-LLM configuration on the same backbone [st063] | `arXiv_2505.12371.txt:366-368, 406, 597` (DeepSeek-V3-0324 as base for single and multi-agent) | Supported |
| intro:27-28; disc:34-35 | MedicalAgentsBench: agents add accuracy even to strong reasoning models [st065] | `arXiv_2503.07459.txt:179-185` ("agents add value even…") | Supported |
| intro:28-30 | cost seldom reported [wunderlich2605, st065] | Wunderlich abstract and intro ("not compared under matched compute budgets"); st065:125 | Supported (but see C3-06 on the omitted finding) |
| intro:31; disc:24 | self-consistency as a non-interacting control [wang2023] | — | Supported |
| intro:34-38; disc:37-43 | prior review | full text | Numbers correct; "MedQA" and overlap wording wrong (C3-01) |
| disc:51-52 | contamination in several open-weight models [st065] | st065:227-247 (MELD; DeepSeek-R1, QwQ-32B, Llama…) | Supported |
| methods | PRISMA 2020, E&E, PRISMA-S, SWiM, PRISMA-P, PRESS, RoB 2, ROBINS-I, GRADE | standard records | Supported |
| decl:29 | investigator's own study [st022] | — | Supported |
