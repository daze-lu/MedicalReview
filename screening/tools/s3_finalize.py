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
    "X11": "仅预印本，未找到同行评审版本（D-040/A-012；已提取数据保留，只进敏感性分析 S8）",
}

# D-040 (A-012, 2026-12-13): preprint-only studies are NOT counted in the formal included set;
# their extracted data is kept for sensitivity analysis S8 ("include preprints"). A preprint that
# already has a peer-reviewed version is included with the published version as the report of record.
# Verification is a per-record human/ARB step (D-040: "须逐条核实后才改 S3_final.csv"): record
# confirmed statuses in S3/d040_verifications.csv with columns
#   record_id,status,published_doi,notes   (status: published_version_found | preprint_only_confirmed)
# This script applies them on EVERY run, so hand-edits to S3_final.csv are never lost; unverified
# included preprints stay as decided and are listed in S3/d040_queue.csv for the ARB.
D040_STATUSES = {"published_version_found", "preprint_only_confirmed"}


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
            if rid in fixes:
                settled = "A-R5 code fix"
                if m["include"] not in ("True", "False"):
                    settled += " (include blank; defaulted to exclude, ARB pending)"
            else:
                settled = "both reviewers agreed"
            rows.append({"record_id": rid, "include": str(inc), "reason_code": code,
                         "settled_by": settled,
                         "rule": "A-R5" if rid in fixes else "",
                         "basis": m["RA_just"][:200],
                         "pub_status": m["pub_status"],
                         "background_candidate": m["background_candidate"]})

    # ---- D-040: apply verified preprint statuses; queue the unverified ones ----
    ver_path = S3 / "d040_verifications.csv"
    verif = {}
    if ver_path.exists():
        with ver_path.open(encoding="utf-8") as fh:
            for v in csv.DictReader(fh):
                verif[v["record_id"].strip()] = v
    checks = {}
    check_path = S3 / "preprint_published_check.csv"
    if check_path.exists():
        with check_path.open(encoding="utf-8") as fh:
            for c in csv.DictReader(fh):
                checks[c["record_id"].strip()] = c

    d040_applied, d040_pending = [], []
    for r in rows:
        if r["include"] != "True" or r["pub_status"].strip().lower() != "preprint":
            continue
        rid = r["record_id"]
        v = verif.get(rid)
        status = (v.get("status") or "").strip() if v else ""
        if status.lower() not in D040_STATUSES:
            d040_pending.append({"record_id": rid,
                                 "check_hit": checks.get(rid, {}).get("hit", "not in check file"),
                                 "verification_status": status or "pending",
                                 "action_when_confirmed":
                                     "published_version_found -> include stays, pub report = published version; "
                                     "preprint_only_confirmed -> include=False, code X11, data kept for S8"})
            continue
        if status.lower() == "preprint_only_confirmed":
            r["include"] = "False"
            r["reason_code"] = "X11"
            r["settled_by"] = "D-040 preprint-only (A-012); extracted data kept for S8"
            r["rule"] = (v.get("notes") or "").strip()
        else:  # published_version_found
            r["rule"] = ((r.get("rule") or "") + " D-040: published version found"
                         + (f" ({v['published_doi'].strip()})" if (v.get("published_doi") or "").strip() else ""))
        d040_applied.append(rid)

    with (S3 / "d040_queue.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_id", "check_hit", "verification_status",
                                           "action_when_confirmed"])
        w.writeheader()
        w.writerows(d040_pending)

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
    n_x11 = sum(1 for r in rows if r["reason_code"] == "X11")
    print(f"D-040 (A-012): 已按核实结果应用 {len(d040_applied)} 条 (X11 共 {n_x11} 条), "
          f"待核 {len(d040_pending)} 条 -> S3/d040_queue.csv")
    if d040_pending:
        print("  核实后把结果写入 S3/d040_verifications.csv (record_id,status,published_doi,notes) "
              "再重跑本脚本; 手改 S3_final.csv 会在重跑时丢失")
    print(f"background_candidate = yes（通用领域但方法学相关）: "
          f"{sum(1 for r in rows if r['background_candidate']=='yes')}")


if __name__ == "__main__":
    main()
