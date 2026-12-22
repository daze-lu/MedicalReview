# Combined review, 21 December 2026

Five AI reviewers read the same frozen copy of the manuscript and supplement (commit b27d64d) without seeing
each other's comments or earlier review rounds. They are simulated reviewers, not journal peer review.

| Reviewer | Focus | Recommendation |
|---|---|---|
| J1 | Clinical AI | Reject in present form, resubmit when complete |
| J2 | Systematic review methods | Major revision |
| J3 | Multi-agent LLM systems | Major revision |
| ML | Benchmark evaluation, code | Major revision |
| ST | Statistics, recomputation from raw data | Major revision |

ST recomputed the main estimates independently. All matched, except the unit of one count (problem 14).

## Problems

Status: FIXED, PARTLY (what remains is stated), or OPEN (needs the authors).

### Critical

| # | Problem | Raised by | Checked by the editor agent | Status |
|---|---|---|---|---|
| 1 | Hard questions: the deficit was credited to repeated sampling, but the comparator was chain-of-thought plus sampling. Chain-of-thought alone already beats the systems; sampling without it does not. | ML, ST | Confirmed from the per-item logs | FIXED: all five baselines now shown; claim about repeated sampling removed (Results 2.6, Discussion, abstract, Tables 5, 9, 10) |
| 2 | Strongest single agent (S6): ST008 used results cited from other papers and ST056 a model outside the system, against the review's own rule. | J3 | Confirmed in the reconciled tables | FIXED: values corrected by script; gain now +1.4 (-0.6 to +2.8), was +1.3 (-1.0 to +2.7); logged in Supplementary Table 5; review lead must confirm |
| 3 | RQ2 said only two studies had three or more agent counts. ST041, ST001 and ST057 also tested them; ST002 was labeled 4 instead of 3 agents. | J2 | Confirmed in the source papers and project notes | FIXED: ST041 added to Table 4 (read by one AI agent, not counted), ST001 and ST057 described, ST002 corrected to 3 and 6 agents |
| 4 | The recommended starting design conflicts with the hard-question evidence and was presented as suggested by the evidence. | J1, J2, J3, ML | Confirmed | FIXED: now a hypothesis with a check that goes against its second half; Table 10 lists evidence for and against |
| 5 | The hard-question comparison did not say that self-consistency cost about three times more than the systems. | J3 | Confirmed in the cost fields | FIXED: cost ratios in Results 2.6 and Table 5 |
| 6 | Unfinished review: 19 studies or reports await extraction, 15 more are not analyzed. | J1, J2 | Confirmed | OPEN: extraction needs the review team; now stated in abstract, Results 2.1 and Conclusion |
| 7 | No human check of extracted values; exclusion spot check not done. | J1, J2 | Confirmed | OPEN: needs a human; stated in Methods and Conclusion. No room in the 150-word abstract |

### Major

| # | Problem | Raised by | Status |
|---|---|---|---|
| 8 | "Own systems do better" stated without "exploratory", without the paired within-study contrast, and mixing rivals with independent benchmarking studies. | J1, J2, J3, ST | FIXED: labeled exploratory; paired contrast (10 studies, +3.3) and rivals versus benchmarking studies added |
| 9 | One study with outcome-selected hard items (ST065) drives several pooled values; no leave-one-study-out result. | ML, ST | FIXED: result without ST065 and leave-one-out range added; study medians in Table 3b |
| 10 | Table 10 left out unfavorable contrasts; "different models" is confounded with who ran the system. | J1, J3, ST | FIXED: debate row and counter-evidence added; mixed-model row downgraded |
| 11 | All 20 mechanism contrasts are positive only among admitted rows; excluded rows include negative ones. | J2 | FIXED: 33 contrasts that were not admitted listed in Supplementary Note 2.4 (4 negative); wording changed |
| 12 | Some "single-agent" baselines are votes or routers over several models (ST005, ST056). | J1, J3 | FIXED: disclosed; result without them +4.6 |
| 13 | "Strongest" is often the only baseline reported. | J3, ML | FIXED: "strongest reported" used; 70 of 201 comparisons have no stronger agent |
| 14 | Chance-excess counts used extraction rows, not comparisons. | ST | FIXED: counted by comparison (131, was 176 rows) |
| 15 | Weaker-model count includes systems built from several models (ST005, ST087). | J3, ML | FIXED: systems of several models left out (6 of 10 studies, one opposite, three mixed) |
| 16 | Intervals for groups of 5 to 9 studies are too narrow. | ST | FIXED: group intervals only for ten or more studies; reproducible simulation added |
| 17 | Agent-number differences can be one question; item counts not shown. | ML | FIXED: items column in Table 4 |
| 18 | The certainty of the strongest-agent result was not rated. | J2, ST | FIXED: rated post hoc with the review's own rules (very low) |
| 19 | 144 included, 29 analyzed: not in the abstract, preprint result (S8) only in the supplement, other studies not described. | J1, J2 | PARTLY: abstract, Table 3 and Supplementary Table 1 now cover it; most of the other studies are not reconciled |
| 20 | Departure from the protocol's preprint rule not stated; candidate published versions not counted. | J2 | FIXED in text; the 11 candidate studies still need checking by a person |
| 21 | Re-screening under-reported (verdicts, uncertain records, three disagreements defaulted to exclusion). | J2 | PARTLY: counts now reported; 103 uncertain records and three disagreements need the review lead |
| 22 | Cost ratios with different denominators set side by side. | J3 | FIXED: denominators named; note in Supplementary Note 2.2 |
| 23 | ST065: seven medium items shown, no intervals, one of three runs. | ML | PARTLY: medium cells removed, intervals added; the other released runs were not analyzed |
| 24 | The difficulty score's independence is unverified; caveat missing beside the result. | ML | PARTLY: caveat beside the result and in the provenance file; the list of calibration models is still needed |

### Minor

| # | Problem | Raised by | Status |
|---|---|---|---|
| 25 | Unsupported sentence on where clinical tools operate; clinical meaning thin. | J1 | FIXED |
| 26 | Adaptive systems can answer with one agent; reasoning models and correlated errors not discussed. | J3 | PARTLY: single-agent answers and shared errors discussed; reasoning models only through their uncounted tokens |
| 27 | "Cost rose where reported" rests on one study. | J1, ML | FIXED: abstract claim removed |
| 28 | Sign test given only for the favorable comparator. | ST | FIXED: 19 positive, 10 negative, P=0.14 |
| 29 | Checklist, sensitivity summary, equal-retrieval pointer, retrieval loss. | J1, J2 | FIXED |
| 30 | "Interim" in the title. | J1 | OPEN: the title would have 15 words, the limit; authors to decide |
| 31 | Length and repetition. | J1 | OPEN: the text grew because of the added disclosures |

## Needs the authors

1. Extract and analyze the pending studies (problems 6 and 19).
2. Have a person check a sample of extracted values and of exclusions (7).
3. Confirm the corrections to ST008, ST056 and ST002 (2, 3).
4. Decide the 103 uncertain records, the three disagreements excluded by default, and the 11 possible published versions (20, 21).
5. Registration, author details and contributions, and whether "interim" goes into the title (30).

## Checks after the fixes

- The statistics reviewer's own script, which does not use the project's analysis library, was rerun on the corrected data and gave the
  same main, strongest-agent, own, re-run, paired and leave-one-out results.
- Generated numbers, guards, word limits and both PDFs were rebuilt; see the scripts named in README.md.
