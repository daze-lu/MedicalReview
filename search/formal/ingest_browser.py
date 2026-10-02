"""Ingest a result dump captured in a browser (IEEE Xplore, ACM DL, CNKI) into search/raw/<db>/ (A-004, A-006).

Browser-only sources are searched in the page context and each result row is written into a dump file:
    <i> | <field 1> | <field 2> | ...        (fields per FIELDS[db])
The browser computes SHA-256 over the canonical form (fields joined by U+241F, rows joined by "\\n", row index
excluded). Ingestion refuses the dump unless the local hash matches, so the transcription is provably exact.
Records with a DOI are then enriched from open APIs (search/formal/enrich.py); enriched fields carry provenance.

The strategy file must exist before the search is run, and the browser must hash every executed query line; ingestion
refuses the run unless each line's browser hash equals the SHA-256 of that line in the strategy file (PRESS round 2).

Usage:
  python3 search/formal/ingest_browser.py <db> <dump_txt> <run_type> <run_stamp> <strategy_version> \\
      <browser_sha256> '<hits per line as JSON>' <query_date> '<verification/notes as JSON>' \\
      '<browser query hash per line as JSON, e.g. {"main": "...", "suppl": "..."}>'
  run_stamp and query_date must come from the system clock (`date +%Y%m%dT%H%M`), never from estimation.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

from common import RAW_DIR, STRATEGY_DIR, append_log, load_queries, norm_doi
from enrich import dois_to_records

FIELDS = {
    "ieee": ["ieee_id", "doi", "year", "type", "lines", "title"],
    "acm": ["doi", "title", "date", "type", "lines"],
    "cnki": ["cnki_id", "title", "authors", "venue", "date", "db_type", "lines"],
}
PLATFORM = {"ieee": "IEEE Xplore /rest/search (built-in browser)",
            "acm": "ACM Digital Library /action/doSearch (Claude in Chrome)",
            "cnki": "CNKI Overseas professional search (built-in browser)"}
SEP = "␟"


def parse_dump(path: Path, n_fields: int) -> list[list[str]]:
    rows = []
    for n, line in enumerate(path.read_text(encoding="utf-8").rstrip("\n").split("\n")):
        parts = [p.strip() for p in line.split(" | ")] if line.count(" | ") >= n_fields else \
            [p.strip() for p in line.split("|")]
        if len(parts) != n_fields + 1 or parts[0] != str(n):
            raise ValueError(f"malformed dump line {n}: {line[:100]!r}")
        rows.append(parts[1:])
    return rows


def canonical_sha(rows: list[list[str]]) -> str:
    return hashlib.sha256("\n".join(SEP.join(r) for r in rows).encode("utf-8")).hexdigest()


def to_record(db: str, row: list[str]) -> dict:
    rec = dict(zip(FIELDS[db], row))
    rec["doi"] = norm_doi(rec.get("doi"))
    rec["lines"] = rec["lines"].split("+")
    if rec.get("type"):
        rec["pub_types"] = [rec.pop("type")]
    if rec.get("date") and not rec.get("year"):
        rec["year"] = rec["date"][:4] if rec["date"][:4].isdigit() else rec["date"][-4:]
    rec["title_source"] = db if rec.get("title") else ""
    return rec


def enrich(records: list[dict]) -> dict:
    meta = dois_to_records([r["doi"] for r in records if r["doi"]])
    for r in records:
        m = meta.get(r["doi"]) if r["doi"] else None
        if not m:
            continue
        if not r.get("title") and m.get("title"):
            r["title"], r["title_source"] = m["title"], m["meta_source"]
        for key in ("abstract", "venue", "first_pub_date"):
            if m.get(key) and not r.get(key):
                r[key] = m[key]
        r["meta_source"] = m["meta_source"]
    return {"with_doi": sum(bool(r["doi"]) for r in records), "enriched": sum("meta_source" in r for r in records),
            "with_title": sum(bool(r.get("title")) for r in records),
            "with_abstract": sum(bool(r.get("abstract")) for r in records)}


def main() -> None:
    if len(sys.argv) != 11:
        raise SystemExit(__doc__)
    db, dump, run_type, stamp, version, browser_sha = sys.argv[1], Path(sys.argv[2]), *sys.argv[3:7]
    hits, query_date, verification = json.loads(sys.argv[7]), sys.argv[8], json.loads(sys.argv[9])
    line_hashes = json.loads(sys.argv[10])
    if run_type not in ("dev", "formal") or db not in FIELDS:
        raise SystemExit("bad db or run_type")
    queries, _ = load_queries(STRATEGY_DIR / f"{db}_v{version}.txt")
    for line, query in queries.items():
        local = hashlib.sha256(query.encode("utf-8")).hexdigest()
        if line_hashes.get(line) != local:
            raise SystemExit(f"executed {line} line hash {line_hashes.get(line)} != strategy file {local}")
    verification["browser_query_sha256"] = line_hashes
    rows = parse_dump(dump, len(FIELDS[db]))
    local_sha = canonical_sha(rows)
    if local_sha != browser_sha:
        raise SystemExit(f"transcription hash mismatch: local {local_sha} != browser {browser_sha}")
    records = [to_record(db, r) for r in rows]
    for line, n in hits.items():
        found = sum(line in r["lines"] for r in records)
        if found != n:
            raise SystemExit(f"line {line}: {found} rows but {n} hits reported")
    enrichment = enrich(records)
    sfile = STRATEGY_DIR / f"{db}_v{version}.txt"
    queries, sha = load_queries(sfile)
    run_id = f"{db}_{run_type}_{stamp}"
    out_dir = RAW_DIR / db
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = out_dir / f"{run_id}.json"
    meta = {"platform": PLATFORM[db], "lines": {k: {"hits_reported": v} for k, v in hits.items()},
            "transcription_sha256": local_sha, "verification": verification, "enrichment": enrichment}
    raw.write_text(json.dumps({"run_id": run_id, "db": db, "strategy_file": sfile.name, "strategy_sha256": sha,
                               "query": queries, "started": query_date, "hits_reported": len(records), "meta": meta,
                               "records": records}, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.copyfile(dump, out_dir / f"{run_id}_dump.txt")
    line_note = "; ".join(f"{k}: {v}" for k, v in hits.items())
    append_log({"run_id": run_id, "run_type": run_type, "db": db, "platform": PLATFORM[db],
                "strategy_file": f"search/strategies/{sfile.name}", "strategy_sha256": sha, "query_date": query_date,
                "date_filter": verification.get("date_filter", ">=2022"), "language_filter": "none",
                "hits_reported": len(records), "records_saved": len(records), "raw_file": f"search/raw/{db}/{raw.name}",
                "notes": f"union of lines ({line_note}); transcription SHA-256 verified; "
                         f"{json.dumps(enrichment)}"[:300]})
    print(f"{db} v{version} {run_type}: {line_note}; union={len(records)}; enrichment={enrichment} -> {raw.name}")


if __name__ == "__main__":
    main()
