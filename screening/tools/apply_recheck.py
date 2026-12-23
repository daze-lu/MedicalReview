"""Fold a re-check pass back into a reviewer's batch decisions, keeping an audit trail.

A re-check re-judges a subset of records after the evidence available to the reviewer changed. Its
verdicts supersede the batch CSVs for those records, but the originals must stay visible: a review has
to be able to show what was decided, when, and on what basis. So the batch file is updated in place and
every superseded row is written to screening/S3/<reviewer>/superseded.csv with the reason.

Usage: python3 screening/tools/apply_recheck.py <RA|RB> <recheck csv> [--reason TEXT] [--dry-run]
"""
from __future__ import annotations

import argparse
import csv
import glob
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
FIELDS = ["record_id", "decision", "reason_code", "study_group", "pub_status",
          "background_candidate", "justification"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("reviewer", choices=["RA", "RB"])
    ap.add_argument("recheck")
    ap.add_argument("--reason", default="digest truncation fixed; record re-judged on complete evidence")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    new = {r["record_id"]: r for r in csv.DictReader(Path(args.recheck).open(encoding="utf-8"))}
    sup_path = S3 / args.reviewer / "superseded.csv"
    superseded, changed, untouched = [], 0, 0

    for bf in sorted(glob.glob(str(S3 / args.reviewer / "S3_batch_*.csv"))):
        rows = list(csv.DictReader(Path(bf).open(encoding="utf-8")))
        out, touched = [], False
        for r in rows:
            rid = r["record_id"]
            if rid not in new:
                out.append(r)
                continue
            n = new[rid]
            differs = any((r.get(f) or "").strip() != (n.get(f) or "").strip() for f in FIELDS)
            if differs:
                superseded.append({**{f: r.get(f, "") for f in FIELDS},
                                   "batch": os.path.basename(bf), "reviewer": args.reviewer,
                                   "superseded_by": "recheck_digest",
                                   "changed_from_prior": n.get("changed_from_prior", ""),
                                   "reason": args.reason})
                out.append({f: n.get(f, "") for f in FIELDS})
                changed += 1
                touched = True
            else:
                out.append(r)
                untouched += 1
        if touched and not args.dry_run:
            with Path(bf).open("w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=FIELDS)
                w.writeheader(); w.writerows(out)
            print(f"  updated {os.path.basename(bf)}")

    if superseded and not args.dry_run:
        exists = sup_path.exists()
        with sup_path.open("a", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS + ["batch", "reviewer", "superseded_by",
                                                        "changed_from_prior", "reason"])
            if not exists:
                w.writeheader()
            w.writerows(superseded)
    print(f"\n{args.reviewer}: {changed} row(s) superseded, {untouched} identical"
          f"{' (dry run)' if args.dry_run else ''}")
    for s in superseded:
        print(f"    {s['record_id']}: {s['decision']}/{s['reason_code']} -> "
              f"{new[s['record_id']]['decision']}/{new[s['record_id']]['reason_code']}"
              f"  [{s['changed_from_prior']}]")


if __name__ == "__main__":
    main()
