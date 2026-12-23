#!/usr/bin/env python3
"""Correct the S6 comparator (acc_strongest_single_agent) in seven reconciled studies -- decision D-042.

Rule applied (D-042): the S6 comparator of a row is the most accurate single-agent result the study
reports for the same evaluation group, run on the model(s) the multi-agent arm uses (any member, for
a heterogeneous ensemble). Where the study reports no other single-agent result for those models, it
is the best of the row's matched-baseline candidates. By construction it is never below the matched
baseline. Every value below was read from the source table named in the note.

What was wrong before this fix
  ST008  89.7 (the MedQA value) copied to every evaluation group; 81.7 copied to the RABBITS groups
  ST041  62.1 (GPT-3.5, MedQA, few-shot CoT+SC) copied to every group and to the GPT-4 rows
  ST022  85.5 / 74.0 (Qwen3-32B) used for the GPT-OSS-20B rows as well
  ST057  missing
  ST063  missing (config recorded as CoT-SC, value not entered)
  ST056  CoT on Qwen2.5-72B, a model that is not part of any multi-agent arm in the study
  ST128  GPT-4-Turbo, a model that is not part of any multi-agent arm in the study

Idempotent: re-running rewrites the same values. Run from the repository root:
    python3 extraction/v2/s6_comparator_fix_D042.py
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REC = ROOT / "extraction" / "v2" / "reconciled"
TAG = "[D-042 S6 comparator]"

# ST041 Table 2 (Main results), best single-agent row per backbone and column
ST041 = {
    "gpt-3.5": {"medqa": (62.1, "Few-shot CoT+SC"), "medmcqa": (58.3, "Few-shot CoT+SC"),
                "pubmedqa": (75.7, "Zero-shot CoT+SC"), "anatomy": (71.1, "Zero-shot CoT+SC"),
                "clinical_knowledge": (76.2, "Few-shot CoT+SC / Zero-shot"),
                "college_medicine": (69.8, "Few-shot CoT+SC"), "medical_genetics": (78.0, "Few-shot CoT+SC"),
                "professional_medicine": (82.3, "Zero-shot CoT+SC"), "college_biology": (77.2, "Few-shot CoT+SC")},
    "gpt-4": {"medqa": (82.9, "Few-shot CoT+SC"), "medmcqa": (73.1, "Few-shot CoT+SC"),
              "pubmedqa": (76.2, "Zero-shot"), "anatomy": (82.1, "Zero-shot CoT"),
              "clinical_knowledge": (90.0, "Few-shot CoT+SC"), "college_medicine": (88.2, "Few-shot CoT+SC"),
              "medical_genetics": (93.0, "Few-shot / Zero-shot CoT(+SC)"),
              "professional_medicine": (95.2, "Few-shot CoT+SC"), "college_biology": (93.0, "Few-shot CoT+SC")},
}
# ST057 Solo results (appendix Table 9; Table 12 for GPT-4o mini on N=100; Table 5 for the full set)
ST057 = {("gpt-3.5", "sub"): 60.5, ("gpt-4v", "sub"): 83.9, ("gemini-pro-vision", "sub"): 52.7,
         ("gpt-4o-mini", "sub"): 79.0, ("gpt-4o-mini", "full"): 77.2}
ST022 = {"qwen3-32b": {"medqa": 85.5, "medmcqa": 74.0}, "gpt-oss-20b": {"medqa": 85.8, "medmcqa": 72.0}}


def eg_key(eg: str) -> str:
    eg = eg.lower()
    for k in ("clinical_knowledge", "college_medicine", "medical_genetics", "professional_medicine",
              "college_biology", "anatomy"):
        if k in eg:
            return k
    return eg.split("|", 1)[0]


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def fix_study(study: str, rows: list[dict]) -> int:
    changed = 0
    # best matched-baseline candidate per (backbone, eg), used where the rule falls back to it
    best_base: dict[tuple, float] = {}
    for r in rows:
        b = fnum(r["acc_baseline"])
        # filter added 2026-12-21 (s6_comparator_fix_2.py): cited results and models outside the arm are not eligible
        if b is not None and r["baseline_config"].strip().lower() not in {
                "cited-from-other-paper", "stronger-model-than-any-mas-member"}:
            k = (r["backbone_id"], r["eg_id"])
            best_base[k] = max(best_base.get(k, b), b)
    for r in rows:
        bb, eg = r["backbone_id"], r["eg_id"]
        new = cfg = src = None
        if study == "ST008":
            # heterogeneous ensemble of o1, QwQ and R1: the strongest constituent run alone, per group
            new, cfg, src = best_base.get((bb, eg)), "zero-shot-CoT (strongest of the three constituent LLMs run alone, this group)", "Table 1 / Tables S5-S6, single-model columns"
        elif study == "ST041":
            v = ST041.get(bb, {}).get(eg_key(eg))
            if v:
                new, cfg, src = v[0], f"{v[1]} (best single-agent row, same backbone)", "Table 2 'Main results (Acc)'"
        elif study == "ST022":
            clf, dbt = bb.split("_clf+")[0], bb.split("_clf+")[-1].replace("_dbt", "")
            k = eg_key(eg)
            vals = [ST022[m][k] for m in {clf, dbt} if m in ST022 and k in ST022[m]]
            if vals:
                new, cfg, src = max(vals), "zero-shot-direct (the only single-agent arm; best of the models the arm uses)", "Tables III-IV, Baseline column"
        elif study == "ST057":
            part = "full" if eg.endswith("|full") else "sub"
            if eg.startswith("medqa") and (bb, part) in ST057:
                new = ST057[(bb, part)]
                cfg = "CoT-self-consistency (best Solo arm, same backbone)"
                src = "appendix Table 9 (Table 12 for GPT-4o mini, N=100; Table 5 for the full set)"
        elif study == "ST063":
            if eg.startswith("medqa") and bb.startswith("deepseek-v3"):
                new, cfg, src = 89.90, "CoT-self-consistency (best single-LLM row, same backbone)", "Table 3, MedQA (T, MC) column"
        elif study == "ST056":
            if eg.startswith("medmcqa"):
                if bb == "qwen2.5-7b":
                    new, cfg, src = 74.58, "self-refine (best single-agent Qwen2.5-7B row)", "Table 3, MedMCQA column"
                elif bb.startswith("expert_llm_pool"):
                    new, cfg, src = best_base.get((bb, eg)), "best matched-baseline candidate (no single-agent result is reported for the pool members)", "Table 3, MedMCQA column"
        elif study == "ST128":
            if eg.startswith("mmlu_med6"):
                if bb.startswith("gpt-3.5"):
                    new, cfg, src = 68.1, "zero-shot-CoT (best single-agent row, same backbone)", "Table 4, MMLU-Med EM column"
                elif bb.startswith("qwen1.5-72b"):
                    new, cfg, src = 67.1, "CoT-self-consistency (best single-agent row, same backbone)", "Table 4, MMLU-Med EM column"
        if new is None:
            continue
        b = fnum(r["acc_baseline"])
        if b is not None and new < b:  # the rule's floor; never triggered by the values above
            new = b
        val = f"{new:g}" if new != int(new) else f"{new:.1f}"
        if r["acc_strongest_single_agent"] != val or r["strongest_single_agent_config"] != cfg:
            changed += 1
        if TAG not in r.get("recon_note", ""):  # first run only: keep the value it replaced
            note = f"{TAG} was {r['acc_strongest_single_agent'] or 'empty'}; set to {val} from {src}."
            r["recon_note"] = (r.get("recon_note", "") + " " + note).strip()
        r["acc_strongest_single_agent"] = val
        r["strongest_single_agent_config"] = cfg
    return changed


def main() -> None:
    total = 0
    for study in ("ST008", "ST041", "ST022", "ST057", "ST063", "ST056", "ST128"):
        path = REC / f"{study}.csv"
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            fields, rows = reader.fieldnames, list(reader)
        n = fix_study(study, rows)
        with path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print(f"{study}: {n} rows changed")
        total += n
    print("total", total)


if __name__ == "__main__":
    main()
