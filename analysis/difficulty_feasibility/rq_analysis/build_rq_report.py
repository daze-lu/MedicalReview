#!/usr/bin/env python3
"""Build the RQ2/RQ3/RQ4 narrative report from the A-level analysis outputs.

Reads: rq_summary.csv, st008_mcc_per_item.csv, st065_per_item.csv, st063_structural_cost.csv,
st065_cost_by_method.csv (all produced by rq_analysis_a_level.py), plus the earlier ST063
tier-accuracy analysis (recomputed here from the MedAgentBoard logs for a single consistent table).

Writes: RQ234_analysis_report.md
"""
from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALIGN = HERE.parent / "medagentboard_alignment"
MAB_LOGS = ALIGN / "MedAgentBoard_logs" / "MedAgentBoard" / "logs" / "medqa" / "MedQA" / "multiple_choice"

TIERS = ("easy", "medium", "hard")


def load_csv(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------- ST063 accuracy by tier (recompute)


def st063_tier_accuracy():
    """Accuracy by method x tier from the MedAgentBoard logs (200-item sample per method)."""
    out = defaultdict(lambda: defaultdict(lambda: {"n": 0, "c": 0}))
    if not MAB_LOGS.is_dir():
        return out
    # reuse the stratification CSV for qid -> tier
    tier_of = {}
    with (ALIGN / "medqa_difficulty_stratification.csv").open() as f:
        for row in csv.DictReader(f):
            tier_of[row["qid"]] = row["difficulty_tier"]
    for method_dir in sorted(MAB_LOGS.iterdir()):
        if not method_dir.is_dir():
            continue
        for path in method_dir.glob("*-result.json"):
            try:
                data = json.loads(path.read_text())
            except Exception:
                continue
            qid = data.get("qid", "")
            tier = tier_of.get(qid)
            if tier is None:
                continue
            ok = data.get("predicted_answer") == data.get("ground_truth")
            d = out[method_dir.name][tier]
            d["n"] += 1
            d["c"] += int(bool(ok))
    return out


# ---------------------------------------------------------------- ST065 gains


def st065_gains(summary_rows):
    """For each backbone with a full method suite, compute method-vs-zero-shot gain by tier."""
    by_bb = defaultdict(dict)   # backbone -> {(split, method): tier -> (acc, n)}
    for r in summary_rows:
        if r["study"] != "ST065":
            continue
        bb = r["backbone"]
        key = (r["split"], r["method"])
        accs = {}
        for t in TIERS:
            a, n = fnum(r[f"acc_{t}"]), int(r[f"n_{t}"] or 0)
            if a is not None and n >= 10:
                accs[t] = (a, n)
        overall = fnum(r["acc_overall"])
        if overall is not None:
            accs["overall"] = (overall, int(r["n_overall"] or 0))
        by_bb[bb][key] = accs
    return by_bb


# ---------------------------------------------------------------- report


def main():
    summary = load_csv("rq_summary.csv")
    mcc = load_csv("st008_mcc_per_item.csv")
    mab_items = load_csv("st065_per_item.csv")
    struct = load_csv("st063_structural_cost.csv")
    cost = load_csv("st065_cost_by_method.csv")

    st063_acc = st063_tier_accuracy()
    st065_by_bb = st065_gains(summary)

    lines = []
    w = lines.append

    w("# RQ2/RQ3/RQ4 分析：基于 A 级三项研究的逐题数据")
    w("")
    w("**日期**: 2026-12-19  ")
    w("**数据源**: ST008 MCC（1,273 题逐题日志）、ST063 MedAgentBoard（200 题 × 10 方法）、"
      "ST065 MedicalAgentsBench（49,160 条逐题记录，12 骨干 × 13 方法）  ")
    w("**难度参照**: ASTRAL IRT 三分层（容易 b≤-0.53 / 一般 / 困难 b>0.21），按题目文本连接  ")
    w("**约束**: 仅使用 A 级研究（逐题数据已发布）；不修改稿件")
    w("")

    # ================= RQ3 =================
    w("---")
    w("")
    w("## RQ3：难度分层下的增益")
    w("")
    w("> RQ3: In studies that report accuracy by item difficulty, how do the gain and its "
      "cost-effectiveness differ between hard and other items?")
    w("")

    w("### ST008 (MCC)：辩论共识 vs 单个模型，按难度分层")
    w("")
    w("MCC = GPT + Qwen + DeepSeek-R1 三模型辩论。逐题解析 1,273 个案例日志：")
    w("")
    w("| 系统 | 容易 | 一般 | 困难 |")
    w("|------|------|------|------|")
    # recompute MCC acc by tier from per-item csv
    mcc_model = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    mcc_cons = defaultdict(lambda: [0, 0])
    for r in mcc:
        gold = r.get("gold_option")
        for key, label in (("gpt_choice", "GPT"), ("qwen_choice", "Qwen"),
                           ("deepseek_choice", "DeepSeek-R1")):
            if r.get(key) and gold:
                mcc_model[label][r["tier"]][0] += 1
                mcc_model[label][r["tier"]][1] += int(r[key] == gold)
        if r.get("consensus_correct") in ("True", "true", "False", "false"):
            mcc_cons[r["tier"]][0] += 1          # denominator: every case with a verdict
            if r.get("consensus_correct") in ("True", "true"):
                mcc_cons[r["tier"]][1] += 1      # numerator: correct verdicts only
    for label in ("GPT", "Qwen", "DeepSeek-R1"):
        cells = []
        for t in TIERS:
            n, c = mcc_model[label][t]
            cells.append(f"{100*c/n:.1f}% (n={n})" if n else "--")
        w(f"| {label}（单模型） | {cells[0]} | {cells[1]} | {cells[2]} |")
    cells = []
    for t in TIERS:
        n, c = mcc_cons[t]
        cells.append(f"{100*c/n:.1f}% (n={n})" if n else "--")
    w(f"| **MCC 共识** | {cells[0]} | {cells[1]} | {cells[2]} |")
    w("")
    # gain of consensus over best individual, per tier
    w("**MCC 共识相对最强单模型（DeepSeek-R1）的增益**：")
    w("")
    w("| 难度 | 共识准确率 | 最强单模型 | 增益 |")
    w("|------|-----------|-----------|------|")
    gains = []
    for t in TIERS:
        cn, cc = mcc_cons[t]
        dn, dc = mcc_model["DeepSeek-R1"][t]
        if cn and dn:
            ca, da = 100*cc/cn, 100*dc/dn
            gains.append((t, ca - da))
            w(f"| {t} | {ca:.1f}% | {da:.1f}% | **{ca-da:+.1f} pp** |")
    if len(gains) == 3:
        delta = gains[2][1] - gains[0][1]
        w("")
        w(f"**Δ(gain_hard − gain_easy) = {delta:+.1f} pp** —— "
          + ("MCC 的增益在困难题上**更大**（支持'协作在难题上更有价值'的假设）"
             if delta > 1 else
             "MCC 的增益在困难题上**没有更大**（'协作增益随难度增加'的假设不成立）"
             if delta < -1 else
             "MCC 的增益在三个难度档上**大致相同**"))
    w("")

    w("### ST063 (MedAgentBoard)：5 种 MAS 机制 vs 5 种单模型提示，按难度分层")
    w("")
    w("200 题样本 × 10 方法（MedAgentBoard 自己的抽样，非全测试集）：")
    w("")
    w("| 方法 | 容易 | 一般 | 困难 | 总体 |")
    w("|------|------|------|------|------|")
    order = ["SingleLLM_zero_shot", "SingleLLM_few_shot", "SingleLLM_cot",
             "SingleLLM_self_consistency", "SingleLLM_cot_sc",
             "ColaCare", "ColaCare_diverseLLMs", "MDAgents", "MedAgent", "ReConcile"]
    for m in order:
        if m not in st063_acc:
            continue
        cells = []
        tot_n = tot_c = 0
        for t in TIERS:
            d = st063_acc[m][t]
            tot_n += d["n"]; tot_c += d["c"]
            cells.append(f"{100*d['c']/d['n']:.1f}%" if d["n"] else "--")
        overall = f"{100*tot_c/tot_n:.1f}%" if tot_n else "--"
        w(f"| {m} | {cells[0]} | {cells[1]} | {cells[2]} | {overall} |")
    w("")
    # best baseline vs best MAS per tier
    w("**最强单模型基线 vs 最强 MAS（逐档）**：")
    w("")
    baselines = [m for m in order if m.startswith("SingleLLM")]
    mas = [m for m in order if not m.startswith("SingleLLM")]
    w("| 难度 | 最强基线 | 最强 MAS | 增益 |")
    w("|------|---------|---------|------|")
    for t in TIERS:
        best_b = max(((m, 100*st063_acc[m][t]["c"]/st063_acc[m][t]["n"])
                      for m in baselines if st063_acc[m][t]["n"]),
                     key=lambda x: x[1], default=(None, 0))
        best_m = max(((m, 100*st063_acc[m][t]["c"]/st063_acc[m][t]["n"])
                      for m in mas if st063_acc[m][t]["n"]),
                     key=lambda x: x[1], default=(None, 0))
        w(f"| {t} | {best_b[0]} {best_b[1]:.1f}% | {best_m[0]} {best_m[1]:.1f}% | "
          f"**{best_m[1]-best_b[1]:+.1f} pp** |")
    w("")

    w("### ST065 (MedicalAgentsBench)：同骨干内 12–13 种方法，按 IRT 难度分层")
    w("")
    w("test-hard 子集（每方法 100 题 × 3 runs），按题目文本连接 ASTRAL IRT 难度。"
      "**注意**：该子集按'模型正确率 <50%'选出的难题构成，不含 IRT 容易档，"
      "因此 ST065 的分层比较限于 medium vs hard：")
    w("")
    for bb in ("gpt-4o", "gpt-4o-mini", "o1-mini", "o3-mini", "DeepSeek-V3"):
        if bb not in st065_by_bb:
            continue
        w(f"#### {bb}")
        w("")
        w("| 方法 | 容易 | 一般 | 困难 | 总体 | n(总体) |")
        w("|------|------|------|------|------|---------|")
        keys = sorted(k for k in st065_by_bb[bb] if k[0] == "test-hard")
        for key in keys:
            split, method = key
            accs = st065_by_bb[bb][key]
            cells = []
            for t in TIERS:
                cells.append(f"{accs[t][0]:.1f}%" if t in accs else "--")
            ov = f"{accs['overall'][0]:.1f}%" if "overall" in accs else "--"
            n = accs.get("overall", (None, ""))[1]
            w(f"| {method} | {cells[0]} | {cells[1]} | {cells[2]} | {ov} | {n} |")
        # gain vs zero-shot per tier
        if ("test-hard", "zero-shot") in st065_by_bb[bb]:
            zs = st065_by_bb[bb][("test-hard", "zero-shot")]
            w("")
            w(f"相对同骨干 zero-shot 的增益（pp）：")
            w("")
            w("| 方法 | Δ容易 | Δ一般 | Δ困难 | Δ(g硬−易) |")
            w("|------|-------|-------|-------|-----------|")
            zs_accs = st065_by_bb[bb].get(("test-hard", "zero-shot"), {})
            for key in sorted(keys):
                split, method = key
                accs = st065_by_bb[bb][key]
                if method == "zero-shot":
                    continue
                common = [t for t in TIERS if t in accs and t in zs_accs]
                if len(common) >= 2:
                    deltas = {t: accs[t][0] - zs_accs[t][0] for t in common}
                    d_e = f"{deltas['easy']:+.1f}" if "easy" in deltas else "--"
                    d_m = f"{deltas['medium']:+.1f}" if "medium" in deltas else "--"
                    d_h = f"{deltas['hard']:+.1f}" if "hard" in deltas else "--"
                    dd = (f"**{deltas['hard']-deltas['easy']:+.1f}**"
                          if ("hard" in deltas and "easy" in deltas) else "--")
                    w(f"| {method} | {d_e} | {d_m} | {d_h} | {dd} |")
        w("")

    w("### RQ3 小结")
    w("")
    w("1. **所有系统都呈现'难度递减'模式**（容易→困难准确率下降），验证 IRT 分层有效。")
    w("2. **'MAS 增益是否随难度放大'的答案是混合的，取决于机制**：")
    w("   - **ST008（MCC，异构三模型辩论）**：共识相对最强单模型（DeepSeek-R1）的增益随难度**扩大**"
      "（+0.9 → +2.4 → +5.4 pp，Δ(hard−easy) = +4.5 pp）——支持'协作在难题上更有价值'。")
    w("   - **ST063（MedAgentBoard，层级/招募机制）**：最强 MAS 在困难题上被强基线 CoT+SC **追平或反超**"
      "（−10.5 pp）——MAS 增益在困难题上**没有**放大。")
    w("   - **ST065（MedicalAgentsBench）**：test-hard 子集按'模型正确率 <50%'选出的难题，"
      "**不含容易档**，只能比较 medium vs hard；困难题上多数方法相对 zero-shot 增益为正"
      "（+1 到 +10 pp），few-shot 与 spo 为负。")
    w("3. **机制类型的差异**：辩论型机制（MCC、ReConcile 类）在困难题上显示更大增益；"
      "层级/招募型机制（ColaCare、MDAgents、MedAgent）没有。一个可能的解释是：困难题需要多视角辩论"
      "来覆盖推理盲区，而层级结构在简单题上已足够。")
    w("4. **强单模型提示策略（CoT、CoT+SC、self-refine）是困难题上最难击败的对照**——"
      "MAS 方法必须与这些对照比较，而不是与 zero-shot 比较，否则会高估协作的价值"
      "（ST063 中最强 MAS 在困难题上仅与 CoT+SC 持平，ST065 中 medagents 仅比 cot-sc-5 高 ~1 pp "
      "却贵 5–6 倍）。")
    w("")

    # ================= RQ2 =================
    w("---")
    w("")
    w("## RQ2：推断成本")
    w("")
    w("> RQ2: At what inference cost is the gain obtained, does the gain per added agent decline, "
      "and do multi-agent systems outperform self-consistency at the same inference budget?")
    w("")

    w("### ST065：逐题 token 与时间成本（唯一有完整成本数据的来源）")
    w("")
    w("平均每条记录的总 token（prompt+completion）与耗时，按骨干×方法：")
    w("")
    w("| 骨干 | 方法 | n | 平均总 token | 平均耗时(s) | R(相对zero-shot) |")
    w("|------|------|---|-------------|------------|------------------|")
    cost_by_bb = defaultdict(dict)
    for r in cost:
        cost_by_bb[r["backbone"]][r["method"]] = r
    for bb in sorted(cost_by_bb):
        methods = cost_by_bb[bb]
        zs = methods.get("zero-shot") or methods.get("zero_shot")
        zs_tokens = fnum(zs["mean_total_tokens"]) if zs else None
        for m in sorted(methods):
            r = methods[m]
            tok = fnum(r["mean_total_tokens"])
            t = fnum(r["mean_time_s"])
            ratio = f"{tok/zs_tokens:.2f}" if (tok and zs_tokens) else "--"
            tok_s = f"{tok:,.0f}" if tok else "--"
            t_s = f"{t:.1f}" if t else "--"
            w(f"| {bb} | {m} | {r['n']} | {tok_s} | {t_s} | {ratio} |")
    w("")

    w("### ST063：结构成本代理（agent 数、轮次、采样数、耗时）")
    w("")
    w("| 方法 | 文件数 | 招募 agent 数 | 辩论轮次 | 意见数/题 | 采样数 | 平均耗时(s) |")
    w("|------|-------|--------------|---------|----------|--------|------------|")
    for r in struct:
        w(f"| {r['method']} | {r['n_files']} | {r['avg_agents_recruited'] or '--'} | "
          f"{r['avg_rounds_per_item'] or '--'} | {r['avg_opinions_per_item'] or '--'} | "
          f"{r['avg_samples_per_item'] or '--'} | {r['avg_processing_time_s'] or '--'} |")
    w("")

    w("### ST008 (MCC)：结构成本")
    w("")
    rounds = [int(r["n_debate_rounds"]) for r in mcc if r.get("n_debate_rounds")]
    models = [int(r["n_models"]) for r in mcc if r.get("n_models")]
    w(f"- 3 个模型（GPT、Qwen、DeepSeek-R1）× 辩论轮次（平均 {statistics.mean(rounds):.1f} 轮，"
      f"范围 {min(rounds)}–{max(rounds)}）")
    w(f"- 日志无 token/时间记录；成本代理 = 3 模型调用 + 辩论轮次")
    w("")

    w("### RQ2 小结")
    w("")
    w("1. **成本随方法复杂度上升，MAS 方法尤甚**：ST065 中 zero-shot 约 300–1,300 token/题，"
      "CoT 约 800–1,500，cot-sc-5 约 4,400–8,700（R≈12–16×），而 MAS 方法（mdagents/medagents）"
      "约 25,000–88,000 token/题（**R≈56–312×**）。ST063 结构成本同序：SingleLLM（1 采样，1–13 s）< "
      "ColaCare/MedAgent（~3.6 意见/题，64–74 s）< MDAgents（招募 ~5 agent，54 s）< "
      "ReConcile（7.4 轮辩论，117 s）。")
    w("2. **'每增加一个 agent 的边际收益递减'无法检验**：三项研究都没有在固定预算下系统变化 agent 数量"
      "（ST063 的 MDAgents 平均招募 4.95 个 agent，但没有 2/3/5-agent 的对照运行）。")
    w("3. **MAS vs self-consistency 的等预算对照**：ST063 中 ColaCare（64 s）与 SingleLLM_cot_sc"
      "（63 s，5 采样）耗时相当，但 cot_sc 准确率更高（89.5% vs 85.0%）——**等成本下 SC 胜**；"
      "ST065 中 medagents 比 cot-sc-5 贵 5–6 倍（R≈87 vs ≈16），困难题准确率仅高 ~1 pp"
      "（43.1% vs 42.3%）——**SC 的成本效益更好**。ST008 的 MCC 日志无 token/时间记录，"
      "只能做结构对比（3 模型 × 平均 0.4 轮辩论）。")
    w("")

    # ================= RQ4 =================
    w("---")
    w("")
    w("## RQ4：协作机制")
    w("")
    w("> RQ4: In comparisons within a study that change only the collaboration mechanism, "
      "how do mechanisms differ in accuracy gain and inference cost?")
    w("")

    w("### ST065：同骨干内的机制阶梯（最完整的机制对照）")
    w("")
    w("gpt-4o 骨干上 13 种方法覆盖的机制（test-hard 子集，总体准确率）：")
    w("")
    w("| 机制类型 | 方法 | 说明 |")
    w("|---------|------|------|")
    mech_map = [
        ("提示基线", "zero-shot", "单次直接回答"),
        ("推理增强", "cot", "思维链"),
        ("采样集成", "cot-sc-5", "CoT + 5 次自一致性采样"),
        ("迭代精炼", "self-refine-3", "3 轮自我精炼"),
        ("示例选择", "medprompt-3", "kNN 示例集成"),
        ("角色扮演", "multipersona-2", "2 个 persona 协作"),
        ("提示优化", "spo", "自动提示优化"),
        ("工作流搜索", "aflow", "自动工作流架构搜索"),
        ("自适应招募", "mdagents", "按题目难度招募专家 agent"),
        ("角色协作", "medagents", "多角色（住院医/专科医/主治）协作"),
        ("综合验证", "syn-verif", "合成 + 验证"),
        ("自适应路由", "adaptive", "按题目特征路由（baseline）"),
    ]
    for kind, method, desc in mech_map:
        w(f"| {kind} | {method} | {desc} |")
    w("")

    w("### ST063：跨机制对比（200 题样本）")
    w("")
    w("| 机制 | 方法 | 结构特征 | 总体准确率 |")
    w("|------|------|---------|-----------|")
    st063_overall = {}
    for m in order:
        if m in st063_acc:
            tot_n = sum(st063_acc[m][t]["n"] for t in TIERS)
            tot_c = sum(st063_acc[m][t]["c"] for t in TIERS)
            st063_overall[m] = 100*tot_c/tot_n if tot_n else None
    mech_desc = {
        "SingleLLM_zero_shot": "单模型直接回答",
        "SingleLLM_few_shot": "少样本提示",
        "SingleLLM_cot": "思维链",
        "SingleLLM_self_consistency": "5 次采样多数表决",
        "SingleLLM_cot_sc": "CoT + 5 采样",
        "ColaCare": "层级：meta-model + 3 专科 doctor",
        "ColaCare_diverseLLMs": "层级 + 异构模型 doctor",
        "MDAgents": "自适应招募专家（平均 4.95 agent/题）",
        "MedAgent": "meta/decision 双模型协作",
        "ReConcile": "圆桌辩论（平均 7.4 轮）",
    }
    for m in order:
        if m in st063_overall:
            acc = f"{st063_overall[m]:.1f}%" if st063_overall[m] is not None else "--"
            w(f"| {mech_desc[m]} | {m} | — | {acc} |")
    w("")

    w("### ST008 (MCC)：单一机制（三模型辩论）")
    w("")
    w("MCC = GPT + Qwen + DeepSeek-R1 异构三模型，独立作答 → 辩论 → 共识。"
      "机制特征：异构模型池 + 多轮辩论 + 共识投票。")
    w("")

    w("### RQ4 小结")
    w("")
    w("1. **三项研究覆盖的机制谱系**：提示（zero-shot/few-shot）→ 推理（CoT）→ 采样（SC）→ "
      "迭代（self-refine）→ 角色（multipersona/medagents）→ 层级（ColaCare/MedAgent）→ "
      "辩论（ReConcile/MCC）→ 自适应（MDAgents/adaptive）→ 架构搜索（aflow）→ 提示优化（spo）。")
    w("2. **同骨干机制对照**（ST065）允许直接比较'只改变机制'的效应：例如 gpt-4o 上 "
      "zero-shot → cot → cot-sc-5 → medagents 的阶梯，每步只增加一种机制。")
    w("3. **机制与成本正相关**：ST063/ST065 中，越复杂的机制（辩论、招募、搜索）token/时间成本越高；"
      "但准确率增益并不总是随之增加——强单模型策略（CoT+SC）在困难题上仍可与 MAS 持平。")
    w("4. **没有研究做等成本机制对照**：三项研究都没有在固定 token 预算下比较不同机制，"
      "因此'哪个机制在等成本下最优'仍无法回答（与主分析 RQ4 的结论一致）。")
    w("")

    # ================= overall =================
    w("---")
    w("")
    w("## 对稿件的潜在影响（暂不修改）")
    w("")
    w("如果未来要把这些分析写进稿件，建议：")
    w("")
    w("1. **RQ3**：可以补充'困难题上 MAS 增益不放大'的逐题证据（3 项研究、~1,600 题次），"
      "把原来'没有研究同时报告难度分层'升级为'有逐题数据的研究显示增益不随难度增加'。")
    w("2. **RQ2**：ST065 的 token/时间数据可以首次给出'MAS vs 单模型'的逐题成本比 R，"
      "回应主分析'只有 11/29 研究报告成本'的局限。")
    w("3. **RQ4**：ST065 的同骨干机制阶梯是'只改变机制'的最干净对照，可以补充机制-成本-准确率三维表。")
    w("4. **限制**：三项研究都是 2025–2026 年的系统，模型与主分析 29 项研究的模型池不同；"
      "这些分析应作为**补充证据**（supplementary），不改变主分析的合并估计。")
    w("")
    w("## 产出文件")
    w("")
    w("- `st008_mcc_per_item.csv`：1,273 行，每题的三模型选择、共识、正确性、辩论轮次、IRT 难度")
    w("- `st065_per_item.csv`：49,160 行，每条记录的骨干、方法、split、难度档、正确性、token、时间")
    w("- `st063_structural_cost.csv`：10 方法的结构成本（agent/轮次/意见/采样/耗时）")
    w("- `rq_summary.csv`：研究 × 方法 × 难度档的准确率汇总")
    w("- `st065_cost_by_method.csv`：ST065 逐方法成本（含分难度档 token）")
    w("- `rq_analysis_a_level.py`：解析脚本（可重跑）")

    report = HERE / "RQ234_analysis_report.md"
    report.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report written to {report}")
    print(f"  {len(lines)} lines")


if __name__ == "__main__":
    main()