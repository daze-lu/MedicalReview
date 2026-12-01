"""Two risk-of-bias distributions, because they answer different questions (ruling D-023).

Run:  python3 analysis/rob_distribution.py

  by study  -- the quality of this literature. PRISMA items 18/19 want this. It counts each study once
               and covers every arm the paper reports, including arms this review never extracted.
  by row    -- how much THIS estimate is affected. It weights each study by the comparisons it
               actually contributes to the primary analysis. A `high` study contributing one row and a
               `low` study contributing eighty are not equivalent, and the by-study table hides that.
"""
from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.dataset import ROOT, load_reconciled, load_rows   # noqa: E402
from lib.selection import primary_spec                     # noqa: E402

DOMAINS = ["D1", "D2", "D3", "D4", "D5", "D6"]
LEVELS = ["low", "some concerns", "high"]


def final_files() -> list:
    """The adjudicated per-batch tables. These are the settled ratings and supersede the raters' own
    files: inter-rater agreement is only ~64% at domain level, so counting just the cells where both
    happened to agree would describe 10 studies instead of 134."""
    return sorted((ROOT / "protocol").glob("rob_final_batch*.csv"))


def rater_files() -> dict:
    """Newest file per (rater, batch): prefer the v3 re-grade, fall back to the v2 grading.

    Resolved per rater, not by one glob over everything. A glob that matched any v3 file would silently
    drop a rater who has not re-graded yet and then report single-rater studies as "agreed", which is
    the opposite of what dual rating is for.
    """
    chosen: dict = {}
    for p in sorted((ROOT / "protocol").glob("rob_?_batch_*.csv")):
        stem = p.stem                       # rob_A_batch_01 or rob_A_batch_01_v3
        parts = stem.split("_")
        rater, batch = parts[1], parts[3]
        key = (rater, batch)
        if stem.endswith("_v3") or key not in chosen:
            if key in chosen and not stem.endswith("_v3"):
                continue
            chosen[key] = p
    return chosen


def load_rob() -> tuple[dict, list]:
    """study -> {rater: row}, plus a note of which (rater, batch) files were used."""
    files = rater_files()
    out = defaultdict(dict)
    for (rater, batch), p in sorted(files.items()):
        for r in csv.DictReader(p.open(encoding="utf-8")):
            out[r["study_id"]][rater] = r
    return out, [f"{r}/{b} <- {p.name}" for (r, b), p in sorted(files.items())]


def main() -> None:
    finals = final_files()
    if finals:
        rob = defaultdict(dict)
        for p in finals:
            for r in csv.DictReader(p.open(encoding="utf-8")):
                rob[r["study_id"]]["adjudicated"] = r
        print("使用裁定后的最终表：" + "、".join(p.name for p in finals))
        agreed_override = True
    else:
        rob, used = load_rob()
        if not rob:
            raise SystemExit("no protocol/rob_*_batch_*.csv yet")
        print("使用的评定文件：" + "；".join(used))
        raters = sorted({r for v in rob.values() for r in v})
        if len(raters) < 2:
            raise SystemExit(f"只有评价者 {raters} 的结果，双人评定未完成 —— 不计算分布")
        agreed_override = False
    rows, _ = load_reconciled()
    if not rows:
        rows, _ = load_rows()
    weight = Counter(r.study for r in rows if primary_spec(r))

    if agreed_override:
        agreed = rob
        print(f"偏倚评价已覆盖并裁定 {len(agreed)} 项研究\n")
    else:
        agreed = {s: v for s, v in rob.items() if len(v) >= 2 and
                  all(len({x[d] for x in v.values()}) == 1 for d in DOMAINS)}
        print(f"偏倚评价已覆盖 {len(rob)} 项研究；两侧逐域一致的 {len(agreed)} 项")
        print(f"（未一致的 {len(rob) - len(agreed)} 项须裁定后才计入；此处只统计已一致的）\n")

    for label, w in (("按研究计数（PRISMA 18/19：描述这片文献）", None),
                     ("按进入主分析的行加权（描述本估计受的影响）", weight)):
        print(f"--- {label} ---")
        for d in DOMAINS:
            c = Counter()
            for s, v in agreed.items():
                g = next(iter(v.values()))[d]
                c[g] += 1 if w is None else w.get(s, 0)
            tot = sum(c.values())
            if not tot:
                print(f"  {d}: 无数据")
                continue
            print(f"  {d}: " + "  ".join(f"{k} {c[k]:>4} ({100*c[k]/tot:>3.0f}%)" for k in LEVELS))
        print()


if __name__ == "__main__":
    main()
