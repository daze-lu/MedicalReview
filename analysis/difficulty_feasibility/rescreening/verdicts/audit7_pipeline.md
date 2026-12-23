# audit7_pipeline.md — Task B: T2_maybe / T1_review screening-pipeline audit

Date: 2026-12-19. Input: `analysis/difficulty_feasibility/rescreening/slices/slice7_t2_t1_audit_sample.csv`
(160 records = 100 T2_maybe + 60 T1_review, random sample seed 42 from `screening/triage.csv`).
Companion output: `verdict7.csv` (Task A, slice2_t3_medbench_hit, 3 rows).

Audit questions: (a) was the "maybe floats up" principle actually executed for T2_maybe/T1_review
records? (b) are spot-check and decision records complete? (c) does dual-AI agreement rule out
shared misses?

## 1. Method

- **rid → record_id mapping**: pool identifier fields (`pmids`, `arxivs`) in
  `screening/S1/pool_dev_v3_no_openalex.jsonl` (main pool, record_ids R00001–R05020) and
  `screening/backlog_2026-12-06/pool.jsonl` (backlog pool, R05024–R07863), with normalized-title
  fallback and distinctive-token grep verification for unmatched records.
- **Decision sources**: `S1/S1_merged.csv`, `S2/S2_final.csv`, `S2b/S2b_merged.csv`,
  `S3/S3_final.csv` (+ `S3_merged.csv`, `disagreements.csv`, `adjudicated.csv`, `ids.txt`,
  `no_text.jsonl`, `not_retrieved.csv`), and `backlog_2026-12-06/{S1,S2,S3}/*_merged.csv`.
- **Spot-check**: 25 records (all 19 sampled records with S3 full-text decisions + 6 sampled
  S2-level exclusions), judged against the 7 current inclusion criteria using abstracts from
  `screening/records.json`; full texts verified for 5 papers (AGILE, Pyramid MoA via local
  `extraction/text/`; MedTraj, AI Hospital, Consistency Dilemma via arXiv).

## 2. Coverage statistics

| Stage | T1_review (60) | T2_maybe (100) | Total (160) |
|---|---|---|---|
| Mapped to a screening pool record (has S1 decision) | 34 (57%) | 38 (38%) | **72 (45%)** |
| **No screening record anywhere** | 26 (43%) | 62 (62%) | **88 (55%)** |
| S1 → advanced to S2 | 33 | 37 | 70 |
| Excluded at S1 (both reviewers `no`) | 1 | 1 | 2 |
| S2 → advanced to S3 | 10 | 9 | 19 |
| Excluded at S2 | 23 | 28 | 51 |
| S3 full-text decision present | 10/10 | 9/9 | 19/19 |
| Final S3 `include=True` | 6 | 2 | 8 |

**Float-up mechanics (for records that entered the pipeline): fully executed, no stalls.**
Every S1 `yes`/`maybe` record reached S2; every S2 advance reached S3 and received a full-text
decision (19/19). S2b re-screening of no-abstract records (349 re-judged; 197 changed
advance→exclude, 2 exclude→advance) also worked as designed. The two sampled S1 exclusions
(PM42175316 "Redesigning Python Programming Course…", AX2505.03788 multimodal UQ calibration)
are plausible title-level exclusions — but carry no recorded reasons (see G3).

**The 88 unmapped records never entered any screening tier**, so float-up could not execute for
them. Verified genuinely absent: MediHive, DeLLiriuM, LungNoduleAgent, DispatchMAS, XInsight,
KRAL, Qilin-Med have no pool record; AfriMed-QA and MedExQA appear only inside other records'
text, not as dedicated screening records. Up to ~3 of the 88 may correspond to pool records under
altered titles (fuzzy similarity 0.60–0.64, e.g. AX2508.12473 ↔ R02401) but none could be
confirmed.

**Library-wide context** (`screening/records.json`, 2,288 pilot records): only 764 (33%) match a
pool record by identifier (PMID/arXiv) and 27 more by exact normalized title; conservative
fuzzy-title matching adds at most ~68 plausible matches, leaving **~1,430 (62%) of the pilot
library with no identifiable screening decision**. Missingness by tier: T1 119/343 (35%),
T2 614/996 (62%), T3 764/949 (80%). The higher tiers most affected by float-up (T1/T2) are the
ones with the worst carry-over into the formal pools.

## 3. Decision-quality spot-check (25 records)

**Result: 23/25 decisions consistent with the inclusion criteria; 2 flagged (below). No sampled
decision was substantively wrong.** All 8 sampled `include` decisions are supported by recorded
full-text bases naming a MAS mechanism, ≥1 medical MCQ benchmark, extractable accuracy, and a
baseline or ablation: Discuss-RAG (R01737), TeamMedAgents (R01998), SAIL/DyLAN-MacNet-AutoGen
(R03161), MedLA (R02016), SEMA-RAG (R02417), DrugClaw/DrugAudit (R01407), MCC debate framework
(R00580), ClinicalAgents (R01617).

Full-text verifications performed in this audit:

| Record | Decision | Verified? |
|---|---|---|
| AI Hospital R02719 | S3 exclude X2 | ✓ MVME scores free-text multi-turn diagnostic dialogue over 506 real Chinese records; MedQA/MedMCQA/PubMedQA appear only in intro/related work — no MCQ-format evaluation. X2 holds. |
| Consistency Dilemma R04701 | S3 exclude X1 | ✓ "a model is first asked to produce an output … then the same model is asked to judge whether its output has that property" — single-model generator–evaluator, no second agent with independent state. X1 holds (MedQA used only as baseline control). |
| MedTraj R03440 | S2 exclude N2/N2 | ⚠ Full text shows generator (Qwen3-32B) + separate LLM judge (Qwen3-8B) + quality-weighted feedback at inference — the N2 ("no multi-agent component") reason is hasty; exclusion verdict likely still holds on benchmark-format grounds (see verdict7.csv). |
| AGILE R02318 | S3 exclude X1 | ✓ Single LLM policy + human expert returning ground truth; X1 holds under strict MAS reading; ablation-clause ambiguity flagged (see verdict7.csv). |
| Pyramid MoA R02846 | S3 exclude X2 | ✓ General-domain benchmarks only (MBPP, HumanEval, GSM8K/MMLU-math, MATH 500); zero medical evaluation in full text. X2 holds. |

Flags (exclusions still hold, but recorded rationale needs attention):

1. **CataractSurg-80K (R01766, X1 via A-R5 code fix)** — recorded basis (specialist agents each
   parse one report type into a shared schema feeding a fine-tuned answerer; BLEU/ROUGE metrics)
   supports exclusion, but the code is debatable: parallel specialization aggregated into a shared
   schema could count as "aggregating before the final answer" (MAS ✓), in which case the cleaner
   exclusion reason is X2 (surgical-planning reports, no MCQ benchmark).
2. **AMIE Video (R02686, S2 N5/N5 multimodal-primary)** — plausible from the abstract (real-time
   audio-visual consultation), but the boundary rule "mixed text + multimodal: judge experiments
   separately" suggests confirming whether the full text contains text-only medical-QA experiments
   before treating N5 as final. Low risk (S1/S2-level decision).

Sampled S2-level exclusions verified at abstract level: GEMA-Score (N3, radiology-report scoring,
no exam QA ✓), Information-seeking failures (N2, single-model agentic evaluation ✓), Oncological
surveillance GPT-4 vs Gemini (N2, two-LLM comparison, no MAS component ✓), Metabolic bariatric
surgery MCQ study (N2 ✓ — has MCQ items but no multi-agent system, so criterion 1 fails first),
Endodontics LLM study (N2 ✓), SycoEval-EM (S3 X2 ✓), LiveMedBench (S3 X2 ✓), MedCollab (S3 X2 ✓),
Counterfactual MAS diagnosis (S3 X2 ✓), KG4Diagnosis (S3 X5 ✓ — benchmark/experiments described as
future work, only demo dialogue reported), IFSO obesity-meds assessment (S3 X1 ✓ — 11 LLMs
independently voting, aggregated by token counting; non-interactive voting per boundary rule),
MedAgentSim (S3 X2 ✓ — free-text diagnoses scored by LLM evaluator), MAC conversational framework
R00896 (S3 X2 ✓ — 4 doctor agents + supervisor meet IN1 but 302 rare-disease case reports are
open-ended with Likert ratings, no MCQ benchmark).

## 4. Identified gaps

**G1 — 55% of sampled triage records never entered screening (largest gap).** 88/160 sampled
records (≈62–65% library-wide) have no S1/S2/S3 decision in either the main v3 dev pool or the
backlog pool. The pilot dedup library (`records.json`) was only partially carried over into the
formal pools; there is no carry-over log documenting which records were merged, re-found, or
dropped. T2_maybe — the tier where "maybe floats up" matters most — has a 62% non-entry rate.

**G2 — ARB spot-check adjudication never executed (concern (b) confirmed, and broader than
reported).** `arb_decision` and `arb_note` are empty for 100% of rows in all five spot-check
files: S1 171/171, S2 235/235, S2b 20/20, backlog S1 102/102, backlog S2 148/148 — **676 rows
awaiting human/ARB sign-off**. The reported "empty arbitration/notes" is not a missing-notes
problem; the entire ARB verification layer is unexecuted, so no exclusion in those samples has
human sign-off.

**G3 — S1 exclusion decisions carry no recorded reasons.** All 1,850 RA=`no` rows (and 1,838
RB=`no` rows) in `S1_merged.csv` have blank reason fields (S1 instructions make reasons optional),
as do all `maybe` rows. S2 is complete by contrast (2,544/2,544 exclusions carry N-codes from both
reviewers) and `S3_final.csv` is complete (513/513 exclusions have X-codes; 145/145 includes have
a written basis). Shared-miss auditing at S1 is impossible after the fact.

**G4 — 113/771 records (14.7%) advanced to S3 but have no full-text decision.** All 113 appear in
`S3/no_text.jsonl` (full text not retrieved; 5 are explicitly in `not_retrieved.csv`). They are
stalled between "advanced" and "decided"; PRISMA flow counts must account for them.

**G5 — Open disagreements and incomplete codes.** Main S3: 24 disagreements recorded, 21
adjudicated; **R01861, R03328, R04695 unresolved** (in `S3_final.csv` they show
`settled_by="A-R5 code fix (include blank; defaulted to exclude, ARB pending)"`). Backlog S3:
**6 exclusions (R05825, R05866, R05917, R05933, R07131, R07509) have blank `reason_code` with
`needs_adjudication=True`**; the backlog has no `adjudicated.csv` at all. Notably the backlog's 170
S3 rows show 0 RA/RB disagreements — itself a shared-miss warning sign (see G6).

**G6 — Shared-miss risk is structurally uncontrolled (concern (c)).** Agreement is very high
(S2 κ=0.9152, po=0.9662; S3: 578/658 = 88% settled by "both reviewers agreed"; backlog S3: 170/170
in agreement), but both verification layers designed to catch shared misses are inactive: ARB
spot-checks unadjudicated (G2) and S1 reasons blank (G3). **MedTraj (R03440) is a concrete
shared-miss example found in this audit**: both reviewers applied N2 ("no multi-agent component")
at abstract level, while the full text shows a generator + separate LLM judge + quality-weighted
feedback structure that meets the MAS boundary rule. High agreement between two AI reviewers does
not rule out shared misses — and nothing downstream currently checks.

**G7 — (minor) "defaulted to exclude, ARB pending" is an undocumented policy.** The 3 S3_final
rows in G5 were defaulted to exclude while awaiting ARB input; the default rule should be recorded
in `protocol/decision-log.md`.

## 5. Recommendations

- **R1** — Reconcile the pilot library with the screening pools: identifier carry-over (PMID /
  arXiv / DOI) or a dedicated S1 title pass for the ~1,430 pilot records with no pool match
  (priority: T1+T2 ≈ 733 records; T3 lower priority). Log the carry-over outcome so PRISMA flow
  counts are reproducible.
- **R2** — Adjudicate the 676 ARB spot-check rows (G2). Start with S2 (235) and backlog S2 (148),
  where N-codes give ARB a checkable basis, and prioritize rows with `fBench=True`.
- **R3** — Require a reason code (N1–N6 reusable) on every S1 `no` decision so S1 exclusions are
  auditable; retrofit at least on the 171-row S1 spot-check sample.
- **R4** — Retrieve full text for the 113 S3-advanced records with no decision (G4), or decide them
  on abstract with a recorded basis and flag for later full-text confirmation.
- **R5** — Close the open disagreements (R01861, R03328, R04695 + the 6 backlog records), fill
  blank backlog reason codes, and create `backlog_2026-12-06/S3/adjudicated.csv` for symmetry with
  the main pipeline.
- **R6** — Shared-miss control: re-screen a random ~10% of both-agree S2/S3 exclusions with fresh
  reviewer context (not the original RA/RB prompts) to estimate the shared-miss rate; adopt a rule
  that records with a medical-benchmark signal (fBench=True) get an independent second pass when
  both reviewers assign the same code.
- **R7** — ARB ruling on criterion 1's "OR internal ablation studies" clause (affects AGILE-type
  single-agent + ablation papers; a consistent ruling shifts the X1/NOMAS boundary), and confirm
  whether "include blank → exclude (ARB pending)" should remain the default.

## 6. Funnel context (for PRISMA cross-check)

- **Main pool**: S1 5,023 → 3,315 advanced (66.0%); S2 → 771 advanced (23.3% of S2); S3 → 658
  decided, 145 include (22.0% of decided), 513 exclude (X1 301, X2 194, X7 12, X5 4, X6 1, X4 1).
  pub_status among decided: published 336, preprint 286, blank 36.
- **Backlog pool**: S1 2,798 → 1,783 advanced (63.7%); S2 → 307 advanced (17.2%); S3 → 170
  decided, 15 include (8.8%), 155 exclude (X1 76, X2 40, X7 31, blank 6, X6 1, X5 1).
- **Total included to date**: 160 studies (145 main + 15 backlog); 113 S3-advanced records await
  full-text decisions (G4), so the included set is not yet final.

## 7. Reason-code vocabulary used in verdict7.csv

| Code | Meaning |
|---|---|
| X1 | multimodal-primary |
| X2 | open-ended-primary (no objective MCQ-format evaluation) |
| X3 | no baseline and no internal ablation |
| X11 | preprint-only (D-040) → `include_preprint_only_for_S8` |
| X20 | not multi-agent (single LLM / single-agent system + modules; corresponds to project code X1) |
| X21 | no medical exam-style MCQ benchmark; general-domain benchmarks only (corresponds to project code X2 for non-MCQ domain coverage) |

Task A verdict counts: 1 exclude (Pyramid MoA), 2 uncertain (AGILE — MAS-clause ambiguity;
MedTraj — open-ended benchmarks vs exam-derived sources). All three were previously excluded
despite medical signals; none of the three exclusions is substantively wrong, but AGILE and MedTraj
each hinge on a criteria-reading question that only ARB can settle.
