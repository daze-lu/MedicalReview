#!/usr/bin/env python3
"""D-043: publication status of ST080 (MDTeamGPT) set to peer-reviewed.

ST080 has two reports (screening/S3/study_groups.csv): R02924 (arXiv 2503.13856) and R04866 (Findings of
ACL 2026, DOI 10.18653/v1/2026.findings-acl.1427). Under eligibility criterion (7) (A-012 / D-040) the
peer-reviewed version is the report of record, and the reconciled rows already take their accuracy
values from the ACL 2026 version (acc_location "Table 1/2 of the ACL 2026 Findings ..."), but every row
still carried pub_status = preprint, so the analysis gated the study out as preprint-only.

Sets pub_status = peer_reviewed, venue_type = conference and year = 2026 on every ST080 row and appends a
note to recon_note on the first run. Idempotent. Writes with csv.DictWriter (default CRLF), as the
D-042 script does.
"""
from __future__ import annotations

import csv
from pathlib import Path

REC = Path(__file__).resolve().parent / "reconciled"
NOTE = ("[D-043 publication status] pub_status preprint -> peer_reviewed, venue_type -> conference, "
        "year -> 2026: report of record R04866 (Findings of ACL 2026, 10.18653/v1/2026.findings-acl.1427), "
        "from which the accuracy values were already taken.")


def main() -> None:
    path = REC / "ST080.csv"
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        fields, rows = reader.fieldnames, list(reader)
    changed = 0
    for r in rows:
        new = {"pub_status": "peer_reviewed", "venue_type": "conference", "year": "2026"}
        if any(r[k] != v for k, v in new.items()):
            r.update(new)
            if "[D-043" not in r.get("recon_note", ""):
                r["recon_note"] = (r.get("recon_note", "") + " " + NOTE).strip()
            changed += 1
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"ST080: {changed} rows changed")


if __name__ == "__main__":
    main()
