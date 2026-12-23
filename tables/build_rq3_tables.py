"""Build the detailed RQ3 tables and compile the standalone LaTeX document.

Run from any directory: python tables/build_rq3_tables.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import statistics
import subprocess
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from reassess_dataset_difficulty import build as reassess_dataset_difficulty

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
MODEL_SOURCE = ROOT / 'analysis/outputs/difficulty_model_framework'
TWO_LEVEL = ROOT / 'analysis/outputs/difficulty_two_level'
MAPPING_SOURCE = ROOT / 'analysis/outputs/difficulty_mechanism_clusters/study_specific_mechanism_mapping.csv'
ARMS = {'ColaCare':'colacare', 'MedAgent':'medagents', 'MedAgents':'medagents',
        'MDAgents':'mdagents', 'ReConcile':'reconcile'}
MECHANISMS = {
    'm_debate':('D','debate'), 'm_role':('R','role division'),
    'm_verify':('V','verification / critique'), 'm_hier':('H','hierarchy'),
    'm_parallel':('P','parallel generation'), 'ctl_adaptive':('A','adaptive routing'),
    'm_hetero':('G','heterogeneous models'), 'm_selfrefine':('S','self-refinement'),
    'm_early_stop':('E','early stopping'), 'm_rag':('T','external retrieval'),
}
DATASETS = {'medqa':'MedQA','medmcqa':'MedMCQA','pubmedqa':'PubMedQA',
    'anatomy':'MMLU Anatomy','clinical_knowledge':'MMLU Clinical Knowledge',
    'college_medicine':'MMLU College Medicine','medical_genetics':'MMLU Medical Genetics',
    'professional_medicine':'MMLU Professional Medicine','college_biology':'MMLU College Biology'}
MODELS = {'gpt-3.5':'GPT-3.5','gpt-4':'GPT-4','gpt-4o':'GPT-4o',
          'gpt-4o-mini':'GPT-4o-mini','o1-mini':'o1-mini','o3-mini':'o3-mini',
          'DeepSeek-V3':'DeepSeek-V3'}


def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def number(value, signed=False):
    if value is None or value == '':
        return '--'
    d=Decimal(str(round(float(value),10))).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
    if d == 0:
        d=abs(d)
    return f'{d:+.2f}' if signed else f'{d:.2f}'


def tex(value):
    replacements={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$',
                  '#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(replacements.get(c,c) for c in str(value))


def cell(*lines):
    return r'\makecell[l]{'+r'\\'.join(tex(x) for x in lines)+ '}'


def load_rows():
    mapping=defaultdict(dict)
    for r in read_csv(MAPPING_SOURCE):
        mapping[r['study_id'],r['arm_id']][r['flag']]=r['status']
    result=[]
    source_paths=[MAPPING_SOURCE]
    def codes(study,framework):
        flags=mapping[study,ARMS[framework]]
        positive=[(code,label) for flag,(code,label) in MECHANISMS.items() if flags[flag]=='true']
        short='; '.join(code for code,_ in positive)
        full='; '.join(label for _,label in positive)
        if flags['m_rag']=='unclear':
            short+='; T?'; full+='; external retrieval activation unclear'
        return short,full

    def append(r):
        short,full=codes(r['work_id'],r['framework'])
        r['mechanism_codes']=short; r['mechanism_types']=full
        r.setdefault('dataset_reference_accuracy_percent','')
        r.setdefault('dataset_reference_challenge_score','')
        r.setdefault('dataset_group_use','')
        if r['single_model_baseline_acc_percent'] is not None:
            assert abs(r['multi_agent_acc_percent']-r['single_model_baseline_acc_percent']-r['gain_pp'])<1e-8
        else:
            assert r['multi_agent_acc_percent'] is None and r['gain_pp'] is None and r['paired_items']==0
        result.append(r)

    rank={r['dataset_id']:r for r in read_csv(OUT/'dataset_difficulty_reassessment.csv')}
    path=TWO_LEVEL/'dataset_level_source_rows.csv';source_paths.extend([path,OUT/'dataset_difficulty_reassessment.csv'])
    for r in read_csv(path):
        append(dict(work_id='ST041',model_name=MODELS[r['reference_model']],
            single_model_baseline_name=MODELS[r['reference_model']],framework='MedAgents',
            dataset=DATASETS[r['dataset']],difficulty_level=rank[r['dataset']]['optional_relative_third'].lower()+' reference challenge',
            difficulty_unit='whole dataset evaluation',paired_items='',baseline_prompt='zero-shot-direct',
            single_model_baseline_acc_percent=float(r['reference_accuracy_percent']),
            multi_agent_acc_percent=float(r['mas_accuracy_percent']),gain_pp=float(r['gain_pp']),
            same_model_comparison=True,run='reported aggregate',
            source_location=r['source_location'],source_file=str(path.relative_to(ROOT)),
            note='Reported aggregate. Continuous reference-model challenge is primary; thirds are optional display groups. Published qualitative labels remain separate. Paired item counts not revalidated.',
            dataset_reference_accuracy_percent=float(rank[r['dataset']]['mean_reference_accuracy_percent']),
            dataset_reference_challenge_score=float(rank[r['dataset']]['reference_challenge_score']),
            dataset_group_use='Optional relative display group; not intrinsic medical difficulty'))
    path=MODEL_SOURCE/'st063_item_level_with_models.csv';source_paths.append(path)
    for r in read_csv(path):
        mixed=r['framework']=='ReConcile'
        append(dict(work_id='ST063',model_name='DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max' if mixed else 'DeepSeek-V3',
            single_model_baseline_name='DeepSeek-V3',framework=r['framework'],dataset='MedQA',
            difficulty_level=r['tier'],difficulty_unit='question (external IRT)',paired_items=int(r['paired_items']),
            baseline_prompt='zero-shot' if r['baseline']=='SingleLLM_zero_shot' else 'CoT + self-consistency',
            single_model_baseline_acc_percent=float(r['baseline_accuracy_percent']),
            multi_agent_acc_percent=float(r['mas_accuracy_percent']),gain_pp=float(r['gain_pp']),
            same_model_comparison=not mixed,run='released log evaluation',
            source_location=f"Released MedQA logs; {r['framework']} and {r['baseline']}; exact item alignment",
            source_file=str(path.relative_to(ROOT)),
            note='Mixed-model MAS versus DeepSeek-only baseline; 17/200 logs absent; available-case analysis.' if mixed else 'Paper backbone is DeepSeek-V3-0324; run alias deepseek-v3-ark is not independently snapshot-pinned.'))
    path=MODEL_SOURCE/'st065_same_run_paired_gains.csv';source_paths.append(path)
    for r in read_csv(path):
        append(dict(work_id='ST065',model_name=MODELS[r['model']],single_model_baseline_name=MODELS[r['model']],
            framework=r['framework'],dataset='MedQA',difficulty_level=r['tier'],
            difficulty_unit='question (transferred external IRT)',paired_items=int(r['paired_items']),baseline_prompt='zero-shot',
            single_model_baseline_acc_percent=float(r['baseline_accuracy_percent']) if r['baseline_accuracy_percent'] else None,
            multi_agent_acc_percent=float(r['mas_accuracy_percent']) if r['mas_accuracy_percent'] else None,
            gain_pp=float(r['gain_pp']) if r['gain_pp'] else None,
            same_model_comparison=True,run='run-0, test-hard',
            source_location='Public same-model run-0 test-hard predictions; common questions, options and gold',
            source_file=str(path.relative_to(ROOT)),
            note='No easy items; medium n=7, hard n=93. External five-option IRT transferred to four-option versions; unvalidated. DeepSeek structural tags inherit same-arm extraction mapping.' if r['model']=='DeepSeek-V3' else 'No easy items; medium n=7, hard n=93. External five-option IRT transferred to four-option versions; unvalidated.'))
    assert len(result)==72
    return result,source_paths


def make_means(rows):
    groups=defaultdict(list)
    for r in rows:
        if r['work_id']=='ST063' and r['same_model_comparison']:
            groups[r['work_id'],r['model_name'],r['baseline_prompt'],r['difficulty_level']].append(r)
        elif r['work_id']=='ST065':
            groups[r['work_id'],r['model_name'],r['baseline_prompt'],r['difficulty_level']].append(r)
    out=[]
    for (work,model,baseline,tier),rs in groups.items():
        valid=[r for r in rs if r['gain_pp'] is not None]
        expected=3 if work=='ST063' else 2
        assert len(rs)==expected
        ba=statistics.mean(r['single_model_baseline_acc_percent'] for r in valid) if valid else None
        ma=statistics.mean(r['multi_agent_acc_percent'] for r in valid) if valid else None
        gain=statistics.mean(r['gain_pp'] for r in valid) if valid else None
        assert not valid or abs(ma-ba-gain)<1e-8
        out.append(dict(work_id=work,model_name=model,baseline_prompt=baseline,difficulty_level=tier,
            evaluated_frameworks=len(valid),planned_frameworks=expected,
            frameworks='; '.join(r['framework'] for r in rs),mean_single_model_acc_percent=ba,
            mean_multi_agent_acc_percent=ma,mean_gain_pp=gain,
            mechanism_types='debate; role division; verification; hierarchy; parallel generation',
            note='Equal-framework arithmetic mean; overlapping mechanisms form one shared cohort; no cross-study or cross-model pooling.'))
    assert len(out)==21
    return out


def longtable(caption, headers, widths, body, label):
    spec=''.join(r'>{\raggedright\arraybackslash}p{'+str(w)+'mm}' for w in widths)
    header=' & '.join(headers)+r' \\'
    n=len(headers)
    return '\n'.join([
        r'{\small\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.18}',
        r'\begin{longtable}{@{}'+spec+r'@{}}',
        r'\caption{'+caption+r'}\label{'+label+r'}\\',
        r'\toprule',header,r'\midrule',r'\endfirsthead',
        r'\multicolumn{'+str(n)+r'}{l}{\small\textit{Table \thetable\ continued}}\\',
        r'\toprule',header,r'\midrule',r'\endhead',
        r'\midrule\multicolumn{'+str(n)+r'}{r}{\footnotesize Continued on next page}\\',r'\endfoot',
        r'\bottomrule',r'\endlastfoot',*body,r'\end{longtable}',r'}'])


def detail_table(rows,caption,label):
    body=[]
    for r in rows:
        model=cell('DeepSeek-V3 +','Qwen-Max-Latest +','Qwen-VL-Max') if not r['same_model_comparison'] else tex(r['model_name'])
        work=tex(r['work_id'])+(r'$^{*}$' if not r['same_model_comparison'] else '')
        difficulty=r['difficulty_level'].capitalize()
        if r['difficulty_unit']=='whole dataset evaluation':
            difficulty=r['difficulty_level'].split()[0].capitalize()+' (relative)'
        data=cell('MMLU Professional','Medicine',difficulty) if r['dataset']=='MMLU Professional Medicine' else cell(r['dataset'],difficulty)
        n=str(r['paired_items']) if r['paired_items']!='' else '--'
        values=[work,model,tex(r['framework']),data,n,
            number(r['single_model_baseline_acc_percent']),number(r['multi_agent_acc_percent']),
            number(r['gain_pp'],True),tex(r['mechanism_codes'])]
        body.append(' & '.join(values)+r' \\')
    return longtable(caption,
        [cell('Work ID'),cell('Model name','(MAS)'),cell('Multi-agent','framework'),cell('Dataset /','difficulty'),
         cell('Paired','items'),cell('Single-model','baseline acc.','(%)'),
         cell('Multi-agent','acc. (%)'),cell('Gain','(pp)'),cell('Mechanism','type(s)')],
        [14,32,25,42,14,26,23,17,42],body,label)


def build_tex(rows,means):
    # Percent signs in generated header cells are escaped exactly once.
    sections=[r'''\documentclass[10pt,a4paper,landscape]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,microtype,booktabs,longtable,array,makecell}
\usepackage[left=12mm,right=12mm,top=18mm,bottom=14mm,headsep=3mm,footskip=7mm]{geometry}
\usepackage{amsmath,xcolor}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small Medical multi-agent review: detailed RQ3 evidence}
\fancyhead[R]{\small ST041 / ST063 / ST065}\fancyfoot[C]{\thepage}
\setlength{\headheight}{13pt}\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\setlength{\LTleft}{0pt}\setlength{\LTright}{\fill}
\setlength{\LTpre}{4pt}\setlength{\LTpost}{5pt}
\newcommand{\mechanismkey}{{\footnotesize\textbf{Mechanism key:} D = debate; R = role division; V = verification/critique; H = hierarchy; P = parallel generation; A = adaptive routing; G = heterogeneous models; S = self-refinement; E = early stopping; T = external retrieval. T? = retrieval activation unclear. Labels overlap.\par}}
\begin{document}
{\Large\bfseries Detailed accuracy tables by work, model, framework and difficulty}\par
Accuracies are percentages. Gain is multi-agent accuracy minus the specified single-model baseline, in percentage points (pp), calculated before rounding.
Tables 1--4 contain individual framework results; Table 5 contains arithmetic means. Missing strata are shown as ``--'', not zero.
The item-level results are exploratory reconstructions from released predictions, not author-published difficulty-stratified estimates.
\mechanismkey
\section*{ST041: MedAgents -- whole-dataset difficulty}
\textbf{Baseline:} zero-shot-direct using the same model as the multi-agent framework.
The primary challenge score is 100 minus the mean GPT-3.5/GPT-4 baseline accuracy. Higher scores mean greater challenge for this reference panel.
Higher/Middle/Lower labels are optional relative thirds of the nine evaluations, not intrinsic medical grades or question strata. Reassessment and supporting papers follow the main tables. Paired item counts were not revalidated.
''']
    st041=[r for r in rows if r['work_id']=='ST041']
    sections.append(detail_table(st041,'ST041: reported framework accuracies by model and dataset-level difficulty.','tab:st041'))
    sections.append(r'\footnotesize Source: MedAgents, Table 2. Each MMLU subject is a separate unit. PubMedQA is secondary-tier in this review. The ranks describe the reported evaluated subsets; topic, format and option count remain confounded. Baseline accuracy also enters the gain, producing algebraic coupling.\normalsize')
    for baseline,tag,title in [('zero-shot','zs','zero-shot baseline'),('CoT + self-consistency','sc','CoT plus self-consistency baseline')]:
        sections.append(r'\clearpage\section*{ST063: MedAgentBoard -- '+title+r'}')
        sections.append(r'\textbf{Baseline model:} DeepSeek-V3 for every row. The homogeneous systems use DeepSeek-V3 (paper: 0324; run alias: deepseek-v3-ark; exact snapshot equivalence is not independently pinned).')
        sections.append(r'\textbf{Difficulty:} fixed external IRT thirds defined on all 1,273 five-option MedQA items: easy 425, medium 424, hard 424. Higher item-difficulty scores mean harder questions. Apply these labels to the released study subset; do not re-rank within the subset. Calibration validity and independence remain unestablished.')
        sections.append(r'\mechanismkey')
        rr=[r for r in rows if r['work_id']=='ST063' and r['baseline_prompt']==baseline]
        sections.append(detail_table(rr,'ST063: framework-specific accuracy by question difficulty; '+title+'.','tab:st063-'+tag))
        sections.append(r'\footnotesize $^{*}$ReConcile: mixed-model team versus DeepSeek-only baseline; 183/200 logs available. Invalid predictions count as wrong. T? = unclear retrieval. See source notes.\normalsize')
    sections.append(r'''\clearpage\section*{ST065: MedicalAgentsBench -- same-model zero-shot baseline}
\textbf{Evaluation:} run-0 only, MedQA test-hard, same model and identical paired questions, options and gold within each comparison.
\textbf{Difficulty:} external IRT strata transferred from five-option MedQA to four-option versions after stem, retained-option and gold-answer-text matching. This transfer is not validated. There are no easy items, seven medium items and 93 hard items per framework. A single medium item changes accuracy by 14.29 pp.
\mechanismkey
''')
    rr=[r for r in rows if r['work_id']=='ST065']
    sections.append(detail_table(rr,'ST065: framework-specific accuracy by backbone model and question difficulty.','tab:st065'))
    sections.append(r'\footnotesize Invalid predictions are retained as incorrect. These are single-run descriptive results; no repeated-run or equal-cost claim is made. MDAgents here is a fixed-role reimplementation, not adaptive routing. DeepSeek-V3 extends the extracted model coverage using raw results; its structural labels inherit the same-framework coding for four other models.\normalsize')
    sections.append(r'''\clearpage\section*{Arithmetic means across frameworks}
Each cell gives equal weight to each available framework within one work, model, baseline and difficulty stratum.
The shared cohort contains debate, role division, verification, hierarchy and parallel generation; reporting it once avoids repeating the same observations under five mechanism labels.
ST063 averages ColaCare, MedAgent and MDAgents; ST065 averages MedAgents and MDAgents. Frameworks share questions and baselines, so these are descriptive means, not independent studies or isolated mechanism effects.
\textbf{Baselines:} ZS = zero-shot; SC = CoT plus self-consistency. $K$ is the number of frameworks contributing observed results (zero for empty easy strata).
''')
    body=[]
    for r in means:
        values=[tex(r['work_id']),tex(r['model_name']),'ZS' if r['baseline_prompt']=='zero-shot' else 'SC',
                str(r['evaluated_frameworks']),tex(r['difficulty_level'].capitalize()),
                number(r['mean_single_model_acc_percent']),number(r['mean_multi_agent_acc_percent']),
                number(r['mean_gain_pp'],True),'D; R; V; H; P']
        body.append(' & '.join(values)+r' \\')
    sections.append(longtable('Equal-framework mean accuracies and mean gains; model and baseline remain separate.',
        [cell('Work ID'),cell('Model name'),cell('Baseline'),cell('$K$'),cell('MedQA','difficulty'),
         cell('Mean single-model','acc. (%)'),cell('Mean multi-agent','acc. (%)'),cell('Mean gain','(pp)'),cell('Mechanism','type(s)')],
        [16,37,22,10,28,34,32,25,35],body,'tab:means'))
    sections.append(r'\mechanismkey')
    sections.append(r'''\clearpage\section*{Work identifiers, sources and interpretation}
\begin{description}
\item[ST041 / R01838] Tang et al. \emph{MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning}. Findings of ACL, 2024. Table 2. \href{https://doi.org/10.18653/v1/2024.findings-acl.33}{doi:10.18653/v1/2024.findings-acl.33}.
\item[ST063 / R02423] Zhu et al. \emph{MedAgentBoard: Benchmarking Multi-Agent Collaboration with Conventional Methods for Diverse Medical Tasks}. NeurIPS, 2025. Released MedQA logs and Table 3 model note. \href{https://github.com/yhzhu99/MedAgentBoard}{Project repository}; \href{https://zenodo.org/records/22299495}{released logs}. Mechanisms are coded for this study's implementation.
\item[ST065 / R02457] Shao et al. \emph{MedicalAgentsBench for complex medical reasoning: Comparing internalized reasoning models versus externalized agent-based frameworks}. Patterns, 2026. \href{https://doi.org/10.1016/j.patter.2026.101610}{Published article}. Raw predictions pinned to repository commit \texttt{2e0ee9574852}; \href{https://github.com/gersteinlab/MedicalAgentsBench/tree/2e0ee95748523e02d15051f9fbe2961538afdd92/output/run-0/medqa}{run-0 MedQA predictions}.
\end{description}
\textbf{External question difficulty.} ASTRAL-Group, \emph{Your Benchmark Is an Empirical Measure Over Difficulty}, MedQA difficulty artifact, commit \texttt{e1e53274e649}. \href{https://github.com/ASTRAL-Group/benchmark-difficulty-measure/tree/e1e53274e64974530f72196e5f151a4696efae35/data/benchmarks/MedQA}{Artifact directory}. The score is IRT item difficulty ($b$), not model ability ($\theta$). Original full-MedQA thirds are fixed before applying them to each study subset. The scores are external proxies; calibration-panel independence and validity remain limitations.

\textbf{Mechanism interpretation.} A framework may contain several mechanisms. Its accuracy gain is repeated under multiple labels in a mechanism-based analysis; that does not identify the contribution of each component. No confirmed retrieval-positive framework with usable reconstructed item strata is available in these inputs. Context sharing and memory are not external retrieval.

\textbf{ST063 log details.} ReConcile uses DeepSeek-V3 + Qwen-Max-Latest + Qwen-VL-Max versus a DeepSeek-only baseline, with 17 absent logs; results use the available common questions in each framework/baseline pair. Present invalid predictions count as incorrect. ColaCare retrieval activation is unclear. MedAgent is the released log name. Exact stems, all five options and gold were checked in the preceding reconstruction.

\textbf{Row-level evidence.} The companion CSV records full model and baseline names, framework, dataset, difficulty, paired counts, accuracies, gain, full mechanism names, matching status, run, source locator and limitations. The CSV and LaTeX are generated from the same rows. The manuscript and formal review extraction are unchanged.

\textbf{Rebuild.} From the project root, run \texttt{python tables/build\_rq3\_tables.py}. LaTeX is compiled twice in this folder. The build manifest records source hashes and row counts.
\clearpage\section*{Difficulty classification: criteria and supporting papers}
\textbf{Question-level criterion.} Use external MedQA IRT item difficulty $b_i$ (larger means harder), then assign the lowest, middle and highest thirds of all 1,273 items to easy (425), medium (424) and hard (424). These assignments stay fixed across study subsets. The observed score ranges are $[-2.402598,-0.532489]$, $[-0.532263,0.210981]$ and $[0.211141,3.668593]$, respectively. Sun et al. [1] supply the underlying MedQA difficulty estimates; the three-way cut is this review's exploratory grouping.

\textbf{Dataset-level criterion.} For a fixed reference-model panel and prompting condition, define
\[
D_d=100-\frac{1}{M}\sum_{m=1}^{M}\mathrm{Accuracy}_{m,d}.
\]
For ST041, $M=2$: GPT-3.5 and GPT-4, both zero-shot-direct. The continuous score is primary. Optional thirds retain the original nine-unit memberships and are now named Higher, Middle and Lower reference challenge. This is a model-relative descriptive proxy, not a universal medical difficulty scale. Additional direct whole-dataset evidence and sensitivity checks follow.

\textbf{What the literature supports.} IRT item measurement is supported by [1,2,4], and quantile-based grouping of model success rates by [3]. The correct-response-rate interpretation has a medical-assessment foundation in [4]. None of these papers directly validates our specific two-model dataset ranking or prescribes our three cutoffs. Snell et al. [3] use five bins, not three. Different question formats and option counts, shared baseline terms in difficulty and gain, and the five-option to four-option transfer in ST065 remain limitations.

\begin{enumerate}
\item Sun Y, Yu N, Gong J, Shen J, Zhang H. \emph{Your Benchmark Is an Empirical Measure Over Difficulty}. 2026. arXiv:2610.29927. Section 3.1 and Appendix C.3 describe IRT estimation; Appendix C.1 includes MedQA. \href{https://arxiv.org/abs/2610.29927}{Paper}.
\item Ding M et al. \emph{Easy2Hard-Bench: Standardized Difficulty Labels for Profiling LLM Performance and Generalization}. NeurIPS 2024, Datasets and Benchmarks Track. Uses IRT and Glicko-2 for difficulty annotation; general methodological support. \href{https://proceedings.neurips.cc/paper_files/paper/2024/hash/4e6f22305275966513990f53cec908e0-Abstract-Datasets_and_Benchmarks_Track.html}{Paper and proceedings}.
\item Snell C, Lee J, Xu K, Kumar A. \emph{Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters}. 2024. arXiv:2408.03314. Section 3.2 uses question-level pass@1 estimated from 2,048 samples and five quantile bins. \href{https://arxiv.org/html/2408.03314v1\#S3.SS2}{Paper, Section 3.2}.
\item De Champlain AF. \emph{A primer on classical test theory and item response theory for assessments in medical education}. Medical Education. 2010;44(1):109--117. A medical-assessment basis for correct-response-rate and IRT difficulty measures. \href{https://doi.org/10.1111/j.1365-2923.2009.03425.x}{Published paper}.
\end{enumerate}
Full bibliographic records: \texttt{difficulty\_criteria\_references.bib}. Method notes and evidence boundaries: \texttt{difficulty\_criteria\_notes.md}. The references support the measurement approaches; the current reconstructed strata remain exploratory.
\end{document}
''')
    output='\n\n'.join(sections)
    appendix=(OUT/'dataset_reassessment.tex').read_text(encoding='utf-8')
    output=output.replace(r'\end{document}',appendix+'\n'+r'\end{document}')
    # Header helpers escape literal text; restore intended TeX math and percents.
    output=output.replace(r'\textbackslash{}\%',r'\%').replace(r'\$K\$',r'$K$')
    return output


def main():
    reassess_dataset_difficulty()
    rows,sources=load_rows();means=make_means(rows)
    write_csv(OUT/'rq3_detailed_results.csv',rows)
    write_csv(OUT/'rq3_mean_results.csv',means)
    tex_path=OUT/'rq3_detailed_results.tex'
    tex_path.write_text(build_tex(rows,means),encoding='utf-8')
    for pass_number in [1,2]:
        run=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',tex_path.name],
            cwd=OUT,capture_output=True,text=True,encoding='utf-8',errors='replace')
        (OUT/f'compile-pass-{pass_number}.txt').write_text(run.stdout+'\n'+run.stderr,encoding='utf-8')
        if run.returncode:
            print(run.stdout[-6500:]);raise SystemExit(run.returncode)
    manifest=dict(detail_rows=len(rows),mean_rows=len(means),
        detail_rows_by_work={s:sum(r['work_id']==s for r in rows) for s in ['ST041','ST063','ST065']},
        arithmetic_check='Every nonempty gain equals MAS accuracy minus baseline accuracy; mean differences agree with mean gains',
        sources=[dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sources],
        outputs=['rq3_detailed_results.tex','rq3_detailed_results.pdf','rq3_detailed_results.csv','rq3_mean_results.csv',
                 'difficulty_criteria_notes.md','difficulty_criteria_references.bib',
                 'dataset_difficulty_reassessment.csv','dataset_heldout_reference_sensitivity.csv',
                 'whole_dataset_difficulty_review.md','whole_dataset_literature_evidence.csv','whole_dataset_references.bib'],
        exploratory=True)
    (OUT/'build_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    (OUT/'README.md').write_text('# Detailed RQ3 tables\n\n'
        'Open `rq3_detailed_results.pdf` for the compiled tables. The standalone source is `rq3_detailed_results.tex`.\n\n'
        'The tables cover ST041 (18 dataset-level rows), ST063 (24 item-level rows across two fixed baselines), and ST065 (30 item-level rows, including 10 empty easy strata). There are 21 equal-framework mean rows. Mechanism abbreviations are defined in the PDF; full labels and source locators are in the CSVs.\n\n'
        'Rebuild from the project root with `python tables/build_rq3_tables.py`. The script compiles twice with pdflatex in this directory. Data validation and source hashes are recorded in `build_manifest.json`.\n\n'
        'Additional files: `dataset_difficulty_reassessment.csv`, `dataset_heldout_reference_sensitivity.csv`, `whole_dataset_literature_evidence.csv`, `whole_dataset_difficulty_review.md`, and `whole_dataset_references.bib`.\n\n'
        'Difficulty estimates are exploratory. Item- and dataset-level results are kept separate. Dataset-level challenge is continuous as the primary measure; Higher/Middle/Lower are optional relative display groups. The reassessment adds six relevant papers, chance-normalized and held-out-reference sensitivity files, and separate published qualitative grades. Four of nine units change third between reference models. Model mixtures, absent strata, baseline choice and transferred labels are identified explicitly. The manuscript and formal extraction are unchanged.\n',encoding='utf-8')
    print(json.dumps({k:manifest[k] for k in ['detail_rows','mean_rows','detail_rows_by_work']},indent=2))
    print(f'Compiled {OUT / "rq3_detailed_results.pdf"}')


if __name__=='__main__':
    main()
