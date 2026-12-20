#!/usr/bin/env python3
"""RQ2/RQ3/RQ4 stratified analysis using A-level studies only (ST008 MCC, ST063 MedAgentBoard, ST065 MedicalAgentsBench).

Joins each study's per-item results to the ASTRAL IRT difficulty tiers (easy/medium/hard terciles of
MedQA, boundaries T1=-0.5325, T2=0.2110 from medqa_difficulty_stratification.csv) by normalized
question text, then computes:

  RQ3 (difficulty):  accuracy by tier; within-study paired gain (MAS - single-agent baseline) by tier;
                     Delta(gain_hard - gain_easy)
  RQ2 (cost):        token/time cost per method (ST065); structural cost proxies (agents, rounds) for
                     ST063/ST008; cost ratio R by tier where both sides exist
  RQ4 (mechanism):   same-backbone mechanism contrasts (ST065: 12 methods x backbones; ST063: 5 MAS
                     mechanisms vs 5 prompting baselines; ST008: debate consensus vs individual models)

Outputs (in the same directory):
  st008_mcc_per_item.csv      one row per MedQA case: tier, per-model correctness, consensus, rounds
  st065_per_item.csv          one row per (run, backbone, method, item): tier, correct, tokens, time
  st063_structural_cost.csv   one row per MedAgentBoard result file: agents/rounds/opinions counted
  rq_summary.csv              aggregated accuracy/cost by study x method x tier
  RQ234_analysis_report.md    the narrative report

Run: python3 rq_analysis_a_level.py
"""
from __future__ import annotations

import csv
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FEAS = HERE.parent  # analysis/difficulty_feasibility
ALIGN = FEAS / "medagentboard_alignment"

STRAT_CSV = ALIGN / "medqa_difficulty_stratification.csv"
ASTRAL_TEST = ALIGN / "medqa_test_items.jsonl"

MCC_LOGS = FEAS / "st008_mcc" / "MCC-main" / "logs" / "MedQA"
MAB_OUT = FEAS / "st065_medicalagentsbench" / "MedicalAgentsBench-main" / "output"
MAB_BASELINES = FEAS / "st065_medicalagentsbench" / "MedicalAgentsBench-main" / "baselines"
MAB_OUTPUT = MAB_OUT / "medqa"

# ---------------------------------------------------------------- helpers


def norm_question(q: str) -> str:
    """Normalize a question for text matching across the three sources."""
    q = re.sub(r"\s+", " ", (q or "").strip().lower())
    q = re.sub(r"[^a-z0-9 ]", "", q)
    return q


def load_irt_map() -> tuple[dict[str, dict], dict[int, dict]]:
    """Return (norm_question -> tier info, item_id -> tier info)."""
    by_text: dict[str, dict] = {}
    with STRAT_CSV.open() as f:
        for row in csv.DictReader(f):
            by_text[row["qid"]] = {
                "item_id": int(row["item_id"]),
                "b_mean": float(row["b_mean"]),
                "tier": row["difficulty_tier"],
            }
    # attach question text from the ASTRAL test items
    out: dict[str, dict] = {}
    with ASTRAL_TEST.open() as f:
        for line in f:
            if not line.strip():
                continue
            item = json.loads(line)
            key = norm_question(item.get("question", ""))
            rec = by_text.get(item.get("source_item_id") and f"medqa_mc_{int(item['item_id'])+1:03d}"
                             or f"medqa_mc_{int(item['item_id'])+1:03d}")
            if rec is None:
                # fall back: positional (source_item_id qN -> item N)
                m = re.match(r"q(\d+)$", str(item.get("source_item_id", "")))
                idx = int(m.group(1)) if m else int(item["item_id"])
                rec = by_text.get(f"medqa_mc_{idx+1:03d}")
            if rec:
                out[key] = rec
    return out, {int(k): v for k, v in
                 {str(r["item_id"]): r for r in by_text.values()}.items()} if False else ({v["item_id"]: v for v in out.values()})


def lookup_tier(irt_by_text: dict[str, dict], question: str) -> dict | None:
    key = norm_question(question)
    if key in irt_by_text:
        return irt_by_text[key]
    # fuzzy: first 200 normalized chars
    prefix = key[:200]
    for k, v in irt_by_text.items():
        if k.startswith(prefix):
            return v
    return None


# ---------------------------------------------------------------- ST008 MCC


MODEL_RE = re.compile(r"(GPT|Qwen|DeepSeek(?:-R1)?)'s diagnostic conclusion:\s*\nChoice:\s*Option\s*(\d)", re.I)
FINAL_RE = re.compile(r"Final diagnosis:\s*Option\s*(\d)", re.I)
ROUND_RE = re.compile(r"Debate Round (\d+)")
CORRECT_RE = re.compile(r"Is the final diagnosis correct\?\s*([✓✗])")


def parse_st008(irt_by_text: dict[str, dict]) -> list[dict]:
    rows = []
    unmatched = 0
    gold_unresolved = 0
    for path in sorted(MCC_LOGS.glob("case_*.txt")):
        text = path.read_text(errors="replace")
        # question = Case_description block
        m = re.search(r"Case_description:\s*\n(.*?)\nOptions:", text, re.S)
        question = m.group(1) if m else ""
        tier_rec = lookup_tier(irt_by_text, question)
        if tier_rec is None:
            unmatched += 1
            continue

        models = {name: int(num) for name, num in MODEL_RE.findall(text)}
        final = FINAL_RE.search(text)
        corr = CORRECT_RE.search(text)
        rounds = [int(n) for n in ROUND_RE.findall(text)]

        # options block: "1. <text>" lines between "Options:" and "Correct Answer:"
        opts_m = re.search(r"Options:\s*\n(.*?)\nCorrect Answer:", text, re.S)
        options = {}
        if opts_m:
            for om in re.finditer(r"^(\d+)\.\s*(.+)$", opts_m.group(1), re.M):
                options[int(om.group(1))] = om.group(2).strip()

        correct_answer_m = re.search(r"Correct Answer:\s*(.+)", text)
        correct_answer = correct_answer_m.group(1).strip() if correct_answer_m else ""

        # map the correct-answer TEXT to its option number (exact, then fuzzy containment)
        gold_num = None
        if correct_answer:
            ca_norm = re.sub(r"[^a-z0-9 ]", "", correct_answer.lower()).strip()
            for num, otext in options.items():
                if re.sub(r"[^a-z0-9 ]", "", otext.lower()).strip() == ca_norm:
                    gold_num = num
                    break
            if gold_num is None:
                for num, otext in options.items():
                    o_norm = re.sub(r"[^a-z0-9 ]", "", otext.lower()).strip()
                    if o_norm and (o_norm in ca_norm or ca_norm in o_norm):
                        gold_num = num
                        break
        if gold_num is None:
            gold_unresolved += 1

        rows.append({
            "study": "ST008",
            "case_id": path.stem,
            "item_id": tier_rec["item_id"],
            "b_mean": tier_rec["b_mean"],
            "tier": tier_rec["tier"],
            "gpt_choice": models.get("GPT"),
            "qwen_choice": models.get("Qwen"),
            "deepseek_choice": models.get("DeepSeek-R1", models.get("DeepSeek")),
            "gold_option": gold_num,
            "consensus_choice": int(final.group(1)) if final else None,
            "consensus_correct": (corr.group(1) == "✓") if corr else None,
            "n_models": len(models),
            "n_debate_rounds": max(rounds) if rounds else 0,
            "correct_answer_text": correct_answer,
        })
    if unmatched:
        print(f"  ST008: {unmatched} cases unmatched to IRT (kept out)")
    if gold_unresolved:
        print(f"  ST008: {gold_unresolved} cases where the gold option number could not be resolved")
    return rows


# ---------------------------------------------------------------- ST065 MedicalAgentsBench


def parse_method(filename: str) -> tuple[str, str, str]:
    """'gpt-4o-medqa-test_hard-aflow.json' or 'gpt-4o_medqa_test_hard_adaptive.json'
    -> (backbone, split, method). Handles both hyphen and underscore separators."""
    stem = filename.removesuffix(".json")
    norm = stem.replace("_", "-")
    parts = re.split(r"-medqa-", norm, maxsplit=1)
    backbone = parts[0]
    rest = parts[1] if len(parts) > 1 else ""
    # rest like 'test-hard-aflow' or 'test-prob' or 'test-hard-cot-sc-5'
    if rest.startswith("test-hard-"):
        return backbone, "test-hard", rest[len("test-hard-"):]
    if rest.startswith("test-good-"):
        return backbone, "test-good", rest[len("test-good-"):]
    if rest.startswith("test-"):
        return backbone, "test", rest[len("test-"):]
    return backbone, "test", rest


def letter_of(ans) -> str | None:
    if ans is None:
        return None
    s = str(ans).strip().upper()
    m = re.search(r"[A-E]", s)
    return m.group(0) if m else None


def parse_st065(irt_by_text: dict[str, dict]) -> list[dict]:
    rows = []
    unmatched = 0
    sources = []
    for run_dir in sorted(MAB_OUT.glob("run-*")):
        medqa_dir = run_dir / "medqa"
        if medqa_dir.is_dir():
            sources.append((run_dir.name, medqa_dir))
    for bl in sorted(MAB_BASELINES.iterdir()):
        for run_dir in sorted((bl / "output").glob("run-*")):
            medqa_dir = run_dir / "medqa"
            if medqa_dir.is_dir():
                sources.append((f"{bl.name}/{run_dir.name}", medqa_dir))

    import hashlib
    seen_md5 = set()   # baselines/ duplicates the main output/ files byte-for-byte; dedupe by content
    dupes = 0
    for source, medqa_dir in sources:
        for path in sorted(medqa_dir.glob("*.json")):
            backbone, split, method = parse_method(path.name)
            try:
                raw = path.read_bytes()
            except Exception as e:
                print(f"  ST065: skip {path.name}: {e}")
                continue
            digest = hashlib.md5(raw).hexdigest()
            if digest in seen_md5:
                dupes += 1
                continue
            seen_md5.add(digest)
            try:
                data = json.loads(raw)
            except Exception as e:
                print(f"  ST065: skip {path.name}: {e}")
                continue
            if not isinstance(data, list):
                continue
            for item in data:
                q = item.get("question", "")
                tier_rec = lookup_tier(irt_by_text, q)
                if tier_rec is None:
                    unmatched += 1
                    continue
                pred = letter_of(item.get("predicted_answer"))
                gold = letter_of(item.get("answer_idx"))
                correct = (pred == gold) if (pred and gold) else None
                tokens = item.get("token_usage") or {}
                rows.append({
                    "study": "ST065",
                    "source": source,
                    "backbone": backbone,
                    "split": split,
                    "method": method,
                    "item_id": tier_rec["item_id"],
                    "b_mean": tier_rec["b_mean"],
                    "tier": tier_rec["tier"],
                    "predicted": pred,
                    "gold": gold,
                    "correct": correct,
                    "prompt_tokens": tokens.get("prompt_tokens"),
                    "completion_tokens": tokens.get("completion_tokens"),
                    "time_s": item.get("time_elapsed"),
                })
    if unmatched:
        print(f"  ST065: {unmatched} items unmatched to IRT (kept out)")
    if dupes:
        print(f"  ST065: {dupes} duplicate files skipped (baselines/ copies of output/)")
    return rows


# ---------------------------------------------------------------- ST063 structural cost


def parse_st063_structural() -> list[dict]:
    """Structural cost per MedAgentBoard method: agents, rounds, opinions, samples, wall time.

    Each method's case_history has a different shape (MDAgents: recruited_info; ReConcile:
    discussion_history; SingleLLM: raw_responses; ColaCare/MedAgent: rounds with opinions), so the
    counts are method-specific and processing_time is taken from whichever field exists.
    """
    rows = []
    logs_root = ALIGN / "MedAgentBoard_logs" / "MedAgentBoard" / "logs" / "medqa" / "MedQA" / "multiple_choice"
    if not logs_root.is_dir():
        print("  ST063: logs not found, skipping structural cost")
        return rows
    for method_dir in sorted(logs_root.iterdir()):
        if not method_dir.is_dir():
            continue
        method = method_dir.name
        n = 0
        agents_t, rounds_t, opinions_t, samples_t, time_t = [], [], [], [], []
        for path in sorted(method_dir.glob("*-result.json")):
            try:
                data = json.loads(path.read_text())
            except Exception:
                continue
            n += 1
            ch = data.get("case_history") or {}

            # wall time (field name differs by method)
            t = data.get("processing_time_seconds")
            if t is None:
                t = ch.get("processing_time") if isinstance(ch, dict) else None
            if isinstance(t, (int, float)) and t > 0:
                time_t.append(float(t))

            if method.startswith("SingleLLM"):
                # samples = number of generations (1 for zero/few-shot, k for SC methods)
                raw = ch.get("raw_responses") or ch.get("individual_responses") or []
                if isinstance(raw, list) and raw:
                    samples_t.append(len(raw))
            elif method == "MDAgents":
                rec = data.get("recruited_info") or []
                if isinstance(rec, list) and rec:
                    agents_t.append(len(rec))
            elif method == "ReConcile":
                dh = ch.get("discussion_history") if isinstance(ch, dict) else None
                if isinstance(dh, list) and dh:
                    rounds_t.append(len(dh))
            else:
                # ColaCare / ColaCare_diverseLLMs / MedAgent: rounds of opinions
                rounds = ch.get("rounds") if isinstance(ch, dict) else None
                if isinstance(rounds, list) and rounds:
                    rounds_t.append(len(rounds))
                    ops = sum(len(r.get("opinions") or []) for r in rounds if isinstance(r, dict))
                    opinions_t.append(ops)

        def avg(lst):
            return round(statistics.mean(lst), 2) if lst else None

        rows.append({
            "study": "ST063",
            "method": method,
            "n_files": n,
            "avg_agents_recruited": avg(agents_t),
            "avg_rounds_per_item": avg(rounds_t),
            "avg_opinions_per_item": avg(opinions_t),
            "avg_samples_per_item": avg(samples_t),
            "avg_processing_time_s": avg(time_t),
        })
    return rows


# ---------------------------------------------------------------- aggregation


def tier_stats(records, correct_key="correct", group_keys=("method",)):
    """Aggregate accuracy by group x tier."""
    agg = defaultdict(lambda: defaultdict(lambda: {"n": 0, "c": 0}))
    for r in records:
        if r.get(correct_key) is None:
            continue
        gkey = tuple(r.get(k, "?") for k in group_keys)
        agg[gkey][r["tier"]]["n"] += 1
        agg[gkey][r["tier"]]["c"] += int(bool(r[correct_key]))
    out = {}
    for gkey, tiers in agg.items():
        out[gkey] = {}
        for tier in ("easy", "medium", "hard"):
            t = tiers.get(tier, {"n": 0, "c": 0})
            acc = 100 * t["c"] / t["n"] if t["n"] else None
            out[gkey][tier] = {"acc": acc, "n": t["n"], "correct": t["c"]}
        all_n = sum(t["n"] for t in tiers.values())
        all_c = sum(t["c"] for t in tiers.values())
        out[gkey]["overall"] = {"acc": 100 * all_c / all_n if all_n else None, "n": all_n}
    return out


def cost_stats_st065(rows):
    """Mean tokens and time by backbone x method (overall and by tier)."""
    agg = defaultdict(lambda: {"overall": {"pt": [], "ct": [], "t": []},
                               "tiers": defaultdict(lambda: {"pt": [], "ct": []})})
    for r in rows:
        if r.get("prompt_tokens") is None and r.get("completion_tokens") is None:
            continue
        key = (r["backbone"], r["method"])
        pt = r.get("prompt_tokens") or 0
        ct = r.get("completion_tokens") or 0
        agg[key]["overall"]["pt"].append(pt)
        agg[key]["overall"]["ct"].append(ct)
        if r.get("time_s"):
            agg[key]["overall"]["t"].append(r["time_s"])
        agg[key]["tiers"][r["tier"]]["pt"].append(pt)
        agg[key]["tiers"][r["tier"]]["ct"].append(ct)
    out = []
    for (backbone, method), d in sorted(agg.items()):
        o = d["overall"]
        total_tokens = [p + c for p, c in zip(o["pt"], o["ct"])]
        row = {
            "backbone": backbone,
            "method": method,
            "n": len(total_tokens),
            "mean_prompt_tokens": round(statistics.mean(o["pt"]), 0) if o["pt"] else None,
            "mean_completion_tokens": round(statistics.mean(o["ct"]), 0) if o["ct"] else None,
            "mean_total_tokens": round(statistics.mean(total_tokens), 0) if total_tokens else None,
            "mean_time_s": round(statistics.mean(o["t"]), 1) if o["t"] else None,
        }
        for tier in ("easy", "medium", "hard"):
            td = d["tiers"].get(tier)
            if td and td["pt"]:
                row[f"mean_total_tokens_{tier}"] = round(statistics.mean(
                    [p + c for p, c in zip(td["pt"], td["ct"])]), 0)
        out.append(row)
    return out


# ---------------------------------------------------------------- main


def main():
    print("Loading IRT reference...")
    irt_by_text, _ = load_irt_map()
    print(f"  {len(irt_by_text)} questions mapped")

    print("Parsing ST008 MCC logs...")
    mcc_rows = parse_st008(irt_by_text)
    print(f"  {len(mcc_rows)} cases parsed")

    print("Parsing ST065 MedicalAgentsBench outputs...")
    mab_rows = parse_st065(irt_by_text)
    print(f"  {len(mab_rows)} items parsed")

    print("Parsing ST063 structural costs...")
    mab_struct = parse_st063_structural()
    print(f"  {len(mab_struct)} methods with structural cost")

    # ---- write per-item CSVs
    with (HERE / "st008_mcc_per_item.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(mcc_rows[0].keys()) if mcc_rows else ["empty"])
        w.writeheader()
        w.writerows(mcc_rows)

    with (HERE / "st065_per_item.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(mab_rows[0].keys()) if mab_rows else ["empty"])
        w.writeheader()
        w.writerows(mab_rows)

    with (HERE / "st063_structural_cost.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["study", "method", "n_files", "avg_agents_recruited",
                                          "avg_rounds_per_item", "avg_opinions_per_item",
                                          "avg_samples_per_item", "avg_processing_time_s"])
        w.writeheader()
        w.writerows(mab_struct)

    # ---- ST008: individual-model vs consensus by tier (gold_option now parsed per case)
    mcc_model_acc = defaultdict(lambda: defaultdict(lambda: {"n": 0, "c": 0}))
    mcc_cons_acc = defaultdict(lambda: {"n": 0, "c": 0})
    for r in mcc_rows:
        gold = r.get("gold_option")
        if gold is not None:
            for model_key, label in (("gpt_choice", "GPT"), ("qwen_choice", "Qwen"),
                                     ("deepseek_choice", "DeepSeek-R1")):
                choice = r.get(model_key)
                if choice is None:
                    continue
                d = mcc_model_acc[label][r["tier"]]
                d["n"] += 1
                d["c"] += int(choice == gold)
        if r.get("consensus_correct") is not None:
            d = mcc_cons_acc[r["tier"]]
            d["n"] += 1
            d["c"] += int(bool(r["consensus_correct"]))

    # ---- ST065: accuracy by backbone x method x tier (use 'test' split where both exist to avoid
    #      hard-subset selection bias; keep both splits in the CSV)
    mab_acc = tier_stats(mab_rows, group_keys=("backbone", "method", "split"))

    # ---- write summary CSV
    summary_rows = []
    for gkey, tiers in sorted(mab_acc.items()):
        backbone, method, split = gkey
        row = {"study": "ST065", "backbone": backbone, "method": method, "split": split}
        for tier in ("easy", "medium", "hard", "overall"):
            row[f"acc_{tier}"] = round(tiers[tier]["acc"], 1) if tiers[tier]["acc"] is not None else ""
            row[f"n_{tier}"] = tiers[tier]["n"]
        summary_rows.append(row)
    for label, tiers in sorted(mcc_model_acc.items()):
        row = {"study": "ST008", "backbone": "GPT+Qwen+DeepSeek-R1", "method": f"single:{label}", "split": "test"}
        for tier in ("easy", "medium", "hard"):
            d = tiers.get(tier, {"n": 0, "c": 0})
            row[f"acc_{tier}"] = round(100 * d["c"] / d["n"], 1) if d["n"] else ""
            row[f"n_{tier}"] = d["n"]
        row["acc_overall"] = ""
        row["n_overall"] = ""
        summary_rows.append(row)
    row = {"study": "ST008", "backbone": "GPT+Qwen+DeepSeek-R1", "method": "MCC_consensus", "split": "test"}
    for tier in ("easy", "medium", "hard"):
        d = mcc_cons_acc.get(tier, {"n": 0, "c": 0})
        row[f"acc_{tier}"] = round(100 * d["c"] / d["n"], 1) if d["n"] else ""
        row[f"n_{tier}"] = d["n"]
    row["acc_overall"] = ""
    row["n_overall"] = ""
    summary_rows.append(row)

    with (HERE / "rq_summary.csv").open("w", newline="") as f:
        fields = ["study", "backbone", "method", "split"] + \
                 [f"{k}_{t}" for t in ("easy", "medium", "hard", "overall") for k in ("acc", "n")]
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(summary_rows)

    # ---- cost table for ST065
    cost_rows = cost_stats_st065(mab_rows)
    with (HERE / "st065_cost_by_method.csv").open("w", newline="") as f:
        if cost_rows:
            w = csv.DictWriter(f, fieldnames=list(cost_rows[0].keys()))
            w.writeheader()
            w.writerows(cost_rows)

    # ---- print a quick console summary
    print("\n=== ST008 MCC: accuracy by tier ===")
    print(f"{'method':<22} {'easy':>8} {'medium':>8} {'hard':>8}")
    for label in ("GPT", "Qwen", "DeepSeek-R1"):
        tiers = mcc_model_acc[label]
        line = f"{label:<22}"
        for tier in ("easy", "medium", "hard"):
            d = tiers.get(tier, {"n": 0, "c": 0})
            line += f" {100*d['c']/d['n']:>6.1f}%({d['n']:>3})" if d["n"] else f" {'--':>10}"
        print(line)
    line = f"{'MCC_consensus':<22}"
    for tier in ("easy", "medium", "hard"):
        d = mcc_cons_acc.get(tier, {"n": 0, "c": 0})
        line += f" {100*d['c']/d['n']:>6.1f}%({d['n']:>3})" if d["n"] else f" {'--':>10}"
    print(line)

    print("\n=== ST065: top methods by overall accuracy (test split) ===")
    test_split = {k: v for k, v in mab_acc.items() if k[2] == "test"}
    ranked = sorted(test_split.items(), key=lambda kv: -(kv[1]["overall"]["acc"] or 0))
    print(f"{'backbone':<26} {'method':<16} {'easy':>7} {'medium':>7} {'hard':>7} {'overall':>8} {'n':>5}")
    for (backbone, method, split), tiers in ranked[:24]:
        print(f"{backbone:<26} {method:<16} "
              f"{tiers['easy']['acc'] or 0:>6.1f}% {tiers['medium']['acc'] or 0:>6.1f}% "
              f"{tiers['hard']['acc'] or 0:>6.1f}% {tiers['overall']['acc'] or 0:>7.1f}% {tiers['overall']['n']:>5}")

    print("\n=== ST063 structural cost ===")
    print(f"{'method':<28} {'files':>5} {'agents':>7} {'rounds':>7} {'opinions':>8} "
          f"{'samples':>8} {'time_s':>8}")
    for r in mab_struct:
        print(f"  {r['method']:<26} {r['n_files']:>5} {str(r['avg_agents_recruited'] or '--'):>7} "
              f"{str(r['avg_rounds_per_item'] or '--'):>7} {str(r['avg_opinions_per_item'] or '--'):>8} "
              f"{str(r['avg_samples_per_item'] or '--'):>8} {str(r['avg_processing_time_s'] or '--'):>8}")

    print(f"\nWrote: st008_mcc_per_item.csv, st065_per_item.csv, st063_structural_cost.csv, "
          f"rq_summary.csv, st065_cost_by_method.csv in {HERE}")


if __name__ == "__main__":
    main()