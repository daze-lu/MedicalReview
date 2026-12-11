"""Download S3 full texts into documents/ using the naming convention already used there.

Input : screening/S3/fulltext_manifest.csv (771 rows, built by s3_manifest.py, authorised by the ARB)
Output: documents/<stem>.pdf                     PDF routes (arxiv, acl, s2_oa)
        documents/fulltext_pmc/<PMCID>.xml|.txt  PMC route (raw XML kept beside the text)
        extraction/text/<stem>.txt               plain text of every PDF, for reviewers and extraction
        screening/S3/retrieval_log.csv           one row per attempt: time, url, status, bytes, sha256
        screening/S3/fulltext_index.csv          record_id -> file, so S3 decisions can be keyed on record_id

Naming follows what documents/ already contains: arXiv_<id>.pdf, ACL_<anthology id>.pdf,
DOI_<doi with . / - replaced by _>.pdf, PMC<digits>.xml/.txt. Files already present are never re-downloaded
and never overwritten; they are logged as already_present so the index stays complete.

Usage: python3 screening/tools/fetch_documents.py [--limit N] [--route arxiv|pmc|acl|s2_oa] [--dry-run]
         [--manifest M --log L --index I]   (other record sets, e.g. the backlog S3, keep their own log/index)
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "screening" / "S3" / "fulltext_manifest.csv"
DOCS, PMC_DIR, TEXT_DIR = ROOT / "documents", ROOT / "documents" / "fulltext_pmc", ROOT / "extraction" / "text"
LOG, INDEX = ROOT / "screening" / "S3" / "retrieval_log.csv", ROOT / "screening" / "S3" / "fulltext_index.csv"

USER_AGENT = "MedicalReview-SR/1.0 (systematic review; open-access full text)"
PAUSE_S = {"arxiv": 3.1, "pmc": 1.0, "acl": 1.5, "s2_oa": 2.0, "openalex_oa": 2.0,
           "zenodo": 2.0, "figshare": 2.0, "osf": 2.0}
DOI_NAMED_ROUTES = ("s2_oa", "openalex_oa", "zenodo", "figshare", "osf")  # stored as DOI_<doi>.pdf
DEFAULT_PAUSE_S = 2.0
TIMEOUT_S = 120
# arXiv answers 406 and publishers 429/503 when they are rate-limiting rather than refusing:
# the same URL succeeds minutes later, so these are retried with a growing pause.
TRANSIENT_STATUS = {"406", "429", "503", "500", "502", "504"}
RETRIES = 3
BACKOFF_S = 20.0
MAX_BYTES = 60 * 1024 * 1024
LOG_FIELDS = ["time_utc", "record_id", "route", "url", "status", "bytes", "sha256", "file", "text_chars", "note"]
INDEX_FIELDS = ["record_id", "status", "route_used", "file", "text_file", "bytes", "sha256", "title", "year"]


def sanitise_doi(doi: str) -> str:
    """10.1038/s41467-026-74501-2 -> 10_1038_s41467_026_74501_2 (the form already used in documents/)."""
    return re.sub(r"[./\-]", "_", doi.strip())


def target(route: str, url: str, dois: str, record_id: str) -> tuple[str, str] | None:
    """(stem, kind) for this route, or None when no identifier can be derived from the URL."""
    if route == "arxiv":
        m = re.search(r"arxiv\.org/(?:pdf|abs)/(\d{4}\.\d{4,5})", url)
        return (f"arXiv_{m.group(1)}", "pdf") if m else None
    if route == "pmc":
        m = re.search(r"(PMC\d+)", url)
        return (m.group(1), "xml") if m else None
    if route == "acl":
        m = re.search(r"aclanthology\.org/(.+?)\.pdf", url)
        return (f"ACL_{m.group(1)}", "pdf") if m else None
    if route in DOI_NAMED_ROUTES:
        doi = next((d for d in dois.split(";") if d.strip()), "")
        return (f"DOI_{sanitise_doi(doi)}" if doi else f"REC_{record_id}", "pdf")
    return None


def paths_for(stem: str, kind: str) -> tuple[Path, Path]:
    """(binary path, text path) for a given stem, preferring a copy already on disk under an alias."""
    if kind == "xml":
        return PMC_DIR / f"{stem}.xml", PMC_DIR / f"{stem}.txt"
    for alias in aliases(stem):
        if (DOCS / f"{alias}.pdf").exists():
            return DOCS / f"{alias}.pdf", TEXT_DIR / f"{alias}.txt"
    return DOCS / f"{stem}.pdf", TEXT_DIR / f"{stem}.txt"


def aliases(stem: str) -> list[str]:
    """Other names the same paper may already be stored under (the pilot line used a DOI name
    for at least one arXiv paper, so arXiv_2506.14774 and DOI_10_48550_arXiv_2506_14774 are one file)."""
    out = [stem]
    if stem.startswith("arXiv_"):
        out.append("DOI_10_48550_arXiv_" + stem[6:].replace(".", "_"))
    return out


def attempts(row: dict) -> list[tuple[str, str]]:
    """Routes to try, in order: the primary route then every alt_route."""
    out = [(row["route"], row["url"])] if row["route"] != "none" and row["url"] else []
    for part in filter(None, (p.strip() for p in row.get("alt_routes", "").split(" | "))):
        route, url = part.split(":", 1)
        out.append((route, url))
    return out


def read_to_end(stream) -> bytes:
    """Read until EOF. A single read(n) can return fewer than n bytes while more remain, which
    truncated large PDFs at buffer boundaries; only a loop that ends on an empty read is safe."""
    chunks, total = [], 0
    while total <= MAX_BYTES:
        chunk = stream.read(262144)
        if not chunk:
            break
        chunks.append(chunk)
        total += len(chunk)
    return b"".join(chunks)


def fetch_once(url: str) -> tuple[str, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/pdf,text/xml,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            return str(r.status), read_to_end(r)
    except urllib.error.HTTPError as e:
        return str(e.code), b""
    except Exception as e:                                    # URLError, timeout, bad TLS, redirect loop
        return f"error {type(e).__name__}: {e}"[:90], b""


def fetch(url: str) -> tuple[str, bytes]:
    """Retry the statuses that mean 'slow down', so rate limiting is not recorded as a failure."""
    for attempt in range(RETRIES):
        status, data = fetch_once(url)
        if status not in TRANSIENT_STATUS or attempt == RETRIES - 1:
            return status, data
        print(f"    {status} on {url[:70]} - waiting {BACKOFF_S * (attempt + 1):.0f}s", flush=True)
        time.sleep(BACKOFF_S * (attempt + 1))
    return status, data


def usable(kind: str, data: bytes) -> bool:
    """A %PDF- header only proves the first bytes arrived; %%EOF near the end proves the file is whole."""
    if not data or len(data) > MAX_BYTES:
        return False
    if kind != "pdf":
        return b"<article" in data[:8000]
    return data[:5] == b"%PDF-" and b"%%EOF" in data[-2048:]


def pdf_to_text(path: Path) -> str:
    try:
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), "-"],
                             capture_output=True, timeout=180)
        return out.stdout.decode("utf-8", "replace")
    except (subprocess.TimeoutExpired, OSError) as e:
        print(f"    pdftotext failed on {path.name}: {e}", file=sys.stderr)
        return ""


def xml_to_text(data: bytes) -> str:
    import xml.etree.ElementTree as ET
    keep = {"article-title", "abstract", "title", "p", "caption", "td", "th"}
    try:
        root = ET.fromstring(data)
    except ET.ParseError as e:
        print(f"    XML parse failed: {e}", file=sys.stderr)
        return ""
    return "\n".join(re.sub(r"\s+", " ", "".join(e.itertext())).strip()
                     for e in root.iter() if e.tag in keep)


def upsert_index(row: dict) -> None:
    """Write this record's index row, replacing any earlier one.

    Rewrites the whole file each time (it is one row per record, so this is cheap). Done per record
    rather than deleting all retried rows up front: an interrupted run then loses at most the record
    in flight, instead of every record the run intended to retry.
    """
    existing = list(csv.DictReader(INDEX.open(encoding="utf-8"))) if INDEX.exists() else []
    rows = [r for r in existing if r["record_id"] != row["record_id"]] + [row]
    tmp = INDEX.with_suffix(".csv.tmp")
    with tmp.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=INDEX_FIELDS)
        w.writeheader()
        w.writerows(rows)
    tmp.replace(INDEX)                     # atomic: a crash leaves the previous file intact


def append_row(path: Path, fields: list[str], row: dict) -> None:
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)


def log(record_id: str, route: str, url: str, status: str, data: bytes, file: str, chars: int, note: str) -> None:
    append_row(LOG, LOG_FIELDS, {
        "time_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "record_id": record_id, "route": route, "url": url, "status": status, "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest() if data else "", "file": file,
        "text_chars": chars, "note": note})


def index(row: dict, status: str, route: str = "", binp: Path | None = None,
          txtp: Path | None = None, data: bytes = b"") -> None:
    upsert_index({
        "record_id": row["record_id"], "status": status, "route_used": route,
        "file": str(binp.relative_to(ROOT)) if binp else "",
        "text_file": str(txtp.relative_to(ROOT)) if txtp else "",
        "bytes": len(data) if data else (binp.stat().st_size if binp and binp.exists() else 0),
        "sha256": hashlib.sha256(data).hexdigest() if data else "",
        "title": row["title"][:200], "year": row["year"]})


def save(stem: str, kind: str, data: bytes) -> tuple[Path, Path, int]:
    binp, txtp = paths_for(stem, kind)
    binp.parent.mkdir(parents=True, exist_ok=True)
    txtp.parent.mkdir(parents=True, exist_ok=True)
    binp.write_bytes(data)
    text = pdf_to_text(binp) if kind == "pdf" else xml_to_text(data)
    txtp.write_text(text, encoding="utf-8")
    return binp, txtp, len(text)


def handle(row: dict, dry: bool) -> str:
    """Download one record. Returns the status written to the index."""
    if not attempts(row):
        if not dry:
            index(row, "no_open_route")
        return "no_open_route"

    for route, url in attempts(row):
        tgt = target(route, url, row["dois"], row["record_id"])
        if tgt is None:
            log(row["record_id"], route, url, "skipped", b"", "", 0, "no identifier in URL")
            continue
        stem, kind = tgt
        binp, txtp = paths_for(stem, kind)
        if binp.exists():
            if not txtp.exists() and not dry:            # have the file, missing its text
                text = pdf_to_text(binp) if kind == "pdf" else xml_to_text(binp.read_bytes())
                txtp.write_text(text, encoding="utf-8")
            if not dry:
                index(row, "already_present", route, binp, txtp)
            return "already_present"
        if dry:
            print(f"    would fetch {route} -> {binp.relative_to(ROOT)}")
            return "would_fetch"

        status, data = fetch(url)
        if usable(kind, data):
            binp, txtp, chars = save(stem, kind, data)
            log(row["record_id"], route, url, status, data, str(binp.relative_to(ROOT)), chars, "")
            index(row, "downloaded", route, binp, txtp, data)
            time.sleep(PAUSE_S.get(route, DEFAULT_PAUSE_S))
            return "downloaded"
        log(row["record_id"], route, url, status, data, "", 0, "not a usable %s" % kind)
        time.sleep(PAUSE_S.get(route, DEFAULT_PAUSE_S))

    if not dry:
        index(row, "failed")
    return "failed"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--route", choices=sorted(PAUSE_S) + ["none"])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--manifest", help="manifest to read (default: the approved fulltext_manifest.csv)")
    ap.add_argument("--retry", action="store_true",
                    help="also re-attempt records the index already records as failed or no_open_route")
    ap.add_argument("--slow", type=float, default=1.0, metavar="N",
                    help="multiply every inter-request pause by N. arXiv throttles an IP for a while after "
                         "bulk access, so the tail of a large run needs --slow 10 or more to come back.")
    ap.add_argument("--log", help="retrieval log to append to (default: screening/S3/retrieval_log.csv)")
    ap.add_argument("--index", help="record -> file index to update (default: screening/S3/fulltext_index.csv)")
    args = ap.parse_args()
    if args.log:
        globals()["LOG"] = Path(args.log).resolve()
    if args.index:
        globals()["INDEX"] = Path(args.index).resolve()
    if args.slow != 1.0:
        for route in PAUSE_S:
            PAUSE_S[route] *= args.slow
        globals()["DEFAULT_PAUSE_S"] = DEFAULT_PAUSE_S * args.slow

    manifest = Path(args.manifest) if args.manifest else MANIFEST
    if not manifest.exists():
        raise SystemExit(f"manifest not found: {manifest}")
    prior = {r["record_id"]: r["status"] for r in csv.DictReader(INDEX.open(encoding="utf-8"))} \
        if INDEX.exists() else {}
    retryable = {"failed", "no_open_route"}
    done = {rid for rid, st in prior.items() if not (args.retry and st in retryable)}
    rows = [r for r in csv.DictReader(manifest.open(encoding="utf-8")) if r["record_id"] not in done]
    if args.route:
        rows = [r for r in rows if r["route"] == args.route]
    rows = rows[:args.limit] if args.limit else rows

    tally: dict[str, int] = {}
    for n, row in enumerate(rows, start=1):
        status = handle(row, args.dry_run)
        tally[status] = tally.get(status, 0) + 1
        print(f"{n}/{len(rows)} {row['record_id']} [{row['route']}] {status}", flush=True)
    print("TALLY", tally, flush=True)


if __name__ == "__main__":
    main()
