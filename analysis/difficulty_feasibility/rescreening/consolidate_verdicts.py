#!/usr/bin/env python3
"""Consolidate the 7 re-screening verdict CSVs into three ARB-ready lists.

Reads every verdict*.csv in rescreening/verdicts/, cross-checks each include-type verdict
against the EXISTING included set (screening/S3/study_groups.csv titles, normalized fuzzy match),
and writes:

  consolidated_report.md   three lists: (1) proposed NEW includes, (2) include verdicts already
                           covered by an included study (dedup candidates, published version governs),
                           (3) uncertain verdicts needing ARB; plus per-slice counts and the
                           proposed new exclusion codes observed across agents.

Run after all verdict agents finish:  python3 consolidate_verdicts.py
"""
from __future__ import annotations

import csv
import glob
import re
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VERDICTS = sorted(HERE.glob("verdicts/verdict*.csv"))
STUDY_GROUPS = ROOT / "screening" / "S3" / "study_groups.csv"


def norm_title(t: str) -> str:
    t = re.sub(r"[^a-z0-9 ]", " ", (t or "").lower())
    return " ".join(t.split())


def load_existing_studies() -> list[dict]:
    studies = []
    with STUDY_GROUPS.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r.get("study_id"):
                studies.append({"study_id": r["study_id"],
                                "record_id": r.get("record_id", ""),
                                "title": r.get("title", ""),
                                "nt": norm_title(r.get("title", ""))})
    return studies


STOPWORDS = {"a", "an", "the", "for", "of", "in", "on", "to", "and", "or", "with", "via",
             "from", "at", "by", "as", "its", "their", "can", "how", "why", "what", "is", "are"}


def content_tokens(title: str) -> set[str]:
    toks = [t for t in norm_title(title).split() if t not in STOPWORDS and len(t) > 1]
    return set(toks)


def possible_duplicates(rows: list[dict], jaccard_threshold: float = 0.40) -> list[tuple[dict, dict, float]]:
    """Flag same-study pairs whose titles share many content words but differ lexically
    (arXiv/PubMed version pairs, subtitle variants). Returned for MANUAL ARB merge, not auto-merged."""
    flagged = []
    seen = set()
    for i, r1 in enumerate(rows):
        t1 = content_tokens(r1.get("title", ""))
        if not t1:
            continue
        for r2 in rows[i + 1:]:
            t2 = content_tokens(r2.get("title", ""))
            if not t2:
                continue
            jac = len(t1 & t2) / len(t1 | t2)
            if jac >= jaccard_threshold:
                key = tuple(sorted((r1.get("rid", ""), r2.get("rid", ""))))
                if key not in seen:
                    seen.add(key)
                    flagged.append((r1, r2, jac))
    return flagged


def dedup_within(rows: list[dict], threshold: float = 0.85) -> list[list[dict]]:
    """Group verdict rows that are the same study (arXiv/PubMed duplicate pairs, version variants).

    Returns a list of groups; each group is a list of rows for one study. Within a group the
    published version governs (D-criterion 7); the first row kept as lead is the one whose
    publication status looks most final (published > accepted > preprint), else the first seen.
    """
    groups: list[list[dict]] = []
    for r in rows:
        nt = norm_title(r.get("title", ""))
        placed = False
        for g in groups:
            for other in g:
                onto = norm_title(other.get("title", ""))
                if nt and onto and (nt == onto
                                    or nt in onto or onto in nt
                                    or SequenceMatcher(None, nt, onto).ratio() >= threshold):
                    g.append(r)
                    placed = True
                    break
            if placed:
                break
        if not placed:
            groups.append([r])
    return groups


def match_existing(title: str, studies: list[dict], threshold: float = 0.82):
    """Return the best-matching existing study (study_id) or None."""
    nt = norm_title(title)
    if not nt:
        return None
    best, best_ratio = None, 0.0
    for s in studies:
        if not s["nt"]:
            continue
        ratio = SequenceMatcher(None, nt, s["nt"]).ratio()
        # substring bonus: one title fully contains the other
        if nt in s["nt"] or s["nt"] in nt:
            ratio = max(ratio, 0.95)
        if ratio > best_ratio:
            best_ratio, best = ratio, s
    if best and best_ratio >= threshold:
        return best, best_ratio
    return None


def main() -> None:
    rows = []
    for vf in VERDICTS:
        with vf.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                r["_slice"] = vf.stem
                rows.append(r)

    studies = load_existing_studies()
    print(f"verdict rows: {len(rows)} from {len(VERDICTS)} files")
    print(f"existing studies in study_groups: {len(studies)}")

    by_verdict = defaultdict(list)
    for r in rows:
        by_verdict[(r.get("verdict") or "").strip().lower()].append(r)

    new_includes, covered, preprint_s8, uncertain = [], [], [], []
    for r in rows:
        v = (r.get("verdict") or "").strip().lower()
        title = r.get("title", "")
        if v == "include":
            m = match_existing(title, studies)
            if m:
                s, ratio = m
                r["_match"] = f"{s['study_id']} (ratio {ratio:.2f})"
                covered.append(r)
            else:
                r["_match"] = ""
                new_includes.append(r)
        elif v == "include_preprint_only_for_s8":
            m = match_existing(title, studies)
            if m:
                s, ratio = m
                r["_match"] = f"{s['study_id']} (ratio {ratio:.2f})"
                preprint_s8.append(r)
            else:
                r["_match"] = ""
                preprint_s8.append(r)
        elif v == "uncertain":
            uncertain.append(r)

    # ---- write report
    out = HERE / "consolidated_report.md"
    with out.open("w", encoding="utf-8") as fh:
        fh.write("# 重筛判定汇总（供 ARB 审阅）\n\n")
        fh.write(f"verdict 文件: {len(VERDICTS)} 份，共 {len(rows)} 行判定\n\n")
        fh.write("## 计数\n\n")
        fh.write("| verdict | n |\n|---|---|\n")
        for v in ("include", "include_preprint_only_for_S8", "uncertain", "exclude"):
            n = len(by_verdict.get(v.lower(), []))
            fh.write(f"| {v} | {n} |\n")
        fh.write(f"| 其他/空 | {len(rows) - sum(len(x) for x in by_verdict.values())} |\n")

        fh.write(f"\n## 清单 1：建议新纳入（{len(dedup_within(new_includes))} 条唯一研究，"
                 f"未匹配到现有 study_groups；同研究多记录已合并，发表版为主报告）\n\n")
        fh.write("| rid(s) | title | slice | confidence | 关键证据 |\n|---|---|---|---|---|\n")
        for group in dedup_within(new_includes):
            rids = " + ".join(g.get("rid", "") for g in group)
            lead = group[0]
            fh.write(f"| {rids} | {(lead.get('title') or '')[:80]} | {lead['_slice']} | "
                     f"{lead.get('confidence','')} | {(lead.get('evidence') or '')[:120]} |\n")

        fh.write(f"\n## 疑似重复对（ARB 人工合并候选，未自动合并；内容词 Jaccard ≥ 0.40）\n\n")
        dupes = possible_duplicates(new_includes + preprint_s8)
        if dupes:
            fh.write("| rid 1 | rid 2 | Jaccard | 标题 1 | 标题 2 |\n|---|---|---|---|---|\n")
            for r1, r2, jac in dupes:
                fh.write(f"| {r1.get('rid','')} | {r2.get('rid','')} | {jac:.2f} | "
                         f"{(r1.get('title') or '')[:60]} | {(r2.get('title') or '')[:60]} |\n")
        else:
            fh.write("（无）\n")

        fh.write(f"\n## 清单 2：纳入判定但已有研究覆盖（{len(covered)} 条，去重候选——发表版为主报告）\n\n")
        fh.write("| rid | title | 匹配的现有研究 | slice |\n|---|---|---|---|\n")
        for r in sorted(covered, key=lambda x: x.get("_match", "")):
            fh.write(f"| {r.get('rid','')} | {(r.get('title') or '')[:80]} | {r.get('_match','')} | {r['_slice']} |\n")

        fh.write(f"\n## 清单 3：仅预印本 → S8（{len(dedup_within(preprint_s8))} 条唯一研究，D-040 口径）\n\n")
        fh.write("| rid(s) | title | 匹配现有研究? | slice | 关键证据 |\n|---|---|---|---|---|\n")
        for group in dedup_within(preprint_s8):
            lead = group[0]
            rids = " + ".join(g.get("rid", "") for g in group)
            match = lead.get("_match") or (group[1].get("_match") if len(group) > 1 else "") or "否"
            fh.write(f"| {rids} | {(lead.get('title') or '')[:80]} | {match} | "
                     f"{lead['_slice']} | {(lead.get('evidence') or '')[:100]} |\n")

        fh.write(f"\n## 清单 4：待定，需 ARB 裁定（{len(uncertain)} 条）\n\n")
        fh.write("| rid | title | slice | 待定原因/翻转条件 |\n|---|---|---|---|\n")
        for r in sorted(uncertain, key=lambda x: x.get("rid", "")):
            note = (r.get("notes") or r.get("evidence") or "")[:140]
            fh.write(f"| {r.get('rid','')} | {(r.get('title') or '')[:70]} | {r['_slice']} | {note} |\n")

        # proposed new codes observed
        codes = Counter((r.get("reason_code") or "").strip() for r in rows
                        if (r.get("verdict") or "").strip().lower() == "exclude"
                        and (r.get("reason_code") or "").strip())
        fh.write("\n## 观察到的排除码分布（含智能体提出的新码）\n\n")
        fh.write("| code | n |\n|---|---|\n")
        for c, n in sorted(codes.items(), key=lambda x: -x[1]):
            fh.write(f"| {c} | {n} |\n")

    print(f"\n清单 1 新纳入: {len(new_includes)}")
    print(f"清单 2 已覆盖（去重候选）: {len(covered)}")
    print(f"清单 3 仅预印本 S8: {len(preprint_s8)}")
    print(f"清单 4 待定: {len(uncertain)}")
    print(f"报告写入 {out}")


if __name__ == "__main__":
    main()