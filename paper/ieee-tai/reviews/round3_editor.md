# Round 3 — handling editor (Associate Editor, IEEE TAI) — 2026-12-16

## 1. Overall verdict and recommendation

The manuscript is now well built. Its central message is clear, important to an AI readership and well
supported: reported multi-agent gains depend on the comparator, and they cannot be separated from extra
inference. Section II-B, IV-E, Table IV and V-A carry it. The research questions are echoed in the Results
headings, the Discussion and the Conclusion. Every flow count I checked adds up. Calibration is
mostly right (V-A: "neither establishes nor excludes"). It meets TAI's format rules: a 14-word title, a
250-word abstract by the build's count (251 by a whitespace count of the PDF text), a 136-word Impact
Statement, 6 index terms, the recommended order, 12 pages, and anonymous PDFs with empty metadata.

**Recommendation: return to the authors before external review, for a data lock and minor textual
revision. Do not send it to referees yet.** The reason is new evidence from round 2.

- The evidence that could still enter the primary analysis is close in size to the evidence already in it (29 studies):
  - 17 main-search records have an unverified candidate peer-reviewed version;
  - 9 late includes are not extracted;
  - 15 supplementary reports are not extracted, 8 of them peer-reviewed.
- Referees would therefore review headline numbers that are likely to move.

After the lock, and once the author-only red items are filled and D-042/D-043 are confirmed, the paper is
ready for referees. The text changes below are small, and none needs more than the three free pages.

## 2. Findings (most severe first)

**1. Major — interim scale understated and overstated.** *Location:* Abstract (00_abstract.tex:20–21);
V-C (05_discussion.tex:68–70).
- *Problem:* The abstract names the 9 + 15 unextracted reports but not the 17 preprint candidates.
- V-C says that, once verified, the 17 "would bring them into the primary analysis". That overstates it:
  - `\PreprintPubCandidatesMain` counts *records* with an OpenAlex title match (`hit = PUBLISHED?`, 17
    of 73 main-pool non-published records in `screening/S3/preprint_published_check.csv`);
  - the records are drawn from all non-published includes, not only from studies that meet the other
    admission criteria. Only 29 of 134 included studies met those criteria.
- *Fix:*
  - (a) Preferred: verify the candidates, extract the late includes, re-run, then submit.
  - (b) Otherwise, emit a macro for the number of candidate *studies* that also meet the other criteria in
    either extraction table (as for `\TaiSEightUnrec*`). Then write in V-C: "…and 17 preprint-only reports
    have a candidate peer-reviewed version (title match, unverified); the X of them that meet the other
    admission criteria would enter the primary analysis if confirmed."
  - In the abstract, replace the last sentence with: "This interim analysis excludes 24 included reports
    awaiting extraction and X preprint-only studies whose peer-reviewed versions await verification."
    To pay for the extra words, delete "in three incompatible units".

**2. Major — the winner's-curse sentence uses the wrong quantity and skips the inference.** *Location:*
05_discussion.tex:27–30.
- *Problem:* `\TaiSEDiffMedian` is computed as sqrt(2p(1−p)/n). That is the SE of an *unpaired*
  difference, and its median is taken over 105 *rows*, not over a "median comparison".
- The size of the bias from picking the best of k single-agent results depends on two things the text
  does not give:
  - the SE of one accuracy, about 2.7/√2 ≈ 1.9 pp;
  - k, the number of single-agent results per study.
- For k = 2 to 5 the expected excess is roughly 0.6–1.2 SE, about 1–2 pp. "Part, but probably not all" is
  plausible, but the reader cannot check it (round 2, A8, asked for the bound).
- *Fix:* emit the median number of single-agent results per primary study (k̃). Then write: "Each
  single-agent accuracy had a median standard error of about 1.9 pp (105 rows that stated their number of
  items). Choosing the best of the k̃ single-agent results a study typically reported would raise the
  comparator by chance by about Y pp, part but probably not all of the 3.50 pp fall."

**3. Major/minor — an unverified claim, and IV-G duplicated.** *Location:* 05_discussion.tex:35–39;
04_results.tex:198–201.
- *Problem:* "studies that reported cost were judged against stronger baselines than those that did not"
  is inferred from the selection rule, not measured. (Table I's medians are about +3.65 pp with R vs +5.00
  pp without, but that contrast is confounded.)
- The explanation of why the call ratios are small is given twice.
- *Fix:* in V-A, write: "Because the selection rule picks the baseline closest in cost (Section IV-G),
  reported call ratios of 1.20 to 1.60 understate the 2.9 to 11.9 calls per question the systems made, and
  studies that reported cost were compared with costlier, and possibly stronger, baselines." Keep the
  mechanism once, in IV-G.

**4. Minor — the round-2 contrasts paragraph in IV-D is overloaded.** *Location:* 04_results.tex:106–118.
- *Problem:* The paragraph holds 14 numbers in three contrasts. Contrasts 2 and 3 address the same concern
  (ensembling in systems built from several models) but are separated, and the 7.35 pp range sits between them.
- *Fix (same macros):* "Three post hoc contrasts qualify this estimate. First, systems that a study
  proposed gained more (+6.00 pp, 95% CI +4.30 to +8.72; 21 studies) than competing systems the same studies
  re-ran (+3.53 pp, +0.90 to +5.15; 18 studies); within the 10 studies with both, the difference was +1.90 pp
  (+0.35 to +5.00). Second, systems built from several different models (91 rows, 9 studies) were compared
  with the median of their member models. Without them the median was +4.44 pp (+2.20 to +6.00; 24 studies).
  Third, reducing every tie set to its least favorable baseline gave +4.00 pp; for the 15 tie sets (4 studies)
  of member models, that baseline is the best member, and within a tie set the gain varied by a median of 7.35 pp."

**5. Minor — a transparency sentence interrupts RQ2.** *Location:* 04_results.tex:129–133.
- *Problem:* The pre-correction S6 sentence (+2.00 pp, 28 → 29 studies) sits between the result and its
  illustration (MedAgentBoard and MedicalAgentsBench).
- *Fix:* move it to the end of IV-E and shorten it: "Before the corrections described in Section III-E
  and Table S1, the S6 median was +2.00 pp (−1.00 to +4.50; 26 studies), with the same verdict."

**6. Minor — section echo: reporting bias is in the wrong subsection.** *Location:* IV-I
(04_results.tex:216–228) vs III-H.
- *Problem:* IV-I does two jobs: reporting practice (RQ3) and reporting bias. The Methods pair reporting
  bias with certainty (III-H), and the two measures feed Table V.
- *Fix:*
  - Retitle IV-I "Reporting Practice (RQ3)".
  - Move its last three sentences to the start of IV-J, retitled "Reporting Bias and Certainty of
    Evidence (RQ1)".
  - Update PRISMA checklist item 21.

**7. Minor — the eight coded mechanisms never appear in the main text.** *Location:* II-A, III-E, IV-B, IV-H.
- *Problem:* The Background introduces eight mechanisms and the Methods codes them, but no result about
  them appears outside Table S4. AI readers will look for this most.
- *Fix (about 5 lines; emit as macros):*
  - IV-B: "Debate and parallel generation were each present in 25 studies, role specialization in 23,
    hierarchy in 20 and verification or critique in 18 (Table S4)."
  - IV-H: "Descriptive medians differed little between mechanisms (+3.90 pp with debate to +6.28 pp with
    heterogeneous models, overlapping intervals) and showed no monotone pattern with the number of agents."
  - The heterogeneous-models figure echoes the ensembling point in V-A.

**8. Minor — calibration in the Abstract and Impact Statement.**
- "Across 29 peer-reviewed studies" (00_abstract.tex:12): ST115's venue is unconfirmed (Table I note a).
  Confirm the venue, or write "29 studies".
- "below the minimal important difference": the interval reaches +2.67. Write "a median below the minimal
  important difference".
- "Certainty of evidence was very low": only the primary estimate was graded. Write "Certainty in the
  primary estimate was very low".
- Impact Statement, "for its accuracy alone" (line 31): replace with "on the strength of benchmark accuracy".
  Add one sentence for TAI's readership (the statement would be 149 words): "The same controls apply wherever
  multi-agent systems are benchmarked against single models."

**9. Minor — the Conclusion states the S6 result as fact.** *Location:* 06_conclusion.tex:7–8.
- *Problem:* "most of that advantage disappears" treats an estimate with a CI of −1.00 to +2.67, and an
  upward-biased comparator, as a fact.
- *Fix:* "…but against the strongest reported single agent the median gain falls to +1.30 pp, an estimate
  compatible with no advantage, and few comparisons were made at a similar inference cost." Also change
  "What the literature measures" to "What reported gains measure".

**10. Minor — the reason given for no imprecision downgrade does not match Table V.** *Location:*
04_results.tex:264 vs Table V row "Imprecision".
- *Problem:* The text says the interval "lies wholly above the MID", but the table's criterion is whether
  the interval excludes zero, its width and the number of studies.
- *Fix:* "…because the interval excludes zero, is 3.20 pp wide and rests on 29 studies."

**11. Minor — PRISMA checklist cites the wrong tables.** *Location:* build_supplementary_tai.py:152, 156
(Table S6).
- *Problem:* Item 22 (certainty) cites Table IV, and item 23d (implications) cites Table V. Certainty is
  Table V and the standard is Table IV.
- *Fix:* swap the two references.

**12. Minor — wording and references.**
- 03_methods.tex:33: "27% of the comparisons" should be "27% of the primary rows" (IV-G and the round-2
  definitions use rows).
- 03_methods.tex:61: preprint-only studies "do not enter the syntheses". They do enter S8 and the
  publication-bias contrast. Write "do not enter the primary analysis".
- 01_introduction.tex:39–40: the standard is "derived from the reporting gaps it found", but Table IV's
  configuration-selection row is "Not assessed". Add "and from general guidance on agent evaluation".
- 02_background.tex:64: replace "medical question answering in general, which it abbreviates as MedQA, as
  odds ratios" with "pooled, as odds ratios, 30 comparisons from eight studies of medical question
  answering in general, not only the MedQA benchmark".
- Reference [13] prints "pROSPERO" because BibTeX lowercased it. Brace it: `note={{PROSPERO} CRD…}` (the
  override is in build_tai.py:93).
- Reference [51] says "to appear" for ICML 2026, which has now been held. Check for a PMLR volume
  (unverified).

## 3. Answers to the specific questions

- **(1) Missing or unnecessary content.** Nothing needs cutting.
  - Table I and Fig. 2 overlap, but the figure earns its place.
  - The detail in the Methods is the price of transparency, and the Limitations summarize it rather than
    repeat it.
  - Add only items 7 and 1(b). The paper will stay near 12 pages.
- **(2) Claims vs Results.** Abstract, Impact Statement and Conclusion match the Results numerically. I
  checked k, n, medians, CIs, 11 negative studies, 10 studies with R, 2 studies with self-consistency, 12
  reporting any cost, and 2.9–11.9 calls. Calibration needs items 1, 8 and 9.
- **(3) Scope and format.** The paper is in TAI's scope as an evaluation-methodology review. Table IV and
  V-D generalize beyond medicine. Format and anonymity are compliant (see verdict); S7 is withheld
  appropriately.
- **(4) Round-2 additions.**
  - The new references ([21], [22], [25]) sit naturally in II-B and V-B/V-D.
  - The cost paragraph in IV-G is clear but duplicated in V-A (item 3).
  - The winner's-curse sentence needs item 2.
  - The IV-D contrasts overload the paragraph (item 4).
  - V-A's second paragraph is long but has one job (biases in both directions). Optionally, start a new
    paragraph at "In the other direction".

## 4. Checked and found correct

- PRISMA flow arithmetic:
  - main search: 8654 − 3631 = 5023 → 3315 → 771 → 658; 548 = 412 + 136; 110 = 98 + 9 + 3; exclusion reasons sum to 412;
  - supplementary search: 11540 − 8700 − 42 = 2798 → 1783 → 307 → 176 = 155 + 15 + 6.
- Admission tallies: 29 + 3 + 102 = 134 (66 + 19 + 6 + 2 + 4 + 1 + 4 = 102).
- Table II: every column sums to 29.
- GRADE: downgrades, the width of 3.20 pp, and "very low without publication bias".
- Cost units in IV-G match Table I (4 calls, 2 tokens, 4 US$); near-budget rows 3 + 8 + 7 = 18.
- RQ echo: Introduction → IV-D, IV-E, IV-G, IV-I, IV-J → V-A → VI.
- Title 14 words; 6 index terms; running head 25 characters; no identifying strings in main.pdf or
  supplementary.pdf; Acknowledgment withheld.
