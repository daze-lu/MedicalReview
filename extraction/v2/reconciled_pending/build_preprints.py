#!/usr/bin/env python3
"""Reconcile the 30 eligible preprint-only studies into this STAGING folder.

Nothing here is read by the analysis: load_reconciled() reads extraction/v2/reconciled/ only.
Eligibility (fixed by rule, not by result): preprint-only, not yet reconciled, and at least one extraction has a row
passing the S8 gate or a usable Type B ablation.
Procedure: extraction/reconciliation_brief.md. Rows of E-A and E-B are paired on benchmark + both accuracies; the output
is the union. Every departure from an extraction is a line in rule() or added(). Run from the repository root.
"""
import collections, csv, difflib, glob, re
from pathlib import Path

csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
COLS = csv.DictReader(open(ROOT / "extraction/v2/reconciled/ST129.csv", encoding="utf-8")).fieldnames
STUDIES = ("ST020 ST025 ST031 ST037 ST042 ST047 ST053 ST066 ST070 ST071 ST073 ST076 ST077 ST083 ST085 ST093 ST102 ST105 "
           "ST107 ST108 ST109 ST112 ST113 ST114 ST116 ST117 ST122 ST126 ST134 ST136").split()
R, C, F, X, G, M, I = ("rag-not-in-baseline", "baseline-cited-from-other-paper", "finetuned-on-benchmark-train-split",
                       "contamination-suspected", "gold-labels-feed-routing-or-memory-at-inference",
                       "mas-contains-medically-finetuned-member-baseline-does-not", "items-differ-across-arms")
SINGLE = ("zero-shot", "few-shot", "cot", "self-refine", "single-agent")
D = {s: {"EA": [], "EB": []} for s in STUDIES}
for arm in ("EA", "EB"):
    for f in sorted(glob.glob(str(ROOT / f"extraction/v2/{arm}/batch*.csv"))):
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            if r["study_id"] in D:
                D[r["study_id"]][arm].append({c: (r.get(c) or "").strip() for c in COLS})


def num(x):
    try:
        return round(float(str(x).replace("%", "")), 2)
    except ValueError:
        return None


def bench(r):
    s = (r["eg_id"] + " " + r["benchmark"]).lower()
    for k in ("medmcqa", "pubmedqa", "medxpert", "mmlu-pro", "mmlu_pro", "mmlupro", "mmlu", "medbullets", "medqa"):
        if k in s:
            return k.replace("-", "").replace("_", "")
    return re.sub(r"[^a-z0-9]", "", r["benchmark"].lower())[:20]


def slug(x):
    return re.sub(r"[^a-z0-9.+|-]+", "_", x.lower()).strip("_")


def yes(x):
    return x.upper() in ("TRUE", "YES", "Y")


def flags(r):
    known = {R, C, F, X, G, M, I, "tools-not-in-baseline", "budget-mismatch", "rag-or-tools-ONLY-in-baseline"}
    toks = [t.strip() for t in re.split(r"[;,]", r["attribution_flag"])]
    return {t for t in toks if t and not t.upper().startswith(("NA", "NONE")) and (t in known or " " not in t)}


def swap(r, **kw):
    r["acc_mas"], r["acc_baseline"] = r["acc_baseline"], r["acc_mas"]
    r["condition_id"], r["baseline_arm_id"] = r["baseline_arm_id"].split("__")[-1], f"{r['arm_id']}__{r['condition_id']}"
    r.update(kw)
    r["_note"] = "Contrast re-oriented (E-A had the reported system on the left): higher minus lower setting."


def prepare(s, A):
    """Orient ladder contrasts as higher minus lower, so that the same contrast is not kept twice."""
    for r in A:
        if s == "ST107" and r["ablated_factor"] == "n_rounds":
            m = re.search(r"_l(\d)", r["baseline_arm_id"])
            if m and int(m[1]) > 3:
                swap(r, n_rounds=m[1])
        if s == "ST112" and r["ablated_factor"] == "n_rounds" and "t5" in r["baseline_arm_id"]:
            swap(r, n_rounds="5")
        if s == "ST093" and r["ablated_factor"] == "backbone":
            swap(r, backbone_id="gpt-4.1-mini", condition_id="main", baseline_arm_id="medroute__medichat_backbone")


def sig(r):
    return " ".join(r[c] for c in ("arm_id", "backbone_id", "condition_id", "baseline_arm_id", "baseline_config",
                                   "comparison_type", "ablated_factor", "model_family")).lower()


def pair(s):
    A, B = ([r for r in D[s][a] if num(r["acc_mas"]) is not None] for a in ("EA", "EB"))
    cand = []
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            if ("symph" in a["arm_id"]) != ("symph" in b["arm_id"]):
                continue  # ST116: two systems share the value 82 on GPT-5-nano
            if {a["comparison_type"], b["comparison_type"]} == {"A", "B"}:
                continue
            if s == "ST109" and a["baseline_arm_id"] == "nl" and "latentfullt" in b["baseline_arm_id"]:
                continue  # ST109: two comparators share a value
            if (bench(a), num(a["acc_mas"]), num(a["acc_baseline"])) == (bench(b), num(b["acc_mas"]), num(b["acc_baseline"])):
                cand.append((difflib.SequenceMatcher(None, sig(a), sig(b)).ratio()
                             + .3 * (a["comparison_type"] == b["comparison_type"]) + .3 * (a["arm_id"] == b["arm_id"]), i, j))
    ui, uj, P = set(), set(), []
    for _, i, j in sorted(cand, reverse=True):
        if i not in ui and j not in uj:
            ui.add(i); uj.add(j); P.append((i, j))
    return A, B, dict(P), [j for j in range(len(B)) if j not in uj]


def rule(s, r, a, b):
    """Study rulings. r = output row; a, b = the E-A / E-B rows it came from (None if absent). Returns the reason."""
    fl, note = r["_fl"], []
    arm, base, cfg, t, bb = r["arm_id"], r["baseline_arm_id"], r["baseline_config"].lower(), r["comparison_type"], r["backbone_id"]
    say = note.append
    if s == "ST020":
        r["primary"] = "TRUE" if "cot" in cfg else "FALSE"
        r["baseline_selection_level"] = "3" if "cot" in cfg else "4"
        say("Primary: E-A (level 3). Both extractions code the arm as zero-shot with explicit reasoning instructions, so prompt "
            "and shots are both established (D-021) and the instruction-guided baseline matches. E-B took the zero-shot direct row. "
            "The paper could not be re-opened (medRxiv refuses automated access); values rest on two agreeing extractions.")
    if s == "ST025":
        r["primary"] = "TRUE" if cfg == "zero-shot-direct" else "FALSE"
        r["baseline_selection_level"] = "4"
        say("Primary: E-B (level 4, Direct). The paper does not state the prompting inside MedAgents, so level 3 is not "
            "established (D-021). MedAgents loses to CoT on GPT-4o (89.24 vs 90.42).")
    if s == "ST031" and t == "A" and cfg == "zero-shot-direct":
        r["primary"] = "TRUE"
        if "biomed" not in base:
            fl.add(M)
        say("Tie set: the six pool members run alone cannot be separated by levels 1-4 (E-B); E-A kept only the first by table "
            "order. The pool holds one medical model, so the flag applies to the five non-medical members (as in ST130).")
    if s == "ST042" and "router" in r["condition_id"]:
        r["primary"] = "FALSE"
        say("Primary: E-A (FALSE). The fixed-anchor regime is the main condition; one primary per arm, model and benchmark. "
            "The two regimes are reported side by side (+8.6 fixed, +4.5 router).")
    if s == "ST047":
        if num(r["acc_baseline"]) is None:
            r["primary"] = "FALSE"
        if b and not a:
            say("Component tables (50 stratified questions, 3 runs); 'all components' is the system of Table 1. E-A missed "
                "these tables. MedQA and MedMCQA stay primary tier (sampling changes eg_id, not tier).")
    if s == "ST053" and arm in ("debate", "moa"):
        say("The model pool of this re-run system is not stated, so no baseline can be matched.")
    if s == "ST066":
        if "cited" in base:
            r.update(comparison_type="C", match_level="unmatched", baseline_numbers="cited", tie_group_id="st066_cited")
            fl.add(C); fl.discard(I)
        elif "medqa|us_en_4opt" in r["eg_id"] and num(r["acc_baseline"]) == 83.4:
            r.update(baseline_config="CoT-self-consistency", baseline_selection_level="2")
            say("Level 2: the text calls the vote over five completions 'our baseline'. Table 2 labels it 'GPT-4 0-shot'; "
                "the text is followed (E-B).")
    if s == "ST070" and num(r["acc_mas"]) is not None:
        r["match_level"] = "unmatched"
        r["baseline_arm_id"] = base.replace("qwen2.5-72b__", "single_agent__")
        if arm == "mdt_consensus_matrix" and t == "A":
            fl.add(R)
        say("BOTH EXTRACTIONS CORRECTED: match_level unmatched. The paper names 'Single-Agent GPT-4' as the single-agent baseline while its "
            "agents are fine-tuned Qwen-2.5-72B; the model behind the re-run MDAgents and TeamMedAgents is not stated.")
    if s == "ST076" and num(r["acc_mas"]) is not None:
        r["eg_tier"] = r["eg_group"] = "evidence-map"
        say("Tier: E-B (evidence-map). 1,000 questions screened from a mix of US, mainland China and Taiwan items, so no single "
            "MedQA evaluation group applies, and the paper never says the options were shown. E-A kept primary tier and flagged "
            "the decision as open. UNDECIDED CASE: deltas -1.8 / +1.1 / +1.0.")
    if s == "ST077" and num(r["acc_mas"]) is not None:
        if "gpt-4v" in bb:
            fl.add(C); r.update(primary="FALSE", baseline_numbers="cited", match_level="unmatched")
            say("BOTH EXTRACTIONS CORRECTED: the Table 2 caption says only the Qwen3-VL and Gemini-3-flash results are the authors' own; "
                "all others are from the original papers (D-026).")
        elif t == "A" and "gemini" not in bb:
            r["match_level"] = "unmatched"
            say("Match: the only direct-inference baseline is Qwen3-VL-4B (SFT), an answer-only fine-tuned checkpoint; the arm "
                "runs the untrained model or Meissa, i.e. different weights.")
        elif t == "A":
            r["match_level"] = "core3"
        if "meissa" in bb:
            fl.add(F)
    if s == "ST083":
        if arm == "emr":
            if t in ("A", "C", "B"):
                fl.add(G)
            if t == "A":
                fl.add(R); r["baseline_selection_level"] = "1"
            say("Gold-label flag (E-B): the paper judges every mined trajectory against the ground-truth answer. Level 1: "
                "tokens per question are tabulated for the single LLM and EMR.")
        if "biology" in r["eg_id"]:
            r["eg_tier"] = r["eg_group"] = "background"
            say("Tier: the text identifies this column as MMLU-Pro Biology, a general subject; E-A had MMLU medical.")
    if s == "ST085" and t == "A":
        say("E-B recorded no levels because it read only the figure; Appendix Table 9 prints the receiver-only mean (64.20) and "
            "the delivered-cache mean (75.20). The baseline is the receiver run without any relay.")
    if s == "ST093":
        if arm == "medroute" and "cosine" not in r["condition_id"]:
            fl.add(F)
            say("Flag F (E-B): the router is trained by reinforcement learning on answer correctness, which the baselines lack.")
        fl.discard(M)
        if "cosine" in r["condition_id"]:
            fl.discard(F); r["primary"] = "FALSE"
            say("Non-main condition; the similarity router is not trained, so the training flag is removed.")
        if arm == "medroute" and "mam" in base:
            r["match_level"] = "core3" if "4.1" in bb else "unmatched"
        if t == "A" and r["primary"] == "TRUE":
            r["baseline_selection_level"] = "2"
        if a and "cosine" in base:
            r["ablated_factor"] = "m_recruit"
    if s == "ST107":
        fl.discard(X); fl.discard(F)
        if num(r["acc_mas"]) == 55.5:
            fl.add(F)
        if num(r["acc_mas"]) in (55.5, 54.5) and t == "B":
            r["ablated_factor"] = "m_finetuned"
            say("Factor: the same reviewer model with and without LoRA distillation, so m_finetuned, not backbone (E-A). The "
                "training flag applies to the multi-domain reviewer only; the other one was distilled without MedQA.")
    if s == "ST109" and num(r["acc_mas"]) is not None:
        fl.discard(X)
        if t == "A":
            r.update(baseline_config="zero-shot-CoT", baseline_selection_level="1")
            say("Level 1 and zero-shot-CoT (E-B): token counts are tabulated for both sides, and the printed first-round prompt "
                "asks for reasoning before the answer.")
        if arm in ("hylat", "textfullt", "latentfullt"):
            fl.add(F if bench(r) == "pubmedqa" else M)
            say("Trained arm against an untrained baseline: the training mix includes 500 PubMedQA questions.")
    if s == "ST112" and num(r["acc_mas"]) is not None and bench(r) == "medqa":
        main = r["condition_id"].lower() in ("t3", "main", "t3_n5", "main_t3_n5", "main_t3")
        if t == "A":
            single = cfg == "zero-shot-direct"
            r["primary"] = "TRUE" if main and (single or ("deepseek" in bb and "vote" in cfg)) else "FALSE"
            r["baseline_selection_level"] = "4"
            say("Primary: E-B (level 4, single agent). The paper designates no main baseline; E-A took majority voting as designated. "
                "DeepSeek-V3.1 has majority voting only. All items were selected because a single agent fails on them "
                "(D-028), which favours the multi-agent arms.")
        if t == "B" and re.search("different_(llms|persona)", r["condition_id"]):
            r["match_level"] = "unmatched"
            if r["ablated_factor"] == "m_role":
                r["ablated_factor"] = "multiple-or-unclear"
            say("Table 3 swaps one source of diversity for another (persona, thinking style, model), so two factors change; not a "
                "single-factor ablation (E-A had unmatched, E-B core3).")
        if num(r["acc_baseline"]) is None:
            r["primary"] = "FALSE"
    if s == "ST113":
        fl.discard(F); fl.discard(X)
        say("Flags F and X removed: agents on both sides of every contrast get the same training, and the paper gives no sign of "
            "contamination. CAUTION: the value is accuracy on the benign part of the stream, not on the whole test set.")
        if b and r["ablated_factor"] == "multiple-or-unclear" and "minereg" in r["condition_id"].replace("_", "") and "training objective" in b["acc_note"].lower() \
                and re.sub(r"\D", "", r["condition_id"])[:1] == (re.search(r"n(\d)", base) or [0, ""])[1]:
            r["ablated_factor"] = "training_objective"
            say("ablated_factor recoded under AM-08: the extractor names the training objective and says the list lacks it.")
    if s == "ST114":
        r["primary"] = "TRUE" if arm == "autogen" and "tools" in cfg else "FALSE"
        if arm == "arc":
            if t != "B":
                fl.add(F)
            r["control_type"] = "ctl_adaptive"
            say("ARC picks one of nine workflows per question and only some are multi-agent, so it is a control under A-R15 (E-A), "
                "as COMED in ST042. Its policy is trained on the benchmark training split. Rows kept, never primary.")
        else:
            say("AutoGen is run by the authors on the same model, so it is its own arm (D-017) and its row is primary (E-A).")
    if s == "ST116" and arm == "symphony_coord":
        r["primary"] = "FALSE"; r["control_type"] = "ctl_adaptive"
        if t != "B" and "cold" not in r["condition_id"]:
            fl.add(F)
        say("Bandit routing plus a vote, no agent judges another's content: a control under C-9/A-R15 (E-A), as in ST114. The router "
            "learns from 300 labelled questions of the benchmark before testing. Rows kept, never primary.")
    if s == "ST117":
        fl.discard(I)
        if t == "B":
            fl.discard(F)
            say("Training flag removed on ablations: both sides are trained the same way.")
        elif arm in ("gptswarm", "aflow", "maas", "masrouter", "oi_mas"):
            fl.add(F)
        if "medium" in bb and t == "A":
            r.update(match_level="unmatched", tie_group_id="")
            say("The table prints the better of two models without saying which, so the backbone is unknown and was selected on "
                "the result: unmatched, not primary (E-A).")
        if num(r["acc_baseline"]) == 81.51 and t == "B":
            r["ablated_factor"] = "m_hetero"
            say("Factor m_hetero (E-A; ST008 precedent): model routing is removed. All agents then use the largest model, so mean "
                "model size changes too.")
    if s == "ST126":
        if "ultramedical" in (base + (b or r)["baseline_arm_id"]).lower() or num(r["acc_baseline"]) == 72.9:
            fl.discard(M)
            say("Flag removed (E-B): this baseline is the medical member itself (as in ST130).")
        if t == "B":
            r["match_level"] = "unmatched"
    if s == "ST136":
        if num(r["acc_mas"]) not in (83.0, 61.7):
            fl.discard(X)
            say("Contamination flag removed: both sides were trained on the same corpus (E-B).")
        else:
            fl.add(X)
            say("Contamination flag kept (E-A): the arm is trained on a medical corpus whose overlap with MedQA is not checked, "
                "and these baselines did not get that training.")
        if "looplm" in base.lower():
            r.update(match_level="unmatched", primary="FALSE")
            say("LoopLM is a different model (Ouro), so unmatched (E-A).")
    return " ".join(note)


def clone(rows, note, **kw):
    r = dict(rows)
    r.update(kw, recon_source="recon_added", recon_disagreement="row_grain", primary=kw.get("primary", "FALSE"),
             attribution_flag=kw.get("attribution_flag", "budget-mismatch"), recon_note="Missed by both extractions. " + note)
    return r


def added(s, rows):
    out = []
    if s == "ST047":  # Tables 6, 7, 9: (MedBullets, MedMCQA, MedQA, MMLU-Pro, PubMedQA)
        T = {"gpt-4o": {"few": (68.0, 81.3, 90.0, 66.7, 67.3)}, "gemma-3-4b": {"few": (33.2, 46.6, 45.3, 32.3, 61.3)},
             "medgemma-4b": {"mas": (46.7, 70.0, 64.8, 52.7, 68.6), "zs": (38.7, 31.3, 57.3, 40.7, 35.3),
                             "few": (40.7, 29.0, 48.7, 38.0, 20.0), "cot": (39.3, 35.3, 70.0, 48.7, 22.7)}}
        mas = {("gpt-4o"): (72.3, 82.3, 91.3, 82.0, 69.3), "gemma-3-4b": (46.7, 51.7, 48.7, 31.7, 68.7)}
        cfg = {"zs": "zero-shot-direct", "few": "few-shot-direct", "cot": "zero-shot-CoT"}
        for bb, t in T.items():
            for i, k in enumerate(("medbullets", "medmcqa", "medqa", "mmlupro", "pubmedqa")):
                src = next(r for r in rows if r["condition_id"] == "ablation_n50_3runs" and bench(r) == k
                           and r["backbone_id"] == ("gemma-3-4b" if bb == "medgemma-4b" else bb))
                for c in ("zs", "cot", "few"):
                    if c in t:
                        extra = dict(model_family="MedGemma", model_checkpoint="MedGemma-4B-IT", medical_ft="TRUE") if bb == "medgemma-4b" else {}
                        out.append(clone(src, f"Read in Table {({'gpt-4o': 6, 'gemma-3-4b': 7, 'medgemma-4b': 9})[bb]}"
                                         + (" (MedGemma block; three runs of 50 questions, very wide standard errors)." if bb == "medgemma-4b" else " (few-shot baseline)."),
                                         backbone_id=bb, baseline_arm_id=f"{c}_{bb}", baseline_config=cfg[c], sd_or_ci="see paper",
                                         acc_mas=str(t.get("mas", mas.get(bb))[i]), acc_baseline=str(t[c][i]),
                                         primary="TRUE" if c == "zs" else "FALSE", baseline_selection_level="4",
                                         acc_location=f"Table {({'gpt-4o': 6, 'gemma-3-4b': 7, 'medgemma-4b': 9})[bb]}", **extra))
    if s == "ST083":  # Table 1: PubMedQA, anatomy, clinical knowledge, college medicine, genetics, MMLU-Pro health
        egs = ("pubmedqa|", "anatomy", "clinical_knowledge", "college_medicine", "medical_genetics", "mmlu_pro_health")
        T = {"qwen3-8b": {"b": (72.1, 68.8, 71.4, 69.5, 73.2, 60.1), "medagents": (77.2, 76.5, 79.1, 75.8, 78.4, 66.5),
                          "mdagents": (80.5, 78.9, 81.5, 77.2, 82.1, 69.5), "mdteamgpt": (81.0, 79.5, 82.1, 78.5, 82.6, 70.1)},
             "gpt-4o": {"b": (82.4, 85.9, 88.1, 87.2, 89.5, 79.2), "medagents": (89.2, 90.5, 94.1, 91.8, 93.2, 83.4),
                        "mdagents": (91.6, 92.8, 96.2, 93.5, 95.8, 85.6), "mdteamgpt": (86.5, 89.4, 92.1, 90.8, 93.1, 82.9)}}
        for bb, t in T.items():
            for i, k in enumerate(egs):
                eg = next(r for r in rows if r["arm_id"] == "emr" and k in r["eg_id"] and r["backbone_id"] == bb and r["comparison_type"] == "A")
                assert num(eg["acc_baseline"]) == t["b"][i], (k, bb)
                for arm in ("medagents", "mdagents", "mdteamgpt"):
                    src = next(r for r in rows if r["arm_id"] == arm and r["backbone_id"] == bb and r["comparison_type"] == "A")
                    out.append(clone(src, "Read in Table 1. Systems re-run by the authors are their own arm (D-017); E-A listed them only as "
                                     "comparators, E-B extracted them for MedQA and MedMCQA only.", acc_mas=str(t[arm][i]),
                                     acc_baseline=str(t["b"][i]), primary="TRUE", acc_location="Table 1",
                                     attribution_flag="budget-mismatch" + (";" + G if arm == "mdteamgpt" else ""),
                                     **{c: eg[c] for c in ("eg_id", "eg_tier", "eg_group", "benchmark", "version", "split", "subset", "n_options", "n_items")}))
    return out


def build(s):
    prepare(s, D[s]["EA"])
    A, B, P, only_b = pair(s)
    cnt = lambda k: collections.Counter((B[j][k], A[i][k]) for i, j in P.items())
    maps = {}
    for k in ("arm_id", "backbone_id", "baseline_arm_id") + (("condition_id",) if s in ("ST031", "ST109") else ()):
        m = {}
        for (x, y), _ in cnt(k).most_common():
            m.setdefault(x, y)
        maps[k] = m
    maps["backbone_id"].update({"gpt4o": "gpt-4o", "gemma3_4b": "gemma-3-4b", "gemini25_flash_lite": "gemini-2.5-flash-lite"} if s in ("ST047", "ST114") else {})
    egs = {}
    for r in A:
        egs.setdefault(bench(r), r)
    out = []
    for i, a in enumerate(A):
        b = B[P[i]] if i in P else None
        r = dict(a)
        filled = 0
        if b:
            for c in COLS:
                if c not in ("tie_group_id", "ablated_factor", "R", "attribution_flag") and r[c].upper()[:2] in ("", "NR", "NA") and b[c].upper()[:2] not in ("", "NR", "NA"):
                    r[c] = b[c]; filled += 1
        r["_fl"] = flags(a) | (flags(b) if b else set())
        r["_a"], r["_b"], r["recon_source"] = a, b, "both" if b else "EA_only"
        out.append(r)
    for j in only_b:
        b = B[j]
        r = dict(b)
        for k, m in maps.items():
            r[k] = m.get(r[k], r[k])
        e = egs.get(bench(r))
        if s == "ST047" and bench(r) in ("medqa", "medmcqa", "medbullets", "mmlupro", "pubmedqa"):
            r["eg_id"] = e["eg_id"].split("|split_nr")[0] + "|stratified_50|seeded_subsample"
        elif e and s != "ST083":
            r["eg_id"], r["eg_tier"] = e["eg_id"], e["eg_tier"]
        elif s == "ST083":
            r["eg_id"], r["eg_tier"] = e["eg_id"], e["eg_tier"]
        r["_fl"], r["_a"], r["_b"], r["recon_source"] = flags(b), None, b, "EB_only"
        out.append(r)
    val_b = {bench(r) for r in out}
    seen = set()
    for arm in ("EA", "EB"):      # value-free documentation rows: one per benchmark, no benchmark twice
        for d in D[s][arm]:
            if num(d["acc_mas"]) is None and not (s == "ST112" and num(d["acc_baseline"])):
                k = bench(d)
                if k in seen or (arm == "EB" and k in val_b):
                    continue
                seen.add(k)
                r = dict(d, primary="FALSE", condition_id="documentation", baseline_arm_id="", tie_group_id="", ablated_factor="")
                r.update(_fl=flags(d), _a=d if arm == "EA" else None, _b=d if arm == "EB" else None, recon_source=arm + "_only",
                         _doc="Documentation row (no usable value); identical value-free rows of this benchmark were collapsed into one.")
                out.append(r)
    for r in out:
        a, b, src = r["_a"], r["_b"], r["recon_source"]
        for c in ("primary",):
            r[c] = "TRUE" if yes(r[c]) else "FALSE"
        for c in ("rag_used", "tool_used", "baseline_same_access"):
            if yes(r[c]) or r[c].upper() == "FALSE":
                r[c] = "TRUE" if yes(r[c]) else "FALSE"
        if r["ablated_factor"].upper() == "NA":
            r["ablated_factor"] = ""
        if num(r["acc_mas"]) is not None and not r["baseline_arm_id"]:
            r["baseline_arm_id"] = slug(r["baseline_config"] or "none")
        why = "" if r.get("_doc") else rule(s, r, a, b)
        if r["comparison_type"] != "A" or r["match_level"].lower() not in ("core3", "strict") or num(r["acc_baseline"]) is None:
            r["primary"] = "FALSE"
        if r["comparison_type"] in ("B", "C"):
            r["baseline_config"] = "mas-comparator"; r["baseline_selection_level"] = "NA"
        if r["comparison_type"] != "B":
            r["ablated_factor"] = ""
        if num(r["acc_baseline"]) is not None and num(r["acc_mas"]) is not None:
            r["delta_acc"] = f"{num(r['acc_mas']) - num(r['acc_baseline']):.2f}".rstrip("0").rstrip(".")
        r["attribution_flag"] = ";".join(sorted(r["_fl"]))
        dis = "none"
        if a and b:
            if yes(a["primary"]) != yes(b["primary"]):
                dis = "comparator"
            elif a["comparison_type"] != b["comparison_type"] or a["match_level"].lower() != b["match_level"].lower():
                dis = "arm_class"
            elif a["eg_tier"] != b["eg_tier"]:
                dis = "tier"
        elif not r.get("_doc"):
            dis = "tier" if s == "ST076" else "row_grain"
        head = {"both": "Values agree in both extractions.", "EA_only": "Recorded by E-A only.", "EB_only": "Recorded by E-B only."}[src]
        if not r.get("_doc") and s != "ST020":
            head += " Values found in the paper (arXiv HTML)."
        r["recon_note"] = " ".join(x for x in (head, r.get("_doc", ""), a.get("_note", "") if a else "", why) if x)
        r["recon_disagreement"] = dis
    out += added(s, out)
    for r in out:
        if r["recon_source"] == "recon_added":
            r["delta_acc"] = f"{num(r['acc_mas']) - num(r['acc_baseline']):.2f}".rstrip("0").rstrip(".")
    # one primary per arm x model x benchmark, or a tie set
    grp = collections.defaultdict(list)
    for r in out:
        if r["primary"] == "TRUE":
            grp[(r["arm_id"], r["backbone_id"], r["eg_id"])].append(r)
    for k, v in grp.items():
        if len(v) > 1:
            assert len({r["condition_id"] for r in v}) == 1, (s, k, [(r["condition_id"], r["acc_baseline"]) for r in v])
            assert all(r["baseline_selection_level"].lower() == "tied" or s == "ST031" for r in v), (s, k, [(r["baseline_arm_id"], r["baseline_selection_level"]) for r in v])
            for r in v:
                r["baseline_selection_level"], r["tie_group_id"] = "tied", slug("_".join((s,) + k)).replace("|", "_")
        elif v[0]["baseline_selection_level"].lower() == "tied":
            v[0]["baseline_selection_level"] = "4"; v[0]["tie_group_id"] = ""
    best = collections.defaultdict(list)      # D-042
    for r in out:
        if r["comparison_type"] == "A" and r["match_level"].lower() in ("core3", "strict") and num(r["acc_baseline"]) is not None \
                and r["baseline_config"].lower().startswith(SINGLE) and not re.search("goa|dspy|gepa|avengers|switch|soup", r["baseline_arm_id"]):
            best[(r["backbone_id"], r["eg_id"])].append((num(r["acc_baseline"]), r["baseline_config"]))
    for r in out:
        c = best.get((r["backbone_id"], r["eg_id"]))
        if c:
            r["acc_strongest_single_agent"], r["strongest_single_agent_config"] = str(max(c)[0]), max(c)[1]
    ids = collections.Counter()
    for r in out:
        r["cond_id"] = "~".join(slug(x) for x in (s, r["arm_id"] or "na", r["backbone_id"] or "na", r["eg_id"], r["condition_id"] or "na", "na", r["baseline_arm_id"] or "none"))
        ids[r["cond_id"]] += 1
    dup = [k for k, v in ids.items() if v > 1]
    assert not dup, (s, dup)
    assert sum(1 for r in out if r["recon_source"] == "both") == len(P) and len(A) + len(only_b) <= len(out)
    assert all(r["pub_status"] == "preprint" for r in out)
    with open(OUT / f"{s}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, COLS)
        w.writeheader()
        w.writerows([{c: r.get(c, "") for c in COLS} for r in out])
    c = collections.Counter(r["recon_source"] for r in out)
    print(s, len(out), dict(c), "primary", sum(r["primary"] == "TRUE" for r in out))


if __name__ == "__main__":
    bad = 0
    for s in STUDIES:
        try:
            build(s)
        except AssertionError as e:
            bad += 1
            print("FAILED", str(e)[:700])
    raise SystemExit(bad)
