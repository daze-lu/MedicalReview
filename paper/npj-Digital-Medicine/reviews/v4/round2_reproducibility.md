# Round 2 (v4) — Transparency and reproducibility reviewer

**Verdict:** Not yet ready for the authors' review from this role. The working copy reproduces exactly. A clone of the repository cannot run, and the README and the availability statements do not say how to run it. Supplementary Table 5 and the AI disclosure each have gaps.

## What was reproduced (2026-12-18, working copy, nothing committed)

| Step | Result |
|---|---|
| `python3 emit_manuscript_numbers.py` | rc 0 |
| `python3 build_npj.py --no-pdf` (runs `emit_derived_numbers.py`: 99 macros; `emit_rq_numbers.py`: 93 macros; all asserts pass) | rc 0; title 14 words, abstract 150 words |
| `python3 build_supplementary.py` | rc 0 |
| `python3 emit_included_refs.py` (from the Crossref cache) | rc 0 |
| SHA-1 of `numbers*.tex`, `numbers*_manifest.json`, `supplementary.tex`, `tables/*`, `figures/*`, `refs_included*` before and after | **all byte-identical** |
| Upstream: `analysis/main_analysis.py --source reconciled`, `analysis/grade.py --source reconciled`, `analysis/exclusion_decomposition.py` | `analysis_provisional.json`, `grade_reconciled.json`, `exclusion_decomposition.csv` byte-identical. **Without `--source reconciled`, `main_analysis.py` defaults to `arms` and overwrites `analysis_provisional.json` with per-arm output (k=28, median 5.8). `\Main*` would then be wrong.** (I restored the file and confirmed it is identical.) |
| `latexmk -pdf main.tex` into a scratch directory | 0 undefined control sequences, references or citations |
| Static check: macros used in `parts/`, `figures/`, `tables/` and `supplementary.tex` | all 520 defined; every one has a manifest entry with a non-empty source |
| File-open trace of the four generators | 167 repository files read or written (list below in R-01) |

## Must fix

**R-01 (可复现性) · repository state: the generators and the manuscript source are not under version control.**
- `git status` / `git ls-files` show that the generators depend on untracked files:
  - `analysis/lib/` (`dataset.py`, `estimators.py`, `selection.py`). All four generators and `analysis/main_analysis.py` import it.
  - `emit_derived_numbers.py`, `emit_rq_numbers.py`, `build_npj.py`, and all of `parts/*.tex`.
  - `numbers_derived*`, `numbers_rq*`, `tables/si_rq_*.csv`, `main.bbl`.
- At HEAD, `.gitignore` excludes `lib/` and `parts/`. `HEAD:analysis/main_analysis.py` line 19 imports `lib.dataset`, which was never committed. So a clone of HEAD cannot compute any number or build the paper.
- The working-copy `.gitignore` (`!analysis/lib/`, `!paper/*/parts/`) fixes this only once it is committed.
- Fix: the authors commit the `.gitignore` change, `analysis/lib/`, the three new scripts, `parts/`, and the generated files. Then rerun this check from a fresh clone. The deposit DOI should point to that commit.

**R-02 (可复现性/必要性) · `README.md`: build order missing and contents out of date.**
- The README documents only `emit_manuscript_numbers.py → latexmk → build_supplementary.py → xelatex`. It does not mention any of these:
  - `build_npj.py`, `emit_derived_numbers.py` or `emit_rq_numbers.py` (these must run after `emit_manuscript_numbers.py`, because they read `numbers.tex` and `numbers_extra.tex`);
  - `emit_included_refs.py`, whose `refs_included_meta.json` `emit_manuscript_numbers.py` reads (lines 933–972);
  - the upstream steps that produce `analysis/outputs/*.json` and `*.csv`. `\Main*`, `\Sens*` and `\Subg*` are read from a cached `analysis/outputs/analysis_provisional.json` that the documented pipeline never regenerates. They need `--source reconciled` (see the table above).
- `build_supplementary.py` reads `main.bbl` (line 467), so it must run after the PDF build. `build_npj.py --no-pdf` silently uses a stale `.bbl`.
- The file table and "known issues" are from before v4:
  - Table 4 is listed as GRADE; "补充表 1（修订…）"; "仅主分析 28 项";
  - "H1–H4、δ_base 还没有算" (they are now computed); "图 1–5 均为占位框".
- Fix: replace the build section with this order:
  1. `python3 analysis/main_analysis.py --source reconciled`
  2. `python3 analysis/grade.py --source reconciled`
  3. `python3 analysis/exclusion_decomposition.py`
  4. `python3 paper/npj-Digital-Medicine/emit_included_refs.py` (cache; `--refresh` uses the network)
  5. `python3 emit_manuscript_numbers.py`
  6. `python3 build_npj.py` (runs `emit_derived_numbers.py` and `emit_rq_numbers.py`, then latexmk)
  7. `python3 build_supplementary.py`
  8. `latexmk -xelatex supplementary.tex`

  Update the file list to the v4 numbering (Tables 1–6, Supplementary Tables 1–8 as in `supplementary.tex`). Drop the stale to-do items.

**R-03 (必要性/可复现性) · `parts/06_declarations.tex` l.13–26: Data and Code availability name no files, and C-12 / M-20 from round 1 were not applied.**
- Data availability lists categories only. It omits the execution log, which Supplementary Note 1 and the Supplementary Table 5 legend cite (C-12, accepted in round 1).
- Code availability names no script and no run order (M-20). The draft banner (`main.tex` l.49) still names only two generators.
- Code availability says "Python 3.14 and its standard library only". The build also needs TeX Live (pdfLaTeX + BibTeX for the article; XeLaTeX for the supplement). `build_npj.py` l.21 hard-codes `/Volumes/samsung/texlive/2026/bin/universal-darwin` and replaces `PATH` with it, so the PDF step fails on any other machine.
- Proposed wording for Data availability: "... the amendment, decision, and execution logs ..., the study grouping and shared-baseline records, ... the generated supplementary data tables (`tables/si_*.csv`) ...".
- Proposed wording for Code availability: "... The deposit's README gives the run order (from the reconciled tables: `analysis/main_analysis.py --source reconciled`, `analysis/grade.py`, then `emit_manuscript_numbers.py` and `build_npj.py`, which runs `emit_derived_numbers.py` and `emit_rq_numbers.py`, and `build_supplementary.py`); each generated number has a manifest entry naming its source file. Scripts use Python 3.14 and its standard library; documents are typeset with TeX Live 2026 (pdfLaTeX, XeLaTeX)."
- In `build_npj.py`, prepend `TEX_BIN` to the inherited `PATH` instead of replacing it.

**R-04 (一致性/适用边界与透明性) · Supplementary Table 5, row "Research questions regrouped…" (`si_amendments_en.csv`, 2026-12-17) vs Methods l.91–102.**
- The SI row says "protocol RQ2 with hypotheses H1 and H4 forms RQ2" and does not mention H2.
- Methods (after M-06) says H4 was "a contrast of the third sub-question" and H2 "is reported under RQ1". That matches `design/plan.md` §4.3: C2.4 = H2 under RQ2; C3.3 = H4 in the RQ3 block.
- The Methods header says this SI row was left to the supplement writer, and it was not updated.
- Fix (SI row): "... the protocol's RQ2 (number of agents, with H1), the cost outcome, and H4 (a contrast of the protocol's RQ3) form RQ2; H2 (posed under protocol RQ2) is reported under RQ1; protocol RQ4 with H3 forms RQ3; protocol RQ3 forms RQ4 ..."

**R-05 (适用边界与透明性) · post hoc analyses not all labelled in Results or listed in Supplementary Table 5.**
- Methods l.371–375 calls the RQ3 hard-subset vs other-item-set comparison post hoc. Results l.324–330 does not label it, and Supplementary Table 5 has no row for it.
- Results l.268–272 does not label the like-for-like restriction of δ_base or the cell coarsening as post hoc / deviations. Methods and SI do.
- These Methods items are missing from SI Table 5:
  - the study-level self-consistency median and CI "added after internal review";
  - the exclusion of the rounds row "after internal fact-checking".
- Fix:
  - In Results, add "(post hoc)" to the hard-subset sentence, and "post hoc" to "Restricted to like-for-like baselines".
  - Append to the SI 2026-12-17 post hoc row: "the median gain on hard subsets compared descriptively with that on other item sets (between studies); the study-level median of the self-consistency comparisons; one rounds ablation that also removed an agent excluded after internal fact-checking."

**R-06 (适用边界与透明性) · AI-agent roles (Methods l.437–448).**
- The roles listed omit three things:
  - the G0/G1 feasibility-gate coding and its adjudication;
  - the GRADE rating;
  - the internal review of the draft.
- The last two matter because the draft says "after an internal review of the draft, with the results seen" (Methods l.329, l.364). Those reviews, which triggered post hoc changes (like-for-like cells, study-level SC CI, the rounds exclusion), were done by AI reviewer agents. The text does not say so.
- Fix: add "...rated certainty of evidence, coded the feasibility gate, and reviewed drafts of this article (reviews that led to the changes marked 'after internal review')".
- Make "the coordinating agent" (Discussion l.181) the same term as Methods' "AI execution agent".
- The models and versions placeholder (`\authortodo`) remains for the authors.

## Should fix

**R-07 (适用边界与透明性) · the G1 feasibility gate is not reported.**
- Protocol item 15 (门禁 G1) and `gate/G1_summary.md` set the analysis path. The manuscript never mentions it; `\GateP*` are emitted but unused.
- `gate/G1_summary.md` §1–2 records that the execution agent changed P4 from 4/25 = 0.16 to 6/25 = 0.24 (2026-10-02). That change decided whether protocol RQ4 (difficulty, now RQ3) became a data-availability question at the outset. It is still marked "暂定，待 ARB 确认".
- Fix: one sentence in Methods (protocol or synthesis), e.g. "A pre-specified feasibility gate on 25 reports kept the planned analyses; its difficulty criterion passed (\GatePFour) after the execution agent verified two reports' per-item data." Also add a Supplementary Table 5 row if the reclassification counts as a deviation.

**R-08 (可复现性) · typed process numbers that Methods l.432 says are script-computed.**
- Methods says "Every number computed from the review data is calculated by scripts …". But these are typed from documents:
  - Methods l.86–87 (294 rows, 68 studies, 13 studies);
  - l.204 (45.9%, 97%);
  - l.231 (34 of 100);
  - l.267 (64%, first 45);
  - l.186 (13 + 3 rules);
  - l.241 (seven studies);
  - SI Table 5 (12 calibration records).
- The Methods header names the source documents (F-11 was resolved this way), and all of them exist: `extraction/reconciliation_brief.md`, `extraction/extractor_brief.md`, `protocol/gap-audit_2026-09-25.md`, `screening/S3/adjudication_rules_v1.md`.
- Fix: either narrow the claim ("Every result of the synthesis is calculated …; process statistics are quoted from the dated project records listed in the deposit") or emit these values. The narrower wording is enough.

**R-09 (一致性) · `si_amendments_en.csv` cites the wrong SI table numbers.** The source says "Supplementary Table 7" for δ_base and "Supplementary Table 8" for ablations. `build_supplementary.py` rewrites these to 6 and 7, so the PDF is correct, but anyone reading the deposited CSV gets the wrong numbers. Fix the CSV.

## Consider

- **R-10:** For a deposit, `README.md` should be in English (journal readers); keep the Chinese internal notes elsewhere.
- **R-11:** `analysis/main_analysis.py` defaults to `--source arms`. A reader running it without arguments gets a file that silently changes the inputs of `\Main*`. Either `emit_manuscript_numbers.py` should check `analysis_provisional.json` for `arms.reconciled` (it already does via `need`), or the README should document the flag (R-02). A `need()` on `"reconciled" in arms` with a message naming the flag would make the failure obvious.

## Checked and in order

- **Protocol deviations:**
  - Supplementary Table 5 (as built) has 17 amendments (`\AmendmentsTotal` = 17; A-008 explained as not assigned) plus 31 deviation rows.
  - These protocol items are all present: the search sources not run, the dedup check, the spot check, calibration, the X-code list (16b), recalibration and author contact, strict match (S2), the equal-retrieval coding, RRB, Pareto/ICAR, interaction tests, cost grading, the GRADE thresholds, the headline summary, the S6 rule and corrections, and the reviewer-model change.
- **Regrouping after results:** disclosed in Methods l.94–102, Discussion l.186–187 and SI Table 5.
- **Sign tests:** the "five or fewer / four or fewer" sign-test statement is guarded (`emit_rq_numbers.py` l.571 asserts k ≤ 4).
- **SI numbering:** the main-text references to Supplementary Tables 1–8 match `supplementary.tex` (6 baselines, 7 ablations, 8 checklists).
- **Internal identifiers in the text:** none appear outside the submission. ST IDs are resolvable via Supplementary Table 1, A-IDs via Supplementary Table 5.
