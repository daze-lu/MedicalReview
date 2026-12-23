"""Backlog S3: merge the two reviewers' decisions with the main-pool merge logic, unchanged.

Runs screening/tools/s3_merge.py against screening/backlog_2026-12-06/S3/ instead of screening/S3/.
The calibration intra-reviewer check does not apply (no calibration round for the backlog) and no
backlog record is illustrated in the instructions, so kappa is the same with or without that set.

Output  S3/S3_merged.csv, S3/disagreements.csv, S3/code_conflicts.csv, S3/S3_agreement.json
Usage: python3 screening/backlog_2026-12-06/s3_merge_backlog.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "screening" / "tools"))
import s3_merge as m  # noqa: E402

m.S3 = ROOT / "screening" / "backlog_2026-12-06" / "S3"
m.CALIBRATION_SET = m.S3 / "calibration" / "none.jsonl"   # does not exist: skips the intra check

if __name__ == "__main__":
    m.main()
