#!/usr/bin/env python3
"""Correct the agent count of the reported GoA system in ST002 from 4 to 3, 2026-12-21.

The paper selects three agents from a pool of six (its condition label here is "topk3"; the risk-of-bias note
says "GoA at top-k=3" for the main results too); 4 was an extraction error, noted on 2026-12-19 in
analysis/difficulty_feasibility/rescreening/STATUS_2026-12-19.md. The variant with the whole
pool ("topk6") carried the same 4 and is set to 6. No accuracy and no primary row's agent band changes. Awaits the review lead's confirmation. Idempotent.
"""
import csv
from pathlib import Path

PATH = Path(__file__).resolve().parent / "reconciled" / "ST002.csv"
TAG = "[agent count corrected 2026-12-21]"
with PATH.open(newline="", encoding="utf-8") as fh:
    reader = csv.DictReader(fh)
    fields, rows = reader.fieldnames, list(reader)
n = 0
for r in rows:
    if r["arm_id"] == "goa" and "topk6" not in r["cond_id"].split("~")[4] and r["n_agents"].strip() == "4":
        assert r["agent_bin"].strip() == "A2"
        r["n_agents"] = "3"
        r["recon_note"] = f"{r.get('recon_note', '')} {TAG} was 4 (three agents selected from a pool of six).".strip()
        n += 1
    # The variant that uses the whole pool ("topk6") carried the same 4; it has six agents (band A3, five to seven).
    if r["arm_id"] == "goa" and "topk6" in r["cond_id"].split("~")[4] and r["n_agents"].strip() == "4":
        assert r["primary"].strip().upper() == "FALSE"
        r["n_agents"], r["agent_bin"] = "6", "A3"
        r["recon_note"] = f"{r.get('recon_note', '')} {TAG} was 4 (all six agents of the pool); band A2 to A3.".strip()
        n += 1
with PATH.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
print("ST002:", n, "rows changed")
