# Round 1 (v3) changes — agent C-1 (abstract, Introduction, Discussion)

Files: `parts/01_title_abstract.tex`, `parts/02_introduction.tex`, `parts/04_discussion.tex`.
Line numbers refer to the files as saved by C-1. Nothing was built.

## Word counts (comments removed; macro = 1 word)

| Part | build_npj.py counter (citation keys count) | Without `\citep{}` | Target |
|---|---|---|---|
| Abstract | 149 | 149 | ≤150 |
| Introduction | 910 | 866 | 750–850 (plan) / 700–900 (brief) |
| Discussion | 1,417 | 1,403 | 1,200–1,400 |

## Abstract (`parts/01_title_abstract.tex`)

| Finding | Change | Line |
|---|---|---|
| ED-02 Fix 1, ED-04c | Replaced with the ED-02 Fix 1 text: "This interim systematic review…"; "repeated sampling of one model at similar cost" in place of "self-consistency"; "a pre-specified rule blind to accuracy"; surrogate sentence "Examination accuracy is not clinical performance" | 19–31 |
| R-03 | "Paired AI agents screened and extracted under a human review lead's rules" (no "in duplicate under a human review lead") | 23 |
| G-02 | "a point estimate below the minimal important difference (\MID\ points)" (S6 interval includes the MID) | 27 |
| ED-10/F12 | Benchmark count now `\CitBenchmarks` instead of typed "nine" | 22 |
| Header | Comment updated (sources of each change); data-lock date not added (no space) | 1–11 |

## Introduction (`parts/02_introduction.tex`)

| Finding | Change | Line |
|---|---|---|
| ED-07 | `bedi2025testing`: knowledge/licensing-exam questions the most common task, nearly all measured accuracy, few used real patient data | 25–27 |
| ED-07 | `hager2024clinical`: on real patient cases, LLMs diagnosed less accurately than physicians and did not follow guidelines (supports "only a surrogate") | 27–31 |
| ED-07 | `nori2026sequential`: "Orchestrated designs … one that simulates a panel of physicians was evaluated on diagnostic accuracy and on the cost of tests" (not called multi-agent; no numbers); adoption sentence softened to "would accept" | 42–46 |
| C5 | Definition cites only `guo2024survey,tran2025survey`; `st080`, `ma2509`, `st002` dropped (ma2509 now unused here) | 34–36 |
| C1 | Wunderlich: "on MMLU-Pro and BBH, at equal compute, … exceeded self-consistency by 1.3 and 2.7 percentage points, with the advantage persisting on harder tasks" | 65–67 |
| ED-12 | Brown/Snell merged into one sentence | 61–62 |
| ED-14 | Self-consistency and early stopping each defined once here | 41, 58–60 |
| F3 | Prior-review sentence: "It took each study's comparator as reported and did not test how far the gain depends on that choice; it summarized cost for two studies but did not relate the gain to inference cost across comparisons, and it did not rate the certainty of the evidence." | 77–79 |
| ED-08 | "derives" → "proposes a minimum evaluation standard" | 89–91 |
| ED-12 (length) | Benchmarking-study sentences merged; three-question paragraph condensed; design list shortened; uncited "repeated runs" clause dropped | 71–74, 81–91 |

## Discussion (`parts/04_discussion.tex`)

| Finding | Change | Line |
|---|---|---|
| F4 | Stale "Not asserted … part, but probably not all" header comment deleted; header rewritten | 1–14 |
| ED-01c, ED-02 Fix 3 | Para 1 ends with the interim pointer (Results, Study selection) and the expectation: update mainly changes the size of the primary estimate; the within-study S6 fall changes only if new studies differ. Counts removed from the process-limitations paragraph | 24–26 |
| G-02 | "an interval that includes both zero and the MID" (assert at `emit_derived_numbers.py:307`) | 21–22 |
| ED-09/R-04 | All `Section~\ref` → `(Methods, \nameref{…})` / `(Results, \nameref{…})` | 24, 30–31, 35–36, 44, 51, 62, 90, 93, 99, 105, 110 |
| ED-06a | Best-of-k paragraph points to Methods, Synthesis for the calculation; row count `\DvSEDiffRows` moved out | 41–44 |
| R-02 | "This excess is relative to the mean of the results, not to the matched baseline, and the number of results compared is assumed" | 44–46 |
| R-01 | "Where cost was reported, the selection rule picked the baseline closest in cost, so it may have chosen costlier, and possibly stronger, baselines" | 51–53 |
| ED-11b | Calls range removed from the cost paragraph (pointer to Results, Inference cost); `\DvNearBudgetSCStudies` kept as the one figure | 49–55 |
| ED-14 | Self-consistency definition dropped from Discussion | 49 |
| C1 | "debate added little beyond voting [Huang, Choi], whereas one compute-matched study found gains of 1 to 3 points … [Wunderlich]. The medical evidence cannot adjudicate between these results…" | 63–67 |
| ED-11 (length) | Prior-review overlap sentence (st008, study list) condensed to "not restricted to examination benchmarks"; Wang sentence dropped (in Intro) | 57–60 |
| ED-08 | "the gaps suggest a minimum evaluation standard"; positioning: complements general reporting guidelines for LLM studies such as TRIPOD-LLM (`gallifant2025tripodllm`) by addressing comparator choice and compute matching; `kapoor2024agents` kept. No claim about TRIPOD-LLM content beyond §6 | 69–73 |
| ED-11a | Eight-item list replaced by "report the items in Table 4, above all the strongest single agent … and a self-consistency control at the same call and token budget" | 73–77 |
| F7 | "in the \DvCallsAbsStudies\ studies that reported it, a multi-agent answer took about \DvCallsAbsStudyMin\ to \DvCallsAbsStudyMax\ model calls" | 77–79 |
| ED-11c | Preprint counts and medians replaced by "reported smaller gains (Results, Reporting bias…)" | 89–90 |
| F8 | "some could enter the primary analysis after reconciliation if a peer-reviewed version is confirmed" | 91–92 |
| M-12 | "Pairs of AI agents built on the same model" | 98 |
| ED-04 | "extracted values were checked against their sources by AI agents, not by a human"; spot check stated as "of exclusions" (as in Methods) and not completed | 100–103 |
| G-04 | "the coordinating agent introduced three factual errors into rating rules, which the assessment agents found and corrected" | 103–104 |
| ED-06d | `\ArmAMedian`/`\ArmBMedian` removed; pointer "differed by about the MID (Methods, Data collection…)" | 104–106 |
| ED-11d | Deviation list kept without explanatory clauses; added which matters most: the post hoc S6 definition and corrections, with the unchanged verdict (Results, Dependence on the comparator) | 106–113 |
| ED-11/ED-12 (length) | Conclusion: dropped the restatement of what gains combine, the `\StudDiffStratified` sentence (in Results) and the per-item-predictions sentence | 115–127 |

## Notes for the merger

- Comparative wording that relies on asserts being added by work order A: "the verdict was the same
  before the corrections" (S6 pre-correction robust flag), "differed by about the MID" (arm medians),
  "part, but probably not all" (existing winner's-curse assert).
- Discussion para 3 points to Methods, Synthesis for the best-of-k method (added by C-3, ED-06a).
- `ma2509` is no longer cited in the Introduction; delete the entry if no other part cites it (C5).
- Keys used and not yet in `refs.bib` at the time of writing: `bedi2025testing`, `hager2024clinical`,
  `nori2026sequential`, `gallifant2025tripodllm`.
