"""Download approved open-access full texts for S3 and convert them to plain text for the reviewers.

Only rows of an approved manifest (screening/S3/fulltext_manifest.csv, built by s3_manifest.py and approved by the
user before any download) are fetched. Routes are tried in order (url, then alt_routes). Every attempt is logged in
screening/fulltext/retrieval_log.csv with time, URL, HTTP status, bytes and SHA-256; files go to
screening/fulltext/pdf/<record_id>.<pdf|xml> (git-ignored, never shared) and text to screening/fulltext/text/.

Usage: python3 screening/tools/fetch_fulltext.py <approved_manifest.csv> [--limit N]
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FT = ROOT / "screening" / "fulltext"
PDF_DIR, TEXT_DIR, LOG = FT / "pdf", FT / "text", FT / "retrieval_log.csv"
USER_AGENT = "MedicalReview-SR/1.0 (systematic review; open-access full text)"
PAUSE_S = {"arxiv": 3.1, "pmc": 1.0, "acl": 1.5, "s2_oa": 2.0, "openalex_oa": 2.0}
MAX_BYTES = 60 * 1024 * 1024
LOG_FIELDS = ["time_utc", "record_id", "route", "url", "status", "bytes", "sha256", "file", "text_chars", "note"]


def fetch(url: str) -> tuple[str, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read(MAX_BYTES + 1)
            return str(r.status), data, r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return str(e.code), b"", ""
    except (urllib.error.URLError, TimeoutError) as e:
        return f"error {e}"[:80], b"", ""


def to_text(path: Path, kind: str) -> str:
    if kind == "pdf":
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), "-"], capture_output=True, timeout=180)
        return out.stdout.decode("utf-8", "replace")
    root = ET.fromstring(path.read_bytes())
    return "\n".join(re.sub(r"\s+", " ", "".join(e.itertext())).strip()
                     for e in root.iter() if e.tag in ("article-title", "abstract", "title", "p", "caption", "td", "th"))


def log_row(row: dict) -> None:
    new = not LOG.exists()
    with LOG.open("a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=LOG_FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def attempts(row: dict) -> list[tuple[str, str]]:
    out = [(row["route"], row["url"])] if row["route"] != "none" and row["url"] else []
    for part in filter(None, (p.strip() for p in row.get("alt_routes", "").split(" | "))):
        route, url = part.split(":", 1)
        out.append((route, url))
    return out


def main() -> None:
    manifest = Path(sys.argv[1])
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    done = {p.stem for p in TEXT_DIR.glob("*.txt")}
    rows = [r for r in csv.DictReader(manifest.open(encoding="utf-8")) if r["record_id"] not in done]
    for n, row in enumerate(rows[:limit] if limit else rows, start=1):
        for route, url in attempts(row):
            status, data, ctype = fetch(url)
            kind = "xml" if route == "pmc" else "pdf"
            ok = status == "200" and data and len(data) <= MAX_BYTES and (
                (kind == "pdf" and data[:5] == b"%PDF-") or (kind == "xml" and b"<article" in data[:5000]))
            entry = {"time_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                     "record_id": row["record_id"], "route": route, "url": url, "status": status,
                     "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest() if data else "",
                     "file": "", "text_chars": 0, "note": "" if ok else f"not usable ({ctype[:40]})"}
            if ok:
                path = PDF_DIR / f"{row['record_id']}.{kind}"
                path.write_bytes(data)
                text = to_text(path, kind)
                (TEXT_DIR / f"{row['record_id']}.txt").write_text(text, encoding="utf-8")
                entry.update(file=str(path.relative_to(ROOT)), text_chars=len(text))
            log_row(entry)
            time.sleep(PAUSE_S.get(route, 2.0))
            if ok:
                break
        print(n, row["record_id"], "ok" if (TEXT_DIR / f"{row['record_id']}.txt").exists() else "FAILED", flush=True)


if __name__ == "__main__":
    main()
