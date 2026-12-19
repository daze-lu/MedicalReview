# Round 1 review: citations, figures/tables, Supplementary Information (npj v3, 2026-12-16)

Role: citation, figure and supplementary-material reviewer. Material: `main.pdf` (28 pp, build of
2026-12-16 13:30), `main.bbl`, `refs.bib`, `refs_included.bib`, `parts/*.tex`, `figures/*.tex`,
`tables/tab_primary_studies.tex`, `supplementary.pdf` (34 pp) / `supplementary.tex`. Pages were rendered
with `pdftoppm -r 80` (Fig. 1 and Table 1 also at 130 dpi, rotated; Fig. 2 cropped at 200 dpi). External
checks (2026-12-16): arXiv abstract pages 2402.18272, 2407.01502, 2408.03314, 2402.01680, 2503.07459 (v3
abstract and v2 HTML, Sec. 5.1); ACL Anthology 2026.acl-srw.1; PMLR v306 jin26c; web search for the
venues of Snell, Wang (ACL 2024), Guo (IJCAI 2024), Kapoor (TMLR 2025), Brown, Graph-of-Agents (ICLR
2026), Skill-MoE (ICML 2026). The Research Square page of zhu2026landscape served only its title
(confirmed); its numbers were not re-checked here (earlier rounds checked them against the full text).

Note for the merger: `WRITING_BRIEF_v3.md` §3 gives an older SI mapping (Table 1 = amendments, …). The
built SI and every citation in the parts use a different and **correct** numbering (order of first
citation: Results cite Tables 1→2→3→4→5 in order, Methods then cite Table 6 and Note 1). No change needed;
just do not "fix" the parts back to the brief.

## Summary of what checks out

- **Flow diagram arithmetic (Fig. 1): every count adds up.** Main search: 7,996 + 658 = 8,654; −3,631 =
  5,023; −1,708 = 3,315; −2,544 = 771; −113 = 658 = 548 + 110; 548 = 412 excluded (250+153+5+3+1) +
  136 included reports; 110 = 98 + 9 + 3; 136 reports = 63 + 69 + 4. Database sum 1,131 + 1,113 + 1,019 +
  3,182 + 501 + 558 + 492 = 7,996. Supplementary route: 5,568 + 5,972 (1,574 + 2,722 + 1,676) = 11,540;
  −8,700 = 2,840; −42 = 2,798; −1,015 = 1,783; −1,476 = 307; −131 = 176 = 155 (76+40+31+1+1+6) + 15 + 6;
  15 = 8 + 7. Study status (Results ¶2, SI Table 1): 29 + 3 + 102 = 134; 66+19+6+2+4+1+4 = 102. The SI
  Table 1 status tallies are the same (29, 3, 66, 19, 6, 2, 4, 1, 4).
- **Table 1 ↔ Fig. 2 ↔ text:** 29 rows; n sums to 201; values agree with `figures/per_study_data.csv`;
  S6 equal to ΔAcc in 7 studies (ST115, ST104, ST048, ST121, ST074, ST079, ST090) and lower in 22; S6
  negative in 11, ΔAcc negative in 4; RoB high 18 / some concerns 11; R reported for 10 studies (calls
  4 incl. derived ST005, tokens 2 [0.94–12.27], US$ 4 [0.94–1.44]) — all as stated in Results.
- **Table 2 ↔ SI Table 4:** every column sums to 29; D1/D5/D6 high counts (8/10/3), D3 high (19) and D6
  low (8) recomputed from SI Table 4 match; every study with a critical-domain high is overall high and
  no other is — the stated rule holds row by row.
- **Table 3:** S7 n = 201 − 8 (ST022) = 193; S5 k = n = 29; shifts match text ("at most 0.20 pp").
  **Table 5:** downgrades 1+1+1+0+2 = 5; 52/298 = 17.4 %, 81/431 = 18.8 %; CI width 3.20 = 6.30 − 3.10.
- All six Supplementary items cited in the text exist; every SI item is cited; numbering follows order of
  first citation. Fig. 1 and Fig. 2 legends start with a title, are under 350 words (≈95 and ≈200), and
  define markers, lines and dashed boxes. Fig. 2 is colour-blind safe (one hue, two shades, two marker
  shapes); Fig. 1 is greyscale.
- **References:** 56 entries (29 included studies + 27 others) ≤ 60; no duplicate bibitems; all cited
  keys resolve; uncited `chen2503`, `su2509`, `mehrabi2606` do not print. Background claims verified
  against sources: Wang 2024 ("a single-agent LLM with strong prompts can achieve almost the same
  performance as the best existing discussion approach"), Snell (compute-matched, 14× larger model, on
  problems of non-trivial success rate), Brown (voting plateaus), Huang (debate vs self-consistency at
  equal responses), Choi (vote over initial answers), MedAgentBoard (not consistently better than single
  LLMs), MedicalAgentsBench (best = o3-mini + MDAgents: agent frameworks add to reasoning models; Sec. 5.1
  reports high memorization scores for DeepSeek-R1, QwQ-32B, Llama-3.3-70B — supports the contamination
  sentence), Smit (MAD not reliably better than Medprompt/self-consistency).

## Findings

### Citations and bibliography

**C1 — must-fix — Intro `parts/02_introduction.tex:57-60` (PDF p. 3) and Discussion
`parts/04_discussion.tex:62-67` (PDF p. 14): Wunderlich et al. [22] is characterized against its own
conclusion.** Intro: "on MMLU-Pro, debate and mixture-of-agents … exceeded self-consistency only by small
margins at equal compute". Discussion groups [22] under "debate added little or nothing beyond voting
[20–22] … Our findings are consistent with these results". The paper (ACL 2026 SRW, abstract, read
2026-12-16): "With an equal computing budget, debate and mixture-of-agents outperform self-consistency by
1.3% and 2.7% points" and "While self-consistency saturates earlier, multi-agent gains persist,
particularly on more complicated tasks"; its title is *Multi-Agent Reasoning Improves Compute
Efficiency*. 2.7 pp exceeds this review's own MID (2.0 pp), so "only by small margins" is not neutral, and
[22] does not support "little or nothing". Fix (Intro): "…and on MMLU-Pro and BBH, at equal compute,
debate and mixture-of-agents exceeded self-consistency by 1.3 and 2.7 percentage points, with the
advantage persisting on harder tasks \citep{wunderlich2605}." Fix (Discussion): "Outside medicine, where
comparisons controlled the number of responses or calls, debate added little beyond voting
\citep{huang2024selfcorrect,choi2025debatevote}, whereas one compute-matched study found gains of 1--3
points for debate and mixture-of-agents over self-consistency \citep{wunderlich2605}; a strongly prompted
single agent nearly matched multi-agent discussion \citep{wang2024rethinking}. The medical evidence cannot
adjudicate between these results, because it lacks the budget-matched controls they used." (Same length.)

**C2 — should-fix — ST115 (Jin et al.) is peer-reviewed: the "awaiting confirmation" caveat can be
removed.** Table 1 footnote a, Results `03_results.tex:83-84` ("The peer-reviewed venue of 1 study
awaits confirmation"), `refs_included.bib` `st115` (@misc, arXiv:2602.03695). PMLR lists it: Jin, H.,
Kuang, P., Yu, Y., Yuan, X. & Wang, H. *Agent Primitives: Reusable Latent Building Blocks for Multi-Agent
Systems*. Proc. 43rd ICML, PMLR **306**, 53883–53901 (2026) (proceedings.mlr.press/v306/jin26c). Fix: update
the entry (via `emit_included_refs.py` / `refs_included_meta.json`, which drives `\StudPubUnverified`),
drop footnote a and the Results sentence. Since the primary analysis admits peer-reviewed studies only,
this removes a stated weakness at no cost.

**C3 — should-fix — stale or superseded bibliographic data (`refs.bib`, `refs_included.bib`).**
- `st079` prints "To appear; arXiv:2503.05641" (PDF ref [43]); ICML 2026 has taken place: PMLR **306**,
  18006–18025 (2026) (proceedings.mlr.press/v306/chen26fy).
- `wang2024rethinking` cited as arXiv; published: Proc. 62nd ACL (Vol. 1: Long Papers), 6106–6131 (2024),
  doi:10.18653/v1/2024.acl-long.331.
- `guo2024survey` cited as arXiv; published: Proc. IJCAI-24 (Survey Track), 8048–8057 (2024),
  doi:10.24963/ijcai.2024/890.
- `snell2024testtime` cited as arXiv; published at ICLR 2025 (oral) under the title "Scaling LLM test-time
  compute optimally can be more effective than scaling parameters for reasoning".
- `kapoor2024agents` cited as arXiv; published in *Transactions on Machine Learning Research* (2025).
- `brown2024monkeys`, `tran2025survey`: no peer-reviewed version found; arXiv citation is correct.
The `refs.bib` comments say these were "checked against arXiv abstract pages", which show no venue —
the check needs a venue search (DBLP/Anthology/PMLR), not only the arXiv page.

**C4 — should-fix — Nature reference style visible in the PDF (pp. 24–28).**
(a) Truncation inconsistent: entries with `and others` print three authors + "et al." (refs 28, 49–56:
"Page, M. J., McKenzie, J. E., Bossuyt, P. M. *et al.*"), while sn-nature prints "First, A. *et al.*" for
>5 authors elsewhere. Fix: give the full author lists in `refs.bib` so the style truncates uniformly.
(b) "ArXiv:" with a capital A in five notes (refs 8, 9, 21, 22, 33) — the bst sentence-cases `note`;
write `note={{arXiv}:2509.23725}` or move the id to `eprint`.
(c) Mixed title case: brace-protected titles stay in Title Case (e.g. refs 1, 4, 7, 8, 11, most
included-study entries, PRISMA-S, PRESS) while others are sentence case. Nature uses sentence case; remove the
outer braces and protect only acronyms.
(d) No DOI is printed for any entry (the bst defines `\doi` but no bibitem uses it). At minimum the
Research Square preprint (ref 27; doi:10.21203/rs.3.rs-10668337/v1) and the conference papers without
volume/pages (ICLR/NeurIPS 2025 refs 9, 21) need a DOI or URL to be findable.
(e) LNCS chapters without volume numbers (refs for ST099, ST097, ST090: "Lecture Notes in Computer
Science, 81–92") — add LNCS volume and DOI.
(f) Journal names unabbreviated ("Applied Sciences", "Journal of the American Medical Informatics
Association", "Journal of Clinical Epidemiology", "Systematic Reviews"); Nature style abbreviates (Appl.
Sci.; J. Am. Med. Inform. Assoc.; J. Clin. Epidemiol.; Syst. Rev.). Optional at first submission (format
enforced at revision), but cheap to fix now.

**C5 — optional — Intro `02_introduction.tex:20` cites three included studies (`st080`, `ma2509`,
`st002`) as sources for the definition of a multi-agent system.** Primary studies are not definitional
sources; `ma2509` (MedLA) is itself included study ST050 (SI Table 1, "No comparison meets all criteria")
but is cited from `refs.bib` under a non-st key and printed with "ArXiv:2509.23725" although it is an AAAI
2026 paper. Fix: cite only `guo2024survey,tran2025survey` there; this drops one reference (ma2509) and
avoids citing an included study outside its role. If kept, use one key per study.

**C6 — optional — Table 1 "Report of record" vs SI Table 1 "First report".** ST080 is "Chen et al. (2026)
[7]" (ACL Findings 2026, title "MDTeamGPT: Mitigating Context Collapse…") in Table 1 but "MDTeamGPT: A
Self-Evolving LLM-based Multi-Agent Framework for Multi-Disciplinary Team Medical Consultation", 2025, in
SI Table 1; ST129 is 2024 (ICML) vs 2023; ST050 2026 (AAAI) vs 2025. The SI legend says "first report …
year … as recorded", which explains it only to a careful reader. Fix: SI Table 1 legend — "Year, year of
first public release; for studies in the primary analysis, the report of record is the reference cited
in Table 1 of the main text." (See also S6.)

### Figures

**F1 — must-fix — Methods `05_methods.tex:281-282` (PDF p. 19): "Fig.~\ref{fig:perstudy} shows every
comparison by study" is false.** Fig. 2 shows one point per study (the median of its comparisons) per
comparator — 29 circles and 29 diamonds, not the 201 comparisons; its own legend says "Each point is the
median of a study's comparisons". This also bears on the journal rule quoted in the writing brief ("plots
must show the full data distribution"): the headline statistic is a median over comparisons, whose
distribution no figure shows. Fix (no new figure): Methods — "Fig.~\ref{fig:perstudy} shows the median
of every study against both comparators, and Supplementary Table~2 lists every comparison." Better
(adds ink, not pages): in `per_study_tikz` draw each comparison against the matched baseline as a small
grey tick on the study's row (201 ticks, behind the markers) and add one legend sentence ("Small grey
ticks, individual comparisons against the matched baseline"). Then the Methods sentence becomes true.

**F2 — should-fix — Fig. 1, supplementary branch: the 42 carried-over records are placed in the wrong
box.** `figures/prisma_flow.tex:34` puts "a further 42 kept the decision of the record they duplicate" in
the *removed* box (f1), yet the 42 are inside the "New records (n = 2840)" count: 2,840 − 42 = 2,798 titles
screened. A reader following the arrows sees 11,540 − 8,700 = 2,840 "new" and then 2,798 screened with no
explanation in the box where the drop occurs. Fix: remove the clause from f1 and write s2 as "New records
($n=\BacklogRecords$), of which \BacklogCarriedOver\ duplicated a main-search record and kept its
decision; titles screened ($n=\BacklogScreened$; …)". If any of the 42 carried an *include* decision,
say where they are counted.

**F3 — should-fix — Fig. 1 layout at print size (PDF p. 5, rotated).** (a) The stage label
"Identification" runs into the left edge of the first box (bold 7 pt label wider than the 2 cm gutter at
`\xm=2.0`); "Screening" floats between rows. Fix: draw the PRISMA-style rotated stage bars (a narrow
filled rectangle per stage, text rotated 90°) or set `\xm` to 2.3 and shrink labels to `\scriptsize`
(7 pt in sn-jnl is `\footnotesize`; check). (b) Bad hyphenation inside boxes: "Ope-nAlex" (box s1) and
"rea-son" (f3), "extrac-tion". Fix: `\mbox{OpenAlex}`, `\hyphenation{}` or widen `excl` to 3.1 cm.
(c) Grey fill of exclusion boxes is not defined in the legend (dashed boxes are). Add "grey boxes, records
or reports removed or excluded".

**F4 — optional — Fig. 1 naming: "Cochrane Library: n = 56" (`prisma_flow.tex:31`) vs "Cochrane CENTRAL
search" (`05_methods.tex:98`) and SI Note 1 heading "Cochrane CENTRAL".** Use "Cochrane CENTRAL"
everywhere.

**F5 — optional — Fig. 2 small items (PDF p. 10).** Median ticks above the panel are labelled "1.50" and
"5.00" without signs while all tables print "+1.50/+5.00"; the dashed MID line and the zero line are
unlabelled in the plot (legend only). Fix: "+1.50", "+5.00", and a 6 pt "MID" label at the top of the
dashed line. Legend says rows are "labeled by its identifier … and first author" — they also carry the
year; add "and year".

### Tables

**T1 — should-fix — Table 5 "Publication bias" threshold wording (`03_results.tex:354`, PDF p. 13).**
"Benchmark named but not used in ≥10% of reports" contradicts the measure defined in Results ¶1 of the
section and Methods (`05_methods.tex:262-264`: "named an eligible benchmark but reported no
examination-style multiple-choice result on it, an upper bound because it also counts reports that used
the benchmark for another purpose"). Fix: "Benchmark named but no examination-MCQ result reported in
≥10\% of reports ($-$1)".

**T2 — should-fix — Table 4 "Calls, tokens, and cost per question … 12 of 29, any cost" vs Table 1 (R
reported for 10 studies) and Results ("R could be computed … from 10 of the 29 studies").** Both are
right (12 reported some cost; 10 for both arms), but the table gives no hint. Fix: "12 of 29 report any
cost; 10 for both arms" (same cell, five words).

**T3 — optional — Table 4 row "Configurations chosen on a validation split" has "Not assessed".** A
standard item whose current practice the review did not measure weakens the "motivated by gaps found"
framing (Results ¶ "pairs each gap with the item"). Either footnote it ("added from general guidance
\citep{kapoor2024agents}; not extracted") or drop the row. Likewise "paired test over items" in the
repeated-runs row has no practice value.

**T4 — optional — Table 5 Inconsistency "IQR 7.76 pp"** while Results print the IQR as +1.90 to +9.67
(difference 7.77). Unrounded arithmetic; readers will recompute. Either print the IQR limits to the same
precision as the width or add "(computed before rounding)" to the footnote.

**T5 — optional — Table 1 is dense but earns its place;** it duplicates Fig. 2's two medians per study.
Keep both (the table carries benchmark, scale, agents, n, RoB, R; the figure the visual contrast), but the
"Report of record" column could drop the author-year and keep "[29]" to gain width so that no row wraps
(ST099, ST001, ST048, ST041, ST065, ST097 wrap now). Also define "Report of record" in the footnote
("peer-reviewed version cited").

### Cross-references (display items and sections)

**X1 — should-fix — Discussion uses numbered section references ("Section 4.5", "Section 2.4", "Section
2.7", "Section 2.5", "Section 4.2", "Section 4.10"; `04_discussion.tex:25,30,49,61,96,107`) while Results
use "(Methods, Eligibility criteria)" via `\nameref`.** Nature journals do not number sections, so these
will break at production. Fix: "(Methods, \nameref{sec:methods-extraction})", "(Results,
\nameref{sec:results-primary})", etc., as in Results.

### Supplementary Information

**S1 — must-fix — Methods `05_methods.tex:28-31` says the SWiM guideline was followed "(checklists in
Supplementary Table~6)", but Supplementary Table 6 contains only PRISMA 2020 and PRISMA-S.** Fix either
(a) add the 9-item SWiM checklist to SI Table 6 (≈10 rows; all locations already exist in Methods:
Synthesis / Statistics and reproducibility), and rename it "PRISMA 2020, PRISMA-S and SWiM checklists"
(also in `main.tex` SI paragraph and SI heading); or (b) reword Methods to "(PRISMA 2020 and PRISMA-S
checklists in Supplementary Table~6)". (a) is preferable because the synthesis is explicitly
SWiM-descriptive.

**S2 — must-fix — internal tooling text in SI Note 1 that should not be published.** `supplementary.tex:91`
(SI p. 5): "# Platform: ACM Digital Library (/action/doSearch, expand=all, in the user's Chrome via Claude in
Chrome)". This is agent-log wording ("the user's Chrome"), not a method description. It also reveals a
method fact the Methods do not disclose: an AI agent executed (at least) the ACM search through a browser;
the LLM-use disclosure (`05_methods.tex:304-317`) lists PRESS, sentinels, adjudication, reconciliation,
coding and drafting, but not search execution. Fix: replace the header line by "# Platform: ACM Digital
Library web interface (/action/doSearch, expand=all), run by an AI agent operating a web browser", and add
"ran the database searches through their web interfaces where no API was available" to the list of
agent tasks in Methods (one clause). Keep the strategy lines verbatim.

**S3 — should-fix — references to files and logs that are not part of the submission (必要性).** SI Note 1
intro ("execution log E-029"), every strategy header ("plan §5.1", "PRESS R3"), paths
`search/supplement/unlv_2026-10-17/strategies/*_candidate_v3.txt` with headers "Status: candidate, NOT
executed" and "# scopus — UNLV supplement 2026-10-17" (`supplementary.tex:128-173`); SI Table 1 legend
(`screening/S3/study_groups.csv`, `analysis/outputs/exclusion_decomposition.csv`); SI Table 2 legend
(`tables/si_primary_comparisons.csv, written by emit_manuscript_numbers.py`; "members are given in the
study's reconciled table"); SI Table 4 legend (`protocol/rob_final_batch01--03.csv`); SI Table 5 legend
and rows (`protocol/amendments.csv`, decisions D-016, D-041, D-042, D-043, exclusion code X11). None of
these is in the submitted materials, and the repository is still a placeholder. Fix: one sentence at the
top of the SI — "File names refer to the deposited repository (Data availability)" — and replace log IDs
with what they mean: "D-042/D-043" → "the S6 corrections and the publication-status correction
described below"; "X11" → "a new exclusion code for preprint-only studies" (the main text defines only
X1–X9). For the four "candidate, NOT executed" headers, add a bracketed line under each: "[Executed
unchanged on 6 December 2026; header written before execution]" (the Note intro already says this; put
it where the reader sees the contradiction). "UNLV" in a path and header names the institution, which is
harmless under single-anonymized review but meaningless to readers; the authors may keep or drop it.

**S4 — should-fix — 77 of the 134 studies in SI Table 1 have no identifier (no DOI, no arXiv id),
including 59 of the 66 preprint-only studies and 11 of the 29 primary studies (e.g. ST002, ST063, ST080).**
The included-but-not-admitted studies are not in the reference list, so the title is the only handle;
several titles are generic ("Recursive Multi-Agent Systems", ST136). PRISMA 16b/17 and reproducibility
need a findable identifier. Fix: add the arXiv id (or DOI) to every row (the generator already has
`refs_included_meta.json` for the primary studies and the arXiv ids in the screening records); for
primary studies add the reference number "[n]" so the reader can cross to the main reference list.

**S5 — should-fix — terminology mismatch: "the investigator" (SI Table 5 rows A-001, A-003, A-007,
deviations) vs "the review lead, a human author" (main text throughout).** Use "review lead".

**S6 — should-fix — SI Table 5 mixes two amendment ID series (A-001…A-012 and AM-07…AM-12) without
explanation; A-007 and AM-07 are different amendments.** Methods count "17 amendments" (correct: 7 + 2 +
6 + 2). Fix: legend sentence "A-series, protocol amendments; AM-series, amendments to the extraction and
risk-of-bias instruments logged separately" (or whatever the true distinction is), and sort by date —
the A-011/A-012 rows currently follow AM-12 correctly, but deviations dated 2026-10-02 follow those dated
2026-12-16; sort the deviation rows by date or by stage consistently.

**S7 — optional — SI Table 6 PRISMA 16b "Excluded studies that might appear to meet the criteria: Not
compiled separately".** PRISMA asks to *cite* such studies. The 102 included-but-not-admitted studies
with reasons (SI Table 1) partly serve; if the authors keep "not compiled", say so in Methods too (it is
a reporting gap, not a location).

**S8 — optional — SI Table 3 formatting:** CI brackets carry a stray space before "]" ("[+2.07, +9.19 ]");
main Table 3 prints intervals as "a, b" without brackets — use one style. SI Table 4 is ordered as Table 1
(descending gain), not by study ID; say so in the legend. SI Table 1 legend "cited in the main text
(Table 1)" → "(main-text Table 1)". SI Table 2's raw codes (`us_en_opt_nr`, `zero-shot-direct`) are
explained only partly; acceptable for a data listing, but add the remaining codes (`hard_subset`,
`difficulty_subset`, `unspecified_subsample`) to the key.

**S9 — consistency checks that pass (no action):** SI Table 3 values match Results (debate +3.90 [2.20,
5.00]; heterogeneous +6.28 [3.40, 10.16]; A4 k = 2; SB1 k = 2; difficulty 1 + 1 studies, 30 + 5 = 35
comparisons = 35 rows in Results); SI Table 5 states the pre-correction S6 median (+2.00, 26 studies) as
Results do; SI Table 5 "Full-text calibration set of 12 records" = `\CalibSThreeN`; "Three of the 16
adjudication rules" = Methods 13 + 3; amendments total 17 = `\AmendmentsTotal`; SI Table 6 paragraph
pointers match the 6-paragraph Introduction and 9-paragraph Discussion.

## Scores (1–5, with one line of evidence)

1. 逻辑性 logic — 4: display items follow the argument (selection → characteristics → RoB → primary → S6 → sensitivity → cost → reporting → GRADE).
2. 完整性 completeness — 3: SWiM checklist promised but absent (S1); 77 SI studies lack identifiers (S4); LLM use in searching undisclosed (S2).
3. 必要性 necessity — 3: SI cites many unsubmitted files and log IDs (S3); Table 4 row "Not assessed" (T3).
4. 可读性 readability — 4: tables and legends readable at print size; Fig. 1 stage labels and hyphenation need work (F3).
5. 可复现性 reproducibility — 4: every count traceable and arithmetic exact; identifiers missing in SI Table 1 (S4).
6. 简洁性 concision — 4: Table 1/Fig. 2 overlap is justified; SI Note 1 headers carry internal noise.
7. 一致性 consistency — 3: Fig. 2 vs Methods "every comparison" (F1); "investigator" vs "review lead" (S5); Cochrane naming (F4); section-reference styles (X1).
8. 连贯性 coherence — 4: display items cited in order, legends self-contained.
9. 相关性 relevance — 5: every display item serves the comparator/compute question.
10. 客观性 objectivity — 3: Wunderlich et al. characterized against its own conclusion (C1).
11. 准确性 accuracy — 4: all recomputed numbers agree; one false descriptive sentence (F1) and one mis-worded threshold (T1).
12. 研究有效性 validity — 4: display items expose the key threats (S6, tie sets, interim status).
13. 证据充分性 evidence sufficiency — 4: claims about cited work supported except C1.
14. 贡献清晰性 contribution clarity — 4: Table 4 states the standard clearly; its unassessed rows weaken the "derived from gaps" claim.
15. 适用边界与透明性 scope/transparency — 4: interim status and dashed boxes explicit; agent-run searching not disclosed (S2).
16. 引用可靠性 citation reliability — 3: 56 refs, no duplicates, claims mostly faithful; one misrepresented source (C1), several stale/superseded entries (C2, C3), style issues (C4).
17. 图表有效性 figure/table effectiveness — 4: flow arithmetic exact, Fig. 2 clear and colour-blind safe; Fig. 2 shows study medians only (F1), Fig. 1 carry-over box (F2).

## Five most important findings

1. **C1 (must-fix):** Wunderlich et al. [22] reports debate +1.3 and mixture-of-agents +2.7 pp over
   self-consistency at equal compute (above this review's MID) and concludes multi-agent reasoning improves
   compute efficiency; the Intro calls this "only by small margins" and the Discussion files it under
   "little or nothing beyond voting … consistent with our findings". Replacement wording given.
2. **F1 (must-fix):** Methods says Fig. 2 "shows every comparison by study"; it shows study medians only.
   Reword, or add comparison-level ticks so the figure shows the full distribution.
3. **S1 (must-fix):** Methods promises a SWiM checklist in Supplementary Table 6; the table has only PRISMA
   2020 and PRISMA-S.
4. **S2/S3 (must-fix/should-fix):** SI Note 1 publishes agent-log text ("in the user's Chrome via Claude in
   Chrome") and the SI refers throughout to unsubmitted files and log IDs (E-029, D-042, X11, plan §5.1,
   `*.csv` paths); AI execution of searches is not in the Methods' LLM-use disclosure.
5. **C2/C3 (should-fix):** ST115 is published (ICML 2026, PMLR 306:53883–53901), so the "venue awaiting
   confirmation" caveat in Table 1 and Results can go; ST079's "To appear" is stale (PMLR 306:18006–18025);
   four background references (Wang ACL 2024, Guo IJCAI 2024, Snell ICLR 2025, Kapoor TMLR 2025) are cited
   as arXiv although published.
