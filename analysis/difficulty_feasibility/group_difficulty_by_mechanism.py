"""Exploratory RQ3 mechanism groups, retaining study/model/baseline/difficulty.

Run: python analysis/difficulty_feasibility/group_difficulty_by_mechanism.py
Inputs are the validated/reconstructed tables in difficulty_model_framework.
"""
from __future__ import annotations

import csv
import json
import statistics as st
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'analysis/outputs/difficulty_model_framework'
OUT = ROOT / 'analysis/outputs/difficulty_mechanism_clusters'
FLAGS = {
    'm_debate': 'Debate / discussion',
    'm_role': 'Role division',
    'm_rag': 'External retrieval (RAG)',
    'm_hetero': 'Heterogeneous model teams',
    'm_verify': 'Verification / critique',
    'm_hier': 'Hierarchical coordination',
    'm_parallel': 'Parallel generation',
    'ctl_adaptive': 'Adaptive routing',
    'm_early_stop': 'Early stopping',
    'm_selfrefine': 'Self-refinement',
}
ARMS = {'ColaCare': 'colacare', 'MDAgents': 'mdagents',
        'MedAgent': 'medagents', 'MedAgents': 'medagents', 'ReConcile': 'reconcile'}


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(name, rows):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def fmt(value):
    if value is None:
        return 'NA'
    return f"{Decimal(str(round(value, 10))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):+}"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    extracted = {s: read_csv(ROOT / f'extraction/v2/reconciled/{s}.csv') for s in ['ST041', 'ST063', 'ST065']}
    mapping = {}
    mapping_rows = []
    for study, rs in extracted.items():
        for arm in sorted({r['arm_id'] for r in rs}):
            rr = [r for r in rs if r['arm_id'] == arm and r['eg_id'].startswith('medqa')]
            if not rr:
                continue
            mapping[study, arm] = {}
            for flag, label in FLAGS.items():
                values = {r[flag].strip().lower() for r in rr}
                assert len(values) == 1, (study, arm, flag, values)
                value = values.pop()
                assert value in {'true', 'false', 'unclear'}, (study, arm, flag, value)
                mapping[study, arm][flag] = value
                mapping_rows.append(dict(study_id=study, arm_id=arm, mechanism=label,
                    flag=flag, status=value,
                    source=f'extraction/v2/reconciled/{study}.csv (MedQA arm-level flags)',
                    extraction_model_ids=';'.join(sorted({r['backbone_id'] for r in rr}))))
    write_csv('study_specific_mechanism_mapping.csv', mapping_rows)

    inputs = []
    for name, level in [('st063_item_level_with_models.csv', 'item'),
                        ('st065_same_run_paired_gains.csv', 'item'),
                        ('st041_dataset_level_by_model.csv', 'dataset')]:
        for r in read_csv(SOURCE / name):
            r['level'] = level
            r['source_table'] = name
            inputs.append(r)
    assert len(inputs) == 60
    long = []
    groups = defaultdict(list)
    for r in inputs:
        arm = ARMS[r['framework']]
        codes = mapping[r['study_id'], arm]
        matched = str(r.get('same_model_comparison', 'True')).lower() == 'true'
        for flag, label in FLAGS.items():
            # Unknown is not interpreted as absence or as confirmed presence.
            if codes[flag] != 'true':
                continue
            gain = float(r['gain_pp']) if r['gain_pp'] else None
            n = int(r.get('paired_items', '0')) if r['level'] == 'item' else int(r['dataset_units'])
            entry = dict(study_id=r['study_id'], model=r['model'], framework=r['framework'],
                arm_id=arm, mechanism=label, mechanism_flag=flag, baseline=r['baseline'],
                same_model_comparison=matched, level=r['level'], difficulty_definition=r['difficulty_level'],
                tier=r['tier'], run=r.get('run', 'single released evaluation / reported aggregate'),
                units=n, unit_type='paired questions' if r['level'] == 'item' else 'dataset evaluations',
                gain_pp=gain, source_table=r['source_table'],
                mapping_scope='study-specific arm, not per-item activation',
                mapping_model_note='Same-arm structural mapping from four extracted backbones; DeepSeek-V3 raw predictions extend the extracted model coverage' if r['study_id'] == 'ST065' and r['model'] == 'DeepSeek-V3' else 'Model condition represented in reconciled extraction (ST063 run alias not independently snapshot-pinned)')
            long.append(entry)
            key = (r['study_id'], r['model'], label, flag, r['baseline'], matched,
                   r['level'], r['difficulty_level'], r['tier'], entry['run'])
            groups[key].append(entry)
    write_csv('mechanism_framework_model_difficulty_long.csv', long)

    summaries = []
    for key, rr in groups.items():
        study, model, label, flag, baseline, matched, level, definition, tier, run = key
        valid = [r for r in rr if r['gain_pp'] is not None and r['units'] > 0]
        effects = [r['gain_pp'] for r in valid]
        # These are equal-framework descriptive summaries. Question-level samples
        # overlap across frameworks; n is never summed as independent questions.
        summaries.append(dict(study_id=study, model=model, mechanism=label,
            mechanism_flag=flag, baseline=baseline, same_model_comparison=matched,
            level=level, difficulty_definition=definition, tier=tier, run=run,
            framework_count=len(valid), frameworks=';'.join(sorted(r['framework'] for r in valid)),
            median_framework_gain_pp=st.median(effects) if effects else None,
            mean_framework_gain_pp=st.mean(effects) if effects else None,
            min_framework_gain_pp=min(effects) if effects else None,
            max_framework_gain_pp=max(effects) if effects else None,
            units_per_framework=';'.join(f"{r['framework']}:{r['units']}" for r in rr),
            unit_type=rr[0]['unit_type'], independent_studies_in_cell=1))
    write_csv('mechanism_model_difficulty_summary.csv', summaries)
    coverage = []
    for flag, label in FLAGS.items():
        rs = [r for r in long if r['mechanism_flag'] == flag and r['level'] == 'item' and r['gain_pp'] is not None]
        coverage.append(dict(mechanism=label,
            studies_with_reconstructed_item_strata=';'.join(sorted({r['study_id'] for r in rs})),
            same_model_studies=';'.join(sorted({r['study_id'] for r in rs if r['same_model_comparison']})),
            heterogeneous_or_unmatched_studies=';'.join(sorted({r['study_id'] for r in rs if not r['same_model_comparison']})),
            status='Exploratory reconstructed item strata' if rs else 'No confirmed mechanism-positive framework with usable item strata in these inputs'))
    write_csv('mechanism_coverage.csv', coverage)

    def get(study, mechanism, model=None, matched=True, baseline=None):
        return [r for r in summaries if r['study_id'] == study and r['mechanism_flag'] == mechanism
                and (model is None or r['model'] == model) and r['same_model_comparison'] == matched
                and (baseline is None or r['baseline'] == baseline)]

    def cells(rs, tiers, statistic='median_framework_gain_pp'):
        assert len(rs) == 3
        return ' | '.join(fmt(next(r[statistic] for r in rs if r['tier'] == t)) for t in tiers)

    lines = ['# RQ3: difficulty profiles grouped by mechanism, model and study', '',
        'These are exploratory reanalyses of released predictions, with external difficulty proxies. They do not replace the review\'s primary synthesis or imply that the papers published these strata. The manuscript is unchanged.', '',
        '## Grouping and interpretation', '',
        'Apply multiple mechanism labels to each study-specific framework implementation. Retain study, backbone/team, baseline, difficulty definition and run. Never pool item-level and dataset-level difficulty, or model-matched and heterogeneous/unmatched comparisons. Unknown coding remains unknown. Do not infer adaptive routing from a framework name.', '',
        'Each cluster cell is the median of the available framework-specific gains (MAS minus baseline, pp). It is a descriptive framework median, not a pooled accuracy, an independent study estimate or the effect of adding a component. Frameworks often share questions and baselines; their item counts are not added.', '',
        '## ST063: MedAgentBoard, item-level external IRT terciles', '',
        'Fixed zero-shot DeepSeek-V3 reference. Homogeneous-model comparisons have 67/72/61 easy/medium/hard paired questions per framework. Mechanism labels come from the study-specific extraction. Exact question, five-option and gold identity was checked in the preceding analysis. External calibration validity and panel independence remain unresolved.', '',
        '| Mechanism group | Frameworks | Easy | Medium | Hard |',
        '|---|---|---:|---:|---:|']
    for flag in ['m_debate', 'm_role', 'm_verify', 'm_hier', 'ctl_adaptive']:
        rs = get('ST063', flag, baseline='SingleLLM_zero_shot')
        lines.append(f"| {FLAGS[flag]} | {rs[0]['frameworks']} | {cells(rs, ['easy','medium','hard'])} |")
    rs = get('ST063', 'm_hetero', matched=False, baseline='SingleLLM_zero_shot')
    lines.append(f"| Heterogeneous teams (unmatched comparator) | ReConcile | {cells(rs, ['easy','medium','hard'])} |")
    lines += ['',
        'The first four groups contain the same three frameworks, so their identical estimates are the same observations repeated under overlapping labels. They do not show that debate, roles, verification and hierarchy have equal effects. Adaptive routing contains only MDAgents. ReConcile uses DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max versus a DeepSeek-only baseline; its gain includes model-composition differences. Its available-case counts are 63/65/55 (183 total, 17 missing logs). Do not compare it as a model-matched mechanism effect.', '',
        'Retrieval: no confirmed retrieval-positive item-stratified framework is available in these inputs. ColaCare retrieval is explicitly unclear in ST063. This is missing evidence, not a zero gain, and context sharing is not external retrieval.', '',
        '### Fixed stronger-baseline sensitivity', '',
        '| Mechanism group | Baseline | Easy | Medium | Hard |',
        '|---|---|---:|---:|---:|']
    for flag in ['m_debate', 'm_role', 'ctl_adaptive']:
        rs = get('ST063', flag, baseline='SingleLLM_cot_sc')
        lines.append(f"| {FLAGS[flag]} | DeepSeek-V3 CoT plus self-consistency | {cells(rs,['easy','medium','hard'])} |")
    lines += ['', 'Baseline choice materially changes the apparent gain; zero-shot improvements do not establish superiority over strong single-agent inference.', '',
        '## ST065: MedicalAgentsBench, retain model-specific profiles', '',
        'MedAgents and MDAgents both carry debate, role division, verification, hierarchy and parallel-generation labels. All five labels therefore select the same two-framework cohort within each model. The table below is reported once for this common cohort. MDAgents in this benchmark is coded as a fixed-role reimplementation, not adaptive routing.', '',
        '| Model | Easy | Medium (7 questions/framework) | Hard (93 questions/framework) |',
        '|---|---:|---:|---:|']
    for model in ['gpt-4o','gpt-4o-mini','o1-mini','o3-mini','DeepSeek-V3']:
        rs = get('ST065', 'm_debate', model=model, baseline='same-model zero-shot')
        lines.append(f"| {model} | {cells(rs,['easy','medium','hard'])} |")
        for flag in ['m_role','m_verify','m_hier','m_parallel']:
            check = get('ST065', flag, model=model, baseline='same-model zero-shot')
            assert sorted((r['tier'],r['frameworks'],r['median_framework_gain_pp']) for r in rs) == sorted((r['tier'],r['frameworks'],r['median_framework_gain_pp']) for r in check)
    lines += ['',
        'These are equal-framework medians of same-model, same-run (run-0), common-question gains. There are no easy items; NA is not zero. Only seven medium questions make that stratum highly unstable. ASTRAL difficulty is transferred from five-option MedQA to these four-option versions after stem, retained options and gold-answer-text validation, so its validity for these versions is unestablished. The selected hard subset does not represent the full MedQA distribution. Invalid predictions are retained as incorrect. Repeated-run stability and cost-effectiveness have not been assessed. DeepSeek-V3 extends the extracted model coverage using raw predictions; its structural tags are inherited from the same framework implementations coded for four other models.', '',
        '## ST041: whole-dataset difficulty, kept separate', '',
        'MedAgents carries debate, role division, verification, hierarchy, parallel generation, self-refinement and early-stopping labels. Here every group contains one framework; repeating its estimates does not provide seven independent mechanism findings.', '',
        '| Model | Easier dataset units | Middle dataset units | Harder dataset units |',
        '|---|---:|---:|---:|']
    for model in ['gpt-3.5','gpt-4']:
        rs = get('ST041', 'm_debate', model=model, baseline='same-model zero-shot-direct')
        lines.append(f"| {model} | {cells(rs,['easier','middle','harder'])} |")
    lines += ['',
        'Each source estimate averages gains over three dataset units; common ranks are based on the fixed GPT-3.5/GPT-4 baseline panel. These are relative exploratory groups of evaluated subsets. PubMedQA is secondary-tier. Baseline accuracy also appears in the gain calculation, producing algebraic coupling, and topic/format/option-count differences remain confounded. This answers a between-dataset question, not the item-difficulty question.', '',
        '## Supported answer', '',
        'Mechanism-labelled difficulty profiles can be described, but the current data do not identify which mechanism benefits most from difficulty. The same components frequently co-occur, model-specific profiles differ, and the comparator changes the gains. In ST063, medium-tier gains are largest against zero-shot for the matched framework cohort; in ST065 the pattern depends on the model. Retrieval-specific difficulty effects are unavailable; heterogeneous-team results are not model-matched.', '',
        '## Sources and files', '',
        '- Mechanism flags: extraction/v2/reconciled/ST041.csv, ST063.csv and ST065.csv, using each study\'s MedQA implementation.',
        '- Input accuracy tables and validation provenance: analysis/outputs/difficulty_model_framework/ and analysis/outputs/difficulty_two_level/.',
        '- ST041: MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning.',
        '- ST063: MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks.',
        '- ST065: MedicalAgentsBench; pinned raw-prediction provenance is in difficulty_model_framework/audit.json.',
        '- study_specific_mechanism_mapping.csv: TRUE/FALSE/unclear coding and supporting extraction model IDs.',
        '- mechanism_framework_model_difficulty_long.csv: source-level framework gains repeated only under confirmed labels.',
        '- mechanism_model_difficulty_summary.csv: model- and baseline-specific framework medians, ranges and counts.',
        '- mechanism_coverage.csv: item-stratified coverage and unmatched-team status.',
        '- Re-run: python analysis/difficulty_feasibility/group_difficulty_by_mechanism.py', '']
    (OUT / 'results.md').write_text('\n'.join(lines), encoding='utf-8')
    mean_lines = ['# Mean gains by mechanism, model and difficulty', '',
        'Arithmetic means give each available framework one equal-weight contribution within a fixed study, model/team, baseline, difficulty stratum and run. They do not average across mechanism labels, models or studies, and are not pooled item accuracies or isolated component effects. Single-framework cells equal that framework\'s gain; two-framework means equal their medians. All gains are percentage points. The summary CSV includes both mean and median columns.', '',
        'All difficulty, missingness and model-matching limitations in results.md still apply. Mechanism groups overlap. External IRT strata are exploratory; calibration independence and validity remain unestablished. ST065 additionally transfers five-option difficulty to four-option versions, has no easy items and only seven medium items, and uses one run.', '',
        '## ST063: MedAgentBoard, DeepSeek-V3 zero-shot reference', '',
        '| Mechanism group | Framework count | Mean easy gain | Mean medium gain | Mean hard gain |',
        '|---|---:|---:|---:|---:|']
    for flag in ['m_debate','m_role','m_verify','m_hier','ctl_adaptive']:
        rs = get('ST063', flag, baseline='SingleLLM_zero_shot')
        mean_lines.append(f"| {FLAGS[flag]} | {rs[0]['framework_count']} | {cells(rs,['easy','medium','hard'],'mean_framework_gain_pp')} |")
    rs = get('ST063','m_hetero',matched=False,baseline='SingleLLM_zero_shot')
    mean_lines += [f"| Heterogeneous team (unmatched model comparator) | 1 | {cells(rs,['easy','medium','hard'],'mean_framework_gain_pp')} |",
        '| External retrieval | 0 confirmed | NA | NA | NA |', '',
        'The first four rows contain the same three frameworks (ColaCare, MedAgent and MDAgents) and are not independent findings. Adaptive routing contains only MDAgents. The heterogeneous team is ReConcile (DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max) against a DeepSeek-only baseline; available-case counts are 63/65/55 with 17 absent logs. The homogeneous comparisons have 67/72/61 paired questions per framework. No confirmed retrieval-positive configuration is available; ColaCare retrieval activation is unclear.', '',
        '## ST063: stronger-baseline sensitivity', '',
        '| Mechanism group | Framework count | Mean easy gain | Mean medium gain | Mean hard gain |',
        '|---|---:|---:|---:|---:|']
    for flag in ['m_debate','m_role','ctl_adaptive']:
        rs = get('ST063',flag,baseline='SingleLLM_cot_sc')
        mean_lines.append(f"| {FLAGS[flag]} | {rs[0]['framework_count']} | {cells(rs,['easy','medium','hard'],'mean_framework_gain_pp')} |")
    mean_lines += ['', 'Fixed reference is DeepSeek-V3 CoT plus self-consistency.', '',
        '## ST065: shared debate/roles/verification/hierarchy cohort', '',
        'Each model has two frameworks: MedAgents and MDAgents. Identical membership across these mechanism labels is reported once. Fixed reference is same-model zero-shot; run-0 only.', '',
        '| Model | Frameworks | Mean easy gain | Mean medium gain (n=7/framework) | Mean hard gain (n=93/framework) |',
        '|---|---:|---:|---:|---:|']
    for model in ['gpt-4o','gpt-4o-mini','o1-mini','o3-mini','DeepSeek-V3']:
        rs = get('ST065','m_debate',model=model,baseline='same-model zero-shot')
        mean_lines.append(f"| {model} | 2 | {cells(rs,['easy','medium','hard'],'mean_framework_gain_pp')} |")
    mean_lines += ['', '## ST041: dataset-level difficulty, separate from item strata', '',
        'One framework (MedAgents) carries debate, role division, verification, hierarchy, parallel generation, self-refinement and early-stopping labels. Means across frameworks equal its own results; each source result itself averages gains over three dataset units. Common dataset ranks are based on the fixed GPT-3.5/GPT-4 zero-shot panel and have baseline-gain algebraic coupling and between-dataset confounding.', '',
        '| Model | Easier datasets | Middle datasets | Harder datasets |',
        '|---|---:|---:|---:|']
    for model in ['gpt-3.5','gpt-4']:
        rs = get('ST041','m_debate',model=model,baseline='same-model zero-shot-direct')
        mean_lines.append(f"| {model} | {cells(rs,['easier','middle','harder'],'mean_framework_gain_pp')} |")
    mean_lines += ['', 'Sources and provenance: results.md and the source-table fields in mechanism_framework_model_difficulty_long.csv. Re-run group_difficulty_by_mechanism.py. No manuscript or formal extraction changes.', '']
    (OUT / 'mean_results.md').write_text('\n'.join(mean_lines), encoding='utf-8')
    (OUT / 'audit.json').write_text(json.dumps(dict(input_rows=len(inputs),
        labelled_rows=len(long), summary_rows=len(summaries),
        pooling='No cross-study/model/baseline/level/match-status pooling; equal-framework means and medians within cells',
        study_ids=['ST041','ST063','ST065'],
        labels='Confirmed TRUE only; FALSE and unclear are retained in mapping, not treated as positive',
        status='Exploratory post hoc grouping; primary manuscript and extraction unchanged'), indent=2), encoding='utf-8')
    print('\n'.join(lines[:27]))


if __name__ == '__main__':
    main()
