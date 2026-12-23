# Round 2 review: clinical and health-system reader (physician-informatician / purchaser)

Reviewer role: a clinician or health-system purchaser who is not an ML specialist. Read: compiled
`main.pdf` (pdftotext -layout), `parts/01`–`05`, `WRITING_BRIEF_v4.md`, round 1 reports and decisions,
compiled `supplementary.pdf` (table numbering only), `tables/si_primary_comparisons.csv`.

**Verdict:** Nearly ready for the authors' own review. The boundary between examination accuracy and
clinical performance is now stated correctly and without over-defence, and the Discussion's first
paragraph and the Conclusion give plain answers. Four items still stop a clinical reader from using the
paper. (1) The abstract does not say what a clinician or purchaser should conclude, and it says nothing
on cost. (2) The gains in percentage points cannot be interpreted because baseline accuracy is never
given. (3) The evaluation standard (Table 5) is scoped and worded for developers, not for the purchasers
it claims to serve. (4) Several terms are used in Results before they are defined.

Round 1 items checked for this role: E-19 is partly fixed: "3 studies compared at similar cost" now
parses, but there is still no cost statement (see K-01). E-18 and C-11 ("reported system", "contrasts")
are fixed. E-24 ("hard with other items") is fixed. F-04 (best-of-k compared with the paired gap) is
fixed and readable. The Supplementary Table numbers cited in the main text (6 baselines, 7 ablations,
8 checklists) match the compiled supplement. They differ from brief v4 §3 (7, 8, 6). That is not an
error in the paper, but the brief should be updated so that later writers do not "correct" the text
back.

---

## Must fix

**K-01 — completeness / readability — Abstract, last two sentences (`parts/01_title_abstract.tex`, `\paperAbstract`)**
What is wrong:
- The abstract ends with an instruction to evaluators ("evaluations need strong single-agent,
  equal-budget controls"). It does not say what a clinician or purchaser should conclude.
- RQ2's first sub-question, *at what cost*, has no answer in the abstract. "Costs rarely reported" was
  dropped for length (header comment, line 26).
- Three results are given in a form a non-specialist cannot read:
  - "a point estimate below the minimal important difference" names the MID without giving its value
    (2.0 pp). It also leaves out what matters to this reader: the interval includes zero.
  - The baseline spread (7.8 to 10.5 points) is given without its meaning: it is larger than the gain.
  - After the first result the numbers carry no unit.

Why it matters: the abstract is all that most clinicians and procurement staff will read. As it stands,
it reports numbers but not the finding that a purchaser needs, namely that the evidence does not separate
collaboration from a weak comparator or from extra computation, and that cost is mostly unreported.

Fix: a proposal of about 150 words (each macro counts as one word; drop "(\MainN\ comparisons)" if
over). Comparative phrases and their guards:
- "compatible with no gain": `SensSixCIlo < 0`.
- "more than the gain": `RqBaseCellsAboveGain == RqBaseCells`.
- "Only \StudCostBoth studies reported cost for both arms": a macro for the 10 studies that give cost for
  both arms, as used in Results §2.5 and Table 5.

> Multi-agent large language model systems reportedly outperform author-chosen single-model comparators
> on medical questions. This interim systematic review searched seven databases and citations of 9
> benchmarks (2022–September 2026) for within-study comparisons on multiple-choice examinations. AI-agent
> pairs screened and extracted under a human lead's rules; a pre-specified accuracy-blind rule chose
> baselines. Across 29 peer-reviewed studies (201 comparisons), the median gain was +4.8 percentage points
> (95% CI +3.1 to +6.3; very low certainty); against the strongest same-model single agent, +1.3 (−1.0 to
> +2.7), compatible with no gain. Same-model, same-benchmark baselines differed between studies by 7.8 to
> 10.5 points, more than the gain. Only 10 studies reported cost for both arms. Against single-model
> repeated sampling (self-consistency; 15 studies): +1.0 (−0.5 to +2.9); 3 compared at similar cost. No
> study compared hard with other items; all 19 component ablations favored the reported system. Gains may
> reflect weak comparators or extra computation rather than collaboration; examination accuracy is not
> clinical performance.

Notes on the proposal:
- "compatible with no gain" replaces "a point estimate below the minimal important difference". It is
  shorter, needs no definition, and is the more important property for this reader. The MID comparison
  stays in Results and in the Discussion.
- If the authors want to keep R-03's exact phrase "under a human review lead's rules", cut "text-based"
  and "(201 comparisons)" instead.

**K-02 — readability / sufficiency of evidence — no baseline accuracy anywhere in the main text (Results §2.2 or §2.4)**
What is wrong: every result is a difference in percentage points. The reader is never told how accurate
the single-agent baselines were. A gain of +4.8 pp means something different at 48% accuracy than at 79%
(near the ceiling, and near or above passing scores). Table 1 and Fig. 2 also give only differences.

Evidence: `tables/si_primary_comparisons.csv` (written by `emit_manuscript_numbers.py`, line ~683),
column `acc_baseline`, 255 primary rows:
- median 71.4%
- IQR 47.7–79.0%
- range 12.2–98.8%
- median multi-agent accuracy 78.3%

Why it matters: this is the clinical reader's first question, and the answer is not trivial. A quarter of
baselines were below 48%, so many comparisons involve models far below the level any clinical user would
consider. The numbers are interpretable only with this anchor.

Fix: emit `\BaseAccMedian`, `\BaseAccQOne`, `\BaseAccQThree` (and optionally min and max) over primary
rows, or over comparisons after tie reduction, which is consistent with the other medians. Then add one
sentence to Results §2.2 after the baseline-type sentence:
> "The matched baselines answered a median of \BaseAccMedian\% of questions correctly (interquartile range
> \BaseAccQOne\ to \BaseAccQThree\%), so the gains below are increments on accuracies that ranged from
> well below to near the ceiling of the benchmarks."

Optionally add a column for baseline accuracy to Table 1.

**K-03 — boundaries / objectivity / actionability — the evaluation standard (Discussion ¶6, `parts/04_discussion.tex`; Table 5)**
The paragraph has three problems.
- (a) Scope overreach. It calls this "a minimum evaluation standard for digital medicine". The standard
  concerns *benchmark comparisons of multi-agent with single-agent systems*. A digital-medicine reader
  will read it as a standard for clinical AI evaluation, which it is not.
- (b) The sentence on clinical transfer is addressed to regulators only ("For regulators, a benchmark
  advantage cannot replace evaluation on the clinical task"). It applies equally to the health systems
  the same paragraph addresses. As written, a purchaser could take a Table 5-compliant benchmark claim as
  sufficient.
- (c) The paragraph says health systems "can ask for the first two" items. For a purchaser the cost row
  (calls, tokens and cost per question for every arm) is at least as important as the self-consistency
  row, and the first two rows do not include it.

Fix (proposed wording):
> "These gaps suggest a minimum standard for benchmark claims that a multi-agent system outperforms a
> single model (Table 5) …
> Developers who make such a claim should report these items, and journals, peer reviewers, and health
> systems assessing a vendor's claim can ask for the first two and for the cost per question of every
> arm. Meeting the standard makes a benchmark comparison fair; it does not show clinical benefit, which
> for health systems and regulators alike requires evaluation on the clinical task a tool is meant for."

In Table 5's title, change "the evaluation standard it motivates" to "the benchmark evaluation standard
it motivates".

**K-04 — readability — terms used in Results before they are defined (npj puts Results before Methods)**
The following are undefined at first use for a non-ML reader:
- "few-shot" (§2.2, line 110 of `parts/03_results.tex`). The Introduction defines only zero-shot.
- "self-refinement" (§2.2, line 108). It is defined only in §2.7.
- "Medprompt" (§2.4, line 258). It is never defined or cited.
- "open-weight" (Table 1 legend).
- "hierarchy" and "early stopping" (§2.7). These are defined only in Methods.
- "cells" (§2.4, baseline-variation paragraph). It is never defined in Results.
- "tie set", which is defined, is then used before the reader needs it.

Fix:
- Few-shot: define it once in the Introduction, next to the existing zero-shot gloss, e.g.
  "(one prompt without worked examples; few-shot prompts include a few)".
- Self-refinement: move its gloss "(an agent revising its own answer)" from §2.7 to its first use in
  §2.2.
- Medprompt: write "chain-of-thought or few-shot prompting, including Medprompt (a combination of both
  with answer-order shuffling) [cite]", or drop "Medprompt".
- Hierarchy and early stopping: in §2.7 write "hierarchy (a coordinator directing other agents)" and
  "early stopping (ending the discussion once agents agree)".
- Cells: in §2.4 write "…so the groups compared (cells) were widened to benchmark and model".
- Also in §2.4, replace "exceeded the primary median gain in 2 of the 2 cells" with "exceeded the
  primary median gain in both cells". Replace "2 cells reached three studies (5 studies; …)" with "2
  benchmark–model cells had baselines from at least three studies (5 studies in all; …)". As written, a
  reader cannot reconcile 2 × ≥3 with 5.

---

## Should fix

**K-05 — readability — Discussion ¶4, health-system sentence (`parts/04_discussion.tex`, "A health system paying for several calls …")**
The current sentence is "… has no evidence that the same calls spent on sampling one model would buy less
accuracy." The negation ("no evidence … would buy less") makes the reader work out the conclusion.
Proposed:
> "A health system paying for several calls per answer (about 2.9 to 11.9 where reported) has no evidence
> that a multi-agent system is more accurate than the same number of calls spent on repeated sampling of
> one model."

**K-06 — readability — Results §2.4, sensitivity paragraph ("Apart from S6 … no sensitivity analysis moved the median gain by the MID")**
- For a clinical reader this is the densest paragraph in the paper. It lists S1, S3, S4, S7, S9, S8, S5
  and S2 in prose with filter details, all of which Table 3 already carries.
- "Applying the equal-retrieval condition that the primary filter had missed" cannot be understood
  without Methods.

Fix: keep one sentence of verdict, e.g. "No sensitivity analysis other than S6 moved the median by the
MID (Table 3)". Add one sentence each on S5 and S8, since these moved it most, and on S2 (empty, and
why). Move the retrieval-filter correction to the Table 3 footnote. This also serves the length target
in round 1 decisions.

**K-07 — accuracy / objectivity — unsupported quantifiers on clinical-validity limitations (Discussion, limitations)**
- "benchmark contamination … was rarely checked": contamination checking was not an extraction item. I
  found no macro and no extraction field for it, so "rarely" has no count behind it.
- "no included study showed that it transfers to clinical tasks" is a claim about all 134 studies. It
  was not, as far as I can find, an extracted item.

These are the two limitations a clinical reader will rely on most. Fix:
- Either give counts, or write "was not assessed in this review, and the benchmarking study [19] found it
  in several open-weight models".
- Write "this review did not assess whether examination gains transfer to clinical tasks" (or give the
  basis for the claim).

Confidence: moderate. If the authors have a source for either claim, cite it.

**K-08 — objectivity — Introduction ¶3 (`parts/02_introduction.tex`), "a developer who builds such a system into a clinical tool would accept its extra cost largely on benchmark evidence"**
This is the clinical motivation of the paper, but it is an assertion about developers' behaviour with no
citation (round 1 E-14 raised the paragraph as "consider"; the sentence is unchanged). Proposed:
> "…and a developer who builds such a system into a clinical tool may have little beyond benchmark
> evidence to justify its extra cost."

**K-09 — readability — what the MID means (Results §2.4, first use of "minimal important difference (MID) of 2.0 pp")**
Methods says, transparently, that the 2.0 pp threshold has "no empirical anchor". A clinician still needs
a sense of scale. Add one clause at first use, e.g. "(about 25 of the 1,273 questions of the MedQA test
set)". This is a fixed property of the benchmark; cite [1]. Alternatively, put it in the Table 6 legend.

---

## Consider

**K-10 — actionability — Table 5 has no row a purchaser needs beyond accuracy and cost.**
Two items are candidates:
- Latency. Sequential calls lengthen response time, and the evaluated systems made 2.9 to 11.9 calls per
  question.
- A contamination check. It is named as a limitation but has no row.

If neither was extracted, add them with the existing "Not assessed" footnote, or state in the
Discussion that the standard covers only what was found in this review.

**K-11 — conclusion, last sentence (`parts/04_discussion.tex`).**
The conclusion already says that a benchmark gain "should not be taken as evidence that collaboration
between agents improves accuracy, still less that it improves clinical decisions". That is the right
clinical message. Adding "or as a reason to pay for several model calls per answer" would close the loop
for the purchaser without new claims, since it is supported by K-05's evidence.

**K-12 — readability — study identifiers (ST022, ST104, ST115, ST059 …) in the prose of Results §2.4 and §2.7.**
Where the reference number is also given, the ST code is redundant for the reader. Keep the ST codes in
tables, and use "[ref]" or "two studies that followed one published protocol [30, 33]" in prose.

---

## Checked for this role and adequate (no action)

- **Introduction ¶1, surrogate framing.** It states the surrogate limitation once, with evidence [4, 5],
  without over-defence.
- **GRADE paragraph.** It gives a plain-language meaning of "very low" certainty, and the indirectness
  downgrade is explained in clinical terms.
- **Discussion ¶1.** It answers RQ1–RQ4 in plain sentences, in depth order. "Neither establishes nor
  excludes an advantage" is balanced.
- **Results §2.5, cost.** It explains why the call ratios understate the extra inference (the baseline
  was itself multi-call). This is the key caveat for a purchaser and is stated once in Results and
  interpreted once in the Discussion.
- **Conclusion.** The scope ("medical examination questions", "very low certainty", "still less …
  clinical decisions") neither overreaches nor over-defends.
