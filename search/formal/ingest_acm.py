"""Ingest an ACM Digital Library result dump captured in the browser into search/raw/acm/ (plan §5.2; A-004).

The ACM DL cannot be queried from scripts (Cloudflare), so the search runs in the user's Chrome (Claude in Chrome):
/action/doSearch is fetched page by page in the page context and each result row is parsed there. The rows are
transcribed into a dump file, one line per result:
    <i> | <query_run a|t> | <doi> | <title> | <Month YYYY> | <venue> | <item type>
The browser also computes SHA-256 over the canonical form (fields 2-7 joined by U+241F, rows joined by "\\n").
This script refuses to ingest the dump unless its own hash matches, which proves the transcription is exact.

Usage:
  python3 search/formal/ingest_acm.py <dump_txt> <run_type> <run_stamp> <strategy_version> <browser_sha256> \\
      <hits_abstract> <hits_title> <query_date> [note]
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

from common import RAW_DIR, STRATEGY_DIR, append_log, load_query, norm_doi

MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                      "September", "October", "November", "December"], start=1)}
RUN_NAMES = {"a": "abstract", "t": "title"}
SEP = "␟"


def parse_dump(path: Path) -> list[tuple[str, ...]]:
    rows = []
    for n, line in enumerate(path.read_text(encoding="utf-8").rstrip("\n").split("\n")):
        parts = [p.strip() for p in line.split(" | ")]
        if len(parts) != 7 or parts[0] != str(n) or parts[1] not in RUN_NAMES:
            raise ValueError(f"malformed dump line {n}: {line[:100]!r}")
        rows.append(tuple(parts[1:]))
    return rows


def canonical_sha(rows: list[tuple[str, ...]]) -> str:
    return hashlib.sha256("\n".join(SEP.join(r) for r in rows).encode("utf-8")).hexdigest()


def to_record(i: int, row: tuple[str, ...]) -> dict:
    run, doi, title, date, venue, item_type = row
    month, _, year = date.partition(" ")
    if month not in MONTHS or not year.isdigit():
        raise ValueError(f"unexpected date {date!r} in row {i}")
    return {"acm_id": norm_doi(doi) or f"acm-noid-{i:03d}", "query_run": RUN_NAMES[run], "doi": norm_doi(doi),
            "title": title, "venue": venue, "year": int(year), "first_pub_date": f"{year}-{MONTHS[month]:02d}",
            "pub_types": [item_type], "abstract": ""}


def main() -> None:
    if len(sys.argv) < 9:
        raise SystemExit(__doc__)
    dump, run_type, stamp, version, browser_sha = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
    hits_abs, hits_title, query_date = int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
    note = sys.argv[9] if len(sys.argv) > 9 else ""
    if run_type not in ("dev", "formal"):
        raise SystemExit("run_type must be dev or formal")
    rows = parse_dump(dump)
    local_sha = canonical_sha(rows)
    if local_sha != browser_sha:
        raise SystemExit(f"transcription hash mismatch: local {local_sha} != browser {browser_sha}")
    n_by_run = {name: sum(r[0] == code for r in rows) for code, name in RUN_NAMES.items()}
    if n_by_run != {"abstract": hits_abs, "title": hits_title}:
        raise SystemExit(f"row counts {n_by_run} differ from reported hits ({hits_abs}, {hits_title})")

    sfile = STRATEGY_DIR / f"acm_v{version}.txt"
    query, sha = load_query(sfile)
    run_id = f"acm_{run_type}_{stamp}"
    records = [to_record(i, r) for i, r in enumerate(rows)]
    meta = {"platform": "ACM Digital Library, /action/doSearch fetched in the user's Chrome (Claude in Chrome)",
            "hits_by_query": {"QUERY_ABSTRACT": hits_abs, "QUERY_TITLE": hits_title},
            "unique_doi": len({r["doi"] for r in records if r["doi"]}),
            "records_without_doi": sum(not r["doi"] for r in records),
            "transcription_sha256": local_sha, "note": note}
    out_dir = RAW_DIR / "acm"
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = out_dir / f"{run_id}.json"
    raw.write_text(json.dumps({"run_id": run_id, "db": "acm", "strategy_file": sfile.name, "strategy_sha256": sha,
                               "query": query, "started": query_date, "hits_reported": hits_abs + hits_title,
                               "meta": meta, "records": records}, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.copyfile(dump, out_dir / f"{run_id}_listpage_dump.txt")
    append_log({"run_id": run_id, "run_type": run_type, "db": "acm", "platform": "ACM Digital Library (Claude in Chrome)",
                "strategy_file": f"search/strategies/{sfile.name}", "strategy_sha256": sha, "query_date": query_date,
                "date_filter": "publication date 2022-01..2026-12", "language_filter": "none",
                "hits_reported": hits_abs + hits_title, "records_saved": len(records),
                "raw_file": f"search/raw/acm/{raw.name}",
                "notes": f"Abstract-field run {hits_abs} + Title-field run {hits_title}; {meta['unique_doi']} unique DOI; "
                         f"transcription SHA-256 verified. {note}"[:300]})
    print(f"acm v{version} {run_type}: reported={hits_abs + hits_title} saved={len(records)} "
          f"unique_doi={meta['unique_doi']} -> {raw.name}")


if __name__ == "__main__":
    main()
