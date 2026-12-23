#!/usr/bin/env python3
"""Working-paper generator for the RQ evidence review, batch by batch.

Usage: python3 batch_helper.py <batch_number>   (default 1)

For each study in batch{N}_assignments.csv:
  - has_reconciled=Y: parse extraction/v2/reconciled/{sid}.csv into per-RQ evidence
    summaries (agent-count ablations, self-consistency rows, cost, difficulty,
    mechanism ablations, Type-A effect-size rows).
  - all studies: resolve triage.csv metadata (rid, then title fallback) and check
    local full-text availability in extraction/text/.
Writes batch{N}_working_paper.txt and prints the first part.
"""
import csv
import os
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def norm(t):
    return re.sub(r"[^a-z0-9 ]", " ", (t or "").lower()).split()


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    with (HERE / f"batch{n}_assignments.csv").open() as f:
        studies = list(csv.DictReader(f))

    # triage index (rid + title fallback)
    triage, triage_by_title = {}, {}
    with (ROOT / "screening/triage.csv").open() as f:
        for r in csv.DictReader(f):
            triage[r["rid"]] = r
            triage_by_title[tuple(norm(r.get("title", "")))] = r
    # S3_final decisions
    s3 = {}
    with (ROOT / "screening/S3/S3_final.csv").open() as f:
        for r in csv.DictReader(f):
            s3[r["record_id"]] = r
    ft_files = sorted(os.listdir(ROOT / "extraction/text"))

    out = []
    p = out.append
    p(f"# batch{n} working paper ({len(studies)} studies)")

    for st in studies:
        sid, title = st["study_id"], st["title"]
        p(f"\n## {sid} — {title[:95]} ({st['year']}) reconciled={st['has_reconciled']}")
        rids = [x for x in st["record_rids"].split(";") if x]

        if st["has_reconciled"] == "Y":
            rp = ROOT / f"extraction/v2/reconciled/{sid}.csv"
            if not rp.exists():
                p("  [reconciled file MISSING]")
            else:
                with rp.open() as f:
                    rows = list(csv.DictReader(f))
                ct = Counter((r.get("comparison_type", "") or "?") for r in rows)
                p(f"  rows={len(rows)} comparison_types={dict(ct)}")

                # ---- RQ2: agent-count ablations ----
                nb = [r for r in rows if (r.get("ablated_factor", "") or "") == "n_agents"]
                p(f"  RQ2 agent-count ablation rows: {len(nb)}")
                for r in nb:
                    p(f"    - cond={ (r.get('condition_id','') or '')[:28] } arm={ (r.get('baseline_arm_id','') or '')[:28] } "
                      f"n_agents={r.get('n_agents','')} acc {r.get('acc_baseline','?')}->{r.get('acc_mas','?')} "
                      f"delta={r.get('delta_acc','?')} usd={r.get('usd','NR')} R={r.get('R','NR')} "
                      f"cost_src={r.get('cost_source','NR')} rounds={r.get('n_rounds','NR')}")
                # ---- RQ2: self-consistency ----
                sc = [r for r in rows
                      if "self-consistency" in ((r.get("baseline_config", "") or "") + (r.get("ablated_factor", "") or "")).lower()
                      or "self_consistency" in ((r.get("baseline_config", "") or "") + (r.get("ablated_factor", "") or "")).lower()]
                p(f"  RQ2 self-consistency rows: {len(sc)}")
                for r in sc[:6]:
                    p(f"    - cfg={r.get('baseline_config','')} bench={ (r.get('benchmark','') or '')[:28] } "
                      f"delta={r.get('delta_acc','?')} R={r.get('R','NR')} usd={r.get('usd','NR')}")
                # ---- RQ2: cost generally ----
                costs = Counter((r.get("cost_source", "") or "NR") for r in rows)
                usd_rows = [r for r in rows if num(r.get("usd")) is not None]
                R_rows = [r for r in rows if num(r.get("R")) is not None]
                p(f"  cost: cost_source={dict(costs)}; numeric usd rows={len(usd_rows)}; numeric R rows={len(R_rows)}")

                # ---- RQ3: difficulty ----
                ds = Counter((r.get("difficulty_stratified", "") or "") for r in rows)
                p(f"  RQ3 difficulty_stratified: {dict(ds)}")
                dl = Counter((r.get("difficulty_level", "") or "") for r in rows
                             if (r.get("difficulty_level", "") or "") not in ("", "NA"))
                if dl:
                    p(f"  difficulty_level: {dict(list(dl.items())[:8])}")
                de = Counter((r.get("difficulty_evidence_level", "") or "") for r in rows
                             if (r.get("difficulty_evidence_level", "") or "") not in ("", "NA"))
                if de:
                    p(f"  difficulty_evidence_level: {dict(de)}")
                pi = Counter((r.get("per_item_available", "") or "") for r in rows)
                p(f"  per_item_available: {dict(pi)}")

                # ---- RQ4: mechanism ablations ----
                mb = [r for r in rows if (r.get("comparison_type", "") or "") == "B"
                      and (r.get("ablated_factor", "") or "") not in ("", "NA")]
                fac = Counter((r.get("ablated_factor", "") or "?") for r in mb)
                p(f"  RQ4 Type-B ablation factors: {dict(fac)}")
                for r in mb[:10]:
                    p(f"    - {r.get('ablated_factor','')} | bench={ (r.get('benchmark','') or '')[:26] } "
                      f"delta={r.get('delta_acc','?')} R={r.get('R','NR')} usd={r.get('usd','NR')} "
                      f"note={ (r.get('acc_note','') or '')[:60] }")

                # ---- RQ1: effect sizes ----
                a_rows = [r for r in rows if (r.get("comparison_type", "") or "") == "A"]
                benches = Counter((r.get("benchmark", "") or "")[:30] for r in a_rows)
                bases = Counter((r.get("baseline_config", "") or "")[:35] for r in a_rows)
                deltas = [num(r.get("delta_acc")) for r in a_rows if num(r.get("delta_acc")) is not None]
                p(f"  RQ1 Type-A rows={len(a_rows)}; benchmarks={dict(list(benches.items())[:6])}")
                p(f"  baseline_configs={dict(list(bases.items())[:8])}")
                if deltas:
                    p(f"  delta_acc range {min(deltas):.1f}..{max(deltas):.1f} (n={len(deltas)})")
        else:
            p("  [no reconciled extraction — review at full-text/screening level]")

        # ---- triage + fulltext + S3 for every study ----
        tset = set()
        for rid in rids:
            t = triage.get(rid)
            if not t:
                # title fallback
                key = tuple(norm(title))
                t = triage_by_title.get(key)
                if t:
                    p(f"  triage (title match): rid={t['rid']}")
            if t:
                tset.add(t["rid"])
                p(f"  triage: rid={t['rid']} src={t.get('src','')} tier={t.get('tier','')} "
                  f"score={t.get('score','')} fBench={t.get('fBench','')} link={ (t.get('link','') or '')[:85] }")
                link = t.get("link", "") or ""
                m = re.search(r"(\d{4}\.\d{4,5})", link)
                found = []
                if m:
                    found = [f for f in ft_files if m.group(1) in f]
                doi_m = re.search(r"(10\.\d{4,9}/[^\s&?]+)", link)
                if doi_m:
                    d = doi_m.group(1).replace("/", "_").replace(".", "_")[:34]
                    found += [f for f in ft_files if d in f]
                p(f"  fulltext: {'FOUND ' + found[0] if found else 'NOT FOUND locally'}")
            else:
                p(f"  triage: rid={rid} NOT IN triage.csv (title fallback also missed)")
            s = s3.get(rid)
            if s:
                p(f"  S3: include={s.get('include','')} pub={s.get('pub_status','')} "
                  f"rule={ (s.get('rule','') or '')[:55] } basis={ (s.get('basis','') or '')[:55] }")

    txt = "\n".join(out)
    (HERE / f"batch{n}_working_paper.txt").write_text(txt)
    print(txt[:4000])
    print(f"\n[... batch{n}_working_paper.txt written, {len(out)} lines total]")


if __name__ == "__main__":
    main()