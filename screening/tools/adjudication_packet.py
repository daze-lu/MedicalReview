"""Assemble the adjudication packet: what must be decided, with the evidence and the governing rule.

Adjudication has three parts, and only the first needs judgement:
  1. decision disagreements   — one reviewer included, the other excluded
  2. code-only conflicts      — both excluded, different code; A-R5 makes this mechanical
  3. cross-report consistency — A-R13: reports of one study must share an IN1 determination

For each disagreement this writes both reviewers' calls and justifications, the candidate rule(s) from
screening/S3/adjudication_rules_v1.md that bear on it, and pointers to the digest and full text. The
rules were written before the disagreement list was seen, so the packet records which rule applies
rather than inviting a fresh opinion.

Output  screening/S3/adjudication_packet.md    for the adjudicator to work through
        screening/S3/mechanical_fixes.csv      A-R5 code resolutions, no judgement needed

Usage: python3 screening/tools/adjudication_packet.py
"""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S3 = ROOT / "screening" / "S3"
CODE_ORDER = ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8", "X9", "X10"]

# Which pre-registered rule speaks to which kind of disagreement.
RULE_HINTS = [
    (r"self[- ]?consisten|ensemble refinement|self[- ]?refine|own (?:multiple )?(?:CoT )?traces|self[- ]?dialectic",
     "A-R1 单模型自聚合不满足 IN1"),
    (r"patient (?:agent|simulator)|measurement agent|moderator|simulat(?:ed|ion) (?:clinic|encounter|consultation)|supporting role",
     "A-R2 模拟诊室：协同代理只提供信息 → X1"),
    (r"judge[sd]? (?:the )?(?:validity|question)|question generation|item validity",
     "A-R3 裁判对象是题目而非答案 → X1"),
    (r"in[- ]house|self[- ]built|author[- ]written|Script Concordance|competency case|INHOUSE",
     "A-R4 / C-3 自建客观量表 → include + INHOUSE:"),
    (r"baseline|comparator|appendix|Table \d+ reports (?:Debate|ReConcile|MoA|MedAgents|MAD)|only as a",
     "A-R11 多代理仅作对照也满足 IN1（须有可提取数值 + 可识别题目集）"),
    (r"narrative review|position|no experiment|under development|future work|demo",
     "A-R12 无实验 → X7；有实现但只有定性结果 → X5"),
    (r"majority vot|argmax|weighted vot|softmax|arithmetic|non[- ]LLM (?:scorer|aggregat)|reward model|"
     r"process reward|conformal|rerank|probabilistic circuit|Bradley[- ]Terry",
     "C-2 非 LLM 打分器 / 无交互投票 → X1；另起 LLM 评判推理链 → IN1 成立"),
    (r"training data|corpus distillation|knowledge graph|rubric|data generation|memory store",
     "多代理仅用于造训练数据/KG/奖励，测试时单模型 → X1"),
]


def rules_for(text: str) -> list[str]:
    out = [hint for pat, hint in RULE_HINTS if re.search(pat, text, re.I)]
    return out or ["（无自动匹配：按 C-2 判定线逐条核原文，必要时另立 A-R14 起的新规则）"]


def main() -> None:
    merged = list(csv.DictReader((S3 / "S3_merged.csv").open(encoding="utf-8")))
    pool = {json.loads(l)["record_id"]: json.loads(l)
            for l in (S3 / "pool.jsonl").open(encoding="utf-8") if l.strip()}

    dis = [r for r in merged if r["agree"] == "False"]
    codes = [r for r in merged if r["agree"] == "True" and r["include"] == "False"
             and r["RA_code"] != r["RB_code"]]
    pubs = [r for r in merged if not r["pub_status"]]

    # A-R5: both excluded, different code -> take the first applicable in table order
    fixes = []
    for r in codes:
        a, b = r["RA_code"].strip(), r["RB_code"].strip()
        pick = min([a, b], key=lambda c: CODE_ORDER.index(c) if c in CODE_ORDER else 99)
        fixes.append({"record_id": r["record_id"], "RA_code": a, "RB_code": b,
                      "resolved_code": pick, "rule": "A-R5 取表格顺序中第一个成立的码",
                      "RA_just": r["RA_just"][:150], "RB_just": r["RB_just"][:150]})
    with (S3 / "mechanical_fixes.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(fixes[0].keys()) if fixes else
                           ["record_id", "RA_code", "RB_code", "resolved_code", "rule",
                            "RA_just", "RB_just"])
        w.writeheader(); w.writerows(fixes)

    lines = ["# S3 裁定包", "",
             f"**决定分歧 {len(dis)} 条**（需逐条判断）· **仅排除码不同 {len(codes)} 条**（A-R5 机械解决）"
             f" · **pub_status 不一致 {len(pubs)} 条**（A-R7/A-R9 机械解决）", "",
             "裁定规则见 `screening/S3/adjudication_rules_v1.md`，**全部写定于看到本清单之前**。",
             "每条下方的「适用规则」是按双方理由文本自动匹配的候选，须回原文确认后引用。", "",
             "---", ""]
    for n, r in enumerate(dis, 1):
        rid = r["record_id"]
        p = pool.get(rid, {})
        both = r["RA_just"] + " " + r["RB_just"]
        lines += [f"## {n}. {rid}  (batch {r['batch']})", "",
                  f"**题名**：{p.get('title','')[:150]}",
                  f"**发表于**：{p.get('venue','') or 'NR'} · {p.get('year','')}",
                  f"**全文**：`{p.get('text_file','')}` ({p.get('text_chars',0):,} 字符) · "
                  f"**digest**：`{p.get('digest_file','')}`", "",
                  f"- **R-A**：`{r['RA']}` / `{r['RA_code'] or '—'}` — {r['RA_just']}",
                  f"- **R-B**：`{r['RB']}` / `{r['RB_code'] or '—'}` — {r['RB_just']}", "",
                  "**适用规则（候选）**："] + [f"- {h}" for h in rules_for(both)] + ["", "---", ""]
    (S3 / "adjudication_packet.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"决定分歧 {len(dis)} 条 -> adjudication_packet.md")
    print(f"排除码分歧 {len(codes)} 条 -> mechanical_fixes.csv（A-R5 机械解决）")
    print(f"pub_status 不一致 {len(pubs)} 条（A-R7/A-R9 机械解决）")
    if fixes:
        from collections import Counter
        print("  码分歧解决分布:", dict(Counter(f"{f['RA_code']}/{f['RB_code']}->{f['resolved_code']}"
                                              for f in fixes)))


if __name__ == "__main__":
    main()
