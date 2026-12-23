# IEEE Transactions on Artificial Intelligence (TAI) — manuscript draft

Review article version of the systematic review, anonymised for TAI's double-anonymous review. Same data,
analysis and number macros as the npj Digital Medicine draft (`../npj-Digital-Medicine/`); text, structure
and figures are written for TAI.

## Format
- TAI requirements (cis.ieee.org TAI author page, read 2026-12-16): standard IEEE two-column format;
  review papers 15 pages free (up to 21 at US$200 per extra page), printed pages **including references**;
  title ≤15 words; abstract ≤250 words; Impact Statement 100–150 words after the abstract; 3–6 index terms;
  double-anonymous review; AI-generated text disclosed in the acknowledgement; ORCID for all authors.
- Class: `IEEEtran` (journal mode) from TeX Live. The official TAI LaTeX package (template-selector.ieee.org:
  Transactions → IEEE Transactions on Artificial Intelligence → Original Research → LaTeX) was not
  downloaded; if it is supplied, only the preamble of `main.tex` and the `IEEEImpStatement` environment
  need to change.
- Switches in `main.tex`: `\anonymoustrue` (review version; `\anonymousfalse` prints authors,
  acknowledgement and competing interests) and `\drafttrue` (prints red `[...]` placeholders for items only
  the authors can supply).

## Build
```bash
python3 build_tai.py                 # copies shared macros and bibliographies, checks S7 anonymity, writes
                                     # Table I rows, Fig. 2 data; checks word limits and claim assertions; latexmk -pdf
python3 build_supplementary_tai.py   # writes supplementary.tex (anonymised, leak-checked)
TZ=UTC latexmk -xelatex supplementary.tex   # XeLaTeX: the CNKI strategy contains Chinese
```
`build_tai.py` stops if the abstract exceeds 250 words or the Impact Statement falls outside 100–150
words, or if the S7 median would identify a single study. The derived macros (`\Dv*`) and the checks of
sentences that compare numbers (e.g., "at most", "below the MID") are in
`../npj-Digital-Medicine/emit_derived_numbers.py`, shared with the npj draft; it reads the pre-D-042 S6
value from commit `2029bd9` (`git show`; `a26bcb8` before the 2026-12-16 history rewrite). Bibliography
corrections are made in the npj sources (`refs.bib`, `emit_included_refs.py`).
Prerequisite: the npj pipeline is current (`analysis/main_analysis.py --source reconciled`,
`../npj-Digital-Medicine/emit_manuscript_numbers.py`, `emit_derived_numbers.py`, `emit_included_refs.py`), because `build_tai.py`
copies `numbers.tex`, `numbers_extra.tex`, `numbers_derived.tex`, `refs*.bib`, `per_study_data.csv` and
`tab_primary_studies.tex` from there into `shared/`.

## Files
| Path | Content |
|---|---|
| `main.tex` | preamble, switches, Impact Statement environment |
| `sections/00_abstract.tex` | abstract, Impact Statement, index terms |
| `sections/01`–`06` | I Introduction, II Background, III Methods, IV Results, V Discussion, VI Conclusion and Future Work |
| `sections/07_endmatter.tex` | data and code availability, supplementary list; acknowledgement and competing interests (final version only) |
| `figures/prisma_flow.tex` | Fig. 1 (PRISMA 2020 flow, full width) |
| `figures/per_study_fig.tex`, `per_study_tikz.tex` | Fig. 2 (per-study medians, matched baseline vs S6); geometry generated |
| `tables/tab_studies.tex` | Table I rows (generated) |
| `shared/` | copied from the npj folder by `build_tai.py`; do not edit |
| `reviews/` | review brief and role-based review reports, `roundN_<role>.md` |

## Number rule
No result is typed by hand. `\Main*` = reconciled primary analysis; `\SensOne*`…`\SensNine*` = S1–S9;
`\ArmA*`/`\ArmB*` = the two unreconciled extraction agents (used only to report their disagreement);
`\Flow*` main-search flow; `\Backlog*`/`\Supp*` supplementary search; `\Tai*` TAI-only summaries.
Hand-written facts (dates, thresholds, rule counts) are quoted from project records named in each section
file's header comment.

## Before submission (authors only)
- OSF registration number and date (Sec. III-A); models and versions of all AI agents (Sec. III-I);
  anonymised repository link and final DOI (Data and Code Availability).
- Confirm decisions D-042 (S6 comparator rule and corrections) and D-043 (ST080 publication status to
  peer-reviewed; primary analysis k 28 → 29), both 2026-12-16, in `protocol/decision-log.md`.
- This is an interim report: 9 main-search reports included after extraction, 3 pending disagreements and
  15 supplementary-search reports are not yet extracted; `screening/S3/S3_final.csv` does not yet contain
  batches 17–20 (the late-screened counts are computed from `S3_merged.csv` minus `S3_final.csv`).
- Peer-reviewed candidates of preprint-only studies (`screening/S3/preprint_published_check.csv`, 18
  OpenAlex matches, unverified): ST052 and ST119 (EMNLP 2026) are 2 of the 3 studies behind the
  published-vs-preprint gap that drives the second publication-bias downgrade; ST115 (the study marked
  $^{a}$ in Table I) has an ICML candidate. Verify each against the published version before submission.
- Table S2 shows ST080 under its arXiv title (first report of the group); the analysis uses the ACL 2026 values.
- Scale band of ST022 (gpt-oss-20b: total vs active parameters) — check against the coding rule.
- Peer-reviewed venue of the one study marked $^{a}$ in Table I.
- Final version: author list, ORCID, funding, AI-use statement in the acknowledgement, competing interests
  (name the author of the study with author overlap); enter competing interests in the submission portal.
