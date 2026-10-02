"""Merge the two reviewers' S3 decisions, compute agreement, and list what needs adjudication.

Agreement is computed on the decision that matters — include vs exclude. Disagreement about WHICH
exclusion code applies, when both reviewers excluded, is a different thing: it measures consistency of
reason recording, not of eligibility judgement, so it is reported separately and never mixed into kappa
(rule A-R5).

Nothing is resolved here. A record both reviewers included is included; a record both excluded is
excluded; anything else is written to disagreements.csv for adjudication under the pre-registered rules.

Output  screening/S3/S3_merged.csv        one row per record, with both reviewers' calls
        screening/S3/disagreements.csv    decision-level disagreements, for adjudication
        screening/S3/code_conflicts.csv   both excluded, different code (A-R5)
        screening/S3/S3_agreement.json    kappa overall and per batch

Usage: python3 screening/tools/s3_merge.py
"""
from __future__ import annotations

import csv
import glob
import json
import os
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
FIELDS = ["record_id", "decision", "reason_code", "study_group", "pub_status",
          "background_candidate", "justification"]

# Clarification C-2 in the instructions illustrates the IN1 line by naming three calibration records
# AND their verdicts. Those three also occur in the main batches, so for them the reviewers read the
# answer in their own binding instructions: their agreement is not independent and inflates kappa.
# Kappa is therefore reported both ways, and the primary figure is the one that excludes them.
ILLUSTRATED_IN_INSTRUCTIONS = {"R02350", "R02378", "R02831"}
CALIBRATION_SET = Path(__file__).resolve().parents[2] / "screening" / "S3" / "calibration" / "S3_calibration.jsonl"


def load(side: str) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for f in sorted(glob.glob(str(S3 / side / "S3_batch_*.csv"))):
        batch = os.path.basename(f).replace("S3_batch_", "").replace(".csv", "")
        for r in csv.DictReader(Path(f).open(encoding="utf-8")):
            rid = r["record_id"].strip()
            if rid in out:
                raise SystemExit(f"{side}: duplicate decision for {rid}")
            out[rid] = {**r, "batch": batch}
    return out


def kappa(a: list[bool], b: list[bool]) -> dict:
    n = len(a)
    if n == 0:
        return {"n": 0, "kappa": None}
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return {"n": n, "po": round(po, 4), "pe": round(pe, 4),
            "kappa": round((po - pe) / (1 - pe), 4) if pe < 1 else None,
            "both_include": sum(x and y for x, y in zip(a, b)),
            "both_exclude": sum((not x) and (not y) for x, y in zip(a, b)),
            "A_only": sum(x and not y for x, y in zip(a, b)),
            "B_only": sum(y and not x for x, y in zip(a, b))}


def main() -> None:
    A, B = load("RA"), load("RB")
    ids = sorted(set(A) & set(B))
    only = sorted(set(A) ^ set(B))
    inc = lambda r: r["decision"].strip().lower() == "include"

    merged, dis, codes = [], [], []
    for rid in ids:
        a, b = A[rid], B[rid]
        ia, ib = inc(a), inc(b)
        row = {"record_id": rid, "batch": a["batch"],
               "RA": a["decision"], "RA_code": a["reason_code"], "RA_just": a["justification"],
               "RB": b["decision"], "RB_code": b["reason_code"], "RB_just": b["justification"],
               "agree": ia == ib, "include": "" if ia != ib else str(ia),
               "reason_code": a["reason_code"] if (not ia and not ib
                                                  and a["reason_code"] == b["reason_code"]) else "",
               "pub_status": a["pub_status"] if a["pub_status"] == b["pub_status"] else "",
               "background_candidate": "yes" if "yes" in (a["background_candidate"],
                                                          b["background_candidate"]) else "",
               "needs_adjudication": str(ia != ib or (not ia and not ib
                                                      and a["reason_code"] != b["reason_code"])
                                         or a["pub_status"] != b["pub_status"])}
        merged.append(row)
        if ia != ib:
            dis.append(row)
        elif not ia and a["reason_code"] != b["reason_code"]:
            codes.append(row)

    for path, rows in ((S3 / "S3_merged.csv", merged), (S3 / "disagreements.csv", dis),
                       (S3 / "code_conflicts.csv", codes)):
        with path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(merged[0].keys()))
            w.writeheader(); w.writerows(rows)

    overall = kappa([inc(A[i]) for i in ids], [inc(B[i]) for i in ids])
    clean_ids = [i for i in ids if i not in ILLUSTRATED_IN_INSTRUCTIONS]
    overall_clean = kappa([inc(A[i]) for i in clean_ids], [inc(B[i]) for i in clean_ids])

    # The 12 calibration records recur in the main batches, which yields a free intra-reviewer
    # consistency check: did each reviewer decide the same record the same way twice, weeks apart,
    # without being able to see the earlier verdict?
    intra = {}
    if CALIBRATION_SET.exists():
        import json as _json
        cal_ids = [_json.loads(l)["record_id"] for l in CALIBRATION_SET.open(encoding="utf-8")
                   if l.strip()]
        for side, batches in (("RA", A), ("RB", B)):
            cpath = S3 / "calibration" / f"{side}.csv"
            if not cpath.exists():
                continue
            cal = {r["record_id"]: r for r in csv.DictReader(cpath.open(encoding="utf-8"))}
            pairs = [(cal[i], batches[i]) for i in cal_ids if i in cal and i in batches]
            same = sum(1 for c, b in pairs if inc(c) == inc(b))
            flips = [c["record_id"] for c, b in pairs if inc(c) != inc(b)]
            intra[side] = {"n": len(pairs), "same_decision": same,
                           "consistency": round(same / len(pairs), 4) if pairs else None,
                           "flipped": flips}
    per_batch = {}
    for b in sorted({A[i]["batch"] for i in ids}):
        sub = [i for i in ids if A[i]["batch"] == b]
        per_batch[b] = kappa([inc(A[i]) for i in sub], [inc(B[i]) for i in sub])
    summary = {"records_both_reviewers": len(ids), "records_one_reviewer_only": only,
               "overall": overall,
               "overall_excluding_instruction_illustrated": overall_clean,
               "instruction_illustrated_records": sorted(ILLUSTRATED_IN_INSTRUCTIONS & set(ids)),
               "intra_reviewer_consistency_on_calibration_records": intra,
               "per_batch": per_batch,
               "decision_disagreements": len(dis), "code_only_conflicts": len(codes),
               "pub_status_conflicts": sum(1 for r in merged if r["pub_status"] == ""),
               "exclusion_codes_agreed": dict(sorted(Counter(
                   r["reason_code"] for r in merged if r["reason_code"]).items()))}
    (S3 / "S3_agreement.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1),
                                          encoding="utf-8")

    print(f"两位评审都判过的记录: {len(ids)}" + (f"   仅一方: {only}" if only else ""))
    print(f"总体          n={overall['n']}  po={overall['po']}  κ={overall['kappa']}")
    print(f"排除被指令点名的 3 条后  n={overall_clean['n']}  po={overall_clean['po']}  "
          f"κ={overall_clean['kappa']}   ← 以此为主要指标")
    print(f"  都纳入 {overall['both_include']} | 都排除 {overall['both_exclude']} | "
          f"仅 A 纳入 {overall['A_only']} | 仅 B 纳入 {overall['B_only']}")
    print(f"\n决定分歧 {len(dis)}  |  仅排除码不同 {len(codes)}  |  pub_status 不一致 "
          f"{summary['pub_status_conflicts']}")
    print("\n逐批 κ:")
    for b, k in per_batch.items():
        print(f"  batch {b}: n={k['n']:>3}  po={k['po']}  κ={k['kappa']}")
    print("\n两人一致的排除码分布:", summary["exclusion_codes_agreed"])
    if intra:
        print("\n评审自身前后一致性（校准轮 vs 正式批次，同一记录判两次）:")
        for side, v in intra.items():
            print(f"  {side}: {v['same_decision']}/{v['n']} 一致 ({v['consistency']})"
                  + (f"  改判: {v['flipped']}" if v["flipped"] else ""))
    if dis:
        print("\n待裁定的决定分歧:")
        for r in dis:
            print(f"  {r['record_id']} (b{r['batch']})  A={r['RA']}/{r['RA_code']}  "
                  f"B={r['RB']}/{r['RB_code']}")


if __name__ == "__main__":
    main()
