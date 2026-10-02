"""Formal search runners for API-accessible sources (plan §5.2 as amended by A-004, A-006).

Usage:
  python3 search/formal/runners.py <db> <strategy_version> <run_type>
  db       : pubmed | europepmc | openalex | s2 | arxiv
  run_type : dev (development / sentinel testing) | formal (final execution)

From v3 a strategy file has a main line (QUERY) and a supplementary line (QUERY_SUPPL). Both are executed
separately and merged on the source's own record ID; each record lists the lines that retrieved it.
Each run saves every retrieved record (no cross-source dedup) to search/raw/<db>/<run_id>.json
and appends one row to search/search-log.csv.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET

from common import (STRATEGY_DIR, append_log, arxiv_from_doi, get_json, http_get, load_queries,
                    new_run_id, norm_doi, quote, save_raw)

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
FORM = {"Content-Type": "application/x-www-form-urlencoded"}
YEAR_FROM = 2022


# ---------------------------------------------------------------- PubMed
def run_pubmed(query: str) -> tuple[int, list[dict], dict]:
    body = urllib.parse.urlencode({"db": "pubmed", "retmode": "json", "usehistory": "y", "retmax": 0,
                                   "tool": "MedicalReview-SR", "term": query}).encode()
    es = json.loads(http_get(f"{EUTILS}/esearch.fcgi", data=body, headers=FORM))["esearchresult"]
    count, webenv, qkey = int(es["count"]), es["webenv"], es["querykey"]
    meta = {"querytranslation": es.get("querytranslation", "")[:500], "warnings": es.get("warninglist", {}),
            "errors": es.get("errorlist", {})}
    records: list[dict] = []
    for start in range(0, count, 200):
        xml = http_get(f"{EUTILS}/efetch.fcgi?db=pubmed&retmode=xml&tool=MedicalReview-SR&WebEnv={webenv}"
                       f"&query_key={qkey}&retstart={start}&retmax=200")
        records.extend(_parse_pubmed_xml(xml))
        time.sleep(0.4)
    return count, records, meta


def _parse_pubmed_xml(xml: bytes) -> list[dict]:
    root = ET.fromstring(xml)
    return [_pubmed_article(a) for a in root.iter("PubmedArticle")] + \
        [_pubmed_book(b) for b in root.iter("PubmedBookArticle")]


def _pubmed_book(book: ET.Element) -> dict:
    """Book chapters and reports (e.g. PCORI) come as PubmedBookArticle; keep them rather than dropping silently."""
    doc = book.find("BookDocument")
    ids = {i.get("IdType"): (i.text or "") for i in doc.findall("ArticleIdList/ArticleId")}
    title = doc.find("ArticleTitle") if doc.find("ArticleTitle") is not None else doc.find("Book/BookTitle")
    return {"pmid": doc.findtext("PMID"), "title": "".join(title.itertext()).strip() if title is not None else "",
            "abstract": " ".join("".join(t.itertext()) for t in doc.iter("AbstractText")).strip(),
            "journal": doc.findtext("Book/Publisher/PublisherName") or "", "year": doc.findtext("Book/PubDate/Year") or "",
            "doi": norm_doi(ids.get("doi")), "pmcid": "", "pub_types": ["Book/Report (PubmedBookArticle)"],
            "language": [x.text for x in doc.iter("Language")]}


def _pubmed_article(art: ET.Element) -> dict:
    mc = art.find("MedlineCitation")
    a = mc.find("Article")
    # Only the article's own IDs: art.iter("ArticleId") would also pick up IDs of cited references.
    id_list = art.find("PubmedData/ArticleIdList")
    ids = {i.get("IdType"): (i.text or "") for i in (id_list.findall("ArticleId") if id_list is not None else [])}
    abstract = " ".join("".join(t.itertext()) for t in a.iter("AbstractText"))
    year = (a.findtext("Journal/JournalIssue/PubDate/Year") or
            (a.findtext("Journal/JournalIssue/PubDate/MedlineDate") or "")[:4])
    return {
        "pmid": mc.findtext("PMID"), "title": "".join(a.find("ArticleTitle").itertext()).strip(),
        "abstract": abstract.strip(), "journal": a.findtext("Journal/Title"), "year": year,
        "doi": norm_doi(ids.get("doi")), "pmcid": ids.get("pmc", ""),
        "pub_types": [p.text for p in a.iter("PublicationType")],
        "language": [x.text for x in a.iter("Language")],
    }


# ---------------------------------------------------------------- Europe PMC
def run_europepmc(query: str) -> tuple[int, list[dict], dict]:
    base = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    cursor, records, count = "*", [], None
    while True:
        d = get_json(f"{base}?format=json&resultType=core&pageSize=1000&cursorMark={quote(cursor)}&query={quote(query)}")
        count = d.get("hitCount", 0) if count is None else count
        for r in d.get("resultList", {}).get("result", []):
            records.append({
                "epmc_id": f"{r.get('source')}:{r.get('id')}", "source": r.get("source"), "pmid": r.get("pmid", ""),
                "pmcid": r.get("pmcid", ""), "doi": norm_doi(r.get("doi")), "title": r.get("title", ""),
                "abstract": r.get("abstractText", ""), "journal": r.get("journalTitle", "") or
                (r.get("bookOrReportDetails") or {}).get("publisher", ""),
                "year": r.get("pubYear", ""), "first_pub_date": r.get("firstPublicationDate", ""),
                "pub_types": (r.get("pubTypeList") or {}).get("pubType", []), "language": r.get("language", ""),
            })
        nxt = d.get("nextCursorMark")
        if not nxt or nxt == cursor or not d.get("resultList", {}).get("result"):
            break
        cursor = nxt
        time.sleep(0.3)
    return count, records, {"api": base}


# ---------------------------------------------------------------- OpenAlex
def _abstract_from_index(inv: dict | None) -> str:
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


def run_openalex(query: str, date_from: str = "2022-01-01") -> tuple[int, list[dict], dict]:
    base = "https://api.openalex.org/works"
    flt = f"title_and_abstract.search:{query},from_publication_date:{date_from}"
    sel = "id,doi,title,publication_date,publication_year,type,language,ids,primary_location,abstract_inverted_index"
    cursor, records, count = "*", [], None
    while cursor:
        d = get_json(f"{base}?filter={quote(flt)}&per-page=200&cursor={quote(cursor)}&select={sel}", backoff=10.0)
        count = d["meta"]["count"] if count is None else count
        for w in d.get("results", []):
            src = ((w.get("primary_location") or {}).get("source") or {})
            ids = w.get("ids") or {}
            records.append({
                "openalex_id": w.get("id", "").rsplit("/", 1)[-1], "doi": norm_doi(w.get("doi")),
                "pmid": (ids.get("pmid") or "").rsplit("/", 1)[-1], "arxiv": arxiv_from_doi(w.get("doi") or ""),
                "title": w.get("title") or "", "abstract": _abstract_from_index(w.get("abstract_inverted_index")),
                "venue": src.get("display_name", ""), "year": w.get("publication_year"),
                "first_pub_date": w.get("publication_date"), "type": w.get("type"), "language": w.get("language"),
            })
        cursor = d["meta"].get("next_cursor")
        time.sleep(0.3)
    return count, records, {"api": base, "filter_template": "title_and_abstract.search:<QUERY>,from_publication_date:" + date_from}


# ---------------------------------------------------------------- Semantic Scholar
def run_s2(query: str) -> tuple[int, list[dict], dict]:
    """No year parameter (it silently drops records without a year, PRESS R5); filtered locally instead."""
    base = "https://api.semanticscholar.org/graph/v1/paper/search/bulk"
    fields = "title,abstract,year,publicationDate,externalIds,venue,publicationTypes,journal"
    token, records, total, dropped, null_year = None, [], None, 0, 0
    while True:
        url = f"{base}?query={quote(query)}&fields={fields}" + (f"&token={token}" if token else "")
        d = get_json(url, backoff=5.0, retries=8)
        total = d.get("total", 0) if total is None else total
        for p in d.get("data") or []:
            if p.get("year") is not None and p["year"] < YEAR_FROM:
                dropped += 1
                continue
            null_year += p.get("year") is None
            e = p.get("externalIds") or {}
            records.append({
                "s2_id": p.get("paperId"), "doi": norm_doi(e.get("DOI")), "pmid": str(e.get("PubMed") or ""),
                "arxiv": e.get("ArXiv") or "", "dblp": e.get("DBLP") or "", "acl": e.get("ACL") or "",
                "title": p.get("title") or "", "abstract": p.get("abstract") or "", "venue": p.get("venue") or "",
                "year": p.get("year"), "first_pub_date": p.get("publicationDate"),
                "pub_types": p.get("publicationTypes") or [],
            })
        token = d.get("token")
        if not token:
            break
        time.sleep(1.2)
    meta = {"api": base, "total_without_year_filter": total, "dropped_year_before_2022": dropped,
            "kept_null_year": null_year}
    return len(records), records, meta


# ---------------------------------------------------------------- arXiv
ATOM = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def run_arxiv(query: str, page: int = 1000) -> tuple[int, list[dict], dict]:
    """arXiv API via POST (the query is too long for GET); arXiv asks for >= 3 s between calls."""
    api = "https://export.arxiv.org/api/query"
    records, total, start, early = [], None, 0, 0
    while total is None or start < total:
        body = urllib.parse.urlencode({"search_query": query, "start": start, "max_results": page,
                                       "sortBy": "submittedDate", "sortOrder": "ascending"}).encode()
        root = ET.fromstring(http_get(api, data=body, headers=FORM, backoff=5.0))
        total = int(root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults") or 0)
        entries = root.findall("a:entry", ATOM)
        for e in entries:
            published = e.findtext("a:published", "", ATOM)
            early += published[:10] < f"{YEAR_FROM}-01-01"
            records.append({
                "arxiv": re.sub(r"v\d+$", "", e.findtext("a:id", "", ATOM).rsplit("/abs/", 1)[-1]),
                "title": re.sub(r"\s+", " ", e.findtext("a:title", "", ATOM)).strip(),
                "abstract": re.sub(r"\s+", " ", e.findtext("a:summary", "", ATOM)).strip(),
                "first_pub_date": published[:10], "updated": e.findtext("a:updated", "", ATOM)[:10],
                "year": published[:4], "doi": norm_doi(e.findtext("arxiv:doi", "", ATOM)),
                "journal_ref": e.findtext("arxiv:journal_ref", "", ATOM) or "",
                "categories": [c.get("term") for c in e.findall("a:category", ATOM)],
            })
        if not entries:
            break
        start += len(entries)
        time.sleep(3.1)
    return total, records, {"api": api, "published_before_2022": early}


RUNNERS = {"pubmed": run_pubmed, "europepmc": run_europepmc, "openalex": run_openalex, "s2": run_s2,
           "arxiv": run_arxiv}
PLATFORM = {"pubmed": "NCBI PubMed E-utilities", "europepmc": "Europe PMC REST API",
            "openalex": "OpenAlex works API", "s2": "Semantic Scholar Graph API (bulk search)",
            "arxiv": "arXiv API (export.arxiv.org)"}
KEY = {"pubmed": "pmid", "europepmc": "epmc_id", "openalex": "openalex_id", "s2": "s2_id", "arxiv": "arxiv"}


def run_lines(db: str, queries: dict[str, str]) -> tuple[list[dict], dict]:
    """Execute every query line and merge on the source's record ID, keeping the lines that found each record."""
    merged: dict[str, dict] = {}
    per_line = {}
    for line, query in queries.items():
        count, records, meta = RUNNERS[db](query)
        per_line[line] = {"hits_reported": count, "records_retrieved": len(records), **meta}
        for r in records:
            key = str(r[KEY[db]])
            if key in merged:
                merged[key]["lines"].append(line)
            else:
                merged[key] = {**r, "lines": [line]}
    return list(merged.values()), per_line


def main() -> None:
    db, version, run_type = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    if run_type not in ("dev", "formal"):
        raise SystemExit("run_type must be dev or formal")
    sfile = STRATEGY_DIR / f"{db}_v{version}.txt"
    queries, sha = load_queries(sfile)
    run_id = new_run_id(db, run_type)
    started = dt.datetime.now().isoformat(timespec="seconds")
    records, per_line = run_lines(db, queries)
    raw = save_raw(db, run_id, {"run_id": run_id, "db": db, "strategy_file": sfile.name, "strategy_sha256": sha,
                                "query": queries, "started": started, "hits_reported": len(records),
                                "meta": {"lines": per_line, "merged_on": KEY[db]}, "records": records})
    line_note = "; ".join(f"{k}: reported {v['hits_reported']}, retrieved {v['records_retrieved']}"
                          for k, v in per_line.items())
    append_log({"run_id": run_id, "run_type": run_type, "db": db, "platform": PLATFORM[db],
                "strategy_file": f"search/strategies/{sfile.name}", "strategy_sha256": sha,
                "query_date": started, "date_filter": ">=2022-01-01", "language_filter": "none",
                "hits_reported": len(records), "records_saved": len(records),
                "raw_file": str(raw.relative_to(raw.parents[3])),
                "notes": f"union of lines ({line_note})"[:300]})
    print(f"{db} v{version} {run_type}: {line_note}; union saved={len(records)} -> {raw.name}")


if __name__ == "__main__":
    main()
