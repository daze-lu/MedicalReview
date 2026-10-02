# -*- coding: utf-8 -*-
"""Build documents_s3.md: the register of the 771 S3 full-text records.

Partitioned by acquisition status, because that is the actionable axis: parts 3 and 4 are the
list the researcher has to fetch by hand. Publication venue is shown on every entry so that
published / preprint status stays visible.

Inputs  screening/S3/fulltext_manifest.csv              the 771 approved records and their routes
        screening/S3/fulltext_index.csv                 what fetch_documents.py achieved for each
        search/dedup/<pool>/unique_records.jsonl        title, abstract, venue, identifiers
        screening/S2/S2_final.csv                       the two reviewers' abstract-stage decisions
Output  documents_s3.md

Usage: python3 screening/tools/make_s3_register.py [pool_tag]        (default: dev_v3_no_openalex)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "documents_s3.md"
MAX_DESC_CHARS = 260
TITLE_COL_CHARS = 62
VENUE_COL_CHARS = 34

BENCHES = ["MedQA", "MedMCQA", "MMLU", "PubMedQA", "USMLE", "MedBullets", "CMExam",
           "MedXpertQA", "MedExQA", "NBME", "HeadQA", "CMB"]
TAGMAP = [
    (r"multi-?\s?agent|multi-?LLM|multi-?expert", "#multi-agent"),
    (r"debate|argument|adversarial", "#debate"),
    (r"role[- ]?play|persona|specialist|expert panel|MDT|multidisciplinary", "#role-play"),
    (r"retrieval|RAG|knowledge graph", "#rag"),
    (r"\btool|function call", "#tools"),
    (r"ensemble|majority vot|aggregat|mixture of agents", "#ensemble"),
    (r"cost|efficien|budget|token|latency|compute|pareto", "#cost"),
    (r"router|routing|adaptive|dynamic", "#adaptive"),
    (r"verif|critic|refine|self-correct", "#verify"),
    (r"benchmark|evaluat", "#benchmark"),
    (r"survey|scoping review|systematic review", "#survey"),
    (r"diagnos", "#diagnosis"),
    (r"small language model|\bSLM\b|7B|8B|open-?weight", "#small-model"),
    (r"hallucinat|safety|risk|bias", "#safety"),
    (r"difficult|complexity", "#difficulty"),
]
PREPRINT_VENUE = re.compile(r"arxiv|medrxiv|biorxiv|research square|ssrn|preprint", re.I)


def tags(text: str, venue: str) -> list[str]:
    out = {k for p, k in TAGMAP if re.search(p, text, re.I)}
    out |= {"#" + b.lower() for b in BENCHES if re.search(b, text, re.I)}
    if not venue or PREPRINT_VENUE.search(venue):
        out.add("#preprint")
    return sorted(out)


def describe(abstract: str, sentences: int = 2) -> str:
    """First one or two sentences of the abstract, capped so the register stays readable."""
    clean = re.sub(r"<[^>]{1,40}>", " ", abstract or "")       # Europe PMC embeds <h4>Background</h4> etc.
    parts = re.split(r"(?<=[.!?])\s+", clean.strip())
    out: list[str] = []
    for part in parts[:sentences]:
        if out and sum(len(x) for x in out) + len(part) > MAX_DESC_CHARS:
            break
        out.append(part)
    text = " ".join(out).strip()
    return re.sub(r"\s+", " ", text) or "（该来源未提供摘要，需读全文后补写）"


def load_pool(tag: str) -> dict[str, dict]:
    path = ROOT / "search" / "dedup" / tag / "unique_records.jsonl"
    if not path.exists():
        raise SystemExit(f"dedup pool not found: {path}")
    out = {}
    for line in path.open(encoding="utf-8"):
        if line.strip():
            rec = json.loads(line)
            out[rec["record_id"]] = rec
    return out


def load_csv(path: Path, key: str) -> dict[str, dict]:
    if not path.exists():
        return {}
    return {r[key]: r for r in csv.DictReader(path.open(encoding="utf-8"))}


def venue_of(rec: dict) -> str:
    """The cleanest venue string available: dedup merges several spellings, some truncated."""
    cands = [rec.get("venue") or ""] + list(rec.get("venues") or [])
    good = [v for v in cands if v and not v.startswith(".") and len(v) > 3]
    return max(good, key=len) if good else ""


def best_link(rec: dict, manifest_row: dict) -> str:
    """A link the reader can actually open, preferring the version of record."""
    if rec.get("dois"):
        return f"https://doi.org/{rec['dois'][0]}"
    if rec.get("pmids"):
        return f"https://pubmed.ncbi.nlm.nih.gov/{rec['pmids'][0]}/"
    if rec.get("arxivs"):
        return f"https://arxiv.org/abs/{rec['arxivs'][0]}"
    return manifest_row.get("url", "") or "（无可用链接，需按题名检索）"


def partition(idx_row: dict | None) -> str:
    if idx_row is None:
        return "pending"
    status, file = idx_row["status"], idx_row["file"]
    if status in ("downloaded", "already_present", "manual"):
        return "text_only" if file.endswith(".xml") else "pdf"
    return "to_fetch" if status == "no_open_route" else "failed"


def suggested_filename(rec: dict) -> str:
    """The name a hand-downloaded PDF must have for claim_manual.py to pick it up."""
    for doi in rec.get("dois") or []:
        if doi:
            return f"documents/DOI_{re.sub(r'[./-]', '_', doi)}.pdf"
    for pmid in rec.get("pmids") or []:
        if pmid:
            return f"documents/PMID_{pmid}.pdf"
    for ax in rec.get("arxivs") or []:
        if ax:
            return f"documents/arXiv_{ax.split('v')[0]}.pdf"
    return "（无标识符，请按题名命名并在 fulltext_index.csv 手工登记）"


def priority(s2: dict | None) -> str:
    """Mark records both reviewers wanted: these matter most when fetching by hand."""
    if not s2:
        return ""
    yes = {"yes", "include"}
    if s2.get("RA", "").lower() in yes and s2.get("RB", "").lower() in yes:
        return " ★★"
    if s2.get("RA", "").lower() in yes or s2.get("RB", "").lower() in yes:
        return " ★"
    return ""


def entry(n: int, rec: dict, row: dict, idx_row: dict | None, s2: dict | None) -> list[str]:
    venue = venue_of(rec)
    title = (rec.get("title") or row["title"]).rstrip(".")
    tg = tags(f"{title} {rec.get('abstract', '')}", venue)
    ids = " · ".join(filter(None, [
        f"**DOI** {rec['dois'][0]}" if rec.get("dois") else "",
        f"**PMID** {rec['pmids'][0]}" if rec.get("pmids") else "",
        f"**arXiv** {rec['arxivs'][0]}" if rec.get("arxivs") else "",
    ]))
    lines = [f"### S{n}. {title}{priority(s2)}", "",
             f"- **ID** `{row['record_id']}` · **年份** {rec.get('year') or row['year']} · "
             f"**发表于** {venue or 'NR'}" + (f" · {ids}" if ids else "")]
    if idx_row and idx_row["file"]:
        files = f"- **文件** `{idx_row['file']}`"
        if idx_row["text_file"]:
            files += f" · **文本** `{idx_row['text_file']}`"
        lines.append(files)
    else:
        lines.append(f"- **文件** 尚未获取 · 下载后存为 `{suggested_filename(rec)}`，"
                     f"再跑 `python3 screening/tools/claim_manual.py` 认领")
    lines += [f"- **链接** {best_link(rec, row)}",
              f"- **内容** {describe(rec.get('abstract', ''))}",
              f"- **tags** {' '.join(tg)}", ""]
    return lines


def quick_table(items: list[tuple[int, dict, dict]]) -> list[str]:
    out = ["| # | ID | 发表于 | tags | 标题 |", "|---|---|---|---|---|"]
    for n, rec, row in items:
        venue = venue_of(rec)[:VENUE_COL_CHARS]
        title = (rec.get("title") or row["title"]).rstrip(".")[:TITLE_COL_CHARS]
        tg = " ".join(tags(f"{title} {rec.get('abstract', '')}", venue))
        out.append(f"| {n} | `{row['record_id']}` | {venue} | {tg} | {title} |")
    return out + [""]


PARTS = [
    ("pdf", "Part 1 · 已获取 PDF",
     "可直接读全文。PDF 在 `documents/`，纯文本在 `extraction/text/`（供 `find_tables.py` 定位结果表）。"),
    ("text_only", "Part 2 · 已获取全文文本（PMC XML，无 PDF）",
     "出版商 PDF 拦截程序化下载，但 Europe PMC 提供全文 XML。XML 与文本都在 `documents/fulltext_pmc/`，"
     "足够做全文筛选与数据提取。**如需排版 PDF 请手动下载。**"),
    ("to_fetch", "Part 3 · 无开放获取途径 · 需手动下载",
     "**这一部分要你用机构权限手动获取。** 下载后按 `documents/` 既有命名规则存放"
     "（`PMID_<pmid>.pdf` / `DOI_<doi 以 _ 代替 . / ->.pdf`），再跑一次 "
     "`python3 screening/tools/fetch_documents.py` 让索引认领它们。"
     "`★★` = 两位评审都判 yes，`★` = 一位判 yes —— **优先取这些**。"),
    ("failed", "Part 4 · 有开放途径但下载失败 · 可重试",
     "链接存在但抓取未成功（403、超时、返回非 PDF 等）。失败原因逐条记在 "
     "`screening/S3/retrieval_log.csv`。多数可用外部浏览器手动打开链接下载。"),
    ("pending", "Part 5 · 尚未处理",
     "索引里还没有这些记录 —— 下载脚本未跑完。重跑 `fetch_documents.py` 即可。"),
]


def main() -> None:
    pool_tag = sys.argv[1] if len(sys.argv) > 1 else "dev_v3_no_openalex"
    pool = load_pool(pool_tag)
    manifest = load_csv(ROOT / "screening" / "S3" / "fulltext_manifest.csv", "record_id")
    index = load_csv(ROOT / "screening" / "S3" / "fulltext_index.csv", "record_id")
    s2 = load_csv(ROOT / "screening" / "S2" / "S2_final.csv", "record_id")
    if not manifest:
        raise SystemExit("fulltext_manifest.csv is empty or missing")

    buckets: dict[str, list] = {key: [] for key, _, _ in PARTS}
    for rid, row in manifest.items():
        buckets[partition(index.get(rid))].append((pool.get(rid, {}), row, index.get(rid), s2.get(rid)))
    for key in buckets:                                    # ★★ first, then by year descending
        buckets[key].sort(key=lambda t: (-len(priority(t[3])), -int(t[1]["year"] or 0),
                                         t[1]["record_id"]))

    head = ["# S3 全文登记表 documents_s3.md", "",
            "由 `screening/tools/make_s3_register.py` 生成。登记 **S3 阶段 771 条待全文筛选记录**的全文获取情况。",
            "",
            "> 这份表只覆盖正式流程（B 线）的 771 条。试点阶段（A 线）另外下载的 202 篇见 `documents.md`。",
            "> 两者的 PDF 都放在 `documents/`，但证据地位不同 —— 见 `design/steps.md` §0.1。", "",
            "| 分区 | 内容 | 数量 |", "|---|---|---|"]
    for key, title, _ in PARTS:
        if buckets[key]:
            head.append(f"| **{title.split(' · ')[0]}** | {title.split(' · ', 1)[1]} | **{len(buckets[key])}** |")
    head += ["",
             "**tag**：" + " ".join(f"`{k}`" for _, k in TAGMAP) + " `#preprint` + 基准名。"
             "`grep -n \"#cost\" documents_s3.md` 可定位。",
             "", "**★ 标记**：`★★` 两位评审都判 yes，`★` 一位判 yes（S2 摘要阶段）。", "", "---", ""]

    body: list[str] = []
    n = 0
    for key, title, note in PARTS:
        items = buckets[key]
        if not items:
            continue
        body += [f"## {title}", "", f"> {note}", ""]
        numbered = []
        for rec, row, idx_row, s2row in items:
            n += 1
            numbered.append((n, rec, row))
        body += quick_table(numbered)
        for (num, rec, row), (_, _, idx_row, s2row) in zip(numbered, items):
            body += entry(num, rec, row, idx_row, s2row)
        body.append("---")
        body.append("")

    OUT.write_text("\n".join(head + body), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(head + body)} lines")
    for key, title, _ in PARTS:
        if buckets[key]:
            print(f"  {title.split(' · ')[0]:<8} {len(buckets[key]):>4}")


if __name__ == "__main__":
    main()
