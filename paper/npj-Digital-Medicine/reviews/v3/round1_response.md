# Round 1 (v3): response to the four reviews (2026-12-16)

Reviews:
- `round1_editor.md` (ED)
- `round1_factcheck.md` (F)
- `round1_methods.md` (M, S, Y, G, R)
- `round1_citations_figures.md` (C, FIG, T, X, SI)

Decisions are in `round1_plan.md`. Line-level changes are in:
- `round1_changes_C1.md`: abstract, Introduction, Discussion
- `round1_changes_C2.md`: Results
- `round1_changes_C3.md`: Methods, declarations, `main.tex`

Generator, figure and reference changes, and the SI builder changes, are summarized below.

## Accepted and done

| Area | Findings | What changed |
|---|---|---|
| Interim status | ED-01 (fallback route), ED-02, ED-03 | The abstract says "interim". A status paragraph closes Results › Study selection, with data lock `\DataLockDate`, the pending counts and the preprint candidates. Discussion paragraph 1 says the size of the primary estimate, not the within-study S6 contrast, is exposed to the update. The draft box matches |
| Oversight wording | ED-04 (c), R-03 | Abstract: "under a human review lead's rules". No sentence implies human verification of the data |
| Fig. 2 distribution | ED-05, M-01, F2, FIG-1, FIG-5 | The 201 comparisons are drawn as gray ticks; values beyond +20 are shown as counts. Median labels are signed, the MID is labelled, and the caption says "and year". The Methods sentence is now true |
| Methods for post hoc quantities | ED-06, M-06, M-07, R-02 | Synthesis now describes the near-equal-cost window, the best-of-k calculation, how the evaluation standard was derived (authors' proposal, no consensus) and the OpenAlex title search. It says which statistic each bootstrap resamples. The arm medians are moved to Methods › Data collection |
| Clinical framing | ED-07 | `bedi2025testing`, `hager2024clinical` and `nori2026sequential` added, each checked against its publisher, Crossref or PubMed page. Nori is described as an orchestrated system that simulates a physician panel |
| Checklist positioning | ED-08 | "Proposes"/"suggest" instead of "derives"/"define". The checklist is placed against TRIPOD-LLM (`gallifant2025tripodllm`) and Kapoor et al. |
| Cross-references | ED-09, X1, R-04 | All `Section~\ref` replaced by "(Methods, \nameref{…})" |
| Numbers | ED-10, F12 | Percentage points to one decimal, counts with thousands separators, "Center". Width and IQR macros are computed from the printed bounds (IQR 7.8) |
| Repetition and length | ED-11, ED-12, ED-14, methods §H | Table 4 no longer re-listed in the Discussion. Results no longer restates Tables 1–2. Brown/Snell merged into one sentence. Methods cuts applied. Terms defined once in the Introduction and once in Methods |
| Small items | ED-16, T1, T2, T3, F11, F13, F15, F16 | Cost studies 12 vs 10: two studies (ST008, ST041) report multi-agent cost only. Cochrane CENTRAL named. Risk-of-bias counts by macro. Empty scale band dropped. Table 5 publication-bias row reworded. Table 4 cost cell and footnotes. S4 rows vs comparisons (`\SensFourRemovedN`). "Kept", not "retrieved". "First extraction batch" |
| Wunderlich | C1 | Now reported as its abstract states: 1.3 and 2.7 points at equal compute, with gains persisting on harder tasks. The Discussion no longer counts it as "little or nothing" |
| Prior review | F3 | The new sentence says it summarized cost for two studies but did not relate the gain to cost or test comparator dependence. OR 2.22 (1.31–3.74) checked against the full text |
| References | C2–C5 | ST115 is now ICML 2026 (PMLR 306), so `\StudPubUnverified` = 0 and Table 1 note a and the Results sentence are gone. Also updated: ST079 (PMLR 306); Wang (ACL 2024); Guo (IJCAI-24); Snell (ICLR 2025, published title); Kapoor (TMLR 2025); Wunderlich (ACL 2026 SRW). Style: `{arXiv}` casing, full author lists, sentence case, and a locator URL only where the entry has no pages. `ma2509` is no longer cited by npj; it is kept because TAI cites it. 59 references |
| Fig. 1 | FIG-2, FIG-3, FIG-4 | The 42 carried-over records are moved to the New-records box (0 of them included). Rotated stage bars, no bad hyphenation, legend line for gray boxes, "Cochrane CENTRAL" |
| Protocol and amendments | F1/M-02, F5/M-03, M-04, M-11 | A-001–A-005 were frozen and A-006 followed the same day before the searches. The freeze is time-stamped by the freeze commit and the SHA-256 digest (no tag). Protocol access is stated. Pilot description and comparator-rule history added |
| Headline and primary rule | M-08, M-09 | Methods says when the comparison-level median was chosen. The primary analysis with the equal-retrieval condition applied is reported in the same sentence (`\MainRetrMedian`, +5.0, `\MainRetrK` = 28 studies); "bounds" is withdrawn |
| Statistics | S-01, S-02, S-03, S-04, S-05, F4, F14 | Multiplicity sentence added. The pre-specified SWiM sign test is run (`\SignPos`/`\MainK` study medians positive, exact two-sided `\SignP`). The build-check claim is narrowed, and 10 more asserts added (§3.3 of the plan, plus the mechanism overlap and the lowest-mechanism tie). The quartile method and the standard-library statement are made exact |
| Moderators | Y-01, Y-02 | Within-study ablations (`\TypeBRows` rows, `\TypeBStudies` studies) are now said to be extracted but not yet analyzed. Mechanism medians are given as a range that cannot distinguish mechanisms |
| GRADE | G-01, G-02 | The publication-bias downgrade is said to be fragile, with the third criterion noted. The S6 estimate is said not to be graded separately, and the abstract says "a point estimate below the MID" |
| AI disclosure | M-12, SI-2, G-04 | Same underlying model within the screening pair (other pairs: author to confirm). Converter named. Drafting and coding agents saw outcome data. AI agents ran browser-based searches. The coordinating agent's three rule errors are reported in the Discussion |
| Other Methods items | M-13, M-14, M-15, F9 | Dev runs adopted as final after the sentinel check; the gate counted OpenAlex. D1 also high when configurations were chosen on test accuracy; instrument revisions noted. Evaluation-group grain. Forward and backward tracking both not done |
| Declarations | F6, F14 | COI sentence names ST022's research group, not "the review team". Deposit list completed |
| Discussion details | F7, F8, R-01, R-02 | Range of calls per answer given. Preprint candidates "could enter after reconciliation". Cost-baseline sentence softened. Best-of-k relative to the mean of k |
| SI | SI-1 to SI-8, C6, methods §B/§F | Work order B: SWiM checklist; agent-log wording removed; file and log identifiers explained; identifiers in SI Table 1; "review lead"; A/AM series legend; deviation rows added; PRISMA/PRISMA-S locations corrected. See the SI agent report appended below |

## Declined or deferred (with reasons)

| Finding | Decision |
|---|---|
| ED-01 preferred route (finish the update first) | Needs extraction of 24 reports and decisions by the review lead. Left to the authors; the interim fallback is done |
| ED-12 target of 24 pp | Now 28 pp (main text ends on p. 23; 59 references). npj sets no page limit. Moving Table 2 to the SI is kept as the next option for round 2 |
| ED-15 title | Kept. The review question is multi-agent versus single-agent, not comparator choice alone |
| ED-08: DECIDE-AI, CONSORT-AI, CHART | Not cited, because their content was not verified in this round. Only TRIPOD-LLM is cited |
| Y-03: computing RRB | Not computed in the interim report. Listed as a deviation with the correct reason |
| C4(e) LNCS volumes | Crossref has none for ST090, ST097 or ST099; left out rather than guessed |
| C4(f) journal abbreviations | Deferred to revision (format is enforced at acceptance) |
| S4 SI identifiers for studies without a DOI or arXiv ID | Done where the screening records have one (see SI report) |

## Author or review-lead items (cannot be done by the agents)

- ED-04 (a), (b): human verification of the values behind the headline estimates (all 255 primary rows,
  or a pre-specified random sample with an error rate); completion of the 10% spot check.
- ED-13 placeholders: OSF registration number and date; agent models and versions (and confirmation that
  each extraction and assessment pair used one model); data and code deposit (DOI or private link);
  funding; contributions; COI initials.
- F5: recreate tag `protocol-v1.0` on commit 1adc8fe (deleted with the history rewrite) and note the
  hash change (ce6139e → 1adc8fe) in the execution log.
- F6: confirm whether the co-author shared by R02860 and ST022 is an author of this review.
- M-09: decide whether the primary analysis should apply the equal-retrieval condition. Applying it
  moves the median from +4.8 to +5.0 (28 studies, 194 comparisons) and changes no verdict.
- G-03: confirm D-042 (S6 corrections) and D-043 (ST080 peer-reviewed status).
- Commit `analysis/lib/`, which is untracked, so the public repository cannot reproduce the numbers
  (`.gitignore` fix prepared).
