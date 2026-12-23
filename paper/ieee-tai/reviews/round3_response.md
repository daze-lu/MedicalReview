# Response to round 3 (editor, referee, reader) — 2026-12-16

Build: main.pdf 12 pages, no undefined references or overfull boxes; abstract 249 words, Impact
Statement 149; supplementary.pdf 36 pages. 99 `\Tai*` macros; new build assertions guard every
comparative sentence the referee listed.

## New computations
- `\TaiPreprintCandStudies` 11 (title-matched peer-reviewed candidates of preprint-only studies; arXiv
  DOIs and studies already in the primary analysis excluded) and `\TaiPreprintCandEligible` 4 (meeting
  every other admission criterion in the reconciled or either extraction table).
- `\TaiSESingleMedian` 1.9 pp and `\TaiWinnerLo`/`Hi` 1.1–2.3 pp (expected excess of the best of 2–5
  independent results).
- `\TaiNoHeteroShiftAbs` 0.36, `\TaiTieMinShiftAbs` 0.80; `\TaiReasoningRows`/`Studies` 82/7.
- Assertions: proposed > competitor; tie-minimum and no-hetero below the primary median and shifts below
  the MID; S6 upper limit below the primary median; no sensitivity analysis other than S6 moves the
  median by the MID; preprint below published; interval excludes zero; mechanism extremes.

## Disposition (E = editor, R = referee, P = first reader)
| Finding | Action |
|---|---|
| R1 S7 narrowed to 4 candidates via the Methods D1/D5/D6 clause | Fixed: clause omitted in the review version (`\ifanonymous`); Table III S7 row shows the verdict only |
| E1/R2 17 candidates overstated/understated | Fixed: studies, not records (11), and the 4 that would enter; abstract names the pending verification |
| E2/R3 winner's-curse quantity | Fixed: SE of one accuracy and the order-statistic range, same-item correlation noted |
| E3/R minor "judged against stronger baselines"; "conceal" pairing | Fixed: "costlier, and possibly stronger"; mechanism stated once (IV-G); "conceal" sentence removed |
| R4 "same studies re-ran" | Fixed ("re-run competing systems") |
| E4 IV-D overloaded | Regrouped (proposed/competitor; several-model systems; tie sets) |
| E5 pre-correction S6 sentence | Moved to end of IV-E, shortened, points to Table S1 |
| E6 reporting bias in IV-I | Moved to IV-J "Reporting Bias and Certainty of Evidence (RQ1)"; checklist item 21 updated |
| E7 mechanisms absent | IV-B counts, IV-H descriptive range (macros, asserted extremes) |
| E8/E9 calibration | "Certainty in the primary estimate"; Conclusion "compatible with no advantage"; Impact Statement "on the strength of benchmark accuracy" + general-readership sentence. "29 peer-reviewed studies" kept (Table I note a; author item) |
| E10/P21 imprecision rationale | Fixed (excludes zero, width, number of studies); assertion changed accordingly |
| E11 checklist 22/23d swapped | Fixed |
| E12 wording/references | Fixed (rows; "not admitted to the primary analysis"; Intro origin of the standard; MedQA sentence; PROSPERO braced). ICML "to appear" left for the authors |
| R minor hetero: shifts below MID, 4 of 9 studies | Fixed in V-A |
| R minor Table III "at both levels"; Shift definition; Table S1 D-042+D-043 | Fixed |
| R minor underclaim (S6 upper limit) | Added to IV-E |
| R minor "unclear" hetero rows kept; S5 half-removed rule at comparison level | Not changed (coding as extracted; rule as in code) |
| R/P compact table of post hoc contrasts | Not added (numbers fit in one paragraph after regrouping) |
| P1 "matched baseline" misread as compute-matched | RQ1 now says "matched on model and items, not on compute" (name kept: used in protocol and all tables) |
| P6 rationale for peer-review restriction | Added (refereed versions of record); amendment sentence reordered |
| P5 amendments before freeze | Reworded |
| P10 step 4 rationale | Added (order fixed in the protocol; favors the multi-agent system) |
| P12 condition identifier | Reworded |
| P14 revision history in Methods | Kept: each is a disclosed deviation that bears on a result (S4, D-042); Table S1 lists them too |
| P3 "code" mechanisms; early stopping | Reworded |
| P Table I ratios < 1; Table II critical domains; Table IV denominators | Fixed |
| P thin AI pipeline (III-I) | Expanded to one paragraph (dual isolated agents, conversion, rule-based adjudication, agreement as weak points) |
| P reasoning models | Added (IV-B) |
| P Table IV "minimum report" column; Fig. 2 legend; "Not admitted" box in Fig. 1 | Not added: page layout; Fig. 1 points to Table S2, Fig. 2 caption explains markers |
| P Table V stale 17.4% | Kept: grading used that value, the note gives the current one |
