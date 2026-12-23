"""Measure how often an in-scope benchmark is NAMED in a paper but not actually used to score it.

Reviewers kept reporting the same trap: a paper's abstract or dataset list names MedQA, MedMCQA or an
MMLU medical subset, yet the full text never scores anything on it. Observed causes include the name
appearing as one of an aggregate benchmark's source datasets, as training data for a distillation step,
as an unreported catalogue entry, and in one case as the authors' own BioASQ leaderboard team name.

This quantifies it over the whole screened set: of the records whose text mentions an in-scope benchmark,
how many were excluded X2 (no medical exam MCQ task)? That ratio is a property of the literature, not of
this review's procedure, and it bears directly on how much evidence actually sits on text-based medical
exam questions.

Usage: python3 analysis/benchmark_mention_vs_use.py
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S3 = ROOT / "screening" / "S3"

BENCH = {
    "MedQA": r"\bMedQA\b",
    "MedMCQA": r"\bMedMCQA\b",
    "PubMedQA": r"\bPubMedQA\b",
    "MMLU-medical": r"MMLU[- ](?:Med|Health|Clinical|Pro[- ]?Health)|clinical knowledge|professional medicine",
    "MedBullets": r"\bMedBullets\b",
    "MedXpertQA": r"\bMedXpertQA\b",
    "USMLE": r"\bUSMLE\b",
    "CMExam/CMB": r"\bCMExam\b|\bCMB\b",
}


def main() -> None:
    merged = {r["record_id"]: r for r in csv.DictReader((S3 / "S3_merged.csv").open(encoding="utf-8"))}
    pool = {json.loads(l)["record_id"]: json.loads(l)
            for l in (S3 / "pool.jsonl").open(encoding="utf-8") if l.strip()}

    mentions_any, excl_x2_with_mention, incl_with_mention = 0, 0, 0
    per_bench = Counter()
    x2_per_bench = Counter()
    examined = 0

    for rid, m in merged.items():
        p = pool.get(rid, {})
        tf = p.get("text_file")
        if not tf or not (ROOT / tf).exists():
            continue
        examined += 1
        text = (ROOT / tf).read_text(encoding="utf-8", errors="replace")
        named = [name for name, pat in BENCH.items() if re.search(pat, text, re.I)]
        if not named:
            continue
        mentions_any += 1
        for n in named:
            per_bench[n] += 1
        if m["include"] == "True":
            incl_with_mention += 1
        elif m["reason_code"] == "X2":
            excl_x2_with_mention += 1
            for n in named:
                x2_per_bench[n] += 1

    print(f"已判且有可读全文的记录: {examined}")
    print(f"  全文中出现 ≥1 个范围内基准名的: {mentions_any}")
    print(f"    最终纳入: {incl_with_mention}")
    print(f"    最终以 X2（非医学考试选择题任务）排除: {excl_x2_with_mention}")
    if mentions_any:
        print(f"  => 提到基准名却未用它评测（X2 占提到者）: "
              f"{100*excl_x2_with_mention/mentions_any:.1f}%")
    print("\n按基准：提到该基准的记录数 / 其中被 X2 排除的")
    for n in sorted(per_bench, key=lambda k: -per_bench[k]):
        tot, x2 = per_bench[n], x2_per_bench[n]
        print(f"  {n:<14} 提到 {tot:>3}   X2 排除 {x2:>3}   ({100*x2/tot:.0f}%)")
    print("\n注：X2 的含义是'有医学任务但不是考试式选择题'，因此这里的比例衡量的是"
          "\n'基准名出现' 与 '真正用它作为选择题评测' 之间的落差。")


if __name__ == "__main__":
    main()
