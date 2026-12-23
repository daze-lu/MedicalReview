"""Build the UNLV EZproxy link list for the S3 records that no open route could reach.

UNLV's library proxies subscription content through EZproxy with Shibboleth SSO:
    https://login.ezproxy.library.unlv.edu/login?url=<target>
A signed-in browser following that link lands on the publisher page with the institution's
access. Nothing here authenticates or downloads: it only writes the links, so that the
retrieval can be done in a signed-in browser and audited afterwards.

Output  screening/S3/unlv_proxy_targets.csv   record_id, priority, publisher, doi, proxy_url, target_filename
        screening/S3/unlv_proxy_links.html    the same list as a clickable page, ★★ first

Usage: python3 screening/tools/make_proxy_list.py
"""
from __future__ import annotations

import csv
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
INDEX, MANIFEST = S3 / "fulltext_index.csv", S3 / "fulltext_manifest_v2.csv"
POOL = ROOT / "search" / "dedup" / "dev_v3_no_openalex" / "unique_records.jsonl"
S2_FINAL = ROOT / "screening" / "S2" / "S2_final.csv"
OUT_CSV, OUT_HTML = S3 / "unlv_proxy_targets.csv", S3 / "unlv_proxy_links.html"

EZPROXY = "https://login.ezproxy.library.unlv.edu/login?url="
MISSING = {"failed", "no_open_route"}
YES = {"yes", "include"}
PREFIX_PUBLISHER = {
    "10.1109": "IEEE", "10.1007": "Springer", "10.1145": "ACM", "10.1016": "Elsevier",
    "10.3390": "MDPI", "10.1093": "Oxford UP", "10.1038": "Nature", "10.1200": "ASCO",
    "10.1177": "SAGE", "10.1002": "Wiley", "10.1101": "Cold Spring Harbor", "10.2196": "JMIR",
    "10.1117": "SPIE", "10.1061": "ASCE", "10.1142": "World Scientific", "10.1080": "Taylor & Francis",
}


def publisher(doi: str) -> str:
    return PREFIX_PUBLISHER.get(doi.split("/")[0], doi.split("/")[0] or "（无 DOI）")


def target_filename(rec: dict) -> str:
    for doi in rec.get("dois") or []:
        if doi:
            return f"DOI_{re.sub(r'[./-]', '_', doi)}.pdf"
    for pmid in rec.get("pmids") or []:
        if pmid:
            return f"PMID_{pmid}.pdf"
    for ax in rec.get("arxivs") or []:
        if ax:
            return f"arXiv_{ax.split('v')[0]}.pdf"
    return ""


def priority(s2: dict | None) -> int:
    if not s2:
        return 0
    return (s2.get("RA", "").lower() in YES) + (s2.get("RB", "").lower() in YES)


def main() -> None:
    index = {r["record_id"]: r for r in csv.DictReader(INDEX.open(encoding="utf-8"))}
    manifest = {r["record_id"]: r for r in csv.DictReader(MANIFEST.open(encoding="utf-8"))}
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in POOL.open(encoding="utf-8") if l.strip()}
    s2 = {r["record_id"]: r for r in csv.DictReader(S2_FINAL.open(encoding="utf-8"))}

    rows = []
    for rid, idx in index.items():
        if idx["status"] not in MISSING:
            continue
        rec = pool.get(rid, {})
        doi = next((d for d in (rec.get("dois") or []) if d), "")
        pmid = next((p for p in (rec.get("pmids") or []) if p), "")
        if doi:
            target = f"https://doi.org/{doi}"
        elif pmid:
            target = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        else:
            target = ""                                  # nothing to proxy: must be found by title
        rows.append({
            "record_id": rid,
            "priority": "*" * priority(s2.get(rid)),
            "publisher": publisher(doi),
            "doi": doi,
            "title": (rec.get("title") or manifest.get(rid, {}).get("title", ""))[:140],
            "proxy_url": (EZPROXY + target) if target else "",
            "target_filename": target_filename(rec),
        })
    rows.sort(key=lambda r: (-len(r["priority"]), r["publisher"], r["record_id"]))

    with OUT_CSV.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_id", "priority", "publisher", "doi", "title",
                                           "proxy_url", "target_filename"])
        w.writeheader()
        w.writerows(rows)

    n_star2 = sum(1 for r in rows if r["priority"] == "**")
    n_nolink = sum(1 for r in rows if not r["proxy_url"])
    parts = ["<!doctype html><meta charset=utf-8><title>UNLV proxy targets</title>",
             "<style>body{font:14px/1.5 -apple-system,sans-serif;margin:2rem;max-width:1100px}"
             "table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ddd;padding:6px 8px;"
             "text-align:left;vertical-align:top}th{background:#f4f4f4;position:sticky;top:0}"
             "code{font-size:12px;background:#f4f4f4;padding:1px 4px}.p2{background:#fff8e1}</style>",
             f"<h1>UNLV EZproxy 取全文清单</h1><p>共 {len(rows)} 条，其中两位评审都判 yes 的 "
             f"<b>{n_star2}</b> 条（黄底，优先）。<b>{n_nolink}</b> 条无 DOI/PMID，只能按题名在图书馆检索。</p>",
             "<p>点链接 → 经 UNLV SSO 登录后到出版商页面 → 下载 PDF → 按最后一列的文件名存到 "
             "<code>documents/</code> → 跑 <code>python3 screening/tools/claim_manual.py</code>。</p>",
             "<table><tr><th>优先</th><th>ID</th><th>出版商</th><th>题名</th><th>链接</th><th>存成</th></tr>"]
    for r in rows:
        link = (f'<a href="{html.escape(r["proxy_url"])}" target="_blank">经代理打开</a>'
                if r["proxy_url"] else "<i>按题名检索</i>")
        parts.append(f'<tr class="{"p2" if r["priority"] == "**" else ""}">'
                     f'<td>{r["priority"] or ""}</td><td><code>{r["record_id"]}</code></td>'
                     f'<td>{html.escape(r["publisher"])}</td><td>{html.escape(r["title"])}</td>'
                     f'<td>{link}</td><td><code>{html.escape(r["target_filename"])}</code></td></tr>')
    parts.append("</table>")
    OUT_HTML.write_text("\n".join(parts), encoding="utf-8")

    print(f"{len(rows)} 条 -> {OUT_CSV.relative_to(ROOT)}")
    print(f"               {OUT_HTML.relative_to(ROOT)}")
    print(f"  ★★ {n_star2} 条；无 DOI/PMID 无法代理的 {n_nolink} 条")
    by_pub: dict[str, int] = {}
    for r in rows:
        by_pub[r["publisher"]] = by_pub.get(r["publisher"], 0) + 1
    print("  按出版商:", dict(sorted(by_pub.items(), key=lambda kv: -kv[1])[:10]))


if __name__ == "__main__":
    main()
