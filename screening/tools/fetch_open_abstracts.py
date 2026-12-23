"""Fetch abstracts for S2b records from open sources that need no browser, in the dump format of ingest_abstracts.py.

Routes (chosen per record from screening/S2/s2b_worklist.csv):
  acl     ACL Anthology landing page for 10.18653/v1/<anthology id> DOIs
  arxiv   arXiv API exact-title search, for records with neither DOI nor abstract (S2-only items)
  openalex  OpenAlex works by DOI, then by exact title (needs the daily quota; skipped on HTTP 429)

Each output line: record_id ␟ key ␟ status ␟ where ␟ page_title ␟ abstract. The script prints the dump's SHA-256,
which is then passed to ingest_abstracts.py (same check as for browser dumps).

Usage: python3 screening/tools/fetch_open_abstracts.py <route> <out_dump.txt> [record_id ...]
"""
from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKLIST = ROOT / "screening" / "S2" / "s2b_worklist.csv"
SEP = "␟"
USER_AGENT = "MedicalReview-SR/1.0 (systematic review; abstract lookup)"
PAUSE_S = {"acl": 1.5, "arxiv": 3.1, "openalex": 1.0}
ARXIV_STOP = {"the", "and", "for", "with", "from", "via", "are", "its", "into", "not", "can", "how", "why", "what",
              "does", "that", "this", "than", "using", "based", "toward", "towards", "through", "over", "under"}


def get(url: str) -> tuple[str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return str(r.status), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return str(e.code), ""
    except (urllib.error.URLError, TimeoutError) as e:
        return f"error {e}"[:80], ""


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def acl(rec: dict) -> list[str]:
    doi = next((d for d in rec["dois"].split(";") if d.startswith("10.18653/v1/")), "")
    if not doi:
        return [rec["record_id"], "", "skipped", "no ACL DOI", "", ""]
    status, page = get(f"https://aclanthology.org/{doi.split('/v1/')[1]}/")
    title = re.search(r'<h2 id="?title"?>(.*?)</h2>', page, re.S)
    abstract = re.search(r'<div class="card-body acl-abstract">.*?<span>(.*?)</span>', page, re.S)
    return [rec["record_id"], doi, status, "div.acl-abstract" if abstract else "none",
            strip_tags(title.group(1)) if title else "", strip_tags(abstract.group(1)) if abstract else ""]


def arxiv(rec: dict) -> list[str]:
    # arXiv's index drops stop words, so an AND over a stop word matches nothing; search on content words only.
    words = [w for w in re.findall(r"[A-Za-z0-9]+", rec["title"]) if len(w) > 2 and w.lower() not in ARXIV_STOP][:10]
    if not words:
        return [rec["record_id"], "", "skipped", "no content words", "", ""]
    query = "ti:" + urllib.parse.quote(" AND ti:".join(words))
    status, xml = get(f"https://export.arxiv.org/api/query?search_query={query}&max_results=5")
    if not xml:
        return [rec["record_id"], "", status, "none", "", ""]
    ns = {"a": "http://www.w3.org/2005/Atom"}
    norm = lambda t: re.sub(r"[\W_]+", "", (t or "").casefold())
    for e in ET.fromstring(xml).findall("a:entry", ns):
        title = strip_tags(e.findtext("a:title", "", ns))
        if norm(title) == norm(rec["title"]):
            arx = e.findtext("a:id", "", ns).rsplit("/abs/", 1)[-1]
            return [rec["record_id"], f"arXiv:{arx}", status, "atom:summary", title,
                    strip_tags(e.findtext("a:summary", "", ns))]
    return [rec["record_id"], "", status, "no exact-title match", "", ""]


def openalex(rec: dict) -> list[str]:
    select = "select=id,doi,title,abstract_inverted_index"
    works, key = [], ""
    for doi in [d for d in rec["dois"].split(";") if d]:
        status, body = get(f"https://api.openalex.org/works/doi:{urllib.parse.quote(doi)}?{select}")
        if status == "429":
            return [rec["record_id"], doi, "429 quota", "none", "", ""]
        if body:
            works, key = [json.loads(body)], doi
            break
    if not works:
        status, body = get("https://api.openalex.org/works?per-page=5&" + select +
                           "&filter=title.search:" + urllib.parse.quote(rec["title"][:180].replace(",", " ")))
        if status == "429":
            return [rec["record_id"], "", "429 quota", "none", "", ""]
        norm = lambda t: re.sub(r"[\W_]+", "", (t or "").casefold())
        works = [w for w in (json.loads(body).get("results", []) if body else []) if norm(w.get("title")) == norm(rec["title"])]
        key = works[0]["id"] if works else ""
    if not works:
        return [rec["record_id"], key, "not found", "none", "", ""]
    w = works[0]
    inv = w.get("abstract_inverted_index") or {}
    text = " ".join(t for _, t in sorted((p, t) for t, ps in inv.items() for p in ps))
    return [rec["record_id"], key, "200", "abstract_inverted_index" if text else "none", w.get("title") or "",
            re.sub(r"\s+", " ", text).strip()]


ROUTES = {"acl": acl, "arxiv": arxiv, "openalex": openalex}


def main() -> None:
    route, out = sys.argv[1], Path(sys.argv[2])
    wanted = set(sys.argv[3:])
    recs = [r for r in csv.DictReader(WORKLIST.open(encoding="utf-8")) if not wanted or r["record_id"] in wanted]
    lines = []
    for rec in recs:
        row = ROUTES[route](rec)
        lines.append(SEP.join(str(v).replace(SEP, " ").replace("\n", " ") for v in row))
        print(row[0], row[2], row[3], len(row[5]), row[4][:60], flush=True)
        time.sleep(PAUSE_S[route])
    text = "\n".join(lines)
    out.write_text(text, encoding="utf-8")
    print("SHA256", hashlib.sha256(text.encode("utf-8")).hexdigest(), "rows", len(lines))


if __name__ == "__main__":
    main()
