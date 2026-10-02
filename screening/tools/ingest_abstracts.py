"""Ingest abstracts captured in a browser (ACM DL, CNKI, IEEE Xplore) for S2 records that had none (S2b, E-023).

The page fetches each record's landing page, extracts the abstract and writes one line per record:
    record_id ␟ key ␟ status ␟ where ␟ page_title ␟ abstract
(key = the DOI, CNKI row ID or IEEE article number used for the lookup; whitespace inside fields is collapsed.)
The dump reaches disk byte-exactly through the clipboard (`LC_ALL=en_US.UTF-8 pbpaste`), and ingestion refuses it
unless its SHA-256 equals the hash the browser computed over the same text, so nothing is retyped.
An abstract is accepted only when the landing page's title matches the record's title (normalised containment or
similarity >= TITLE_MIN_RATIO); a mismatch is kept in the file but flagged and not used for S2b.

Usage: python3 screening/tools/ingest_abstracts.py <source> <dump_txt> <browser_sha256> <run_stamp> <url_prefix>
  run_stamp comes from the system clock (`date -u +%Y%m%dT%H%MZ`); url_prefix + key gives the landing page URL.
Writes screening/S2/abstract_retrieval/<source>_<run_stamp>.jsonl plus a copy of the dump, and prints a summary.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POOL = ROOT / "screening" / "S2" / "pool.jsonl"
OUT_DIR = ROOT / "screening" / "S2" / "abstract_retrieval"
SEP = "␟"
FIELDS = ["record_id", "key", "status", "where", "page_title", "abstract"]
SOURCES = {"acm", "cnki", "ieee", "openalex", "acl", "arxiv", "other"}
TITLE_MIN_RATIO = 0.85
MIN_ABSTRACT_CHARS = 80  # shorter strings are page furniture ("Abstract", "No abstract available."), not abstracts


def norm(text: str) -> str:
    """Case-folded word characters only (Unicode-aware, so Chinese titles survive)."""
    return re.sub(r"[\W_]+", "", (text or "").casefold())


def title_match(record_title: str, page_title: str) -> tuple[bool, float]:
    a, b = norm(record_title), norm(page_title)
    if not a or not b:
        return False, 0.0
    ratio = round(SequenceMatcher(None, a, b).ratio(), 3)
    return (a in b or b in a or ratio >= TITLE_MIN_RATIO), ratio


def parse_dump(text: str) -> list[dict]:
    rows = []
    for n, line in enumerate(text.split("\n"), start=1):
        parts = line.split(SEP)
        if len(parts) != len(FIELDS):
            raise SystemExit(f"dump line {n}: {len(parts)} fields, expected {len(FIELDS)}: {line[:120]!r}")
        rows.append(dict(zip(FIELDS, (p.strip() for p in parts))))
    return rows


def main() -> None:
    if len(sys.argv) != 6:
        raise SystemExit(__doc__)
    source, dump, browser_sha, stamp, url_prefix = sys.argv[1], Path(sys.argv[2]), *sys.argv[3:6]
    if source not in SOURCES:
        raise SystemExit(f"unknown source {source!r}; expected one of {sorted(SOURCES)}")
    text = dump.read_text(encoding="utf-8")
    local_sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if local_sha != browser_sha:
        raise SystemExit(f"dump hash mismatch: local {local_sha} != browser {browser_sha}")
    pool = {r["record_id"]: r for r in map(json.loads, POOL.open(encoding="utf-8"))}
    rows = parse_dump(text)
    unknown = [r["record_id"] for r in rows if r["record_id"] not in pool]
    if unknown:
        raise SystemExit(f"record IDs not in the S2 pool: {unknown[:10]}")
    dupes = [rid for rid, n in Counter(r["record_id"] for r in rows).items() if n > 1]
    if dupes:
        raise SystemExit(f"duplicate record IDs in dump: {dupes[:10]}")
    out_rows = []
    for r in rows:
        ok, ratio = title_match(pool[r["record_id"]].get("title", ""), r["page_title"])
        usable = ok and len(r["abstract"]) >= MIN_ABSTRACT_CHARS
        out_rows.append({**r, "source": source, "url": url_prefix + r["key"] if r["key"] else "",
                         "title_match": ok, "title_ratio": ratio, "abstract_chars": len(r["abstract"]),
                         "usable": usable, "run": f"{source}_{stamp}", "dump_sha256": local_sha})
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{source}_{stamp}.jsonl"
    if out.exists():
        raise SystemExit(f"{out} exists; use a new run stamp")
    with out.open("w", encoding="utf-8") as fh:
        for r in out_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    shutil.copyfile(dump, OUT_DIR / f"{source}_{stamp}_dump.txt")
    summary = {"source": source, "rows": len(out_rows), "usable": sum(r["usable"] for r in out_rows),
               "title_mismatch": [r["record_id"] for r in out_rows if r["abstract"] and not r["title_match"]],
               "no_abstract": sum(len(r["abstract"]) < MIN_ABSTRACT_CHARS for r in out_rows),
               "status": dict(Counter(r["status"] for r in out_rows)), "sha256": local_sha,
               "file": str(out.relative_to(ROOT))}
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
