"""Summarise the adjudicated G0 records (gate/G0/adjudicated/*.json) for the codebook freeze and gate G1.

Structure only: the records contain no outcome numbers (coding_instructions_v1.md, adjudication_rules_v1.md).
Output: gate/G0/g0_summary.json, and a readable digest on stdout.
Definitions follow plan §3.2-§3.4, §2.5 and §10.1-§10.2; G1 denominators follow adjudication_rules_v1.md §4.
Usage: python3 gate/G0/summarize.py
"""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

G0 = Path(__file__).resolve().parent
RUN_CLASSES = {"mas_proposed", "mas_comparator_run"}
BOOL_FLAGS = ["m_debate", "m_hier", "m_parallel", "m_rag", "m_tool", "m_memory", "m_role", "m_hetero", "m_finetuned",
              "m_confidence", "m_verify", "m_selfrefine", "m_abstain", "m_early_stop", "ctl_adaptive"]
CAT_FLAGS = ["m_topology", "m_context", "m_role_type", "m_agg"]
FLAG_MIN_STUDIES = 3  # plan §3.4: flags seen in >= 3 studies stay independent


def agent_bin(n) -> str:
    if isinstance(n, str):
        return "A5" if n == "dynamic" else "NR"
    return "A1" if n <= 2 else "A2" if n <= 4 else "A3" if n <= 7 else "A4"


def budget_bin(calls) -> str:
    return "NR" if calls is None else "B1" if calls <= 3 else "B2" if calls <= 9 else "B3" if calls <= 29 else "B4"


def size_band(b: dict) -> str:
    if b.get("closed") or b.get("active_params_b") is None:
        return "S6"
    p = b["active_params_b"]
    return "S1" if p <= 4 else "S2" if p <= 10 else "S3" if p <= 35 else "S4" if p <= 90 else "S5"


def canon_benchmark(name: str) -> str:
    n = name.lower()
    rules = [("mmlu-pro", r"mmlu[- ]?pro"), ("mmlu_medical", r"mmlu"), ("medmcqa", r"medmcqa"), ("pubmedqa", r"pubmedqa"),
             ("medqa", r"\bmedqa|mcmle"), ("medbullets", r"medbullets"), ("medexqa", r"medexqa"), ("medxpertqa", r"medxpert"),
             ("cmexam", r"cmexam"), ("cmb", r"\bcmb\b"), ("cmmlu_med", r"cmmlu"), ("headqa", r"head-?qa"),
             ("medagentsbench", r"medagentsbench"), ("usmle_sample", r"usmle")]
    for key, pat in rules:
        if re.search(pat, n):
            return key
    return n.strip()


def is_text_mcq(b: dict) -> bool:
    """Codebook convention C-1: multiple-choice PubMedQA (yes/no/maybe) counts as text MCQ, as IN2 and plan §2.5 list it
    in the secondary group; adjudicators coded it inconsistently. Free-form or long-answer variants do not count."""
    name = f"{b['benchmark']} {b.get('variant', '')}".lower()
    if canon_benchmark(b["benchmark"]) == "pubmedqa":
        return not re.search(r"free-?form|long[- ]?answer|open-?ended", name)
    return b.get("text_mcq") is True


def calls_value(c: dict) -> float | None:
    if c.get("typical") is not None:
        return c["typical"]
    if c.get("min") is not None and c.get("max") is not None:
        return (c["min"] + c["max"]) / 2
    return c.get("min") if c.get("min") is not None else c.get("max")


def summarise(recs: list[dict]) -> dict:
    eligible = [r for r in recs if r["eligibility"]["llm_mas"] is True and r["eligibility"]["text_medical_exam_mcq"] is True]
    g1 = {}
    for label, group in (("all_25", recs), ("eligible", eligible)):
        g1[label] = {"n": len(group), **{p: round(sum(r["g1"][p] is True for r in group) / len(group), 3)
                                          for p in ("P1", "P2", "P3", "P4", "P5")},
                     "counts": {p: sum(r["g1"][p] is True for r in group) for p in ("P1", "P2", "P3", "P4", "P5")}}
    flag_studies: dict[str, set] = defaultdict(set)
    flag_studies_incl_cited: dict[str, set] = defaultdict(set)
    cats: dict[str, Counter] = defaultdict(Counter)
    other = Counter()
    agents, budgets, arm_rows = Counter(), Counter(), []
    for r in recs:
        for a in r["arms"]:
            if not a["arm_class"].startswith("mas"):
                continue
            for f in BOOL_FLAGS:
                if a["flags"].get(f) is True:
                    flag_studies_incl_cited[f].add(r["study_key"])
                    if a["arm_class"] in RUN_CLASSES:
                        flag_studies[f].add(r["study_key"])
            if a["arm_class"] not in RUN_CLASSES:
                continue
            for f in CAT_FLAGS:
                cats[f][str(a["flags"].get(f))] += 1
            other.update({m: 1 for m in set(a.get("other_mechanisms") or [])})
            agents[agent_bin(a["n_agents_total"])] += 1
            cv = calls_value(a["calls_per_question"])
            budgets[budget_bin(cv)] += 1
            arm_rows.append({"study": r["study_key"], "arm": a["name"][:60], "class": a["arm_class"],
                             "n_agents": a["n_agents_total"], "calls": cv, "calls_source": a["calls_per_question"]["source"]})
    controls = Counter()
    for r in recs:
        controls.update({a["control_type"] for a in r["arms"] if a["arm_class"] == "control"})
    bands, bench_studies, eg_keys = Counter(), defaultdict(set), Counter()
    for r in recs:
        bands.update({size_band(b) for b in r["backbones"] if b.get("used_in") in ("mas", "both")})
        for b in r["benchmarks"]:
            if is_text_mcq(b):
                key = canon_benchmark(b["benchmark"])
                bench_studies[key].add(r["study_key"])
                eg_keys[f"{key} | {b['sampling']}"] += 1
    other_studies: dict[str, set] = defaultdict(set)
    for r in recs:
        for a in r["arms"]:
            if a["arm_class"] in RUN_CLASSES:
                for m in a.get("other_mechanisms") or []:
                    other_studies[m].add(r["study_key"])
    factors = Counter()
    for r in recs:
        if r["ablation"]["present"] is True:
            factors.update({f.split(":")[0].strip() for f in r["ablation"]["factors"]})
    return {
        "n_studies": len(recs), "n_eligible": len(eligible),
        "eligibility_counts": Counter(f"{r['eligibility']['llm_mas']}/{r['eligibility']['text_medical_exam_mcq']}" for r in recs),
        "g1": g1,
        "mechanism_flags_studies_authors_run": {f: len(flag_studies[f]) for f in BOOL_FLAGS},
        "mechanism_flags_studies_incl_cited": {f: len(flag_studies_incl_cited[f]) for f in BOOL_FLAGS},
        "flags_kept_independent": [f for f in BOOL_FLAGS if len(flag_studies[f]) >= FLAG_MIN_STUDIES],
        "flags_to_other": [f for f in BOOL_FLAGS if len(flag_studies[f]) < FLAG_MIN_STUDIES],
        "categorical_flags_arms": {k: dict(v) for k, v in cats.items()},
        "other_mechanisms_arms": dict(other.most_common()),
        "other_mechanisms_studies_ge2": {m: len(v) for m, v in sorted(other_studies.items(), key=lambda kv: -len(kv[1]))
                                         if len(v) >= 2},
        "agent_bins_arms": dict(sorted(agents.items())), "budget_bins_arms": dict(sorted(budgets.items())),
        "arms_authors_run": arm_rows,
        "control_types_studies": dict(controls.most_common()),
        "size_bands_studies": dict(sorted(bands.items())),
        "benchmarks_studies": {k: len(v) for k, v in sorted(bench_studies.items(), key=lambda kv: -len(kv[1]))},
        "eg_keys_benchmark_x_sampling": dict(eg_keys.most_common()),
        "ablation_factor_studies": dict(factors.most_common()),
    }


def main() -> None:
    recs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((G0 / "adjudicated").glob("*.json"))]
    summary = summarise(recs)
    (G0 / "g0_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=list), encoding="utf-8")
    for key, value in summary.items():
        if key != "arms_authors_run":
            print(f"{key}: {json.dumps(value, ensure_ascii=False, default=list)}")


if __name__ == "__main__":
    main()
