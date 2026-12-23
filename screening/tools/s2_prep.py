"""Prepare stage S2 (title + abstract screening): records advancing from S1, missing abstracts filled, batches written.

Abstracts missing from the merged record are looked up by identifier: PubMed by PMID, the arXiv API by arXiv ID, and
DOIs through search/formal/enrich.py (OpenAlex, then Crossref, then Semantic Scholar). Each filled abstract keeps its
provenance in `abstract_source`. Records still without an abstract (typically CNKI, some IEEE/ACM items) are listed
in missing_abstracts.jsonl for retrieval from the publisher page; S2 reviewers decide those on the title (v2 §6.10).

Usage: python3 screening/tools/s2_prep.py <pool.jsonl> <s1_merged.csv> <out_dir> [batch_size]
"""
from __future__ import annotations

import csv
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "search" / "formal"))
from enrich import arxiv_by_ids, dois_to_records  # noqa: E402
from common import http_get  # noqa: E402
from runners import _parse_pubmed_xml  # noqa: E402


def pubmed_abstracts(pmids: list[str]) -> dict[str, str]:
    out = {}
    for k in range(0, len(pmids), 200):
        chunk = pmids[k:k + 200]
        xml = http_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml"
                       f"&tool=MedicalReview-SR&id={','.join(chunk)}")
        out.update({r["pmid"]: r["abstract"] for r in _parse_pubmed_xml(xml) if r["abstract"]})
        time.sleep(0.4)
    return out


def fill_abstracts(recs: list[dict]) -> None:
    missing = [r for r in recs if not r.get("abstract")]
    pm = pubmed_abstracts(sorted({p for r in missing for p in r.get("pmids", [])}))
    ax = arxiv_by_ids(sorted({a.split("v")[0] for r in missing for a in r.get("arxivs", [])}))
    dx = dois_to_records(sorted({d for r in missing for d in r.get("dois", [])}))
    for r in missing:
        for source, found in (("pubmed", next((pm[p] for p in r.get("pmids", []) if p in pm), "")),
                              ("arxiv", next((ax[a.split("v")[0]]["abstract"] for a in r.get("arxivs", [])
                                              if ax.get(a.split("v")[0], {}).get("abstract")), "")),
                              ("doi_lookup", next((dx[d]["abstract"] for d in r.get("dois", [])
                                                   if dx.get(d, {}).get("abstract")), ""))):
            if found:
                r["abstract"], r["abstract_source"] = found, source
                break


def main() -> None:
    pool, merged, out_dir = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    size = int(sys.argv[4]) if len(sys.argv) > 4 else 100
    advance = {r["record_id"] for r in csv.DictReader(merged.open(encoding="utf-8")) if r["advance"] == "True"}
    recs = [json.loads(l) for l in pool.open(encoding="utf-8")]
    recs = [r for r in recs if r["record_id"] in advance]
    for r in recs:
        r.setdefault("abstract_source", "search record" if r.get("abstract") else "")
    fill_abstracts(recs)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "batches").mkdir(exist_ok=True)
    with (out_dir / "pool.jsonl").open("w", encoding="utf-8") as fh:
        for r in recs:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (out_dir / "missing_abstracts.jsonl").open("w", encoding="utf-8") as fh:
        for r in recs:
            if not r.get("abstract"):
                fh.write(json.dumps({k: r.get(k) for k in ("record_id", "title", "sources", "dois", "year", "venue")},
                                    ensure_ascii=False) + "\n")
    fields = ["record_id", "title", "year", "venue", "abstract"]
    for k in range(0, len(recs), size):
        with (out_dir / "batches" / f"S2_batch_{k // size + 1:02d}.jsonl").open("w", encoding="utf-8") as fh:
            for r in recs[k:k + size]:
                fh.write(json.dumps({f: r.get(f, "") for f in fields}, ensure_ascii=False) + "\n")
    print(json.dumps({"advancing": len(advance), "in_pool": len(recs),
                      "with_abstract": sum(bool(r.get("abstract")) for r in recs),
                      "filled_now": sum(r.get("abstract_source") not in ("", "search record") for r in recs),
                      "batches": (len(recs) + size - 1) // size}))


if __name__ == "__main__":
    main()
