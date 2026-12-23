# Round 3 — first reader (ML PhD student who builds LLM agents; read main.pdf cold, 12 pp)

## Overall verdict

The story is clear, and I could follow it without knowing what a systematic review is. Against a "basic" baseline, multi-agent systems gain about 5 pp. Against the best single agent the same paper reports, they gain about 1 pp, and the interval includes zero. Nobody controls compute, so the field cannot tell collaboration from extra inference. Section II-B is the best page in the paper for my community.

Four things cost me trust or time:
- The name "matched baseline" suggests compute-matched, but it means something else.
- There is no rationale for excluding arXiv-only work, which removed 66 of 134 studies.
- Revision history appears in Methods and Results (bugs found, filters corrected, earlier S6 values).
- The paper says almost nothing about the AI agents that did the review. This is the venue's own topic.

Table IV says what to report but not how to report it.

## 1. Abstract impression vs. full paper

**After the abstract I thought:**
- Multi-agent LLMs beat a weak single-agent baseline by about 5 pp.
- They roughly tie the best same-model single agent (+1.3 pp, CI includes 0).
- Almost nobody reports cost or compares against self-consistency at equal cost.
- Recommendations: a strongest baseline, a self-consistency control at equal calls and tokens, cost per question, and repeated runs.

**After the full paper:** that impression was right. Four things that matter were missing from the abstract:
- **The +4.80 baseline is not "basic" by design.** The rule first picks the baseline closest in cost and then the one the authors designated. In practice it was zero-shot in 57% of cases (p6, IV-B). The Impact Statement's "basic single-model setup" mischaracterizes the rule.
- **+1.30 is itself biased against the multi-agent system.** It is a best-of-several selection (p9, V-A). Neither number is "the" effect, and the abstract does not say so.
- **The analysed evidence is peer-reviewed only.** For an ML reader this is a surprising restriction and should be in the abstract.
- **Undefined terms in the abstract.** "arm", "comparisons" (the unit), "certainty of evidence" (a technical rating) and "minimal important difference" (who set it, and why 2.0) are not defined. The abstract also switches from "percentage points" to "points".

**Fix (abstract):**
- After "blind to accuracy", add: "(usually zero-shot prompting)".
- After "(−1.00 to +2.67)", add: "; because this comparator is the best of several noisy results, the true gain likely lies between the two estimates".
- Replace "Certainty of evidence was very low" with "Certainty of evidence (GRADE) was very low".
- Use "percentage points (pp)" throughout.

## 2. Where I got lost (in reading order)

1. **"matched baseline"** (p1 RQ1; used throughout) — major. To an ML reader "matched" means compute-matched. Here it means a rule-selected baseline on the same model and items. I only learned this on p4. Fix: rename it "rule-selected baseline" everywhere. If the name stays, add to RQ1: "(matched on model and items, not on compute)".
2. **Abbreviations used before they are defined:**
   - "PRISMA 2020" (p1 Intro) is expanded only on p2.
   - "GRADE" (p5 III-H, first sentence) is expanded three sentences later.
   - "S6" (p3 III-A) appears before S1–S9 are defined (p5 III-G).

   Fix: expand each at first use. At p3, write "sensitivity analysis S6 (the strongest reported single agent as comparator; Section III-G)".
3. **"We code eight collaboration mechanisms"** (p2 II-A). In ML, "code" reads as "implement". Also, "early stopping" means a training regulariser to me. Fix: "We classify systems by eight mechanisms … and early stopping (ending discussion once agents agree)".
4. **"which it abbreviates as MedQA, as odds ratios"** (p2 II-C). I had to re-read this. Fix: "pooled, as odds ratios, 30 comparisons from eight studies of medical question answering in general (which it calls 'MedQA', not the benchmark of that name)".
5. **"17 amendments, six of which were made before the protocol was frozen"** (p3 III-A). How can a protocol be amended before it is frozen? Fix: "17 changes to the draft or frozen protocol (six before the freeze)".
6. **Peer-review restriction** (p3 III-B) — major for this audience. MAS work lives on arXiv, yet no reason is given for dropping preprint-only studies. Also confusing: "amendment made after provisional results" sits next to "code admitted only peer-reviewed studies from the outset". Fix:
   - Add one sentence of rationale (e.g., to exclude unrefereed versions and duplicate reports).
   - Rewrite: "The analysis code admitted only peer-reviewed studies from the start; an amendment, made after provisional results were known, brought the protocol into line."
7. **"included studies that do not enter the syntheses"** (p3; Fig. 1). The included vs analysed vs "admitted" distinction is never stated once, plainly. Fix: add to III-B: "'Included' means eligible; 'admitted' means entering the primary analysis."
8. **"Results on one benchmark were kept apart … although the summary statistics pool comparisons across them"** (p3). Fix: "were recorded as separate comparisons, which the summary statistics then pool".
9. **"evidence-map sets"** (p3, p5, Table III, Table V). This is SR jargon. Fix: rename to "in-house question sets".
10. **Step 4 of the hierarchy** (p4): "the more standard configuration, in the order zero-shot direct …". This systematically prefers the weakest baseline, and no reason is given. Fix: add "(the configuration most often used as a baseline in this literature)", and note here, not only on p9, that this choice favours the multi-agent system.
11. **"rows" vs "comparisons"** (p4). The definition is buried at the end of a paragraph. Later counts switch between the two ("155 of 255 rows", "201 comparisons"). Fix: move the definition into its own sentence at the start of III-E.
12. **"lowest condition identifier"** (p4) is an internal term. Fix: "an arbitrary tie-break by condition label".
13. **"carried no flag preventing attribution"** (p5 III-G). Fix: "had no feature that prevents attributing the gain to the multi-agent design (for example …)".
14. **Bug reports in Methods** (p5). Two sentences read like a changelog and made me wonder what else is wrong:
    - "Because of a coding mismatch, the analysis code did not apply…"
    - "As first run, the filter of S4 … removed nothing"

    Fix: correct the code and re-run. If that is impossible, move these to Table S1 and keep one sentence: "Two filter errors found after the first run are listed in Table S1; neither changes a conclusion."
15. **"no benchmark had the five comparisons with variances from three studies that the protocol required"** (p5). Fix: "the protocol required, per benchmark, at least five comparisons with reported variances from at least three studies; none qualified".
16. **"23 to 26 further preprint-only studies … (the range spans the two extraction agents)"** (p5). I could not tell why this paragraph is there. Fix: move it to the Table III note or to Table S2.
17. **"starting at moderate because the comparisons are within-study and paired"** (p5 III-H). Without GRADE background this is unanchored. Fix: prepend "GRADE starts randomized evidence at high and observational evidence at low;".
18. **"548 were decided before the data were extracted … The remaining 110, obtained later"** (p5–6 IV-A). This needed a re-read. Fix: "548 full texts were assessed before extraction began; 110 obtained afterwards were screened later and are not yet extracted".
19. **"before the status correction that brought the primary analysis from 28 to 29 studies"** (p6 IV-E). "Status correction" is undefined, and the earlier S6 value (+2.00) is revision history. Fix: move it to Table S1. In the text: "An earlier version of this comparator, before value corrections, gave the same robustness verdict (Table S1)."
20. **"The standard error of an accuracy difference was 2.7 pp in the median comparison"** (p9 V-A). Fix: state how it was computed (e.g., "binomial, unpaired, from the stated number of items").
21. **Imprecision rationale is inconsistent.** IV-J (p9) says no downgrade "because the bootstrap interval lies wholly above the MID". Table V's criterion is "interval includes zero". Fix: use the table's criterion in the text: "No downgrade for imprecision: the interval excludes zero, is 3.20 pp wide and rests on 29 studies".
22. **Intro vs Table IV.** The Intro says the standard is "derived from the reporting gaps it found" (p1). But Table IV row 3 reads "Not assessed". Fix: either change the Intro to "derived from the reporting gaps it found and from general agent-evaluation guidance [21]", or assess that row.

## 3. Is the take-home actionable for MAS builders? (Table IV, V-D)

**What it says:** clear. Don't claim collaboration helps until you beat (a) your strongest same-model single agent and (b) self-consistency, or a no-exchange vote of the same models, at equal budget. V-D's last sentence is a quotable rule. The "vote of the same models without exchange" control for heterogeneous systems is the most useful line in the paper for me.

**What I still would not know how to do:**
- **Match calls and tokens at once.** Debate transcripts make per-call contexts long, so self-consistency matched on calls uses far fewer tokens. Which budget comes first? Fix: in Table IV, say "match total (input + output) tokens; report calls too". Better still, recommend reporting accuracy against budget for self-consistency at several k and placing the multi-agent system on that curve. The protocol already planned Pareto fronts (p3 III-A).
- **Build the "strongest single agent" without test-set selection.** The paper itself says best-of-several favours the comparator. Fix: "strongest single agent, with prompt and decoding chosen on the same validation split and search budget as the multi-agent system".
- **Know how many items and runs are enough.** The median standard error of 2.7 pp (p9) means typical evaluations cannot detect the 2.0 pp MID. Fix: add to the "Repeated runs" row: "≥3 runs; paired test over items (e.g., McNemar or paired bootstrap); full test split, so the standard error of the difference is below the MID".
- **Name a dated model version.** Fix: give an example such as "API snapshot identifier, or weights hash for open models".
- **Handle contamination and reasoning models.** Both are in Future Work but not in the standard. Fix: add a row: "Contamination check or post-cutoff items — shows the gain is not memorisation".

**Suggested change to Table IV:** add a fourth column, "Minimum report", with one concrete line per row. For example:
- "SC@k with k set so total tokens are within ±10% of the MAS"
- "mean ± SD over 3 seeds"

TAI allows 15 pages and the draft uses 12, so there is room for this.

## 4. Figures and tables on their own

- **Fig. 1 (PRISMA flow):** readable, but the biggest drop is invisible. "Included: 134 studies" goes straight to "Primary analysis: 29", with the reasons left to Table S2. Also opaque:
  - "decided before extraction (n = 548)"
  - "a further 42 kept the decision of the record they duplicate"

  Fix: add a box under Included: "Not admitted (n = 105): preprint only 66; no primary-tier benchmark 19; …". Reword the 42 as "42 duplicates inherited an earlier decision".
- **Table I:**
  - Column headers "S6" and "R" are cryptic. Fix: rename to "∆Acc vs strongest" and "Cost ratio".
  - Ratios below 1 (0.94) mean the MAS was cheaper. That is surprising and unexplained. Fix: add "values <1, MAS cheaper than its baseline".
  - The ST codes are meaningless, but the Ref column rescues them.
  - SB6 lumps closed-source models with mixed-band systems. Splitting them would help readers.
- **Table II:** the note names the critical domains but not why they matter. Fix: append "a high rating on any critical domain makes the overall rating high".
- **Table III:**
  - "Shift" does not say which median. I checked: it is the median over comparisons. Fix: "Shift, change in the median over comparisons".
  - "at either level" is ambiguous. Fix: "at both levels".
- **Table IV:** self-contained. Fix: give the denominators in the cells, e.g., "A stronger single agent … in 22 of 29 studies"; "2 of 29 studies near the same cost".
- **Table V:** footnote a reports a stale value (17.4%) beside the current one (18.8%). Fix: grade on the current value, or drop the stale one.
- **Fig. 2:** clear from the caption. Two gaps:
  - Marker meanings are only in the caption. Fix: add an in-plot legend ("● matched baseline ◇ strongest single agent").
  - The two overall medians are only in the caption. Fix: draw them as short vertical ticks or a summary row.

  The figure duplicates Table I's ∆Acc and S6 columns. That is acceptable, but one of them could drop the numbers.

## 5. Repetition, over-detail, thinness

- **Over-detailed for its importance:** the revision history in the main text.
  - Coding-mismatch and S4-filter sentences (p5)
  - The pre-correction S6 value and "28 to 29" (p6)
  - The Table V footnote
  - "values in seven studies were corrected … after S6 had first been computed" (p4)

  Move all of it to Table S1 and keep one pointer sentence. Limitations (V-C) already lists every post hoc change, so nothing is hidden.
- **Repetitive:**
  - The self-consistency rationale appears in II-A, II-B, V-A, V-D and VI. Fix: cut the V-D restatement to "Table IV lists the items; the first two address …".
  - "call ratios of 1.20 to 1.60 conceal 2.9 to 11.9 calls" appears in both IV-G and V-A. Keep only the V-A version.
- **Too thin:**
  - **The AI-agent review pipeline (III-I, three sentences plus a placeholder).** For TAI readers this is the most novel method in the paper. Add one paragraph covering:
    - the number of agents per stage
    - how instance isolation was enforced
    - tool access (PDF conversion)
    - the observed failure modes (45.9% row disagreement, 64% RoB agreement), with their fixes
    - what the human checked

    Point to the repository for prompts.
  - **Mechanisms (IV-H).** A builder wants to know which mechanism looks promising. Add one sentence giving the descriptive pattern in Table S4, with the between-study caveat. Or say plainly that no mechanism stands out.
  - **Reasoning models.** Say how many primary comparisons used reasoning-model backbones (even "none" is informative).
  - **MID = 2.0 pp.** Add one clause on why 2.0, e.g., "chosen as roughly one run-to-run SD on MedQA" if that is the reason. Otherwise say it is arbitrary.

## Checked and fine

- I checked Fig. 1's arithmetic:
  - 548 = 412 + 136
  - 658 = 548 + 110
  - 176 = 155 + 6 + 15
  - 136 = 63 + 69 + 4
  - 2840 − 2798 = 42
- In Table III, Shift equals the change in the median over comparisons for S1, S5, S8 and S9.
- Fig. 2 matches Table I's ∆Acc and S6 values for the outliers I spot-checked (ST059, ST099, ST130).
- Section II-B and Discussion V-A ("biases run in both directions") are clear and balanced. Do not cut them.
