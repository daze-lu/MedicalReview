"""Claim full texts that were placed in documents/ by hand, matching them to S3 records by identifier.

After a manual download, drop the file into documents/ using any of the names already used there:
    arXiv_<id>.pdf   PMID_<pmid>.pdf   DOI_<doi with . / - as _>.pdf   ACL_<anthology id>.pdf
    documents/fulltext_pmc/PMC<digits>.xml
Then run this. It parses the identifier out of each filename, matches it against the identifiers the
dedup pool holds for each S3 record, extracts the plain text if it is missing, and updates
screening/S3/fulltext_index.csv with status 'manual'. Nothing is downloaded and nothing is overwritten.

Usage: python3 screening/tools/claim_manual.py [--dry-run]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
INDEX = S3 / "fulltext_index.csv"
DOCS, PMC_DIR, TEXT_DIR = ROOT / "documents", ROOT / "documents" / "fulltext_pmc", ROOT / "extraction" / "text"
POOL = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "unique_records.jsonl"
INDEX_FIELDS = ["record_id", "status", "route_used", "file", "text_file", "bytes", "sha256", "title", "year"]
CLAIMABLE = {"failed", "no_open_route"}


def sanitise_doi(doi: str) -> str:
    return re.sub(r"[./\-]", "_", doi.strip())


def file_keys(path: Path) -> set[str]:
    """Identifier keys a filename asserts, in the same normalised form as pool_keys()."""
    stem = path.stem
    if path.parent.name == "fulltext_pmc":
        return {"pmc:" + stem.upper()} if stem.upper().startswith("PMC") else set()
    if stem.startswith("arXiv_"):
        return {"arxiv:" + stem[6:].split("v")[0]}
    if stem.startswith("PMID_"):
        return {"pmid:" + stem[5:]}
    if stem.startswith("ACL_"):
        return {"acl:" + stem[4:]}
    if stem.startswith("DOI_"):
        # the sanitised form is lossy (both . and - became _), so match on the sanitised form itself
        return {"doi_sanitised:" + stem[4:].lower()}
    return set()


def pool_keys(rec: dict) -> set[str]:
    keys = set()
    for a in rec.get("arxivs") or []:
        keys.add("arxiv:" + a.split("v")[0])
    for p in rec.get("pmids") or []:
        keys.add("pmid:" + str(p))
    for p in rec.get("pmcids") or []:
        keys.add("pmc:" + str(p).upper())
    for d in rec.get("dois") or []:
        keys.add("doi_sanitised:" + sanitise_doi(d).lower())
        if d.startswith("10.18653/v1/"):
            keys.add("acl:" + d.split("/v1/")[1])
    return keys


def text_for(path: Path) -> Path:
    return PMC_DIR / f"{path.stem}.txt" if path.parent.name == "fulltext_pmc" else TEXT_DIR / f"{path.stem}.txt"


def extract(path: Path, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".pdf":
        try:
            out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), str(dest)],
                                 capture_output=True, timeout=180)
            if out.returncode != 0:
                print(f"    pdftotext failed on {path.name}: {out.stderr.decode()[:80]}")
                return 0
        except (subprocess.TimeoutExpired, OSError) as e:
            print(f"    pdftotext failed on {path.name}: {e}")
            return 0
    else:
        import xml.etree.ElementTree as ET
        keep = {"article-title", "abstract", "title", "p", "caption", "td", "th"}
        try:
            root = ET.fromstring(path.read_bytes())
        except ET.ParseError as e:
            print(f"    XML parse failed on {path.name}: {e}")
            return 0
        dest.write_text("\n".join(re.sub(r"\s+", " ", "".join(e.itertext())).strip()
                                 for e in root.iter() if e.tag in keep), encoding="utf-8")
    return len(dest.read_text(encoding="utf-8")) if dest.exists() else 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    rows = list(csv.DictReader(INDEX.open(encoding="utf-8")))
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in POOL.open(encoding="utf-8") if l.strip()}
    by_key: dict[str, Path] = {}
    for path in list(DOCS.glob("*.pdf")) + list(PMC_DIR.glob("*.xml")):
        for k in file_keys(path):
            by_key.setdefault(k, path)

    claimed = 0
    for row in rows:
        if row["status"] not in CLAIMABLE:
            continue
        hit = next((by_key[k] for k in pool_keys(pool.get(row["record_id"], {})) if k in by_key), None)
        if hit is None:
            continue
        dest = text_for(hit)
        chars = dest.stat().st_size if dest.exists() else (0 if args.dry_run else extract(hit, dest))
        print(f"  {row['record_id']} <- {hit.relative_to(ROOT)} ({chars} chars text)")
        if not args.dry_run:
            row.update(status="manual", route_used="manual", file=str(hit.relative_to(ROOT)),
                       text_file=str(dest.relative_to(ROOT)) if dest.exists() else "",
                       bytes=hit.stat().st_size)
        claimed += 1

    if not args.dry_run and claimed:
        with INDEX.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=INDEX_FIELDS)
            w.writeheader()
            w.writerows(rows)
    print(f"\n{'would claim' if args.dry_run else 'claimed'} {claimed} record(s)")


if __name__ == "__main__":
    main()
