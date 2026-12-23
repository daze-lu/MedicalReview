# Round 1 (v3): decisions and work orders

Sources:
- `round1_editor.md` (ED-…)
- `round1_factcheck.md` (F…)
- `round1_methods.md` (M-…, S-…, Y-…, G-…, R-…)
- `round1_citations_figures.md` (C…, F1–F5 figures, T…, X1, S1–S9 SI)

To keep the figure findings apart from the fact-check findings, figure items are written **FIG-n** below,
and SI items **SI-n**.

Decisions are by the merger (handling editor role). Items that only the authors or the review lead (ARB)
can do are listed in §5 and are not faked in the text.

## 1. Global decisions

1. **Interim status.** The review stays interim; the update is not completed before this draft.
   - The abstract says "interim".
   - The Results gain one status paragraph, with data-lock date `\DataLockDate` = 16 December 2026: the
     last change to the reconciled extraction tables, commit 35478ea.
   - Discussion paragraph 1 says which conclusion is exposed (ED-01c).
2. **Precision.**
   - Percentage-point values: **one decimal** everywhere (macros, tables, figures).
   - Counts of 1,000 or more: thousands separator written `{,}`, which is safe in text and math.
   - Kappa: two decimals. Cost ratios R: two decimals.
   - Precision is changed in the generators only; the text never hard-codes a number (ED-10, F12).
3. **Cross-references.** Use `(Methods, \nameref{…})` and `(Results, \nameref{…})`, never
   `Section~\ref` (ED-09, X1).
4. **The headline stays** the median over comparisons against the matched baseline.
   - Methods says when and why it was chosen, and that the study-level median is reported beside it (M-08).
   - The primary analysis with the equal-retrieval condition applied is computed and reported in the same
     sentence (new macros `\MainRetr*`).
   - Whether it should replace the headline is an ARB decision (M-09).
5. **Pre-specified SWiM sign test** (analysis plan §9.5) is run on the study-level medians: exact
   two-sided binomial, zeros dropped. It is reported with test name, n and P value, labelled
   pre-specified (S-02). No other test is added. "No hypothesis tests" sentences are rewritten.
6. **Multiplicity sentence** added to Statistics (S-01).
7. **Fig. 2** gains the 201 individual comparisons against the matched baseline as small grey ticks behind
   the study markers (ED-05, M-01, F2, FIG-1).
8. **Length target ≤ 25 pp.** Apply the ED-11/ED-12 cuts and the methods-report cuts (§H). If the build
   is still above 25 pp, move main Table 2 (risk of bias by domain) to the SI. That decision is made at
   build time.
9. **Title unchanged** (ED-15 optional, declined). The review question is multi-agent versus single-agent,
   not comparator choice alone.

## 2. New or changed macros (generator agent defines; text agents use these names)

| Macro | Meaning |
|---|---|
| `\DataLockDate` | "16 December 2026" (git date of last change to `extraction/v2/reconciled`) |
| `\TypeBRows`, `\TypeBStudies` | Reconciled rows with `comparison_type == "B"` (within-study ablations) and their studies |
| `\MainRetrK`, `\MainRetrN`, `\MainRetrMedian`, `\MainRetrStudyMedian`, `\MainRetrCIlo`, `\MainRetrCIhi` | Primary analysis with the equal-retrieval condition applied: `pack("MainRetr", …)` over primary rows minus `RowsRagToolNoAccess` |
| `\SensFourRemovedN` | `MainN − SensFourCorrN` (comparisons removed by S4) |
| `\SignPos`, `\SignNeg`, `\SignZero`, `\SignP` | Study-level primary medians above, below and equal to 0; `\SignP` is the exact two-sided P, printed as `$P<0.001$` or `$P=0.0xx$` (two significant digits) |
| `\StudPubUnverified` | Becomes 0 once ST115's venue (ICML 2026) is in the metadata; Table 1 note a must then disappear automatically |

Existing macros are unchanged in name.

## 3. Work order A — generators and figures (one agent)

Files:
- `emit_manuscript_numbers.py`
- `emit_derived_numbers.py`
- `emit_included_refs.py`
- `refs.bib`
- `figures/prisma_flow.tex`
- `figures/per_study_*`
- the table generators inside `emit_manuscript_numbers.py`

1. **Precision and separators** (§1.2).
   - In `emit_manuscript_numbers.py`, change `pp()` to one decimal; its zero case becomes `0.0`.
   - In `emit_derived_numbers.py`, change `sgn()` and `fmt()` to one decimal where the value is in
     percentage points, and keep the ratios and standard errors as they are.
   - Make the macro parser in `emit_derived_numbers.py` accept `{,}` and `\ensuremath{-}`.
   - Format integer counts ≥ 1,000 as `8{,}654` in both generators; this covers search counts and
     records.
   - Kappa stays at two decimals. R medians stay at two decimals.
   - Table and SI cells, and the Fig. 2 median labels, are now one decimal with a sign
     ("+1.5", "+5.0"; FIG-5).
   - Re-run every assert, and fix any comparison that rounding has tied.
2. **New macros** of §2.
   - The sign test is computed in the standard library with an exact binomial.
   - `\DataLockDate` is taken from `git log -1 --format=%ad --date=short -- extraction/v2/reconciled`
     and formatted as "16 December 2026".
3. **Asserts** (F4). In `emit_derived_numbers.py` (or the manuscript generator), assert each of these:
   - |S6 shift| > MID;
   - the S6 values before correction give the same verdict (robust flag equal);
   - GRADE stays very low without the publication-bias downgrade;
   - `BenchNamedXTwoPct` ≥ 10;
   - |ArmAMedian − ArmBMedian| is within 0.5 × MID of MID ("about the MID"); if this fails, report it and
     do not change the text;
   - `SubgScaleSixN` > MainN/2;
   - X1 + X2 are the two largest exclusion reasons;
   - `StudDiffStratified` < 3;
   - `MainRetrMedian` and `MainMedian` are on the same side of the MID (if not, report it; this is an ARB
     item).
4. **Fig. 2** (`per_study_*` generator in `emit_manuscript_numbers.py`).
   - Draw each primary comparison (matched-baseline ΔAcc) as a small light-grey vertical tick on its
     study row, behind the markers.
   - Median labels get "+".
   - Add a small "MID" label at the top of the dashed line.
   - Caption, written in `figures/per_study_fig.tex`, ≤350 words:
     - add "Small grey ticks show each comparison against the matched baseline (\MainN\ in all)";
     - rows are labelled by identifier, first author **and year**.
5. **Fig. 1** (`figures/prisma_flow.tex`).
   - FIG-2: move the 42 carried-over records out of the removed box into the New-records box text.
   - FIG-3:
     - stage labels must not overlap the boxes (rotated stage bars, or wider margin);
     - stop bad hyphenation (`\mbox{OpenAlex}`, `\hyphenation`, or a wider `excl`);
     - legend line for grey boxes.
   - FIG-4: use "Cochrane CENTRAL" everywhere.
   - Use the sidewaysfigure as now.
6. **References** (C1–C5), after the verification results in §6 of this file.
   - ST115 → `@inproceedings`, ICML 2026, PMLR 306:53883–53901 (and remove the ST115 BIB_FIX that writes
     howpublished arXiv).
   - ST079 → PMLR 306:18006–18025.
   - `wang2024rethinking` → ACL 2024.
   - `guo2024survey` → IJCAI 2024.
   - `snell2024testtime` → ICLR 2025, with the published title.
   - `kapoor2024agents` → TMLR 2025.
   - "ArXiv" → `{arXiv}` everywhere.
   - Add DOIs where known; the `sn-nature` bst has `\doi`, so check that the field is printed, and if the
     bst ignores `doi`, put it in `url` or `note`.
   - Add LNCS volume numbers for ST090, ST097 and ST099 where available from the meta file or DOI
     metadata. Do not guess; leave them out if unknown.
   - Give full author lists instead of `and others` where the list is known (in `refs.bib` for PRISMA and
     similar), so truncation is uniform.
   - Sentence case: in `refs.bib` and the generated `refs_included.bib`, drop outer double braces on
     titles and protect only acronyms and proper nouns (e.g. `{LLM}`, `{MedQA}`, `{GPT}`).
   - New references from §6 (ED-07, ED-08), each with a provenance comment.
   - C5: drop `ma2509` from the Intro definition citation (text agent), and delete the entry if it is
     then unused.
7. Do **not** edit `parts/*.tex`; text agents own them.
8. Run `python3 emit_manuscript_numbers.py && python3 emit_included_refs.py && python3
   emit_derived_numbers.py`, then `python3 build_npj.py` (the build must pass). Report the new macro
   values and every assert that needed attention.

## 4. Work order B — Supplementary Information (`build_supplementary.py`; one agent, after A)

1. **SI-1:** add the SWiM 9-item checklist to Supplementary Table 6, with locations in Methods and Results.
   Rename the table "PRISMA 2020, PRISMA-S and SWiM checklists"; the `main.tex` SI paragraph is updated by
   the merger.
2. **SI-2:** in Note 1, replace the ACM header "in the user's Chrome via Claude in Chrome" with "web
   interface, run by an AI agent operating a web browser". Scan the whole SI for other agent-log wording
   ("the user", "Claude", "Qwen", "GLM", local paths).
3. **SI-3:**
   - One sentence at the top of the SI: "File names and decision identifiers refer to the deposited
     repository (Data availability)."
   - Replace log IDs that the reader cannot resolve with their meaning: D-042/D-043 → "the S6 and
     publication-status corrections"; X11 → "exclusion code for preprint-only studies"; E-029; "plan
     §5.1".
   - Under each "candidate, NOT executed" header, add "[Executed unchanged on 6 December 2026; header
     written before execution]".
4. **SI-4:** SI Table 1 gives an identifier (DOI or arXiv ID) for every study where the screening records
   have one, and the main-text reference number for primary studies, if feasible via `\citep`; otherwise
   use the key.
5. **SI-5:** "the investigator" → "the review lead".
6. **SI-6:**
   - Legend sentence explaining the A-series and AM-series. Check `protocol/amendments.csv` for the true
     distinction.
   - Sort the deviation rows by date.
7. **Deviations (Supplementary Table 5).** Add or correct these rows, each one line:
   - M-02/F1: A-001 to A-005 were frozen in the protocol; A-006 came the same day, after the freeze and
     before the searches reported.
   - M-08: the headline summary level was chosen at write-up.
   - M-09: the equal-retrieval condition was not applied in the primary analysis; give the value with it
     applied (`\MainRetr*`).
   - M-14: risk-of-bias instrument v3.2–v3.4 rules (test-set selection → D1 high) were written during
     rating and applied to all studies.
   - Y-03: RRB and δ_base not yet computed. Correct the δ_base reason.
   - Y-04: S2 not estimable (strict matching not coded).
   - S-02: the SWiM sign test is now run (so not a deviation). The H1–H4 tests are not run in this interim
     analysis.
   - PRISMA 16b: near-miss list not compiled as a separate list (plan §6.3).
   - Post hoc analyses, as one row listing all of them: hetero-free, least-favorable tie sets,
     near-budget window, best-of-k estimate, proposed versus re-run competitors.
   - G-03: the S6 corrections and the publication-status correction are awaiting the review lead's
     confirmation.
   - F9: forward **and** backward citation tracking of included studies was not done.
   - F10: the arbitration delegation is dated 2026-10-02, covering earlier decisions retroactively.
   - F16: the tie-set rule followed the first extraction batch, not the pilot.
8. **PRISMA and PRISMA-S locations** (methods report §B, F15):
   - 24b: add the protocol access location.
   - 20a: add "Risk of bias; Table 2".
   - 17: add Supplementary Table 1.
   - PRISMA-S 2: Supplementary Note 1.
   - PRISMA-S 6: Methods, Selection process; Data collection.
   - PRISMA-S 12: "the main search was not updated".
   - PRISMA-S 16: add a deduplication manual-check deviation only if the logs show it was not done.
9. **SI-8:** stray space in the CI brackets of SI Table 3; legend sentences (ordering of SI Table 4,
   remaining codes of SI Table 2). **C6:** SI Table 1 year legend.
10. Rebuild: `python3 build_supplementary.py && TZ=UTC latexmk -xelatex supplementary.tex` (check how
    the existing build is invoked). Check that the table order and numbering are unchanged and that
    there are 0 undefined references.

## 5. Author/ARB-only items (not done; listed in round1_response and the final report)

- ED-01 preferred route:
  - extract the 9 + 15 included reports;
  - settle the 3 + 6 pending decisions;
  - verify the preprint candidates.
- ED-04: human verification of the values behind the headline estimates (all 255 primary rows or a
  random sample); completion of the 10% spot check.
- ED-13: OSF registration, agent models and versions, data/code deposit (DOI or private link), funding,
  contributions, COI initials.
- F5: recreate tag `protocol-v1.0` on 1adc8fe (it was deleted with the history rewrite) and note the
  hash change in the execution log. The text now cites the freeze commit and the SHA-256 digest.
- F6: confirm whether the co-author shared by R02860 and ST022 is an author of this review.
- M-09: whether the primary analysis should apply the equal-retrieval condition (value reported beside
  it).
- G-03: confirm D-042 and D-043.
- `analysis/lib/` untracked (fix proposed in `.gitignore`, commit on request). Docstrings in
  `estimators.py` and `main_analysis.py` corrected by the merger.

## 6. Reference verification (checked on 2026-12-16 against the proceedings, publisher, Crossref and PubMed pages)

### Updates to existing entries

| Entry | Verified citation |
|---|---|
| ST115 (`st115`) | Jin, H., Kuang, P., Yu, Y., Yuan, X. & Wang, H. Agent Primitives: Reusable Latent Building Blocks for Multi-Agent Systems. Proc. 43rd ICML, PMLR 306, 53883–53901 (2026). https://proceedings.mlr.press/v306/jin26c.html |
| ST079 | Chen, J., Yun, S., Stengel-Eskin, E., Chen, T. & Bansal, M. Skill-Based Mixture-of-Experts: Adaptive Routing for Heterogeneous Reasoning via Inferred Skills. Proc. 43rd ICML, PMLR 306, 18006–18025 (2026). https://proceedings.mlr.press/v306/chen26fy.html (keep the title in the bib as the report of record; check that it matches the meta file) |
| `wang2024rethinking` | ACL 2024 (Vol. 1, Long Papers), 6106–6131. doi:10.18653/v1/2024.acl-long.331. Authors: Qineng Wang, Zihao Wang, Ying Su, Hanghang Tong, Yangqiu Song |
| `guo2024survey` | "Large Language Model Based Multi-agents: A Survey of Progress and Challenges", Proc. IJCAI-24 (Survey Track), 8048–8057. doi:10.24963/ijcai.2024/890. 8 authors, first Taicheng Guo |
| `snell2024testtime` | "Scaling LLM Test-Time Compute Optimally Can be More Effective than Scaling Parameters for Reasoning", ICLR 2025, 10131–10165. Authors: Charlie Snell, Jaehoon Lee, Kelvin Xu, Aviral Kumar |
| `kapoor2024agents` | "AI Agents That Matter", Transactions on Machine Learning Research (2025). https://openreview.net/forum?id=Zy4uFzMviZ. Authors: Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, Arvind Narayanan |
| `wunderlich2605` | Wunderlich, F. V., Kaesberg, L. B., Wahle, J. P., Ruas, T. & Gipp, B. Multi-Agent Reasoning Improves Compute Efficiency: Pareto-Optimal Test-Time Scaling. Proc. 64th ACL (Vol. 4: Student Research Workshop), 1–14 (2026). doi:10.18653/v1/2026.acl-srw.1 |
| Prior review (Zhu et al., Research Square) | doi:10.21203/rs.3.rs-10668337/v1 |

Content checks:
- **Wunderlich et al.** At equal compute, debate and mixture-of-agents beat self-consistency by 1.3 and
  2.7 points (MMLU-Pro, BBH), and the gains persist on harder tasks. **C1 is confirmed**: neither "only
  small margins" nor "little or nothing" may be used.
- **Prior review (Zhu et al.)** It extracted and summarized cost: one study favored multi-agent, one
  favored single models. The pooled OR of 2.22 (1.31–3.74), from 30 comparisons in 8 studies, is
  confirmed in the full text (line 1329). **F3 is confirmed.**

### New references (ED-07, ED-08)

| Key | Citation | Use |
|---|---|---|
| `bedi2025testing` | Bedi, S. et al. (19 authors; last Shah, N. H.). Testing and Evaluation of Health Care Applications of Large Language Models: A Systematic Review. JAMA 333, 319–328 (2025). doi:10.1001/jama.2024.21700 | Of 519 studies, 5% used real patient-care data; the most common task was medical knowledge such as licensing-examination questions (44.5%); accuracy was evaluated in 95.4%. Supports "examination accuracy is the evidence most often offered" |
| `hager2024clinical` | Hager, P. et al. (11 authors). Evaluation and mitigation of the limitations of large language models in clinical decision-making. Nat. Med. 30, 2613–2622 (2024). doi:10.1038/s41591-024-03097-1 | On 2,400 MIMIC-IV cases, LLMs diagnosed worse than physicians and did not follow guidelines. Supports "examination accuracy is only a surrogate" |
| `nori2026sequential` | Nori, H. et al. (15 authors). Sequential diagnosis with language models. Science 394, 423–428 (2026). doi:10.1126/science.aeh7930 | An orchestrated system that simulates a panel of physicians, evaluated on diagnostic accuracy and on the cost of tests. Describe it as "an orchestrated system that simulates a panel of physicians", not as "multi-agent" (the paper does not use the term); quote no numbers |
| `gallifant2025tripodllm` | Gallifant, J. et al. (25 authors; last Bitterman, D. S.). The TRIPOD-LLM reporting guideline for studies using large language models. Nat. Med. 31, 60–69 (2025). doi:10.1038/s41591-024-03425-5 | An extension of TRIPOD+AI with 19 main items. Used for ED-08 positioning |

ED-08: cite only TRIPOD-LLM. DECIDE-AI, CONSORT-AI and CHART are not verified here, so they are not
cited. The prior review already used CHART, but leave that out.

The reference count rises from 56 to about 59 (limit about 60); `ma2509` is dropped (C5).

## 7. Work order C — text (three agents in parallel; each owns only its files)

Common rules for all three text agents:

- **Do not build.** The generator agent is running latexmk.
- **Numbers are macros only.** New macro names are in §2. They may not exist in `numbers*.tex` yet;
  use them exactly as named.
- **Cross-references.** Use `(Methods, \nameref{…})` / `(Results, \nameref{…})`, never `Section~\ref`.
- **Spelling and register.** American spelling throughout. Write in plain, short sentences, with one job
  per paragraph and no repetition across sections. Keep the 17 criteria of `REVIEW_BRIEF.md` in mind.
- **Word counts** for body text, without tables:

  | Section | Target |
  |---|---|
  | Introduction | 750–850 |
  | Results | 2,100–2,400 |
  | Discussion | 1,200–1,400 |
  | Methods | 3,000–3,300 |
  | Abstract | ≤150, a macro counting as one word |

- **Record what you change.** At the end, write a list of the finding IDs you addressed, with file:line,
  to `reviews/v3/round1_changes_<agent>.md`.

### C-1: abstract, Introduction, Discussion

Files: `parts/01_title_abstract.tex`, `parts/02_introduction.tex`, `parts/04_discussion.tex`.

**Abstract.**
- Base it on the ED-02 Fix 1 text.
- G-02: the S6 interval includes the MID. Write "…\SensSixMedian\ points (\SensSixCIlo\ to
  \SensSixCIhi), a point estimate below the minimal important difference (\MID\ points)" or equivalent.
- R-03: rules set by a human review lead.
- Keep "interim".
- Mention the data-lock date only if space allows.

**Introduction.**
- ED-07: cite `bedi2025testing` (exam questions dominate LLM evaluation), `hager2024clinical`
  (exam accuracy is a surrogate) and `nori2026sequential` (an orchestrated system that simulates a panel
  of physicians, evaluated on accuracy and the cost of tests). Use them for the clinical-relevance claims.
  Do not call Nori "multi-agent" and do not quote its numbers.
- C1: Wunderlich, with the fixed text from `round1_citations_figures.md` C1 ("…by 1.3 and 2.7
  percentage points, with the advantage persisting on harder tasks").
- F3: the prior-review sentence (fixed text in `round1_factcheck.md` F3).
- ED-08: "derives" → "proposes".
- ED-12: merge the Brown/Snell sentences into one.
- ED-14: define self-consistency and early stopping here once.
- C5: cite only `guo2024survey,tran2025survey` for the multi-agent definition; drop the included-study
  citations, including `ma2509`.

**Discussion.**
- ED-01c: paragraph 1 states which conclusion the update could change, as an expectation.
- ED-02 Fix 3: replace the counts at l.101–105 with a pointer to the Results status paragraph.
- ED-06d: the `\ArmAMedian`/`\ArmBMedian` sentence moves to Methods (C-3 adds it there); keep a pointer.
- ED-08: checklist positioning sentence with `gallifant2025tripodllm` and `kapoor2024agents`, and
  "suggest" not "define".
- ED-09: use `\nameref`.
- ED-11 (a)–(d).
- C1: the Discussion sentence on Wunderlich, fixed text in C1.
- F4: delete the stale header comment.
- F7: give the range of model calls per answer.
- F8: "could enter the primary analysis after reconciliation".
- M-12: "built on the same model".
- R-01: soften.
- R-02: the best-of-k excess is relative to the mean of k results; k is assumed.
- G-04: one clause noting that the coordinating agent introduced three factual errors into rating rules,
  which the assessment agents found and corrected.
- ED-04: do not imply human verification of the data.

### C-2: Results

File: `parts/03_results.tex`, including its tables.

**Status paragraph.** ED-02 Fix 2 closes Study selection. Include `\DataLockDate` and the pending
counts. ST115's venue is now confirmed, so drop the "awaits confirmation" sentence everywhere.

**Small items.**
- ED-16:
  - 10 vs 12 cost-reporting studies: give the reason, cost reported for one arm only, and check it
    against Table 1 and Table 4 data;
  - Cochrane CENTRAL clause;
  - "92 and 92" → "in \RobAllDThreeHigh\ and \RobAllDFourHigh\ studies, respectively";
  - "0 above 90B" → none, or drop the band.
- ED-12: cut the scale-band and agent-number enumerations; do not restate Table 2 cell by cell.
- ED-14:
  - gloss the attribution flag;
  - drop internal terms ("primary-tier", "tie set" unless defined, "evidence-map sets");
  - do not re-define self-consistency or early stopping.

**Primary result.** S-02: in Accuracy gain against the matched baseline, report the pre-specified
sign test: "\SignPos\ of \MainK\ study medians were positive (exact sign test, \SignP)". Handle zeros
with `\SignZero`.

**Moderators.**
- Y-01: within-study ablations (`\TypeBRows` rows from `\TypeBStudies` studies) were extracted but not
  yet analyzed. The subgroup medians are between-study contrasts.
- Y-02: report the mechanism medians as a range that cannot distinguish mechanisms; do not write
  "differed little".

**Certainty of evidence.**
- G-01: publication-bias fragility; the third criterion (D5 high in ≥25% of studies) in Table 5, or a
  note that it is capped.
- G-02: "The estimate against the strongest reported single agent was not graded separately."

**Tables.**
- T1: wording of the Table 5 publication-bias row.
- T2: the Table 4 cost cell reads "12 of 29 report any cost; 10 for both arms". Check whether these are
  macros and use them.
- T3: footnote the Table 4 rows with "Not assessed".

**S4 sentence.** F11: "\RowsRagTool\ rows (\SensFourRemovedN\ comparisons)".

**Interim analysis.** No "hypothesis tests" wording that contradicts the sign test.

### C-3: Methods, declarations, `main.tex`

Files: `parts/05_methods.tex`, `parts/06_declarations.tex`, and the SI paragraph and draft box of
`main.tex`.

**Protocol, registration and deviations.**
- F1/M-02: A-006 timing; use the fixed text in F1.
- F5: "time-stamped by the freeze commit and the SHA-256 digest" (no tag).
- M-04: protocol access ("The protocol, analysis plan and amendment log are available in the repository
  (Data availability)").
- M-11: fuller pilot description, plus the history of the comparator rule (text in M-11).
- M-08: when and why the headline summary level was chosen.
- ED-12: condense protocol paragraph 2 to two sentences.
- State `\DataLockDate` as the data-lock date.

**Checklists.** S1/M-05: "PRISMA 2020, PRISMA-S and SWiM checklists in Supplementary Table 6".

**Search.**
- M-13: adoption of the dev runs and the sentinel gate counting OpenAlex.
- F13: "kept", not "retrieved".
- PRISMA-S 12: "The main search was not updated."
- Contacts: one sentence, "No authors or experts were contacted to identify studies."
- ED-12: move the export and deduplication mechanics out of Methods; check that SI Note 1 has them, and
  if not, keep one sentence.

**Synthesis.**
- ED-06/M-06: methods for the near-equal-cost window, the best-of-k calculation, how the evaluation
  standard was derived (authors' proposal, no consensus process), and the OpenAlex title search for
  peer-reviewed versions of preprints.
- M-07: say which statistic is resampled.
- M-09: the equal-retrieval condition was not applied; give the value with it applied, "\MainRetrMedian\
  (\MainRetrCIlo\ to \MainRetrCIhi; \MainRetrK\ studies)", replacing "bounds".
- M-10: no longer needed (ST115 is confirmed).
- M-14: D1 rule and the instrument revisions.
- Y-01: Type B rows extracted, not analyzed.

**Statistics and reproducibility.**
- ED-05/F2: Fig. 2 now shows every comparison as grey ticks plus study medians.
- S-01: multiplicity sentence.
- S-02: the sign test (exact two-sided binomial over study-level medians, zeros dropped, pre-specified in
  the analysis plan). Rewrite "no hypothesis tests"; the H1–H4 tests were not run in this interim analysis.
- S-03, F4: narrow the build-check claim.
- F14: "the analysis and number-generation scripts use the standard library only".
- S-04: quartile method, `statistics.quantiles`, exclusive.
- S-05: give the code path only via Code availability.
- ED-10: "Centre" → "Center".

**Data collection.**
- ED-06d: add the `\ArmAMedian`/`\ArmBMedian` sentence after the 45.9% sentence.
- F16: "first extraction batch".

**Use of AI agents.**
- M-12: both agents of each pair ran on the same underlying model; name the converter (`pdftotext
  -layout`, Poppler); the drafting and coding agents saw the outcome data.
- SI-2: AI agents also ran database searches through web interfaces where no API existed.
- ED-12: do not repeat the arbitration description from Selection process.
- G-04 may also be noted here in one clause.

**Declarations.**
- F6: "A second screened report, from the same research group (it shares a co-author with ST022), was
  excluded…".
- F14 wording.

**`main.tex`.**
- SI paragraph: Table 6 is now "PRISMA 2020, PRISMA-S and SWiM checklists".
- The draft box text stays consistent with the status paragraph.

**Length.** Apply the cuts in `round1_methods.md` §H so that the additions are offset.
