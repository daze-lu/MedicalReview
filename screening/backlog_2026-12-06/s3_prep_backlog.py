"""Backlog S3: build the full-text screening pool and digests for records that have a full text,
and split them into batches for the two independent reviewers.

Same digest as the main pool (screening/tools/s3_prep.py: title page + abstract, section headings,
and sentences on benchmark / architecture / baseline / ablation / sample size / cost), so the two pools
are screened from the same kind of evidence. Only records with a usable text are batched; the rest stay
in pool.jsonl with text_file "" and are screened when their text arrives (or recorded as not retrieved).

Batches are a seeded shuffle (seed 20261211) cut into near-equal parts, so a batch does not cluster
one publisher or one retrieval route.

Output  S3/pool.jsonl                 one row per backlog S3 record (307)
        S3/digests/<id>.txt           digest a reviewer reads first
        S3/batches/batch_NN.jsonl     pool rows per batch (records with a digest only)

Usage: python3 screening/backlog_2026-12-06/s3_prep_backlog.py [--batches 4]
       python3 screening/backlog_2026-12-06/s3_prep_backlog.py --append [--batches 1]

--append keeps every existing batch file untouched and puts only the records with a digest that are not
yet in any batch (texts retrieved after the earlier rounds) into new batches numbered after the last one.
The shuffle seed is SEED + the first new batch number, so each later round is reproducible on its own.
"""
from __future__ import annotations

import csv
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "screening" / "tools"))
from s3_prep import digest, HELD  # noqa: E402

BASE = ROOT / "screening" / "backlog_2026-12-06"
S3 = BASE / "S3"
SEED = 20261211


def main() -> None:
    nb = int(sys.argv[sys.argv.index("--batches") + 1]) if "--batches" in sys.argv else 4
    index = {r["record_id"]: r for r in csv.DictReader((S3 / "fulltext_index.csv").open(encoding="utf-8"))}
    src = {}
    for line in (BASE / "pool.jsonl").open(encoding="utf-8"):
        if line.strip():
            rec = json.loads(line)
            src[rec["record_id"]] = rec
    ddir = S3 / "digests"
    ddir.mkdir(parents=True, exist_ok=True)
    rows, ready = [], []
    for rid, idx in sorted(index.items()):
        rec = src.get(rid, {})
        held = idx["status"] in HELD
        tpath = ROOT / idx["text_file"] if (held and idx["text_file"]) else None
        text = tpath.read_text(encoding="utf-8", errors="replace") if (tpath and tpath.exists()) else ""
        row = {
            "record_id": rid,
            "title": rec.get("title") or idx.get("title") or "",
            "year": rec.get("year") or idx.get("year") or "",
            "venue": rec.get("venue") or (rec.get("venues") or [""])[0],
            "dois": rec.get("dois") or [],
            "pmids": rec.get("pmids") or [],
            "arxivs": rec.get("arxivs") or [],
            "abstract_len": len(rec.get("abstract") or ""),
            "retrieval_status": idx["status"],
            "full_text_file": idx["file"] if held else "",
            "text_file": idx["text_file"] if text else "",
            "text_chars": len(text),
            "digest_file": "",
        }
        if text and len(text) > 500:
            d = ddir / f"{rid}.txt"
            d.write_text(digest(text), encoding="utf-8")
            row["digest_file"] = str(d.relative_to(ROOT))
            ready.append(row)
        rows.append(row)
    with (S3 / "pool.jsonl").open("w", encoding="utf-8") as out:
        for r in rows:
            out.write(json.dumps(r, ensure_ascii=False) + "\n")

    bdir = S3 / "batches"
    bdir.mkdir(exist_ok=True)
    first = 1
    if "--append" in sys.argv:
        batched, last = set(), 0
        for old in sorted(bdir.glob("batch_*.jsonl")):
            last = max(last, int(old.stem.split("_")[1]))
            batched |= {json.loads(l)["record_id"] for l in old.open(encoding="utf-8") if l.strip()}
        ready = [r for r in ready if r["record_id"] not in batched]
        first = last + 1
        seed = SEED + first
        print(f"append: {len(batched)} already batched in batch_01..{last:02d}; {len(ready)} new")
    else:
        seed = SEED
        for old in bdir.glob("batch_*.jsonl"):
            old.unlink()
    order = sorted(ready, key=lambda r: r["record_id"])
    random.Random(seed).shuffle(order)
    size = -(-len(order) // nb) if order else 0
    for i in range(nb if order else 0):
        part = order[i * size:(i + 1) * size]
        if not part:
            continue
        with (bdir / f"batch_{first + i:02d}.jsonl").open("w", encoding="utf-8") as f:
            for r in sorted(part, key=lambda r: r["record_id"]):
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"batch_{first + i:02d}: {len(part)}")
    short = [r["record_id"] for r in rows if r["retrieval_status"] in HELD and not r["digest_file"]]
    print(f"pool {len(rows)}; with digest {len(ready)}; held but text <500 chars: {short}")


if __name__ == "__main__":
    main()
