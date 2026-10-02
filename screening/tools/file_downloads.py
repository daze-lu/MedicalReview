"""File PDFs you downloaded by hand into documents/, identifying each one from its own contents.

You should not have to rename anything. Download the PDFs with whatever names the publishers give
them, leave them in ~/Downloads (or any folder), and run this. For each PDF it reads the first pages,
pulls out the DOI (or arXiv id / PMID), matches that against the S3 record pool, renames the file to
the project's convention, extracts the plain text, and updates screening/S3/fulltext_index.csv.

Files it cannot identify are left untouched and only COUNTED, not named: a downloads folder holds
personal documents, and their filenames do not belong in a transcript or a log. Pass --list-unmatched
if you want to see them.

Usage: python3 screening/tools/file_downloads.py [folder] [--dry-run] [--copy] [--list-unmatched]
  folder            where the downloads are (default: ~/Downloads)
  --copy            copy instead of move, if you want to keep the originals
  --list-unmatched  print the names of files that were not identified (off by default)
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
INDEX = S3 / "fulltext_index.csv"
POOL = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "unique_records.jsonl"
DOCS, TEXT_DIR = ROOT / "documents", ROOT / "extraction" / "text"
INDEX_FIELDS = ["record_id", "status", "route_used", "file", "text_file", "bytes", "sha256", "title", "year"]

DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+\b")
ARXIV_RE = re.compile(r"arXiv[:\s]*(\d{4}\.\d{4,5})", re.I)
PMID_RE = re.compile(r"PMID[:\s]*(\d{7,8})", re.I)
HEAD_PAGES = 4                      # identifiers live on the first pages, and this keeps it quick

# Some publishers' own filenames carry the identifier even when the first pages do not.
FNAME_ARXIV_RE = re.compile(r"^(\d{4}\.\d{4,5})(v\d+)?$")
FNAME_SPRINGER_RE = re.compile(r"^(s\d{4,6}-\d{3}-\d{4,5}-[a-z0-9])$", re.I)
FNAME_ELSEVIER_PII_RE = re.compile(r"^1-s2\.0-(S[0-9X]{16,17})(-main)?$", re.I)


def sanitise(doi: str) -> str:
    return re.sub(r"[./\-]", "_", doi.strip())


def first_pages_text(pdf: Path) -> str:
    try:
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", "-l", str(HEAD_PAGES), str(pdf), "-"],
                             capture_output=True, timeout=120)
        return out.stdout.decode("utf-8", "replace")
    except (subprocess.TimeoutExpired, OSError) as e:
        print(f"    pdftotext failed on {pdf.name}: {e}")
        return ""


def pool_lookup(pool: dict[str, dict]) -> dict[str, str]:
    """identifier key -> record_id, for every S3 record."""
    keys: dict[str, str] = {}
    for rid, rec in pool.items():
        for d in rec.get("dois") or []:
            keys.setdefault("doi:" + sanitise(d).lower(), rid)
        for a in rec.get("arxivs") or []:
            keys.setdefault("arxiv:" + a.split("v")[0], rid)
        for p in rec.get("pmids") or []:
            keys.setdefault("pmid:" + str(p), rid)
    return keys


def identify_by_filename(stem: str, keys: dict[str, str]) -> tuple[str | None, str]:
    """Match on an identifier embedded in the filename, for PDFs whose pages carry none."""
    m = FNAME_ARXIV_RE.match(stem)
    if m and "arxiv:" + m.group(1) in keys:
        return keys["arxiv:" + m.group(1)], "filename arXiv " + m.group(1)
    m = FNAME_SPRINGER_RE.match(stem)
    if m:
        for prefix in ("10.1007/", "10.1186/", "10.1140/"):
            k = "doi:" + sanitise(prefix + m.group(1)).lower()
            if k in keys:
                return keys[k], "filename DOI " + prefix + m.group(1)
    return None, ""


def identify(text: str, keys: dict[str, str]) -> tuple[str | None, str]:
    """(record_id, the identifier that matched)."""
    for doi in DOI_RE.findall(text)[:40]:
        k = "doi:" + sanitise(doi.rstrip(".,);")).lower()
        if k in keys:
            return keys[k], doi
    for ax in ARXIV_RE.findall(text)[:10]:
        if "arxiv:" + ax in keys:
            return keys["arxiv:" + ax], "arXiv " + ax
    for pm in PMID_RE.findall(text)[:10]:
        if "pmid:" + pm in keys:
            return keys["pmid:" + pm], "PMID " + pm
    return None, ""


def target_name(rec: dict) -> str:
    for d in rec.get("dois") or []:
        if d:
            return f"DOI_{sanitise(d)}.pdf"
    for p in rec.get("pmids") or []:
        if p:
            return f"PMID_{p}.pdf"
    for a in rec.get("arxivs") or []:
        if a:
            return f"arXiv_{a.split('v')[0]}.pdf"
    return ""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default=str(Path.home() / "Downloads"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--copy", action="store_true")
    ap.add_argument("--list-unmatched", action="store_true",
                    help="print unidentified filenames; off by default because a downloads folder "
                         "holds personal documents")
    args = ap.parse_args()

    folder = Path(args.folder).expanduser()
    if not folder.is_dir():
        raise SystemExit(f"not a folder: {folder}")
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in POOL.open(encoding="utf-8") if l.strip()}
    keys = pool_lookup(pool)
    rows = list(csv.DictReader(INDEX.open(encoding="utf-8")))
    by_id = {r["record_id"]: r for r in rows}

    filed, already, unknown = 0, 0, []
    for pdf in sorted(folder.glob("*.pdf")):
        if pdf.read_bytes()[:5] != b"%PDF-":
            continue
        rid, matched = identify(first_pages_text(pdf), keys)
        if rid is None:
            rid, matched = identify_by_filename(pdf.stem, keys)
        if rid is None:
            unknown.append(pdf.name)
            continue
        name = target_name(pool[rid])
        dest = DOCS / name
        if dest.exists():
            print(f"  = {pdf.name} -> {rid} ({name}) already in documents/")
            already += 1
            continue
        print(f"  + {pdf.name}\n      -> {rid} via {matched}\n      -> documents/{name}")
        if args.dry_run:
            filed += 1
            continue
        (shutil.copy2 if args.copy else shutil.move)(str(pdf), str(dest))
        txt = TEXT_DIR / f"{dest.stem}.txt"
        txt.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftotext", "-enc", "UTF-8", str(dest), str(txt)],
                       capture_output=True, timeout=180, check=False)
        row = by_id.get(rid)
        if row is not None:
            row.update(status="manual", route_used="manual", file=str(dest.relative_to(ROOT)),
                       text_file=str(txt.relative_to(ROOT)) if txt.exists() else "",
                       bytes=dest.stat().st_size)
        filed += 1

    if filed and not args.dry_run:
        with INDEX.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=INDEX_FIELDS)
            w.writeheader()
            w.writerows(rows)
    print(f"\n{'would file' if args.dry_run else 'filed'} {filed}; already present {already}; "
          f"unidentified {len(unknown)}")
    if unknown and args.list_unmatched:
        for n in unknown:
            print(f"  ? {n}")
    elif unknown:
        print("未识别的文件原样留在原处，未列出文件名（下载目录含私人文件）。"
              "要看列表加 --list-unmatched。")


if __name__ == "__main__":
    main()
