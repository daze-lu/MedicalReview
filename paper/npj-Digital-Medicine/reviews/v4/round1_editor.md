# Round 1 (v4) — Handling editor: structure and depth review

Reviewed: `main.pdf` (built 2026-12-17 14:53, read with `pdftotext -layout`), `parts/01`–`06`, `main.tex`,
Table 4 source, `supplementary.pdf` (table list, checklist), `tables/si_rq_ablations.csv`.
Role: is the whole paper organized coherently by RQ1–RQ4 (Introduction motivates each one, Results answer
them in order, Discussion interprets them in the same order, abstract and Table 4 match), does each
paragraph do one job, is anything repeated, is the length right, and are contributions stated
objectively.

**Verdict: nearly ready for the authors' own review.** The four questions are visible in every section,
and the depth order is stated in the Introduction ("from whether and how much … by which mechanism") and
echoed in the Discussion ("the deepest questions, have the thinnest evidence"). Six structural defects
should be fixed first: the Supplementary-information statement is stale; RQ2's sub-questions come in a
different order in each section; Discussion paragraph order breaks the RQ order; Results and Discussion
interpret the same findings twice; two results appear only in the Discussion; and Table 4's cost row does
not match its own k.

## Length (pdftotext word counts; tables and figure legends excluded unless stated)

| Part | Words | Judgment |
|---|---|---|
| Abstract | 150 | At the limit. |
| Introduction | 1,159 | Right length. Paragraph 2 carries four jobs (E-14). |
| Results, prose | 3,459 (+≈2,500 in 6 tables and 2 figure legends ≈ 6,000) | About 450 words too long. RQ1 = 1,205; selection 393; RQ2 588; GRADE 331; RQ4 311. Cuts listed under E-04, E-08, E-09 and E-11. |
| Discussion | 2,096 | Length is fine. The order is not (E-03), and about 200 words are repeated (E-04, E-10). |
| Methods | 4,902 | About 400 words too long. Synthesis alone is 1,506. Cuts listed under E-08 and E-12. |

npj sets no strict limit for systematic reviews (brief v3 §1), so these are proportionality judgments.
Detail is roughly proportional to evidence: RQ1 ≫ RQ2 > RQ4 > RQ3. That fits "detail proportional to
importance" and does not contradict "equal standing". The cuts below remove repetition, not content.

---

## Must fix

**E-01 — necessity / consistency — `main.tex` 81–84 (Supplementary information statement; PDF p. 29)**
The statement lists "Supplementary Tables 1–6" only. The text cites Supplementary Table 7 (δ_base; Results
RQ1, Discussion ¶2, Methods Synthesis, Methods Statistics) and Supplementary Table 8 (ablations; Results
RQ2 and RQ4, Discussion ¶5, Methods Statistics). Both exist in `supplementary.pdf` (lines 2309 and 2349
of the pdftotext output). As written, a reader or editor would conclude that two cited items are missing
from the submission.
Fix: "…Supplementary Tables 1–8: included main-search studies and their status in the primary analysis;
every primary comparison row; descriptive subgroups; risk of bias by domain; amendments and deviations;
PRISMA 2020, PRISMA-S and SWiM checklists; single-agent baselines of the same model and benchmark across
studies; within-study ablations of the number of agents, rounds, and collaboration mechanisms."

**E-02 — depth / consistency — RQ2 sub-questions in a different order in every section**
- Introduction, RQ2 text (`02_introduction.tex` 127–129): cost → agents → self-consistency.
- Introduction ¶4 (91–104): self-consistency → diminishing returns → self-consistency evidence → cost.
- Results §2.5 (`03_results.tex` 280–322): cost → self-consistency → agents/rounds.
- Table 4 (380–389): cost → agents → self-consistency.
- Methods Synthesis, RQ2 (`05_methods.tex` 336–349): cost → agents → H1 → self-consistency.
- Methods Statistics (387–390): self-consistency → agents.
- Discussion ¶4 (`04_discussion.tex` 88–103): self-consistency → cost → agents.

The editor's test "Results answer each in order" fails inside RQ2, and the reader cannot carry one order
from question to answer to interpretation.
Fix: pick one order and use it everywhere. The cheapest choice is the Results order: cost, then
self-consistency, then number of agents. It is logical (cost first; self-consistency is the control for
extra inference; the ablation paragraph then hands over to RQ4's ablations). It requires:
- RQ2 in the Introduction, lightly adapted: "RQ2: At what inference cost is the gain obtained, do
  multi-agent systems outperform self-consistency at the same call budget, and does the gain per added
  agent decline in comparisons that vary only the number of agents or calls?"
- Swapping Table 4's "number of agents" and "self-consistency" rows.
- Reordering Methods Synthesis RQ2 to match.
- Opening Discussion ¶4 with cost.

If the authors' RQ2 wording is frozen, do the opposite: move the agent-number paragraph (Results 311–322)
before the self-consistency paragraph (301–309) and reorder the Discussion.

**E-03 — depth (order) — Discussion paragraph order and paragraph 1's jobs**
(a) ¶6 (`04_discussion.tex` 121–127: prior meta-analysis OR 2.22; the two benchmarking studies) is pure
RQ1 material, but it sits after the RQ3/RQ4 paragraph (105–119). The Discussion thus runs RQ1, RQ1, RQ2,
RQ3+RQ4, RQ1, standard, limitations. Fix: move ¶6 directly after ¶3 (before "The comparison that would
separate collaboration from additional inference…"), or fold its two sentences into ¶2. The Discussion
then reads RQ1 (¶2–4), RQ2, RQ3–RQ4, standard, limitations, conclusion.

(b) ¶1 (40–55) has three jobs: summarize the answers, predict how the interim update will change them,
and restate the sign-test arithmetic. The last two sentences ("Because this report is interim … supply
one") belong to limitations. The sign-test point is already in the Table 4 footnote and in Methods
Statistics, so this is its third appearance. Fix: delete the sign-test sentence. Move the interim
sentence to the start of the evidence-limitations paragraph (143), shortened: "Because this report is
interim, the update should change mainly the size of the primary estimate; the fall against the
strongest reported single agent is measured within each study."

**E-04 — conciseness / depth — Results and Discussion interpret the same findings twice**
Results should state findings; the Discussion should interpret them once. Four near-duplicates:
1. RQ4 interpretation. Results 355–362: "These ablations were designed and reported by the authors …
   Contrasts none of which favored the ablated version are also what selective reporting (D5) or design
   choices tuned on the test items would produce. The ablations show that removing a component lowered
   the accuracy … not that one mechanism is better than another, and none compared mechanisms at equal
   cost." Discussion 111–113 repeats the same argument almost word for word ("Ablations designed and
   reported by a system's authors would show this pattern if unhelpful results went unreported or if
   components were kept because they helped on the test items, so they show that a system depends on its
   components, not that one mechanism is better than another"). Fix: in Results keep the facts plus one
   clause ("all were designed and reported by each system's authors, and none compared mechanisms at
   equal cost"). Keep the reasoning in the Discussion only. Saves about 60 words.
2. External baselines. Results 270–272 ("Because baselines differ between studies by more than the gain
   being estimated, a single-agent result from another study cannot serve as the comparator…") and
   Discussion 66 ("A single-agent result from another paper therefore cannot serve as a comparator…").
   Fix: delete the Results sentence.
3. Call ratios. Results 293–295 ("The call ratios are small because … the selection rule chose the
   baseline closest in cost…") and Discussion 96–98 ("because the selection rule then picked the
   baseline closest in cost … they understate the extra inference"). Fix: keep the mechanism in Results
   (it explains a number) and in the Discussion keep only "so the ratios understate the extra inference".
4. Benchmarking studies. Results 211–216 give the numbers for MedAgentBoard and MedicalAgentsBench "to
   illustrate the range"; Discussion ¶6 interprets them. Acceptable, but the Results sentence is
   interpretive ("illustrate"). Consider cutting it to the numbers, or moving the numbers to the Discussion
   sentence.

**E-05 — completeness / logic — results reported only in the Discussion**
(a) The best-of-k selection analysis is described in Methods Synthesis (`05_methods.tex` 299–304, "Third,
to gauge how far choosing the best…"). Its result (median SE \DvSESingleMedian = 1.9 pp; excess
\DvWinnerLo–\DvWinnerHi = 1.1–2.3 pp) first appears in Discussion 81–85. A pre-specified or post hoc
analysis listed in Methods must have its result in Results. Fix: add one sentence at the end of the
Results paragraph on the paired gap (around 210): "By chance alone, the best of two to five independent
single-agent results would exceed their mean by about \DvWinnerLo\ to \DvWinnerHi\pp\ (median binomial
standard error \DvSESingleMedian\pp; post hoc)." The Discussion then refers back to it.
(b) Discussion 113–115: "Some losses were very large, for example on removing context sharing in
\RqMechContextK studies (Supplementary Table 8)". Results RQ4 gives only the median (+3.5 pp). The claim
is supported: `tables/si_rq_ablations.csv` has m_context rows of +39.6 (ST104) and +41.5 to +45.3 (ST115,
deepseek-r1-distill-llama-70b). But it is a new result, stated without a number or a macro. Fix: add to
Results RQ4 "row-level differences ranged from … to \RqMechRowMax\pp, the largest on removing context
sharing" (needs a new macro in `emit_rq_numbers.py`), or delete the Discussion sentence.

**E-06 — accuracy / figures and tables — Table 4, row "RQ2, cost" (`03_results.tex` 382–384; PDF p. 14)**
k is \StudR = 10 studies, but the result cell gives calls as \DvRCallsRepStudyMin–Max = 1.20–1.60, the
reported-calls studies only (3). The text (Results 289–292) and Table 1 also give ST005's derived call
ratio of 5.00. The cell therefore covers 3 + 2 + 4 = 9 studies against k = 10, and the table the brief
calls "the reader's map" disagrees with Table 1. Fix: "calls 1.20 to 1.60 (3 studies; 5.00 derived for
1)", or add "reported" and a footnote. In the same table, the RQ3 row puts studies ("2 vs 27") in a column
whose footnote says n = comparisons. Write "2 vs 27 studies".

---

## Should fix

**E-07 — depth (order) — Results RQ1 sub-parts out of the question's order (`03_results.tex` 152–272)**
RQ1 asks about size, then the comparator, then baseline variation. The section runs: primary estimate →
post hoc contrasts (+ H2) → S6 → paired gap/kinds → *other sensitivity analyses (Table 3)* → baseline
variation. The S1–S9 paragraph (219–232) sits between the comparator story and baseline variation, which
breaks the thread from "the comparator matters" to "baselines vary across studies too". Fix: move the
"Apart from S6, no sensitivity analysis…" paragraph up, directly after the post hoc contrasts, as
robustness of the size estimate, opening with "No sensitivity analysis other than S6 (below) moved…".
Also move the H2 sentence (180–183) out of the paragraph that opens "Three contrasts made after the data
had been seen". H2 is pre-specified, so it should not sit inside a post hoc list. Make it its own closing
sentence of the size part: "Within studies, the pre-specified question of model size (H2)…".

**E-08 — conciseness — Methods restated in Results (≈250 words)**
- δ_base definition and coarsening: Results 263–268 ("The protocol measures this dispersion … hard subsets
  excluded") repeats Methods 306–315. Keep in Results: "Single-agent baselines for the same benchmark and
  model also differed between studies (δ_base; cells coarsened to benchmark and model because no protocol
  cell reached three studies; Methods)."
- Equal-retrieval re-analysis: the result (+5.0 pp, +3.6 to +6.7; 28 studies) is stated in both Results
  224–226 and Methods 264–267. Keep the number in Results. Methods should describe only the mismatch.
- Self-consistency and ablation admission rules: Results 301–304 and 311–315 repeat Methods 278–280. Cut
  to "(admission as in Methods)".
- RQ3 fallback: Results 330–333 ("As the protocol provides when fewer than three studies…") repeats
  Methods 350–356. Keep the Results clause; cut the Methods sentence to "RQ3 then became a question of
  data availability (analysis plan)".
- Results 158–159 "All confidence intervals come from a bootstrap that resamples studies (Methods…)" and
  157–158 "The first summary gives more weight…; the second gives each study equal weight" restate Methods
  Synthesis and Statistics. Delete both.
- The strongest reported single agent is defined three times (Introduction 84–86, Results S6 paragraph
  ~186–189, Methods 4.5). In Results write "S6 replaced it with the strongest reported single agent".

**E-09 — conciseness — RQ sections reopen with the whole question (`03_results.tex` 152, 280, 326, 338)**
Each RQ subsection opens with a 30–45-word restatement of the full question already printed in the
Introduction (≈150 words in all). Brief v4 §0 asks only that the first sentence *name* the question.
Fix: open with the result and tag it, e.g. RQ1: "Against the matched baseline (RQ1), the median gain over
the \MainN\ comparisons was…"; RQ2: "Of the \MainK\ primary studies, \StudCostAny\ reported some
inference cost (RQ2)…". RQ3 needs its clause "which requires a study that reports the gain on both"; keep
that.

**E-10 — conciseness — "what future studies must do" said three times in the Discussion**
Discussion 116–119 ("The obstacle is structural … Answering RQ2 to RQ4 requires single studies that vary
these factors together…"), ¶7 (the standard, item by item per RQ), and the conclusion's five open
questions (186–195) give the same prescription three times. Fix: delete 118–119 ("Answering RQ2 to RQ4
requires…") and keep "The obstacle is structural…". Shorten the conclusion's open questions to one
sentence per RQ without design detail already in Table 5, e.g. drop "when every configuration is chosen
on a validation split and evaluated over repeated runs on the same items" (that is Table 5's text).
Saves ≈80 words.

**E-11 — conciseness — interim status stated in four places**
The draft banner, Results §2.1 ¶3 (62–71, ≈95 words), Methods 4.1 (92–94) and Discussion ¶1 (see E-03b)
all say the report is interim. Fix: keep the full account in Results §2.1. Methods keeps one clause with
the data-lock date. The Discussion keeps only the limitation sentence moved under E-03b. Also, "11
preprint-only studies have a possible peer-reviewed version … the 4 of them…" (Results 66–71) and "2 of
these 3 have a possible peer-reviewed version" (Results GRADE; repeated in Table 6's reasoning and
Discussion 165–167) can be cut to one mention plus Supplementary Table 1.

**E-12 — conciseness — Methods duplicates inside itself (≈150 words)**
- Methods Statistics ¶1 (387–393): "The comparisons of interest are … for RQ1; … RQ2; … RQ3; … RQ4"
  restates Synthesis's RQ structure, and "Fig. 2 shows every comparison…" is a legend sentence. Delete
  both and keep the quantile and bootstrap details.
- "The analysis and number-generation scripts use Python 3.14 and its standard library only" appears in
  Methods 423 and in Code availability (`06_declarations.tex` 25). Keep one.
- Synthesis 278–283 puts the governing principle ("only a within-study contrast in which one factor
  varies can support a claim that this factor changes the gain") in the middle of the paragraph on
  admission rules for self-consistency and ablations. It organizes RQ2–RQ4. Make it the first sentence
  after the primary-analysis paragraphs, followed by the subgroup/δ_base rule.
- The sentence on the evaluation standard (367–369) is not synthesis. Move it to the end of Reporting
  bias and certainty, or to a footnote of Table 5.

**E-13 — consistency — "scale" means two things (`02_introduction.tex` 124)**
"Its four research questions go from whether and how much, to at what cost and scale, …" uses "scale"
for the number of agents (RQ2). Elsewhere "scale" is model size: Table 1 "Scale band(s)", Methods "scale
band", and H2 (model size), which is reported under RQ1. A reader will expect model scale under RQ2 and
find it under RQ1. Fix: "…to at what cost and with how many agents, for which items, and by which
mechanism."

**E-14 — depth (one job per paragraph) — Introduction ¶2 (61–74)**
This paragraph defines multi-agent systems, lists medical designs, reports the prior review's conclusion,
introduces cost, mentions an orchestrated clinical system (Nori), describes a developer's decision, and
states the framing. The Nori sentence (69–70) breaks the line of argument from cost to "a developer …
would accept its extra cost largely on benchmark evidence". Fix: delete the Nori sentence, or join it to
the developer sentence ("Orchestrated designs are being built for clinical work [14], and a developer who
builds one into a clinical tool would accept its extra cost largely on benchmark evidence."). Consider
splitting the paragraph after the prior-review sentence: ¶2a what these systems are and what is believed;
¶2b cost and the framing question.

**E-15 — objectivity / contribution — Introduction last sentence (`02_introduction.tex` 132–136)**
"…and proposes a minimum evaluation standard, so that developers, reviewers, purchasers, and regulators
can separate a benefit of collaboration from a weak comparator or more computation." The review shows
that the published evidence does *not* allow this separation. The purpose clause reads as a claim that
the review enables it. The list also mixes new contributions (comparator test, baseline variation, map of
within-study evidence) with routine systematic-review practice (certainty rating) without saying the
prior review lacked that practice. Fix: "Beyond the prior review, which took comparators as reported and
did not rate certainty, this review tests how far the gain depends on the comparator and how much
baselines vary across studies, maps the within-study evidence on cost, number of agents, item difficulty,
and mechanism, and proposes a minimum evaluation standard that would let developers, reviewers,
purchasers, and regulators separate a benefit of collaboration from a weak comparator or more
computation." The "did not rate certainty" wording is the checked v3 statement (header line 45); confirm
it before reinstating it.

**E-16 — objectivity — Conclusion (`04_discussion.tex` 182)**
"…the advantage over the strongest reported single agent is compatible with none…". The interval
(−1.0 to +2.7) includes both zero and the MID. Discussion ¶1 states this correctly ("neither establishes
nor excludes"); the conclusion keeps only the half that favors the authors' message. Fix: "…but against
the strongest reported single agent the evidence is compatible both with no advantage and with one of
about the minimal important difference…".

**E-17 — logic — Discussion ¶2 first sentence (`04_discussion.tex` 57)**
"The gain depends on the comparator because single-agent baselines vary, within and across studies."
Variation *across* studies does not cause the within-study dependence on the comparator; it bears on a
different claim, that external baselines are unusable. Fix: "Single-agent baselines vary within and
across studies, with different consequences." Then: within studies → part of the gain is available to a
better-prompted single model; across studies → external baselines cannot serve.

**E-18 — consistency (terminology) — RQ4 unit and object named five ways**
"study-level single-component ablations … favored the full system" (abstract); "contrasts … over the rows
of each study and mechanism" and "12 distinct components" (Results 349–352); "study × factor" (brief) /
"Each study and factor" (Methods 363); "study-by-component contrasts" (Discussion 109); "study-by-mechanism
contrasts" (Table 5 footnote b). "Full system" is used nowhere else; Results and Methods say "reported
system". There is also a substantive mismatch. RQ4 ¶1 counts the eight coded mechanisms. ¶2 counts 12
ablated "components", which include network topology and context sharing, neither among the eight. A
reader cannot tell whether "mechanism" in RQ4 means the eight coded mechanisms. Fix: define "component"
once in Methods (Within-study ablations): "a collaboration component, which may be one of the eight coded
mechanisms or another design element such as topology or context sharing". Then use "study-by-component
contrast" and "reported system" everywhere, abstract included ("all 19 study-by-component ablation
contrasts favored the reported system").

**E-19 — readability / completeness — abstract, RQ2 sentence (`01_title_abstract.tex` 41–42)**
"Against repeated sampling of one model (15 studies): +1.0 (−0.5 to +2.9); 3 at similar cost." The
fragment "3 at similar cost" cannot be parsed (3 what?). RQ2's first sub-question, *at what cost*, has no
answer in the abstract, although Table 4 and the Discussion both treat the scarcity of cost data as a main
finding. Fix within 150 words, e.g. "Only 10 studies reported cost for both arms. Against repeated
sampling of one model (15 studies) the gain was +1.0 (−0.5 to +2.9); only 3 studies compared at similar
cost." (+9 words). Offset by cutting "on text-based examination multiple-choice questions" to "on
examination multiple-choice questions" (−1) and "Paired AI agents screened and extracted under a human
review lead's rules; a pre-specified accuracy-blind rule chose baselines" to "AI-agent pairs screened and
extracted under a human lead's rules; an accuracy-blind rule chose baselines" (−5). Check with the
methods reviewer before changing the R-03 wording. Also replace "full system" with "reported system"
(E-18).

**E-20 — figures and tables / depth — Table 4 lacks RQ1's "why" (`03_results.tex` 375–378)**
The Discussion's main explanatory claim is that the stronger single agent was usually another prompting
style or self-consistency (14 of 24 studies). The paired-gap analysis supports it (median 2.4 pp; 111
comparisons ≥ MID). It appears in neither Table 4 nor the abstract, so the map shows *that* the gain
falls against the strongest single agent but not *why*. Fix: add to the RQ1 "gain and comparator" cell
"; paired gap strongest − matched \RqGapMedian\pp, prompting or self-consistency in \RqStrongPromptOrSC\
of \RqStrongDiffStudies\ studies". The macro name is illustrative; use whichever macro produces the "14".

---

## Consider

**E-21 — Characteristics, reasoning models (`03_results.tex` 87–88).** "Reasoning models … 82 rows from 7
studies" is never used in any RQ section, the Discussion or a table. Under the necessity criterion, drop
it, or link it to a question (e.g. MedicalAgentsBench's comparison of reasoning models with agent
frameworks under RQ1).

**E-22 — Table 5 row order.** Discussion ¶7 maps the standard's items to RQ1 → RQ4. Table 5's rows run RQ1,
RQ2, RQ4, RQ4/RQ1, RQ2, general, general, general, RQ3. Group the rows by question, then put the general
reporting items last, so the table echoes the paragraph.

**E-23 — Risk of bias (`03_results.tex` ~125).** "rated high in 92 and 92 studies, respectively" → "each
rated high in 92 studies". The sentence also switches from the 29 primary studies to all 134 without
signposting; give the primary-study counts (19 and 18, as in Table 2), or say "among all 134 included
studies". The critical-domain rule is stated three times (Results text, Table 2 note, Methods 4.6). Keep
it in the Table 2 note and Methods.

**E-24 — Terminology "hard/easy/easier/other".** The RQ3 wording says "hard and easy items", the abstract
"hard with easier items", and Results and Discussion "hard subsets"/"other item sets". "Other items" is
the accurate term, because the non-hard sets were not selected as easy. Use "hard and other items" in the
abstract, and adapt the Introduction's RQ3 text in the same way if the authors allow.

**E-25 — Per-item predictions said four times** (Results RQ3, Results Reporting practice, Discussion ¶5,
Table 5). Keep it in RQ3 and Table 5. In Reporting practice, drop "which are needed to reanalyze a
comparison or to stratify it by item difficulty".

**E-26 — Two near-budget counts in RQ2.** "18 comparisons from 7 studies" (all comparisons in the R window;
Results 296–299) and "6 comparisons from 3 studies" (self-consistency in the window; 307–309) appear four
lines apart. Readers will confuse them, and the first is not used again. Either delete the 18/7 sentence,
or say in it: "of which 6 (3 studies) were against self-consistency".

**E-27 — Discussion ¶1, RQ2 summary.** It says only that the question "could not be determined". The one
informative RQ2 estimate, +1.0 pp against self-consistency at any cost with an interval including zero,
is left for ¶4. Adding a clause ("against self-consistency at any cost the gain was +1.0 points, interval
including zero") would make ¶1 answer each question at the same level of detail and echo the abstract.

**E-28 — GRADE placement.** GRADE rates the RQ1 estimate only but appears after RQ4 and Reporting practice,
three subsections away from RQ1. The structure is fixed by brief v4 §3, so do not move it. The GRADE
paragraph already says "for the primary estimate of RQ1 only"; that is enough.

---

## Checked and consistent (no action)

- Abstract ↔ Table 4 ↔ Results values for every RQ: \MainMedian/CI, \SensSixMedian/CI, \RqBaseRangeMax,
  \RqSCK/\RqSCMedian/CI/\RqSCNearStudies, \RqDiffBothStudies, \RqMechPairs = \RqMechPairsPos. The one
  mismatch is E-06.
- Intro RQ1–RQ4 wording matches brief v4 §0 (lightly adapted). Methods 4.1 gives the protocol mapping and
  the post-results regrouping. The Discussion limitations repeat the regrouping disclosure.
- The Results subsection order and labels follow brief v4 §3, and each RQ subsection's first sentence
  names its RQ.
- Discussion and limitations length (≈470 words of limitations) is proportionate. The Discussion keeps
  findings and interpretation separate apart from E-04 and E-05.
- Title is 14 words without punctuation; abstract is 150 words.
