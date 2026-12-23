# Round 1 review: editor (IEEE TAI Associate Editor)

## 1. Overall verdict

The draft meets the TAI format rules: 11 pages including references, a 14-word title, a 248-word abstract, a 146-word Impact Statement and 6 index terms, with the parts in the recommended order. The main PDF is anonymous. Its central idea is clear and matters to an AI readership: reported multi-agent gains depend on the comparator and are confounded with extra inference. Sections II-B, IV-E and Table V carry that idea well. It is not ready to submit, for three reasons.

- **The review is unfinished.** The 110 full texts listed as "awaiting decision" were in fact dual-screened, with only 3 disagreements left. The supplementary includes are not extracted, and the pre-specified tests H1–H4 have not been run.
- **Some headline claims go further than the body.** This affects the Abstract, the Impact Statement and the Conclusion.
- **The included/eligible logic and peer-review status are inconsistent.** The paper's own reference list shows this.

Structurally, RQ3 is only half answered in Results. The Background is too thin to place the work for TAI readers who are not specialists in medical AI. The issues below are listed most severe first.

## 2. Findings

**1. Critical: the "awaiting decision" records are stale, and the review is incomplete.**
- **Location:** Fig. 1; 04_results.tex:9–11; 03_methods.tex:112–113; 06_conclusion.tex:19–21.
- **Problem:**
  - The text says 548 of 658 full texts had a settled decision and 110 "awaited one".
  - Methods says only 3 of 24 full-text disagreements are unsettled (21 of 24 settled). Readers cannot reconcile 110 pending records with 3 open disagreements.
  - The κ range given (0.47–1.00) already includes the batches holding these 110 records.
  - The project records show that these 110 records are screened and contain new includes.
  - The Conclusion promises an update once the remaining work is done. That signals an unfinished review to the editor.
- **Evidence:**
  - execution-log.md E-042: batches 17–20 hold the 110 records and are dual-screened. There are 12 new includes, 9 of them agreed by both reviewers, and 3 decision disagreements.
  - `\FlowPendingDecisions` is derived as assessed minus rows of S3_final.csv.
- **Fix:**
  - Finalise the 107 agreed decisions and adjudicate the 3 disagreements.
  - Extract and reconcile any new include that could enter the primary analysis, then regenerate the numbers.
  - Run the H1–H4 sign tests before submission.
  - If any of this has to wait, state in Fig. 1 and Section IV-A exactly what "not settled" means (for example, "dual-screened; decisions not yet finalised"). Also say how many of those records were provisionally included.

**2. Major: "no comparison held the call budget equal" is not supported.**
- **Location:** 00_abstract.tex:19; 06_conclusion.tex:8; Table V row 2.
- **Problem:** The Results say this is a coding gap, not a finding about the literature.
- **Evidence:**
  - 04_results.tex:128–130: "This reflects the coding as much as the literature… did not record whether its call budget equalled".
  - Uncertain: Table S5 has ST115 token ratios of 0.94–1.08.
- **Fix:**
  - Abstract: "…and no comparison was documented at an equal call budget."
  - Conclusion: "…and none was shown to control the call budget."

**3. Major: claims in the Impact Statement and Abstract are not backed by the body.**
- **Location:** 00_abstract.tex:19–20, 27, 30–33.
- **Problem and fix, claim by claim:**
  - **(a) "We examined every published comparison we could find".**
    - Problem: the analysis uses 28 of 134 included studies. Preprints are excluded, 110 records are pending and 15 reports are not extracted.
    - Fix: "We systematically reviewed peer-reviewed comparisons on medical licensing and entrance examination questions."
  - **(b) "Where it was measured, teams made 1.20 to 5.00 times as many model calls".**
    - Problem: 5.00 is the ratio derived by the authors (Table I note b; 04_results.tex:168–169).
    - Fix: "Where reported, teams made 1.2 to 1.6 times as many calls…", or drop "measured" and add "one study's ratio, 5.0, was estimated by us".
  - **(c) "extra cost and energy".**
    - Problem: energy appears nowhere in the body (grep finds it only in the Impact Statement).
    - Fix: delete "and energy".
  - **(d) Abstract: "depend on the comparator as much as on collaboration".**
    - Problem: this implies the review measured the share due to collaboration. The Discussion says neither estimate measures it (05_discussion.tex:18).
    - Fix: "Reported gains therefore depend strongly on the comparator…". This also frees 4 words; the abstract is at 248 of 250.

**4. Major: preprint-only studies are both excluded and counted as included.**
- **Location:** 03_methods.tex:43–54; Fig. 1; 04_results.tex:11–19.
- **Problem:** Criterion (7) makes peer review an eligibility criterion, with exclusion code X11. Yet Fig. 1 counts 69 preprints among the 136 included reports, and no X11 exclusions appear anywhere in the flow. The Results then say 67 "included" studies "failed an admission criterion: preprint only". The PRISMA count of included studies is therefore wrong under the paper's own criteria.
- **Fix:** Choose one of two options.
  - Keep (7) as an eligibility criterion and show the X11 exclusions in Fig. 1. "Included" then becomes 67 studies, and the RoB counts in IV-C change.
  - Make peer review an admission rule for the primary analysis rather than an eligibility criterion (Section III-G), and drop it from the list in III-B.

**5. Major: the reference list contradicts the peer-review classification.**
- **Location:** ref. [7]; ref. [30]; Table S2.
- **Problem:**
  - [7] (MDTeamGPT, cited as Findings of ACL 2026, arXiv:2503.13856) is ST080. Table S2 lists ST080 as "Preprint only (X11…)".
  - ST115 is in the primary analysis but its reference [30] is "arXiv, 2026" only.
- **Evidence:** supplementary.pdf p. ~9, row ST080; refs.bib `chen2503`.
- **Fix:** Verify both venues. If MDTeamGPT is accepted at ACL Findings, move it to the peer-reviewed set and rerun. If ST115's venue cannot be confirmed, run the primary analysis without it, or state the result both ways.

**6. Major: the study with author overlap can be narrowed to two.**
- **Location:** Table III row S7; Table I; Table S5.
- **Problem:** S7 drops one study and 195 − 187 = 8 comparisons. Only ST022 and ST090 have n = 8 in Table I. The per-row data in Table S5 may let a reader recompute S7 and single the study out (I did not test this).
- **Evidence:**
  - execution-log.md line 415 names the overlap study's record (the ST022 report).
  - Both PDFs carry PST creation timestamps, which is a weak location cue.
- **Fix:**
  - During review, report S7 as shift and robustness only (k and n given as "−1 study"), and leave the per-study detail out of the text.
  - Set `\pdfinfoomitdate=1` / `SOURCE_DATE_EPOCH`, or strip the dates, in both PDFs.

**7. Major: RQ3 does not echo cleanly through the paper.**
- **Location:** 01_introduction.tex:34–35; 02_background.tex:51–53; 04_results.tex:164–187; Table V.
- **Problem:**
  - RQ3 has two parts: cost, and whether studies report what attribution needs.
  - The second part is answered only in the "Current practice" column of Table V. That table sits in the Discussion, yet Results IV-H refers to it in its single sentence on reporting practice.
  - IV-G is titled "(RQ3)" but also covers moderators and item difficulty, which are the protocol's secondary questions, not RQ3.
  - Principal Findings (V-A) does not echo the reporting half of RQ3.
- **Fix:**
  - Split IV-G into "Inference Cost (RQ3)" and "Reporting Practice (RQ3)". The second subsection should give the counts in the text: 12 studies reported any cost, 9 repeated runs, 2 seeds, 18 had D3 rated high, 13 released code, 2 released predictions.
  - Move the moderator and difficulty paragraph to "Secondary Questions".
  - Keep the reporting-bias measures as their own subsection.
  - Add one sentence to V-A on reporting practice.
  - Put the cost sentences of V-A (05_discussion.tex:25–29) in their own paragraph.

**8. Major: the Background and the stated contribution are thin for TAI readers.**
- **Location:** Section II (553 words); Section I.
- **Problem:**
  - The Background defines MAS in one paragraph and names four designs, citing included studies. Methods then codes "eight collaboration mechanisms" without defining the taxonomy; only four are named (03_methods.tex:157–158).
  - There is no positioning against existing surveys of LLM multi-agent systems or of medical LLM agents.
  - There is no link to the test-time compute scaling literature, which is the AI-community framing of the "additional inference" confound.
  - The benchmarks are not described. The six MMLU subsets are never named; design/plan.md:110 leaves college biology "case by case".
  - The Introduction never says why the finding matters beyond medicine. Yet the evaluation standard in Table V is framed generally ("Question-Answering Benchmarks").
- **Fix:**
  - Add about 300–400 words; there are 4 pages free.
    - (i) One paragraph on the MAS design space: roles, topology, number of rounds, aggregation by vote versus judge. Define the eight mechanisms or point to a supplementary table.
    - (ii) One or two sentences on test-time compute and sampling baselines.
    - (iii) Two to three sentences placing the review against narrative LLM-MAS and medical-agent surveys. Candidates, all to be verified before citing: Guo et al., IJCAI 2024; Tran et al., 2025; Wang et al., Findings of ACL 2025.
    - (iv) A sentence on each benchmark's item format, and the names of the six MMLU subsets in III-B.
  - Add one sentence at the end of the Introduction and of the Conclusion saying that the comparator and budget confounds apply to MAS evaluation generally.

**9. Minor: the contributions list repeats the research questions.**
- **Location:** 01_introduction.tex:28–36 vs 02_background.tex:49–53.
- **Problem:** Contributions 1–3 and RQ1–RQ3 restate each other within a page.
- **Fix:** Cross-reference them ("C1 answers RQ1…"), or move the RQs into the Introduction and keep the contributions as what the paper delivers.

**10. Minor: the title of II-C does not match its content.**
- **Location:** 02_background.tex:36.
- **Problem:** "Prior Evidence Syntheses" opens with two benchmark studies, and both are also included studies (ST063, ST065).
- **Fix:** Rename it "Prior Benchmark Studies and Evidence Syntheses". The aside "which it abbreviates as MedQA" (line 43) can be cut.

**11. Minor: terms are inconsistent and unexplained for AI readers.**
- **Problem:**
  - The RQ2 comparator goes by four names: "S6 comparator", "most accurate single agent", "strongest single agent" and "best setup".
  - "Arm" is clinical-trial jargon.
  - "Certainty … very low" (GRADE) is unexplained in the Abstract.
- **Fix:**
  - Name the comparator once, for example "strongest same-model single agent (pre-specified as S6)", and use that throughout.
  - Gloss "certainty" in III-H in one clause: confidence that the true effect is close to the estimate.

**12. Minor: one citation is attached to the wrong claim.**
- **Location:** 02_background.tex:11–12.
- **Problem:** Du et al. [5] is cited as a design "on medical examinations". Its evaluations were general benchmarks: arithmetic, GSM8K, MMLU, biographies and chess. I am moderately confident of this.
- **Fix:** Cite [5] for debate in general, and an included study for medical debate (for example [40] or [41]).

**13. Minor: two supplementary tables are never cited in the body.**
- **Problem:** Tables S5 and S6 appear only in the end-matter list. PRISMA item 19 points to S5.
- **Fix:** Cite Table S5 in IV-B or in the Fig. 2 caption, and S6 in III-A.

**14. Minor: the "no hand-typed result" claim is too broad.**
- **Location:** 03_methods.tex:237–238.
- **Problem:** "No hand-typed result" is not literally true. The process statistics (45.9%, 97%, 64%, 13 + 3 rules) and the prior review's OR are typed.
- **Fix:** "Every analysis result in the article is generated…"

**15. Minor: one paragraph does too many jobs, and one novelty claim is too strong.**
- **Paragraph:** 03_methods.tex:107–117 covers adjudication, an authority deviation, the spot check and full-text retrieval. Move the retrieval sentences to the start of III-D.
- **Novelty claim:** The Introduction claims (line 21–22) that no review "fixed the comparator before seeing the results". This review's own protocol followed a pilot, and its tie rule changed after pilot data had been seen. Reword as "applied an accuracy-blind comparator rule".

**16. Minor: the build gives no headroom checks.**
- **Problem:**
  - IEEEtran prints only the journal name in the header. The 25-character running head in `\markboth` never appears; whether TAI's template needs it is uncertain.
  - `check_tai.py`, cited in 00_abstract.tex:3, does not exist. The abstract (248/250) and the Impact Statement (146/150) leave little margin.
- **Fix:** Use the official TAI template, and add the word-count check to `build_tai.py`.

## 3. Checked and found correct

- The order of the parts matches TAI's recommendation. The section is titled "Conclusion and Future Work", and the end matter comes before the References.
- 11 pages including references. Title: 14 words, or 15 if "Multi-Agent" counts as two. Abstract: 248 words. Impact Statement: 146 words. Index terms: 6.
- main.pdf says "Anonymous Authors" and has no acknowledgement or funding section; its Author and Title metadata are empty. In the supplement the institution is masked as "[institution]", and I found no names, URLs or local paths in either PDF.
- These Abstract numbers match the body and the tables: 28 studies and 195 comparisons; +4.70 (+3.00 to +6.30); S6 +1.41 (−0.76 to +2.99); 10 studies with a negative median; the MID of 2.0 is pre-specified (protocol); 10 studies with a cost ratio, in three units; certainty very low.
- "Most studies did not report cost" is consistent with Table V (12 of 28 report any cost).
- There are 17 amendments in Table S1, matching III-A. All main figures and tables (Fig. 1–2, Tables I–V) are cited. The roadmap at the end of Section I matches the sections.
- In III-A, the baseline hierarchy as pre-specified matches protocol_v1.0.md:109 and plan §7.3.
- The S6 robustness statement (shift −2.95 > MID) matches Table III, and the S7/S9/S1/S3 shifts (+0.13) match the text.
- The Limitations are complete with respect to the deviations in Table S1.
