"""Produce the final S3 decision set: agreed calls plus adjudicated ones, with every code resolved.

Three inputs settle every record:
  S3_merged.csv        both reviewers' calls
  adjudicated.csv      the decision disagreements, resolved under the pre-registered rules
  mechanical_fixes.csv the code-only conflicts, resolved by A-R5 (first applicable code in table order)
  full_sweep.csv       round 2: rules written after early batches (A-R1, A-R13, A-R14, A-R15) applied to
                       the records both reviewers AGREED on, which the first pass never re-checked

The output is regenerated from these sources every run, so it must never be patched in place — a patch
is silently lost on the next run. Anything that changes a decision belongs in one of the inputs above.
pub_status conflicts are resolved by A-R7/A-R9: judge by the DOI / conference record, and pub_status
describes the REPORT, so a preprint report of a published study stays `preprint`.

Output  screening/S3/S3_final.csv       one row per record: include, code, how it was settled
        screening/S3/exclusion_table.csv  the PRISMA item 16b table, by code with counts

Usage: python3 screening/tools/s3_finalize.py
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
CODE_MEANING = {
    "X1": "非 LLM 多代理系统",
    "X2": "非医学考试式选择题任务",
    "X3": "主要输入为多模态",
    "X4": "主要结局为开放式生成，无客观判分",
    "X5": "没有可提取的数值结果",
    "X6": "既无基线也无内部消融，无法分离多代理贡献",
    "X7": "非原创实验（综述、观点、方案、来信）",
    "X8": "时间范围外", "X9": "语言不符", "X10": "全文无法获取",
}


def main() -> None:
    merged = {r["record_id"]: r for r in csv.DictReader((S3 / "S3_merged.csv").open(encoding="utf-8"))}
    adj = {r["record_id"]: r for r in csv.DictReader((S3 / "adjudicated.csv").open(encoding="utf-8"))}
    fixes = {r["record_id"]: r for r in csv.DictReader((S3 / "mechanical_fixes.csv").open(encoding="utf-8"))}
    sweep_path = S3 / "full_sweep.csv"
    sweep = {r["record_id"]: r for r in csv.DictReader(sweep_path.open(encoding="utf-8"))
             if r["action"] == "changed"} if sweep_path.exists() else {}
    pool = {json.loads(l)["record_id"]: json.loads(l)
            for l in (S3 / "pool.jsonl").open(encoding="utf-8") if l.strip()}

    rows = []
    for rid, m in sorted(merged.items()):
        if rid in sweep:                      # round 2 supersedes both agreement and round-1 adjudication
            w = sweep[rid]
            inc = w["new_decision"].strip().lower() == "include"
            rows.append({"record_id": rid, "include": str(inc),
                         "reason_code": "" if inc else w["new_code"],
                         "settled_by": "full rule sweep (round 2)", "rule": w["rule_applied"],
                         "basis": w["basis"], "pub_status": m["pub_status"],
                         "background_candidate": m["background_candidate"]})
        elif rid in adj:
            a = adj[rid]
            inc = a["decision"].strip().lower() == "include"
            rows.append({"record_id": rid, "include": str(inc),
                         "reason_code": "" if inc else a["reason_code"],
                         "settled_by": "adjudication", "rule": a["rule_applied"],
                         "basis": a["basis"],
                         "pub_status": m["pub_status"] or m["RA"] and "",
                         "background_candidate": m["background_candidate"]})
        else:
            inc = m["include"] == "True"
            code = "" if inc else (fixes[rid]["resolved_code"] if rid in fixes else m["reason_code"])
            rows.append({"record_id": rid, "include": str(inc), "reason_code": code,
                         "settled_by": "A-R5 code fix" if rid in fixes else "both reviewers agreed",
                         "rule": "A-R5" if rid in fixes else "",
                         "basis": m["RA_just"][:200],
                         "pub_status": m["pub_status"],
                         "background_candidate": m["background_candidate"]})

    # every excluded record must carry exactly one code
    bad = [r["record_id"] for r in rows if r["include"] == "False" and not r["reason_code"]]
    if bad:
        raise SystemExit(f"排除但无理由码: {bad}")

    with (S3 / "S3_final.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    codes = Counter(r["reason_code"] for r in rows if r["include"] == "False")
    with (S3 / "exclusion_table.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["reason_code", "meaning", "n_reports"])
        for c in sorted(codes, key=lambda x: int(x[1:])):
            w.writerow([c, CODE_MEANING.get(c, ""), codes[c]])

    inc = [r for r in rows if r["include"] == "True"]
    print(f"S3 判定完成: {len(rows)} 条")
    print(f"  纳入 {len(inc)}   排除 {len(rows)-len(inc)}")
    print(f"  结算方式: {dict(Counter(r['settled_by'] for r in rows))}")
    print("\n排除原因（PRISMA 16b）:")
    for c in sorted(codes, key=lambda x: int(x[1:])):
        print(f"  {c:<4} {CODE_MEANING.get(c,''):<34} {codes[c]:>4}")
    pub = Counter(r["pub_status"] for r in inc)
    print(f"\n纳入 report 的发表状态: {dict(pub)}")
    print(f"background_candidate = yes（通用领域但方法学相关）: "
          f"{sum(1 for r in rows if r['background_candidate']=='yes')}")


if __name__ == "__main__":
    main()
