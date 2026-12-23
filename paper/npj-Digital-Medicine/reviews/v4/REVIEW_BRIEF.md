# Review brief v4 (2026-12-17): the RQ1–RQ4 restructuring

You review the npj Digital Medicine draft after it was restructured around four research questions.
Read `paper/npj-Digital-Medicine/WRITING_BRIEF_v4.md` first: it states the questions, the analyses
behind each, the fixed structure and labels, and the quality criteria. Then read the compiled draft
(`main.pdf`, and `main.tex` with `parts/*.tex` for the source) and, where your role needs it, the
supplement (`supplementary.pdf`), the generators (`emit_manuscript_numbers.py`, `emit_derived_numbers.py`,
`emit_rq_numbers.py`), their manifests, and the data under `extraction/v2/reconciled`.

You do not edit the manuscript. Write one report to `paper/npj-Digital-Medicine/reviews/v4/roundN_<role>.md`
(N and role are given in your task). Report format:

- One line verdict: is the draft ready for the authors' own review from your role's point of view?
- Findings, most important first. Each finding: ID (`<role-initial>-NN`), criterion (one of the 17 below
  or "depth"), location (file and line, or section and paragraph), what is wrong, why it matters, the
  concrete fix (proposed wording where it is a wording issue). Separate "must fix" from "should fix" and
  "consider". Do not pad: no praise lists, no findings you are not confident about without saying so.
- For factual findings, show the evidence (macro value, code line, data row, quoted source text).

Criteria (the authors' list): 逻辑性 logic; 完整性 completeness; 必要性 necessity (everything in the paper
must be needed and locatable in the submission; nothing outside the submission list may appear); 可读性
readability; 可复现性 reproducibility (every result reproducible from the repository code); 简洁性
conciseness (no redundancy, repetition, over-explanation or defensive hedging); 一致性 consistency (same
thing described the same way in background, gap, methods, results and conclusions; terms and notation);
连贯性 coherence; 相关性 relevance to the four questions; 客观性 objectivity (no overstated results,
contribution or application); 准确性 accuracy (text matches data and code); 研究有效性 validity (does the
design answer the questions; leakage, confounding, selection, mismatched metrics); 证据充分性 sufficiency
of evidence (each conclusion supported; fair comparators; uncertainty shown); 贡献清晰性 clarity of
contribution (prior work vs routine practice vs what is new); 适用边界与透明性 boundaries and
transparency (assumptions, conditions, failures, limitations, exclusions, method changes); 引用可靠性
citation reliability; 图表有效性 effectiveness of figures and tables (serve the argument; titles, axes,
units, legends, error bars, n; nothing misleading).
Depth review: the paper as a whole — sections well ordered, each paragraph and sentence with one job,
concise and clear, parts echoing each other, detail proportional to importance, natural transitions,
logical flow; the depth order RQ1 → RQ4 visible.
