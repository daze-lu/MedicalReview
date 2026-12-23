# Round 2 (v4): copy editor and consistency checker

Sources: `main.pdf` (18:59 build, 33 pp, `pdftotext -layout`), `supplementary.pdf`, `parts/*.tex`, `main.tex`,
`build_supplementary.py`, `si_amendments_en.csv`, `numbers_rq.tex` and its manifest. Line numbers refer to the
`parts/` files unless "PDF" is stated. Round 1 decisions were checked and are not raised again when they were applied.

**Verdict: ready for the authors' own review after the must-fix items below.** All of them are small. The structure meets
npj rules: no subheadings in the Introduction or Discussion, Methods last with Statistics and reproducibility, and a
14-word title without punctuation. Every "(Results/Methods, <section name>)" cross-reference matches an existing
heading, and no old `sec:results-*` label is cited. Supplementary Tables 1–8 are cited consistently in the main text,
the SI statement, the supplement and the checklist (see C-01 on the numbering). The remaining problems are terminology
drift, a few unit and count mixes, the abstract length, and process artifacts in the supplement captions.

---

## Must fix

**C-01: necessity/consistency. Supplementary Table numbering differs from brief v4 §3 and round-1 decisions.**
The manuscript and supplement use 6 = baselines, 7 = ablations and 8 = checklists. Brief v4 §3 fixed 6 = checklists,
7 = baselines and 8 = ablations, and `round1_decisions.md` ("Supplementary Table 7 gains a column `like_for_like`",
"Table 8 cost provenance") uses the brief's numbers. The draft is internally consistent. I checked Results L273/L301/L347, Discussion L92/L136,
Methods L332/L385, Methods 4.1 (PDF p. 19), `main.tex` L81–87 and the PRISMA checklist
locations (items 19, 20c, SWiM 5 and 7).
Fix: the authors confirm the draft's order. Update brief v4 §3 so that later writers and reviewers do not "correct"
the draft back to the brief's numbers. Intro L161 should also cite the table directly:
"(checklists in the Supplementary Information)" → "(Supplementary Table 8)". This is decision C-04, which was not
applied in the Introduction.

**C-02: npj style. The abstract is 151 words (`01_title_abstract.tex` L54–66).**
Count by `pdftotext` and `wc` after rejoining hyphens broken at line ends; each macro counts as one word. The limit is 150.
- Terminology fix with no change in length: "against the strongest same-model single agent" → "against the strongest
  reported single agent". The abstract is the only place that uses a third name for this comparator.
- Same-length fix: "author-chosen single-model comparators" → "author-chosen single-agent comparators". The paper's
  term is single agent; "single-model" is kept only for self-consistency.
- To save one word: "all 19 single-component ablation contrasts favored" → "all 19 component-ablation contrasts favored",
  or delete "text-based". Do not touch the guarded phrases ("a point estimate below…", "No primary study").

**C-03: consistency. Units in the Discussion: "points" vs "pp".**
Results, tables and Methods use "pp". The Discussion defines "percentage points" (L65) and then writes "points"
seven times (L66, 67, 90, 116 ×2, 123) and "pp" once (L173, "by only \DvShiftNineAbs\pp").
Fix: L65 "\MainMedian\ percentage points," → "\MainMedian\ percentage points (pp),". Then change every later
"points" to "pp", including L123 "by 1.3 and 2.7 points" → "by 1.3 and 2.7 pp". In Results L166, add the definition
at the first use in running text: "\MainMedian\pp\" → "\MainMedian\ percentage points (pp)". At present "pp" is
defined only in the Table 1 legend and in Methods.

**C-04: consistency. "Component", "factor" and "mechanism" are mixed in one sentence (Results L347–350) and in Supplementary Table 7.**
- Results L347–350, before: "They covered \RqMechFactors\ distinct components, none ablated in more than \RqMechMaxK\
  studies (answer aggregation, context sharing, debate, expert recruitment, hierarchy, topology, and verification,
  \RqMechFactorsAtMax\ factors, were each ablated in \RqMechMaxK)."
  After: "They covered \RqMechFactors\ components. None was ablated in more than \RqMechMaxK\ studies, and
  \RqMechFactorsAtMax\ were ablated in \RqMechMaxK: answer aggregation, context sharing, debate, expert recruitment,
  hierarchy, topology, and verification."
- Supplementary Table 7 (`build_supplementary.py` L802, L812). The title is "…ablations of the number of agents, rounds
  and collaboration mechanisms" and panel b reads "collaboration mechanisms (… 12 factors; RQ4)". Methods (L242–247)
  defines the RQ4 unit as a collaboration *component*, which is either one of the eight coded mechanisms or another
  design element. Fix: change the title to "…number of agents, rounds and collaboration components" (the SI statement
  in `main.tex` L86 too). Panel b becomes "collaboration components (… 12 components; RQ4)". The caption's
  "Factors: answer aggregation, …" becomes "Components: …".
- Methods L383 (PDF p. 25) "reported system minus ablated variant" → "reported system minus ablated version". Results,
  Table 5 and the supplement all say "ablated version".

**C-05: necessity. Internal codes and file paths in reader-facing supplement text.**
- Supplementary Table 5, row A-009 (`si_amendments_en.csv` L9): "criterion C-2 (…), C-3 (…) and C-4 (…)". These C-codes
  are screening-instruction numbers that a reader cannot find. Before → after: "criterion C-2 (a second LLM must
  adjudicate…), C-3 (…) and C-4 (abstract-only reports)" → "criteria that a second LLM must adjudicate the content of
  another agent's output, that in-house objective medical examination scales are included and flagged, and that
  abstract-only reports are handled as …". Keep the wording of each criterion and drop the codes.
- The supplement captions name repository files and generator scripts:
  - Supplementary Table 1: "screening/S3/study_groups.csv", "analysis/outputs/exclusion_decomposition.csv"
  - Supplementary Table 2: "tables/si_primary_comparisons.csv, written by emit_manuscript_numbers.py"
  - Supplementary Table 4: "protocol/rob_final_batch01--03.csv"
  - Supplementary Table 5: "protocol/amendments.csv"
  - Supplementary Tables 6 and 7: "Data: tables/si_rq_….csv, written by emit_rq_numbers.py"

  These are locatable only once the repository is deposited. Fix: write "(deposited data; file `…`)" once per caption
  and drop "written by …py".
- The draft banner (`main.tex` L48) names emit_manuscript_numbers.py and emit_derived_numbers.py but not
  emit_rq_numbers.py, which now generates the RQ numbers. Add it, or say "numbers are regenerated by the analysis
  scripts". The banner must go before submission.

**C-06: consistency. "Coarsened" vs "widened" for the δ_base cells.**
Methods L322 and Supplementary Tables 5 and 6 say "coarsened". Results L270 says "widened" and the Discussion
(L186) says "coarsened". Fix: Results L270 "so cells were widened to benchmark and model" → "so cells were coarsened
to benchmark and model".

**C-07: accuracy/consistency. A fact appears only in the Discussion.**
Discussion L180–181: "the coordinating agent introduced three factual errors into rating rules, which the assessment
agents found and corrected". Methods does not report this event. The same agent is also named three ways:
"AI execution agent" (Methods L188), "an AI agent authorized by the review lead" (Discussion L178) and "the coordinating
agent" (Discussion L180).
Fix: add one clause to Methods 4.6, after "Rules added during rating (instrument versions 3.2 to 3.4) applied to all
studies" (L269): "three of them first contained factual errors introduced by the execution agent, which the assessment agents
found and corrected". Then use "execution agent" in the Discussion: "the coordinating agent" → "the execution agent".

**C-08: consistency. "Medprompt" is uncited and dropped in the Discussion.**
Results L258 and Methods L313 name "Medprompt" without a citation or a gloss. Discussion L82 lists the same class as
"a chain-of-thought, few-shot, or self-consistency configuration", without Medprompt.
Fix: cite Medprompt (Nori et al., 2023, arXiv:2311.16452; it is not in refs.bib) at its first use in Results. Better,
gloss it once: "Medprompt (few-shot chain-of-thought with choice shuffling and ensembling)". Discussion L82–83 →
"the strongest was a prompting (chain-of-thought, few-shot, or Medprompt) or self-consistency configuration". This
mirrors Table 4's "a prompting or self-consistency configuration".

---

## Should fix

**C-09: consistency. Rows vs comparisons in adjacent sentences (Results L313–317, PDF p. 11–12).**
"\RqSCN\ comparisons … One benchmarking study supplied \RqSCTopStudyRows\ of the \RqSCRowsAll\ rows". The 116 appears
without introduction next to the 109. Fix: "…supplied 30 of the 116 self-consistency rows (before tie sets were
reduced)". Another fix is to report its share of the 109 comparisons, if a macro exists.
The same mix occurs between Results L200 ("identical values in \RqSharedDupRows\ primary rows") and Methods L336–337
("each primary comparison that repeats another study… counted once"). The macro counts rows (manifest: "primary rows
that repeat another study's values"). Fix: Methods → "each primary row that repeats…".

**C-10: conciseness/consistency. Two near-budget counts (Results L297–298 vs L318–320; E-26 not applied).**
"A near-budget window … held \DvNearBudgetRows\ primary rows from \DvNearBudgetStudies\ studies" comes 20 lines before
"in the near-budget window there were \RqSCNearRows\ rows from \RqSCNearStudies\ studies". The first count is not used
again (not in Table 4 or the Discussion). Fix: delete L297–298. Move the window definition ("set after the data had
been seen; R between 0.8 and 1.25 in any unit") to the self-consistency sentence: "in a near-budget window set post hoc
(R 0.8 to 1.25, any unit) there were …".

**C-11: consistency. The equal-budget idea has six names.**
The variants are "same inference budget" (Intro RQ2), "same budget" (Discussion L114, L199), "equal budget" (Methods
L366), "equal cost" (Results RQ4, Discussion L132), "near-equal cost in any unit" (Discussion L115), "similar cost"
(abstract) and "near the same cost (any unit)" (Table 5).
Fix: use "the same inference budget" for the design requirement (Intro, Discussion L114 and L199, conclusion). Use
"near-equal cost (R 0.8 to 1.25, any unit)" for the post hoc window (Results, Table 4 note, Discussion L115,
Table 5 "near-equal cost (any unit) in 3"). Leave the abstract's "similar cost" for length, or change it to "near-equal
cost" at the same word count.

**C-12: conciseness. Count-of-all and zero-count constructions.**
- Results L168–169: "\SignPos\ were positive, \SignNeg\ negative, and \SignZero\ zero" → "25 were positive and 4
  negative (none zero)".
- Results L140: "\RobPrimaryHigh\ were at high risk and \RobPrimaryLow\ at low risk" → "18 were at high risk and none at
  low risk".
- Results L275: "exceeded the primary median gain in \RqBaseCellsAboveGain\ of the \RqBaseCells\ cells" → "exceeded the
  primary median gain in both cells". Table 4 should say the same ("above the primary median gain in both cells").
- Results L351–352: "\RqMechPairsPos\ of the \RqMechPairs\ study-by-component contrasts favored the reported system and
  \RqMechPairsNeg\ the ablated version" → "all \RqMechPairs\ study-by-component contrasts favored the reported system".
  The abstract already words it this way, and the guard RqMechPairsNeg == 0 exists.
- Results L203: "and in \RqScaleSmallerBetter\ of them the gain was larger" → "and in both the gain was larger".

Each of these needs a guard, either equality of the two macros or a zero check, if it is not already asserted.

**C-13: consistency. Shares are given in different formats in the same paragraph (Results L238–239).**
"Of the comparisons, 39% reached the MID and 76 were negative, and 11 studies had a negative median". This sentence
mixes a percentage, a count and a study count, while the primary paragraph (L170–171) gives counts and then a share.
Fix: "Of the 201 comparisons, 39% reached the MID and 76 were negative; 11 studies had a negative median." At minimum,
replace the double "and" with a semicolon.

**C-14: consistency/terminology. "Post hoc" vs "made after the data had been seen".**
Results L174: "Three contrasts made after the data had been seen qualify this estimate." Methods calls the same
analyses "post hoc" (L304), as do Results elsewhere. Fix: "Three post hoc contrasts qualify this estimate."

**C-15: consistency. Internal process wording in Methods.**
"After an internal review of the draft, with the results seen" (L327), "excluded after internal fact-checking" (L361)
and "(the second added after internal review)" (L365) refer to a process that the reader cannot locate.
Fixes:
- L327 → "After the results had been seen, cells were restricted post hoc to like-for-like baselines".
- L361 → "a row coded as fewer rounds that also removed an agent changes two factors and was excluded".
- L365 → "(the second added post hoc)".

The post hoc status remains stated, and Supplementary Table 5 already records these as deviations.

**C-16: readability. Opaque phrases in Methods.**
- L300–301: "applying the equal-access condition under both codings" uses a term ("equal-access") that is not the
  equal-retrieval condition named three lines earlier, and an opaque "both codings". Fix: "with the equal-retrieval
  condition applied (as in L280–282)".
- L348: "a conclusion changed if the pooled gain moved by at least the MID". No pooling was done. Fix: "…if the median
  gain moved…". L350 "The protocol does not name the pooling level" → "The protocol does not name the summary level".
- L352–354: "S8, S9, and the peer-reviewed versus preprint-only comparison use reconciled studies only; 23 to 26 and
  5 to 6 further studies, respectively, met their criteria". That is three items for two values. Fix: "…; 23 to 26
  further studies met the criteria of S8 and of the preprint comparison, and 5 to 6 those of S9, in the unreconciled
  tables (range across the two extraction agents)".
- L118: "(4) compared the system with a single-agent baseline or an internal ablation" → "…or a within-study ablation".
  This is the brief's term.

**C-17: conciseness. Over-citation of one cross-reference in the Discussion.**
"(Results, Size of the gain and dependence on the comparator)" appears four times (L87, L102, L106, L184). Two of
them fall in one paragraph. Fix: keep it at L87. At L102 and L106 delete it, because the paragraph is plainly about RQ1
results. At L184 write "(Results, RQ1 section)" or delete it.

**C-18: objectivity/consistency. The Discussion asserts what Results hedges (agent-number direction).**
Results L305: "so the direction may mainly reflect which agent count the authors chose". Discussion L112–113: "so the
direction of each ablation mainly reflects which agent count they chose to report". Fix: Discussion → "so the
direction of each ablation may reflect which agent count they chose to report".

**C-19: conciseness. The Discussion restates Results and Introduction content (decision E-03).**
- L117–118: "A health system paying for several calls per answer (about \DvCallsAbsStudyMin\ to \DvCallsAbsStudyMax\
  where reported)". The range repeats Results L296, and "about" is wrong with exact study medians. Fix: "A health
  system paying for several calls per answer has no evidence…".
- L119–125 repeat the three general-domain findings already given in Intro L137–140 and L152–154 (Huang, Choi,
  Wunderlich), including "1.3 and 2.7". Fix, saving about 55 words: "General-domain studies disagree on whether debate
  beats self-consistency at equal cost [24, 25, 27]; the medical evidence lacks the controls needed to adjudicate
  between them."
- L155–157: "the update may change the size of the primary estimate, but the fall against the strongest reported single
  agent, measured within each study, should change little unless the new studies differ from those analyzed". The
  last clause is circular. Fix: "Because this report is interim (Results, Study selection), the update may change
  these estimates."
- Results L469–470: "The fixed downgrade for indirectness reflects that accuracy on examination questions is a
  surrogate for clinical performance." The same point is in Methods 4.8, Table 6 ("Fixed −1 for a surrogate outcome")
  and Discussion limitation 1. Delete it from Results.

**C-20: terminology. Systems built from different models are named five ways.**
The variants are "systems built from several different models" (Results L179), "systems built from different models"
(L341), "a combination of different models" (L338), "a system of different models" (Intro L154), "systems built from
several models" (Discussion L83, L100) and "heterogeneous models" (Methods L254, Supplementary Table 3).
Fix: use "systems built from different models" in prose. Give the mechanism label once, in Methods L255:
"heterogeneous models (agents built on different LLMs)". Results L338: "a combination of different models in
\SubgMechHeteroK" → "heterogeneous models in \SubgMechHeteroK".

**C-21: npj reference style.** Nature/npj references use abbreviated journal names, and the conference entries here are
inconsistent:
- Full journal names. [5] and [50] "Nature Medicine" → "Nat. Med."; [12] → "J. Am. Med. Inform. Assoc."; [55] →
  "J. Clin. Epidemiol."; [52] → "Syst. Rev."; [1] → "Appl. Sci."; [9] → "Cell Rep. Med.".
- [23] "Advances in Neural Information Processing Systems, Vol. 35, 24824–24837" → "Advances in Neural Information
  Processing Systems 35, 24824–24837 (2022)", as in [13], [18] and [48].
- ICLR ordinals are mixed: "Ninth"/"Eleventh" in [3] and [22], "12th"/"13th" in [24] and [26], and none in [40].
  Use one form.
- [38] "ICASSP 2026 - 2026 IEEE International Conference…" → "2026 IEEE International Conference on Acoustics, Speech
  and Signal Processing (ICASSP)", without the repeated name and hyphen.
- [46] "…Data Mining V.2" → "…Data Mining, Vol. 2".

Initial submission is format-free, so this is should-fix rather than must-fix.

**C-22: US spelling.** Methods L371 "labelled" → "labeled". No other British spellings appear in the authors' text.
The ones that do appear are in quoted titles ("randomised" in [56] and [57], "Towards"), in search-strategy notes and
in npj's own "Acknowledgements" heading, and should stay.

**C-23: consistency. The supplement names the S6 comparator differently.**
Supplementary Table 2 legend (`build_supplementary.py` L578): "Best, accuracy of the most accurate single agent
reported (S6)" → "Best, accuracy of the strongest reported single agent (S6)". Supplementary Table 7 panel a has
"3 vs 1 agents" and "5 vs 1 agents" → "3 vs 1 agent", "5 vs 1 agent". Alternatively write "3 agents vs 1".

**C-24: consistency. Protocol questions are named differently in Methods and in Supplementary Table 5.**
Methods L93–101 call them "the protocol's first/second/third/fourth sub-question". Supplementary Table 5 (deviation of
2026-12-17) says "its RQ1", "protocol RQ2", "protocol RQ4" and "protocol RQ3". Next to the manuscript's own RQ1–RQ4,
"protocol RQ1" invites confusion. Fix in `si_amendments_en.csv`: "the protocol's first sub-question (spread of
single-agent baselines across studies)", "the second sub-question with H1 and H4 forms RQ2", and so on, matching
Methods.

---

## Consider

- **C-25: readability, Results 2.1 L62.** "(X1, \FlowExclXOne) … (X2, …)": the reason codes are defined only later, in
  Methods 4.2. Drop the codes in Results ("not LLM multi-agent systems (250) or not examination multiple-choice tasks
  (153)"). Fig. 1 does without them.
- **C-26: readability, Intro L105–109.** The sentence runs on after the citation: "…on the cost of tests [16], and a
  developer who builds such a system into a clinical tool would accept its extra cost largely on benchmark evidence."
  Split it: "…cost of tests [16]. A developer who builds such a system into a clinical tool would accept its extra
  cost largely on benchmark evidence."
- **C-27: readability, Intro L152.** "In general reasoning benchmarks, one of them a medical MMLU subset, majority
  voting…" → "On seven benchmarks, one of them a medical MMLU subset, majority voting…". This matches Discussion L121.
- **C-28: one job per paragraph, Discussion ¶2 (L76–95).** The paragraph does three jobs: the prior review, the
  within-study comparator, and between-study baselines. Start a new paragraph at "Across studies, baselines of the same
  kind…" (L88).
- **C-29: terminology, Discussion L109.** "For RQ2, where cost was reported…": the brief allows RQ labels in the
  Discussion only in parentheses. Fix: "On cost, where it was reported for both arms…".
- **C-30: Methods 4.6 L261.** The domain names differ from Table 2: "D2, transparency of the evaluation set and
  sampling" vs "evaluation set and sampling", and "D4, randomness (at least two runs with dispersion)" vs "randomness
  and uncertainty". Lead with Table 2's names and put the criterion in parentheses: "D4, randomness and uncertainty
  (at least two runs with dispersion)".
- **C-31: task wording varies.** The variants are "text-based medical examination-style multiple-choice benchmark",
  "examination multiple-choice task", "examination-style multiple-choice result" and "multiple-choice examinations".
  The variation is tolerable. "Medical examination multiple-choice questions" could be the one running-text form.
- **C-32: section numbering.** The `sn-nature` option numbers headings ("1 Introduction", "2.1 Study selection"), but
  npj articles are unnumbered. Fix at first revision; it is not needed at initial submission.
- **C-33: study identifiers in prose.** ST022, ST104/ST115, ST059, ST005 and ST008 appear in Results, Methods and
  Competing interests. They are defined in Supplementary Table 1, so they are locatable. Where a reference exists,
  "ST104 and ST115" could read "two studies [30, 33]".

## Checked and consistent (no action)

- No subheadings in the Introduction or Discussion. Methods is last and contains Statistics and reproducibility. Data
  availability and Code availability are separate sections before the References.
- The title is 14 words, without colon or question mark.
- Results subsections are in the brief's order. The first sentence of each RQ subsection names its question (RQ1:
  L166; RQ2: L285; RQ3: L324; RQ4: L334). RQ2 runs cost → number of agents → self-consistency in Results, Table 4,
  Methods and the Discussion.
- "Matched baseline", "strongest reported single agent" (apart from the abstract, C-02), "cost ratio R",
  "within-study ablation", "hard subset", "minimal important difference (MID)" and "tie set" are used consistently.
  "Type B" appears only in Methods L242, as the brief allows.
- No E-0xx or D-0xx IDs, no leaked comments, and no "??" or undefined references appear in either PDF. The A-0xx
  amendment IDs in Methods are resolvable in Supplementary Table 5.
- Self-consistency is defined in the Introduction (L134–137) and in Methods (L123). The abstract glosses it.
- The sign-test explanation appears in Methods 4.9 and the Table 4 footnote only, as decided.
