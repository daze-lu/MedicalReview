"""Generate per-database search strategy files from one facet definition (plan §5.1).

The generated files in search/strategies/ are the frozen, executed strategies: each runner reads the QUERY and
QUERY_SUPPL blocks verbatim. Adding synonyms means editing the term lists here, bumping --version and regenerating
(plan §5.4: synonyms may be added, facets may not be removed).

v3 (A-006, after the PRESS review in search/press-review.md):
  - main line A AND B AND C, plus a supplementary line A_core AND C_core (no LLM facet), executed separately and
    merged locally (R2);
  - engines without truncation (OpenAlex, arXiv API) get explicit word forms; a missing form list is an error (R1);
  - arXiv via the API with every term searched in title OR abstract (R3);
  - IEEE and ACM: explicit word forms, upper year 2027 (R3, R4); CNKI: Chinese synonyms and supplementary line;
  - synonym additions R8-R10; duplicate terms removed per engine (R11).
"""
from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path

STRATEGY_DIR = Path(__file__).resolve().parents[1] / "strategies"
DATE_FROM = "2022-01-01"

# Each term: (kind, text). kind: "word" (single token, may end with *),
# "phrase" (exact phrase; a trailing * means singular/plural or prefix variants).
FACETS: dict[str, list[tuple[str, str]]] = {
    "A_multiagent": [
        ("phrase", "multi-agent*"), ("word", "multiagent*"), ("phrase", "multi agent*"),
        ("word", "agentic"), ("phrase", "LLM agent*"), ("phrase", "LLM-based agent*"),
        ("phrase", "agent framework*"), ("word", "debat*"), ("word", "deliberat*"),
        ("word", "collaborat*"), ("word", "cooperat*"), ("phrase", "role-play*"),
        ("phrase", "role play*"), ("phrase", "expert panel*"), ("phrase", "tumor board*"),
        ("phrase", "tumour board*"), ("word", "orchestrat*"), ("word", "consensus"),
        ("phrase", "majority vot*"), ("word", "ensembl*"), ("phrase", "self-consistency"),
        ("word", "critiqu*"), ("phrase", "self-refine*"),
        # v3 (R9)
        ("phrase", "AI agent*"), ("phrase", "multi-LLM*"), ("phrase", "mixture of agents"),
        ("phrase", "mixture-of-agents"), ("phrase", "LLM ensemble*"), ("phrase", "collective intelligence"),
        ("phrase", "wisdom of crowd*"), ("phrase", "wisdom of the crowd"), ("phrase", "society of mind"),
        ("phrase", "multi-persona"),
    ],
    "B_llm": [
        ("phrase", "large language model*"), ("word", "LLM"), ("word", "LLMs"),
        ("phrase", "language model*"), ("phrase", "foundation model*"), ("word", "GPT"),
        ("word", "GPT-4"), ("word", "GPT-4o"), ("word", "GPT-5"), ("word", "ChatGPT"),
        ("word", "Claude"), ("word", "Gemini"), ("word", "PaLM"), ("word", "LLaMA"),
        ("word", "Mistral"), ("word", "Qwen"), ("word", "DeepSeek"), ("word", "Meditron"),
        ("phrase", "instruction-tuned"), ("phrase", "generative AI"),
        # v3 (R10)
        ("phrase", "generative artificial intelligence"),
    ],
    "C_medexam": [
        ("phrase", "medical question answering"), ("phrase", "medical QA"),
        ("phrase", "multiple-choice question*"), ("phrase", "multiple choice question*"),
        ("word", "MCQ"), ("word", "MCQs"), ("phrase", "single best answer"),
        ("phrase", "board exam*"), ("phrase", "licensing exam*"), ("phrase", "licencing exam*"),
        ("phrase", "licensure exam*"), ("word", "USMLE"), ("word", "NBME"), ("word", "MedQA"),
        ("word", "MedMCQA"), ("word", "PubMedQA"), ("word", "MMLU"), ("word", "MedBullets"),
        ("phrase", "clinical vignette*"),
        # v2 additions after sentinel test v1 (SN02, SN05, SN08 described evaluation without exam names):
        ("phrase", "medical benchmark*"), ("phrase", "clinical benchmark*"), ("phrase", "diagnosis benchmark*"),
        ("phrase", "medical knowledge"), ("phrase", "medical task*"), ("phrase", "diagnostic accuracy"),
        ("phrase", "clinical diagnosis"), ("phrase", "medical reasoning"), ("phrase", "clinical reasoning"),
        ("phrase", "medical decision*"), ("phrase", "medical decision-making"), ("phrase", "clinical decision*"),
        ("phrase", "clinical decision-making"), ("phrase", "medical question*"), ("phrase", "clinical question answering"),
        ("phrase", "medical exam*"), ("phrase", "medical licensing"),
        # v3 (R8; a bare "CMB" is deliberately absent: cosmic microwave background)
        ("phrase", "biomedical question answering"), ("phrase", "biomedical QA"), ("phrase", "multiple-choice"),
        ("phrase", "multiple choice"), ("phrase", "exam question*"), ("phrase", "examination question*"),
        ("phrase", "board-style"), ("word", "MCQA"), ("word", "CMExam"), ("phrase", "HEAD-QA"), ("word", "HeadQA"),
        ("word", "MedExQA"), ("word", "MedXpertQA"), ("word", "MMedBench"), ("phrase", "Chinese medical benchmark"),
        ("phrase", "JAMA Clinical Challenge"),
    ],
}
# Supplementary line (R2): agent core terms AND exam/benchmark core terms, without the LLM facet.
A_CORE: list[tuple[str, str]] = [
    ("phrase", "multi-agent*"), ("word", "multiagent*"), ("phrase", "multi agent*"), ("word", "agentic"),
    ("phrase", "AI agent*"), ("phrase", "LLM agent*"), ("phrase", "LLM-based agent*"), ("phrase", "agent framework*"),
]
C_BROAD_EXCLUDED = {"medical knowledge", "medical task*", "diagnostic accuracy", "clinical diagnosis",
                    "medical decision*", "medical decision-making", "clinical decision*", "clinical decision-making"}
# Generic R8 exam terms stay out of C_core: without the LLM facet they pull in general-domain agent papers
# (S2 supplementary line 2,415 with them vs PRESS's tested C_core definition = v2 C minus the generic clinical phrases).
C_GENERIC_R8 = {"multiple-choice", "multiple choice", "exam question*", "examination question*", "board-style", "MCQA"}
C_CORE = [t for t in FACETS["C_medexam"] if t[1] not in C_BROAD_EXCLUDED | C_GENERIC_R8]

# PubMed-only controlled vocabulary (plan §5.1: candidates, checked against scope notes).
PUBMED_MESH = {
    "B_llm": ['"Large Language Models"[Mesh]'],
    "C_medexam": ['"Educational Measurement"[Mesh]', '"Education, Medical"[Mesh]',
                  '"Licensure, Medical"[Mesh]', '"Clinical Competence"[Mesh]'],
}
# Terms absent from PubMed's index (esearch phrasesnotfound); leaving them in only produces warnings (PRESS A3).
PUBMED_SKIP = {"MedExQA", "MedXpertQA", "HEAD-QA", "Chinese medical benchmark", "JAMA Clinical Challenge",
               "society of mind"}

# Engines without truncation (OpenAlex, arXiv API, and IEEE/ACM for safety) get explicit word forms (R1).
WORD_VARIANTS = {
    "multiagent*": ["multiagent", "multiagents"],
    "debat*": ["debate", "debates", "debated", "debating"],
    "deliberat*": ["deliberation", "deliberations", "deliberative", "deliberate", "deliberated", "deliberating"],
    "collaborat*": ["collaboration", "collaborations", "collaborative", "collaboratively", "collaborate",
                    "collaborated", "collaborates", "collaborating", "collaborator", "collaborators"],
    "cooperat*": ["cooperation", "cooperative", "cooperatively", "cooperate", "cooperated", "cooperating"],
    "orchestrat*": ["orchestration", "orchestrate", "orchestrated", "orchestrating", "orchestrator", "orchestrators"],
    "ensembl*": ["ensemble", "ensembles", "ensembling"],
    "critiqu*": ["critique", "critiques", "critiqued", "critiquing"],
}

# CNKI (TKA field, Chinese terms; PRESS §4 additions marked v3).
CNKI_FACETS = {
    "A": ["多智能体", "多代理", "智能体", "辩论", "协作", "合作", "共识", "集成", "多专家", "角色扮演", "编排",
          "多Agent", "多agent", "协同", "投票", "多模型", "会诊", "多学科", "自洽", "自一致"],
    "B": ["大语言模型", "大模型", "语言模型", "LLM", "GPT", "ChatGPT", "DeepSeek", "Qwen", "通义千问", "生成式人工智能",
          "大型语言模型", "文心一言", "ERNIE", "GLM", "ChatGLM", "智谱", "讯飞星火", "百川", "Baichuan", "LLaMA",
          "Kimi", "豆包"],
    "C": ["医学考试", "执业医师", "医师资格", "医学问答", "医疗问答", "选择题", "医学推理", "临床推理", "医学知识",
          "临床决策", "医学基准", "诊断准确", "MedQA", "MedMCQA", "CMExam", "CMB", "USMLE", "医考",
          "题库", "单选题", "试题", "执业药师", "护士执业", "规培", "住院医师规范化培训", "考研", "西医综合",
          "中医执业", "医学评测", "基准测试", "MMLU", "PubMedQA", "CMMLU", "MedBench"],
}
CNKI_A_CORE = ["多智能体", "多代理", "多Agent", "多agent", "智能体"]
CNKI_C_EXCLUDED = {"医学知识", "临床决策", "诊断准确"}


def _variants(phrase: str) -> list[str]:
    """Expand a phrase ending in * for engines without phrase truncation."""
    if not phrase.endswith("*"):
        return [phrase]
    stem = phrase[:-1]
    if stem.endswith("exam"):
        return [stem, stem + "s", stem + "ination", stem + "inations"]
    if stem.endswith("vot"):
        return [stem + "e", stem + "ing"]
    if stem.endswith("refine"):
        return [stem, stem + "ment"]
    if stem.endswith("-play") or stem.endswith(" play"):
        return [stem, stem + "ing"]
    return [stem, stem + "s"]


def _explicit(text: str) -> list[str]:
    if text.endswith("*"):
        if text not in WORD_VARIANTS:
            raise ValueError(f"no truncation in this engine: add explicit variants for {text}")
        return WORD_VARIANTS[text]
    return [text]


def _dedupe(items: list[str]) -> list[str]:
    seen, out = set(), []
    for x in items:
        if x.lower() not in seen:
            seen.add(x.lower())
            out.append(x)
    return out


def pubmed(term: tuple[str, str]) -> list[str]:
    kind, text = term
    if text in PUBMED_SKIP:
        return []
    t = text.replace("-", " ") if kind == "phrase" and "-" in text and not text.startswith("GPT") else text
    return [f'"{t}"[tiab]'] if kind == "phrase" else [f"{t}[tiab]"]


def europepmc(term: tuple[str, str]) -> list[str]:
    kind, text = term
    return [f'"{v}"' for v in _variants(text)] if kind == "phrase" else [text]


def openalex(term: tuple[str, str]) -> list[str]:
    kind, text = term
    return [f'"{v}"' for v in _variants(text)] if kind == "phrase" else _explicit(text)


def s2(term: tuple[str, str]) -> list[str]:
    kind, text = term
    return [f'"{v}"' for v in _variants(text)] if kind == "phrase" else [text]  # S2 bulk supports trailing *


def _quoted_explicit(term: tuple[str, str]) -> list[str]:
    """Phrases (and hyphenated words) quoted, truncated words expanded: for arXiv API, IEEE and ACM."""
    kind, text = term
    if kind == "phrase":
        return [f'"{v}"' for v in _variants(text)]
    return [f'"{v}"' if "-" in v else v for v in _explicit(text)]


def arxiv(term: tuple[str, str]) -> list[str]:
    return [f"ti:{v} OR abs:{v}" for v in _quoted_explicit(term)]


def ieee(term: tuple[str, str]) -> list[str]:
    return [f'"All Metadata":{v}' for v in _quoted_explicit(term)]


def _join(parts: list[str], op: str) -> str:
    return "(" + f" {op} ".join(parts) + ")"


def _facet(terms: list[tuple[str, str]], engine, op: str = "OR") -> str:
    return _join(_dedupe([x for t in terms for x in engine(t)]), op)


def _pubmed_block(terms: list[tuple[str, str]], mesh: list[str]) -> list[str]:
    return _dedupe([x for t in terms for x in pubmed(t)] + mesh)


def build(version: int) -> dict[str, str]:
    today = dt.date.today().isoformat()
    main_terms = list(FACETS.values())
    suppl_terms = [A_CORE, C_CORE]
    out: dict[str, str] = {}

    pm_main = [_pubmed_block(t, PUBMED_MESH.get(f, [])) for f, t in FACETS.items()]
    pm_suppl = [_pubmed_block(t, []) for t in suppl_terms]
    pm_date = f' AND ("{DATE_FROM.replace("-", "/")}"[dp] : "3000"[dp])'
    lines = [f"#{i + 1} {_join(b, 'OR')}" for i, b in enumerate(pm_main + pm_suppl)]
    lines.append("#6 (#1 AND #2 AND #3) OR (#4 AND #5), each line limited by date; the two lines run separately and are merged")
    out["pubmed"] = _render("PubMed (NCBI E-utilities esearch/efetch)", version, today, lines,
                            " AND ".join(_join(b, "OR") for b in pm_main) + pm_date,
                            " AND ".join(_join(b, "OR") for b in pm_suppl) + pm_date,
                            "Fields [tiab]; MeSH terms as listed (main line only); date filter on [dp].")

    ep_date = f" AND FIRST_PDATE:[{DATE_FROM} TO 3000-12-31]"
    out["europepmc"] = _render(
        "Europe PMC (REST search API; includes preprints SRC:PPR)", version, today, [],
        " AND ".join(f"TITLE_ABS:{_facet(t, europepmc)}" for t in main_terms) + ep_date,
        " AND ".join(f"TITLE_ABS:{_facet(t, europepmc)}" for t in suppl_terms) + ep_date,
        "TITLE_ABS field; phrase truncation expanded to variants; date on FIRST_PDATE.")

    out["openalex"] = _render(
        "OpenAlex (works API, filter title_and_abstract.search)", version, today, [],
        " AND ".join(_facet(t, openalex) for t in main_terms), " AND ".join(_facet(t, openalex) for t in suppl_terms),
        f"Filter: title_and_abstract.search:<QUERY>,from_publication_date:{DATE_FROM}. No truncation in OpenAlex: "
        "truncated words are written as explicit word forms (PRESS R1).")

    out["s2"] = _render(
        "Semantic Scholar (graph/v1/paper/search/bulk)", version, today, [],
        " + ".join(_facet(t, s2, "|") for t in main_terms), " + ".join(_facet(t, s2, "|") for t in suppl_terms),
        "Syntax | = OR, + = AND, trailing * = prefix. No year parameter (it drops records without a year, PRESS R5); "
        f"records are kept locally when year is empty or >= {DATE_FROM[:4]}.")

    ax_date = f" AND submittedDate:[{DATE_FROM.replace('-', '')}0000 TO 209912312359]"
    out["arxiv"] = _render(
        "arXiv API (export.arxiv.org/api/query, POST search_query)", version, today, [],
        " AND ".join(_facet(t, arxiv) for t in main_terms) + ax_date,
        " AND ".join(_facet(t, arxiv) for t in suppl_terms) + ax_date,
        "Every term searched in title OR abstract (ti:/abs:), so each facet may match in either field (PRESS R3). "
        "The arXiv API has no working truncation (abs:collaborat* 49 vs abs:collaboration 45,345 on 2026-09-25): "
        "explicit word forms. submittedDate = first-version submission date, checked locally against 'published'.")

    out["ieee"] = _render(
        "IEEE Xplore command search (web app REST endpoint /rest/search, in the built-in browser)", version, today, [],
        " AND ".join(_facet(t, ieee) for t in main_terms), " AND ".join(_facet(t, ieee) for t in suppl_terms),
        "Field \"All Metadata\" (title, abstract, author keywords, IEEE terms, INSPEC terms). Year filter 2022-2027 "
        "(ranges=2022_2027_Year, PRESS R4). Explicit word forms (wildcard behaviour unverified). Split verification "
        "before use: the union of C split halves must equal the full result set (PRESS A6).")

    acm_fields = lambda t: f"(Title:{_facet(t, _quoted_explicit)} OR Abstract:{_facet(t, _quoted_explicit)})"
    out["acm"] = _render(
        "ACM Digital Library (/action/doSearch, expand=all, in the user's Chrome via Claude in Chrome)", version, today,
        [], " AND ".join(acm_fields(t) for t in main_terms), " AND ".join(acm_fields(t) for t in suppl_terms),
        "AllField=<QUERY>&expand=all&AfterMonth=1&AfterYear=2022&BeforeMonth=12&BeforeYear=2027. Each facet in "
        "Title OR Abstract (PRESS R3). Explicit word forms.")

    cn = lambda terms: "(" + "+".join(f"'{t}'" for t in dict.fromkeys(terms)) + ")"  # exact dedupe: case may matter in CNKI
    cnki_c_core = [t for t in CNKI_FACETS["C"] if t not in CNKI_C_EXCLUDED]
    out["cnki"] = _render(
        "CNKI Overseas professional search (oversea.cnki.net, in the built-in browser, not logged in)", version, today,
        [], "TKA=" + "*".join(cn(v) for v in CNKI_FACETS.values()), "TKA=" + cn(CNKI_A_CORE) + "*" + cn(cnki_c_core),
        "TKA = title + keywords + abstract; '+' = OR, '*' = AND; '=' exact-term match. Publication date >= 2022-01-01. "
        "Cross-language search switched off for reproducibility. Main and supplementary lines run separately.")
    return out


def _render(platform: str, version: int, today: str, lines: list[str], query: str, suppl: str, notes: str) -> str:
    header = [
        f"# Platform: {platform}",
        f"# Strategy version: v{version} (generated {today} by search/formal/build_strategies.py)",
        "# Facets: A multi-agent x B LLM x C medical exam QA (plan §5.1), plus supplementary line A_core x C_core "
        "(A-006); date >= 2022-01-01; no language filter.",
        f"# Notes: {notes}",
    ]
    body = [f"# {ln}" for ln in lines]
    return "\n".join(header + body + ["QUERY:", query, "QUERY_SUPPL:", suppl, ""])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", type=int, required=True)
    ap.add_argument("--only", nargs="*", help="generate only these databases")
    args = ap.parse_args()
    STRATEGY_DIR.mkdir(parents=True, exist_ok=True)
    for db, text in build(args.version).items():
        if args.only and db not in args.only:
            continue
        path = STRATEGY_DIR / f"{db}_v{args.version}.txt"
        if path.exists():
            raise SystemExit(f"{path} exists; strategies are immutable once written — bump --version")
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path.relative_to(STRATEGY_DIR.parents[1])} ({len(text)} chars)")


if __name__ == "__main__":
    main()
