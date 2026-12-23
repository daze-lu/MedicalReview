"""Export the ARB (user) review packet as JSON for the ARB console page.

Sets:
  S1  screening/S1/arb_spotcheck_S1.csv  (random 10% of S1 title exclusions; seed 20260925)
  S2  screening/S2/arb_spotcheck_S2.csv  (random 10% of S2 exclusions; seed 20260925; s2_report.py); records
      re-screened in S2b are shown with their S2b decisions and retrieved abstract
  S2b screening/S2b/arb_spotcheck_S2b.csv  (random 10% of the exclusions S2b added; s2_finalize.py)
Each record carries both reviewers' decision, reason code and note, plus the abstract when one is known (S1
reviewers saw titles only; the abstract is shown to the ARB as extra context). Pending protocol decisions are
listed in `items`.

Usage: python3 screening/tools/arb_packet.py <out.json>
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from screen_tools import read_decisions

SCREENING = Path(__file__).resolve().parents[1]
ROOT = SCREENING.parent

ITEMS = [
    {"id": "D-010", "title": "采纳 PRESS 评议的 R1–R11，检索式升级为 v3",
     "detail": "PRESS 评议提出 12 条建议，采纳 R1–R11，不采纳 R12。各项修改只增加检索行或同义词，没有删除分面。v3 由第二轮独立评议核对通过。",
     "files": ["search/press-review.md", "search/press-review-round2.md", "protocol/decision-log.md"]},
    {"id": "D-011", "title": "dev 池先筛，正式池按标识符沿用判定",
     "detail": "S1 在 v3 dev 池（不含 OpenAlex，5,023 条）上先行。正式检索去重后，按 DOI、PMID、arXiv 号、规范化题名沿用已有判定，对不上的另筛。",
     "files": ["protocol/decision-log.md", "screening/tools/carry_over.py"]},
    {"id": "D-012", "title": "S2b 复核范围扩大到所有补到摘要的题名判定记录",
     "detail": "S2 中只凭题名判定、之后补到摘要的 349 条，全部按题名 + 摘要重判，其中包括两位评审都凭题名排除的 103 条。结果：S2b κ = 0.953，放行 51 条；原先凭题名放行的 197 条改为排除，原先排除的 2 条改为放行（R04291、R04446）。S2 最终放行 771 条。",
     "files": ["protocol/decision-log.md", "protocol/execution-log.md（E-025）"]},
    {"id": "R-6.10", "title": "筛选说明 v2 §6.10（摘要为空）的执行口径",
     "detail": "两位评审把\"题名明显无关\"理解得比括号中的举例（新闻、非 LLM 主题）更宽：题名明显是综述、影像问答、非问答任务或非医学应用的，也判了 no。补到摘要的记录已由 S2b 重判；仍无摘要的记录只要任一评审放行就进入 S3。",
     "files": ["screening/reviewer_instructions_v2.md", "protocol/execution-log.md（E-024）"]},
    {"id": "S2-b0304", "title": "S2 第 3–4 批（独立性事故）是否需要重筛",
     "detail": "R-B 的一个代理误执行了 R-A 的脚本，看到了 R-A 这两批的汇总计数（没有看到逐条判定）。这两批 κ = 0.917（n = 200），其余批次 κ = 0.915，看不出影响。",
     "files": ["protocol/failures.md", "screening/S2/S2_stats.json"]},
    {"id": "G0", "title": "确认 codebook v1.0 草案",
     "detail": "25 篇只编结构字段后形成的 codebook 草案，包括 flags、6 个主对比因子、评测组（EG）划分和约定 C-7。确认后冻结并打 tag（门禁③）。",
     "files": ["protocol/codebook_v1.0.md", "gate/G0/g0_summary.json"]},
    {"id": "G1-P4", "title": "G1 的 P4 情景",
     "detail": "P4 处在临界值附近（情景 A 0.16、B 0.20，阈值 0.19）。需要决定：是否接受 MedAgentBoard 日志算作逐题数据可得；或者授权下载约 2 GB 的日志来核实。",
     "files": ["gate/G1_summary.md"]},
    {"id": "OpenAlex-key", "title": "OpenAlex API key（可选）",
     "detail": "没有 key 时，免费额度由同一网络 IP 共用，每天约 100 次检索请求，已安排在 PDT 17:00 重置后自动检索。有免费 key 可以不受这个限制：设为环境变量 OPENALEX_API_KEY 即可，不写入代码。",
     "files": ["protocol/failures.md"]},
]


def pool_index() -> dict[str, dict]:
    idx: dict[str, dict] = {}
    for path in (SCREENING / "S1" / "pool_dev_v3_no_openalex.jsonl", SCREENING / "S2" / "pool.jsonl"):
        for r in map(json.loads, path.open(encoding="utf-8")):
            prev = idx.get(r["record_id"], {})
            idx[r["record_id"]] = {**prev, **{k: v for k, v in r.items() if v}}
    return idx


def reviewer(d: dict) -> dict:
    return {"decision": d["decision"], "code": d.get("reason_code", "") or "", "note": d.get("note", "") or ""}


def s2b_state() -> tuple[dict, dict, dict]:
    """S2b decisions and retrieved abstracts; they replace the title-only S2 view of re-screened records (D-012)."""
    ra, rb = read_decisions(SCREENING / "S2b" / "RA"), read_decisions(SCREENING / "S2b" / "RB")
    abstracts = {r["record_id"]: r for r in map(json.loads, (SCREENING / "S2b" / "pool.jsonl").open(encoding="utf-8"))}
    return ra, rb, abstracts


def records(label: str, stage: str, spot_csv: Path, pool: dict[str, dict], s2b: tuple[dict, dict, dict]) -> list[dict]:
    ra, rb = read_decisions(SCREENING / stage / "RA"), read_decisions(SCREENING / stage / "RB")
    b_ra, b_rb, b_abs = s2b
    out = []
    for row in csv.DictReader(spot_csv.open(encoding="utf-8")):
        i = row["record_id"]
        p = pool.get(i, {})
        rescreened = stage != "S1" and i in b_abs
        abstract = b_abs[i]["abstract"] if rescreened else (p.get("abstract") or "")
        out.append({"set": label, "id": i, "title": p.get("title") or row.get("title", ""),
                    "year": str(p.get("year") or row.get("year", "")), "venue": p.get("venue") or row.get("venue", ""),
                    "sources": p.get("sources", []), "dois": p.get("dois", []),
                    "ra": reviewer(b_ra[i] if rescreened else ra[i]), "rb": reviewer(b_rb[i] if rescreened else rb[i]),
                    "basis": "S2b（补到摘要后重判）" if rescreened else ("题名" if stage == "S1" else "题名 + 摘要"),
                    "abstract_source": b_abs[i]["abstract_source"] if rescreened else "",
                    "abstract": abstract.strip()})
    return out


def main() -> None:
    pool = pool_index()
    s2b = s2b_state()
    packet = {"generated": __import__("datetime").datetime.now().astimezone().isoformat(timespec="minutes"),
              "sets": {"S2": records("S2", "S2", SCREENING / "S2" / "arb_spotcheck_S2.csv", pool, s2b),
                       "S2b": records("S2b", "S2b", SCREENING / "S2b" / "arb_spotcheck_S2b.csv", pool, s2b),
                       "S1": records("S1", "S1", SCREENING / "S1" / "arb_spotcheck_S1.csv", pool, s2b)},
              "items": ITEMS,
              "context": json.loads((SCREENING / "S2" / "S2_stats.json").read_text(encoding="utf-8"))["kappa_overall"]}
    Path(sys.argv[1]).write_text(json.dumps(packet, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print({k: len(v) for k, v in packet["sets"].items()}, "items", len(ITEMS))


if __name__ == "__main__":
    main()
