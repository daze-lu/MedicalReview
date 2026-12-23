"""Supplementary citation search (PRESS R7; PRISMA-S item 5): works citing the medical exam benchmark dataset papers.

Studies that evaluate a multi-agent system on MedQA and the like cite the dataset paper even when their abstract never
mentions medicine, which is exactly the gap the phrase-level C facet cannot close. Citing works are collected from the
Semantic Scholar citation graph, kept when published >= 2022 (or year unknown) and when their title or abstract matches
the A facet (multi-agent terms, same regex rendering as the sentinel check).

Usage: python3 search/formal/citation_search.py <run_type> [s2|openalex]
Output: search/raw/<s2|openalex>_citations/<...>_<run_type>_<stamp>.json + one row in search/search-log.csv
OpenAlex variant (PRESS appendix A5): filter cites:<dataset work IDs>, from_publication_date, title_and_abstract.search
with the v3 OpenAlex A facet (explicit word forms); dataset work IDs are resolved from the arXiv DOIs and, where they
exist, the published versions, because OpenAlex splits citation links between versions (PRESS R7 note).
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import time

from build_strategies import FACETS, _facet, openalex
from common import append_log, get_json, new_run_id, norm_doi, quote, save_raw
from sentinel_check import FACET_RX

# Dataset papers as listed in PRESS R7 (MMLU deliberately excluded: general-domain, tens of thousands of citations).
DATASET_PAPERS = {
    "MedQA": "ARXIV:2009.13081", "MedMCQA": "ARXIV:2203.14371", "PubMedQA": "ARXIV:1909.06146",
    "HEAD-QA": "ARXIV:1906.04701", "CMExam": "ARXIV:2306.03030", "MedBullets/JAMA Clinical Challenge": "ARXIV:2402.18060",
    "MedExQA": "ARXIV:2406.06331", "CMB": "ARXIV:2308.08833", "MedXpertQA": "ARXIV:2501.18362",
}
API = "https://api.semanticscholar.org/graph/v1/paper"
FIELDS = "title,abstract,year,publicationDate,externalIds,venue,publicationTypes"
YEAR_FROM = 2022


def citing_papers(paper_key: str) -> list[dict]:
    out, offset = [], 0
    while True:
        d = get_json(f"{API}/{paper_key}/citations?fields={FIELDS}&offset={offset}&limit=1000", backoff=5.0, retries=8)
        out += [c["citingPaper"] for c in d.get("data", []) if c.get("citingPaper")]
        if d.get("next") is None:
            return out
        offset = d["next"]
        time.sleep(1.2)


def to_record(p: dict, dataset: str) -> dict:
    e = p.get("externalIds") or {}
    return {"s2_id": p.get("paperId"), "doi": norm_doi(e.get("DOI")), "pmid": str(e.get("PubMed") or ""),
            "arxiv": e.get("ArXiv") or "", "title": p.get("title") or "", "abstract": p.get("abstract") or "",
            "venue": p.get("venue") or "", "year": p.get("year"), "first_pub_date": p.get("publicationDate"),
            "pub_types": p.get("publicationTypes") or [], "cited_datasets": [dataset]}


# Published-version DOIs of the dataset papers (checked in Crossref/S2 on 2026-09-25) in addition to the arXiv DOIs.
PUBLISHED_DOIS = {"MedQA": ["10.3390/app11146421"], "PubMedQA": ["10.18653/v1/d19-1259"], "HEAD-QA": ["10.18653/v1/p19-1092"]}
OPENALEX = "https://api.openalex.org/works"


def openalex_ids(name: str, key: str) -> list[str]:
    dois = [f"10.48550/arxiv.{key.split(':', 1)[1]}"] + PUBLISHED_DOIS.get(name, [])
    d = get_json(f"{OPENALEX}?filter={quote('doi:' + '|'.join(dois))}&select=id")
    return [w["id"].rsplit("/", 1)[-1] for w in d.get("results", [])]


def run_openalex(run_type: str) -> None:
    run_id = new_run_id("openalex_citations", run_type)
    started = dt.datetime.now().isoformat(timespec="seconds")
    ids = {name: openalex_ids(name, key) for name, key in DATASET_PAPERS.items()}
    a_facet = _facet(FACETS["A_multiagent"], openalex)
    flt = (f"cites:{'|'.join(i for v in ids.values() for i in v)},from_publication_date:{YEAR_FROM}-01-01,"
           f"title_and_abstract.search:{a_facet}")
    sel = "id,doi,title,publication_date,publication_year,type,ids,primary_location,abstract_inverted_index"
    cursor, records, count = "*", [], None
    while cursor:
        d = get_json(f"{OPENALEX}?filter={quote(flt)}&per-page=200&cursor={quote(cursor)}&select={sel}", backoff=10.0)
        count = d["meta"]["count"] if count is None else count
        for w in d.get("results", []):
            inv = w.get("abstract_inverted_index") or {}
            records.append({"openalex_id": w["id"].rsplit("/", 1)[-1], "doi": norm_doi(w.get("doi")),
                            "pmid": ((w.get("ids") or {}).get("pmid") or "").rsplit("/", 1)[-1],
                            "title": w.get("title") or "", "year": w.get("publication_year"),
                            "first_pub_date": w.get("publication_date"), "type": w.get("type"),
                            "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name", ""),
                            "abstract": " ".join(t for _, t in sorted((p, t) for t, ps in inv.items() for p in ps))})
        cursor = d["meta"].get("next_cursor")
        time.sleep(0.3)
    raw = save_raw("openalex_citations", run_id, {
        "run_id": run_id, "db": "openalex_citations", "strategy_file": "search/formal/citation_search.py",
        "strategy_sha256": "", "query": {"filter": flt, "dataset_work_ids": ids}, "started": started,
        "hits_reported": count, "meta": {"dataset_work_ids": ids}, "records": records})
    append_log({"run_id": run_id, "run_type": run_type, "db": "openalex_citations",
                "platform": "OpenAlex cites: filter (works citing benchmark dataset papers) AND A facet",
                "strategy_file": "search/formal/citation_search.py", "query_date": started,
                "date_filter": ">=2022-01-01", "language_filter": "none", "hits_reported": count,
                "records_saved": len(records), "raw_file": str(raw.relative_to(raw.parents[3])),
                "notes": json.dumps(ids)[:300]})
    print(f"openalex citation search {run_type}: reported={count} saved={len(records)} -> {raw.name}")


def main() -> None:
    run_type = sys.argv[1]
    if run_type not in ("dev", "formal"):
        raise SystemExit("run_type must be dev or formal")
    if len(sys.argv) > 2 and sys.argv[2] == "openalex":
        run_openalex(run_type)
        return
    run_id = new_run_id("s2_citations", run_type)
    started = dt.datetime.now().isoformat(timespec="seconds")
    merged: dict[str, dict] = {}
    per_dataset = {}
    for name, key in DATASET_PAPERS.items():
        cites = citing_papers(key)
        recent = [p for p in cites if p.get("year") is None or p["year"] >= YEAR_FROM]
        kept = [p for p in recent if FACET_RX["A_multiagent"].search(f"{p.get('title') or ''} {p.get('abstract') or ''}")]
        per_dataset[name] = {"paper": key, "citing": len(cites), "year_ok": len(recent), "a_facet": len(kept)}
        for p in kept:
            if p["paperId"] in merged:
                merged[p["paperId"]]["cited_datasets"].append(name)
            else:
                merged[p["paperId"]] = to_record(p, name)
        print(name, per_dataset[name])
        time.sleep(1.2)
    records = list(merged.values())
    raw = save_raw("s2_citations", run_id, {
        "run_id": run_id, "db": "s2_citations", "strategy_file": "search/formal/citation_search.py",
        "strategy_sha256": "", "query": {"datasets": DATASET_PAPERS, "filters": "year >= 2022 or null; A facet regex"},
        "started": started, "hits_reported": len(records), "meta": {"per_dataset": per_dataset}, "records": records})
    append_log({"run_id": run_id, "run_type": run_type, "db": "s2_citations",
                "platform": "Semantic Scholar citation graph (works citing benchmark dataset papers)",
                "strategy_file": "search/formal/citation_search.py", "query_date": started,
                "date_filter": ">=2022 or null year", "language_filter": "none", "hits_reported": len(records),
                "records_saved": len(records), "raw_file": str(raw.relative_to(raw.parents[3])),
                "notes": json.dumps({k: v["a_facet"] for k, v in per_dataset.items()})[:300]})
    print(f"citation search {run_type}: {len(records)} unique citing works kept -> {raw.name}")


if __name__ == "__main__":
    main()
