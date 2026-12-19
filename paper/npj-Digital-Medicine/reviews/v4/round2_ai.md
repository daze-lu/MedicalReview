# Round 2 (v4): LLM agents / ML evaluation review

Reviewer role: LLM agents and ML evaluation. Sources read: `main.pdf` (pdftotext -layout, build of 17 Dec 18:59), `parts/02–05`,
`emit_rq_numbers.py`, `emit_derived_numbers.py` (winner's-curse block l.241–260), `refs.bib` (agent and test-time-compute
entries with their check comments), the local full texts `extraction/text/arXiv_2503.07459.txt` (ST065, MedicalAgentsBench)
and `arXiv_2605.01566.txt` (Wunderlich et al.), and the reconciled extraction tables, which I queried through
`analysis/lib` (scripts in the session scratchpad; the queries are quoted under each finding). Round 1 items (E-, M-, F-, C-)
and the decisions in `round1_decisions.md` are treated as settled, and I do not repeat them.

**Verdict:** Not yet ready for the authors' review. The design and the agent-literature framing are mostly sound and
current. Four items still need fixing, all in the parts of the paper a technical reader will check first: the chance
(best-of-k) argument, the first row of the evaluation standard, two confounds that the extraction recorded but the paper
leaves out (answer parsing and reasoning models), and the framing of item difficulty.

---

## Must fix

### A-01 · 研究有效性 validity / 客观性 · Results `03_results.tex:253–256`; Discussion `04_discussion.tex:104–106`; Methods `05_methods.tex:~313–317`
**What is wrong.** The chance-excess calculation treats the single-agent results of one study as *independent* draws
with the binomial item-sampling SE (`emit_derived_numbers.py` l.251–260: `se1 = median(sqrt(p(1-p)/n))`,
`DvWinnerLo/Hi = 0.564/1.163 × se1`). In fact, the configurations compared are the same model run on the **same items**.
Their per-item correctness is strongly positively correlated, and only discordant items create differences between
them. With an equicorrelation ρ, the expected excess of the best of k over their mean is
σ·√(1−ρ)·E[max of k standard normals]. Plausible ρ for prompt variants of one model, 0.5–0.8, shrinks the 1.1–2.3 pp range
to about 0.5–1.6 pp. The item-sampling SE also answers a different question, generalization to new items. Selection
"by chance" on a fixed test set comes from decoding noise and discordance, which are smaller again. The current
sentence, "chance selection of the strongest could account for much of the paired gap" (median gap 2.4 pp), is
therefore an upper bound presented as an estimate, and it points in the direction that favors the multi-agent system.
The guard `DvWinnerHi >= RqGapMedian/2` holds only under independence.
**Why it matters.** This sentence decides how readers weigh S6, the review's central comparator result.
**Fix.** Results: "If the single-agent results were independent, the best of two to five would exceed their mean by up
to about 1.1 to 2.3 pp (…); because they are measured on the same items and are positively correlated, the true chance
excess is smaller, so chance selection could account for part of the paired gap." Methods: add "an upper bound, since
results on the same items are positively correlated". Discussion l.105: "…and chance could account for part of its
paired gap". Optionally, replace the assumed k = 2–5 with the observed number of single-agent candidates per comparison,
which `baseline_numbers` records.

### A-02 · 研究有效性 / 逻辑性 · Table 5 row 1 and row 4 (`03_results.tex:426–436`); Discussion `04_discussion.tex:~176–183`
**What is wrong.** The first item of the standard asks for the "Strongest single agent on the same model, items, and
retrieval access". Taken literally, this means the best single-agent result on the **test** items, which is selection on
the outcome. The paper itself says this favors the comparator (Introduction l.119–120; Discussion l.104–106; A-01).
Row 4 ("Configurations chosen on a validation split") does not say that it covers the baselines too. In current ML
evaluation practice, the fair comparator is a single agent tuned with the **same tuning budget** as the system and
selected on a validation split. MedQA and MedMCQA both have dev splits.
**Fix.** Row 1: "Strong single-agent baselines on the same model, items, and retrieval access (at least zero-shot
chain-of-thought, few-shot, and self-consistency), tuned with the same effort as the multi-agent system". Row 4: "For every
arm, baselines included, configurations chosen on a validation split; number of configurations tried stated". Make the
Discussion paragraph that maps the standard to RQ1–RQ4 match this wording.

### A-03 · 完整性 / 研究有效性 (standard sufficiency) · Table 5; Methods data items `05_methods.tex:250`; Discussion limitations
**What is wrong.** A well-known confound in multiple-choice LLM evaluation is missing: **answer extraction and the
handling of unparseable outputs**. Zero-shot direct prompting is the matched baseline in 57% of comparisons, and it often
loses accuracy through format failures. A multi-agent system with an aggregator or judge returns a clean option letter.
Part of a gain can therefore be parsing rather than reasoning. The extraction recorded both fields, but the paper never
reports them.
**Evidence** (reconciled primary rows, `primary_spec`): `parse_failure_handling` is NR in **226 of 255 rows, and in every
row of 27 of the 29 studies**. `answer_extraction` is NR in 133 of 255 rows (13 studies all NR). No macro exists.
**Fix.** Add emitted macros, a Table 5 row ("Answer-extraction rule and rate of unparseable outputs, per arm | Separates
a reasoning gain from a formatting gain | Not stated in 27 of 29"), and one clause in Discussion limitation 2 ("…including
how unparseable answers were scored").

### A-04 · 相关性 / 完整性 (currency of the test-time-compute argument) · Introduction ¶4–5; Results RQ2; Table 5; Methods `05_methods.tex:250`
**What is wrong.** The RQ2 framing treats "additional inference" only as extra *calls*: self-consistency and repeated
sampling. By 2026, the main single-agent way to spend test-time compute is *internal reasoning* in reasoning models,
where the token budget is the cost and the call count stays at 1. The review extracted `is_reasoning_model` and lists it
among the data items. A macro exists (`\DvReasoningRows` = 82 rows, `\DvReasoningStudies` = 7), but it is cited nowhere.
One primary study (ST065, MedicalAgentsBench) was designed around exactly this contrast, "internalized reasoning models
versus externalized agent-based frameworks", and found the two compound (abstract, local text l.36–49).
**Evidence** (my query, between-study and descriptive only): reasoning-model comparisons, 7 studies and 64 comparisons,
median +6.6 pp (bootstrap CI 3.5 to 15.6); other comparisons, 25 studies and 137 comparisons, +4.0 pp. This shows that
the issue is material, not that reasoning models gain more.
**Fix.** (i) Report the reasoning-model subgroup in Supplementary Table 3, or else drop it from the data-item list
(necessity). (ii) In the Introduction or Discussion, add one sentence saying that a reasoning model's own thinking budget
is a competing use of the same compute, citing st065. (iii) Table 5 row 2: "…at the same call **and token** budget,
including, for reasoning-capable models, the single agent with its reasoning mode". Point out that equal calls are not
equal compute in debate, because each round's context carries the earlier messages (Wunderlich et al., local text
l.306–309).

### A-05 · 引用可靠性 / 客观性 (difficulty framing) · Introduction `02_introduction.tex:144–148`; Discussion `04_discussion.tex:127–130`; Results RQ3
**What is wrong.**
(a) The Introduction makes the difficulty effect sound one-directional ("gains … largest on hard items";
"If collaboration helps mainly on hard items"). Snell et al., the paper cited, found that test-time compute helped most
on easy-to-medium questions and little on the hardest, where scaling parameters paid more. For majority voting, more
calls can *lower* accuracy on hard items (Chen et al., "Are More LLM Calls All You Need?", NeurIPS 2024; not in refs.bib).
(b) Wunderlich et al. define difficulty bins by **the CoT baseline's own solve rate** ("Hard: less than 25% CoT solve
rate", local text l.266–269, 290–294). The hard-subset study in this review selected its hard items by **model failure**:
ST065 kept items "where less than 50% of models provide correct answers", 100 per source benchmark (local text
l.433–442). When strata are defined from the outcome of the models being compared, regression to the mean inflates the
gain of any second attempt on "hard" items.
**Fix.** Introduction: "The benefit of additional test-time computation depends on question difficulty, in either
direction (Snell; Chen et al. 2024), and in one compute-matched study gains were largest on hard items (Wunderlich)".
Remove "mainly". RQ3 Results sentence: add "and the hard subsets were selected by the failure of models, which favors
any method that answers again". Table 5 code row and Discussion: "difficulty strata defined independently of the arms
compared (examinee statistics or held-out models)". Methods already uses "independent baseline accuracy" for extraction,
so the standard only needs to say the same.

---

## Should fix

### A-06 · 引用可靠性 · Discussion `04_discussion.tex:119–121` (and Introduction l.137)
"On general reasoning benchmarks, debate did not outperform self-consistency with the same number of responses
\citep{huang2024selfcorrect}". The bib check comment says this comparison is on **GSM8K only** (Huang et al. §4). In the
Introduction the plural covers Huang and Wunderlich together (as the part header notes), but in the Discussion it stands
alone. Fix: "On a mathematics benchmark (GSM8K), debate did not outperform…".

### A-07 · 引用可靠性 / 贡献清晰性 · Introduction `02_introduction.tex:116–117`
Wang et al. (2024, "Rethinking the bounds") also report that multi-agent discussion beat a single agent **only when the
prompt had no demonstrations** (abstract; this is my recollection, as no local text exists, so check it against
arXiv:2402.18272). That condition is the review's case: 57% of matched baselines were zero-shot direct. Adding it makes
the comparator argument sharper and the citation complete: "…nearly matched the best multi-agent discussion, which helped
only when the prompt had no worked examples".

### A-08 · 贡献清晰性 · Introduction last paragraph (`02_introduction.tex:171–177`)
The contribution is set only against the prior meta-analysis (Zhu et al.). Three included studies (MedAgentBoard,
MedicalAgentsBench, Smit et al.) and the general-domain work cited (Wang 2024, Huang 2024, Choi 2025) already show,
system by system, that strong single agents or voting can match multi-agent systems. The review adds something
different, and the paper should say so: it quantifies across the published medical record how far the *reported* gains
depend on author-chosen comparators (+4.8 to +1.3), shows that cross-study baselines vary more than the gain, and
documents that budget-matched, difficulty-stratified and mechanism-level evidence is almost absent. One sentence:
"Benchmarking studies test selected frameworks under common conditions; this review asks how far the gains that the
published studies themselves report depend on their comparators."

### A-09 · 适用边界与透明性 · Results RQ2 self-consistency paragraph (`03_results.tex:310–320`); Methods RQ2
The number of self-consistency samples was not extracted. In the 116 self-consistency rows, `baseline_config` is only
"CoT-self-consistency". Because of this, the "any cost" gain of +1.0 pp mixes self-consistency budgets that are usually
unknown, and readers cannot tell whether it over- or understates the budget-matched contrast. Say so in one clause. Also
give the units of the 6 near-budget rows; if most are call-matched, they are not token-matched (see A-04).

### A-10 · 完整性 / 客观性 · Discussion limitation 3 (`04_discussion.tex:161–163`); Table 5
"Contamination … was rarely checked": the reconciled data show `contamination_check` NR in 28 of 29 primary studies (only
ST065 checked). Emit this count and use it. Also state the consequence for this design. Within-study paired
comparisons share the model, so contamination mostly cancels in ΔAcc but raises baselines and compresses headroom.
It matters more for the cross-study baseline spread (δ_base) and for transfer. Add a Table 5 row: "Contamination check,
or items released after the model's training cutoff".

### A-11 · 一致性 · Discussion `04_discussion.tex:99–101`
"where a system built from several models was compared with the median of its members, with ensembling". The
median-of-members comparator credits the system with **access to its strongest member** as well as with ensembling. The
least-favorable-member analysis (+4.0 pp) addresses exactly this, so name it: "…with access to its strongest member and
with ensembling, although … comparing them with their best member changed the median by less than the MID".

---

## Consider

- **A-12 · Literature currency.** For H1, "More Agents Is All You Need" (Li et al., TMLR 2024; sampling and voting
  scales with the number of agents) and Chen et al. 2024 (non-monotone scaling of voting with calls) are the standard
  references on diminishing returns from added agents or calls, and both bear on the self-consistency control. Either
  could replace or support the Brown et al. sentence. I am confident of both papers' findings but did not check their
  bibliographic details here.
- **A-13 · Standard, row 2.** Recommend an accuracy-versus-cost *curve*, with self-consistency at several k up to and
  beyond the multi-agent budget, rather than a single matched point. Self-consistency saturates earlier than some
  multi-agent designs (Wunderlich et al., abstract), so a single point can favor either arm.
- **A-14 · Intermediate control.** Self-consistency removes interaction *and* prompt diversity. A diverse-prompt (role)
  ensemble without exchange would isolate interaction. This could go in the Table 5 "why" column or a Discussion clause.
- **A-15 · Table 5 row 4, "Not assessed".** Methods says one RoB rule rates D1 high when arms were chosen on test-set
  accuracy. If that rule fired in any primary study, Table 5 can give a count instead of "Not assessed".

## Checked and correct (no action)

- Kapoor et al. (cost-controlled agent evaluation); Brown et al. (majority vote without a verifier plateaus); Snell et al.
  (benefit depends on difficulty; the wording is fine apart from A-05a); Choi et al. (first-round vote; medical MMLU subset
  included); Wunderlich et al. (+1.3 and +2.7 pp at equal compute on MMLU-Pro, 70B; local text l.50–58, 290); st065
  contamination wording (MELD, open-weight models up to 95% reproduction; local text l.237–247).
- The definitions are technically sound. Self-consistency is defined correctly and kept out of "multi-agent" by the
  eligibility rule. Mixture-of-agents is defined correctly. R is never pooled across units, and derived ratios are
  flagged. "Matched on model and items, not on compute" is stated. The interpretation of the 19/19 ablations (a system
  depends on its components, not that one mechanism beats another; selective reporting and test-set tuning) is correct
  and current. The heterogeneous-ensemble caveat and the sensitivity analyses for it (+4.4 without such systems; +4.0
  with the least favorable member) are appropriate.
- The S6 strongest single agent for ST097 is a retrieval single agent, but its multi-agent arm also used retrieval
  (`m_rag` TRUE), so S6 does not give the comparator an access advantage there.
