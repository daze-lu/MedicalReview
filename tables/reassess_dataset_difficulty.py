"""Reassess whole-dataset challenge using published methods and reference sensitivity.

Run: python tables/reassess_dataset_difficulty.py
This preserves every observed accuracy and keeps literature labels source-specific.
"""
from __future__ import annotations

import csv
import hashlib
import json
import statistics as st
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

OUT=Path(__file__).resolve().parent
ROOT=OUT.parent
SOURCE=ROOT/'analysis/outputs/difficulty_two_level/dataset_level_source_rows.csv'
NAMES={'medqa':'MedQA','medmcqa':'MedMCQA','pubmedqa':'PubMedQA',
       'college_medicine':'MMLU College Medicine','anatomy':'MMLU Anatomy',
       'clinical_knowledge':'MMLU Clinical Knowledge','medical_genetics':'MMLU Medical Genetics',
       'college_biology':'MMLU College Biology','professional_medicine':'MMLU Professional Medicine'}
LABELS={'harder':'Higher','middle':'Middle','easier':'Lower'}
EVIDENCE=[
 dict(ref_id='W1',authors='Warner et al.',year=2026,
      title='Medmarks: A Comprehensive Open-Source LLM Benchmark Suite for Medical Tasks',
      location='Section 3.3; Figures 16-17',url='https://arxiv.org/html/2605.01417v1#S3.SS3',
      support='Direct medical precedent: compares benchmark challenge using model-performance distributions and means.',
      limitation='Its reference panel and evaluation protocols differ from ST041; its qualitative tiers are not universal thresholds.'),
 dict(ref_id='W2',authors='Oh et al.',year=2026,
      title='Model and Task-Aware Test-Time Scaling Strategies for Large Language and Vision-Language Models in Medicine: Evaluation Study',
      location='Methods: Datasets; Table 1',url='https://www.jmir.org/2026/1/e90693/',
      support='Direct medical precedent: assigns dataset-level labels using prior work, answer format and reasoning demands.',
      limitation='Source-specific judgments; five-option MedQA differs from the four-option ST041 evaluation. Does not cover the six MMLU subjects.'),
 dict(ref_id='W3',authors='Zhang et al.',year=2026,
      title='RankLLM: Weighted Ranking of LLMs by Quantifying Question Difficulty',
      location='Version 1, Section 4',url='https://arxiv.org/html/2602.12424v1#S4',
      support='Explicit computational precedent: dataset weighting uses 1 minus mean accuracy across models.',
      limitation='This is a baseline in a controlled simulation and the paper demonstrates its limitations; not validation of medical cutoffs.'),
 dict(ref_id='W4',authors='Vania et al.',year=2021,
      title='Comparing Test Sets with Item Response Theory',
      location='ACL-IJCNLP 2021, pp. 1141-1158',url='https://aclanthology.org/2021.acl-long.92/',
      support='Cross-dataset comparison using predictions from a common model panel and item-response modeling.',
      limitation='IRT difficulty and discrimination need item-level data on a linked scale; these parameters are not recoverable from our two-model aggregate table alone.'),
 dict(ref_id='W5',authors='Srivastava et al.',year=2023,
      title='Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models',
      location='Section 3.1, p. 11; arXiv version 3',url='https://arxiv.org/pdf/2206.04615',
      support='Normalizes cross-task scores using task-specific low/high anchors; motivates a chance-anchored MCQ sensitivity.',
      limitation='Does not prescribe our difficulty score or its categories; normalization does not remove topic, format or model-familiarity differences.'),
 dict(ref_id='W6',authors='Rodriguez et al.',year=2022,
      title='Clustering Examples in Multi-Dataset Benchmarks with Item Response Theory',
      location='Insights from Negative Results in NLP, pp. 100-112',url='https://aclanthology.org/2022.insights-1.14/',
      support='Relevant caution: standard IRT does not automatically recover meaningful dataset differences.',
      limitation='Supports careful interpretation and linked measurement; is not positive validation of our categorical labels.'),
]


def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))


def write_csv(path,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)


def thirds(values):
    order=sorted(values,key=lambda d:(values[d],d))
    assert len(order)==9
    # Ties within a group are allowed; a tie across a boundary would make that
    # categorical assignment unsupported and must stop this exploratory build.
    assert values[order[2]] < values[order[3]] and values[order[5]] < values[order[6]]
    return {d:['harder','middle','easier'][i//3] for i,d in enumerate(order)}


def tex(value):
    return str(value).replace('&',r'\&').replace('%',r'\%').replace('_',r'\_')


def f2(value):
    return f"{Decimal(str(round(value,10))).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP):.2f}"


def build():
    source=read_csv(SOURCE)
    grouped=defaultdict(dict)
    for r in source:grouped[r['dataset']][r['reference_model']]=r
    assert len(source)==18 and len(grouped)==9
    models=['gpt-3.5','gpt-4']
    accuracy={m:{d:float(rs[m]['reference_accuracy_percent']) for d,rs in grouped.items()} for m in models}
    mean_accuracy={d:st.mean(accuracy[m][d] for m in models) for d in grouped}
    common_thirds=thirds(mean_accuracy)
    model_thirds={m:thirds(accuracy[m]) for m in models}
    literature={
        'medqa':('Intermediate [W2]; moderate [W1]','Source-specific; W2 uses five-option MedQA, unlike four-option ST041'),
        'medmcqa':('Moderate [W1]','Different reference-model panel and evaluation protocol'),
        'pubmedqa':('Easy [W2]','Source-specific prior; not a universal grade for every evaluated subset'),
    }
    rows=[]
    for rank,d in enumerate(sorted(grouped,key=lambda d:(mean_accuracy[d],d)),1):
        k=3 if d=='pubmedqa' else 4
        challenge=100-mean_accuracy[d]
        normalized_challenge=challenge/(1-1/k)
        label,note=literature.get(d,('Not established in located sources','No direct dataset-grade support located for this MMLU subject'))
        rows.append(dict(work_id='ST041',dataset_id=d,dataset=NAMES[d],answer_options=k,
            gpt35_baseline_acc_percent=accuracy['gpt-3.5'][d],gpt4_baseline_acc_percent=accuracy['gpt-4'][d],
            mean_reference_accuracy_percent=mean_accuracy[d],reference_challenge_score=challenge,
            chance_adjusted_challenge_sensitivity=normalized_challenge,
            relative_challenge_rank=rank,optional_relative_third=LABELS[common_thirds[d]],
            gpt35_only_third=LABELS[model_thirds['gpt-3.5'][d]],
            gpt4_only_third=LABELS[model_thirds['gpt-4'][d]],
            group_stable_across_reference_models=model_thirds['gpt-3.5'][d]==model_thirds['gpt-4'][d],
            literature_grade=label,literature_scope_note=note,
            classification_status='Continuous model-relative score primary; thirds exploratory display only'))
    normalized_order=sorted(rows,key=lambda r:-r['chance_adjusted_challenge_sensitivity'])
    assert [r['dataset_id'] for r in normalized_order]==[r['dataset_id'] for r in rows]
    changes=[r['dataset'] for r in rows if not r['group_stable_across_reference_models']]
    assert len(changes)==4
    write_csv(OUT/'dataset_difficulty_reassessment.csv',rows)
    write_csv(OUT/'whole_dataset_literature_evidence.csv',EVIDENCE)
    held_out=[]
    for evaluated in models:
        reference=next(m for m in models if m!=evaluated)
        for d,rs in grouped.items():
            held_out.append(dict(work_id='ST041',evaluated_model=evaluated,difficulty_reference_model=reference,
                dataset=NAMES[d],difficulty_reference_acc_percent=accuracy[reference][d],
                difficulty_reference_challenge=100-accuracy[reference][d],
                optional_relative_third=LABELS[model_thirds[reference][d]],
                evaluated_mas_gain_pp=float(rs[evaluated]['gain_pp'])))
    write_csv(OUT/'dataset_heldout_reference_sensitivity.csv',held_out)

    lines=['# Whole-dataset difficulty: literature reassessment and revised operationalization','',
        'The literature supports model-relative benchmark challenge. The direct medical references are Medmarks (W1) and Oh et al. (W2). Preserve each observed accuracy and each dataset version. No universal cutoff is inferred. Methodological citations do not add studies to the review or receive new ST identifiers.','',
        '## Revised criterion','',
        'Primary: D_d = 100 - mean baseline accuracy across the same reference panel, with higher D denoting greater challenge for that panel. Here the panel is GPT-3.5 and GPT-4 under zero-shot-direct in ST041. Report D continuously. Retain the original rank thirds only as optional Higher/Middle/Lower reference-challenge display groups. They are post hoc and are not intrinsic easy/medium/hard medical labels.','',
        'Sensitivity: for uniform random guessing c_d=1/K_d, compute D_chance = 100 - mean[(A_m,d - 100*c_d)/(1-c_d)]. K=3 for PubMedQA; K=4 for the remaining reported versions. This is a low/high-anchor normalization inspired by W5, not a validated clinical difficulty scale. Do not truncate below-chance observations or assume uniform guessing is a majority-class baseline.','',
        'Use a held-out reference model to define difficulty when describing the other model\'s gains. This removes the literal same-baseline term shared by difficulty and gain, but leaves cross-dataset and correlated-model confounding. More independent reference models and a common linked IRT calibration would strengthen the analysis.','',
        '## Reassessment of the nine evaluated units','',
        '| Dataset | Mean baseline acc. (%) | Continuous challenge D | Chance-adjusted sensitivity | Optional relative third | Reference-model group stable? | Published label, source-specific |',
        '|---|---:|---:|---:|---|---|---|']
    for r in rows:
        lines.append(f"| {r['dataset']} | {f2(r['mean_reference_accuracy_percent'])} | {f2(r['reference_challenge_score'])} | {f2(r['chance_adjusted_challenge_sensitivity'])} | {r['optional_relative_third']} | {'Yes' if r['group_stable_across_reference_models'] else 'No'} | {r['literature_grade']} |")
    lines+=['',f"Four of nine units change third when ranking with GPT-3.5 alone versus GPT-4 alone: {', '.join(changes)}. This is reference-panel sensitivity, not statistical uncertainty. Neither sample-based confidence intervals nor a difficulty-by-model interaction can be inferred from it.",'',
        'Chance normalization leaves the ordering of these nine units unchanged. The old relative memberships therefore stay the same under this sensitivity, while their interpretation changes: the continuous score is primary and the thirds are optional. Published qualitative labels are separate annotations, not substituted into the ST041 ranking. W2\'s five-option MedQA label is not automatically transferable to ST041\'s four-option version.','',
        'External labels not currently represented by the nine-unit table: W2 labels text MedBullets Intermediate, text MedXpertQA Difficult and MedCalc-Bench Difficult. These labels describe those authors\' task versions and reasoning-based judgments; MedCalc-Bench is a calculation task rather than an examination-style MCQ comparison. No MMLU subject is assigned an external grade without direct support.','',
        '## Papers and support boundaries','']
    for r in EVIDENCE:
        lines += [f"### {r['ref_id']}: {r['authors']} ({r['year']})",'',
                  f"[{r['title']}]({r['url']}) — {r['location']}.",'',r['support']+' '+r['limitation'],'']
    lines += ['## Interpretation for the review','',
        'Recommended wording: "When item-level difficulty estimates were unavailable, we characterized each evaluated dataset using a continuous reference-model challenge score, defined as one minus average single-agent accuracy for a fixed common model panel. Higher scores indicated greater challenge for that panel. Relative thirds were used only for descriptive presentation, with chance-normalized and held-out-reference sensitivity analyses. Published qualitative difficulty labels were retained as source-specific contextual annotations. These comparisons were exploratory and did not identify an intrinsic or causal effect of difficulty."','',
        'Do not pool question-level IRT groups and whole-dataset grades. Do not compare separately fitted IRT difficulty means across datasets without linked calibration. Difficulty-discrimination and difficulty-cost questions remain distinct. Original manuscript and formal extraction remain unchanged; table artifacts are revised.','']
    (OUT/'whole_dataset_difficulty_review.md').write_text('\n'.join(lines),encoding='utf-8')

    t=[r'\clearpage\section*{Reassessed whole-dataset challenge: continuous score and sensitivity}',
       r'\textbf{Primary measure.} $D_d=100-\overline{A}_d$, where $\overline{A}_d$ is mean single-agent accuracy for the same reference panel (GPT-3.5 and GPT-4, zero-shot-direct in ST041). Higher scores mean greater challenge for this panel. The original thirds are retained only as optional Higher/Middle/Lower relative groups.',
       r'\textbf{Sensitivity.} Correct the accuracy scale for uniform guessing: $D_d^{\mathrm{chance}}=100-\frac{1}{M}\sum_m\frac{A_{md}-100/K_d}{1-1/K_d}$, where $K_d$ is the option count. This re-scaling follows low/high-anchor benchmarking practice [W5]; it is not a clinical difficulty calibration.',
       r'{\small\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.25}',
       r'\begin{longtable}{@{}p{44mm}rrrrp{22mm}p{23mm}p{56mm}@{}}',
       r'\caption{ST041 dataset challenge and reference-panel sensitivity.}\\\toprule',
       r'Dataset & Mean acc. & $D_d$ & $D_d^{\mathrm{chance}}$ & Rank & Optional third & Group stable? & Literature grade (source-specific) \\\midrule\endfirsthead',
       r'\multicolumn{8}{l}{\textit{Dataset challenge continued}}\\\toprule',
       r'Dataset & Mean acc. & $D_d$ & $D_d^{\mathrm{chance}}$ & Rank & Optional third & Group stable? & Literature grade (source-specific) \\\midrule\endhead',
       r'\bottomrule\endfoot']
    for r in rows:
        t.append(' & '.join([tex(r['dataset']),f2(r['mean_reference_accuracy_percent']),
            f2(r['reference_challenge_score']),f2(r['chance_adjusted_challenge_sensitivity']),
            str(r['relative_challenge_rank']),r['optional_relative_third'],
            'Yes' if r['group_stable_across_reference_models'] else 'No',tex(r['literature_grade'])])+r' \\')
    t += [r'\end{longtable}}',
        r'\textbf{Result.} Chance normalization leaves the nine-unit ordering unchanged. Four units change group when using GPT-3.5 alone versus GPT-4 alone: Anatomy, College Medicine, Clinical Knowledge and Medical Genetics. This is a model-panel sensitivity check, not a confidence interval. No tied accuracy crosses a third boundary.',
        r'\textbf{Published labels remain separate.} Medmarks [W1] describes MedQA and MedMCQA as moderate; Oh et al. [W2] label PubMedQA Easy, five-option MedQA and MedBullets Intermediate, and text MedXpertQA Difficult. The current ST041 ranking uses four-option MedQA and a different model panel, so its relative Higher group can coexist with those source-specific labels. No external grade was established for the six MMLU subjects in this search.',
        r'\textbf{Gain analysis.} The raw score and gain share baseline accuracy. The companion held-out-reference CSV assigns one model\textquotesingle s difficulty ranking to the other model\textquotesingle s gains. This removes their literal shared-baseline term but does not eliminate model correlation, topic, format or sampling confounding.',
        r'\clearpage\section*{Additional papers supporting whole-dataset comparison}',
        r'\begin{description}']
    for r in EVIDENCE:
        t.append(r'\item['+r['ref_id']+'] '+tex(f"{r['authors']} ({r['year']}). ")+r'\emph{'+tex(r['title'])+'}. '+tex(r['location'])+'. '+tex(r['support'])+' '+tex(r['limitation'])+r' \href{'+r['url'].replace('#',r'\#')+r'}{Paper}.')
    t += [r'\end{description}',
          r'\textbf{Decision.} Retain the continuous reference-model challenge score as the primary dataset-level measure. Keep relative thirds as exploratory display groups and source-specific published grades as a separate annotation. A shared calibration with broader independent model coverage would be needed for a stronger cross-dataset latent difficulty scale.',
          r'\textbf{Files.} Reassessment and held-out-reference CSVs, the literature evidence table, method notes and bibliographic records are saved in the tables folder. See the README for filenames.']
    (OUT/'dataset_reassessment.tex').write_text('\n'.join(s+r'\par' if s.startswith(r'\textbf') else s for s in t),encoding='utf-8')
    manifest=dict(source=str(SOURCE.relative_to(ROOT)),source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        dataset_units=9,reference_models=models,prompt='zero-shot-direct',
        primary='Continuous reference-model challenge, 100 minus mean baseline accuracy',
        third_policy='Original relative memberships retained for display; not universal grades',
        changed_thirds_between_models=changes,chance_adjustment_changes_order=False,
        gain_values_modified=False,external_medical_grades='Source-specific annotations; not blindly transferred across question versions')
    (OUT/'dataset_reassessment_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    return rows


if __name__=='__main__':
    build()
    print('Reassessed nine dataset units; four change third between reference models; chance adjustment preserves ordering.')
