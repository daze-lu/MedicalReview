# Response to round 1 (editor, factcheck, methods_stats, citations_figures_si) — 2026-12-16

## Data changes made in response (both await the review lead's confirmation)
- **D-043 (new)**: ST080 (MDTeamGPT) `pub_status` preprint → peer_reviewed in
  `extraction/v2/reconciled/ST080.csv` (script `extraction/v2/pubstatus_fix_D043.py`, idempotent). Its
  reconciled values were already taken from the Findings of ACL 2026 report; only the status field was
  wrong, so the analysis had gated it out as preprint-only. Analysis, RoB distribution, GRADE and emitters
  re-run. Primary analysis now k 29, n 201, median +4.80 (+3.10 to +6.30); S6 +1.30 (−1.00 to +2.67), 11
  negative studies; preprint median −1.60 (3 reconciled preprint-only studies), gap 6.40; GRADE still very low.
- Emitter regex for the published-vs-preprint rationale accepted only positive medians; fixed to accept a
  sign (`paper/npj-Digital-Medicine/emit_manuscript_numbers.py`).
- The 110 "awaiting decision" main-search reports were in fact dual-screened after extraction (E-042): 98
  excluded, 9 included by both reviewers, 3 disagreements. New macros `\TaiLate*` from
  `S3_merged.csv` minus `S3_final.csv`; Fig. 1 and text changed.

## New generated quantities (build_tai.py)
Reported-only call ratios; comparisons at 0.8 ≤ R ≤ 1.25 (and with a self-consistency baseline); tie sets
made of ensemble members (15 of 20, 4 studies); proposed vs re-run competitor systems (post hoc, study
bootstrap); S6 before D-042 (from commit a26bcb8); comparison-level shifts (`\TaiShift*`, the
pre-specified robustness quantity per plan §9.4). Build-time assertions guard claims that compare macros.

## Disposition of findings (E = editor, F = factcheck, M = methods_stats, C = citations_figures_si)
| Finding | Action |
|---|---|
| E1/M1/C4 stale "awaiting decision", interim status not in front matter | Fixed: Fig. 1, IV-A, abstract last sentence, V-C "interim report", Conclusion |
| E2/M2 "no comparison held the call budget equal" | Fixed: S2 attributed to coding; near-budget counts reported; abstract/Conclusion/Table V reworded |
| E3/M7 overclaims (every comparison, energy, derived 5.00, "as much as") | Fixed: removed; reported-only ratios in Discussion; Impact Statement rewritten |
| E4/F3/M10 preprint eligibility contradiction; X10/X11 | Fixed: criteria (1)–(6) define inclusion; peer-review restriction described as amendment, preprint-only reported as included but not admitted; X10 removed from exclusion list |
| E5/C1 ST080 / chen2503 | Fixed by D-043; intro cites st080 |
| E5 ST115 arXiv only | Kept (venue unverified), Table I note says the preprint is cited |
| E6 anonymity (S7, timestamps) | S7 cannot single out the study (ST022/ST090 give identical results); build sets TZ=UTC |
| E7 RQ3 echo | RQs moved to the Introduction; Results IV-G cost (RQ3), IV-H moderators, IV-I reporting (RQ3) with Table V moved there; Discussion echoes RQ1–RQ3 |
| E8 Background thin | Added surveys (guo2024survey, tran2025survey), test-time compute (snell2024testtime, brown2024monkeys), eight mechanisms named, six MMLU subsets named, relevance beyond medicine |
| E-minor contributions/RQ repetition; II-C title; comparator names; GRADE scale; du2024 scope; S5/S6 citations; "no hand-typed"; check_tai.py | Fixed (II-D removed; "Prior Comparative Evidence"; "strongest reported single agent" throughout; scale explained; du "introduced for general reasoning"; S5/S6 cited; claim narrowed; word check now in build_tai.py) |
| F1 ST038 "low risk", "all baselines" | Fixed: rating and scope corrected, study not called low risk |
| F2/C2 st129 described as outside medicine/matched budget | Fixed in Background and Discussion |
| F-minor SB6 includes mixed-band ensembles; eight vs 12 mechanisms; A-R1 rule; 64% on first 45; forward citation tracking; date limits; cost-metric order; S9 scope | Fixed in Methods/Table I note |
| F-minor ST022 scale band (gpt-oss-20b active params) | Not changed: needs the review lead's check of the coding rule; listed for the author |
| C3 MedAgentBoard "same backbone" | Fixed ("best single LLM") |
| C5/M8 Table S1 omissions | Fixed: seven deviation rows added; A-001–A-006 pre-freeze and A-008 explained |
| C6 Fig. 2 labels too small | Fixed (7 pt) |
| C7 citation search not reproducible | Fixed: Note S1 has seeds, endpoint, filter and terms |
| C-minor generator–critic cite; Wunderlich placement; Katz scope; reference formatting; Table IV cited early; S6 items 16b/13c; S2 truncated titles; S5 codes; "investigator"; Fig. 1 conventions | Fixed (st005; Wunderlich only for matched compute; Katz claim narrowed; BIB_FIXES in build_tai.py; Methods cites Sec. IV-J; 16b/13c relabelled; full titles from pool.jsonl; S5 codes explained; "review lead"; citation search shown separately, report-level counts labelled, 42 carried-over records in box). LNCS volume numbers and IEEE author truncation not changed (unverified / style default) |
| M3 heterogeneous-ensemble baseline undefined; tie range | Fixed: Methods defines member candidates; IV-D qualifies the 7.35 pp range |
| M4 proposed vs competitor pooled | Fixed: Methods states both enter; post hoc contrast reported |
| M5 S6 correction size | Fixed: pre-correction S6 reported |
| M6 S8 robustness "yes" | Fixed: shown in parentheses with footnote; GRADE robust to dropping publication bias stated |
| M9 reproducibility materials | Fixed: Data and Code Availability lists instructions, rules, schema, RoB instrument; Python 3.14, standard library |
| M-minor robustness quantity | Fixed: comparison-level median (pre-specified) used; study-level stated as giving identical verdicts |
| M-minor Embase platform; Cochrane no date limit; abstract RoB/registration | Fixed except registration in abstract (word limit; in Methods) |
| M-minor GRADE double counting at "moderate" start | Not changed: start level is pre-specified in plan §9.6 |
