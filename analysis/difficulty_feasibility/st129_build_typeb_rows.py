#!/usr/bin/env python3
"""Build 12 Type B n_agents reconciliation rows for ST129 (Society of Mind, PubMedQA sweep).

Source: Appendix A.2 Table 3 (PMLR v235 smit24a, PDF p.18), via
analysis/difficulty_feasibility/agent_count_st129_pubmedqa_points.csv worksheet.
Design: 4 configurations (2/3 debate rounds x summarization on/off) x 3 pairwise
contrasts (3vs2, 4vs2, 4vs3). Within each contrast only agent count varies.

Conventions follow ST048/ST074/ST008/ST002 Type B n_agents rows:
  primary=FALSE, comparison_type=B, ablated_factor=n_agents,
  baseline_config=mas-comparator, match_level=core3, acc_mas = higher-agent side.
eg_tier=primary so the rows enter the RQ2 agent-ablation synthesis (secondary_gate
requires primary); the study's other PubMedQA rows remain secondary.

Appends to extraction/v2/reconciled/ST129.csv and updates the worksheet status column.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ST129 = ROOT / "extraction/v2/reconciled/ST129.csv"
WORKSHEET = ROOT / "analysis/difficulty_feasibility/agent_count_st129_pubmedqa_points.csv"

# (config_id, n_rounds, summarized, acc_a2, acc_a3, acc_a4, cost_a2, cost_a3, cost_a4)
CONFIGS = [
    ("2rounds_nosummary", 2, "false", 72, 73, 71, "6.00", "9.00", "12.02"),
    ("3rounds_nosummary", 3, "false", 72, 71, 71, "9.00", "13.52", "18.22"),
    ("2rounds_summary",   2, "true",  69, 74, 73, "6.00", "9.00", "12.00"),
    ("3rounds_summary",   3, "true",  69, 69, 71, "9.00", "13.50", "18.00"),
]
CONTRASTS = [("a3vs2", 3, 2), ("a4vs2", 4, 2), ("a4vs3", 4, 3)]

ACC_NOTE = ("Appendix A.2 Table 3 (PMLR v235 smit24a, PDF p.18): Society of Mind configuration "
            "sweep on PubMedQA (yes/no/maybe MCQ, 500 items), GPT-3.5-turbo; accuracies are rounded "
            "author-reported percentages; within each contrast only agent count varies (rounds and "
            "summarization held fixed); costs as printed USD, per-question vs per-run basis not "
            "asserted, within-contrast ratios unit-independent; no fixed-total-budget claim; "
            "independently re-transcribed 2026-12-19, 24/24 cells match worksheet.")
RECON_NOTE = ("recon_added (2026-12-19): Type B single-factor n_agents contrasts (3vs2, 4vs2, 4vs3) "
              "from the Society of Mind sweep, four configurations (2/3 debate rounds x summarization "
              "on/off); eg_tier=primary so rows enter the RQ2 agent-ablation synthesis (ST048/ST074/"
              "ST008/ST002 Type B convention), study's other PubMedQA rows remain secondary; "
              "worksheet extraction plus independent re-transcription (recon_source=both); worksheet's "
              "MedQA/MMLU inconsistency diagnosed during verification as Table 2 SoM-row column "
              "transposition, does not affect these PubMedQA points.")


def main() -> None:
    with open(ST129, newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)

    template = next(r for r in rows if r["benchmark"] == "PubMedQA"
                    and r.get("comparison_type") == "A")

    new_rows = []
    for cfg_id, n_rounds, summarized, a2, a3, a4, c2, c3, c4 in CONFIGS:
        accs = {2: a2, 3: a3, 4: a4}
        costs = {2: c2, 3: c3, 4: c4}
        for tag, n_mas, n_var in CONTRASTS:
            r = dict(template)  # copy study-level fields (mechanism flags, bias notes, URLs, ...)
            r.update({
                "cond_id": (f"st129~society_of_mind~gpt-3.5-turbo~"
                            f"pubmedqa|mcq_3way|split_nr|full~{cfg_id}~na~som_{tag}_{cfg_id}"),
                "primary": "FALSE",
                "arm_class": "mas_proposed",
                "n_agents": str(n_mas),
                "n_rounds": str(n_rounds),
                "eg_group": "primary",
                "eg_tier": "primary",
                "condition_id": cfg_id,
                "acc_mas": str(accs[n_mas]),
                "acc_baseline": str(accs[n_var]),
                "delta_acc": str(accs[n_mas] - accs[n_var]),
                "sd_or_ci": "NR",
                "acc_location": ("Appendix A.2 Table 3, PDF p.18 (PMLR v235 smit24a), "
                                 "Society of Mind configuration sweep, PubMedQA"),
                "acc_source": "table",
                "acc_note": ACC_NOTE,
                "attribution_flag": "budget-mismatch",
                "usd": costs[n_mas],
                "cost_source": "reported",
                "R": f"{float(costs[n_mas]) / float(costs[n_var]):.2f}",
                "cost_metric_used": "usd",
                "baseline_exists": "TRUE",
                "match_level": "core3",
                "baseline_config": "mas-comparator",
                "baseline_selection_level": "NA",
                "comparison_type": "B",
                "ablated_factor": "n_agents",
                "baseline_numbers": "run",
                "baseline_arm_id": f"som_{tag}_{cfg_id}",
                "acc_strongest_single_agent": "NA",
                "strongest_single_agent_config": "NA",
                "other_mechanisms": (template.get("other_mechanisms", "") +
                                     f"; configuration: {n_rounds} debate rounds, "
                                     f"summarization {summarized}"),
                "recon_source": "both",
                "recon_note": RECON_NOTE,
                # disqualifying_flags / baseline_selected_on_outcome are derived Row properties,
                # not CSV columns: budget-mismatch does not disqualify (dataset.py docstring),
                # and "mas-comparator" carries no outcome-selected token.
            })
            new_rows.append(r)

    # guard: template's mechanism flags must keep retrieval_advantage false
    for r in new_rows:
        assert r.get("rag_used", "").upper() in ("FALSE", "NO", "N", ""), r["cond_id"]
        assert r.get("tool_used", "").upper() in ("FALSE", "NO", "N", ""), r["cond_id"]

    with open(ST129, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows + new_rows)

    # worksheet status column: mark reconciled
    with open(WORKSHEET, newline="") as f:
        wr = csv.DictReader(f)
        wfields = wr.fieldnames
        wrows = list(wr)
    for r in wrows:
        r["status"] = "reconciled into extraction/v2/reconciled/ST129.csv (2026-12-19), Type B n_agents"
    with open(WORKSHEET, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=wfields)
        w.writeheader()
        w.writerows(wrows)

    print(f"appended {len(new_rows)} rows to {ST129}")
    print(f"{'config':20s} {'contrast':8s} {'acc_mas':>7s} {'acc_base':>8s} {'delta':>6s} {'usd':>6s} {'R':>5s}")
    for r in new_rows:
        print(f"{r['condition_id']:20s} {r['baseline_arm_id'].split('_')[1]:8s} "
              f"{r['acc_mas']:>7s} {r['acc_baseline']:>8s} {r['delta_acc']:>6s} "
              f"{r['usd']:>6s} {r['R']:>5s}")


if __name__ == "__main__":
    main()