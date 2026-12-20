#!/usr/bin/env python3
"""Repair field-count misalignment in batch{1..7}_verdicts.csv.

45 of 144 rows have 25-28 fields instead of 26 (unquoted commas / stray tokens
in the hand-written CSVs). Well-formed rows (exactly 26 fields) are kept as-is
and re-quoted by the csv module. Misaligned rows are replaced by curated compact
tuples (content from the seven batch notes). A heuristic fallback joins surplus
fields into notes for any misaligned study without a curated repair.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

COLS = ["study_id", "title", "tier", "has_reconciled",
        "rq2_agent_ablation", "rq2_agent_levels", "rq2_direction",
        "rq2_cost", "rq2_cost_units", "rq2_sc", "rq2_sc_equal_budget",
        "rq3_stratified", "rq3_difficulty_source", "rq3_per_item_level",
        "rq3_hard_other_gain", "rq3_cost_by_difficulty",
        "rq4_mech_ablation", "rq4_mechanisms", "rq4_mech_n", "rq4_cost_by_mech",
        "rq1_gain_matched", "rq1_strongest_single", "answerable_rqs",
        "evidence_strength", "key_numbers", "notes"]

R = {}  # study_id -> 26-tuple

# ---- batch 2 repairs ----
R["ST052"] = ("ST052", "The Consistency Illusion", "unspecified", "Y",
    "N", "NA", "NA", "Y (derived-from-architecture x9; numeric R)",
    "derived (architecture-based; R=2.0)", "N", "N", "N", "NA",
    "D (unclear)", "N", "N", "Y",
    "explicit-stance debate vs multi-model vote (prompt_strategy x3)", "1",
    "Y (R=2.0 on prompt-strategy rows)", "Y", "Y", "RQ1;RQ4;RQ2(cost)", "moderate",
    "6 A-rows (MedQA x2 / MedThink-Bench x4) vs multi-model-vote-no-exchange delta −6.0..+0.4 (MOSTLY NEGATIVE debate<=vote); prompt_strategy deltas −2.8/−2.4/−4 at R=2.0",
    "preprint; 3 agents debate with explicit stances; KEY FINDING: debate loses to simple vote-no-exchange (H4-adjacent); cost derived not measured; full text local (arXiv_2606.08457); extraction pending")

R["ST059"] = ("ST059", "Multi-Planners in Plan-and-Solve", "unspecified", "Y",
    "N", "NA", "NA", "Y (reported; 13 usd + 6 R)",
    "reported USD (units not asserted)", "N", "N", "N", "NA",
    "D (unclear)", "N", "N", "N",
    "dual-planner peer review (design only)", "0", "N", "Y", "Y", "RQ1;RQ2(cost)", "moderate",
    "6 A-rows MedQA +10.0..+44.3 (large; single-agent-tools x3 + zero-shot-direct x3)",
    "published; planner peer review (Planner 1 reviewed by Planner 2); LARGE deltas → ceiling check; cost reported but no ablation rows; not in triage")

R["ST066"] = ("ST066", "DERA (dialog-enabled resolving agents)", "unspecified", "N",
    "N", "NA", "NA", "N (tokens per encounter)",
    "token counts per encounter (max 2031)", "Y (mentioned: SC provides stronger results; unverified)", "N", "N",
    "harder-setting mentions (unverified)", "D", "N", "N", "N",
    "Researcher+Decider iteration with review/verify/tools (design only)", "0", "N", "Y", "Y", "RQ1;RQ2(SC partial)", "weak",
    "2 agent types iterate before answer; MedQA(21)/MCQ(7+)/USMLE(3); tokens ≤2031/encounter",
    "preprint; List3 matched ST066 ratio 1.00 (already in formal set); H4-relevant claim SC>dialogue VERIFY; full text local (arXiv_2303.17071); extraction pending")

R["ST088"] = ("ST088", "MedMMV (controllable multimodal MAS)", "unspecified", "N",
    "N", "NA", "NA", "N (API/latency discussed; no numeric table)",
    "API/latency (unquantified)", "N (SC variance-reduction mentioned)", "N",
    "possible (difficulty proxies + stratified sampling; unverified)",
    "difficulty proxies + stratified sampling (unverified)", "D", "N", "N", "N",
    "refinement/verification/context/modality specialists (TextDoctor/ImageDoctor/WebSearch; design only)", "0", "N", "Y", "Y", "RQ1;RQ3(possible)", "weak",
    "MedXpertQA (16+6)/MedQA (4) primary; multimodal trio; difficulty proxies + stratified sampling",
    "preprint; MULTIMODAL C-5 two-layer; difficulty claims verify; full text local (arXiv_2509.24314); extraction pending")

R["ST130"] = ("ST130", "MedBench (deliberative evaluation / CAMP)", "unspecified", "Y",
    "N", "NA", "NA", "N (derived-from-architecture x40; no numeric R)",
    "derived (architecture-based; unquantified)", "N", "N",
    "Y (study-reports-stratification x146)",
    "model-derived proxy: initial inter-model agreement ratio (L3; not external label)", "D (FALSE)", "N (proxy-based; not paired hard-vs-other)", "N", "Y",
    "debate (m_debate x2 deltas 0/+0.8 PubMedQA)", "1", "N", "Y", "Y", "RQ1;RQ3(partial);RQ4(weak)", "moderate",
    "144 A-rows 5 benchmarks (MedQA/MedXpertQA/MetaMedQA/MMLU-med x24 + PubMedQA x48) −21.2..+71.1 huge spread; 3 baseline cfgs x48; CAMP 5-model peer-reasoning revision",
    "published; ONLY RQ3 evidence besides ST065 in batch — proxy L3 weaker than ST065 L1; debate ablation ≈0; not in triage; 147-row extraction")

# ---- batch 3 repairs ----
R["ST025"] = ("ST025", "Agent Hospital (evolvable medical agents)", "unspecified", "N",
    "N", "NA", "NA", "N (no numeric cost table)",
    "qualitative (general LLM-cost)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "evolvable simulacrum: memory/critical/tools/roles/context/verify (design only)", "0", "N", "Y", "Y", "RQ1;RQ4(design)", "weak",
    "25 live agents; MedQA(28)/USMLE(2); App C.5 Table 4 compares MedAgents",
    "preprint A-R11; simulation-benchmark design; no count/cost/difficulty evidence; full text local (arXiv_2405.02957); extraction pending")

R["ST046"] = ("ST046", "Agents Catching Agents (shortcut cascades)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NA)", "NA", "N", "N", "N (difficulty NA)", "NA", "NA", "N", "N", "N",
    "committee deliberation on shared workspace (design only)", "0", "N", "Y", "N", "RQ1", "weak",
    "5 A-rows (MIMIC-CXR x3 / NIH ChestX-ray14 / MedQA) vs zero-shot-direct +30..+47 (gaming flagged)",
    "preprint; RELIABILITY angle: shortcut cascades + benchmark gaming; MULTIMODAL CXR C-5; deltas suspect per paper's own gaming finding; full text local (arXiv_2608.03744); extraction thin")

R["ST067"] = ("ST067", "Collaboration among Multiple LLMs for Medical QA", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NA)", "NA", "Y (12 rows vs CoT-SC)", "N", "N",
    "NA (difficulty NA)", "NA", "N", "N", "N",
    "collaboration loop sharing each LLM's reasoning (design only)", "0", "N", "N", "Y", "RQ1;RQ2(SC)", "moderate",
    "12 A-rows USMLE Sample Questions ALL vs CoT-SC +1.7..+14.9 (consistently positive)",
    "published; SC-centric design (every comparison uses SC baseline); H4-relevant but NO cost (R/usd NA) → equal-budget impossible; single benchmark; full text local (arXiv_2505.16648)")

R["ST089"] = ("ST089", "Diagnose Localize Align (SAIL/DyLAN/MacNet/AutoGen)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "Y (12 rows vs SC; −13.4..−36.8 ALL NEGATIVE)", "N", "N",
    "NA", "NA (unclear)", "N", "N", "N",
    "SAIL training intervention on backbone (6 B-rows; not a MAS mechanism)", "0", "N", "Y", "Y", "RQ1;RQ2(SC)", "moderate",
    "12 A-rows MedQA vs SC −36.8..+1.4 mostly LARGE NEGATIVE (MAS far below SC?); 6 SAIL training rows −0.18..+5.6; evaluates DyLAN/MacNet/AutoGen",
    "preprint; SC deltas −13..−37pp unusually large VERIFY (artifact vs genuine SC dominance); SAIL=training not MAS mechanism; full text local (arXiv_2509.23188)")

R["ST096"] = ("ST096", "ORCH (deterministic orchestrator merge)", "unspecified", "Y",
    "N", "NA", "NA", "Y (cost_source mixed; numeric R x16)",
    "mixed (R ratios; units not asserted)", "N (multi-model-vote-no-exchange x4; adjacent not SC)", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "heterogeneous agents answer + LLM merger (deterministic orchestration; design only)", "0", "Y (numeric R available; no mechanism ablation rows)", "Y", "Y", "RQ1;RQ2(cost)", "moderate",
    "16 A-rows (MMLU-medical anatomy x8 / MMLU 10-subject mixed x8) +4.6..+13.0; baselines zero-shot-direct x12 + vote x4; numeric R x16",
    "published; deterministic merge orchestrator; COST RATIOS available (RQ2 cost side); no mechanism ablations; not in triage")

R["ST103"] = ("ST103", "Interoperable research agent network", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "Orchestrator delegates to subagents (design; 1 B unclear row)", "0", "N", "N (no single-agent arm; standalone GPT-4 baseline)", "N", "RQ1", "weak",
    "3 A-rows (GenomeArena x1 / Drug-Imp x2) +10..+58 (huge); 1 B-row MedQA delta NR; NO SINGLE-AGENT ARM",
    "preprint; scientific-discovery benchmarks not exam MCQ (eg_tier secondary?); deltas huge VERIFY; missing single-agent arm limits RQ1 strongest-single; not in triage; thin")

R["ST117"] = ("ST117", "Confidence-aware routing for efficient MAS", "unspecified", "N",
    "N", "NA", "NA", "N (efficiency framing)",
    "qualitative (routing efficiency)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "confidence-aware role routing activates reasoning roles that revise (design only)", "0", "N", "Y", "N", "RQ1;RQ4(design);RQ2(cost framing)", "weak",
    "role routing activates reasoning roles that revise; confidence-aware routing for efficiency",
    "preprint; not in triage; no local text; adaptive routing = ctl_adaptive family; efficiency angle RQ2; extraction pending")

R["ST124"] = ("ST124", "MAM (Modular Multi-Agent Framework)", "unspecified", "N",
    "N", "NA", "NA", "N (qualitative: efficient knowledge updates)", "qualitative",
    "N (consensus/voting mentioned)", "N", "N", "NA", "D", "N", "N", "N",
    "three expert roles + Director consensus + voting + review (design only)", "0", "N", "Y", "Y", "RQ1;RQ4(design)", "weak",
    "3 expert roles; Director derives consensus; voting on diagnostic-report synthesis; MedQA(11)/PubMedQA(9)",
    "preprint; role-specialization + Director-consensus; diagnostic focus; full text local (arXiv_2506.19835); extraction pending")

# ---- batch 4 repairs ----
R["ST005"] = ("ST005", "Let LLMs judge each other (multi-agent peer review)", "unspecified", "Y",
    "N", "NA", "NA", "Y (derived-from-architecture x329; numeric R x329)",
    "derived (architecture-based ratios; not measured USD)", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "Y",
    "prompt strategy (x15 −1.2..+0.4 at R 3-6); topology (x33)", "2", "Y (R on all ablation rows)", "Y", "Y", "RQ1;RQ2(cost);RQ4", "strong",
    "281 A-rows (HeadQA x81 / MedQA x119 / PubMedQA x81) −11.4..+51.7; baselines zero-shot-CoT x185 + vote x96; 48 B-rows (prompt 15 + topology 33) all derived R; 5 LLMs CoT+peer-review",
    "published; LARGEST extraction (329 rows); dual-version record; cost DERIVED not measured; topology ablations 33 rows = richest RQ4 mech×cost batches 1-4; NO local full text (PubMed PM42289818)")

R["ST012"] = ("ST012", "ICE (iterative consensus ensemble)", "unspecified", "N",
    "N", "NA", "NA", "N", "NA", "Y (ensemble/consensus design; SC comparison unverified)", "N", "N", "NA", "D", "N", "N", "N",
    "three LLMs iteratively exposed to each other's outputs (design only)", "0", "N", "Y", "N", "RQ1", "weak",
    "three-LLM iterative consensus ensemble",
    "published; PubMed only (PM40669284); no local full text; basis truncated; iterative-consensus design RQ4 aggregation family; extraction pending")

R["ST026"] = ("ST026", "MedChain (interactive sequence collaboration)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "Y (15 rows vs SC; −6.5..+5.8 MIXED)", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "general agents hold collaborative discussions (design only)", "0", "N", "Y", "Y", "RQ1;RQ2(SC)", "moderate",
    "60 A-rows (MedQA/PubMedQA/MedBullets x20) −10.4..+9.8 vs 4 balanced baseline cfgs x15 each; 15 SC rows mixed",
    "published; balanced 3-benchmark × 4-baseline design; SC deltas mixed but NO cost → equal-budget impossible; not in triage; no coded mechanism ablations")

R["ST040"] = ("ST040", "OctoTools (extensible tools framework)", "unspecified", "N",
    "N", "NA", "NA", "N (API + domain-specific modules framing)", "qualitative", "N", "N", "N", "NA", "D", "N", "N", "N",
    "planner/executor/Context Verifier + extensible tool modules (design only)", "0", "N", "Y", "Y", "RQ1;RQ4(design)", "weak",
    "tool vocabulary dominant (386/278/159/136/Context 49); MedQA(12)/GPQA(12)/MMLU(11)/MCQ(5); ensembles +2 BLEU",
    "preprint; planner/executor/context-verifier; broad coverage nothing coded; full text local (arXiv_2502.11271); extraction pending")

R["ST047"] = ("ST047", "TeamMedAgents (teamwork theory Pareto)", "unspecified", "N",
    "N", "NA", "NA", "N (latency/compute framing)", "qualitative (latency/compute)",
    "N (consensus Round-2 facts mentioned)", "N", "N", "NA", "D", "N", "N", "N",
    "recruiter + teamwork components (role/hierarchical/recruitment; design only)", "0", "N", "Y", "Y", "RQ1;RQ2(cost framing);RQ4(design)", "weak",
    "3 agents independent analysis then consensus; Pareto-efficiency framing; MMLU(22)/MedQA(20)/PubMedQA(18)/MedMCQA(16); tier 1-2 orders magnitude claim",
    "preprint; teamwork-theory vocabulary; Pareto cost-accuracy framing RQ2; 3 agents fixed; full text local (arXiv_2508.08115); extraction pending")

R["ST068"] = ("ST068", "Agents that Matter (removal-based attribution)", "unspecified", "Y",
    "Y (possible — 3→5 + App E removals; unverified)", "3→5 (unverified)", "more agents not always better (attribution finds minimal effective set)",
    "Y (cost reduced up to 35%)", "reduction percentage (not per-question USD)", "N (majority-vote/consensus thresholds mentioned)", "N",
    "possible (tier mention; unverified)", "NA", "D", "N", "N", "Y",
    "agent removal + model replacement (App E MDTeamGPT ablations); topologies; tools", "2+ (removal+topology; unverified)", "Y (−35% cost claim)", "Y", "Y", "RQ1;RQ2(cost+count optimization);RQ4", "moderate",
    "cost reduced up to 35% via removal-based attribution; App E ablates/replaces MDTeamGPT agents; tools(39)/topologies(23)/role(20); majority vote+consensus thresholds; MedQA(16)/USMLE(1)",
    "preprint; H1-RELEVANT minimal-effective-set optimization (complements ST074); App E ablations need verification/coding; MDTeamGPT base (ST080 family); full text local (arXiv_2605.27621); extraction pending")

R["ST090"] = ("ST090", "AgentFactory (automated agentic system design)", "unspecified", "Y",
    "N", "NA", "NA", "Y (reported; 44 usd + 40 R)",
    "reported USD (0.17–1.59; basis not asserted)", "Y (8 rows vs SC)", "Y (R 0.476–2.4 near-budget window)", "N", "NA", "D (FALSE x14 + unclear x30)", "N", "N", "Y",
    "backbone (x4 +0.8..+13.3 at usd 0.26)", "1", "N (backbone rows lack R)", "Y (4-baseline suite incl SC)", "Y", "RQ1;RQ2(SC+cost);RQ4", "strong",
    "8 SC rows +20.8/+4.6/+7.3/−1.3/+11.9/−0.5 at R 1.733/2.4/1.933/1.133/0.476/1.657 (usd 0.17–1.59); 32 A-rows MedQA 4 cfgs x8 −7.9..+30.1; 4 backbone rows",
    "published; SECOND near-equal-budget SC (after ST079): MAS gains at 0.5–2.4× SC cost; R<1 case (+11.9 @ R 0.476 cheaper AND better); automated design+optimization; full text local (arXiv_2609.01045)")

R["ST097"] = ("ST097", "QAlign-RAG (causal-aware pseudo-question + debate verification)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE x60 + false x36)", "N", "N", "Y",
    "backbone (x36 +2.02..+19.6; NO SINGLE-AGENT BASELINE AT THIS BACKBONE)", "1", "N", "Y (single-agent-RAG x60)", "N", "RQ1;RQ4", "moderate",
    "60 A-rows (MMLU-med/MedQA/MedMCQA/PubMedQA x15) vs single-agent-RAG only −1.1..+9.4; 36 backbone B-rows up to +19.6; Proponent/Opponent parallel + Judge",
    "published; debate design (proponent/opponent/judge); backbone ablations extensive but NO cost + NO single-agent baseline at tested backbones; single baseline type limits RQ1; not in triage")

R["ST104"] = ("ST104", "StateBridge (training-free hidden-state alignment)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE x40 + false x4)", "N", "N", "Y",
    "context sharing in latent communication (m_context x4 +2.3/+39.6/+2.3/+3.6)", "1", "N", "Y (zero-shot-direct x16)", "N", "RQ1;RQ4", "moderate",
    "16 A-rows MedQA zero-shot-direct −17.0..+25.3; 4 m_context rows (+39.6 VERIFY outlier); all conditions share four agents (Planner/Critic/…)",
    "published; latent-communication mechanism (hidden-state alignment training-free); +39.6 outlier verify; four fixed agents (no count-ablation); not in triage")

R["ST118"] = ("ST118", "Tool-MAD (tool-augmented debate fact verification)", "unspecified", "N",
    "N", "NA", "NA", "N (API/RAG framing)", "qualitative (API/RAG)", "N (majority-vote/diversification/consensus mentioned)", "N", "N", "NA", "D", "N", "N", "N",
    "tool-augmented debate + Judge verification (debate x90/Tool x57/verification x35; design only)", "0", "N", "Y", "Y", "RQ1;RQ2(SC-adjacent+cost framing);RQ4(design)", "weak",
    "two agents (RAG+Search) multi-round then three (Judge); majority voting+argument diversification+consensus; PubMedQA(9)/MedQA(4)/MCQ",
    "published; tool-augmented debate+judge; SC-adjacent comparisons mentioned uncoded; full text local (arXiv_2601.04742); extraction pending")

# ---- batch 5 repairs ----
R["ST034"] = ("ST034", "ClinicalAgents (MCTS + dual-memory orchestration)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "MCTS orchestration + specialist dual-memory (design only)", "0", "N", "Y (4 baseline types incl RAG+tools)", "Y", "RQ1", "moderate",
    "231 A-rows (MedQA/PubMedQA/MedBullets x77) −4.4..+24.7; baselines zero-shot-direct x168 + few-shot-CoT/RAG/tools x21 each",
    "published; SECOND-LARGEST extraction (231 rows); 4 baseline types incl RAG+tools comparators; no ablation/cost/difficulty coding; full text local (arXiv_2603.26182)")

R["ST062"] = ("ST062", "SEMA-RAG (self-evolving MAS RAG)", "unspecified", "Y",
    "N", "NA", "NA", "partial (6 reported + 2 R + Table 5 per-question calls)",
    "reported (per-question LLM calls Table 5; basis not asserted)", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "Y",
    "role (x2 +4.48/+5.0); rounds (x3 +3.38..+8.4); verification (x2 +3.46/+5.6)", "3", "N (cost present some rows not mechanism-linked)", "Y (zero-shot-CoT x21 + single-agent-RAG x59)", "N", "RQ1;RQ4;RQ2(cost partial+rounds)", "moderate",
    "80 A-rows (MMLU-med/MedQA/MedMCQA/PubMedQA x20) −0.9..+30.3; 7 B-rows 3 mechanisms; Table 5 per-question LLM calls",
    "published; I-/E-/A-Agent pipeline; n_rounds ablation = RQ2 rounds evidence; per-question call counts rare granularity; full text local (arXiv_2605.17101)")

R["ST091"] = ("ST091", "Collaborative Medical Intelligence (state-machine multimodal)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (false x12 + NA x3)", "N", "N", "N",
    "role-specialized agents analyze/discuss/revise + state-machine (design only)", "0", "N", "N", "Y", "RQ1", "weak",
    "12 A-rows MedQA zero-shot-direct +24.3..+67.0 (UNUSUALLY LARGE verify)",
    "published; role-specialized analyze/discuss/revise; deltas +24..67pp VERIFY (artifact vs genuine); MULTIMODAL C-5; not in triage; thin ablation coding")

R["ST098"] = ("ST098", "MIRAGE (parallel graph-RAG reasoning chains)", "unspecified", "N",
    "N", "NA", "NA", "N (test-time scaling framing)", "qualitative (test-time scaling)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "parallel graph-retrieval-augmented reasoning chains + synthesizer compares sub-answers (design only)", "0", "N", "Y", "N", "RQ1;RQ2(test-time scaling);RQ4(design)", "weak",
    "parallel graph-RAG chains; synthesizer compares sub-answers; Scaling Test-Time Inference framing",
    "published; not in triage; no local text; test-time-scaling RQ2 cost; parallel-chain+synthesis RQ4; extraction pending")

R["ST105"] = ("ST105", "Shared prefixes better credit (adaptive routing)", "unspecified", "N",
    "N", "NA", "NA", "N (adaptive routing efficiency framing)", "qualitative (routing efficiency)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "adaptive routing + shared prefixes for credit assignment (design only)", "0", "N", "Y", "Y", "RQ1;RQ2(cost framing);RQ4(design)", "weak",
    "Table 1 MedQA accuracy for MAD…; adaptive routing; shared prefixes",
    "preprint; not in triage; no local text; adaptive routing = ctl_adaptive family; shared-prefix credit assignment novel; MedQA comparison; extraction pending")

R["ST119"] = ("ST119", "Batch-of-Thought (cross-instance learning)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (unclear x29)", "N", "N", "Y",
    "batch size (x2 +0.9/+1.5); context sharing (x1 −0.2); unclear (x1 −0.1)", "2 (batch_size+context)", "N", "Y (self-refine x12 + zero-shot-CoT x12)", "N", "RQ1;RQ4", "moderate",
    "24 A-rows (MedQA x6 / PubMedQA x6 / MMLU-med x12) −2.8..+4.6 (SMALL); 4 B-rows AM-08 recodes; Actor-Reflector",
    "preprint; Batch-of-Thought cross-instance learning (batch_size novel mechanism family); small deltas; Actor-Reflector; not in triage")

R["ST126"] = ("ST126", "The Avengers (uniting smaller LLMs)", "unspecified", "N",
    "N", "NA", "NA", "N (small-model cost-efficiency framing)", "qualitative (cost-efficiency)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "Mixture-of-Agents aggregation of smaller LLMs (Table 2 MoA baselines; design only)", "0", "N", "Y", "Y", "RQ1;RQ2(cost framing);RQ4(design)", "weak",
    "Table 2 Mixture-of-Agents baselines (LLM aggregation); smaller-LLM coalition framing",
    "preprint; not in triage; no local text; small-model coalition RQ2 cost-efficiency; MoA aggregation RQ4; extraction pending")

# ---- batch 6 repairs ----
R["ST035"] = ("ST035", "Catfish Agent (disrupt agreement bias)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "Y (18 rows vs SC −2.8..+24 MIXED large positives)", "N",
    "Y (study-reports-stratification L4 all 337 rows; verify criteria)",
    "study-reports-stratification with L4 evidence (ALL 337 rows — highest tier; verify criteria)", "D (FALSE)", "N", "N", "Y",
    "verification (m_verify +14); topology (x2 +11/+6); prompt strategy (+5); Catfish dissent injection", "3 (+ Catfish design)", "N", "Y", "Y", "RQ1;RQ2(SC);RQ3(L4);RQ4", "strong",
    "337 rows (324 C+9 A+4 B); 18 SC rows −2.8..+24 (MedQA +12/PubMedQA +24/MedMCQA +11/MedBullets +8.9/MMLU-med −2.8/MMLU-Pro-health −2); L4 stratification all 337; 4 author-run ablations; 9 A-rows MULTIMODAL VQA (MedXpertQA-MM/PMC-VQA/Path-VQA) 0..+26",
    "preprint; Catfish = DISSENT-INJECTION mechanism (novel RQ4); L4 difficulty HIGHEST in coding — verify criteria; MULTIMODAL VQA C-5; no cost; full text local (arXiv_2505.21503)")

R["ST042"] = ("ST042", "COMED (missing middle: routing-collaboration)", "unspecified", "N",
    "N", "NA", "NA", "N (escalation routing framing)", "qualitative (escalation)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "escalation via summary-routing (routing-collaboration middle; design only)", "0", "N", "N", "N", "RQ1;RQ2(cost framing);RQ4(design)", "weak",
    "COMED missing middle between routing and collaboration; escalation uses summary-routing (Fig 1 Table 4)",
    "preprint; not in triage; no local text; routing-collaboration hybrid RQ2 cost + RQ4; extraction pending")

R["ST056"] = ("ST056", "S-DAG (subject-based DAG multi-agent)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "support agents pass reasoning to dominant agent (subject-based DAG; design only)", "0", "N", "Y (stronger-model-than-any-MAS-member x3)", "Y", "RQ1", "moderate",
    "11 A-rows MedMCQA −2.1..+6.3; baselines vote x4/self-refine x2/zero-shot-CoT x2/STRONGER-MODEL x3",
    "published; support→dominant DAG design; STRONGER-MODEL baseline present (rare strong comparator RQ1); no coded ablations/cost; full text local (arXiv_2511.06727)")

R["ST077"] = ("ST077", "Meissa (multi-modal medical agentic intelligence)", "unspecified", "N",
    "N", "NA", "NA", "N (API cost/latency/privacy framing)", "qualitative (API cost/latency/privacy)",
    "N (consensus+majority vote mentioned)", "N", "N", "possible (tier mentions; unverified)", "D", "N", "N", "N",
    "FOUR agentic paradigms compared + tool(97)/debate(19)/context(8); MDAgents recruitment+expert analysis", "4 (paradigm comparison)", "N", "Y", "Y", "RQ1;RQ2(cost framing);RQ4(paradigm comparison)", "weak",
    "Four Agentic Paradigms; tool dominant (97+48+43); debate(19); consensus+majority vote; MedQA(21)/PubMedQA(11)/MedXpertQA(5)/MCQ(3)",
    "preprint; FOUR-PARADIGM comparison = RQ4 mechanism-comparison source (like ST134); multimodal C-5; MDAgents recruitment link; full text local (arXiv_2603.09018); extraction pending")

R["ST092"] = ("ST092", "AMR-Agent (adaptive memory + reflection MAS)", "unspecified", "N",
    "N", "NA", "NA", "N (latency+adaptive cost; API framing)", "qualitative (latency/API)",
    "N (consensus+ethical overseer mentioned)", "N", "possible (difficulty mentions; unverified)", "NA", "D", "N", "N", "N",
    "adaptive memory(36) + reflection(28) + five role-specific agents + ethical overseer + agentic reflective feedback learning", "0", "N", "Y", "Y", "RQ1;RQ2(cost framing);RQ3(possible);RQ4(design)", "weak",
    "five role-specific agents; memory(36)/reflection(28); consensus+ethical overseer; MedMCQA(13)/MedQA(12)/USMLE(2)/MCQ(2); reflective feedback+external retrieval",
    "preprint; NEW-INCLUDE RE-CONFIRMATION (List 2 dedup ST092 ratio 1.00 — in formal set); memory+reflection RQ4; difficulty mentions verify RQ3 candidate; full text local (arXiv_2608.19029); extraction pending")

R["ST099"] = ("ST099", "MDTace (agentic context engineering for MDT consultation)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "Y (6 rows vs SC −8.8..+1.9 MIXED; no cost)", "N", "N", "NA", "D (false x72+FALSE x3+NA x4)", "N", "N", "Y",
    "recruitment (x2 +5.0/+4.2); hierarchy (x2 +6.6/+5.7); memory (x2 +1.8/+3.5) — clean single-factor within MDTace arm", "3", "N", "Y (4-baseline suite)", "N", "RQ1;RQ4", "strong-moderate",
    "54 A-rows (MedQA x24/PubMedQA x27/SLAKE x3) −8.8..+19.5; 6 B-rows 3 mechanisms CLEAN single-factor; specialists exchange structured statements",
    "published; agentic context engineering for MDT consultation; cleanest single-factor RQ4 template in batch; SLAKE multimodal? C-5 check; not in triage; no cost")

R["ST113"] = ("ST113", "Information-theoretic privacy control for sequential MAS", "unspecified", "N",
    "N", "NA", "NA", "N (efficiency budget framing)", "qualitative (efficiency budget)", "N", "N", "N", "NA", "D", "N", "N", "N",
    "MI-regularized training (MINE-Reg) + PrivacyLens; independent LLM agents as Input Interpreters", "0", "N", "Y (MedQA present)", "N", "RQ1;RQ4(design: privacy)", "weak",
    "information-theoretic privacy control (MI regularization MINE-Reg); PrivacyLens(16); privacy(152); five agents; MedQA(20)/MCQ",
    "preprint; MI-regularization = novel mechanism family (information-bottleneck/privacy); PrivacyLens framework; MedQA evaluation; full text local (arXiv_2603.05520); extraction pending")

# ---- batch 7 repairs ----
R["ST036"] = ("ST036", "Multi-Agent Medical Debate System (staged)", "unspecified", "Y",
    "N", "NA", "NA", "partial (derived-from-architecture; 2 numeric R)",
    "derived (architecture-based R)", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "hypothesis generation → adversarial critique stages (design only)", "0", "partial (derived R)", "Y", "Y", "RQ1;RQ4(design)", "weak",
    "2 A-rows MedQA zero-shot-direct +3.0..+13.0; staged hypothesis+adversarial-critique; per_item TRUE x2",
    "published; per-item data TRUE (RQ3 reproducibility bonus); thin extraction (2 rows); not in triage")

R["ST050"] = ("ST050", "MedLA (logic-driven MAS)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "partial",
    "self-refinement (x1 +4.2; Table 4 step-wise cumulative — multi-factor caveat)", "1 (cumulative caveat)", "N", "Y (zero-shot-direct x16 + CoT x2 + vote x2)", "N", "RQ1;RQ4(partial)", "moderate",
    "20 A-rows (MMLU-med x9/MedQA x9/MedXpertQA-Text x2) +2.6..+50.0 (HUGE verify); premise agents syllogistic logic trees; 1 selfrefine cumulative row",
    "published; syllogistic logic trees novel mechanism; STEP-WISE cumulative ablation confounds multiple elements — not single-factor (RQ4 caveat); +50 delta verify; not in triage")

R["ST057"] = ("ST057", "MDAgents (adaptive solo/MDT/ICT teams)", "unspecified", "Y",
    "N", "NA", "NA", "Y (reported x164 + R x37 + FULL-TEST-SET USD 55.24 vs 172.43)",
    "reported USD (full-test-set level; rare granularity)", "Y (25 rows vs SC WITH R 1.55/3.38)",
    "partial (R outside 0.8–1.25 window — MAS ~1.5–3.4× SC cost)", "Y (8 rows stratification; L2)",
    "author-stratified (L2; 8 rows)", "D (FALSE)", "N", "N", "N",
    "adaptive team composition solo/MDT/ICT modes with moderator review (design-level; uncoded)", "0", "partial (R on SC rows)", "Y (152 rows; 6-baseline suite)", "Y", "RQ1;RQ2(SC+cost);RQ3(L2 partial);RQ4(design)", "strong",
    "152 A-rows (MedQA x56/PubMedQA x48/MedBullets x48) −17.7..+23.4 vs 6 baselines (SC x25/zero-shot x38/few-shot x38/self-refine x12/vote x39); 25 SC rows R 1.55/3.38 + full-test USD (55.24 vs 172.43); adaptive N=3 peak 83.5%; API calls Solo 6.0/Group 20.3/Adaptive 9.3",
    "published; adaptive solo/MDT/ICT team modes RQ4 design (uncoded); FULL-TEST-SET USD rare granularity; L2 difficulty (8 rows); moderator review; prior MDAgents §4.4 analysis")

R["ST064"] = ("ST064", "Layered Debating MAS (similar disease diagnosis)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "N", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "inner-group + inter-group specialist debate (layered; design only)", "0", "N", "N", "Y", "RQ1;RQ4(design)", "weak",
    "24 A-rows JarvisD2 Chinese/English (Standard/Enhanced x6 each) vs zero-shot-direct +0.7..+22.8; inner+inter-group debate",
    "published; BILINGUAL benchmarks (JarvisD2 CN+EN); layered inner/inter-group debate; no cost/ablation coding; not in triage")

R["ST085"] = ("ST085", "When Does Latent Communication Pay? (KV-cache causal audit)", "unspecified", "N",
    "N", "NA", "NA", "N (re-encoding cost analysis)", "qualitative (re-encoding costs)",
    "N (debate/ensembling/MoA/SC comparisons mentioned)", "N", "N", "NA", "D", "N", "N", "N",
    "latent communication via relayed KV caches (sender/judger; LatentMAS relay); causal audit methodology", "0", "N", "Y (MedQA present)", "N", "RQ1;RQ2(cost analysis);RQ4(latent communication)", "weak",
    "causal audit LatentMAS relay (sender/judger); latent(60)/audit(55)/KV(24); re-encoding cost analysis; harder-not-easier finding; debate/ensembling/MoA/SC vocabulary; MedQA(27)/MCQ(2)/USMLE(1)",
    "preprint; LATENT COMMUNICATION (KV-cache relay) novel mechanism family RQ4; CAUSAL AUDIT methodology novel evaluation angle; re-encoding cost RQ2; full text local (arXiv_2608.04893); extraction pending")

R["ST107"] = ("ST107", "ReM-MoA (reasoning memory sustains MoA scaling)", "unspecified", "N",
    "N", "NA", "NA", "N (LLM-call parity framing)", "qualitative (call-count parity)",
    "N (majority voting + debate baselines mentioned)", "N", "N", "NA", "D", "N", "N", "N",
    "layered proposer agents + comparative Reviewer + reasoning memory (memory 37/21)", "0", "N", "Y (MMLU/MedQA)", "N", "RQ1;RQ2(call efficiency);RQ4(design: memory+reviewer)", "weak",
    "layered proposers + comparative Reviewer(51); reasoning memory(37/21); LLM-call parity efficiency; majority vote + debate (Du et al) baselines; MMLU(19)/MedQA(3)/MMLUredux(1); efficient LoRA",
    "preprint; REASONING MEMORY sustains MoA scaling (title thesis) RQ4 memory family; call-count parity RQ2 efficiency; full text local (arXiv_2606.24437); extraction pending")

R["ST128"] = ("ST128", "Learning to break (knowledge-enhanced MAD)", "unspecified", "Y",
    "N", "NA", "NA", "N (cost NR)", "NA", "Y (4 rows vs SC −3.3..+4.2 MIXED; no cost)", "N", "N", "NA", "D (FALSE)", "N", "N", "N",
    "multiple debater agents + judge + knowledge enhancement (design only)", "0", "N", "Y (5-baseline suite incl stronger-model + RAG)", "Y", "RQ1;RQ2(SC partial);RQ4(design)", "weak-moderate",
    "20 A-rows MMLU medical vs 5 baselines x4 (few-shot-direct/few-shot-CoT/SC/single-agent-RAG/STRONGER-MODEL); delta −23.9..+18.5 wide; 4 SC rows −3.3..+4.2 no cost",
    "published (2023 early); 5-BASELINE SUITE incl stronger-model-than-any-MAS-member (rare strong comparator); wide delta; no cost/ablation coding; not in triage")

R["ST143"] = ("ST143", "MA-PoP (Blackwell informativeness posterior pooling)", "unspecified", "N",
    "N", "NA", "NA", "N", "NA", "Y (voting baselines mentioned; pooling-vs-vote per verdict3b)", "N", "N", "NA", "D", "N", "N", "N",
    "MA-PoP pools per-agent posteriors (product-of-posteriors) BEFORE final answer; single-agent vs debate vs voting baselines", "0", "N", "Y", "Y", "RQ1;RQ2(vote baselines);RQ4(design: pooling)", "weak",
    "MA-PoP pools per-agent posteriors (product-of-posteriors estimator); six MCQ benchmarks incl MMLU Professional Medicine + MedMCQA; single-agent/debate/voting baselines (verdict3b verified)",
    "NEW INCLUDE (verdict3b medium; venue UNCONFIRMED → d040_queue); posterior-pooling = aggregation mechanism family (Blackwell informativeness grounding); NO local full text; extraction pending — fetch arXiv 2605.06028")


def main():
    repaired_total = 0
    for n in range(1, 8):
        p = HERE / f"batch{n}_verdicts.csv"
        with open(p, newline="") as f:
            rd = csv.reader(f)
            header = next(rd)
            rows = [r for r in rd if r and r[0].strip()]
        if len(header) != 26:
            header = COLS
        out = []
        n_rep = 0
        for row in rows:
            sid = row[0].strip()
            if len(row) == 26:
                out.append(row)
            elif sid in R:
                out.append(list(R[sid]))
                n_rep += 1
            else:
                # heuristic fallback: join surplus into notes, pad missing
                if len(row) > 26:
                    fixed = row[:25] + [", ".join(row[25:])]
                else:
                    fixed = row + ["NA"] * (26 - len(row))
                out.append(fixed[:26])
                n_rep += 1
        # validate
        for row in out:
            assert len(row) == 26, f"batch{n}: {row[0]} still {len(row)} fields"
        with open(p, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(out)
        repaired_total += n_rep
        print(f"batch{n}: {len(out)} rows rewritten ({n_rep} repaired)")
    print(f"total repaired: {repaired_total}")


if __name__ == "__main__":
    main()
