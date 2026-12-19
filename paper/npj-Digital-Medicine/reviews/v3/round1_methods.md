# Round 1 — methods, statistics and reporting-guideline review (npj v3, 2026-12-16)

Role: methodologist and statistical reviewer (PRISMA 2020, PRISMA-S, SWiM, GRADE, risk of bias).
Material checked: `main.pdf` / `parts/01–06` (built 13:30, matches the parts), `supplementary.tex`
(Supp. Tables 1–6, Supp. Note 1), `build_supplementary.py`, `emit_manuscript_numbers.py`,
`emit_derived_numbers.py`, `analysis/lib/{estimators,selection}.py`, `analysis/main_analysis.py`,
`protocol/protocol_v1.0.md`, `design/plan.md` (and `design/frozen/plan_v1.0/v1.1`),
`protocol/amendments.csv`, `protocol/decision-log.md`, `protocol/grade_framework_v1.md`,
`protocol/execution-log.md`, `search/search-log.csv`, git history.

Supplementary numbering as actually built (and as the main text cites it): Table 1 included studies /
status; 2 primary comparison rows; 3 subgroups; 4 RoB by study; **5 amendments and deviations**;
6 PRISMA checklists. The main text, the Supplementary information statement and `supplementary.tex`
agree on this numbering (the mapping in `WRITING_BRIEF_v3.md` §3 is out of date; harmless).

Overall: the Methods are unusually candid and mostly complete, and the Statistics and
reproducibility subsection is close to npj's requirements. The problems are (i) several statements
that are not true of the materials (Fig. 2 "shows every comparison"; A-006 "before the freeze";
"version-control tag"; SWiM checklist "in Supplementary Table 6"; moderators "could be answered only
with between-study contrasts"), (ii) analyses that appear in Results/Discussion without a method in
Methods (winner's-curse calculation, near-budget window, title-match search for published versions,
the bootstrap of the median of study medians), and (iii) gaps in the deviation register.

---

## A. Methods: accuracy and completeness

**M-01 (must-fix) — Fig. 2 does not show every comparison; npj requires the full distribution.**
`parts/05_methods.tex:281–282` (PDF p. 22): "Centre and spread are the medians and interquartile range
defined under Synthesis; Fig.~\ref{fig:perstudy} shows every comparison by study." Fig. 2
(`figures/per_study_fig.tex`, legend p. 10) plots one median per study ("Each point is the median of a
study's comparisons"). The 201 comparisons are shown nowhere graphically. npj's plotting rule (writing
brief §1: "Plots must show the full data distribution") is therefore not met, and the sentence is false.
Fix (preferred): add the individual comparisons to Fig. 2 as small light jittered dots behind each
study's markers (201 points on 29 rows is legible), and change the sentence to "Fig.~2 shows every
comparison and each study's median against both comparators." Fix (minimum): "Fig.~2 shows the median
of each study against both comparators; every comparison is listed in Supplementary Table~2." — and
tell the editor in the cover letter why individual points are not plotted.

**M-02 (must-fix) — A-006 was not made before the freeze.** `05_methods.tex:44–45` "the 17 amendments
(six of them made to the draft before the protocol was frozen)"; Supp. Table 5 header "A-001 to A-006
were made before protocol version 1.0 was frozen". `protocol_v1.0.md` header: "本版已合入 A-001 至
A-005"; `git show 1adc8fe:protocol/amendments.csv` (the freeze commit, 2026-09-25 02:46) contains
A-001–A-005 only. A-006 (strategies v3 and the **forward citation search**) was logged after the freeze;
the v3 runs are timed 04:22–04:43 (`search/search-log.csv`). Fix: "(five of them, A-001 to A-005,
incorporated before the protocol was frozen; A-006, which revised the strategies and added the
citation search, was made the same day after the freeze and before the main search was run)"; same
correction in `build_supplementary.py` (header of Supp. Table 5) and in the A-006 row.

**M-03 (must-fix) — the freeze anchor as described cannot be verified.** `05_methods.tex:32–33` "is
time-stamped by a version-control tag and the SHA-256 digest of the protocol file." `git tag -l` is
empty; the annotated tag `protocol-v1.0` survives only as a dangling object pointing to commit
`ce6139e`, which is **not an ancestor of HEAD** (history was rewritten; the current freeze commit is
`1adc8fe`, with a different tree). The SHA-256 is intact (`5176d76b…6675`, matching
`execution-log.md:28` and the current file). A self-held git timestamp is not third-party evidence in
any case, and registration is retrospective. Fix: restore the tag on `1adc8fe` (or drop "tag"), deposit
the protocol now with its digest (OSF/Zenodo) and write: "Protocol version 1.0 was frozen on 25
September 2026, before the searches reported here; its SHA-256 digest, recorded in the execution log
at the time, matches the deposited file \authortodo{DOI}. These records are held by the authors and
are not an independent timestamp." Also see M-04 for where the protocol can be accessed.

**M-04 (must-fix) — PRISMA 24b: the text never says where the protocol can be accessed.** Supp.
Table 6 maps 24b to "Methods: Protocol, registration, and deviations", but that subsection says only
that the protocol was frozen. Add one clause: "The protocol, its amendment log and the analysis plan are
available at \authortodo{OSF/DOI} (Data availability)." (+20 words; offset by M-26 cuts.)

**M-05 (must-fix) — SWiM checklist claimed but absent.** `05_methods.tex:28–31`: PRISMA 2020,
PRISMA-S "and the Synthesis Without Meta-analysis (SWiM) guideline (checklists in Supplementary
Table~6)". Supp. Table 6 holds PRISMA 2020 and PRISMA-S only. Fix: add a SWiM block (9 items) to
`build_supplementary.py`. Suggested locations: 1 grouping — Methods: Eligibility criteria (benchmark
tiers), Synthesis; 2 standardized metric — Data collection and data items (ΔAcc in pp; R by unit);
3 synthesis method — Synthesis; Statistics and reproducibility; 4 prioritization — Data collection
(matched-baseline hierarchy, tie sets); 5 heterogeneity — Synthesis (subgroups), Results: Moderators;
6 certainty — Reporting bias and certainty of evidence; 7 data presentation — Table 1, Fig. 2,
Supplementary Table 2; 8 reporting results — Results; 9 limitations of synthesis — Discussion
paragraph 7. Rename the table "PRISMA 2020, PRISMA-S and SWiM checklists" (and in 06_declarations).

**M-06 (must-fix) — post hoc analyses used in Results/Discussion are not described in Methods.**
npj allows methods only in the main-text Methods. `05_methods.tex:238–241` lists "Three contrasts …
added after the data had been seen". Missing:
(a) the **winner's-curse calculation** in the Discussion (`04_discussion.tex:37–41`: median binomial SE
1.9 pp over 105 rows; expected excess of the best of 2–5 results 1.1–2.3 pp; "Selection could therefore
account for part, but probably not all, of the 3.50 pp fall") — computed in
`emit_derived_numbers.py:216–235` as SE = √(p(1−p)/n) from the baseline accuracy and the expected maximum
of k iid standard normals (0.564, 1.163), k assumed, not observed;
(b) the **near-budget window** 0.8 ≤ R ≤ 1.25 (Results "Inference cost"; not in protocol or plan —
grep finds no 0.8/1.25);
(c) the **title-match search for peer-reviewed versions of preprints** (Discussion `:103–105`, D-040:
OpenAlex title search, 18 candidate records);
(d) the per-study S6-vs-primary comparison and absolute calls per question are descriptive — fine.
Fix: append to the post hoc sentence in Synthesis: "…, tie sets reduced to their least favorable
baseline, a window of near-equal cost (0.8 ≤ R ≤ 1.25 in any unit), and an approximation of how much
choosing the best of k single-agent results inflates the comparator by chance (binomial standard error
of the baseline accuracy where the number of items was stated, times the expected maximum of k = 2–5
independent standard normal draws; k was assumed, not observed)." And in Eligibility (after line 74):
"Peer-reviewed versions of preprints were sought by title search in OpenAlex; candidate matches await
verification." (+75 words.)

**M-07 (should-fix) — the CI for the median of study-level medians is computed by a different
bootstrap that Methods does not describe.** `05_methods.tex:282–285` describes resampling studies and
taking "the resampled medians" (of pooled comparisons; `estimators.cluster_bootstrap`). The interval
+2.51 to +6.55 for the study-level median (Results p. 6) comes from `emit_manuscript_numbers.py:719–729`
(`median_of_medians_ci`: resample studies, take the median of their medians), and the within-study
proposed-minus-competitor interval from a bootstrap of study-level differences
(`emit_derived_numbers.py:183–190`). Fix: "…the 2.5th and 97.5th percentiles of the resampled
statistic (the median of the pooled comparisons, or the median of the drawn studies' medians) are the
limits."

**M-08 (should-fix) — headline summary vs. the analysis code's pooled estimate.** The headline is the
median over comparisons (gives ST065 30/201 and four studies ≥15 comparisons proportional weight);
`estimators.robustness` and `main_analysis.py` treat the **study-level** median as the pooled estimate,
and `estimators.py`'s docstring argues against letting "the largest papers" control the estimate. The
protocol (§15a) requires "study-level summary or cluster-robust uncertainty" without naming one.
Methods (`:227–229`, `:250–252`) discloses that robustness was judged at study level but not when or why
the comparison-level median became the headline. Fix: one sentence in Synthesis: "The protocol did not
designate either summary as primary; we chose the median over comparisons as the headline when the
results were written up, and report both throughout." (Or swap the headline; values are 4.80 vs 5.00
and 1.30 vs 1.50, verdicts identical.) Add the row to Supp. Table 5.

**M-09 (should-fix) — the primary-filter bug is "bounded" by S4 rather than corrected.**
`05_methods.tex:220–222`: the equal-retrieval condition was not applied; "7 rows from 1 study were
affected, and sensitivity analysis S4 bounds their effect." S4 removes all 26 retrieval/tool rows from
4 studies; removing a superset does not bound the effect of removing a subset (the shift can go either
way). Other code/data errors were corrected in the primary analysis (D-042 S6 values, D-043 ST080
status, corrected S4 filter), so leaving this one in is inconsistent. Fix: report the primary analysis
with the condition applied (k, n, median, CI — one macro set from the existing `primary_spec` with
`flag()`), either as the primary (and move the current value to Supp. Table 5) or in the same sentence:
"…; applying the condition gives a median of \X\pp (\lo to \hi; \k studies)." Replace "bounds" by
"addresses". Also move the corrected flag test into `analysis/lib/selection.py` (it currently lives only
in `emit_manuscript_numbers.py:776–788`; `selection.py` still has the inert `.startswith("Y")` test for
primary, S4, S8 and S9).

**M-10 (should-fix) — primary analysis includes a study whose peer-reviewed status is unconfirmed.**
Primary eligibility requires "a peer-reviewed study" (`05_methods.tex:216`), yet ST115 (Jin et al.,
cited as arXiv:2602.03695; `\StudPubUnverified`=1, no DOI in `study_groups.csv`) contributes 15
comparisons with the second-highest median (+16.80). Fix: verify before submission, or state in Methods
"one study (ST115) whose acceptance at a peer-reviewed venue is unconfirmed was admitted" and give the
primary median without it (one macro).

**M-11 (should-fix) — pilot description understates what was seen before the freeze, including the
history of the comparator rule.** `05_methods.tex:34–36`: "A pilot … (searches of PubMed and arXiv and a
provisional analysis of 13 studies)". `protocol/gap-audit_2026-09-25.md` §1 and
`analysis/saturation_log.md`: the pilot also used citation tracking (1,005 records), Google Scholar,
ACL Anthology and OpenAlex, extracted 294 rows from 68 studies, and its 13-study analysis compared
systems **against the best single agent** (`analysis/pilot/README.md`). `design/frozen/plan_v1.0_2026-
09-20.md:241` made the strongest matched single agent the primary comparator; plan v1.1 (21 September,
during the pilot) replaced it by the accuracy-blind hierarchy and demoted it to S6. Because the paper's
central contrast is exactly matched baseline vs. strongest single agent, readers should know this.
Fix: "A pilot on 20–23 September 2026 (searches of PubMed, arXiv, Google Scholar, ACL Anthology and
citation tracking; extraction from 68 studies; a provisional analysis of 13 studies against the best
single agent) preceded the freeze. An earlier draft of the plan (20 September) had made the strongest
single agent the comparator; on 21 September, during the pilot, it was replaced by the accuracy-blind
hierarchy below, and the strongest single agent became sensitivity analysis S6." (+45 words.)

**M-12 (should-fix) — LLM-use disclosure: same model for both members of each pair; model identity.**
`05_methods.tex:306–317` and Discussion `:105–107` ("Pairs of AI agents built on similar models").
D-015 records that the two screeners were "由同一底层模型扮演" (the same underlying model), which bears
on independence. Fix in Methods: "Both agents of each pair ran on the same underlying model, so their
agreement measures consistency, not independent judgment"; Discussion: "built on the same model".
The `\authortodo` for models and versions is mandatory for npj and PRISMA 8/9 ("automation tools");
it must also say whether the drafting/coding agents saw the outcome data (they did) and name the
full-text converter (`pdftotext -layout`, Poppler; `extraction/extractor_brief.md:71`) instead of "a
layout-preserving tool" (`:149`).

**M-13 (should-fix) — search runs vs. strategy finalization (PRISMA-S 13/14).** D-011/D-013: the
25 September runs were "dev" runs (`search-log.csv` run_type = dev) adopted as final after the sentinel
gate passed on **1 October**; title screening began on the dev pool on 25 September. The main search
also met the 12/12 sentinel gate only with OpenAlex (`:110–112`), a source whose records were not
screened with the main pool. Fix (Information sources, +40 words): "The runs of 25 September were adopted
as final after the sentinel check passed on 1 October without changes to the strategies; screening of
the main pool began on 25 September. The gate counted a sentinel retrieved only by OpenAlex, whose
records were screened with the supplementary search." Optionally report how many sentinels were
included at full-text screening (a recall check of the AI screening against known-eligible papers).

**M-14 (should-fix) — risk-of-bias instrument: D1 triggers and later revisions not described.**
`05_methods.tex:199` defines D1 as "same backbone and items, run by the authors". The ratings also apply
D1 = high when arms, items or hyperparameters were selected on test-set accuracy (D-024, D-028, D-029,
D-033; instrument v3.2–v3.4, all after ratings had been seen, 2026-10-02). These decide critical-domain
ratings (e.g., ST009, ST029, ST065, ST112) and S1. Fix (+35 words): "D1 was also rated high when
configurations, arms, or items had been selected on test-set accuracy." and after AM-11: "Further rules
written during rating (instrument version 3.4) were applied to all studies (Supplementary Table 5)."
Add a Supp. Table 5 row for v3.2–v3.4 (D-024–D-037).

**M-15 (optional)** — name the evaluation-group grain in the pooling gate: "no evaluation group
(benchmark, version, split, and sampling)" not "no benchmark" (`:225`; code counts EGs,
`emit_manuscript_numbers.py:625`). Add "whether the backbone was a reasoning model" to the data items
(`:188`; used in Results). Describe S5's rule ("the row selected at the highest level of the baseline
hierarchy, then the lowest condition identifier"; `selection.one_per_study`).

## B. PRISMA 2020 / PRISMA-S: checklist locations (Supplementary Table 6)

Checked every row against the text. Paragraph counts are right (Introduction 1–5 rationale, 6
objectives; Discussion 1–5 interpretation, 6 implications, 7 evidence limits, 8 process limits,
9 conclusion). Problems:

| Item | Listed location | Problem | Fix |
|---|---|---|---|
| 24b Protocol | Methods: Protocol… | access not stated (M-04) | add access sentence |
| 24a Registration | Methods: Protocol… | number is `\authortodo` | author item before submission |
| 16b Near-miss exclusions | "Not compiled separately … screening records (Data availability)" | plan §6.3 requires X1–X6 near-misses to be **cited individually**; points to an undeposited file; not listed as deviation | **should-fix**: compile a short Supp. table from `screening/S3/exclusion_table.csv` (e.g., debate/ensemble studies excluded as X1, in-house benchmarks as X2) or add a deviation row |
| 13c Tabulation/display | Results tables | 13c is a methods item; no method stated | optional: one sentence in Statistics ("Studies are tabulated in descending order of median gain…") |
| 20a Characteristics of syntheses | Results: Characteristics | 20a also asks for RoB of contributing studies | add "Risk of bias; Table 2" |
| 17 Study characteristics | Results: Characteristics; Table 1 | Table 1 covers 29 of 134 included studies | add "Supplementary Table 1" |
| 9 / 8 automation | Methods | model/version `\authortodo` | M-12 |
| PRISMA-S 2 Multi-database | "(each database searched on its own platform)" | not stated in Methods | point to "Supplementary Note 1 (platform of each strategy)" |
| PRISMA-S 6 Contacts | Information sources and search "(authors not contacted)" | that subsection says nothing about contacts; it is in Selection process (`:139–140`) and Data collection (`:157`) | correct the location, or add "No authors or experts were contacted to identify studies." to the search subsection |
| PRISMA-S 12 Updates | supplementary search 1 Oct, 6 Dec | the main-search sources were not rerun; the supplementary search adds sources, it does not update the main search | state "The main search was not updated." and keep the location |
| PRISMA-S 16 Dedup | Methods | protocol §11a/plan §6.4 required a ≥5% manual check; no record it was done | optional: state, or list as deviation |
| SWiM | — | missing (M-05) | add block |

## C. Statistics and reproducibility vs npj and the code

What is right: descriptive synthesis stated; comparisons of interest named; n for primary analysis,
rows vs comparisons, R availability; cluster bootstrap, 4,000 iterations, seed 20260923, percentile
limits — all match `estimators.py` (`SEED`, `ITERATIONS`, `cluster_bootstrap` indexes
`boots[100]`/`boots[3900]`); seed present in pilot commit `0653894` (`random.seed(20260923)`), before the
freeze; seed-sensitivity 0.10 pp matches `emit_manuscript_numbers.py:735–742`; "no hypothesis tests …
no P values" stated; no "significant" anywhere in the parts; robustness rule matches
`estimators.robustness` and plan §9.4.

**S-01 (should-fix) — multiplicity.** About 40 intervals are reported (9 sensitivity analyses, ~20
subgroup levels, three post hoc contrasts, S6). npj asks how multiple comparisons were handled. Add:
"Intervals are not adjusted for multiplicity and are not used as tests; with this many intervals some
will exclude zero by chance." (+30 words.) This matters for the within-study proposed-minus-competitor
interval (+0.35 to +5.00, k = 10), which reads as inferential.

**S-02 (should-fix) — tests not run: give the reason consistently.** Methods `:294–296` says the sign
tests and interaction tests "were not run"; Supp. Table 5 says H1–H4 "not yet run"; Discussion
`:130–131` promises them in the update; plan §9.5 also pre-specified a **sign test with the proportion
of comparisons in a consistent direction** as part of the SWiM presentation, which is not listed as a
deviation. Fix: "…were not run in this interim analysis (within-study ablation rows are extracted but not
yet analyzed; H3 and H4 lack data, Results); nor was the sign test on the direction of the paired gains
that the analysis plan lists for the SWiM summary." Better, run the study-level exact sign test now
(25 of 29 study medians positive) and report it with its exact two-sided P value, test name and n, which
satisfies npj's rule and the plan; label it pre-specified.

**S-03 (should-fix) — "inserted … from the analysis outputs" is not quite what the pipeline does.**
`:298–299`. Many macros are computed by the manuscript generators directly from the reconciled tables
(manifest notes "generator check; not in analysis_provisional.json"), and `main_analysis.py` defaults to
`--source arms`. Fix: "Every number computed from the review data is calculated by scripts from the
reconciled extraction tables and inserted into the text with a manifest that records its source…".
Also: `analysis/lib/` (which holds `estimators.py`, cited by path in Methods) is **untracked in git**
(`git status: ?? analysis/lib/`) — commit it before archiving; fix the docstring in `estimators.py`
("SEED … registered in the protocol"), which contradicts the Methods (seed is not in the protocol), and
the `main_analysis.py` docstring ("Every number in the paper comes from this script").

**S-04 (optional)** — state the quartile method (Python `statistics.quantiles`, exclusive method) and
that percentile intervals from fewer than ~10 clusters (subgroups with k = 5–9, Supp. Table 3) are
unreliable. "Python 3.14 with the standard library only" is true for the numbers (`analysis/figs.py`
uses matplotlib but is not used for the paper); say figures are drawn with TikZ from generated data.

**S-05 (optional)** — the path "(analysis/lib/estimators.py)" in Methods points to an unsubmitted
repository (criterion 3, necessity). Keep it only once the DOI exists; otherwise "(Code availability)".

## D. Synthesis choices

**Y-01 (must-fix) — moderators: within-study evidence exists but is described as absent.**
Results `03_results.tex:266–268`: "The questions on the number of agents, model scale, and collaboration
mechanism could be answered only with between-study contrasts". The reconciled tables hold 230 Type B
(within-study ablation) rows from 27 studies, including `n_agents` (11 rows), `backbone` (47),
`m_debate` (25), `m_verify` (12) (count of `comparison_type == "B"` over
`extraction/v2/reconciled/ST*.csv`); plan §4.2 makes Type B "the only evidence that can support
moderator statements", and the H1/H2 sign tests were to use them. They were extracted but not analyzed.
Fix: "Within-study ablations that vary one factor (\TypeBRows\ rows from \TypeBStudies\ studies) were
extracted but have not yet been analyzed; the descriptive subgroup medians in Supplementary Table 3 are
between-study contrasts, which cannot separate these factors from everything else that differs between
studies." (needs two macros).

**Y-02 (should-fix) — "differed little between mechanisms".** `03_results.tex:268–271`. Medians range
3.90 to 6.28 pp — 2.4 pp, more than the MID — across overlapping, non-independent subgroups. Absence of
a detectable difference is not evidence of a small one. Fix: "Medians by mechanism ranged from …
(debate) to … (systems built from different models); the subgroups overlap and their intervals overlap,
so the data cannot distinguish mechanisms."

**Y-03 (should-fix) — pre-specified outcomes not computed and not disclosed.** Protocol §7/§13 and plan
§1.2 define RRB (relative error reduction, ΔAcc/(100 − Acc_baseline)), which needs no cost data and
addresses the ceiling differences between MedQA, MedMCQA and MMLU pooled here; plan §9.1 makes the RQ1
evaluation-group table and δ_base ("必答", must answer) primary outputs. Methods `:39–42` lists only the
cost-based outputs; Supp. Table 5 lists "between-study spread of baselines" with the reason "because
cost ratios were available for too few rows", which is not the reason for δ_base. Fix: compute RRB
(one median + CI) or list it; correct the reason for δ_base ("not yet computed") in
`build_supplementary.py`.

**Y-04 (should-fix) — S2 empty because strict matching was never coded.** Methods `:191` ("a level not
coded in practice") and Results `:207–209` disclose it, but Supp. Table 5 has no row; plan §4.1 says
prompt/decoding parity was to be recorded as variables. Add the deviation row.

Choices judged sound: cluster bootstrap over studies; tie-set median replacing the arbitrary
`cond_id` tie-break (disclosed, pilot-based); S6 definition (never below matched baseline) with
pre-correction value reported; robustness evaluated at both levels with asserts; S8/S9 restricted to
reconciled studies with the unreconciled range given; post hoc contrasts labelled in Results.

## E. Risk of bias and GRADE

Checked Table 2 against Supp. Table 4 (counts agree) and Table 5 against
`grade_framework_v1.md`: thresholds for risk of bias, inconsistency, indirectness, imprecision and the
first two publication-bias criteria match; floor logic and "would remain very low" are correct
(moderate − 3 already floors).

**G-01 (should-fix) — publication-bias downgrade of −2 is fragile; say so.** The first criterion uses a
measure the Methods itself calls "an upper bound" (`:263–264`); the second rests on 3 reconciled
preprint-only studies, 2 of which may have peer-reviewed versions (D-043 notes ST052 and ST119 as EMNLP
2026 candidates). Add to Results `:336–337`: "The publication-bias downgrade rests on an upper-bound
measure and on three preprint-only studies, two of which may be misclassified; the overall rating does
not depend on it." (Second half already present — merge.) The framework's third criterion (D5 high in
≥25% of studies; 10/29 = 34%) is omitted from Table 5; add it or note it is capped with the first.

**G-02 (should-fix) — the S6 estimate, which carries the paper's message, has no certainty rating, and
"below the MID" is stated without its interval in the Abstract.** Abstract `01_title_abstract.tex:32`:
"+1.30 points (−1.00 to +2.67), below the minimal important difference". The interval includes the MID.
Fix: "…+1.30 points (−1.00 to +2.67), an interval that includes both zero and the minimal important
difference (2.0 points)" (or "a point estimate below…"). In GRADE text add: "The estimate against the
strongest reported single agent was not graded separately."

**G-03 (should-fix) — D-042/D-043 corrections are "待研究者（ARB）确认" (awaiting the review lead's
confirmation)** per the decision log, but the manuscript presents them as settled. Either have the
review lead confirm before submission or say "corrections pending the review lead's confirmation" in
Supp. Table 5.

**G-04 (optional)** — the decision log (D-032) records that the coordinating agent three times wrote
unverified facts into rating rules (D-024a, D-031) and directs that this be reported as a methods
limitation; it is not. One clause in Discussion para 8 or Use of AI: "the coordinating agent introduced
three factual errors into rating rules, found and corrected by the assessment agents (decision log)."

## F. Deviations disclosed (Supp. Table 5) vs protocol, plan and logs

All A-/AM- amendments in `amendments.csv` are in Supp. Table 5 (17; count correct). Rows to correct or
add (each one line in `build_supplementary.py` DEVIATIONS):

1. A-006 timing (M-02).
2. Primary summary level chosen at write-up (M-08).
3. Primary analysis with the unapplied retrieval condition — state the corrected value (M-09).
4. ST115 admitted with unconfirmed peer-review status (M-10).
5. Comparator history in the pre-freeze plan (M-11) — not a deviation from v1.0, but belongs in the
   header note on pre-freeze changes.
6. RoB instrument v3.2–v3.4 written during rating (M-14).
7. RRB and δ_base not computed; correct reason (Y-03).
8. S2 not estimable (Y-04).
9. SWiM sign test not run (S-02).
10. 16b near-miss list not compiled (plan §6.3) (section B).
11. Post hoc analyses: the deviation row lists only "proposed versus re-run competitor systems"; add
    the hetero-free analysis, least-favorable tie sets, near-budget window and winner's-curse estimate
    (M-06), or make a separate "post hoc analyses" row.
12. D-042/D-043 pending confirmation (G-03).
13. The D-016 row is dated "2026-09-25 onwards"; the authorization is dated 2026-10-02 and covered
    earlier decisions retroactively — say so (optional).

## G. Results and Discussion vs what the methods support

**R-01 (should-fix)** — Discussion `:50–51` "Studies that reported cost were also compared with
costlier, and possibly stronger, baselines than those that did not." No analysis supports the
comparison between cost-reporting and non-reporting studies. Either show it (share of multi-call
baselines by cost-reporting status, one macro pair) or soften: "Where cost was reported, the rule may
have selected costlier, and possibly stronger, baselines."
**R-02 (should-fix)** — Discussion `:37–41` winner's-curse estimate: besides M-06, note that the excess
of the best of k is relative to the mean of the k results, not to the matched baseline, and that k is
assumed; "probably not all" is then defensible.
**R-03 (optional)** — Abstract "AI agents screened and extracted in duplicate under a human review
lead": arbitration was by an AI agent under the lead's authorization; "with a human review lead who set
the rules" is more exact.
**R-04 (optional)** — the Discussion cites Methods by section number ("Section 4.5", "Section 4.10")
while Results cites by name; use one style (npj: names).

No overclaiming found elsewhere: the clinical caveat (exam accuracy ≠ clinical performance) is stated
where it matters; the interim status is disclosed in the draft banner, Results and Discussion.

## H. Length

Methods is ~3,610 words (target 2,800–3,400); my additions total ~300 words. Suggested cuts (~350):
- `:39–47` second paragraph of Protocol: cut to two sentences; the list of uncomputed outputs belongs in
  Supp. Table 5 ("The protocol's accuracy–cost outputs were not computed because R was available for
  only \RowsRPct\% of primary rows; Supplementary Table 5 lists …"). (−50)
- `:131–140` and `:306–317`: the AI-execution-agent arbitration is described twice; keep it in
  Selection process, and in Use of AI keep only the list of agent roles and the model `\authortodo`.
  (−70)
- `:243–257` sensitivity paragraph: the S4 first-run sentence and the S8/S9 unreconciled ranges can move
  to Supp. Table 5 (they are there already) with a pointer. (−60)
- `:184–186` strongest-single-agent correction history duplicates Results `:190–192` and Supp. Table 5;
  keep one clause. (−30)
- `:298–302`: merge the reproducibility paragraph into two sentences (with S-03). (−30)
- Eligibility `:67–74` preprint paragraph: drop the history ("The protocol had admitted … never made")
  to Supp. Table 5 (A-012 row). (−60)
- Information sources `:96–103`: the Cochrane/Semantic Scholar date-limit detail can go to Supp. Note 1.
  (−40)

---

## Scores (1–5)

1. Logic 4 — argument chain from comparator choice to S6 to GRADE is coherent; moderator paragraph
   contradicts the existence of Type B data (Y-01).
2. Completeness 3 — SWiM checklist missing, protocol access (24b), 16b, post hoc methods, model
   versions (M-04, M-05, M-06, M-12).
3. Necessity 3 — Methods cites a repository path and undeposited screening records as locations; Fig. 2
   claimed to show data it does not.
4. Readability 4 — plain-language definitions throughout; Methods dense but orderly.
5. Reproducibility 3 — seed, iterations, estimators and macros are exemplary, but the
   study-median bootstrap, winner's-curse calculation and converter are undocumented, the corrected
   filters live outside `analysis/lib`, and `analysis/lib` is untracked.
6. Concision 3 — Methods ~210 words over target with repeated arbitration and correction history.
7. Consistency 3 — A-006 timing, "similar" vs same model, "not run" vs "not yet run", section-number vs
   name cross-references.
8. Coherence 4 — subsections echo each other; Synthesis and Statistics split cleanly.
9. Relevance 5 — every methods element serves the comparator/compute question.
10. Objectivity 4 — candid about deviations; "below the MID" in the Abstract and "differed little"
    lean one way (G-02, Y-02).
11. Accuracy 3 — four false statements about the materials (M-01, M-02, M-03, M-05) plus Y-01.
12. Validity 4 — sound design choices (accuracy-blind baseline, cluster bootstrap, tie sets); primary
    still contains 7 rows that fail a stated criterion and one study of unconfirmed status.
13. Sufficiency of evidence 3 — winner's-curse and cost-reporting claims lack shown support.
14. Contribution clarity 4 — evaluation evidence and a reporting standard, clearly framed.
15. Scope limits and transparency 4 — interim status and most deviations disclosed; register gaps
    listed in F.
16. Citation reliability 4 — guideline citations correct (PRISMA, PRISMA-S, SWiM, PRISMA-P, PRESS,
    RoB 2, ROBINS-I, GRADE); one primary study cited as an arXiv preprint.
17. Figure/table effectiveness 3 — Fig. 2 shows study medians only, short of npj's full-distribution
    rule; Tables 3 and 5 are clear.

## Five most important findings

1. **M-01** Fig. 2 shows study medians, not "every comparison"; npj requires the full distribution —
   add the 201 comparisons to the figure or correct the sentence.
2. **Y-01** Results say moderator questions "could be answered only with between-study contrasts", but
   230 within-study ablation rows from 27 studies are extracted and unanalyzed — say so.
3. **M-02 / M-03 / M-04** Freeze and protocol claims: A-006 postdates the freeze; the "version-control
   tag" no longer exists in the repository (dangling tag on a rewritten commit); where the protocol can
   be accessed is never stated (PRISMA 24b).
4. **M-05 / M-06** The SWiM checklist cited in Supplementary Table 6 is absent, and post hoc analyses
   used in Results and Discussion (winner's-curse estimate, near-budget window, title-match search,
   study-median bootstrap) have no method in Methods — npj allows methods only there.
5. **M-09 / M-10 / F** The primary analysis still contains 7 rows that fail its stated retrieval
   criterion and a study of unconfirmed peer-review status; report the corrected values, and complete
   Supplementary Table 5 (RoB instrument revisions, S2, RRB/δ_base, SWiM sign test, 16b, post hoc list,
   pending confirmations).
