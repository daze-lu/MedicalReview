"""Group the existing RQ4 ablations by mechanism, without changing the manuscript."""
from __future__ import annotations

import csv
import statistics as st
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'analysis/outputs/mechanism_clusters'
LABELS = {
    'm_debate': 'Debate / discussion',
    'm_role': 'Role division',
    'm_rag': 'External knowledge retrieval (RAG)',
    'm_hetero': 'Heterogeneous model teams',
    'm_verify': 'Verification / critique',
    'm_hier': 'Hierarchical coordination',
    'm_context': 'Context sharing',
    'ctl_adaptive': 'Adaptive routing',
    'm_agg': 'Answer aggregation',
    'm_recruit': 'Expert recruitment',
    'recruitment_scoring': 'Recruitment scoring',
    'm_topology': 'Communication topology',
    'm_selfrefine': 'Self-refinement',
    'm_memory': 'Memory',
    'm_confidence': 'Confidence use',
    'm_early_stop': 'Early stopping',
    'm_parallel': 'Parallel generation',
}


def main():
    source = ROOT / 'paper/npj-Digital-Medicine/tables/si_rq_ablations.csv'
    with source.open(encoding='utf-8-sig', newline='') as f:
        rows = [r for r in csv.DictReader(f) if r['rq'] == 'RQ4']
    pairs = defaultdict(list)
    for r in rows:
        pairs[r['factor'], r['study']].append(float(r['delta_pp']))
    assert len(rows) == 75 and len(pairs) == 20
    result = []
    for factor, label in LABELS.items():
        by_study = {s: st.median(v) for (f, s), v in pairs.items() if f == factor}
        values = list(by_study.values())
        rr = [r for r in rows if r['factor'] == factor]
        result.append(dict(mechanism=label, factor=factor, studies=len(values),
            ablation_rows=len(rr), median_study_effect_pp=st.median(values) if values else None,
            min_study_effect_pp=min(values) if values else None,
            max_study_effect_pp=max(values) if values else None,
            study_effects_pp='; '.join(f'{s}: {v:+.2f}' for s, v in sorted(by_study.items())),
            reported_cost_rows=0,
            derived_call_ratio_rows=sum(bool(r['R']) for r in rr),
            status='Quantitative ablation evidence in current RQ4 table' if values else 'No eligible quantitative ablation in current RQ4 table'))
    assert sum(r['ablation_rows'] for r in result) == 75
    assert sum(r['studies'] for r in result) == 20
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / 'mechanism_ablation_clusters.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(result[0]))
        writer.writeheader()
        writer.writerows(result)
    lines = ['# RQ4 grouped by mechanism', '',
        'Each row groups a mechanism type. First take the median of ablation differences within each study and mechanism, then summarize those study effects. Positive values favor the reported system over its ablated version. The mechanism median is descriptive, not a meta-analytic effect or a ranking.', '',
        '| Mechanism | Studies | Ablation rows | Median of study effects (pp) | Study effects (pp; review IDs) |',
        '|---|---:|---:|---:|---|']
    for r in result:
        effect = 'NA' if r['median_study_effect_pp'] is None else f"{Decimal(str(round(r['median_study_effect_pp'], 10))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):+}"
        lines.append(f"| {r['mechanism']} | {r['studies']} | {r['ablation_rows']} | {effect} | {r['study_effects_pp'] or 'No eligible quantitative ablation'} |")
    lines += ['',
        'Study counts overlap across mechanisms. A framework can use debate, specialized roles, retrieval and heterogeneous models simultaneously. These labels represent different design dimensions, not mutually exclusive system classes.', '',
        'External retrieval is not interchangeable with context sharing or memory. The current RQ4 table has no eligible quantitative retrieval or model-heterogeneity ablation. ST008 has a model-heterogeneity configuration entry in the reconciled extraction, but its numerical delta is NR (supplementary table not retrieved); this is not evidence of zero effect or proof that no study examined it.', '',
        'Overall MAS-minus-single-agent gains among systems containing a mechanism answer a different question from the ablation effect of that component. They must be shown separately. Existing manuscript descriptive subgroup summaries are in tables/si_subgroups.tex and numbers_extra.tex. Retrieval is not summarized there, and external-knowledge access must be matched or explicitly described as a bundled system advantage.', '',
        'No study reported the cost of the mechanism ablations in the current table. Derived call ratios exist for 15 rows across two studies and all exceed one. No equal-cost component comparison is established. At most two studies contribute to any mechanism category.', '',
        'Source: paper/npj-Digital-Medicine/tables/si_rq_ablations.csv. Re-run: python analysis/difficulty_feasibility/group_mechanism_evidence.py. No manuscript, extraction or existing analysis output is modified.', '']
    (OUT / 'results.md').write_text('\n'.join(lines), encoding='utf-8')
    print('\n'.join(lines[:12]))


if __name__ == '__main__':
    main()
