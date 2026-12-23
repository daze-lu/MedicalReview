"""Fetch bibliographic metadata by identifier (arXiv ID or DOI) from open APIs (plan §5.2 as amended by A-004).

Used when a browser-searched source yields identifiers but not full records (arXiv web search, IEEE Xplore, ACM DL),
and to fill in missing titles or abstracts before abstract screening. Each record carries its provenance
(`meta_source`), so enriched fields are never confused with what the searched database returned.

Usage:
  python3 search/formal/enrich.py arxiv <ids.txt> <out.json>   one arXiv ID per line  -> arXiv API (id_list)
  python3 search/formal/enrich.py doi   <dois.txt> <out.json>  one DOI per line       -> OpenAlex, then Crossref, then S2
"""
from __future__ import annotations

import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from common import get_json, http_get, norm_doi, quote

ATOM = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
ARXIV_API = "https://export.arxiv.org/api/query"
OPENALEX = "https://api.openalex.org/works"
CROSSREF = "https://api.crossref.org/works/"
S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch"


def _chunks(items: list[str], size: int):
    for k in range(0, len(items), size):
        yield items[k:k + size]


def _clean(text: str | None) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


# ---------------------------------------------------------------- arXiv
def arxiv_by_ids(ids: list[str], batch: int = 100) -> dict[str, dict]:
    """arXiv API id_list lookup; keys are version-less IDs. arXiv asks for >= 3 s between calls."""
    out: dict[str, dict] = {}
    for chunk in _chunks(sorted(set(ids)), batch):
        xml = http_get(f"{ARXIV_API}?id_list={','.join(chunk)}&max_results={len(chunk)}")
        for e in ET.fromstring(xml).findall("a:entry", ATOM):
            abs_url = e.findtext("a:id", "", ATOM)
            aid = re.sub(r"v\d+$", "", abs_url.rsplit("/abs/", 1)[-1])
            out[aid] = {"arxiv": aid, "version_url": abs_url, "title": _clean(e.findtext("a:title", "", ATOM)),
                        "abstract": _clean(e.findtext("a:summary", "", ATOM)),
                        "first_pub_date": e.findtext("a:published", "", ATOM)[:10],
                        "updated": e.findtext("a:updated", "", ATOM)[:10],
                        "year": e.findtext("a:published", "", ATOM)[:4],
                        "doi": norm_doi(e.findtext("arxiv:doi", "", ATOM)),
                        "journal_ref": _clean(e.findtext("arxiv:journal_ref", "", ATOM)),
                        "authors": [_clean(a.findtext("a:name", "", ATOM)) for a in e.findall("a:author", ATOM)],
                        "meta_source": "arxiv_api"}
        time.sleep(3.1)
    return out


# ---------------------------------------------------------------- DOI
def _abstract_from_index(inv: dict | None) -> str:
    if not inv:
        return ""
    return " ".join(w for _, w in sorted((p, w) for w, ps in inv.items() for p in ps))


def openalex_by_dois(dois: list[str], batch: int = 50) -> dict[str, dict]:
    sel = "id,doi,title,publication_date,publication_year,type,primary_location,abstract_inverted_index,ids"
    out: dict[str, dict] = {}
    for chunk in _chunks(sorted(set(dois)), batch):
        d = get_json(f"{OPENALEX}?filter={quote('doi:' + '|'.join(chunk))}&per-page={batch}&select={sel}")
        for w in d.get("results", []):
            doi = norm_doi(w.get("doi"))
            src = (w.get("primary_location") or {}).get("source") or {}
            out[doi] = {"doi": doi, "title": w.get("title") or "", "abstract": _abstract_from_index(w.get("abstract_inverted_index")),
                        "first_pub_date": w.get("publication_date") or "", "year": w.get("publication_year"),
                        "venue": src.get("display_name", ""), "type": w.get("type"),
                        "pmid": ((w.get("ids") or {}).get("pmid") or "").rsplit("/", 1)[-1],
                        "openalex_id": (w.get("id") or "").rsplit("/", 1)[-1], "meta_source": "openalex"}
        time.sleep(0.2)
    return out


def crossref_by_doi(doi: str) -> dict | None:
    try:
        m = get_json(CROSSREF + quote(doi), retries=3)["message"]
    except RuntimeError as err:
        if "HTTP 404" in str(err):
            return None
        raise
    title = " ".join(m.get("title") or [])
    subtitle = " ".join(m.get("subtitle") or [])
    full = f"{title}: {subtitle}" if subtitle and not title.endswith(subtitle) else title
    date_parts = ((m.get("issued") or {}).get("date-parts") or [[None]])[0]
    return {"doi": norm_doi(doi), "title": _clean(full), "abstract": _clean(m.get("abstract")),
            "first_pub_date": "-".join(f"{p:02d}" if i else str(p) for i, p in enumerate(date_parts) if p),
            "year": date_parts[0], "venue": " ".join(m.get("container-title") or []), "type": m.get("type"),
            "meta_source": "crossref"}


def s2_by_ids(ids: list[str], batch: int = 400) -> dict[str, dict]:
    """Semantic Scholar batch lookup; ids like 'DOI:10.x/y' or 'ARXIV:2311.10537'. Returned in request order."""
    out: dict[str, dict] = {}
    fields = "title,abstract,year,publicationDate,venue,externalIds"
    for chunk in _chunks(ids, batch):
        body = json.dumps({"ids": chunk}).encode("utf-8")
        data = json.loads(http_get(f"{S2_BATCH}?fields={fields}", data=body, backoff=5.0, retries=8,
                                   headers={"Content-Type": "application/json"}))
        for key, p in zip(chunk, data):
            if p:
                out[key] = {"title": p.get("title") or "", "abstract": p.get("abstract") or "",
                            "first_pub_date": p.get("publicationDate") or "", "year": p.get("year"),
                            "venue": p.get("venue") or "", "s2_id": p.get("paperId"), "meta_source": "s2"}
        time.sleep(1.2)
    return out


def dois_to_records(dois: list[str], use_openalex: bool = True) -> dict[str, dict]:
    """OpenAlex first; Crossref for DOIs OpenAlex lacks or with no abstract; S2 only to fill a still-empty abstract.

    If the OpenAlex daily budget is exhausted (HTTP 429, see protocol/failures.md), continue with Crossref and S2."""
    dois = sorted({norm_doi(d) for d in dois if d})
    recs: dict[str, dict] = {}
    if use_openalex:
        try:
            recs = openalex_by_dois(dois)
        except RuntimeError as err:
            if "quota exhausted" not in str(err):
                raise
            print(f"OpenAlex skipped: {str(err)[:120]}", file=sys.stderr)
    for doi in dois:
        if doi in recs and recs[doi]["abstract"]:
            continue
        cr = crossref_by_doi(doi)
        time.sleep(0.2)
        if cr and (doi not in recs or cr["abstract"]):
            base = recs.get(doi, {})
            recs[doi] = {**base, **{k: v for k, v in cr.items() if v}, "meta_source": "+".join(
                filter(None, [base.get("meta_source"), "crossref"]))}
    missing = [d for d in dois if not (recs.get(d) or {}).get("abstract")]
    for key, s2 in s2_by_ids([f"DOI:{d}" for d in missing]).items():
        doi = key[4:]
        base = recs.get(doi, {"doi": doi})
        recs[doi] = {**s2, **{k: v for k, v in base.items() if v}, "abstract": s2["abstract"] or base.get("abstract", ""),
                     "meta_source": "+".join(filter(None, [base.get("meta_source"), "s2"]))}
    return recs


def main() -> None:
    if len(sys.argv) != 4 or sys.argv[1] not in ("arxiv", "doi"):
        raise SystemExit(__doc__)
    kind, src, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    ids = [ln.strip() for ln in src.read_text(encoding="utf-8").splitlines() if ln.strip()]
    recs = arxiv_by_ids(ids) if kind == "arxiv" else dois_to_records(ids)
    dst.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    found = sum(1 for i in ids if (norm_doi(i) if kind == "doi" else re.sub(r"v\d+$", "", i)) in recs)
    with_abs = sum(1 for r in recs.values() if r.get("abstract"))
    print(f"{kind}: requested={len(ids)} found={found} with_abstract={with_abs} -> {dst}")


if __name__ == "__main__":
    main()
