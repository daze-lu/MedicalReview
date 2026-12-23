"""Shared helpers for formal search runners: HTTP with retry, strategy loading, run logging."""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STRATEGY_DIR = ROOT / "search" / "strategies"
RAW_DIR = ROOT / "search" / "raw"
SEARCH_LOG = ROOT / "search" / "search-log.csv"
USER_AGENT = "MedicalReview-SR/1.0"  # neutral: never include personal data (see protocol/failures.md)
LOG_FIELDS = ["run_id", "run_type", "db", "platform", "strategy_file", "strategy_sha256", "query_date",
              "date_filter", "language_filter", "hits_reported", "records_saved", "raw_file", "notes"]


def load_queries(strategy_file: Path) -> tuple[dict[str, str], str]:
    """Return ({"main": ..., ["suppl": ...]}, sha256 of the whole strategy file).

    The QUERY block (and, from v3, the QUERY_SUPPL block) is taken verbatim."""
    text = strategy_file.read_text(encoding="utf-8")
    parts = text.split("QUERY:\n", 1)
    if len(parts) != 2 or not parts[1].strip():
        raise ValueError(f"No QUERY block in {strategy_file}")
    main, _, suppl = parts[1].partition("\nQUERY_SUPPL:\n")
    queries = {"main": main.strip()}
    if suppl.strip():
        queries["suppl"] = suppl.strip()
    return queries, hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_query(strategy_file: Path) -> tuple[str, str]:
    """Return (main query, sha256 of the whole strategy file)."""
    queries, sha = load_queries(strategy_file)
    return queries["main"], sha


MAX_RETRY_AFTER = 600  # seconds; a longer Retry-After means a quota is exhausted, so fail fast instead of waiting


def _auth_headers(url: str) -> dict:
    """Optional OpenAlex API key from the environment (never hard-coded; see protocol/failures.md)."""
    key = os.environ.get("OPENALEX_API_KEY", "").strip()
    return {"Authorization": f"Bearer {key}"} if key and url.startswith("https://api.openalex.org/") else {}


def http_get(url: str, *, retries: int = 5, backoff: float = 3.0, timeout: int = 90,
             headers: dict | None = None, data: bytes | None = None) -> bytes:
    """GET (or POST when data is given) with exponential backoff on 429/5xx and network errors."""
    hdrs = {"User-Agent": USER_AGENT, **_auth_headers(url), **(headers or {})}
    last_err: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=hdrs, data=data)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code not in (429, 500, 502, 503, 504):
                raise RuntimeError(f"HTTP {e.code} for {url[:160]}") from e
            retry_after = int(e.headers.get("Retry-After") or 0) if str(e.headers.get("Retry-After") or "").isdigit() else 0
            if e.code == 429 and retry_after > MAX_RETRY_AFTER:
                raise RuntimeError(f"HTTP 429 quota exhausted (Retry-After {retry_after}s) for {url[:120]}: "
                                   f"{e.read()[:300]!r}") from e
        except (urllib.error.URLError, TimeoutError) as e:
            last_err = e
        time.sleep(backoff * (2 ** attempt))
    raise RuntimeError(f"Failed after {retries} attempts: {url[:160]} ({last_err})")


def get_json(url: str, **kw) -> dict:
    return json.loads(http_get(url, **kw).decode("utf-8"))


def new_run_id(db: str, run_type: str) -> str:
    return f"{db}_{run_type}_{dt.datetime.now().strftime('%Y%m%dT%H%M%S')}"


def save_raw(db: str, run_id: str, payload: dict) -> Path:
    out_dir = RAW_DIR / db
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{run_id}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    return path


def append_log(row: dict) -> None:
    exists = SEARCH_LOG.exists()
    with SEARCH_LOG.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        if not exists:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in LOG_FIELDS})


def norm_title(title: str) -> str:
    """Lowercase alphanumeric-only title key for matching and dedup."""
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def norm_doi(doi: str | None) -> str:
    if not doi:
        return ""
    d = doi.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d


def arxiv_from_doi(doi: str) -> str:
    m = re.match(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", norm_doi(doi))
    return m.group(1) if m else ""


def quote(q: str) -> str:
    return urllib.parse.quote(q, safe="")
