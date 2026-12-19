# Writing brief v3 — npj Digital Medicine Article (2026-12-16)

Every section writer reads this file in full before writing. Project root:
`/Volumes/samsung/PycharmProjects/MedicalReview` (relative paths below are from there).

## 0. What this round does

The npj draft (`paper/npj-Digital-Medicine/parts/`, archived as `archive/draft_2026-12-16_20p/`) is
older than the IEEE TAI draft (`paper/ieee-tai/sections/`). The TAI draft went through three review
rounds (`paper/ieee-tai/reviews/round*_response.md` list every fix) and its numbers, wording and
claims are the most current. This round **ports the TAI content into the npj Article format and
adapts it to npj Digital Medicine's readership**. It is not a fresh write: keep every TAI fix
(read the three response files) unless a rule below overrides it. Use the old npj parts only for
npj-specific layout (title block, declarations, table widths).

## 1. Journal rules (read from nature.com on 2026-12-16)

Content-types page (https://www.nature.com/npjdigitalmed/content-types):
- Systematic reviews and meta-analyses are submitted as **Articles**. No strict word or page limit
  ("we strongly recommend that you write concisely").
- Title ≤15 words, **free of punctuation** (no colon, no question mark), idioms and puns.
- Abstract ≤150 words, **no subheadings**.
- Introduction: **no subheadings**. Results: subheadings. Discussion: **no subheadings, and no
  limitations or conclusions sections** (limitations and the closing message are ordinary
  Discussion paragraphs). Methods: subheadings, placed **last**; **all methods in the main text**
  (no Supplementary Methods).
- Data availability (mandatory); Code availability; Acknowledgements (funding goes here per the
  content-types page); Author contributions (initials); Competing interests (mandatory).
- References ≤60, not strictly enforced. Figure legends ≤350 words each, starting with a brief
  title; multi-panel figures labelled a), b).

Submission guidelines (…/for-authors-and-reviewers/submission-guidelines):
- Use of an LLM must be documented **in the Methods**.
- Methods must include a **Statistics and reproducibility** subsection: name of each test, n for
  each analysis, the comparisons of interest, alpha and sidedness, actual P values. Do not write
  "significant" without a P value (use "substantial", "considerable"). Describe data with n, a
  labelled centre (median) and a labelled spread (range or IQR); ranges suit small data sets.
- Plots must show the full data distribution (the per-study dot plot does).
- Data and Code availability are separate sections before the References.
- Initial submission is a compiled PDF; formatting rules are enforced only at first revision.

Editorial process: npj runs **single-anonymized** peer review. So **nothing is masked** in this
draft: the study co-authored by a review-team member can be named and its S7 values shown, and
the repository can be linked (placeholder until the authors archive it with a DOI).

Aims and scope (…/npjdigitalmed/aims): clinical application of validated AI, clinical informatics,
evaluation and governance; the journal "typically does not consider clinical research using
off-the-shelf … AI models … small-scale preliminary studies". Write for **clinicians, health-system
and informatics leaders, regulators and evaluators** as well as AI researchers:
- lead with why this matters for medicine (benchmark claims are used to justify adopting more
  expensive multi-agent systems in clinical tools; medical examination accuracy is the most common
  evidence offered; the reader needs to know how much of the reported gain survives a fair
  comparison and what it costs);
- the contribution is evidence about **how medical AI systems are evaluated** and a reporting
  standard, not a new model;
- avoid ML jargon or explain it at first use in plain words (e.g. self-consistency = sampling the
  same model several times and taking the majority answer); no "RQ1/H1" labels in the
  Introduction or Discussion prose (Methods may name the protocol's hypotheses where needed);
- clinical implications must stay within the evidence: exam MCQ accuracy is not clinical
  performance; say so where it matters, without overstatement.

## 2. Numbers (hard rules)

1. **No hand-typed result.** Use macros only, from `numbers.tex`, `numbers_extra.tex`
   (emit_manuscript_numbers.py) and `numbers_derived.tex` (emit_derived_numbers.py; prefix `\Dv`,
   the same values the TAI draft used — TAI's `\Tai…` macros were renamed `\Dv…`). Manifests give
   the source of every macro. The TAI sections already use the macro names you need.
2. Main estimate = `\Main*` (reconciled primary analysis). `\ArmA*`/`\ArmB*` are the two AI
   extraction agents before reconciliation — never the main result.
3. Cost ratio R is never pooled across units (calls, tokens, US$).
4. Sentences that compare macro values ("below", "at most", "excludes zero") are guarded by
   asserts in `emit_derived_numbers.py`; keep each such sentence exactly as TAI words it, or tell
   the merger which new comparison needs an assert.
5. Fixed protocol constants (e.g. MID 2.0 pp via `\MID`, the 0.8–1.25 window) may be typed only if
   TAI types them.

## 3. Mapping from TAI to npj

| npj part file | Source (TAI) | Notes |
|---|---|---|
| `parts/01_title_abstract.tex` | `sections/00_abstract.tex` | Title ≤15 words, no punctuation; abstract ≤150 words (macro = 1 word); no Impact Statement or index terms; keep `\paperTitle`, `\paperShortTitle`, `\paperKeywords`, `\paperAbstract` macros |
| `parts/02_introduction.tex` | `01_introduction.tex` + `02_background.tex` | One `\section{Introduction}`, **no subsections**; ~700–900 words; carry the background the reader needs (what MAS are, the eight mechanisms in one sentence, why comparator and compute matter, prior reviews) but cut what only an ML reviewer needs |
| `parts/03_results.tex` | `04_results.tex` | `\section{Results}` with `\subsection`s; Tables 1–5 and Figs 1–2 in TAI order (Table I→1 studies, II→2 risk of bias, III→3 sensitivity, IV→4 reporting standard, V→5 GRADE); refer to Methods by subsection title, not "Sec. III-E" |
| `parts/04_discussion.tex` | `05_discussion.tex` + `06_conclusion.tex` | `\section{Discussion}`, **no subsections**; limitations as paragraphs; last paragraph is the conclusion (no heading); refers to the reporting standard (Table 4, in Results) |
| `parts/05_methods.tex` | `03_methods.tex` | `\section{Methods}` with `\subsection`s; add **Statistics and reproducibility**; the AI-agent pipeline section doubles as the LLM-use disclosure required by the journal |
| `parts/06_declarations.tex` | `07_endmatter.tex` + old npj part | Data availability, Code availability, Acknowledgements (funding), Author contributions, Competing interests (`\bmhead{...}` headings of sn-jnl) |

Cross-references: use `\label`/`\ref` with the existing label names where possible
(`tab:studies`, `tab:rob`, `tab:sens`, `tab:grade`, `tab:standard`, `fig:flow`, `fig:perstudy`; check
the TAI files). Write "Table~\ref{…}" and "Fig.~\ref{…}"; Supplementary items as
"Supplementary Table 3", "Supplementary Note 1" (npj numbering, no "S").

Supplementary Information (single PDF, built by `build_supplementary.py`), npj numbering:
Supplementary Note 1 (search strategies and citation search); Supplementary Table 1 (amendments and
deviations); Table 2 (included main-search studies and their status); Table 3 (risk of bias by
domain); Table 4 (descriptive subgroups); Table 5 (every primary comparison row); Table 6 (PRISMA
2020 and PRISMA-S checklists). Cite them in the text by these numbers. (TAI renumbered them S3/S5;
map back: TAI S3 → npj Table 5, TAI S5 → npj Table 3, TAI S4 → npj Table 4.)

Anonymity: drop every `\ifanonymous` branch and keep the non-anonymous text. "Review lead" →
"the investigator" is fine but prefer naming the role once ("the review lead, a human author") as
TAI does. The co-authored study is ST022 (record R01364; amendment A-007); you may name it.
Author-only items use `\authortodo{...}` (defined in main.tex; prints red in the draft).

Spelling: American (as TAI). Serial comma: use it.

## 4. Length targets (words, excluding tables, legends and references)

Abstract ≤150; Introduction 700–900; Results 2,300–2,700; Discussion 1,200–1,600; Methods
2,800–3,400. Main PDF (sn-nature single column) target ≤24 pages including tables, figures and
references. Do not compress necessary information to hit a number; remove repetition instead
(the 深度评审 standard: each section and paragraph has one job, they echo each other, transitions
are natural, detail is proportionate).

## 5. Quality criteria (writers self-check; reviewers score)

逻辑性, 完整性, 必要性 (everything in the paper must be locatable in the submitted materials; nothing
that is not submitted may be mentioned), 可读性, 可复现性, 简洁性, 一致性, 连贯性, 相关性, 客观性,
准确性, 研究有效性, 证据充分性, 贡献清晰性, 适用边界与透明性, 引用可靠性, 图表有效性.

## 6. Mechanics

- Each part is a LaTeX fragment (no preamble). Write it in place under `parts/` (overwrite the old
  file). Do not edit other writers' files, `main.tex`, the generators or anything outside
  `paper/npj-Digital-Medicine/parts/`.
- Citations: only keys that exist in `refs.bib` or `refs_included.bib` (check with grep). No new
  references unless you verify them and add them to `refs.bib` with a comment saying how (and tell
  the merger).
- Do not compile (another writer may be mid-edit). Save often. When done, report: word count of
  your part (macros count as one word), labels you define, labels you reference from other parts,
  any number you needed that has no macro, and any deviation from TAI wording that changes a claim.
