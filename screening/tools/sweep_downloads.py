"""Move PDFs that a signed-in browser saved into ~/Downloads over to documents/, then extract text.

The browser can only save to its own download directory, so retrieval lands there under the filename
the project needs. This moves each one into documents/, runs pdftotext, and reports what it did.
Only names matching the project's convention are touched; existing files are never overwritten.

Usage: python3 screening/tools/sweep_downloads.py [--dry-run]
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOWNLOADS = Path.home() / "Downloads"
DOCS, TEXT_DIR = ROOT / "documents", ROOT / "extraction" / "text"
NAME_RE = re.compile(r"^(arXiv_[0-9.]+|PMID_\d+|DOI_[A-Za-z0-9_]+|ACL_[A-Za-z0-9._-]+)\.pdf$")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    moved = skipped = bad = 0
    for src in sorted(DOWNLOADS.glob("*.pdf")):
        if not NAME_RE.match(src.name):
            continue
        dest = DOCS / src.name
        if src.read_bytes()[:5] != b"%PDF-":
            print(f"  ! {src.name} is not a PDF, left in place")
            bad += 1
            continue
        if dest.exists():
            print(f"  = {src.name} already in documents/, left in place")
            skipped += 1
            continue
        if args.dry_run:
            print(f"  would move {src.name} ({src.stat().st_size:,} B)")
            moved += 1
            continue
        shutil.move(str(src), str(dest))
        txt = TEXT_DIR / f"{dest.stem}.txt"
        txt.parent.mkdir(parents=True, exist_ok=True)
        chars = 0
        try:
            subprocess.run(["pdftotext", "-enc", "UTF-8", str(dest), str(txt)],
                           capture_output=True, timeout=180, check=False)
            chars = len(txt.read_text(encoding="utf-8")) if txt.exists() else 0
        except (subprocess.TimeoutExpired, OSError) as e:
            print(f"    pdftotext failed on {dest.name}: {e}")
        print(f"  + {dest.name}  {dest.stat().st_size:,} B  {chars:,} chars")
        moved += 1
    print(f"\nmoved {moved}, already present {skipped}, not a PDF {bad}")


if __name__ == "__main__":
    main()
