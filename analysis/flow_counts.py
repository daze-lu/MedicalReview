"""Derive the PRISMA 2020 flow-diagram counts from the pipeline's own files, never by hand.

Every number in the flow diagram has to be reproducible from the records, and the boxes have to
reconcile: what goes into a stage must equal what comes out plus what was dropped. This reads the
dedup summary, the screening decisions and the retrieval index, prints each box, and fails loudly
if any stage does not balance.

PRISMA 2020 distinguishes two things that are easy to conflate:
  "reports not retrieved"       - full text could not be obtained, so eligibility was never assessed
  "reports excluded with reasons" - full text was read and the report failed a criterion
A record with no full text therefore belongs in the first box and gets no exclusion code.

Usage: python3 analysis/flow_counts.py [--json]
"""
from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEDUP = ROOT / "search" / "dedup" / "dev_v3_no_openalex"
SCREEN = ROOT / "screening"
S3 = SCREEN / "S3"


def read_csv(p: Path) -> list[dict]:
    return list(csv.DictReader(p.open(encoding="utf-8"))) if p.exists() else []


def main() -> None:
    box: dict[str, object] = {}
    problems: list[str] = []

    summary = json.loads((DEDUP / "dedup_summary.json").read_text(encoding="utf-8"))
    box["records_identified_per_source"] = dict(summary["records_per_source"])
    box["records_identified_total"] = summary["records_total"]
    box["duplicates_removed"] = summary["duplicates_removed"]
    box["records_screened"] = summary["unique_records"]

    s1 = read_csv(SCREEN / "S1" / "S1_merged.csv")
    if s1:
        adv = sum(1 for r in s1 if r["advance"] == "True")
        box["s1_title_screened"] = len(s1)
        box["s1_excluded"] = len(s1) - adv
        box["s1_advanced"] = adv
        if len(s1) != box["records_screened"]:
            problems.append(f"S1 screened {len(s1)} != unique records {box['records_screened']}")

    s2 = read_csv(SCREEN / "S2" / "S2_final.csv")
    if s2:
        adv2 = sum(1 for r in s2 if r["advance"] == "True")
        box["s2_abstract_screened"] = len(s2)
        box["s2_excluded"] = len(s2) - adv2
        box["s2_advanced"] = adv2
        if s1 and len(s2) != box["s1_advanced"]:
            problems.append(f"S2 screened {len(s2)} != S1 advanced {box['s1_advanced']}")

    idx = read_csv(S3 / "fulltext_index.csv")
    held = {"downloaded", "already_present", "manual"}
    if idx:
        box["reports_sought"] = len(idx)
        box["reports_not_retrieved"] = sum(1 for r in idx if r["status"] not in held)
        box["reports_assessed"] = sum(1 for r in idx if r["status"] in held)
        if s2 and len(idx) != box["s2_advanced"]:
            problems.append(f"reports sought {len(idx)} != S2 advanced {box['s2_advanced']}")

    # S3_final.csv is the settled set (agreed + A-R5 code fixes + adjudication). S3_merged.csv is the
    # pre-adjudication merge and leaves disagreements with a blank code, so it must not feed the diagram.
    final, merged = S3 / "S3_final.csv", S3 / "S3_merged.csv"
    source = final if final.exists() else merged
    if source.exists():
        box["s3_source"] = source.name
        rows = read_csv(source)
        inc = [r for r in rows if r.get("include") == "True"]
        box["s3_assessed_decided"] = len(rows)
        box["s3_included_reports"] = len(inc)
        box["s3_excluded_reports"] = len(rows) - len(inc)
        codes = collections.Counter(r.get("reason_code", "") for r in rows if r.get("include") != "True")
        if "" in codes:
            problems.append(f"{codes['']} excluded report(s) carry no reason code")
        box["s3_exclusion_reasons"] = dict(sorted(codes.items()))
        # study count comes from the deterministic grouping, not from reviewers' free-text slugs
        sg = S3 / "study_groups.csv"
        if sg.exists():
            box["studies_included"] = len({r["study_id"] for r in read_csv(sg)})
        else:
            box["studies_included"] = "pending study_groups.py"
        if box.get("reports_assessed") and len(rows) != box["reports_assessed"]:
            problems.append(f"S3 decided {len(rows)} != reports assessed {box['reports_assessed']}")
    else:
        box["s3_status"] = "screening not yet merged"

    if "--json" in sys.argv:
        print(json.dumps({"boxes": box, "reconciliation_problems": problems},
                         ensure_ascii=False, indent=1))
        return

    print("PRISMA 2020 流程图计数\n" + "=" * 62)
    for k, v in box.items():
        if isinstance(v, dict):
            print(f"{k}:")
            for kk, vv in v.items():
                print(f"    {kk:<22} {vv}")
        else:
            print(f"{k:<34} {v}")
    print("=" * 62)
    if problems:
        print("各阶段计数不平衡：")
        for p in problems:
            print("  ! " + p)
        raise SystemExit(1)
    print("各阶段计数自洽 ✓")


if __name__ == "__main__":
    main()
