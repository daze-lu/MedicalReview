#!/usr/bin/env python3
"""Reader-facing layout of Supplementary Note 1 and plain-language labels for the supplementary tables (npj only).

Note 1 prints the search terms once, by concept, and the way each database received them, instead of the raw
strategy files. check_queries() rebuilds every executed query from the printed terms and rules and stops the
build if one character differs from the strategy file, so the tables stay a complete record of the searches.
The exact query strings are written to supplementary_search_queries.txt (Supplementary Data 1).

Labels never guess: a code without an entry stops the build.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "search" / "formal"))
import build_strategies as bs  # noqa: E402  (term lists and per-database syntax of the executed strategies)

QUERY_FILE = "supplementary_search_queries.txt"


def esc(s: str) -> str:
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\^{}")):
        s = s.replace(a, b)
    return s


# ---------------------------------------------------------------- queries: rebuild and compare
def _trunc(term: tuple[str, str]) -> str:
    return f'"{term[1]}"' if term[0] == "phrase" else term[1]


def _cochrane(term: tuple[str, str]) -> str:
    kind, text = term
    if kind == "phrase" and text.endswith("*"):
        return "(" + " NEXT ".join(re.split(r"[ -]", text)) + ")"
    return f'"{text}"' if kind == "phrase" else text


def _or(terms, engine) -> str:
    return "(" + " OR ".join(bs._dedupe([engine(t) for t in terms])) + ")"


def _later_sources() -> dict[str, tuple[str, str]]:
    """Main and supplementary query of the four sources searched on 6 December 2026."""
    a, b, c = bs.FACETS.values()
    ac, cc = bs.A_CORE, bs.C_CORE
    f = ":ti,ab,kw"
    out = {}
    e_b = f"({_or(b, _trunc)}{f} OR 'large language model'/exp)"
    yr = " AND [2022-2027]/py"
    out["embase"] = (f"{_or(a, _trunc)}{f} AND {e_b} AND {_or(c, _trunc)}{f}{yr}",
                     f"{_or(ac, _trunc)}{f} AND {_or(cc, _trunc)}{f}{yr}")
    for key, pre, date in (("scopus", "TITLE-ABS-KEY", " AND PUBYEAR > 2021"), ("wos", "TS=", " AND PY=(2022-2027)")):
        out[key] = tuple(" AND ".join(pre + _or(t, _trunc) for t in ts) + date for ts in ((a, b, c), (ac, cc)))
    out["cochrane"] = tuple("(" + " AND ".join(_or(t, _cochrane) + f for t in ts) + ")" for ts in ((a, b, c), (ac, cc)))
    return out


def _file_queries(path: Path) -> tuple[str, str]:
    m = re.search(r"^QUERY(?:_MAIN)?:\n(.+)\nQUERY_SUPPL:\n(.+)$", path.read_text(encoding="utf-8").strip(), re.M)
    if not m:
        raise SystemExit(f"Supplementary Note 1: no query found in {path}")
    return m.group(1).strip(), m.group(2).strip()


def check_queries(strategies: list[tuple[str, str, str]]) -> dict[str, tuple[str, str]]:
    """Every executed query must follow, character by character, from the printed terms and rules."""
    built = {}
    for key, text in bs.build(3).items():
        m = re.search(r"^QUERY:\n(.+)\nQUERY_SUPPL:\n(.+)$", text.strip(), re.M)
        built[key] = (m.group(1).strip(), m.group(2).strip())
    built.update(_later_sources())
    out = {}
    for label, path, _ in strategies:
        key = Path(path).name.split("_")[0]
        got = _file_queries(ROOT / path)
        for name, g, w in zip(("main", "supplementary"), got, built[key]):
            if g != w:
                i = next((k for k, (x, y) in enumerate(zip(g, w)) if x != y), min(len(g), len(w)))
                raise SystemExit(f"Supplementary Note 1: {label} {name} query differs from the printed terms at "
                                 f"character {i}: file ...{g[max(0, i - 40):i + 60]!r}, terms ...{w[max(0, i - 40):i + 60]!r}")
        out[label] = got
    return out


def write_query_file(strategies, queries) -> None:
    lines = ["Supplementary Data 1. Search queries exactly as run", "",
             "Main and supplementary query of every database, in the order run. Fields, limits and settings that",
             "are not part of the query string are in Supplementary Note 1.", ""]
    for label, _, date in strategies:
        m, s = queries[label]
        lines += [f"{label} (run {date})", "", "Main query:", m, "", "Supplementary query:", s, "", ""]
    (HERE / QUERY_FILE).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- terms by concept
GROUPS = {
    "A_multiagent": [
        ("Agents", ["multi-agent*", "multiagent*", "multi agent*", "agentic", "AI agent*", "LLM agent*",
                    "LLM-based agent*", "agent framework*", "multi-LLM*", "multi-persona"]),
        ("Interaction", ["debat*", "deliberat*", "collaborat*", "cooperat*", "critiqu*", "role-play*", "role play*",
                         "expert panel*", "tumor board*", "tumour board*", "orchestrat*", "society of mind"]),
        ("Combining answers", ["consensus", "majority vot*", "ensembl*", "LLM ensemble*", "self-consistency",
                               "self-refine*", "mixture of agents", "mixture-of-agents", "collective intelligence",
                               "wisdom of crowd*", "wisdom of the crowd"])],
    "B_llm": [
        ("General terms", ["large language model*", "LLM", "LLMs", "language model*", "foundation model*",
                           "instruction-tuned", "generative AI", "generative artificial intelligence"]),
        ("Model names", ["GPT", "GPT-4", "GPT-4o", "GPT-5", "ChatGPT", "Claude", "Gemini", "PaLM", "LLaMA",
                         "Mistral", "Qwen", "DeepSeek", "Meditron"])],
    "C_medexam": [
        ("Question answering", ["medical question answering", "medical QA", "clinical question answering",
                                "biomedical question answering", "biomedical QA", "medical question*"]),
        ("Question format", ["multiple-choice question*", "multiple choice question*", "MCQ", "MCQs",
                             "single best answer", "clinical vignette*", "multiple-choice", "multiple choice", "MCQA",
                             "exam question*", "examination question*", "board-style"]),
        ("Examinations", ["board exam*", "licensing exam*", "licencing exam*", "licensure exam*", "medical exam*",
                          "medical licensing", "USMLE", "NBME"]),
        ("Benchmarks", ["MedQA", "MedMCQA", "PubMedQA", "MMLU", "MedBullets", "CMExam", "HEAD-QA", "HeadQA",
                        "MedExQA", "MedXpertQA", "MMedBench", "Chinese medical benchmark", "JAMA Clinical Challenge",
                        "medical benchmark*", "clinical benchmark*", "diagnosis benchmark*"]),
        ("Reasoning and decisions", ["medical reasoning", "clinical reasoning", "medical knowledge", "medical task*",
                                     "diagnostic accuracy", "clinical diagnosis", "medical decision*",
                                     "medical decision-making", "clinical decision*", "clinical decision-making"])],
}
CONCEPT = {"A_multiagent": "A. Multi-agent collaboration", "B_llm": "B. Large language models",
           "C_medexam": "C. Medical examination questions"}

CNKI_GLOSS = {  # translations of the Chinese terms (Latin-script terms are not translated)
    "多智能体": "multi-agent", "多代理": "multi-agent (variant)", "智能体": "agent", "辩论": "debate", "协作": "collaboration",
    "合作": "cooperation", "共识": "consensus", "集成": "ensemble", "多专家": "multi-expert", "角色扮演": "role play",
    "编排": "orchestration", "多Agent": "multi-agent (mixed script)", "多agent": "multi-agent (mixed script)",
    "协同": "coordination", "投票": "voting", "多模型": "multi-model", "会诊": "consultation", "多学科": "multidisciplinary",
    "自洽": "self-consistent", "自一致": "self-consistency", "大语言模型": "large language model", "大模型": "large model",
    "语言模型": "language model", "通义千问": "Tongyi Qianwen (Qwen)", "生成式人工智能": "generative artificial intelligence",
    "大型语言模型": "large-scale language model", "文心一言": "ERNIE Bot", "智谱": "Zhipu", "讯飞星火": "iFlytek Spark",
    "百川": "Baichuan", "豆包": "Doubao", "医学考试": "medical examination", "执业医师": "licensed physician",
    "医师资格": "physician qualification", "医学问答": "medical question answering", "医疗问答": "healthcare question answering",
    "选择题": "multiple-choice question", "医学推理": "medical reasoning", "临床推理": "clinical reasoning",
    "医学知识": "medical knowledge", "临床决策": "clinical decision", "医学基准": "medical benchmark",
    "诊断准确": "diagnostic accuracy", "医考": "medical examination (short form)", "题库": "question bank",
    "单选题": "single-choice question", "试题": "examination question", "执业药师": "licensed pharmacist",
    "护士执业": "nurse licensing", "规培": "residency training (short form)", "住院医师规范化培训": "standardized residency training",
    "考研": "postgraduate entrance examination", "西医综合": "comprehensive Western medicine (examination)",
    "中医执业": "traditional Chinese medicine licensing", "医学评测": "medical evaluation", "基准测试": "benchmark test"}


def _terms(facet: str) -> list[tuple[str, str]]:
    """(group, typeset terms); a dagger marks the terms that the supplementary query does not use."""
    all_terms = [t[1] for t in bs.FACETS[facet]]
    listed = [t for _, ts in GROUPS[facet] for t in ts]
    if sorted(listed) != sorted(all_terms):
        raise SystemExit(f"Supplementary Note 1: terms of {facet} not grouped exactly once: "
                         f"{sorted(set(listed) ^ set(all_terms))}")
    core = {"A_multiagent": {t[1] for t in bs.A_CORE}, "B_llm": set(), "C_medexam": {t[1] for t in bs.C_CORE}}[facet]
    if not core <= set(all_terms):
        raise SystemExit(f"Supplementary Note 1: supplementary terms of {facet} are not a subset of the main terms")
    return [(g, "; ".join((rf"\textbf{{{esc(t)}}}" if t in core else esc(t)) for t in ts)) for g, ts in GROUPS[facet]]


DATABASES = {  # label: (fields searched, how the terms were entered, date limit, records macro)
    "PubMed": ("Title and abstract; MeSH", "Truncated; hyphens as spaces; MeSH headings added", "Publication date from 1 January 2022", r"\SrcPubMed"),
    "Europe PMC": ("Title and abstract; preprints included", "Words truncated; phrases as word forms", "First publication from 1 January 2022", r"\SrcEuropePmc"),
    "arXiv": ("Title or abstract, each term in both", "Word forms", "First version submitted from 1 January 2022", r"\SrcArxiv"),
    "Semantic Scholar": ("Title and abstract (bulk search)", "Words truncated; phrases as word forms", "None in the search; records from 2022 or without a year kept", r"\SrcSemanticScholar"),
    "IEEE Xplore": ("All metadata: title, abstract, author keywords, index terms", "Word forms", "2022 to 2027", r"\SrcIeee"),
    "ACM Digital Library": ("Title or abstract, each concept in either", "Word forms", "January 2022 to December 2027", r"\SrcAcm"),
    "CNKI": ("Title, keywords and abstract", "Chinese terms, exact match", "Publication date from 1 January 2022", r"\SrcCnki"),
    "OpenAlex": ("Title and abstract", "Word forms", "Publication date from 1 January 2022", r"\SrcOpenAlex"),
    "Embase": ("Title, abstract and keywords; Emtree", "Truncated; Emtree heading added", "2022 to 2027", r"\SuppEmbaseExported"),
    "Scopus": ("Title, abstract and keywords", "Truncated", "After 2021", r"\SuppScopusExported"),
    "Web of Science Core Collection": ("Topic: title, abstract, author keywords, Keywords Plus", "Truncated", "2022 to 2027", r"\SuppWosExported"),
    "Cochrane CENTRAL": ("Title, abstract and keywords", "Truncated, with adjacent words (NEXT)", "None", r"\SuppCochraneHits"),
}


def note_search(strategies, macros: set[str]) -> list[str]:
    queries = check_queries(strategies)
    write_query_file(strategies, queries)
    if [s[0] for s in strategies] != list(DATABASES):
        raise SystemExit("Supplementary Note 1: DATABASES and STRATEGIES list different databases")
    out = [r"\section*{Supplementary Note 1. Search strategies}",
           r"\emergencystretch=3em We searched twelve databases with one strategy, adapted to the syntax of each. The "
           "strategy combines three concepts: multi-agent collaboration (A), large language models (B), and medical "
           "examination questions (C). Two queries were run in every database and their results combined:",
           r"\begin{itemize}\setlength{\itemsep}{0pt}",
           r"\item \textbf{Main query:} A \textsc{and} B \textsc{and} C.",
           r"\item \textbf{Supplementary query:} the core terms of A \textsc{and} the core terms of C, without B, to find "
           "studies whose title and abstract do not name a language model.",
           r"\end{itemize}",
           "Terms within a concept were joined with \\textsc{or}. No limit was set on language or document type, and no "
           "published search filter was used. The exact queries are in Supplementary Data 1; a script "
           "confirmed that the terms and rules below reproduce each of them.",
           "",
           r"\subsection*{Databases}",
           r"\begingroup\small\setlength{\tabcolsep}{4pt}",
           r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{2.7cm}>{\raggedright\arraybackslash}p{4.3cm}"
           r">{\raggedright\arraybackslash}p{4.1cm}>{\raggedright\arraybackslash}p{3.3cm}r@{}}", r"\toprule",
           r"Database & Fields searched & How terms were entered & Date limit & Records \\", r"\midrule", r"\endhead"]
    prev = None
    kind = {"25 September 2026": "Main search", "1 October 2026": "Supplementary search",
            "6 December 2026": "Supplementary search, further sources"}
    for label, _, date in strategies:
        if date != prev:
            out.append((r"\addlinespace " if prev else "") + rf"\multicolumn{{5}}{{@{{}}l}}{{\textit{{{kind[date]}, {date}}}}} \\")
            prev = date
        fields, how, limit, mac = DATABASES[label]
        if mac.lstrip("\\") not in macros:
            raise SystemExit(f"Supplementary Note 1: macro {mac} is not defined")
        out.append(f"{label} & {fields} & {how} & {limit} & {mac} \\\\")
    out += [r"\bottomrule", r"\end{longtable}", r"\endgroup",
            "Records, number retrieved before deduplication; the \\SuppCochraneHits\\ Cochrane CENTRAL records could not be "
            "exported or screened, and \\SuppScopusExported\\ of \\SuppScopusReported\\ Scopus records were exported. "
            "IEEE Xplore, the ACM Digital Library, CNKI and the four further sources were searched through their web "
            "interfaces by an AI agent operating a web browser. In CNKI, cross-language search was switched off; in "
            "Embase, automatic term mapping was switched off.",
            "",
            r"\clearpage",  # keeps the heading with its table
            r"\subsection*{Search terms}",
            r"\begingroup\small",
            r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{12.4cm}@{}}",
            r"\toprule", r"Group & Terms \\", r"\midrule", r"\endhead"]
    for i, facet in enumerate(bs.FACETS):
        out.append((r"\midrule " if i else "") + rf"\multicolumn{{2}}{{@{{}}l}}{{\textit{{{CONCEPT[facet]}}}}} \\")
        out += [rf"{g} & {ts} \\" for g, ts in _terms(facet)]
    out += [r"\bottomrule", r"\end{longtable}", r"\endgroup",
            r"\textbf{Bold}, core terms, used in both queries; the other terms were used in the main query only. An "
            "asterisk stands for any word ending. Terms of several words were searched as exact phrases.",
            "",
            r"\subsection*{Rules for each database}",
            r"\begin{itemize}\setlength{\itemsep}{1pt}",
            r"\item \textbf{PubMed.} MeSH headings were added to the main query: " + _mesh() + ". "
            + f"{_and(sorted(bs.PUBMED_SKIP, key=str.lower))} were left out because PubMed does not index them.",
            r"\item \textbf{Embase.} The Emtree heading \textit{large language model} (exploded) was added to concept B.",
            r"\item \textbf{Cochrane CENTRAL.} Truncated phrases were entered as adjacent words, for example "
            r"\textit{multi} \textsc{next} \textit{agent*}.",
            r"\item \textbf{Phrases as word forms} (Europe PMC, Semantic Scholar, arXiv, IEEE Xplore, ACM, OpenAlex). "
            r"Singular and plural were entered; \textit{exam*} became exam, exams, examination, examinations; "
            r"\textit{majority vot*} became majority vote, majority voting; \textit{role-play*} became role-play, "
            r"role-playing (also without the hyphen); \textit{self-refine*} became self-refine, self-refinement.",
            r"\item \textbf{Words as word forms} (arXiv, IEEE Xplore, ACM, OpenAlex, where truncation was missing or "
            "could not be verified):",
            r"\begin{itemize}\setlength{\itemsep}{0pt}"]
    out += [rf"\item \textit{{{esc(k)}}}: {', '.join(v)}." for k, v in bs.WORD_VARIANTS.items()]
    out += [r"\end{itemize}", r"\end{itemize}", "", r"\subsection*{Chinese terms (CNKI)}", r"\begingroup\small",
            r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{12.4cm}@{}}",
            r"\toprule", r"Concept & Terms (translation) \\", r"\midrule", r"\endhead"]
    core = {"A": set(bs.CNKI_A_CORE), "B": set(), "C": set(bs.CNKI_FACETS["C"]) - bs.CNKI_C_EXCLUDED}
    for k, name in zip("ABC", CONCEPT.values()):
        cells = []
        for t in bs.CNKI_FACETS[k]:
            if re.search(r"[\u4e00-\u9fff]", t) and t not in CNKI_GLOSS:
                raise SystemExit(f"Supplementary Note 1: no translation for {t}")
            cells.append((rf"\textbf{{{t}}}" if t in core[k] else t) + (f" ({CNKI_GLOSS[t]})" if t in CNKI_GLOSS else ""))
        out.append(rf"{name} & {'; '.join(cells)} \\" + (r" \addlinespace" if k != "C" else ""))
    out += [r"\bottomrule", r"\end{longtable}", r"\endgroup",
            r"\textbf{Bold}, core terms, used in both queries.", ""]
    return out


def _and(items) -> str:
    items = [esc(x) for x in items]
    return ", ".join(items[:-1]) + " and " + items[-1]


def _mesh() -> str:
    name = lambda x: rf"\textit{{{esc(re.match(r'\"(.+)\"', x).group(1))}}}"  # noqa: E731
    return (f"{name(bs.PUBMED_MESH['B_llm'][0])} (concept B), and "
            + "; ".join(name(x) for x in bs.PUBMED_MESH["C_medexam"]) + " (concept C)")


def note_citations(records_macro: str) -> list[str]:
    import citation_search as cs
    seeds = "; ".join(f"{esc(n)} ({esc(k.replace('ARXIV:', 'arXiv:'))})" for n, k in cs.DATASET_PAPERS.items())
    return [r"\subsection*{Citation search}",
            "On 25 September 2026 we also collected the publications that cite the source papers of nine benchmarks, "
            f"through Semantic Scholar: {seeds}. We kept citing works from 2022 or later, or without a year, whose title "
            f"or abstract contains a term of concept A ({records_macro} records). MMLU was not used as a starting paper.", ""]


# ---------------------------------------------------------------- labels
BENCH = {"medqa": "MedQA", "medmcqa": "MedMCQA", "mmlu_med": "MMLU medical", "mmlu_med6": "MMLU medical",
         "pubmedqa": "PubMedQA"}
VERSION = {"us_en_4opt_mirage": "4 options, MIRAGE version", "us_en_4opt": "4 options", "us_en_4or5opt": "4 or 5 options",
           "us_en_5opt": "5 options", "us_en_opt_nr": "", "usmle_opt_nr": "", "variant_nr": "", "variant nr": "",
           "usmle-style single-choice (option count nr)": "", "opt_nr": "", "4_option": "4 options", "4opt": "4 options",
           "en_4opt": "4 options", "4opt_curated_multisubject": "4 options, curated subjects", "anatomy": "anatomy",
           "clinical_knowledge": "clinical knowledge", "college_biology": "college biology",
           "college_medicine": "college medicine", "medical_genetics": "medical genetics",
           "professional_medicine": "professional medicine", "mcq_3way": "3 options"}
SPLIT = {"test": "test set", "dev": "development set", "dev_per_codebook": "development set", "split_nr": "",
         "hard_subset": "", "custom_test": "authors' test set", "test_6100_as_reported": "test set (6,100 items)"}
SAMPLE = {"full": "all items", "topical_subset": "topic subset", "difficulty_subset": "hard items",
          "unspecified_subsample": "sample", "nr": "", "sampling_nr": ""}


def item_set(code: str) -> str:
    """medqa|us_en_4opt|test|full -> MedQA: 4 options, test set, all items (parts that a study did not report are omitted)."""
    b, v, s, m = (x.strip().lower() for x in code.split("|"))
    try:
        rest = [x for x in (VERSION[v], SPLIT[s], SAMPLE[m]) if x]
        return BENCH[b] + (": " + ", ".join(rest) if rest else "")
    except KeyError as e:
        raise SystemExit(f"supplement: no label for {e} in evaluation group {code}") from None


SYSTEM = {  # names as printed in the reports; descriptive names where a report gives none
    "adas": "ADAS", "aflow": "AFlow", "agent_primitives": "Agent Primitives", "agentfactory": "AgentFactory",
    "autogen": "AutoGen", "camp": "CAMP", "centralized_mas": "Centralized multi-agent system", "chateval": "ChatEval",
    "clinicalagents": "ClinicalAgents", "colacare": "ColaCare", "consensus": "Consensus", "debate": "Multi-agent debate",
    "dylan": "DyLAN", "eot": "EoT (5-agent debate)", "gd": "GD", "goa": "GoA", "gpt4o_eot": "EoT", "kamac": "KAMAC",
    "latentmas": "LatentMAS", "llm_debate": "LLM debate", "llm_medqa": "LLM-MedQA", "llmdisc": "LLM Discussion",
    "ma_debate": "Multi-agent debate", "mad": "MAD", "mcc": "MCC", "mdagents": "MDAgents", "medagents": "MedAgents",
    "medchain_agents": "MedChain-Agents", "medihive": "MediHive", "mesh_debate": "Mesh debate",
    "meta_prompting": "Meta-Prompting", "moa": "MoA", "mpps": "Multi-planner structure", "multi_persona": "Multi-Persona",
    "peer_review_reasoning": "Peer-reviewed reasoning", "qalign_rag": "QAlign-RAG", "qm_tot": "QM-ToT",
    "reconcile": "ReConcile", "s_dag": "S-DAG", "sem_agents": "SeM-Agents", "sema_rag": "SEMA-RAG",
    "semagents": "SeM-Agents", "skill_moe": "SKILL-MOE", "society_of_mind": "Society of Minds",
    "statebridge": "StateBridge", "symbolic_moe": "Symbolic-MoE", "textmas": "TextMAS", "triage": "TriageAgent"}

MODEL = {
    "claude-3-haiku": "Claude 3 Haiku", "claude-3.5-haiku": "Claude 3.5 Haiku", "claude-sonnet-3": "Claude 3 Sonnet",
    "claude-sonnet-3.5-v2": "Claude 3.5 Sonnet v2", "claude-sonnet-3.7": "Claude 3.7 Sonnet",
    "claude-3-5-sonnet-20240620": "Claude 3.5 Sonnet (2024-06-20)", "command-r-plus-08-2024": "Command R+ (08-2024)",
    "deepseek-r1": "DeepSeek-R1", "deepseek-r1-distill-llama-70b": "DeepSeek-R1-Distill-Llama-70B",
    "deepseek-r1-distill-qwen-32b": "DeepSeek-R1-Distill-Qwen-32B", "deepseek-v3-0324": "DeepSeek-V3 (0324)",
    "deepseek-v3.1": "DeepSeek-V3.1", "gemini-2.0-flash": "Gemini 2.0 Flash", "gemini-pro-vision": "Gemini Pro (Vision)",
    "gpt-3.5": "GPT-3.5", "gpt-3.5-turbo": "GPT-3.5 Turbo", "gpt-4": "GPT-4", "gpt-4-turbo": "GPT-4 Turbo",
    "gpt-4.1-mini": "GPT-4.1-mini", "gpt-4o": "GPT-4o", "gpt4o": "GPT-4o", "gpt-4o-mini": "GPT-4o mini", "gpt-4v": "GPT-4V",
    "gpt-5-nano": "GPT-5 nano", "gpt-5.2": "GPT-5.2", "gpt-oss-20b": "gpt-oss-20b", "internvl2-8b": "InternVL2-8B",
    "llama-3.1-8b-instruct": "Llama 3.1 8B", "llama3.1-8b": "Llama 3.1 8B", "llama3.1-70b": "Llama 3.1 70B",
    "llama3.1-70b-instruct": "Llama 3.1 70B", "o1-mini": "o1-mini", "o3-mini": "o3-mini", "olmo3-7b-think": "OLMo3-7B-Think",
    "qwen-3.0": "Qwen 3.0", "qwen1.5-72b-chat": "Qwen1.5-72B-Chat", "qwen2.5-7b": "Qwen2.5-7B", "qwen3-4b": "Qwen3-4B",
    "qwen3-8b": "Qwen3-8B", "qwen3-14b": "Qwen3-14B", "qwen3-32b": "Qwen3-32B",
    "pool6_7to8b_hetero": "Six 7--8B models", "mcc3_o1_qwq_r1": "o1, QwQ, DeepSeek-R1", "camp_8model_pool": "Eight open models",
    "expert_llm_pool14": "Pool of 14 expert models", "expert_pool16_3.5b_12b": "Pool of 16 models",
    "task_best_7b": "Best 7B model of the pool", "top3_pool_models": "Best three models of the pool"}
SOLVER = {"llama3.1-8b": "Llama 3.1 8B", "llama2-70b": "Llama 2 70B", "llama3-70b": "Llama 3 70B", "qwen2.5-72b": "Qwen2.5-72B"}
ST005_POOL = {"1": "DeepSeek-LLM-7B", "2": "Qwen2.5-7B", "3": "Llama-3.1-8B", "4": "Phi-4", "5": "GPT-oss-20B"}


def model(code: str) -> str:
    if code in MODEL:
        return MODEL[code]
    if m := re.fullmatch(r"combo_([1-5]+)", code):
        return "Models " + ", ".join(m.group(1))
    if m := re.fullmatch(r"(.+)_int4__deepseek-v3_evaluator", code):
        return SOLVER[m.group(1)] + " (int4), DeepSeek-V3 evaluator"
    if m := re.fullmatch(r"(.+)_clf\+(.+)_dbt", code):
        return f"{MODEL[m.group(1)]} classifies, {MODEL[m.group(2)]} debates"
    raise SystemExit(f"supplement: no label for model {code}")


POOL_NOTE = ("In ST005, models 1 to 5 are " + ", ".join(f"{v} ({k})" for k, v in ST005_POOL.items()) + ". "
             "In ST022, one model classifies the question and one takes part in the debate. In ST087, the solver model is "
             "quantized to 4 bits and a second model evaluates its reasoning.")

BASELINE = {"zero-shot-direct": "Zero-shot", "zero-shot-CoT": "Zero-shot CoT", "few-shot-direct": "Few-shot",
            "CoT-self-consistency": "CoT self-consistency", "multi-model-vote-no-exchange": "Vote without exchange",
            "self-refine": "Self-refinement", "single-agent-RAG": "Single agent with retrieval",
            "single-agent-tools": "Single agent with tools"}
UNIT = {"calls": "calls", "tokens": "tokens", "usd": r"US\$"}


def table_comparisons(rows: list[dict], fmt, signed) -> list[str]:
    """One block per study and item set, so that a row holds only what changes within the block."""
    head = (r"System & Model & Multi-agent (\%) & Single agent (\%) & Gain (pp) & Single-agent baseline & "
            r"Set & Cost ratio & Strongest single agent (\%) \\")
    out = [r"\begin{landscape}", r"\section*{Supplementary Table 2. All comparisons in the primary analysis}",
           r"\emergencystretch=3em Each row compares a multi-agent system with its matched single-agent baseline, before "
           r"tied baselines were reduced to one value. Rows are grouped by study and by the questions used. Properties "
           r"of a question set that the study did not report are left out. Rows with the same number under Set share one "
           r"multi-agent result and have equally well matched baselines; the analysis uses the median of the set. Cost "
           r"ratio, cost per question of the multi-agent system divided by that of the baseline, in the unit shown; "
           r"blank, not reported. Strongest single agent, the most accurate single-agent result in the same study "
           r"(sensitivity analysis S6); a dash means that no other result was reported. CoT, chain of thought. "
           + POOL_NOTE, "",
           r"\footnotesize\setlength{\tabcolsep}{4pt}",
           r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{4.3cm}>{\raggedright\arraybackslash}p{5.2cm}"
           r">{\raggedleft\arraybackslash}p{1.5cm}>{\raggedleft\arraybackslash}p{1.4cm}>{\raggedleft\arraybackslash}p{1.1cm}"
           r">{\raggedright\arraybackslash}p{3.7cm}>{\raggedleft\arraybackslash}p{0.7cm}>{\raggedleft\arraybackslash}p{1.8cm}"
           r">{\raggedleft\arraybackslash}p{1.8cm}@{}}", r"\toprule", head, r"\midrule", r"\endhead"]
    ties: dict[tuple, int] = {}
    blocks: dict[tuple, list[str]] = {}
    for r in rows:
        arm, mod = r["condition"].split("~")[1:3]
        tie = ""
        if r["tie_group"] not in ("", "NA", "NR"):
            key = (r["study"], r["tie_group"])
            ties.setdefault(key, 1 + sum(1 for k in ties if k[0] == r["study"]))
            tie = str(ties[key])
        cost = f"{fmt(r['R'], 2)} {UNIT[r['cost_metric']]}" if r["R"] else ""
        if arm not in SYSTEM or r["baseline_config"] not in BASELINE:
            raise SystemExit(f"supplement: no label for {arm} or {r['baseline_config']}")
        blocks.setdefault((r["study"], item_set(r["evaluation_group"])), []).append(" & ".join(
            [SYSTEM[arm], model(mod), fmt(r["acc_mas"]), fmt(r["acc_baseline"]), signed(r["delta_acc"]),
             BASELINE[r["baseline_config"]], tie, cost, fmt(r["acc_strongest"]) if r["acc_strongest"] else "--"]) + r" \\")
    for i, ((study, items), lines) in enumerate(blocks.items()):
        out.append((r"\addlinespace " if i else "") + rf"\multicolumn{{9}}{{@{{}}l}}{{\textbf{{{study}}}\quad {esc(items)}}} \\*")
        out += lines
    if sum(len(v) for v in blocks.values()) != len(rows):
        raise SystemExit("Supplementary Table 2: rows lost in grouping")
    out += [r"\bottomrule", r"\end{longtable}", r"\normalsize", r"\end{landscape}", ""]
    return out
