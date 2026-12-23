"""Paired bootstrap for the ST063 (MedAgentBoard) item-difficulty strata.

python tables/rq3_st063_uncertainty.py   (from the repository root; about 10 s)

Items are resampled within each external-IRT tercile, keeping the pairing of every arm on an item. The
three frameworks that share the baseline's model (DeepSeek-V3) are averaged per item, because they share
items and baseline and are not independent. Exploratory; feeds no primary estimate.
Output: tables/rq3_st063_uncertainty.csv, rq3_st063_sample_agreement.csv, rq3_st065_uncertainty.csv
"""
import csv, json, random, re, statistics as st
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "analysis/difficulty_feasibility/medagentboard_alignment"
LOGS = BASE / "MedAgentBoard_logs/MedAgentBoard/logs/medqa/MedQA/multiple_choice"
FRAMEWORKS = ["ColaCare", "MDAgents", "MedAgent"]
# The first two keep their place so that their bootstrap draws do not change. The other three were added on
# 2026-12-21, after review, to separate chain-of-thought from repeated sampling.
BASELINES = {"zero_shot": "SingleLLM_zero_shot", "cot_sc": "SingleLLM_cot_sc", "cot": "SingleLLM_cot",
             "sc": "SingleLLM_self_consistency", "few_shot": "SingleLLM_few_shot"}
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
            if name in ("zero_shot", "cot_sc"):
                assert abs(g - published[(m, name == "cot_sc", t)]) < 1e-6, (m, name, t)
    boot = {t: [sum(rng.choices(v, k=len(v))) / len(v) for _ in range(B)] for t, v in gain.items()}
    for t in gain:
        rows.append([name, t, len(gain[t]), st.mean(gain[t]), pct(boot[t], .025), pct(boot[t], .975),
                     100 * st.mean(v for q, v in base.items() if tier[q] == t)])
    for a, b in (("hard", "easy"), ("medium", "easy"), ("hard", "medium")):
        d = [x - y for x, y in zip(boot[a], boot[b])]
        rows.append([name, f"{a}_minus_{b}", "", st.mean(gain[a]) - st.mean(gain[b]), pct(d, .025), pct(d, .975), ""])
with (ROOT / "tables/rq3_st063_uncertainty.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["baseline", "contrast", "items", "mean_gain_pp", "ci_lo", "ci_hi", "baseline_acc"])
    w.writerows([[f"{x:.4f}" if isinstance(x, float) else x for x in r] for r in rows])
for r in rows: print(r)

# --- Items on which the five chain-of-thought samples of one agent agree or split (post hoc, 2026-12-21): the
# trigger of the design proposed in the Discussion. Answers are reduced to their option letter first.
def letter(x):
    x = str(x).strip()
    if re.fullmatch(r"""["'*(\s]*([A-E])["'*).\s]*""", x):
        return re.search(r"[A-E]", x).group()
    m = re.findall(r"""answer\s*(?:is)?\s*:?\s*[\s*"'(]*([A-E])\b""", x) or re.findall(r"\b([A-E])\b", x)
    return m[-1] if m else None
agree, split = [], []
for p in sorted((LOGS / "SingleLLM_cot_sc").glob("*-result.json")):
    r = json.loads(p.read_text(encoding="utf-8"))
    a = [letter(x["answer"]) for x in r["case_history"]["individual_responses"]]
    assert len(a) == 5 and None not in a, r["qid"]
    vote = Counter(a).most_common(1)[0][0]
    (agree if len(set(a)) == 1 else split).append((int(vote == r["ground_truth"]), st.mean(mas[m][r["qid"]] for m in FRAMEWORKS)))
with (ROOT / "tables/rq3_st063_sample_agreement.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["samples", "items", "cot_sc_acc", "mean_of_three_systems_acc"])
    for name, v in (("agree", agree), ("split", split)):
        out = [name, len(v), f"{100 * st.mean(x[0] for x in v):.4f}", f"{100 * st.mean(x[1] for x in v):.4f}"]
        w.writerow(out); print(out)

# --- ST065: paired item bootstrap on the hard items, mean of MedAgents and MDAgents, by model (first released run)
by = {}
for r in csv.DictReader((ROOT / "analysis/outputs/difficulty_model_framework/st065_validated_per_item.csv").open(encoding="utf-8-sig")):
    if r["tier"] == "hard":
        by.setdefault(r["model"], {}).setdefault(r["framework"], {})[r["item_id"]] = int(r["correct"])
with (ROOT / "tables/rq3_st065_uncertainty.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["model", "items", "baseline_acc", "mean_gain_pp", "ci_lo", "ci_hi"])
    for model, d in by.items():
        fw = [k for k in d if k != "zero_shot"]; assert len(fw) == 2, fw
        g = [100 * (st.mean(d[f][q] for f in fw) - v) for q, v in d["zero_shot"].items()]
        bs = [sum(rng.choices(g, k=len(g))) / len(g) for _ in range(B)]
        out = [model, len(g), f"{100 * st.mean(d['zero_shot'].values()):.4f}", f"{st.mean(g):.4f}", f"{pct(bs, .025):.4f}", f"{pct(bs, .975):.4f}"]
        w.writerow(out); print(out)
