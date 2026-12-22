#!/usr/bin/env python3
"""Reconcile ST009 and ST069 into this STAGING folder.

Nothing here is read by the analysis: load_reconciled() reads extraction/v2/reconciled/ only.
Accuracies are typed from the papers' tables (P_* below), then checked against both extractions;
the script stops on any disagreement, so no value is taken silently from one extractor.
Run from the repository root.
"""
import csv, glob
from pathlib import Path

csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
COLS = csv.DictReader(open(ROOT / "extraction/v2/reconciled/ST129.csv", encoding="utf-8")).fieldnames


def load(arm, study):
    return [r for f in sorted(glob.glob(str(ROOT / f"extraction/v2/{arm}/batch*.csv")))
            for r in csv.DictReader(open(f, encoding="utf-8-sig")) if r["study_id"] == study]


def f(x):
    return f"{x:.1f}"


def finish(rows, study):
    for r in rows:
        r["cond_id"] = "~".join([study.lower(), r["arm_id"], r["backbone_id"], r["eg_id"],
                                 r["condition_id"], "na", r["baseline_arm_id"]]).lower().replace(" ", "_")
    ids = [r["cond_id"] for r in rows]
    assert len(ids) == len(set(ids)), "duplicate cond_id"
    with open(OUT / f"{study}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, COLS, extrasaction="raise")
        w.writeheader()
        w.writerows([{c: r.get(c, "") for c in COLS} for r in rows])
    print(study, len(rows), "rows")


# ------------------------------------------------------------------ ST009
# Board: Table 1. MedQA subset: S4 Table. Level 3: Results text. (MAS, base, RAG)
P009 = {
    ("board", "llama"): (89.2, 69.5, 73.4), ("board", "gpt-4o"): (89.3, 80.5, 87.3), ("board", "o1"): (94.6, 90.9, 92.2),
    ("medqa", "llama"): (81.3, 76.8, 74.8), ("medqa", "gpt-4o"): (94.8, 85.2, 89.7), ("medqa", "o1"): (94.8, 96.8, 94.8),
    ("fkd_l3", "llama"): (87.5, 57.5, 70.0), ("cci_l3", "llama"): (90.3, 66.3, 70.2), ("rc_l3", "llama"): (92.6, 61.0, 73.2),
}


def st009():
    EA, EB = load("EA", "ST009"), load("EB", "ST009")

    def part(r):
        for k in ("fkd", "cci", "rc"):
            if (r["difficulty_level"] or "").lower().startswith(k):
                return k + "_l3"
        return "medqa" if "medqa" in r["benchmark"].lower() else "board"

    def model(r):
        b = r["backbone_id"].lower()
        return "llama" if "llama" in b else "gpt-4o" if "4o" in b else "o1"

    key = lambda r: (part(r), model(r), "rag" if "RAG" in r["baseline_config"] else "base")
    a, b = {key(r): r for r in EA}, {key(r): r for r in EB}
    assert len(a) == len(b) == 18 and set(a) == set(b)
    out = []
    for k, r0 in a.items():
        p, m, c = k
        mas, base, rag = P009[(p, m)]
        cmpv = rag if c == "rag" else base
        for r in (r0, b[k]):
            assert (float(r["acc_mas"]), float(r["acc_baseline"])) == (mas, cmpv), k
        strat = p.endswith("_l3")
        r = dict(r0)
        r.update(
            arm_id="crewai_5agent_neuro", n_expert_agents="NR", n_options="4" if p != "medqa" else "NR",
            backbone_id={"llama": "llama-3.3-70b", "gpt-4o": "gpt-4o", "o1": "o1"}[m],
            condition_id=p if strat else "main",
            baseline_arm_id="sa_rag" if c == "rag" else "sa_base", ablated_factor="", tie_group_id="",
            outcome_polarity="higher_is_better",
            primary="TRUE" if c == "base" and not strat else "FALSE",
            baseline_selection_level="2" if c == "base" else "4",
            acc_mas=f(mas), acc_baseline=f(cmpv), delta_acc=f(mas - cmpv),
            attribution_flag=("" if c == "rag" else "rag-not-in-baseline;") + "tools-not-in-baseline;budget-mismatch",
            acc_strongest_single_agent=f(max(base, rag)),
            strongest_single_agent_config="single-agent-RAG" if rag > base else "zero-shot-direct",
            difficulty_stratified="row-is-stratified" if strat else "study-reports-stratification",
            recon_source="both", recon_disagreement="none")
        note = ["Values agree in both extractions and were re-read in the paper."]
        if p == "medqa":
            r.update(eg_id="medqa|us_en_opt_nr|test|topical_subset", eg_tier="primary", sampling_method="topical_subset",
                     acc_location="S4 Table (supplement eTable 4), MedQA neurology columns, N=155", acc_source="table",
                     sd_or_ci="NR", recon_disagreement="tier")
            note.append("Tier: E-A primary, E-B secondary; settled as primary (codebook section 5: sampling changes "
                        "eg_id, not tier; ST022/ST039/ST056 topical subsets are primary).")
        if strat:
            r.update(n_items="NR", difficulty_level={"fkd_l3": "FKD L3 (factual knowledge depth, level 3)",
                     "cci_l3": "CCI L3 (clinical concept integration, level 3)",
                     "rc_l3": "RC L3 (reasoning complexity, level 3)"}[p])
            note.append("Item count of the stratum is not reported (E-A had written the full 305). Level rated by a panel "
                        "of neurologists. Numeric agent-arm values are given for LLaMA 3.3-70B only. The strata "
                        "of the three dimensions overlap (same 305 items).")
            if c == "base":
                r["recon_disagreement"] = "row_grain"
                note.append("primary: E-A TRUE, E-B FALSE; settled FALSE, a stratum is not the main condition.")
        note.append("acc_strongest_single_agent uses the same backbone (E-A had used the best of any backbone). "
                    "n_expert_agents: E-A 4, E-B 3; the schema does not define it for functional roles, so NR. "
                    "budget-mismatch kept from E-B (five agents with repeated retrieval vs one call). "
                    "The three agent backbones were chosen after the RAG results (D-024).")
        r["recon_note"] = " ".join(note)
        out.append(r)
    finish(out, "ST009")


# ------------------------------------------------------------------ ST069
# Tables 2, 6 and 11 of arXiv 2602.08013v2: (MedQA, MedMCQA)
SAG = {
    "llama": {("pretrained", 6): (82.1, 75.3), ("grpo", 6): (88.1, 82.4), ("ctde", 6): (87.5, 81.9),
              ("pretrained", 10): (84.6, 77.8), ("grpo", 10): (90.3, 85.2), ("ctde", 10): (89.6, 84.7),
              ("pretrained", 15): (85.9, 79.2), ("grpo", 15): (91.8, 86.5), ("ctde", 15): (90.9, 85.8)},
    "qwen": {("pretrained", 6): (83.8, 77.1), ("grpo", 6): (89.2, 83.1), ("ctde", 6): (88.8, 82.5),
             ("pretrained", 10): (86.0, 79.6), ("grpo", 10): (91.4, 86.1), ("ctde", 10): (91.0, 85.8),
             ("pretrained", 15): (87.4, 81.0), ("grpo", 15): (92.5, 87.4), ("ctde", 15): (92.1, 87.0)},
    "mix": {("pretrained", 10): (86.8, 80.4), ("grpo", 10): (92.9, 88.1), ("ctde", 10): (92.2, 87.5)},
}
GIANT = {"llama": (59.8, 51.2), "qwen": (72.0, 63.0), "mix": (72.0, 63.0)}
DPO = {"llama": (81.5, 74.2), "qwen": (82.4, 75.1), "mix": (82.4, 75.1)}
MEDITRON = (34.9, 48.7)
ABL = {  # Table 3
    "llama": {"wo_ar": (70.2, 63.1), "wo_ak": (78.9, 72.4), "wo_as": (83.4, 76.9), "wo_aj": (76.5, 69.0), "majority_voting": (74.8, 67.5)},
    "qwen": {"wo_ar": (72.4, 66.0), "wo_ak": (80.5, 74.0), "wo_as": (84.3, 78.0), "wo_aj": (78.0, 71.6), "majority_voting": (76.9, 69.8)},
}
FACTOR = {"wo_ar": ("m_role", "the reasoning agents (3 of 10) are removed"),
          "wo_ak": ("m_rag", "the knowledge agents (3 of 10) are removed, and with them retrieval ('no RAG')"),
          "wo_as": ("m_verify", "the safety, consistency and validity agents (2 of 10) are removed"),
          "wo_aj": ("m_hier", "the synthesis and judge agents (2 of 10) are removed"),
          "majority_voting": ("multiple-or-unclear", "majority voting replaces both the debate and the hierarchical coordination")}
POOL = {"llama": "llama-3.2-3b_pool", "qwen": "qwen3-4b_pool", "mix": "mix_llama3b_qwen4b_pool"}
BENCH = ("MedQA", "MedMCQA")


def st069():
    EA, EB = load("EA", "ST069"), load("EB", "ST069")
    pool = lambda r: "mix" if "mix" in r["backbone_id"] else "llama" if "llama" in r["backbone_id"] else "qwen"
    tmpl, eaA, eaB, ebA, ebB = {}, {}, {}, {}, {}
    for r in EA:
        if r["comparison_type"] not in ("A", "B"):
            continue
        st, n = r["condition_id"].replace("agents", "").split("_")
        k = (pool(r), r["benchmark"], st, int(n))
        tmpl.setdefault((pool(r), r["benchmark"]), r)
        (eaA if r["comparison_type"] == "A" else eaB)[k + (r["baseline_arm_id"],)] = r
    for r in EB:
        if r["comparison_type"] not in ("A", "B"):
            continue
        k = (pool(r), r["benchmark"], r["condition_id"].replace("_", ""), 10)
        (ebA if r["comparison_type"] == "A" else ebB)[k + (r["baseline_arm_id"],)] = r
    used, out = set(), []

    def check(r, mas, base):
        assert (float(r["acc_mas"]), float(r["acc_baseline"])) == (mas, base), (r["cond_id"], mas, base)
        used.add(id(r))

    def row(p, bi, st, n, **kw):
        r = dict(tmpl[(p, BENCH[bi])])
        base = kw.pop("base")
        mas = SAG[p][(st, n)][bi]
        r.update(backbone_id=POOL[p], n_agents=str(n), n_expert_agents="NR", agent_bin="A3" if n == 6 else "A4",
                 condition_id=f"{st}_{n}agents", m_finetuned="FALSE" if st == "pretrained" else "TRUE",
                 m_abstain="unclear", m_rag_source="knowledge agents retrieve from PubMed/Medline, CDC, FDA drug labels and clinical guidelines",
                 rag_source="PubMed/Medline, CDC, FDA drug labels, clinical guidelines (knowledge agents)",
                 prompt_strategy="role-specialised multi-agent debate with mutual auditing; " +
                 {"pretrained": "no additional optimisation", "grpo": "GRPO multi-agent RL", "ctde": "CTDE multi-agent RL"}[st],
                 acc_mas=f(mas), acc_baseline=f(base), delta_acc=f(mas - base), n_runs="NR", temperature="NR", latency_s="NR",
                 cost_metric_used="NR", R="NR", cost_source="NR", tie_group_id="",
                 acc_strongest_single_agent=f(DPO[p][bi]),
                 strongest_single_agent_config="single giant LLM w/ DPO (70B/72B; no 3B or 4B single-agent result is reported)",
                 primary="FALSE", baseline_selection_level="NA", ablated_factor="")
        r.update(kw)
        out.append(r)
        return mas

    unsure = " Test-item counts, splits and accuracy variance are not reported (n_items NR)."
    train = (" The training data of GRPO/CTDE are not named, so whether benchmark training items were used is unknown; "
             "finetuned-on-benchmark-train-split is neither set nor ruled out.")
    for p in SAG:
        for bi, bn in enumerate(BENCH):
            for (st, n) in SAG[p]:
                g = GIANT[p][bi]
                single = "llama_70b_single" if p == "llama" else "qwen_72b_single"
                main = st == "pretrained" and n == 10 and p != "mix"
                ra, rb = eaA.get((p, bn, st, n, single)), ebA.get((p, bn, st, n, "single_pretrained"))
                mas = row(p, bi, st, n, base=g, comparison_type="A", match_level="unmatched",
                          baseline_config="stronger-model-than-any-MAS-member", baseline_arm_id=single,
                          baseline_same_access="FALSE", primary="TRUE" if main else "FALSE",
                          baseline_selection_level="4" if p == "mix" else "2",
                          attribution_flag="rag-not-in-baseline;baseline-stronger-model-than-mas-members;budget-mismatch",
                          acc_location=("Table 6 (Mix)" if p == "mix" else "Table 2" if n == 10 else "Table 11") +
                          f", {bn} column; baseline Table 2, single giant LLM, pre-trained",
                          acc_note="Baseline: Llama-3-70B for the Llama pool, Qwen-2.5-72B for the Qwen pool (Section 4.1). "
                          "The same single model after tuning scores higher: w/ PPO "
                          + {"llama": ("73.4", "70.1")}.get(p, ("77.2", "72.5"))[bi] + ", w/ DPO " + f(DPO[p][bi]) +
                          ". No single-agent result exists for the 3B/4B agents' own model. System-level cost only: 28.6-31.4 vs "
                          "23-25 TFLOPs and 58.7-63.9 vs 27-28 s per query, not per benchmark, so R = NR." + unsure
                          + ("" if st == "pretrained" else train),
                          recon_source="both" if rb else "EA_only",
                          recon_disagreement="comparator" if rb and n == 10 else "row_grain",
                          recon_note="Primary condition: E-A GRPO, E-B all three; settled as pre-trained with 10 agents, the paper's "
                          "default size, the configuration all of Table 3 uses, and the same training state as the baseline. "
                          "The choice uses no outcome value. rag-not-in-baseline from E-B, budget-mismatch from E-A."
                          if rb else "Row from E-A only; values re-read in the paper. Not the main condition, so primary = FALSE.")
                check(ra, mas, g)
                if rb:
                    check(rb, mas, g)
                if (p, bn, st, n, "meditron_7b") in eaA:
                    mas = row(p, bi, st, n, base=MEDITRON[bi], comparison_type="A", match_level="unmatched",
                              baseline_config="stronger-model-than-any-MAS-member", baseline_arm_id="meditron_70b_single",
                              baseline_same_access="FALSE", baseline_selection_level="4",
                              attribution_flag="rag-not-in-baseline;baseline-stronger-model-than-mas-members;budget-mismatch",
                              acc_location=f"Table 2 / Table 6, {bn} column, Meditron row",
                              acc_note="Clinical-specialist single model. The other one, Me-LLaMA-70B, scores "
                              + ("58.0", "71.1")[bi] + "." + unsure + train,
                              recon_source="EA_only", recon_disagreement="comparator",
                              recon_note="E-A recorded the baseline as Meditron-7B; Section 4.1 names Meditron-70B. Corrected, and "
                              "baseline_config changed from zero-shot-direct because it is a different, larger model.")
                    check(eaA[(p, bn, st, n, "meditron_7b")], mas, MEDITRON[bi])

            if p != "mix":
                # agent number: all three pairs, higher count minus lower (ST129 convention)
                for st in ("pretrained", "grpo", "ctde"):
                    for hi, lo in ((10, 6), (15, 6), (15, 10)):
                        e = eaB.get((p, bn, st, 10, f"sag__{st}_{lo if hi == 10 else 15}agents")) if (hi, lo) != (15, 6) else None
                        base = SAG[p][(st, lo)][bi]
                        mas = row(p, bi, st, hi, base=base, comparison_type="B", match_level="core3", baseline_config="mas-comparator",
                                  baseline_arm_id=f"sag_a{hi}vs{lo}_{st}", ablated_factor="n_agents", baseline_same_access="TRUE",
                                  attribution_flag="budget-mismatch", acc_location=f"Table 11, {bn} column, {hi} vs {lo} agents",
                                  acc_note="Same system, model and training stage; only the group size changes, but the role mix "
                                  "changes slightly with it (reasoning/knowledge/safety/judge: 6 = 2/2/1/1, 10 = 3/3/2/2, 15 = 5/5/3/2). "
                                  "No cost by group size is reported." + unsure + ("" if st == "pretrained" else train),
                                  recon_source="EA_only" if e else "recon_added", recon_disagreement="row_grain",
                                  recon_note="Direction set to larger minus smaller group, as in ST129." +
                                  ("" if e else " Contrast not written by either extractor; both values are in Table 11."))
                        if e:
                            x, y = float(e["acc_mas"]), float(e["acc_baseline"])
                            assert {x, y} == {mas, base}, e["cond_id"]
                            used.add(id(e))
                # role and interaction ablations
                for ab, vals in ABL[p].items():
                    fac, what = FACTOR[ab]
                    mas = row(p, bi, "pretrained", 10, base=vals[bi], comparison_type="B", match_level="core3",
                              baseline_config="mas-comparator", baseline_arm_id=ab, ablated_factor=fac,
                              baseline_same_access="FALSE" if fac == "m_rag" else "TRUE",
                              attribution_flag="budget-mismatch" if ab != "majority_voting" else "",
                              acc_location=f"Table 3, {bn} column, row {ab}; full system Table 2, SAG pre-trained",
                              acc_note=f"Reported system minus variant: {what}. " +
                              ("Two factors change, so this is not a single-factor contrast." if ab == "majority_voting" else
                               "The paper does not say whether removed agents are replaced, so the group may also be smaller.") +
                              " No cost per ablation is reported." + unsure,
                              recon_source="EB_only", recon_disagreement="row_grain",
                              recon_note="E-A did not extract Table 3. E-B's values were re-read in the paper and match. "
                              "budget-mismatch added where whole agents are removed.")
                    check(ebB[(p, bn, "pretrained", 10, ab)], mas, vals[bi])
            else:
                for st in ("pretrained", "grpo", "ctde"):
                    for h in ("llama", "qwen"):
                        e = eaB.get((p, bn, st, 10, f"sag__{POOL[h]}_{st}_10agents"))
                        base = SAG[h][(st, 10)][bi]
                        mas = row(p, bi, st, 10, base=base, comparison_type="B", match_level="core3", baseline_config="mas-comparator",
                                  baseline_arm_id=f"sag_{h}_only_{st}", ablated_factor="m_hetero", baseline_same_access="TRUE",
                                  attribution_flag="", acc_location=f"Table 6, {bn} column, Mix vs {h}-only",
                                  acc_note="50% Llama-3.2-3B and 50% Qwen3-4B agents against a pool of one of the two, same size and training "
                                  "stage. The two single-model pools differ in strength, so read both contrasts together; the Qwen-only "
                                  "pool is the stronger one. No cost is reported." + unsure + ("" if st == "pretrained" else train),
                                  recon_source="EA_only" if e else "recon_added", recon_disagreement="comparator",
                                  recon_note="E-A coded this as backbone and unmatched because it believed the enum had no value for mixed "
                                  "models; m_hetero exists, and ST008 codes the same design as m_hetero, core3." +
                                  ("" if e else " Contrast not written by either extractor; both values are in Table 6."))
                        if e:
                            check(e, mas, base)
            # training stage: GRPO vs pre-trained, GRPO vs CTDE (10 agents)
            for o, fac in (("pretrained", "m_finetuned"), ("ctde", "multiple-or-unclear")):
                base = SAG[p][(o, 10)][bi]
                mas = row(p, bi, "grpo", 10, base=base, comparison_type="B", match_level="core3", baseline_config="mas-comparator",
                          baseline_arm_id=f"sag_{o}_10agents", ablated_factor=fac, baseline_same_access="TRUE", attribution_flag="",
                          acc_location=f"Table 2 / Table 6, {bn} column", acc_note="Training stage, not a collaboration mechanism." + unsure + train,
                          recon_source="EA_only", recon_disagreement="row_grain",
                          recon_note="Row from E-A only; values re-read in the paper.")
                check(eaB[(p, bn, "grpo", 10, f"sag__{o}_10agents")], mas, base)

    left = [r["cond_id"] for r in EA + EB if r["comparison_type"] in ("A", "B") and id(r) not in used]
    assert not left, left
    # documentation rows for the other benchmarks (no value enters acc fields)
    seen = set()
    for r0 in EB:
        if r0["comparison_type"] in ("A", "B") or r0["benchmark"] in seen:
            continue
        seen.add(r0["benchmark"])
        r = dict(r0)
        r.update(backbone_id="sag_both_backbones", condition_id="na", baseline_arm_id="na", tie_group_id="",
                 recon_source="both" if r0["benchmark"] in ("NEJM-MedQA", "GPQA") else "EB_only",
                 recon_disagreement="tier" if r0["benchmark"] == "GPQA" else "row_grain",
                 recon_note="Documentation row, one per benchmark outside the evaluation groups or without accuracy. " +
                 ("Tier: E-A evidence-map, E-B background; settled as background (not a medical examination)." if r0["benchmark"] == "GPQA" else ""))
        out.append(r)
    finish(out, "ST069")


st009()
st069()
