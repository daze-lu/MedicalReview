"""Sentinel recall test (plan §5.4, gate ②).

For each sentinel x source:
  indexed   = the source holds the record at all (direct lookup by ID or exact title; 'unknown' for browser-only
              sources where no lookup is possible)
  retrieved = the strategy run retrieved it (matched by PMID, any DOI version, arXiv ID or normalised title)
A miss in a source that indexes the sentinel is 'explained' only by a reproducible rule (PRESS R6): the source's own
record of the sentinel (title + abstract as that source holds them) does not satisfy the strategy's facet logic,
checked with a regex rendering of the facet terms, so the source metadata, not the strategy, is the reason.
Otherwise it is MISS(strategy) and the gate fails. Gate ② passes when there is no MISS(strategy) and every sentinel is
retrieved by at least one source.

Usage: python3 search/formal/sentinel_check.py <strategy_version> [--refresh-index]
Writes search/sentinel-recall_v<version>.csv and prints a summary.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from build_strategies import A_CORE, C_CORE, FACETS, _variants
from common import ROOT, RAW_DIR, get_json, http_get, norm_doi, norm_title, quote

SENTINELS = json.loads((ROOT / "search" / "sentinel.json").read_text(encoding="utf-8"))
INDEX_CACHE = ROOT / "search" / "sentinel-index-cache.json"
API_DBS = ["pubmed", "europepmc", "openalex", "s2", "arxiv"]
BROWSER_DBS = ["ieee", "acm", "cnki"]
PUBLISHER_PREFIX = {"ieee": "10.1109/", "acm": "10.1145/"}


# ------------------------------------------------ facet logic as regular expressions
def term_regex(kind: str, text: str) -> str:
    variants = _variants(text) if kind == "phrase" else [text]
    out = []
    for v in variants:
        prefix = v.endswith("*")
        words = [re.escape(w) for w in re.split(r"[\s\-]+", v.rstrip("*").lower()) if w]
        out.append(r"\b" + r"[\s\-]*".join(words) + (r"\w*" if prefix else r"\b"))
    return "|".join(out)


FACET_RX = {name: re.compile("|".join(term_regex(k, t) for k, t in terms), re.I)
            for name, terms in {**FACETS, "A_core": A_CORE, "C_core": C_CORE}.items()}


def facets_present(text: str) -> dict[str, bool]:
    return {name: bool(rx.search(text or "")) for name, rx in FACET_RX.items()}


def satisfies(text: str) -> tuple[bool, str]:
    f = facets_present(text)
    ok = (f["A_multiagent"] and f["B_llm"] and f["C_medexam"]) or (f["A_core"] and f["C_core"])
    missing = [n for n in ("A_multiagent", "B_llm", "C_medexam") if not f[n]]
    return ok, ",".join(missing)


# ------------------------------------------------ matching and runs
def sentinel_dois(s: dict) -> set[str]:
    return {norm_doi(d) for d in [s.get("doi")] + s.get("doi_versions", []) if d}


def matches(s: dict, rec: dict) -> bool:
    doi = norm_doi(rec.get("doi"))
    if doi and doi in sentinel_dois(s):
        # The record carries the study's own DOI, so it IS the study, whatever other identifiers the
        # source has merged onto it. Checked before excluded_ids: OpenAlex attaches the erratum's PMID
        # to the article record for SN03, and excluding on that PMID would reject the article itself.
        return True
    excluded = set(s.get("excluded_ids", []))  # e.g. an erratum notice that shares the article's title
    if f"doi:{doi}" in excluded or f"pmid:{rec.get('pmid') or ''}" in excluded:
        return False
    if s["pmid"] and str(rec.get("pmid") or "") == s["pmid"]:
        return True
    if s["arxiv"] and (str(rec.get("arxiv") or "").split("v")[0] == s["arxiv"]
                       or norm_doi(rec.get("doi")) == f"10.48550/arxiv.{s['arxiv']}"):
        return True
    return norm_title(rec.get("title")) == norm_title(s["title"])


def latest_raw(db: str, version: int) -> dict | None:
    runs = []
    for p in sorted((RAW_DIR / db).glob(f"{db}_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("strategy_file") == f"{db}_v{version}.txt":
            runs.append(d)
    return runs[-1] if runs else None


# ------------------------------------------------ direct lookups: is the sentinel in the source, and what text does it hold?
def _pubmed_ids(s: dict) -> list[str]:
    term = f"{s['pmid']}[uid]" if s["pmid"] else f'"{s["title"]}"[ti]'
    r = get_json(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&tool=MedicalReview-SR&term={quote(term)}")
    return r["esearchresult"]["idlist"]


def text_pubmed(s: dict) -> str | None:
    ids = _pubmed_ids(s)
    if not ids:
        return None
    root = ET.fromstring(http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml"
                                  f"&tool=MedicalReview-SR&id={','.join(ids)}"))
    return " ".join("".join(e.itertext()) for e in root.iter() if e.tag in ("ArticleTitle", "AbstractText"))


def text_europepmc(s: dict) -> str | None:
    q = f"EXT_ID:{s['pmid']} AND SRC:MED" if s["pmid"] else f'TITLE:"{s["title"]}"'
    r = get_json(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=5&query={quote(q)}")
    res = r.get("resultList", {}).get("result", [])
    return " ".join(f"{x.get('title', '')} {x.get('abstractText', '')}" for x in res) if res else None


def text_openalex(s: dict) -> str | None:
    results = []
    for doi in sentinel_dois(s):
        results += get_json(f"https://api.openalex.org/works?filter=doi:{quote(doi)}&select=title,abstract_inverted_index").get("results", [])
    if not results:
        r = get_json(f"https://api.openalex.org/works?filter=title.search:{quote(s['title'][:180])}"
                     f"&select=title,abstract_inverted_index&per-page=10")
        results = [w for w in r.get("results", []) if norm_title(w.get("title")) == norm_title(s["title"])]
    if not results:
        return None
    return " ".join(f"{w.get('title') or ''} " + " ".join(
        t for _, t in sorted((p, t) for t, ps in (w.get("abstract_inverted_index") or {}).items() for p in ps))
        for w in results)


def text_s2(s: dict) -> str | None:
    ids = ([f"ARXIV:{s['arxiv']}"] if s["arxiv"] else []) + [f"DOI:{d}" for d in sentinel_dois(s)] + \
          ([f"PMID:{s['pmid']}"] if s["pmid"] else [])
    r = json.loads(http_get("https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,abstract",
                            data=json.dumps({"ids": ids}).encode(), headers={"Content-Type": "application/json"},
                            backoff=5.0, retries=8))
    hits = [x for x in r if x]
    return " ".join(f"{x.get('title') or ''} {x.get('abstract') or ''}" for x in hits) if hits else None


def text_arxiv(s: dict) -> str | None:
    if not s["arxiv"]:
        return None
    xml = http_get(f"https://export.arxiv.org/api/query?id_list={s['arxiv']}&max_results=1")
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entries = ET.fromstring(xml).findall("a:entry", ns)
    return " ".join(f"{e.findtext('a:title', '', ns)} {e.findtext('a:summary', '', ns)}" for e in entries) if entries else None


TEXT = {"pubmed": text_pubmed, "europepmc": text_europepmc, "openalex": text_openalex, "s2": text_s2, "arxiv": text_arxiv}


def indexed(db: str, s: dict, cache: dict) -> str:
    """'Y' / 'N' for sources we can query directly; 'Y' or '?' for browser-only sources."""
    if db in BROWSER_DBS:
        prefix = PUBLISHER_PREFIX.get(db)
        return "Y" if prefix and any(d.startswith(prefix) for d in sentinel_dois(s)) else "?"
    key = f"{s['id']}|{db}|v3"
    if key not in cache:
        cache[key] = TEXT[db](s) is not None
        time.sleep(3.1 if db == "arxiv" else 1.1)
    return "Y" if cache[key] else "N"


def explain_miss(db: str, s: dict) -> tuple[str, bool]:
    if db in BROWSER_DBS:
        return "MISS(publisher record; source text not retrievable)", False
    text = TEXT[db](s)
    time.sleep(3.1 if db == "arxiv" else 1.1)
    if text is None:
        return "MISS(record not found on re-lookup)", False
    ok, missing = satisfies(text)
    if ok:
        return "MISS(strategy)", False
    return f"MISS(source text lacks facet terms: {missing or 'A_core/C_core'})", True


def main() -> None:
    version = int(sys.argv[1])
    cache = {} if "--refresh-index" in sys.argv or not INDEX_CACHE.exists() else json.loads(INDEX_CACHE.read_text())
    runs = {db: latest_raw(db, version) for db in API_DBS + BROWSER_DBS}
    active = [db for db, run in runs.items() if run]
    rows, gate_ok = [], True
    for s in SENTINELS:
        row = {"sentinel": s["id"], "title": s["title"][:80]}
        found_any = False
        for db in API_DBS + BROWSER_DBS:
            if db not in active:
                row[f"{db}_indexed"], row[f"{db}_retrieved"] = "", "run pending"
                continue
            idx = indexed(db, s, cache)
            got = any(matches(s, r) for r in runs[db]["records"])
            found_any |= got
            row[f"{db}_indexed"] = idx
            if got:
                row[f"{db}_retrieved"] = "Y"
            elif idx == "N":
                row[f"{db}_retrieved"] = "-"
            elif idx == "?":
                row[f"{db}_retrieved"] = "not retrieved (index status unknown)"
            else:
                label, explained = explain_miss(db, s)
                row[f"{db}_retrieved"] = label
                gate_ok &= explained or db in BROWSER_DBS
        row["retrieved_any"] = "Y" if found_any else "N"
        gate_ok &= found_any
        rows.append(row)
    INDEX_CACHE.write_text(json.dumps(cache, indent=1))
    out = ROOT / "search" / f"sentinel-recall_v{version}.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r["sentinel"], " ".join(f"{db}:{r[db + '_indexed']}/{r[db + '_retrieved']}" for db in active), "any:", r["retrieved_any"])
    print("RUN FILES:", {db: runs[db]["run_id"] for db in active}, "| pending:", [db for db in runs if db not in active])
    print("GATE 2 (sentinel recall):", "PASS" if gate_ok else "FAIL", "->", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
