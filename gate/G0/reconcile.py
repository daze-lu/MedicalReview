"""G0 reconciliation: normalise R-A / R-B structural codings to study-level indicators and compare them.

Only structural fields are read; the codings contain no outcome numbers (coding_instructions_v1.md).
Outputs (gate/G0/):
  indicators_RA.csv, indicators_RB.csv   one row per study, one column per indicator
  agreement.csv                          per indicator: n, agreement, Cohen's kappa (binary indicators)
  disagreements.csv                      study x indicator rows where RA != RB (input to adjudication)
Usage: python3 gate/G0/reconcile.py
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

G0 = Path(__file__).resolve().parent
MECH_FLAGS = ["heterogeneous_models", "verifier_or_critic", "self_refine", "confidence_or_uncertainty_mechanism",
              "tools", "memory", "adaptive_routing_or_difficulty_based", "early_stopping_or_consensus_threshold",
              "fine_tuned_agents"]
INTERACTIONS = ["debate", "discussion", "critique", "hierarchical", "judge", "voting", "sequential"]
BENCH_PATTERNS = [("medqa", r"medqa|usmle(?!.*sample)|mcmle"), ("usmle_sample", r"usmle.*sample|sample.*usmle"),
                  ("medmcqa", r"medmcqa"), ("mmlu_med", r"mmlu(?!-?pro)"), ("mmlu_pro", r"mmlu-?pro"),
                  ("pubmedqa", r"pubmedqa"), ("medbullets", r"medbullets"), ("medexqa", r"medexqa"),
                  ("medxpertqa", r"medxpert"), ("cmexam", r"cmexam"), ("cmb", r"\bcmb\b"), ("cmmlu", r"cmmlu"),
                  ("headqa", r"headqa|head-qa"), ("bioasq", r"bioasq"), ("medddx", r"medddx"),
                  ("gpqa", r"gpqa"), ("other_board_exam", r"board|eunacom|licens|neurology")]


def lead(value) -> str:
    """Leading enum token of a coded value: 'yes: 2 calls ...' -> 'yes'; True -> 'true'."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "nr"
    s = str(value).strip().lower()
    m = re.match(r"[a-z_/\-]+", s)
    return m.group(0).rstrip("-/") if m else s[:12]


def tri(value) -> str:
    """Map a coded boolean-like value to true / false / unclear / nr."""
    token = lead(value)
    if token in ("true", "yes", "y"):
        return "true"
    if token in ("false", "no", "n", "none"):
        return "false"
    if token in ("nr", "na", "n/a", ""):
        return "nr"
    return "unclear"


def first_int(value) -> int | None:
    m = re.search(r"\d+", str(value))
    return int(m.group(0)) if m else None


def proposed_arm(d: dict) -> dict:
    arms = d.get("mas_arms") or []
    for arm in arms:
        if arm.get("is_proposed") is True:
            return arm
    return arms[0] if arms else {}


def agent_bin(n_agents) -> str:
    s = str(n_agents).lower()
    if "dynamic" in s or "varies" in s or "adaptive" in s:
        return "A5"
    n = first_int(s) if re.match(r"\s*\d", s) else None
    if n is None:
        return "NR"
    return "A1" if n <= 2 else "A2" if n <= 4 else "A3" if n <= 7 else "A4"


def interactions(arm: dict) -> set[str]:
    text = " ".join(str(x).lower() for x in arm.get("interaction") or [])
    return {k for k in INTERACTIONS if k in text}


def any_arm(d: dict, flag: str) -> str:
    values = [tri(a.get(flag)) for a in d.get("mas_arms") or []]
    return "true" if "true" in values else "unclear" if "unclear" in values else "false" if values else "nr"


def benchmarks(d: dict) -> set[str]:
    out = set()
    for b in d.get("benchmarks") or []:
        name = f"{b.get('name', '')} {b.get('version_or_language', '')}".lower()
        out |= {key for key, pat in BENCH_PATTERNS if re.search(pat, name)}
    return out


def ablation_factors(d: dict) -> set[str]:
    text = " ".join(str(x).lower() for x in (d.get("ablations") or {}).get("factors_varied") or [])
    keys = {"agents": r"number of agents|agent count|# ?agents|number of (experts|models|members)",
            "rounds": r"round", "mechanism": r"mechanism|component|module", "scale": r"scale|backbone"}
    return {k for k, pat in keys.items() if re.search(pat, text)}


def repeated_runs(d: dict) -> str:
    n = first_int((d.get("uncertainty") or {}).get("repeated_runs"))
    return "true" if n and n > 1 else "false"


def indicators(d: dict) -> dict:
    arm, base = proposed_arm(d), d.get("baselines") or {}
    abl, diff, unc = d.get("ablations") or {}, d.get("difficulty") or {}, d.get("uncertainty") or {}
    elig = d.get("eligible_signals") or {}
    calls = "true" if tri(arm.get("calls_per_question_derivable")) == "true" or \
        first_int(arm.get("calls_per_question_reported")) else "false"
    core3 = "true" if (tri(base.get("single_agent_baseline_present")) == "true"
                       and lead(base.get("same_checkpoint_as_mas")) in ("yes", "mixed")
                       and lead(base.get("same_benchmark_split_and_items_as_mas")) == "yes") else "false"
    factors = ablation_factors(d)
    row = {
        "elig_llm_mas": tri(elig.get("llm_mas")), "elig_text_mcq": tri(elig.get("text_medical_exam_mcq")),
        "elig_original": tri(elig.get("original_experiment")), "paper_type": lead(d.get("paper_type")),
        "n_mas_arms": len(d.get("mas_arms") or []), "prop_agent_bin": agent_bin(arm.get("n_agents")),
        "prop_calls_derivable": calls, "prop_topology": lead(arm.get("topology")),
        "prop_context": lead(arm.get("context_shared")), "prop_roles": lead(arm.get("roles")),
        "prop_aggregation": lead(arm.get("aggregation")), "prop_rag": tri((arm.get("rag") or {}).get("used")),
        "prop_interaction": "|".join(sorted(interactions(arm))),
        "baseline_present": tri(base.get("single_agent_baseline_present")),
        "baseline_same_ckpt": lead(base.get("same_checkpoint_as_mas")),
        "baseline_same_items": lead(base.get("same_benchmark_split_and_items_as_mas")),
        "baseline_run_cited": lead(base.get("baseline_numbers_run_by_authors_or_cited")),
        "ablation_present": tri(abl.get("present")), "ablation_factors": "|".join(sorted(factors)),
        "difficulty_stratified": tri(diff.get("stratified_results")),
        "per_item_available": tri(diff.get("per_item_results_available")),
        "repeated_runs": repeated_runs(d), "sd_ci_reported": tri(unc.get("sd_ci_or_test_reported")),
        "code_available": tri((d.get("availability") or {}).get("code")),
        "benchmarks": "|".join(sorted(benchmarks(d))),
        "G1_P1_core3": core3, "G1_P2_R_derivable": calls,
        "G1_P3_internal_ablation": "true" if tri(abl.get("present")) == "true" and factors & {"agents", "mechanism"} else "false",
        "G1_P4_difficulty_or_items": "true" if "true" in (tri(diff.get("stratified_results")),
                                                          tri(diff.get("per_item_results_available"))) else "false",
        "G1_P5_runs_or_interval": "true" if "true" in (repeated_runs(d), tri(unc.get("sd_ci_or_test_reported"))) else "false",
    }
    for flag in MECH_FLAGS:
        row[f"prop_{flag}"] = tri(arm.get(flag))
        row[f"any_{flag}"] = any_arm(d, flag)
    row["any_rag"] = "true" if any(tri((a.get("rag") or {}).get("used")) == "true" for a in d.get("mas_arms") or []) else "false"
    row["ctl_types"] = "|".join(sorted({lead(c.get("type")) for c in d.get("control_arms") or []}))
    return row


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    pairs = [(a == "true", b == "true") for a, b in pairs]
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a for a, _ in pairs) / n, sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return round((po - pe) / (1 - pe), 3) if pe < 1 else None


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    keys = json.loads((G0 / "sample.json").read_text(encoding="utf-8"))["sample"]
    ind = {c: {k: indicators(json.loads((G0 / c / f"{k}.json").read_text(encoding="utf-8"))) for k in keys}
           for c in ("RA", "RB")}
    for c in ("RA", "RB"):
        write_csv(G0 / f"indicators_{c}.csv", [{"study_key": k, **ind[c][k]} for k in keys])
    fields = list(ind["RA"][keys[0]])
    agreement, disagreements = [], []
    for f in fields:
        pairs = [(str(ind["RA"][k][f]), str(ind["RB"][k][f])) for k in keys]
        binary = all(v in ("true", "false", "unclear", "nr") for p in pairs for v in p)
        agreement.append({"indicator": f, "n": len(keys), "agree": sum(a == b for a, b in pairs),
                          "pct_agree": round(sum(a == b for a, b in pairs) / len(keys), 3),
                          "kappa_true_vs_rest": kappa(pairs) if binary else ""})
        disagreements += [{"study_key": k, "indicator": f, "RA": a, "RB": b}
                          for k, (a, b) in zip(keys, pairs) if a != b]
    write_csv(G0 / "agreement.csv", agreement)
    write_csv(G0 / "disagreements.csv", disagreements)
    print(f"{len(keys)} studies, {len(fields)} indicators, {len(disagreements)} disagreements")
    for row in agreement:
        print(f"{row['indicator']:40s} {row['pct_agree']:.2f}  kappa={row['kappa_true_vs_rest']}")


if __name__ == "__main__":
    main()
