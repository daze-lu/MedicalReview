# Round 2 — transparency_prisma (Cochrane-trained methodologist, second referee)

## 1. Overall verdict

Most round-1 "Fixed" items are fixed.
- **Interim status** is now stated in the Abstract, Sec. IV-A, Fig. 1, Sec. V-C and the Conclusion.
- **Post hoc decisions are disclosed proportionately.** A-012, the GRADE thresholds, the tie-set rule, D-042, D-043 and the proposed-vs-competitor contrast each appear once in Methods (or Results), in Table S1, and together in one Limitations sentence. None is buried and none is over-dramatised.
- **Fig. 1 adds up** in every box. Table S6 points to the right places, and both PDFs have clean metadata.

One problem is critical. After D-043, the S7 confidence interval now identifies the study with author overlap, so the round-1 anonymity defence ("ST022 and ST090 give identical results") is no longer true.

Two new wording problems came in with the round-1 fixes:
- the Abstract's "only 7 studies … similar inference cost";
- the Impact Statement's "up to 12.27 times as many tokens".

The remaining items are minor labelling, consistency and PRISMA-S gaps.

## 2. Findings

**1. Critical. S7 now identifies the study with author overlap (E6 is no longer fixed).**
- **Location:** Table III, row S7 (04_results.tex:160); supplement Table S1, row A-007.
- **Problem:** Table I still has two studies with n = 8, ST022 and ST090. Dropping either gives the same median (+4.90) and study median (+5.00), but the CIs differ.
- **Evidence:** I recomputed with `lib.estimators.summarise` on the current reconciled data:
  - dropping ST022 gives 3.00 to 6.70;
  - dropping ST090 gives 3.30 to 6.50;
  - Table III prints `\SensSevenCIlo`/`\SensSevenCIhi` = +3.00, +6.70, which is ST022.
  - Table S1 A-007 also says the excluded studies are those "authored by the review lead or the investigator's group". Combined with ST022's public author list, this points to the review lead by name.
- **Fix:**
  - In the review version, report S7 as "k − 1; shift +0.10; robust", with no n or CI. Use `--` for those cells and add a footnote: "withheld for anonymous review".
  - Reword A-007 to "studies co-authored by a member of the review team".
  - Add a build assertion that fails if S7's n or CI matches only one candidate study.

**2. Major. The Abstract's near-budget sentence is post hoc, mixes units and is miscalibrated.**
- **Location:** 00_abstract.tex:17–18 ("only \TaiNearBudgetStudies studies compared arms at a similar inference cost"); Results 04_results.tex:185–188.
- **Problem:**
  - (a) The 0.8 ≤ R ≤ 1.25 window is not in the protocol, the plan or the schema (grep found no match). Neither Methods nor Results says it was set after the data were seen.
  - (b) It pools call, token and US$ ratios, which Sec. IV-G says "cannot be combined".
  - (c) "Only 7" refers to 7 of the 10 studies with any cost ratio. That is most of them, not few.
  - (d) The number that bears on H4 is 2 studies with a self-consistency baseline.
  - (e) The studies did not "compare arms at a similar cost" by design. Their rows happen to fall in the window.
- **Fix:**
  - Abstract: "…in three incompatible units, and only \TaiNearBudgetSCStudies studies compared a multi-agent system with self-consistency at a similar cost."
  - Results: add "(a window chosen post hoc; ratios in any unit)".

**3. Major. The Impact Statement cites the maximum of two token ratios.**
- **Location:** 00_abstract.tex:30–31 ("up to \TaiROtherStudyMax times as many tokens where this was reported").
- **Problem:** Only 2 studies reported token ratios: ST115 at 0.94 and ST121 at 12.27. Quoting the larger one as "up to", under "Teams also use more computation", is selective. One of the two teams used *fewer* tokens, as did one US$ study (0.94). E3 had removed "as much as" for this reason, and the same emphasis has come back.
- **Fix:** "Teams also made 1.2 to 1.6 times as many model calls in the studies that reported this, and most studies did not report cost." Use `\TaiRCallsRepStudyMin`/`Max`.

**4. Minor. Reports are called studies.**
- **Location:** Abstract line 22 ("9 further eligible studies"); 05_discussion.tex:66–67 ("9 studies included after extraction").
- **Problem:** `\TaiLateIncluded` counts reports in `S3_merged.csv` minus `S3_final.csv`, and they have not been grouped into studies. Their record IDs (R00347, R01380, …) do not appear in `study_groups.csv`. Fig. 1 and Sec. IV-A correctly say "included".
- **Fix:** Use "9 further included reports" in both places. Also give the number of preprint-only studies with a candidate peer-reviewed version (`\PreprintPubCandidatesMain` = 17) instead of "some" (05_discussion.tex:68). Each of these would enter the primary analysis, so the reader needs the count to judge how far the interim result could change.

**5. Minor. The pre-correction S6 value comes from a different study set, and this is not said.**
- **Location:** 04_results.tex:122–124; Table S1, D-042 row.
- **Problem:** `\TaiSSixPre*` is read from commit a26bcb8, which predates D-043. At that point the primary analysis had 28 studies with median +4.70, ST080 was gated out, and S6 had 26 studies. The sentence reads as if only the comparator values had changed.
- **Fix:** Add "(before D-043, on 28 primary studies)". In Table S1, add the before and after values to the D-042 row, as M5 asked; Table S1 currently gives neither.

**6. Minor. Certainty language is not attached to the graded estimate.**
- **Location:** 05_discussion.tex:16–17; 06_conclusion.tex:6–8.
- **Problem:**
  - V-A applies "At very low certainty" to the comparison against the strongest single agent. Table IV grades only the matched-baseline estimate. This is M7's fifth item, which was marked fixed but has not been changed.
  - The Conclusion's lead sentence carries no certainty qualifier.
- **Fix:**
  - V-A: "The primary estimate was graded very low certainty, and against the strongest single agent the evidence neither establishes nor excludes an advantage."
  - Conclusion: add "(very low certainty)" after "basic single-model setup".

**7. Minor. The proposed-vs-competitor contrast is stated more firmly than the data allow, and the supplement cannot reproduce it.**
- **Location:** 04_results.tex:103–106; 05_discussion.tex:22–24; Table S5.
- **Problem:**
  - "Proposed systems gained more" is a post hoc, between-arm contrast whose intervals overlap: 4.30–8.72 versus 0.90–5.15.
  - The Discussion repeats it without "post hoc".
  - Table S5 has no arm-class column, so a reader cannot recompute the 88/113 split. This fails the necessity criterion.
- **Fix:**
  - Results and Discussion: "had a higher median (post hoc; intervals overlap)".
  - Add a "Proposed/re-run" column to Table S5.

**8. Minor. The supplement labels have not caught up with the main text.**
- **Table S2 status** "Preprint only (X11 under A-012)" contradicts Methods (03_methods.tex:59–60) and Fig. 1, which count these studies as included and not admitted. Change it to "Preprint only (not admitted)".
- **Table S2 title** still says "main-arm studies" (C14). "Arm" also means extraction arm (Table S1, "extraction-arm estimates") and multi-agent arm (main text). Use "main-search studies".
- **Table S4 legend** defines SB6 as "closed-source or undisclosed". The F4 fix ("or a system built from models of different bands") reached only Table I.
- **Table S1 order** is still not chronological: the tie-set row dated 2026-10-02 follows rows dated 2026-12-16.

**9. Minor. PRISMA-S is claimed but not checked, and Fig. 1 departs from the template.**
- **Location:** 03_methods.tex:20; Table S6; Fig. 1.
- **Problem:**
  - Methods cites PRISMA-S, but Table S6 maps only PRISMA 2020.
  - Three PRISMA-S items are not reported anywhere: item 3 (study registries; say none was searched), item 11 (whether strategies reused prior work) and item 16 (the de-duplication software or script).
  - Fig. 1 puts the citation search in the database box (C15 is only partly fixed). PRISMA 2020's template gives "other methods" its own column.
  - The dashed "screened after extraction" box hangs off the exclusion column, so it can be read as a set of exclusions.
- **Fix:**
  - Add a 16-row PRISMA-S table to S6, or add these rows to it, and one clause to III-C.
  - Optionally, draw the citation search as a separate identification box that joins the flow at de-duplication.

**10. Minor (pre-submission). Two decisions are unconfirmed, and the repository is not yet anonymised.**
- **Unconfirmed decisions:** `decision-log.md` marks D-042 and D-043 "待研究者（ARB）确认" (awaiting the review lead's confirmation). The corrected CSVs and both fix scripts are uncommitted (git status). Every headline number depends on them, so confirm and commit before submission.
- **Repository anonymity:** the "anonymised copy" for reviewers must scrub:
  - `search/search-log.csv`, which names the institution's proxy and uses `unlv_*` paths;
  - `execution-log.md`, which names the overlap study;
  - the COI file read by `lib.selection.coi_studies`, which names the overlap study directly.
  The PDFs already mask these.

## 3. Checked and found correct

- **Fixed items verified:**
  - E1/M1/C4: interim status (except the wording in item 4 above).
  - E4/F3/M10: eligibility (1)–(6) versus the A-012 amendment.
  - E5: ST080 is now primary, cited as st080, and Table S2 is updated.
  - E7: RQ3 split into IV-G and IV-I.
  - F1: ST038 sentence; F2/C2/C3: st129 and MedAgentBoard wording.
  - F7: A-R1 present; F8: "first 45 studies"; F9: date limits and forward tracking.
  - F11: S9 scope; M3: tie sets (15 of 20, 4 studies); M6: S8/S9 parenthesised with footnote c.
  - M8/C5: deviations in Table S1, including D-043, A-008 unassigned and A-001–A-006 pre-freeze.
  - M9: availability list; M11: GRADE without publication bias is still very low; C7: Note S1 citation search; C13: S6 items 16b and 13c.
- **Fig. 1 arithmetic:**
  - Main search: 7996 + 658 = 8654; − 3631 = 5023; − 1708 = 3315; − 2544 = 771; − 113 = 658 = 548 + 110; 548 − 412 = 136. Reasons sum to 412. Late reports: 98 + 9 + 3 = 110.
  - Supplementary search: 5568 + 5972 = 11540; − 8700 = 2840; − 42 = 2798; − 1015 = 1783; − 1476 = 307; − 131 = 176; − 155 − 6 = 15 = 8 + 7. Reasons sum to 155.
  - Studies and reports are labelled in both Included boxes.
- **Table S2 statuses** sum to 134: 29 primary, 66 preprint, 19 tier, 6, 4, 4, 3, 2, 1, matching Sec. IV-A.
- **Shifts:** the Table III shifts are comparison-level and the "at most 0.20" claim holds (S9 −0.20; S1, S3, S4, S7 +0.10).
- **Table S6:** every section, paragraph and table pointer matches the current structure (IV-A to IV-J, III-A to III-H).
- **Note S1:** the Embase query does carry `[2022-2027]/py`. The stale "candidate" headers are explained in the Note S1 preamble.
- **PDF metadata:** both PDFs have empty Title and Author. Raw dates are UTC (`D:20261216105600Z`; pdfinfo shows them in local time). There are no paths, institution, URLs or acknowledgement in either PDF, and the supplement masks `[institution]`. main.pdf is 11 pages.
- **Necessity:** Note S1 and Tables S1–S6 are all cited in the main text under the same names, and every supplementary item is referenced.
