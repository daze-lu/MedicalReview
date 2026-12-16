# Round 1 review: citations, figures and tables, supplement

## Overall verdict
The numbers in the figures and tables are internally exact. Fig. 1 adds up in every box, Table I matches Fig. 2 and the text, Table II matches Table S3, and Table S2 matches the admission-gate counts. Most citations support the sentences they are attached to. The problems fall in three groups:
- **One included study is classified wrongly.** The draft cites the peer-reviewed version of one included study, yet excludes that study as "preprint only".
- **Two citations misstate their sources.** Smit et al. is described as outside medicine and as using a matched budget. MedAgentBoard is described as comparing on the same backbone.
- **Fig. 1 and Table S1 omit things.** Fig. 1 mislabels 107 concordant decisions as "awaiting decision", and Table S1 leaves out several deviations that the main text states.

Fig. 2 is accurate, but its study labels are too small to read in print. The supplement is anonymised.

## Findings

**1. Major: an included study is gated out as a preprint, although the draft itself cites its peer-reviewed version.**
- **Location:** 01_introduction.tex:15 (`chen2503`, ref. [7]); supplementary Table S2, row ST080.
- **Problem:** Ref. [7] is MDTeamGPT in *Findings of ACL 2026*, pp. 28578–28606. Table S2 classifies the same study, ST080, as "Preprint only (X11 under A-012)". Criterion (7) says the peer-reviewed version is the report of record.
- **Evidence:**
  - screening/S3/study_groups.csv:131 links R04866 (doi 10.18653/v1/2026.findings-acl.1427) to ST080.
  - analysis/outputs/exclusion_decomposition.csv:80 gives "IN7 publication-status gate (preprint)".
  - I checked all 67 preprint-gated studies against study_groups.csv. ST080 is the only one with a non-preprint DOI in its group.
- **Fix:**
  - Re-gate ST080 and re-run the analyses, since it may enter the primary analysis.
  - Update Table S2, Fig. 1 and the macros.
  - Cite it as `st080` in the Introduction, so that readers can link ref. [7] to ST080.
  - `ma2509` (ref. [8]) is likewise the included study ST050. Cite it as `st050` as well.

**2. Major: Smit et al. (ref. [18], ST129) is described as outside medicine and matched-budget, and this contradicts the Discussion.**
- **Location:** 02_background.tex:27–32; 05_discussion.tex:40–43.
- **Problem:**
  - The Background introduces the sentence with "Outside medicine, comparisons at a matched budget disagree" and cites [18] as the third such comparison. ST129 benchmarks mainly on MedQA, PubMedQA and medical MMLU, and it is a primary study (Table I).
  - Smit et al. compare strategies along a cost axis, not at an equal budget. The paper plots accuracy against cost per question.
  - The Discussion cites [18] among the non-medical matched-budget comparisons, then says "no such comparison was coded in the medical studies reviewed here". That is self-contradictory.
- **Evidence:** extraction/text_layout/arXiv_2311.17371.txt, lines 172 and 243–244 ("three standard medical datasets (MedQA, PubMedQA and MMLU)").
- **Fix:**
  - Remove [18] from both "outside medicine" sentences.
  - Instead write: "One included study, on MedQA, PubMedQA and medical MMLU, found that debate protocols did not reliably outperform self-consistency or ensembling, although not at an equal budget [18]."
  - Also check whether Choi et al. [17] used an MMLU professional-medicine subset. If it did, "outside medicine" is inexact there too (unverified).

**3. Major: MedAgentBoard's finding is misstated as "on the same backbone".**
- **Location:** 02_background.tex:39–40.
- **Problem:** MedAgentBoard reports that multi-agent methods "generally show performance improvements over their single base LLM". What they fail to beat consistently is the best single LLM, such as GPT-4o or DeepSeek-R1, which are different models. The draft inverts this into a same-backbone claim, which is the very concept (S6) the review tests.
- **Evidence:** text_layout/arXiv_2505.12371.txt:485–489 and 366–367.
- **Fix:** "MedAgentBoard found that multi-agent frameworks improved on their own base model but did not consistently surpass the best single-LLM configurations, including stronger models [19]."

**4. Major: Fig. 1 and Sec. IV-A describe 110 reports as "awaiting decision", but 107 of them already have agreed decisions.**
- **Location:** figures/prisma_flow.tex:40; 04_results.tex:9–11; 03_methods.tex:112–113.
- **Problem:** "Reviewed, not yet settled (n = 110)" sits beside "Of 24 full-text disagreements … 21 had been settled". Together these imply 3 open cases, not 110.
- **Evidence:** Of the 110 records in screening/S3/S3_merged.csv that are absent from S3_final.csv:
  - 98 are agreed excludes;
  - 9 are agreed includes;
  - 3 are disagreements.
- **Fix:**
  - Relabel the box "Dual-reviewed, final decision not yet recorded (n = 110; 107 concordant, 3 disagreements)".
  - Say in Sec. IV-A that these are the last four batches, screened with the changed reviewer model.
  - Better still, finalise the 107 concordant decisions so that the 9 agreed includes are counted.

**5. Major: Table S1 does not cover every deviation that the main text states.**
- **Location:** supplementary Table S1; 03_methods.tex:32–35, which claims "every known deviation".
- **Problem:** Six items are missing or not locatable:
  - The full-text calibration set had 12 records, against at least 60 planned (Methods III-D).
  - The supplementary search was screened without a new calibration.
  - Three adjudication rules were added after the disagreements were seen.
  - OpenAlex, a main-search source under A-004, was not merged into the main pool.
  - Disagreements about the author-overlap study were not adjudicated independently of that member.
  - The "five amendments incorporated into v1.0 before it was frozen" cannot be identified. The A-series dated 2026-09-25 has six entries, and the gap at A-008 is unexplained.
- **Evidence:** In the Table S1 segment of supplementary.tex, "calibrat", "adjudication", "overlap" and "incorporated" occur 0 times. OpenAlex appears only in A-004 and A-006.
- **Fix:**
  - Add a deviation row for each of the five missing items.
  - Mark which amendments are pre-freeze.
  - Add a note that A-008 was not used (or what it was).

**6. Major: the study labels in Fig. 2 are illegible at print size.**
- **Location:** figures/per_study_fig.tex:21–23.
- **Problem:**
  - Row labels and the "+33.2" offset label are `\tiny` (5 pt) in grey #52514E. Axis text is 7 pt.
  - At print size the ST numbers are hard to read. IEEE asks for 8–10 pt figure text.
  - Where both estimates are equal (7 studies), the diamond is hidden behind the circle.
- **Evidence:** I rendered page 7 at 110 dpi, in colour and in greyscale. Greyscale separation of the markers is fine.
- **Fix:**
  - Set the labels in black `\scriptsize` or larger, and widen the row spacing (the figure can take more height).
  - Add a small in-figure legend.
  - Add to the caption: "where the two estimates coincide, the markers overlap".

**7. Major: the citation search cannot be reproduced from the paper or the supplement.**
- **Location:** 03_methods.tex:70–74 and 89–90; Note S1.
- **Problem:**
  - The text says "the strategies as run are given in Supplementary Note S1". Note S1, however, contains no citation-search record: no seed paper identifiers, endpoint or multi-agent filter. That search supplied 658 records.
  - The seed benchmark papers (PubMedQA, HEAD-QA, CMExam, MedBullets/JAMA, MedExQA, CMB, MedXpertQA) are not cited.
- **Fix:** Add a "Citation search" entry to Note S1 with the seed DOIs, date, filter terms and counts per seed. Alternatively, cite the seven seed papers in Sec. III-C.

**8. Minor: the "generator–critic pairs" claim has no supporting citation.**
- **Location:** 02_background.tex:13.
- **Problem:** None of [9], [10] or [15] is a generator–critic pair. MDAgents uses complexity-based recruitment, S-DAG uses subject-expert DAGs, and Graph-of-Agents uses agent selection with message passing.
- **Fix:** Cite an included generator–critic or peer-review system, for example ST005 [36], or drop the phrase.

**9. Minor: Wunderlich et al. [12] is cited against its own finding.**
- **Location:** 01_introduction.tex:20.
- **Problem:** The sentence says a gain "may come from additional inference rather than from interaction". Ref. [12] reports that debate and mixture-of-agents beat self-consistency at equal compute (abstract, per the npj round-3 review; I did not check the full text).
- **Fix:** Keep [11] for this sentence. Cite [12] only where the text says that comparisons must hold compute equal.

**10. Minor: Katz et al. [4] supports the trajectory claim only partly.**
- **Location:** 01_introduction.tex:8–9.
- **Problem:** Katz et al. compare GPT-3.5 and GPT-4 with residents on Israeli specialty board examinations, not on licensing-type benchmarks such as MedQA (from my own knowledge; unverified against the full text).
- **Fix:** Add a MedQA/USMLE source (e.g., Med-PaLM, or Nori et al. 2023 on GPT-4), or narrow the sentence to "specialty board examinations".

**11. Minor: the reference list has formatting errors and inconsistencies.**
- **Location:** main.bbl.
- **Problems and fixes, by reference:**
  - **[13]:** prints "posted 12 August 2026, 2026, preprint". Fix: "Research Square preprint, Aug. 2026, doi:10.21203/rs.3.rs-10668337/v1".
  - **[17] and [44]:** print "spotlight;" and "accepted;". Drop them, and update [44] to the ICML 2026 PMLR volume.
  - **[18]:** the volume and pages are in `note`, so its format differs from [5]. Use `series`/`volume`/`pages`.
  - **[30]:** prints "arXiv, 2026, arXiv:2602.03695". Write "arXiv preprint arXiv:2602.03695, 2026".
  - **[37]:** the booktitle is garbled. Write "Proc. 22nd Int. Conf. Intelligent Computing (ICIC 2026), Poster Vol. 7, Toronto".
  - **[48]:** "Y. SU" should be "Y. Su".
  - **[34]:** give the full BioNLP 2026 workshop title.
  - **[32], [45], [47]:** add the LNCS volume numbers.
  - **[4]:** add article no. AIdbp2300192.
  - **Author lists:** [14], [21]–[24] and [26]–[28] truncate at three authors, while others list up to 13. Apply IEEE's rule: up to six authors, otherwise first author et al.
  - **Title case and journal names:** these are mixed. Use IEEE abbreviations consistently.
  - **ST115 [30]:** a primary study (peer-review required) is cited only as an arXiv preprint. Give the venue once it is confirmed, or state in the Table I note that only the preprint is cited.

**12. Minor: Table IV is cited before Table I.**
- **Location:** 03_methods.tex:228.
- **Problem:** The Methods cite "(Table IV)" before Table I is first cited, which breaks IEEE's in-order citation rule.
- **Fix:** Write "(Section IV-I)" instead.

**13. Minor: two Table S6 entries are wrong.**
- **Problem:**
  - Item 16b is labelled "Studies excluded from synthesis" and mapped to Table S2. PRISMA 16b asks for studies that appear to meet the criteria but were excluded, with reasons. Table S2 lists included studies only.
  - Item 13c lists Fig. 1 and Table IV, which are flow and certainty displays, not synthesis displays.
- **Fix:**
  - Relabel 16b correctly. Either add 5–10 near-miss full-text exclusions with reasons to Table S2, or state that none qualified.
  - Map 13c to "Tables I, III; Fig. 2; Table S5".

**14. Minor: several supplement items cannot be located from the main text, and some labels and titles differ between the two.**
- **Not referenced or not provided:**
  - Tables S5 and S6 are cited only in the end-matter list. Cite S5 in Sec. IV-B or the Fig. 2 caption, and S6 in Sec. III-A.
  - Sec. IV-C reports risk of bias for all 134 studies (80/52/2), but per-study ratings exist only for the 28 primary studies (Table S3).
  - The "study at low risk of bias" in the Limitations (05_discussion.tex:56) is not identified anywhere.
- **Wording and labels:**
  - Table S2 is titled "main-arm studies", a term the main text does not use.
  - The S2 status labels differ from the gate names in Sec. IV-A (e.g., "No matched comparison" vs "no comparison on the same backbone and items").
  - Some S2 titles are truncated mid-word, e.g., ST008, ST065, ST070 and ST096.
  - Table S5 uses codes that are never explained (`opt_nr`, `split_nr`, `pool6_7to8b_hetero`, `combo_125`).
  - Methods III-E says "role assignment" where Table S4 says "Role specialisation".
  - Table S1 says "investigator" where the main text says "review lead".

**15. Minor: Fig. 1 departs from PRISMA 2020 conventions in four places.**
- **Problem:**
  - The citation search, which PRISMA classes as "other methods", is merged into the database box.
  - The peer-reviewed/preprint split (63/69/4) is by report, but the box reads as if it were by study.
  - The supplementary "Included" box gives reports but no study count.
  - The 42 carried-over records leave the flow without a box.
- **Fix:**
  - Show the citation search as a separate identification count.
  - Write "(by report: peer-reviewed 63 …)".
  - Add the number of studies to the supplementary "Included" box.
  - Put the 42 records in the "already screened or duplicates" box.

## Checked and found correct
- **Fig. 1 arithmetic is correct in every box:**
  - Main search: 7996 + 658 = 8654; − 3631 = 5023; − 1708 = 3315; − 2544 = 771; − 113 = 658; 658 − 412 − 110 = 136. The exclusion reasons sum to 412.
  - Supplementary search: 5568 + 5972 = 11540; − 8700 = 2840; − 42 = 2798; − 1015 = 1783; − 1476 = 307; − 131 = 176; 176 − 155 − 6 = 15. The reasons sum to 155, and 8 + 7 = 15.
- **Table I:**
  - The n values sum to 195.
  - Benchmark study counts (23/7/7) and RoB counts (17 H / 11 SC) match the text.
  - Study-level medians are +4.88 and +1.93. The counts of 10 negative, 7 equal and 21 lower studies match.
  - The cost ranges match: calls 1.20–5.00 (4 studies), tokens 0.94–12.27 (2) and US$ 0.94–1.44 (4).
- **Fig. 2:** all coordinates match Table I (spot-checked ST059, ST130 and the MID line).
- **Table II** equals the Table S3 tallies. **Table S2** status counts (28/67/19/6/4/4/3/2/1) equal the Sec. IV-A gates.
- **Table IV:** the GRADE arithmetic is correct (IQR 7.81, width 3.30, −5 in total).
- **Prior meta-analysis [13]:** checked against the full text. It reports 30 comparisons from 8 studies and OR 2.22 (1.31–3.74), uses "MedQA" as its term for medical QA in general, has no GRADE rating, and names Sun et al. (ST008).
- **MedicalAgentsBench [20]:** "agents add value even" on reasoning models, and contamination in open-source models, are both supported (lines 185 and 238–240).
- **Other included-study claims:** MedAgents' expert voting [6] and MDAgents' recruitment [15] are supported, as is Smit et al.'s "do not reliably outperform" finding.
- **Methodological references:** the metadata of [1]–[3], [5], [6], [11], [14]–[16], [21]–[28] are correct. BibTeX reports 0 warnings.
- **Supplement items:** Note S1 and Tables S1–S6 all exist with the names used in the main text. The Table S6 section and paragraph pointers are right apart from finding 13.
- **Anonymity:**
  - The metadata of both PDFs are blank. Neither PDF contains an institution name or user path, and paths in the supplement are masked.
  - The acknowledgement and competing-interests sections are suppressed.
  - S7 (n = 8) narrows the author-overlap study to ST022 or ST090. Both give the same S7 median (+4.90) and the same study median (+5.00), so neither study is identified.
- **Greyscale:** Fig. 1 uses grey fill and dashes, and Fig. 2 uses filled versus open shapes. Both stay readable without colour.
