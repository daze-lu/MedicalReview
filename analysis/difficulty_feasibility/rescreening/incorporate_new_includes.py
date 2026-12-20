#!/usr/bin/env python3
"""Incorporate the 10 re-screening includes (ST138-ST147) into the formal pipeline.

Writes:
  1. proposed_new_includes_ST138-147.csv  -- ARB-ready worksheet (records, venues, caveats)
  2. appends rows to screening/S3/S3_merged.csv   (batch 21, rescreen provenance)
  3. appends rows to screening/S3/study_groups.csv (ST138-ST147, R05021-R05031)

Idempotence: skips record_ids already present in S3_merged / study_groups.
After running, regenerate S3_final.csv with tools/s3_finalize.py.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VERDICTS = ROOT / "analysis/difficulty_feasibility/rescreening/verdicts"
S3_MERGED = ROOT / "screening/S3/S3_merged.csv"
STUDY_GROUPS = ROOT / "screening/S3/study_groups.csv"
WORKSHEET = ROOT / "analysis/difficulty_feasibility/rescreening/proposed_new_includes_ST138-147.csv"

# (proposed_st, proposed_rid, source_rid, title, year, pub_status, venue,
#  confidence, verdict_source, needs_adjudication, caveats, evidence)
STUDIES = [
    ("ST138", "R05021", "AX2405.07960",
     "AgentClinic: a multimodal agent benchmark to evaluate AI in simulated clinical environments",
     2026, "published", "npj Digital Medicine 2026;9(1):499, doi:10.1038/s41746-026-02674-7",
     "high", "verdict1", "False",
     "arXiv record; journal version governs (D-040); merge with PM42045532 as one study",
     "LLM-powered Patient/Measurement/Doctor/Moderator agents exchange dialogue before diagnosis (Appendix A.1); Appendix F.4 compares models"),
    ("ST138", "R05022", "PM42045532",
     "AgentClinic: a multimodal benchmark for tool-using clinical AI agents",
     2026, "published", "npj Digital Medicine 2026;9(1):499, doi:10.1038/s41746-026-02674-7",
     "high", "verdict1", "False",
     "journal version of R05021; published version governs",
     "same study as AX2405.07960 (verdict1 noted DUPLICATE, merge per criterion 7)"),
    ("ST139", "R05023", "AX2604.09482",
     "Process Reward Agents for Steering Knowledge-Intensive Reasoning",
     2026, "published", "ICML 2026 (accepted, per arXiv comment)",
     "high", "verdict1", "False",
     "",
     "PRA (process reward agent) interacts with a frozen policy model online - observes reasoning trace, decides steering"),
    ("ST140", "R05024", "AX2609.02191",
     "Examining the Vulnerability of Multi-Agent Medical Systems to Human Intervention",
     2026, "preprint", "workshop-formatted ('Scaling Environments for Agents (SEA)') - venue unclear",
     "medium", "verdict1", "True",
     "qualifying-workshop candidate per C-7 pending venue confirmation; ARB ruling needed",
     "five-agent medical framework on GPT-4.1 (Patient, Doctor, Specialist, Measurement, Priming); each agent communicates before final answer"),
    ("ST141", "R05025", "AX2401.15269",
     "Improving Medical Reasoning through Retrieval and Self-Reflection with Retrieval-Augmented Generation (Self-BioRAG)",
     2024, "published", "ISMB 2024",
     "medium", "verdict3a", "True",
     "Self-RAG-style single-weight critic/generator roles; downgrade to X4 if review requires >=2 distinct model instances (roles vs instances ruling needed)",
     "separate Critic LM and Generator LM; critic assesses rationales (relevance/support/utility) before final answer; MedQA/MedMCQA/MMLU MCQ + accuracy; weights released"),
    ("ST142", "R05026", "AX2607.17266",
     "Debate-on-Graph: Reliable and Adaptive Reasoning of Large Language Model on Uncertain Knowledge Graphs",
     2026, "published", "ECML-PKDD 2026",
     "high", "verdict3b", "False",
     "",
     "four-role MAD (Proponent/Challenger/Decision-Making/Judge) exchanging content (Sec 4.2); MedQA-US 200 four-option MCQ; LLM-reasoning and KG-enhanced baselines + ablations"),
    ("ST143", "R05027", "AX2605.06028",
     "Multi-agent decision making: A Blackwell's informativeness approach (MA-PoP)",
     2026, "preprint", "venue unconfirmed",
     "medium", "verdict3b", "True",
     "venue unconfirmed - D-040 verification queued (d040_queue); downgrade to preprint-only for S8 if no published version found",
     "MA-PoP pools per-agent posteriors (product-of-posteriors estimator) BEFORE final answer; six MCQ benchmarks incl. MMLU Professional Medicine and MedMCQA; single-agent vs debate vs voting baselines"),
    ("ST144", "R05028", "AX2508.12393",
     "MedKGent: A Large Language Model Agent Framework for Constructing Temporally Evolving Medical Knowledge Graphs",
     2025, "published", "npj Digital Medicine (target journal)",
     "medium", "verdict4", "True",
     "CROSS-AGENT DISAGREEMENT: verdict4 include (MedQA-US/MMLU-Med objective MCQ verified) vs verdict7a exclude X13 (criterion 2, generic). ARB to confirm; verdict4 evidence is benchmark-specific",
     "Extractor Agent + Constructor Agent build temporally evolving medical KG; knowledge-augmented QA on MedQA-US, MMLU-Med, PubMedQA, BioASQ, MedDDx across 5 LLMs; direct vs SemMedDB-RAG vs OurKG-RAG baselines"),
    ("ST145", "R05029", "AX2604.10389",
     "BLUEmed: Retrieval-Augmented Multi-Agent Debate for Clinical Error Detection",
     2026, "published", "ICHI 2026",
     "high", "verdict7b (verdict4: uncertain, low conf.)", "False",
     "soft cross-agent disagreement (verdict4 uncertain X6 'verify MCQ'; verdict7b full-text verified include) - resolved in favor of higher-confidence full-text verdict; ARB sign-off optional",
     "2 domain-expert agents + Adjudicator Judge debate with hybrid RAG (full text verified); clinical error detection with extractable numbers"),
    ("ST146", "R05030", "AX2608.03648",
     "Group Perspective Matters: Regulating Debate Relationships Can Mitigate Blind Conformity in Multi-Agent Debate (DEAR)",
     2026, "published", "NeurIPS 2026 (accepted)",
     "high", "verdict7b", "False",
     "",
     "DEAR regulates debate relationships among multiple agents; pass-2 full-text verified; medical MCQ subsets; baselines + ablations"),
    ("ST147", "R05031", "AX2601.02854",
     "M3MAD-Bench: Multi-Dimensional Evaluation of Multi-Agent Debate Across Domains and Models",
     2026, "preprint", "venue unconfirmed (benchmark paper)",
     "high", "verdict7b", "True",
     "venue unconfirmed - D-040 verification queued; benchmark contribution (MedMCQA + MedQA text MCQ for Medicine domain) - ARB to confirm benchmark papers qualify under criterion set",
     "MAD evaluation benchmark; Medicine domain = MedMCQA + MedQA (text MCQ); tables give per-configuration accuracy"),
]


def load_verdict_titles() -> dict[str, str]:
    """Full titles from verdict CSVs (report tables truncate)."""
    titles: dict[str, str] = {}
    for path in sorted(VERDICTS.glob("verdict*.csv")):
        with path.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                rid = (r.get("rid") or r.get("record_id") or "").strip()
                t = (r.get("title") or "").strip()
                if rid and t and rid not in titles:
                    titles[rid] = t
    return titles


def main() -> None:
    vt = load_verdict_titles()

    # ---- 1. worksheet ----
    fields = ["proposed_st_id", "proposed_record_id", "source_rid", "title", "year",
              "pub_status", "venue", "agent_confidence", "verdict_source",
              "needs_adjudication", "caveats", "key_evidence"]
    with WORKSHEET.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for (st, rid, src, title, year, pub, venue, conf, vsrc, arb, caveats, evid) in STUDIES:
            w.writerow({"proposed_st_id": st, "proposed_record_id": rid, "source_rid": src,
                        "title": vt.get(src, title), "year": year, "pub_status": pub,
                        "venue": venue, "agent_confidence": conf, "verdict_source": vsrc,
                        "needs_adjudication": arb, "caveats": caveats, "key_evidence": evid})
    print(f"worksheet: {WORKSHEET.name} ({len(STUDIES)} records)")

    # ---- 2. S3_merged rows (batch 21) ----
    with S3_MERGED.open(newline="", encoding="utf-8") as fh:
        rd = csv.DictReader(fh)
        merged_fields = rd.fieldnames
        merged = list(rd)
    have = {r["record_id"] for r in merged}
    new_merged = []
    for (st, rid, src, title, year, pub, venue, conf, vsrc, arb, caveats, evid) in STUDIES:
        if rid in have:
            print(f"  skip {rid} (already in S3_merged)")
            continue
        just = f"rescreen 2026-12 ({vsrc}): {evid}" + (f" | caveat: {caveats}" if caveats else "")
        new_merged.append({
            "record_id": rid, "batch": "21",
            "RA": "include", "RA_code": "", "RA_just": just,
            "RB": "include", "RB_code": "", "RB_just": just,
            "agree": "True", "include": "True", "reason_code": "",
            "pub_status": pub, "background_candidate": "", "needs_adjudication": arb,
        })
    with S3_MERGED.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=merged_fields)
        w.writeheader()
        w.writerows(merged + new_merged)
    print(f"S3_merged: +{len(new_merged)} rows (batch 21) -> {len(merged) + len(new_merged)} total")

    # ---- 3. study_groups rows ----
    with STUDY_GROUPS.open(newline="", encoding="utf-8") as fh:
        rd = csv.DictReader(fh)
        sg_fields = rd.fieldnames
        sg = list(rd)
    have_r = {r["record_id"] for r in sg}
    per_study: dict[str, int] = {}
    for (st, rid, *_rest) in STUDIES:
        per_study[st] = per_study.get(st, 0) + 1
    new_sg = []
    for (st, rid, src, title, year, pub, venue, conf, vsrc, arb, caveats, evid) in STUDIES:
        if rid in have_r:
            print(f"  skip study_groups {rid} (already present)")
            continue
        dois = "10.1038/s41746-026-02674-7" if (st == "ST138" and src == "PM42045532") else ""
        new_sg.append({
            "record_id": rid, "study_id": st, "n_reports_in_study": per_study[st],
            "grouped_by": ("manual: arXiv and journal (npj Digital Medicine) versions of one study"
                           if st == "ST138" else "singleton"),
            "title": vt.get(src, title), "year": year, "dois": dois,
        })
    with STUDY_GROUPS.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=sg_fields)
        w.writeheader()
        w.writerows(sg + new_sg)
    print(f"study_groups: +{len(new_sg)} rows (ST138-ST147) -> {len(sg) + len(new_sg)} total")


if __name__ == "__main__":
    main()