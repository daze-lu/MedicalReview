# Round 1 (v3): changes by text agent C-2 (Results, `parts/03_results.tex`)

Body text is now 2,349 words. Tables, legends and comments are excluded, and a macro counts as one word.
The previous version was about 2,300 words.

All line numbers refer to `parts/03_results.tex` after the change.

| Finding | Change | Line(s) |
|---|---|---|
| ED-02 Fix 2, ED-01(a), ED-03 | Study selection now ends with a status paragraph. It gives `\DataLockDate` and the pending items: `\DvLateIncluded` late inclusions and `\DvLatePending` adjudications, `\BacklogIncludedReports` supplementary inclusions and `\BacklogPendingDecisions` undecided full texts, and `\DvPreprintCandStudies` preprints with a possible peer-reviewed version, of which `\DvPreprintCandEligible` could enter. The pending counts were moved out of the flow paragraph so they are not repeated. The ST115 "venue awaits confirmation" sentence is deleted. | 47–54 (deleted at old 83–84) |
| F8 | The preprint candidates "could enter the primary analysis after reconciliation" if they meet the criteria "in at least one extraction table". This replaces "would enter". | 51–54 |
| ED-16 (Cochrane) | Added "a Cochrane CENTRAL search could not be exported". | 31–32 |
| Data check | Late-screened reports are "screened in duplicate after extraction", not "after the data had been fixed". Batches 17–20 were screened on 14–15 Dec (E-042), before the 16 Dec data-lock date. | 29–30 |
| ED-14 | Glossed the attribution flag using the ED-14 wording. "Primary-tier benchmark" is now "none of the primary benchmarks (MedQA, …)". "Backbone" is now "model". "Evidence-map sets" in the S9 text and Table 3 is now "secondary benchmarks and in-house question sets". Removed the definitions of self-consistency, chain-of-thought and early stopping, which are given in the Introduction. The matched-baseline gloss was dropped because the Introduction defines it. "Tie set" is defined once. | 38–44, 61–64, 72–81, 201, 228 |
| ED-12 | Cut the scale-band and agent-number lists (the "0 above 90B" band, ED-16, goes with them) and replaced them with a pointer to Table 1 and Supplementary Table 3. The risk-of-bias paragraph no longer repeats Table 2 cell by cell. It keeps the all-study counts, the D3/D4 reason, the critical-domain rule and the 61% figure. | 66–69, 111–122 |
| ED-16 ("92 and 92") | Now reads "in `\RobAllDThreeHigh` and `\RobAllDFourHigh` studies, respectively". | 116–117 |
| S-02 | Added the pre-specified exact two-sided sign test on study medians: `\SignPos` positive, `\SignNeg` negative, `\SignZero` zero, zeros dropped, `\SignP`. Removed the duplicate `\MainPosStudies`/`\MainNegStudies` sentence. | 146–148 |
| ED-05, M-01, FIG-1 | The Fig. 2 sentence now says the figure "shows every comparison and the median of each study under both comparators". This depends on the grey ticks from work order A.4. | 152 |
| F11 | The S4 sentence now reads "`\RowsRagTool` rows, or `\SensFourRemovedN` comparisons, from `\StudRagTool` studies". | 198–200 |
| M-09, §1.4 | Added the median with the equal-retrieval condition applied: `\MainRetrMedian` (`\MainRetrCIlo` to `\MainRetrCIhi`; `\MainRetrK` studies), with a pointer to Methods, Synthesis. | 201–203 |
| ED-16 (10 vs 12), T2 | **Data check:** 12 studies have `cost_source` filled, and 10 have R. The two without R are ST008 and ST041. Both report cost for the multi-agent arm only, and no single-agent arm has a cost. (ST008 also gives the cost of a majority vote of its member models.) Source: reconciled `acc_note`/`recon_note`; both show NR for R in Table 1. **Text:** "`\StudCostAny` reported some inference cost, but only `\StudR` reported it for both arms… the others gave the cost of the multi-agent system but of no single-agent arm". The Table 4 cell reads "`\StudCostAny` of `\MainK` report any cost; `\StudR` for both arms". The Table 1 note says that NR includes multi-agent-only cost. | 242–246, 308–309, 101–102 |
| Cost paragraph | The derived-ratio study is named (ST005) rather than given as the hand-typed "one study". | 251–253 |
| Y-01 | Within-study ablations (`\TypeBRows` rows, `\TypeBStudies` studies) are now reported as extracted but not yet analyzed. The subgroup medians are described as between-study contrasts. | 267–271 |
| Y-02 | "Differed little" is replaced with "ranged from … to …; the subgroups share studies and their intervals overlap, so the data cannot distinguish mechanisms". | 271–274 |
| T3 | The Table 4 "Not assessed" cell and the "paired test over items" cell have footnote a: "Not extracted in this review; the item is included as general good practice". No citation was added. | 307, 310–311, 320–321 |
| G-01 | Results text: the publication-bias downgrade is fragile (it rests on an upper-bound measure and on `\PreprintSSixK` preprint-only studies, `\DvPreprintContrastCand` of which may have a peer-reviewed version), and the overall rating does not depend on it. Table 5 adds the third criterion (D5 high in ≥25% of studies, counted with the first criterion, −1 at most for both), observed as `\RobPrimDFiveHigh` of `\MainK`. The "upper bound" note is also added to the first measure in the text. | 328–330, 342–345, 362 |
| G-02 | Added "The estimate against the strongest reported single agent was not graded separately". | 347 |
| T1 | The Table 5 publication-bias criterion now reads "Benchmark named but no examination multiple-choice result reported in ≥10% of reports". | 362 |
| ED-14 / Table 5 | The footnote defines "evidence-map comparisons". | 368–369 |
| ED-03, §2 `\StudPubUnverified` | Table 1 note a now uses the generator macro `\TabStudiesNoteA`, which is empty when `\StudPubUnverified` = 0. "Report of record" is defined (T5). | 97, 106 |
| ED-09, X1 | Results already used `\nameref` only; no `Section~\ref` was added. | — |
| Interim wording | Results contains no "no hypothesis tests" wording. The only test that is not run is the specific near-budget comparison against self-consistency (too few rows). | 261–263 |

Not changed, on purpose:
- All labels (`sec:results-*`, `tab:*`) are kept for the other parts.
- The S6 sentences and every asserted comparison keep their earlier wording.

## Notes for the merger

- **Unguarded comparisons** (please add asserts):
  - "their intervals overlap" means `SubgMechDebateCIhi > SubgMechHeteroCIlo`.
  - "S6 median … with the same verdict" before correction (F4; already in plan A.3).
- **"D3 and D4 … often rated high"** is no longer a ranking claim, so it needs no assert.
- **No new count macros needed.** The 10-vs-12 gap is written with `\StudCostAny` and `\StudR` only.
