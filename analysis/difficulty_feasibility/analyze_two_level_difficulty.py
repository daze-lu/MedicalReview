"""Explore the user's two-level difficulty rule without changing primary outputs.

python analysis/difficulty_feasibility/analyze_two_level_difficulty.py
"""
from __future__ import annotations

import csv
import json
import statistics
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"analysis/difficulty_feasibility/medagentboard_alignment"
OUT=ROOT/"analysis/outputs/difficulty_two_level"


def read_csv(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path,rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,list(rows[0]));writer.writeheader();writer.writerows(rows)


def norm(text):
    return " ".join(unicodedata.normalize("NFKC",str(text)).split()).casefold()


def sample_analysis():
    strata={r["qid"]:r for r in read_csv(BASE/"medqa_difficulty_stratification.csv")}
    items={int(x["item_id"]):x for x in
           (json.loads(s) for s in (BASE/"medqa_test_items.jsonl").read_text(encoding="utf-8").splitlines())}
    assert len(strata)==1273 and len(items)==1273
    methods=["SingleLLM_zero_shot","SingleLLM_cot_sc","ColaCare","MDAgents","MedAgent","ReConcile"]
    records={}
    checked=0
    for method in methods:
        records[method]={}
        folder=BASE/"MedAgentBoard_logs/MedAgentBoard/logs/medqa/MedQA/multiple_choice"/method
        for path in sorted(folder.glob("*-result.json")):
            r=json.loads(path.read_text(encoding="utf-8"))
            qid=r["qid"]
            assert qid in strata and qid not in records[method]
            item=items[int(strata[qid]["item_id"])]
            assert norm(r["question"])==norm(item["question"]),(method,qid,"question")
            assert {k:norm(v) for k,v in r["options"].items()}=={k:norm(v) for k,v in item["options"].items()},(method,qid,"options")
            assert norm(r["options"][r["ground_truth"]])==norm(item["answer"]),(method,qid,"gold")
            pred=str(r.get("predicted_answer","")).strip()
            records[method][qid]=dict(tier=strata[qid]["difficulty_tier"],gold=r["ground_truth"],
                correct=int(pred==r["ground_truth"]),invalid=pred not in r["options"])
            checked+=1
    output=[]
    for method in methods[2:]:
        for baseline in methods[:2]:
            shared=sorted(set(records[method])&set(records[baseline]))
            assert shared and all(records[method][q]["gold"]==records[baseline][q]["gold"] for q in shared)
            for tier in ["easy","medium","hard"]:
                ids=[q for q in shared if records[method][q]["tier"]==tier]
                assert ids
                ma=100*statistics.mean(records[method][q]["correct"] for q in ids)
                ba=100*statistics.mean(records[baseline][q]["correct"] for q in ids)
                output.append(dict(study_id="ST063",method=method,baseline=baseline,tier=tier,
                    paired_items=len(ids),mas_accuracy_percent=ma,baseline_accuracy_percent=ba,
                    paired_gain_pp=ma-ba,invalid_mas_outputs=sum(records[method][q]["invalid"] for q in ids),
                    method_missing_from_reference_set=len(set(records[baseline])-set(records[method])),
                ))
    write_csv(OUT/"sample_level_paired_results.csv",output)
    tier_ranges={tier:dict(n=sum(r["difficulty_tier"]==tier for r in strata.values()),
                         min_b=min(float(r["b_mean"]) for r in strata.values() if r["difficulty_tier"]==tier),
                         max_b=max(float(r["b_mean"]) for r in strata.values() if r["difficulty_tier"]==tier))
                 for tier in ["easy","medium","hard"]}
    assert tier_ranges["easy"]["max_b"]<tier_ranges["medium"]["min_b"]
    assert tier_ranges["medium"]["max_b"]<tier_ranges["hard"]["min_b"]
    return output,dict(records_identity_checked=checked,tiers=tier_ranges,
        sources=[str((BASE/"medqa_difficulty_stratification.csv").relative_to(ROOT)),
                 str((BASE/"medqa_test_items.jsonl").relative_to(ROOT)),
                 "analysis/difficulty_feasibility/medqa_external_irt_provenance.json"],
        status="Exploratory; item identity checked, calibration-panel independence and difficulty validity not established",
        missing_rule="Common-item analysis; invalid present predictions counted incorrect; absent logs not silently treated as observed results")


def dataset_analysis():
    source=ROOT/"extraction/v2/reconciled/ST041.csv"
    selected=[r for r in read_csv(source) if r["comparison_type"]=="A"
              and r["baseline_config"]=="zero-shot-direct"
              and r["condition_id"]=="main" and r["arm_id"]=="medagents"
              and r["backbone_id"] in ["gpt-3.5","gpt-4"]]
    assert len(selected)==18
    grouped=defaultdict(list)
    raw=[]
    for r in selected:
        assert abs(float(r["acc_mas"])-float(r["acc_baseline"])-float(r["delta_acc"]))<1e-8
        grouped[r["benchmark"]].append(r)
        raw.append(dict(study_id="ST041",dataset=r["benchmark"],evaluation_group=r["eg_id"],
            reference_model=r["backbone_id"],reference_prompt=r["baseline_config"],
            reference_accuracy_percent=float(r["acc_baseline"]),mas_accuracy_percent=float(r["acc_mas"]),
            gain_pp=float(r["delta_acc"]),source_location=r["acc_location"],
            review_tier="secondary" if r["benchmark"]=="pubmedqa" else "primary"))
    assert len(grouped)==9
    output=[]
    for name,rows in grouped.items():
        assert len(rows)==2 and {r["backbone_id"] for r in rows}=={"gpt-3.5","gpt-4"}
        ba=statistics.mean(float(r["acc_baseline"]) for r in rows)
        ma=statistics.mean(float(r["acc_mas"]) for r in rows)
        output.append(dict(study_id="ST041",dataset=name,reference_models="gpt-3.5;gpt-4",
            reference_prompt="zero-shot-direct",mean_reference_accuracy_percent=ba,
            difficulty_score_100_minus_accuracy=100-ba,mean_mas_accuracy_percent=ma,
            mean_gain_pp=ma-ba,reference_model_count=2,
            review_tier="secondary" if name=="pubmedqa" else "primary"))
    output.sort(key=lambda r:r["mean_reference_accuracy_percent"])
    for i,row in enumerate(output):
        row["relative_rank_hardest_first"]=i+1
        row["relative_difficulty_third"]=["harder","middle","easier"][i//3]
    summaries=[]
    for tier in ["harder","middle","easier"]:
        rows=[r for r in output if r["relative_difficulty_third"]==tier]
        summaries.append(dict(study_id="ST041",relative_difficulty_third=tier,dataset_count=len(rows),
            datasets=";".join(r["dataset"] for r in rows),
            mean_reference_accuracy_percent=statistics.mean(r["mean_reference_accuracy_percent"] for r in rows),
            mean_mas_accuracy_percent=statistics.mean(r["mean_mas_accuracy_percent"] for r in rows),
            mean_gain_pp=statistics.mean(r["mean_gain_pp"] for r in rows)))
    # A cross-model sensitivity separates the reference accuracy from the baseline subtracted in the gain.
    cross=[]
    for reference,evaluated in [("gpt-3.5","gpt-4"),("gpt-4","gpt-3.5")]:
        ordered=sorted(grouped,key=lambda name:float(next(r for r in grouped[name] if r["backbone_id"]==reference)["acc_baseline"]))
        for index,name in enumerate(ordered):
            r=next(r for r in grouped[name] if r["backbone_id"]==evaluated)
            ref=next(q for q in grouped[name] if q["backbone_id"]==reference)
            cross.append(dict(study_id="ST041",reference_model=reference,evaluated_model=evaluated,
                dataset=name,reference_accuracy_percent=float(ref["acc_baseline"]),
                relative_difficulty_third=["harder","middle","easier"][index//3],
                evaluated_mas_gain_pp=float(r["delta_acc"])))
    write_csv(OUT/"dataset_level_source_rows.csv",raw)
    write_csv(OUT/"dataset_level_rankings.csv",output)
    write_csv(OUT/"dataset_level_thirds.csv",summaries)
    write_csv(OUT/"dataset_cross_model_sensitivity.csv",cross)
    return output,summaries,cross


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    samples,audit=sample_analysis()
    datasets,summaries,cross=dataset_analysis()
    (OUT/"audit.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
    lines=["# Exploratory analysis of the two-level difficulty definition","",
      "No manuscript, protocol, formal extraction, primary estimate or existing analysis output was changed.","",
      "## Operational definition","",
      "At sample level, use existing item labels or item-difficulty IRT scores. The present calculation "
      "uses the existing external MedQA IRT terciles; it does not establish their calibration validity or independence.","",
      "At dataset level, average single-agent reference accuracy across a fixed common reference-model "
      "panel under the same prompting configuration. Define difficulty = 100 minus average reference "
      "accuracy: lower accuracy means harder, higher accuracy means easier. Each benchmark version, "
      "split and sampled set must remain identified. Do not mix changing model panels across datasets "
      "or use MAS accuracy itself to define the difficulty groups.","",
      "The nine-dataset example uses ST041, a common panel of GPT-3.5 and GPT-4, zero-shot-direct "
      "references, equal model weights, and the same reported MedAgents system. Whole benchmark "
      "evaluations are ranked; each named MMLU subject is a separate evaluation unit. PubMedQA is "
      "secondary-tier in this review and is included here as an explicitly exploratory example. "
      "The paper reports subsampling, so these ranks describe its evaluated item sets, not all "
      "possible versions of each benchmark. Harder/middle/easier are relative thirds of these nine "
      "units, not validated absolute difficulty labels. This choice was made after prior results "
      "were available and is exploratory.","",
      "## Sample-level results: ST063 MedAgentBoard","",
      "All retained question stems, options and gold answers were checked against the IRT-linked "
      f"item file ({audit['records_identity_checked']} log records). Common items are used separately "
      "for each system-baseline pair. Invalid predictions present in the logs count as wrong; "
      "ReConcile has 17 absent logs, so its available-case estimate cannot be treated as a full "
      "200-item evaluation. The fixed strong reference is CoT plus self-consistency, not a winner "
      "chosen separately within each tier.","",
      "### Against the fixed zero-shot reference","",
      "| System | Paired items easy / medium / hard | Gain easy (pp) | Gain medium (pp) | Gain hard (pp) |","|---|---|---:|---:|---:|"]
    for method in ["ColaCare","MDAgents","MedAgent","ReConcile"]:
        rows=[r for r in samples if r["method"]==method and r["baseline"]=="SingleLLM_zero_shot"]
        lines.append(f"| {method} | {' / '.join(str(r['paired_items']) for r in rows)} | "+" | ".join(f"{r['paired_gain_pp']:+.2f}" for r in rows)+" |")
    lines += ["","The largest observed gains against zero-shot are on the medium tier for each "
              "of these configurations. This is a descriptive result in one study's released log sample.","",
              "### Against the fixed CoT plus self-consistency reference","",
              "| System | Paired items easy / medium / hard | Gain easy (pp) | Gain medium (pp) | Gain hard (pp) |","|---|---|---:|---:|---:|"]
    for method in ["ColaCare","MDAgents","MedAgent","ReConcile"]:
        rows=[r for r in samples if r["method"]==method and r["baseline"]=="SingleLLM_cot_sc"]
        lines.append(f"| {method} | {' / '.join(str(r['paired_items']) for r in rows)} | "+" | ".join(f"{r['paired_gain_pp']:+.2f}" for r in rows)+" |")
    lines += ["","These systems have lower relative accuracy on hard items than on easy items "
              "against this fixed strong reference in this log sample. The result is comparator-dependent: "
              "the CSV also reports zero-shot comparisons. It is not evidence of universal mechanism "
              "superiority, validated difficulty calibration, equal inference budgets, or clinical benefit.","",
              "## Dataset-level rankings: ST041 MedAgents","",
              "| Relative rank (hardest first) | Dataset | Mean reference accuracy (%) | Mean MAS accuracy (%) | Gain (pp) | Relative third |",
              "|---:|---|---:|---:|---:|---|"]
    for r in datasets:
        lines.append(f"| {r['relative_rank_hardest_first']} | {r['dataset']} | {r['mean_reference_accuracy_percent']:.2f} | {r['mean_mas_accuracy_percent']:.2f} | {r['mean_gain_pp']:+.2f} | {r['relative_difficulty_third']} |")
    lines += ["","| Relative third | Dataset units | Mean reference accuracy (%) | Mean MAS gain (pp) |","|---|---:|---:|---:|"]
    for r in summaries:
        lines.append(f"| {r['relative_difficulty_third']} | {r['dataset_count']} | {r['mean_reference_accuracy_percent']:.2f} | {r['mean_gain_pp']:+.2f} |")
    lines += ["","The harder third has larger gains than the easier third in this example, "
              "but the pattern is not monotonic across thirds. This is a comparison across datasets "
              "in one study, not a causal effect of difficulty or a meta-analytic result. Topic, option "
              "count, sampling, and framework settings can also differ. Raw accuracy is not "
              "chance-normalized, so different option counts further limit interpretation.","",
              "The reference average and reported gain share baseline accuracy algebraically. "
              "Consequently, their association can be partly mechanical. A separate-reference "
              "sensitivity ranks with one model and evaluates gains with the other model:","",
              "| Difficulty reference | Evaluated model | Harder-third gain (pp) | Easier-third gain (pp) |","|---|---|---:|---:|"]
    for ref,ev in [("gpt-3.5","gpt-4"),("gpt-4","gpt-3.5")]:
        rows=[r for r in cross if r['reference_model']==ref]
        h=statistics.mean(r['evaluated_mas_gain_pp'] for r in rows if r['relative_difficulty_third']=='harder')
        e=statistics.mean(r['evaluated_mas_gain_pp'] for r in rows if r['relative_difficulty_third']=='easier')
        lines.append(f"| {ref} | {ev} | {h:+.2f} | {e:+.2f} |")
    lines += ["","The two levels answer different questions and must not be pooled: item-level "
              "strata within MedQA do not identify differences between whole benchmarks. The external "
              "IRT calibration remains a limitation. Difficulty-specific cost-effectiveness has not "
              "been established by these calculations.","",
              "## Sources and reproducibility","",
              "- ST041 / R01838: MedAgents, Table 2; extraction/v2/reconciled/ST041.csv.",
              "- ST063: MedAgentBoard released MedQA logs; medagentboard_alignment/MedAgentBoard_logs/.",
              "- External MedQA IRT score provenance: medqa_external_irt_provenance.json; item-level "
              "strata: medagentboard_alignment/medqa_difficulty_stratification.csv.",
              "- Re-run: python analysis/difficulty_feasibility/analyze_two_level_difficulty.py."]
    (OUT/"results.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print('Identity-checked log records:',audit['records_identity_checked'])
    for r in summaries:print(r)
    for r in samples:
        if r['baseline']=='SingleLLM_cot_sc':print(r['method'],r['tier'],r['paired_items'],round(r['paired_gain_pp'],2))
    print(OUT/'results.md')


if __name__=='__main__':
    main()
