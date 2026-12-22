"""Reconstruct exploratory model x framework x difficulty gains.

Run: python analysis/difficulty_feasibility/analyze_model_framework_difficulty.py
Optional figures: uv run --with matplotlib python <this file> --plot
Does not modify the manuscript or the primary review extraction.
"""
from __future__ import annotations

import csv
import hashlib
import json
import statistics
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'analysis/difficulty_feasibility/medagentboard_alignment'
RAW = ROOT / 'analysis/difficulty_feasibility/st065_validated_run0'
OUT = ROOT / 'analysis/outputs/difficulty_model_framework'
PRIOR = ROOT / 'analysis/outputs/difficulty_two_level'
COMMIT = '2e0ee95748523e02d15051f9fbe2961538afdd92'
MODELS = ['gpt-4o', 'gpt-4o-mini', 'o1-mini', 'o3-mini', 'DeepSeek-V3']
TIERS = ['easy', 'medium', 'hard']


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(name, rows):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def norm(value):
    return ' '.join(unicodedata.normalize('NFKC', str(value)).split()).casefold()


def st065():
    items = [json.loads(s) for s in (BASE / 'medqa_test_items.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
    by_stem = {norm(r['question']): r for r in items}
    assert len(by_stem) == len(items) == 1273
    strata = {int(r['item_id']): r for r in read_csv(BASE / 'medqa_difficulty_stratification.csv')}
    loaded = {}
    source_manifest = []
    per_item = []
    checked = 0
    appended_question_marks_removed = 0
    for model in MODELS:
        for method in ['zero_shot', 'medagents', 'mdagents']:
            path = RAW / f'{model}-medqa-test_hard-{method}.json'
            data = json.loads(path.read_text(encoding='utf-8'))
            records = {}
            for r in data:
                # MDAgents appends a serialized option list to the original stem.
                stem = str(r['question']).split(' Options:', 1)[0]
                if norm(stem) not in by_stem and stem.endswith('\n ?'):
                    # One released stem has a redundant trailing question mark
                    # in all five MedAgents files. Require exact identity after
                    # removing only this inspected, standalone suffix.
                    stem = stem.removesuffix('\n ?')
                    appended_question_marks_removed += 1
                assert norm(stem) and norm(stem) in by_stem, (path.name, stem[:90])
                canonical = by_stem[norm(stem)]
                item_id = int(canonical['item_id'])
                assert item_id not in records, (path.name, item_id, 'duplicate')
                opts = r['options']
                assert len(opts) == 4
                # The released benchmark is four-option MedQA, the external IRT
                # file is five-option MedQA. Require exact stem and answer-text
                # identity and verify every retained option, without assuming
                # letter identity across versions. Transfer remains a proxy.
                assert {norm(v) for v in opts.values()} < {norm(v) for v in canonical['options'].values()}
                assert r['answer_idx'] in opts
                assert norm(opts[r['answer_idx']]) == norm(canonical['answer'])
                if 'answer' in r:
                    assert norm(r['answer']) == norm(canonical['answer'])
                pred = str(r.get('predicted_answer', '')).strip().upper()
                record = dict(study_id='ST065', model=model, framework=method,
                              run='run-0', split='test-hard', item_id=item_id,
                              tier=strata[item_id]['difficulty_tier'],
                              gold=r['answer_idx'], predicted=pred,
                              correct=int(pred == r['answer_idx']),
                              invalid=int(pred not in opts))
                records[item_id] = (record, opts)
                per_item.append(record)
                checked += 1
            loaded[model, method] = records
            source_manifest.append(dict(path=str(path.relative_to(ROOT)),
                source_url=f'https://github.com/gersteinlab/MedicalAgentsBench/blob/{COMMIT}/output/run-0/medqa/{path.name}',
                sha256=hashlib.sha256(path.read_bytes()).hexdigest(), records=len(data)))

    rows = []
    for model in MODELS:
        baseline = loaded[model, 'zero_shot']
        assert len(baseline) == 100
        for method in ['medagents', 'mdagents']:
            arm = loaded[model, method]
            # Retain invalid predictions as incorrect. Do not delete them to
            # make the observed accuracy look better.
            assert set(arm) == set(baseline)
            for item_id in arm:
                assert arm[item_id][1] == baseline[item_id][1]
                assert arm[item_id][0]['gold'] == baseline[item_id][0]['gold']
            for tier in TIERS:
                ids = [i for i in baseline if baseline[i][0]['tier'] == tier]
                n = len(ids)
                ba = 100 * statistics.mean(baseline[i][0]['correct'] for i in ids) if n else None
                ma = 100 * statistics.mean(arm[i][0]['correct'] for i in ids) if n else None
                rows.append(dict(study_id='ST065', model=model,
                    framework={'medagents': 'MedAgents', 'mdagents': 'MDAgents'}[method],
                    baseline='same-model zero-shot', split='test-hard', run='run-0',
                    difficulty_level='item-level external IRT proxy (5-option to 4-option)',
                    tier=tier, paired_items=n, baseline_accuracy_percent=ba,
                    mas_accuracy_percent=ma, gain_pp=ma-ba if n else None,
                    invalid_mas_outputs=sum(arm[i][0]['invalid'] for i in ids),
                    corrected=sum(arm[i][0]['correct'] > baseline[i][0]['correct'] for i in ids),
                    spoiled=sum(arm[i][0]['correct'] < baseline[i][0]['correct'] for i in ids),
                    missing_mas_items=len(set(baseline)-set(arm))))
    write_csv('st065_same_run_paired_gains.csv', rows)
    write_csv('st065_validated_per_item.csv', per_item)
    return rows, dict(source_commit=COMMIT, raw_records_identity_checked=checked,
                     matching='Exact nonempty normalized stem after removal of serialized Options and an inspected standalone trailing question mark; retained option texts and gold answer text; identical options and gold within each MAS/baseline pair',
                     appended_question_marks_removed=appended_question_marks_removed,
                     difficulty_transfer='External five-option IRT difficulty transferred to four-option question versions; validity and calibration independence not established',
                     failure_rule='All 100 observed records per arm retained; empty/out-of-range predictions incorrect',
                     run_rule='run-0 only for all models and arms; repeated runs not treated as additional independent items',
                     manifest=source_manifest)


def st041():
    rank = {r['dataset']: r['relative_difficulty_third'] for r in read_csv(PRIOR / 'dataset_level_rankings.csv')}
    source = read_csv(PRIOR / 'dataset_level_source_rows.csv')
    groups = defaultdict(list)
    for r in source:
        groups[r['reference_model'], rank[r['dataset']]].append(r)
    rows = []
    for (model, tier), rs in sorted(groups.items()):
        assert len(rs) == 3
        rows.append(dict(study_id='ST041', model=model, framework='MedAgents',
            baseline='same-model zero-shot-direct',
            difficulty_level='dataset-level relative thirds from fixed GPT-3.5/GPT-4 mean baseline accuracy',
            tier=tier, dataset_units=3, datasets=';'.join(r['dataset'] for r in rs),
            baseline_accuracy_percent=statistics.mean(float(r['reference_accuracy_percent']) for r in rs),
            mas_accuracy_percent=statistics.mean(float(r['mas_accuracy_percent']) for r in rs),
            gain_pp=statistics.mean(float(r['gain_pp']) for r in rs)))
    write_csv('st041_dataset_level_by_model.csv', rows)
    return rows


def st063():
    source = read_csv(PRIOR / 'sample_level_paired_results.csv')
    rows = []
    for r in source:
        mixed = r['method'] == 'ReConcile'
        rows.append(dict(study_id='ST063',
            model='DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max' if mixed else 'DeepSeek-V3 (paper: 0324; run alias: deepseek-v3-ark)',
            framework=r['method'], baseline=r['baseline'], same_model_comparison=not mixed,
            difficulty_level='item-level external IRT terciles; exact five-option item identity',
            tier=r['tier'], paired_items=int(r['paired_items']),
            baseline_accuracy_percent=float(r['baseline_accuracy_percent']),
            mas_accuracy_percent=float(r['mas_accuracy_percent']), gain_pp=float(r['paired_gain_pp']),
            invalid_mas_outputs=int(r['invalid_mas_outputs']),
            missing_mas_items=int(r['method_missing_from_reference_set'])))
    write_csv('st063_item_level_with_models.csv', rows)
    return rows


def cell(rows, tier):
    r = next(r for r in rows if r['tier'] == tier)
    return 'NA' if r['gain_pp'] is None else f"{r['gain_pp']:+.2f}"


def report(a, b, c, audit):
    lines = ['# RQ3: exploratory model x framework x difficulty breakdown', '',
        'Gain is MAS accuracy minus a fixed single-agent baseline, in percentage points (pp). These are descriptive reanalyses, not primary pooled review estimates or author-published difficulty-stratified results. The manuscript and formal extraction are unchanged.', '',
        '## ST065: MedicalAgentsBench — same-model, same-run comparisons', '',
        'Fixed baseline: zero-shot of the same model, run-0, test-hard, identical paired items and options. Every arm has 100 observed predictions. Invalid outputs count as incorrect. There are no easy items, 7 medium items and 93 hard items under the external IRT proxy. A single medium item changes the estimate by 14.29 pp. These are not 300 independent questions.', '',
        '**Difficulty caveat:** exact stem and gold-answer-text identity was verified, along with all retained option texts. However, this release uses four options whereas the external IRT calibration uses five. Therefore the strata are transferred difficulty proxies, not validated difficulty labels for these exact four-option versions. Calibration-panel independence also remains unestablished.', '',
        '| Model | Framework | Easy | Medium (n=7) | Hard (n=93) |',
        '|---|---|---:|---:|---:|']
    for model in MODELS:
        for framework in ['MedAgents', 'MDAgents']:
            rs = [r for r in a if r['model'] == model and r['framework'] == framework]
            lines.append(f"| {model} | {framework} | {cell(rs, 'easy')} | {cell(rs, 'medium')} | {cell(rs, 'hard')} |")
    lines += ['', 'This table is limited to two frameworks with common raw predictions across these five models. It does not establish a framework ranking, model-by-difficulty statistical interaction, repeated-run stability or equal-budget superiority.', '',
        '## ST063: MedAgentBoard — all three item-level strata', '',
        'The common backbone for ColaCare, MDAgents and MedAgent is DeepSeek-V3 (paper snapshot 0324; scripts/logs use deepseek-v3-ark). Exact stems, all five options and gold were verified in the preceding analysis. There are 67 easy, 72 medium and 61 hard paired items per homogeneous-model framework. Log snapshot equivalence is not independently pinned.', '',
        '| Model | Framework | Baseline | Easy | Medium | Hard |',
        '|---|---|---|---:|---:|---:|']
    for baseline in ['SingleLLM_zero_shot', 'SingleLLM_cot_sc']:
        for framework in ['ColaCare', 'MDAgents', 'MedAgent']:
            rs = [r for r in c if r['framework'] == framework and r['baseline'] == baseline]
            lines.append(f"| DeepSeek-V3 | {framework} | {baseline} | {cell(rs, 'easy')} | {cell(rs, 'medium')} | {cell(rs, 'hard')} |")
    lines += ['', 'ReConcile uses DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max, so its contrast with a DeepSeek-only baseline is not model-matched. It is preserved in the CSV with that explicit label, not grouped under DeepSeek-V3 alone. Its available logs cover 183/200 questions (63/65/55 across tiers).', '',
        '## ST041: MedAgents — whole-dataset difficulty, separated by model', '',
        'These are equal-weight means of gains over three dataset units per relative difficulty group, not gains for easy/medium/hard items inside a dataset. A fixed panel (GPT-3.5 and GPT-4 zero-shot-direct) defines common ranks, so the same dataset groups apply to both evaluated models. Easier: medical genetics, college biology, professional medicine. Middle: anatomy, PubMedQA, clinical knowledge. Harder: MedMCQA, MedQA, college medicine.', '',
        '| Model | Framework | Easier datasets | Middle datasets | Harder datasets |',
        '|---|---|---:|---:|---:|']
    for model in ['gpt-3.5', 'gpt-4']:
        rs = [r for r in b if r['model'] == model]
        lines.append(f"| {model} | MedAgents | {cell(rs, 'easier')} | {cell(rs, 'middle')} | {cell(rs, 'harder')} |")
    lines += ['', 'These groups are relative, exploratory and based on reported evaluated subsets. PubMedQA is a secondary-tier benchmark in the review. Topic, format, subsampling and option count differ across units. Reference accuracy also appears in the gain calculation, creating algebraic coupling; the existing cross-model sensitivity in difficulty_two_level remains relevant. Item-level and dataset-level estimates must not be pooled.', '',
        '## Interpretation for RQ3', '',
        'Report difficulty-specific gains conditional on study, framework, backbone, baseline and evaluation set. The available strata do not support a universal rule that harder questions always receive larger gains. Separate descriptive patterns by model and framework, retain negative gains and missing strata, and distinguish external difficulty proxies from validated within-study labels. These analyses do not establish difficulty-specific cost-effectiveness.', '',
        '## Sources and reproducibility', '',
        '- ST065: MedicalAgentsBench, gersteinlab/MedicalAgentsBench, pinned commit '+COMMIT+'. Source files and SHA-256 hashes are in audit.json.',
        '- ST063: MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks; published Table 3 model note, public medagentboard/medqa/run.sh configuration, and released MedQA logs. Prior item validation: analysis/outputs/difficulty_two_level/audit.json.',
        '- ST041 / R01838: MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning, Table 2; extraction/v2/reconciled/ST041.csv.',
        '- External IRT: analysis/difficulty_feasibility/medqa_external_irt_provenance.json; scores grouped into full-MedQA terciles.',
        '- Re-run: python analysis/difficulty_feasibility/analyze_model_framework_difficulty.py', '']
    (OUT / 'results.md').write_text('\n'.join(lines), encoding='utf-8')
    (OUT / 'audit.json').write_text(json.dumps(audit, indent=2), encoding='utf-8')


def plot(a):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    labels = []
    values = []
    for model in MODELS:
        for framework in ['MedAgents', 'MDAgents']:
            rs = [r for r in a if r['model'] == model and r['framework'] == framework]
            labels.append(f'{model} / {framework}')
            values.append([next(r['gain_pp'] for r in rs if r['tier'] == t) for t in TIERS])
    data = np.array([[np.nan if v is None else v for v in row] for row in values])
    fig, ax = plt.subplots(figsize=(9, 7.8))
    cmap = plt.get_cmap('RdBu').copy()
    cmap.set_bad('#ededed')
    vmax = max(1, np.nanmax(abs(data)))
    im = ax.imshow(data, cmap=cmap, vmin=-vmax, vmax=vmax, aspect='auto')
    ax.set_xticks(range(3), ['Easy\nno items', 'Medium\nn=7', 'Hard\nn=93'])
    ax.set_yticks(range(len(labels)), labels)
    for i, row in enumerate(values):
        for j, v in enumerate(row):
            ax.text(j, i, 'NA' if v is None else f'{v:+.2f}', ha='center', va='center',
                    color='white' if v is not None and abs(v) > 0.65*vmax else '#161616', fontsize=10)
    for boundary in [1.5, 3.5, 5.5, 7.5]:
        ax.axhline(boundary, color='white', linewidth=2)
    ax.set_title('ST065 MedicalAgentsBench: gain by model and framework\nExploratory external difficulty proxy; run-0, paired items', fontsize=12, pad=13)
    fig.colorbar(im, ax=ax, label='Accuracy gain vs same-model zero-shot (pp)', fraction=0.045, pad=0.04)
    fig.text(0.04, 0.075, 'Difficulty transfers five-option MedQA IRT strata to four-option versions.\nOnly 7 medium items; no easy items. Invalid predictions count as wrong.\nSource: MedicalAgentsBench public predictions, commit '+COMMIT[:12]+'.\nDescriptive single-run reanalysis; no equal-budget or significance claim.', fontsize=8.5, va='top')
    fig.subplots_adjust(left=0.36, right=0.89, bottom=0.19, top=0.88)
    for ext in ['png', 'svg', 'pdf']:
        fig.savefig(OUT / f'st065_gain_by_model_framework.{ext}', dpi=200)
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    a, audit = st065()
    b = st041()
    c = st063()
    report(a, b, c, audit)
    if '--plot' in sys.argv:
        plot(a)
    print(json.dumps(dict(raw_records_validated=audit['raw_records_identity_checked'],
                          st065_rows=len(a), st041_rows=len(b), st063_rows=len(c),
                          output=str(OUT)), indent=2))


if __name__ == '__main__':
    main()
