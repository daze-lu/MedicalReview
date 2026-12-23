#!/usr/bin/env python3
"""How often the review's 95% study-cluster bootstrap interval covers the truth, by number of studies (2026-12-21).

Post hoc, asked for by the statistics review (paper/npj-Digital-Medicine/reviews/v5). Simulated studies have a true
median gain of zero, normal study effects (SD 5 pp) and normal comparison effects within a study (SD 4 pp); the number
of comparisons per study is drawn from the primary studies. The interval is that of the review: percentiles of the
pooled median when studies are resampled with replacement. Feeds only the statement in Methods that intervals are
shown for at least ten studies. Output: analysis/outputs/bootstrap_coverage.csv
"""
import csv
import random
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
from lib import selection as S  # noqa: E402
from lib.dataset import load_reconciled  # noqa: E402

REPS, BOOT = 1000, 400
sets = defaultdict(set)
for r in load_reconciled()[0]:
    if S.primary_spec(r):
        t = (r.tie_group_id or "").strip()
        sets[r.study].add(t if t.upper() not in {"NA", "NR", ""} else id(r))
sizes = sorted(len(v) for v in sets.values())
rng = random.Random(20261221)
out = []
for k in (5, 7, 10, 15, 29):
    hit = 0
    for _ in range(REPS):
        data = []
        for _ in range(k):
            u = rng.gauss(0, 5)
            data.append([u + rng.gauss(0, 4) for _ in range(rng.choice(sizes))])
        meds = sorted(st.median(x for d in rng.choices(data, k=k) for x in d) for _ in range(BOOT))
        hit += meds[int(0.025 * BOOT)] <= 0 <= meds[int(0.975 * BOOT) - 1]
    out.append([k, REPS, f"{100 * hit / REPS:.1f}"])
    print(out[-1])
with (ROOT / "analysis/outputs/bootstrap_coverage.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["studies", "simulations", "coverage_pct"])
    w.writerows(out)
