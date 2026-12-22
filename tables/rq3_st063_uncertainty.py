"""Paired bootstrap for the ST063 (MedAgentBoard) item-difficulty strata.

python tables/rq3_st063_uncertainty.py   (from the repository root; about 10 s)

Items are resampled within each external-IRT tercile, keeping the pairing of every arm on an item. The
three frameworks that share the baseline's model (DeepSeek-V3) are averaged per item, because they share
items and baseline and are not independent. Exploratory; feeds no primary estimate.
Output: tables/rq3_st063_uncertainty.csv
"""
import csv, json, random, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "analysis/difficulty_feasibility/medagentboard_alignment"
LOGS = BASE / "MedAgentBoard_logs/MedAgentBoard/logs/medqa/MedQA/multiple_choice"
FRAMEWORKS = ["ColaCare", "MDAgents", "MedAgent"]
BASELINES = {"zero_shot": "SingleLLM_zero_shot", "cot_sc": "SingleLLM_cot_sc"}
B, SEED = 10000, 20261221


def load(method):
    out = {}
    for p in sorted((LOGS / method).glob("*-result.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        out[r["qid"]] = int(str(r.get("predicted_answer", "")).strip() == r["ground_truth"])
    return out


tier = {r["qid"]: r["difficulty_tier"] for r in
        csv.DictReader((BASE / "medqa_difficulty_stratification.csv").open(encoding="utf-8-sig"))}
mas = {m: load(m) for m in FRAMEWORKS}
published = {(r["framework"], r["baseline_prompt"].lower().startswith("cot"), r["difficulty_level"]): float(r["gain_pp"])
             for r in csv.DictReader((ROOT / "tables/rq3_detailed_results.csv").open(encoding="utf-8"))
             if r["work_id"] == "ST063" and r["framework"] in FRAMEWORKS}
rng = random.Random(SEED)
rows = []
pct = lambda v, q: sorted(v)[int(q * (len(v) - 1))]
for name, method in BASELINES.items():
    base = load(method)
    gain = {t: [] for t in ("easy", "medium", "hard")}
    for q in base:
        gain[tier[q]].append(100 * (st.mean(mas[m][q] for m in FRAMEWORKS) - base[q]))
        assert all(q in mas[m] for m in FRAMEWORKS)
    for m in FRAMEWORKS:                                    # must reproduce the detailed RQ3 table
        for t in gain:
            qs = [q for q in base if tier[q] == t]
            g = 100 * (sum(mas[m][q] for q in qs) - sum(base[q] for q in qs)) / len(qs)
            assert abs(g - published[(m, name == "cot_sc", t)]) < 1e-6, (m, name, t)
    boot = {t: [sum(rng.choices(v, k=len(v))) / len(v) for _ in range(B)] for t, v in gain.items()}
    for t in gain:
        rows.append([name, t, len(gain[t]), st.mean(gain[t]), pct(boot[t], .025), pct(boot[t], .975)])
    for a, b in (("hard", "easy"), ("medium", "easy"), ("hard", "medium")):
        d = [x - y for x, y in zip(boot[a], boot[b])]
        rows.append([name, f"{a}_minus_{b}", "", st.mean(gain[a]) - st.mean(gain[b]), pct(d, .025), pct(d, .975)])
with (ROOT / "tables/rq3_st063_uncertainty.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["baseline", "contrast", "items", "mean_gain_pp", "ci_lo", "ci_hi"])
    w.writerows([[f"{x:.4f}" if isinstance(x, float) else x for x in r] for r in rows])
for r in rows: print(r)
