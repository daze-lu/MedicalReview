# Round 1 (v3), handling editor: scope, format, structure, interim status (2026-12-16)

Role: Associate Editor, npj Digital Medicine. The question is whether this systematic review is in scope and
ready to go to peer review, and whether it follows the Article format.

Read: `REVIEW_BRIEF.md`, `WRITING_BRIEF_v3.md`, `main.tex`, `parts/01`–`06`, `figures/prisma_flow.tex`,
`figures/per_study_fig.tex`, `main.pdf` (28 pp, built 13:30), `main.bbl`, `supplementary.pdf` (34 pp), the
`numbers*_manifest.json` entries cited below, and `paper/ieee-tai/reviews/round3_response.md`, so that TAI
decisions are not reopened without a reason. Word counts below exclude comments, tables and legends, and
count each macro as one word.

## Editorial verdict

**In scope, but not ready to send for review in its current form.**

- **Scope.** The paper is meta-research on how clinical AI is evaluated, and it ends in a reporting
  checklist. That fits the journal's interest in "evaluation and governance" of clinical AI. It is not an
  off-the-shelf-model study.
- **Main message.** The findings that gains depend on the comparator and that inference cost goes
  unmeasured are useful to evaluators, informatics leaders and journal editors. Exam MCQ accuracy is
  correctly called a surrogate, and is downgraded for it, in five places.
- **What stops it going to review.** Three things:
  1. The report is interim. Up to about a third more evidence may be added, and the disclosure is spread
     across the paper (ED-01, ED-02).
  2. No human checked any value behind the two headline estimates (ED-04).
  3. Author-only items that reviewers need are still placeholders: the models behind the AI agents, the
     registration, and data/code access (ED-13).
- **Format.** Compliant apart from Fig. 2, which shows study medians, not the full data distribution
  (ED-05), and some cross-reference and number-format details (ED-09, ED-10).

## Format compliance (npj Article)

| Rule | Status | Evidence |
|---|---|---|
| Title ≤15 words, no punctuation | ✓ | 14 words; hyphens only (`01_title_abstract.tex:19`) |
| Abstract ≤150 words, unstructured | ✓ | 149 words (`01:25–37`) |
| Introduction without subheadings | ✓ | `02_introduction.tex`, one `\section` |
| Results with subheadings | ✓ | 10 subsections |
| Discussion without subheadings; no Limitations or Conclusions section | ✓ | Limitations are paragraphs 7–8; the conclusion is paragraph 9, "In conclusion" |
| Methods last, with subheadings, incl. Statistics and reproducibility | ✓ | §4.1–4.10; §4.9 |
| All methods in main text | ✗ partly | Three analyses in Results/Discussion have no Methods description (ED-06) |
| LLM use documented in Methods | ✓ partly | §4.10 exists, but the models and versions are `\authortodo` (ED-13) |
| Statistics: n per analysis, centre + spread, no "significant", no P without test | ✓ | `05:289–296`; no hypothesis tests, so no P values |
| Plots show the full data distribution | ✗ | Fig. 2 plots one median per study; Methods says it shows every comparison (ED-05) |
| Data availability and Code availability, separate, before References | ✓ format / ✗ content | Both say "will be deposited [URL/DOI]" (ED-13) |
| Acknowledgements (funding), Author contributions, Competing interests | ✓ headings | Funding and contributions are placeholders (ED-13) |
| References ≤60 | ✓ | `main.bbl`: 56 `\bibitem`s (27 background/methods + 29 primary studies cited in Table 1), so 4 slots are free |
| Legends ≤350 words, starting with a title | ✓ | Fig. 1: 88 words; Fig. 2: 184 words |
| Single-anonymized review (nothing masked) | ✓ | ST022 is named in S7, Competing interests and Methods |
| Length: "write concisely" (brief: ≤24 pp) | ✗ | 28 pp. Intro ≈920 words (target 700–900), Results ≈2,300 (2,300–2,700), Discussion ≈1,510 (1,200–1,600), Methods ≈3,600 (2,800–3,400) (ED-12) |

## Findings

### ED-01 — must-fix — Interim status: finish the update, or bound it, before review

**Location.** `03_results.tex:26–33`, `:83–84`; `04_discussion.tex:101–105`; Table 1 note a; Fig. 1.

**Problem.** The primary analysis rests on 29 studies (`\MainK`). The following are still open:

| Pending item | Count | Macro |
|---|---|---|
| Main-search reports included but not extracted | 9 | `\DvLateIncluded` |
| Main-search reports awaiting adjudication | 3 | `\DvLatePending` |
| Supplementary-search reports included | 15 | `\BacklogIncludedReports` |
| Supplementary-search full texts undecided | 6 | `\BacklogPendingDecisions` |
| Preprint-only studies that "would enter the primary analysis" if a title-matched peer-reviewed version is confirmed | 4 | `\DvPreprintCandEligible` (Discussion l.104) |
| Primary study whose peer-reviewed venue is unconfirmed | 1 | ST115 (`\StudPubUnverified`; see ED-03) |

The direction of the likely change is not neutral:

- The reconciled preprint-only studies had a median of −1.60 pp, against +4.80 pp for the primary studies
  (Results 2.10).
- 2 of those 3 have a possible peer-reviewed version.

So the main estimate could move toward the MID. Reviewers asked to judge numbers that the authors already
know will change will ask for the update first.

**Fix (preferred).** Complete extraction of the 24 included reports, settle the 3 + 6 decisions and verify
the 11 title-matched candidates, then submit the complete review.

**Fix (if the authors must submit now).**
- (a) Make the disclosure prominent (ED-02).
- (b) Report how many studies could at most join the primary analysis (a macro is needed: late-included
  plus supplementary studies plus `\DvPreprintCandEligible`, deduplicated).
- (c) State in Discussion paragraph 1 which conclusion is exposed. The size of the matched-baseline gain
  can change. The S6 contrast is within-study, so it changes only if the new studies behave differently.
  Say this as an expectation, not a finding.

### ED-02 — must-fix — Interim disclosure is scattered and arrives late

**Location.**
- Abstract `01:36–37`.
- `03_results.tex:26–33`.
- The word "interim" first appears in `04_discussion.tex:101` (PDF p. 15).
- The draft status box (`main.tex:47–55`) disappears with `\draftfalse`.

**Problem.**
- The abstract's last sentence lists only the 9 + 15 reports. It does not say "interim", and it leaves out
  the pending preprint verification. The TAI round 3 fix (E1) named it, but it was dropped for length
  (`01:12–14`).
- The data-lock date ("after the data were fixed") is given nowhere.
- The preprint candidates (11 and 4) appear only in Discussion paragraph 8.
- A reader of the Results cannot tell what is missing without assembling it from four places.

**Fix 1 — abstract.** Replace with the version below: 150 words, macros counted as one word. It also fixes
ED-04's overstatement of human oversight and replaces "self-consistency" and "accuracy-blind" with plain
words.

> Multi-agent large language model systems reportedly outperform single models on medical examinations,
> which could justify costlier clinical tools, but comparators are author-chosen and costs rarely
> reported. In this interim systematic review, we searched seven databases and works citing nine
> benchmarks (2022--September 2026) for studies comparing them on text-based examination multiple-choice
> questions. Paired AI agents screened and extracted under rules authorized by a human review lead; a
> pre-specified rule blind to accuracy chose baselines. Across \MainK\ peer-reviewed studies (\MainN\
> comparisons), the median gain was \MainMedian\ percentage points (95\% CI \MainCIlo\ to \MainCIhi).
> Against each study's strongest same-model single agent, it was \SensSixMedian\ points (\SensSixCIlo\
> to \SensSixCIhi), below the minimal important difference (\MID\ points). Only \DvNearBudgetSCStudies\
> studies compared against repeated sampling of one model at similar cost. Certainty was \gradelevel.
> Examination accuracy is not clinical performance; evaluations need strong single-agent and equal-budget
> controls. Further included reports (\DvLateIncluded\ main-search, \BacklogIncludedReports\
> supplementary) await extraction.

**Fix 2 — Results.** Close Study selection (after l.33) with one status paragraph, about 70 words. ED-03's
sentence moves here.

> This report is interim. The analysis data set was fixed on \authortodo{date}; not yet analyzed are the
> \DvLateIncluded\ late-screened main-search inclusions and \DvLatePending\ pending decisions, the
> \BacklogIncludedReports\ supplementary-search inclusions and \BacklogPendingDecisions\ undecided full
> texts, and \DvPreprintCandEligible\ preprint-only studies that would enter the primary analysis if a
> peer-reviewed version found by title match (\DvPreprintCandStudies\ studies have one) is confirmed. The
> peer-reviewed venue of one primary study (ST115) awaits confirmation.

**Fix 3 — Discussion.** In l.101–105 replace the counts with: "This is an interim report (Results, Study
selection); the update could change the size of the primary estimate."

**Fix 4 — Methods.** Add the data-lock date to Protocol, registration, and deviations (or Data
collection).

### ED-03 — should-fix — A study with an unconfirmed peer-reviewed venue is in the "peer-reviewed only" primary analysis

**Location.** `03_results.tex:83–84`; Table 1, ST115 note a; `05_methods.tex:67`.

**Problem.**
- The primary analysis "admits only peer-reviewed reports".
- ST115 has the second-largest gain (+16.80 pp, identical under S6) and carries note a: "Peer-reviewed
  venue awaiting confirmation; the preprint is cited".
- The only mention in the text comes at the end of a paragraph about baseline types ("The peer-reviewed
  venue of 1 study awaits confirmation"), where it does not belong.

**Fix.** Confirm the venue before submission, or say in Methods, Eligibility criteria how a study with an
unconfirmed venue was admitted. Move the sentence to the status paragraph (ED-02).

### ED-04 — must-fix — No human verification of the data behind the headline estimates; the abstract overstates oversight

**Location.** Abstract `01:28–29` ("under a human review lead"); `04_discussion.tex:105–112`;
`05_methods.tex:131–138`, `:304–317`.

**Problem.** As far as the text shows, every rule-based process was done by AI agents:

- screening;
- extraction;
- reconciliation;
- risk of bias;
- adjudication ("by an AI execution agent ... not by the review lead item by item").

The 10% human spot check "was sampled but not completed". Without reconciliation, the two extraction
agents' study-level medians differed by about the MID (+6.15 vs +3.90 pp). For npj's clinical and evaluator
readers, and for any methods referee, an unvalidated AI-only extraction will be the first objection. An
editor cannot send it out knowing that. The abstract's "under a human review lead" suggests more human
checking than took place.

**Fix.**
- (a) Before submission, have the review lead check against the source tables the matched-baseline and
  strongest-single-agent values of the 255 primary rows from 29 studies. These drive the two headline
  numbers. Alternatively, check a pre-specified random sample and report the error rate. Report the result
  in Methods, Use of AI agents (one sentence) and in Results (one sentence).
- (b) Complete the spot check or remove the claim that it was sampled.
- (c) Use the abstract wording in ED-02.
- (d) Fill in the agent models and versions (`05:315–317`). Without them the LLM-use disclosure required by
  the journal is incomplete (ED-13).

### ED-05 — must-fix — Fig. 2 does not show the full distribution, and Methods says it does

**Location.** `05_methods.tex:280–281`; `figures/per_study_fig.tex` caption.

**Problem.**
- Methods (Statistics and reproducibility) says "Fig. 2 shows every comparison by study".
- The legend says "Each point is the median of a study's comparisons".
- The journal requires plots to show the full data distribution. The 201 comparisons, which range from
  about −10 to +33 pp, are not shown anywhere in a figure.

**Fix (preferred).** Draw each comparison against the matched baseline as a small light-grey tick or
jittered dot behind the study median (generator change in `emit_manuscript_numbers.py`). Add to the legend
(+25 words): "Small grey marks show each comparison against the matched baseline (\MainN\ in all)."

**Fix (minimum).** Change Methods to "Fig. 2 shows the median of each study; Supplementary Table 2 lists
every comparison". This still falls short of the journal's plotting rule.

### ED-06 — should-fix — Methods are missing for four analyses reported in Results or Discussion

**Location.** `04_discussion.tex:37–41`; `03_results.tex:257–262`; `02_introduction.tex:86–89` with
Table 4; `04_discussion.tex:110–112`.

**Problem.** All methods must be in the main text. Four are not:

- (a) **Best-of-several-results calculation.** The median binomial SE of one accuracy (1.9 pp, from 105
  rows) and the expected excess of the best of 2–5 results (1.1–2.3 pp) are computed only in the
  Discussion. Their method (order statistics of normal variables, factors 0.564 and 1.163;
  `numbers_derived_manifest.json`) is not described.
- (b) **Near-equal-cost window.** The 0.8–1.25 window is defined only in Results, and Methods (`05:238`)
  says "Three contrasts were added".
- (c) **The evaluation standard (Table 4).** Methods never says how it was derived.
- (d) **Pre-reconciliation estimates.** The two agents' estimates (`\ArmAMedian` / `\ArmBMedian`) appear
  first in the Discussion, as new data.

**Fix.** About 90 words, offset by ED-12.

- Methods, Synthesis (after l.241), add:
  > Four post hoc quantities were added: the three contrasts above and a count of comparisons whose cost
  > ratio lay between 0.8 and 1.25 in any unit (near-equal cost).
- Methods, Synthesis, add:
  > To gauge how far choosing the best of several single-agent results inflates that comparator, the
  > median binomial standard error of one accuracy (rows stating their number of items) was multiplied by
  > the expected maximum of two to five independent standard normal variables.
- Methods, Synthesis, add:
  > The evaluation standard (Table 4) was drafted by the authors from the reporting gaps and high-risk
  > domains found here and from general guidance on agent evaluation \citep{kapoor2024agents}; it was not
  > developed by a consensus process.
- Move the `\ArmAMedian`/`\ArmBMedian` sentence to Methods, Data collection, after the 45.9% sentence. Keep
  only a pointer in the Discussion.

### ED-07 — should-fix — The clinical-relevance claims in the opening are uncited

**Location.** `02_introduction.tex:22–23`, `:34–37`; abstract `01:25–26`.

**Problem.** The three claims below carry the npj framing, and none has a citation:

- "Such accuracy is nonetheless the evidence most often offered for a new system".
- "A health system or developer that adopts one in a clinical tool accepts that cost largely on the
  strength of benchmark gains".
- The abstract's "which could justify costlier clinical tools".

A clinician-editor will ask whether multi-agent systems are actually proposed for, or deployed in, clinical
tools.

**Fix.** Add up to three verified references. There is room: 56 → ≤59. Candidates, which the authors must
read and add to `refs.bib` with a provenance comment as the writing brief requires:

- Bedi et al., JAMA 2025: a systematic review of how health-care LLM applications are evaluated, finding
  that exam-style questions dominate. It supports l.22–23.
- Nori et al., 2025, arXiv:2506.22405 ("Sequential diagnosis with language models", MAI-DxO): a multi-agent
  "virtual physician panel" promoted with benchmark accuracy and cost per case. It is a concrete clinical
  example for l.34–37.
- Hager et al., Nat Med 2024: exam performance vs clinical decision-making. It supports "only a
  surrogate".

If the authors do not cite, soften l.34–36 to: "A developer who builds one into a clinical tool would
accept that cost largely on the strength of benchmark gains".

### ED-08 — should-fix — Position the checklist against existing clinical-AI reporting guidelines, and moderate "define"

**Location.** `04_discussion.tex:69–83`; Table 4 caption; `02_introduction.tex:86–89`.

**Problem.** Regulators and evaluators will ask how the "minimum evaluation standard" relates to existing
LLM and clinical-AI reporting guidelines, for example TRIPOD-LLM (Gallifant et al., Nat Med 2025),
DECIDE-AI, CONSORT-AI and CHART. The paper is silent on them. "The gaps define a minimum evaluation
standard" also presents an authors' proposal, made without a consensus process, as settled.

**Fix.** Make the Discussion sentence read (after verifying the guidelines' content):

> For digital medicine, the gaps suggest a minimum evaluation checklist (Table~\ref{tab:standard}) that
> applies general recommendations for agent evaluation \citep{kapoor2024agents} to the problems found
> here; it complements general reporting guidelines for LLM studies \citep{…}, which do not address how
> the single-agent comparator is chosen or whether compute is matched.

Change "derives a minimum evaluation standard" (Intro l.87) to "proposes".

### ED-09 — should-fix — Cross-reference style is inconsistent and will break in npj layout

**Location.** `04_discussion.tex:25, 30, 49, 61, 96, 107`.

**Problem.**
- The Discussion uses `Section~\ref{}`, which prints as "Section 4.5", "Section 2.4", "Section 4.10" and so
  on.
- The Results use "(Methods, Eligibility criteria)" via `\nameref`.
- npj publishes unnumbered headings.

**Fix.** Use "(Methods, \nameref{…})" and "(Results, \nameref{…})" throughout. Where a table or figure is
already cited in the sentence (l.30, l.49, l.61), drop the reference.

### ED-10 — should-fix — Number formatting and precision

**Location.** Generated macros, throughout.

**Problem.**
- **Thousands separators** are missing ("8654", "11540", "5023", "3631"), while Methods types "4,000".
  Nature style uses commas.
- **Precision is mixed.**
  - Two decimals: "+4.80 pp", "+33.17", "−1.00", "3.20 pp wide", the shifts "+0.10".
  - One decimal: "1.9 pp", "2.9 to 11.9 calls", MID "2.0".

  Two decimals on percentage points is spurious precision for this readership.
- **Spelling.** "Centre" (`05:280`) should be "Center" (American spelling, as the brief requires).

**Fix.** In the generator, format counts ≥1,000 with a comma and all pp values with one decimal. Re-run the
asserts: ties can appear when rounding, for example shift +0.10 → +0.1.

### ED-11 — should-fix — Repetition between Results and Discussion (深度评审: each paragraph has one job)

**Location.** `04_discussion.tex`.

**Problem.** Four passages restate material already given elsewhere:

- (a) **l.71–75 re-lists all eight Table 4 items** (≈75 words), the table that immediately precedes the
  Discussion.
- (b) **l.46–49 repeats Results 2.7:** "only 2 studies"; "2.9 to 11.9 calls".
- (c) **l.91–95 repeats Results 2.10:** the 3 preprint-only studies, −1.60 vs +4.80 pp, and "2 of the 3".
- (d) **l.113–118 re-narrates deviations already stated in Methods:** post hoc rules, the pilot,
  retrospective registration, the model change, and 113 not retrieved. Their purpose under PRISMA 23c is
  to be weighed, not re-described.

**Fix.**
- (a) Replace l.71–75 with:
  > Developers who claim that a multi-agent design is more accurate should report the items in
  > Table~\ref{tab:standard}, above all the strongest single agent on the same model and items and a
  > self-consistency control at the same call and token budget.
- (b) Keep one figure, for example "made several model calls per question (Results, Inference cost)".
- (c) "The reconciled preprint-only studies reported smaller gains (Results, Reporting bias)".
- (d) Keep the list, drop the explanatory clauses, and add one sentence on which deviation matters most for
  the conclusions: the post hoc S6 definition and its corrections.

Saves ≈130 words.

### ED-12 — should-fix — Length and proportion: 28 pp against a ≤24 pp target; Methods over target

**Problem.** Results are at the bottom of their range, while Methods (≈3,600 words) and the Introduction
(≈920) are over theirs. The detail that is too much for this readership is listed below. All of it is
already in tables or the Supplementary Information.

| Cut | Location | Approx. saving |
|---|---|---|
| Scale-band and agent-number enumerations | Results 2.2, `03:58–65`; already in Table 1 and Supplementary Table 3. Replace with: "Most comparisons (\SubgScaleSixN\ of \MainN) used closed-source or undisclosed models or combined models of different sizes; the distribution by model size and by number of agents is in Table 1 and Supplementary Table 3." | −90 words |
| Text that repeats Table 2 cell by cell | Results 2.3, `03:111–123`. Keep the all-study counts, the D3/D4 explanation, the critical-domain sentence and the 61%; drop the counts that Table 2 shows | −50 words |
| Protocol paragraph 2 (Pareto fronts, recommendation matrix) | `05:39–47`; condense to two sentences | −40 words |
| Export and deduplication mechanics (Scopus export drop, Emtree mapping, deduplication keys) | `05:93–98`, `:113–115`; move to Supplementary Note 1, which holds the search strategies (PRISMA-S item 8 location) | −60 words |
| Brown and Snell sentences, which are general test-time compute background | Intro `02:52–55`; merge into one sentence | −50 words |
| Repetition | ED-11 | −130 words |
| **Total** | | **≈ −420 words, ≈ 1.5 pp** |

This offsets the ≈ +200 words that ED-02, ED-06 and ED-08 add. To reach 24 pp, the remaining option is to
move Table 2 (risk of bias by domain) into Supplementary Table 4, keeping one sentence in the text.

### ED-13 — must-fix (before submission) — Author-only items and reviewer access

**Location.**
- `05_methods.tex:36` (OSF registration number and date).
- `:315–317` (agent models and versions).
- `06_declarations.tex:15, 21` (data and code DOIs).
- `:25–26` (funding).
- `:29–31` (contributions).
- `:34, 38` (COI initials and confirmation).

**Problem.**
- npj requires a Data availability statement at submission.
- "Will be deposited" leaves reviewers unable to check the materials the paper cites, for example
  `analysis/lib/estimators.py` (`05:284`), the SHA-256-stamped protocol, the GRADE framework document and
  the adjudication rules. Under 必要性, these are things mentioned but not submitted.

**Fix.** Deposit before submission, with a private reviewer link if needed, and fill every `\authortodo`.
Once the repository is cited, the path `analysis/lib/estimators.py` can stay. Otherwise write "in the
analysis code".

### ED-14 — optional — Jargon and repeated definitions for a clinical readership

**Location.** `03:38–45`, `:51–55`; definitions repeated across sections.

**Problem.**
- Results 2.1–2.2 use review-internal terms without definition: "primary-tier benchmark", "attribution
  flag", "backbone", "tie set", "rows" versus "comparisons", "evidence-map sets".
- **Definitions repeated** that were already given:
  - self-consistency: Intro l.49, Results l.79–80, Discussion l.45, Methods l.59;
  - early stopping: Intro l.33, Results l.73, Methods l.193.

**Fix.**
- In Results l.41–42, write "a flag on every comparison that prevents attributing the gain to the
  multi-agent system (for example, retrieval available only to it)".
- Define each term once in the Introduction and once in Methods, since Methods is read separately. Drop
  the definitions in Results and Discussion (−30 words).

### ED-15 — optional — Title could carry the finding's subject

**Location.** `01:19`.

**Problem.** The current title complies, but it names only the design.

**Fix.** 14 words, no punctuation, still identifies the design: "Systematic review of comparator choice in
multi-agent large language model evaluations on medical examinations".

### ED-16 — optional — Small consistency items

- `03:243–244` says R could be computed for 10 of 29 studies. `03:281` and Table 4 say 12 of 29 reported
  any inference cost. Add a clause saying why two cost-reporting studies have no ratio, for example cost
  given for one arm only (authors to check).
- `03:28–29` lists the supplementary search as "OpenAlex, Embase, Scopus, and Web of Science". Fig. 1 and
  Methods l.98 also have Cochrane CENTRAL (56 records, not exportable). Add "; a Cochrane CENTRAL search
  could not be exported".
- `03:117` reads "rated high in 92 and 92". Make it "in \RobAllDThreeHigh\ and \RobAllDFourHigh\ studies,
  respectively".
- `03:62` reads "and 0 above 90B". Make it "none above 90B", or drop the empty band.
- Supplementary Table 6, PRISMA-S item 6 (Contacts), points to "Methods: Information sources and search
  (authors not contacted)". That statement is in Methods, Data collection (`05:157`).

## Interim-status assessment

The interim status is honest and every number is a macro. Its placement is the problem:

- In the submitted PDF (draft box off), the abstract's last sentence does not say "interim".
- The Results mention unextracted reports once, at the end of a numbers-dense paragraph.
- The word "interim", the 4 preprint studies that could join the primary analysis, and the update promise
  appear only on pp. 15–16.

ED-01 and ED-02 fix this at a net cost of about 40 words.

## Readership and scope

**What works.**
- The surrogate warning is stated in five places without overstatement:
  - Intro l.19–22;
  - Results GRADE indirectness;
  - Discussion l.79–81 and l.85–86;
  - conclusion l.126–127.
- The Discussion addresses developers, health systems, journals and regulators separately, which suits the
  journal's audience.

**What is missing.**
- Evidence that this question matters clinically (ED-07).
- How the checklist relates to the guidelines these readers already use (ED-08).

**What is too much for this readership.**
- Results 2.1–2.3 read as an audit trail. The admission-gate counts, scale bands and per-domain counts
  belong in tables and the Supplementary Information.
- The Methods deviation narrative is thorough but long (ED-12).

## Scores (1–5)

| # | Criterion | Score | Evidence |
|---|---|---|---|
| 1 | 逻辑性 logic | 4 | Clear chain from question → S6 → cost → reporting → checklist; but the Discussion introduces new analyses (ED-06) |
| 2 | 完整性 completeness | 3 | PRISMA/journal items present, but agent models, registration, data deposit and the data-lock date are missing; Methods lack 4 analyses |
| 3 | 必要性 necessity | 3 | Results 2.2/2.3 duplicate Tables 1/2; cited code and files not yet submitted (ED-13) |
| 4 | 可读性 readability | 3 | Good plain-word glosses in the Intro; Results 2.1–2.2 dense with internal terms (ED-14) |
| 5 | 可复现性 reproducibility | 4 | Macros, manifests, seed and bootstrap fully specified; deposit and agent models pending |
| 6 | 简洁性 concision | 3 | 28 pp vs 24; Methods ≈3,600 words; Results/Discussion repetition (ED-11, ED-12) |
| 7 | 一致性 consistency | 3 | Fig. 2 vs Methods; mixed precision and separators; Section-number vs `\nameref` refs; 10 vs 12 cost studies |
| 8 | 连贯性 coherence | 4 | Paragraph transitions natural; Discussion paragraphs 2–4 ("Some favor… Other biases favor…") well paired |
| 9 | 相关性 relevance | 4 | Digital-medicine stakes stated in the Intro and Discussion; the clinical claims need support (ED-07) |
| 10 | 客观性 objectivity | 4 | Biases in both directions discussed; "under a human review lead" and "define a standard" overstate (ED-04, ED-08) |
| 11 | 准确性 accuracy | 4 | Numbers generated and asserted; one false sentence about Fig. 2 (ED-05) |
| 12 | 研究有效性 validity | 3 | AI-only extraction with no human verification; interim data; several post hoc rules (disclosed) |
| 13 | 证据充分性 evidence sufficiency | 3 | The S6 conclusion is well supported; the clinical-adoption premise is uncited |
| 14 | 贡献清晰性 contribution | 4 | Comparator dependence + cost gap + checklist; checklist provenance unstated |
| 15 | 适用边界与透明性 scope/transparency | 4 | Very transparent on deviations; interim disclosure scattered (ED-02) |
| 16 | 引用可靠性 citation reliability | 4 | 56 refs, checked against full texts in earlier rounds; key framing claims lack citations |
| 17 | 图表有效性 figures/tables | 3 | Fig. 1 and Tables 1/3/5 effective; Fig. 2 hides the comparison distribution; Table 2 duplicated by text |

## Five most important findings

1. **ED-01 / ED-02 (must-fix).** The review is interim, and up to about 24 reports plus 4 studies may
   join. Ideally, complete the update before submission. Otherwise put "interim" in the abstract, add a
   status paragraph with the data-lock date to Results, Study selection, and say which conclusion is
   exposed. Replacement abstract and paragraph are supplied.
2. **ED-04 (must-fix).** No human checked the values behind the two headline estimates, and the abstract's
   "under a human review lead" overstates oversight. Have the review lead verify the 255 primary rows (or
   a random sample) and report the error rate.
3. **ED-05 (must-fix).** Fig. 2 shows study medians only, while Methods says it shows every comparison and
   the journal requires the full distribution. Overlay the 201 comparisons.
4. **ED-13 (must-fix before submission).** The agent models and versions, OSF registration, data and code
   deposit, funding, contributions and COI initials are still placeholders. The LLM-use disclosure and
   Data availability are incomplete without them.
5. **ED-06 / ED-07 / ED-08 (should-fix).** Four analyses lack Methods. The opening clinical-relevance
   claims are uncited (candidate references: Bedi 2025, Nori 2025, Hager 2024, after verification). The
   checklist needs positioning against TRIPOD-LLM and related guidelines, and "define" should become
   "suggest". The extra words are paid for by the ≈420 words of cuts in ED-11 and ED-12.
