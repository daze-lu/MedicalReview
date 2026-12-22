"""Build tables/rq4_mechanism_tables.tex (RQ4: accuracy and inference cost by mechanism).

Tables 1-2: recomputed from paper/npj-Digital-Medicine/tables/si_rq_ablations.csv (reconciled data).
Table 3:   transcribed from the source papers (rq4_cost_evidence.csv holds values and locations).
Table 4:   extracted by EA/EB but never reconciled; one row per study x mechanism x benchmark.
Run from the repository root: python tables/build_rq4_tables.py
"""
import collections
import csv
import glob
import statistics as st
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tables"
NAMES = {
    "m_debate": "Debate", "m_role": "Role division", "m_rag": "Retrieval",
    "m_hetero": "Heterogeneous models", "m_verify": "Verification", "m_hier": "Hierarchy",
    "m_context": "Context sharing", "ctl_adaptive": "Adaptive routing",
    "m_agg": "Answer aggregation", "m_recruit": "Expert recruitment",
    "recruitment_scoring": "Recruitment scoring", "m_topology": "Topology",
    "m_selfrefine": "Self-refinement", "m_memory": "Memory", "m_confidence": "Confidence use",
}
MAIN = ["m_debate", "m_role", "m_rag", "m_hetero", "m_verify", "m_hier"]


def esc(s):
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")):
        s = s.replace(a, b)
    return s


def pp(v, d=2):
    v = float(Decimal(f"{v:.6f}").quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP))
    return "0.00" if v == 0 else f"${v:+.{d}f}$"


def read(p):
    with open(p, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    with open(OUT / name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---- reconciled ablations
abl = [r for r in read(ROOT / "paper/npj-Digital-Medicine/tables/si_rq_ablations.csv") if r["rq"] == "RQ4"]
cells = collections.defaultdict(list)
for r in abl:
    cells[r["factor"], r["study"]].append(r)
med = {k: st.median(float(r["delta_pp"]) for r in v) for k, v in cells.items()}
by = collections.defaultdict(dict)
for (f, s), v in med.items():
    by[f][s] = v
order = MAIN + sorted((f for f in by if f not in MAIN), key=lambda f: NAMES[f])

t1, t2, c1 = [], [], []
for f in order:
    d = by.get(f, {})
    n = sum(len(cells[f, s]) for s in d)
    if d:
        cs = f"{min(d.values()):+.2f} to {max(d.values()):+.2f}" if len(d) > 1 else "single study"
        t1.append(f"{NAMES[f]} & {len(d)} & {n} & {pp(st.median(d.values()))} & {cs} & {', '.join(sorted(d))} \\\\")
    else:
        t1.append(f"{NAMES[f]} & 0 & 0 & -- & -- & none in the reconciled data (see Table 4) \\\\")
    for s in sorted(d):
        rs = cells[f, s]
        dl = [float(r["delta_pp"]) for r in rs]
        ben = sorted({r["benchmark"].split("|")[0].lower() for r in rs})
        ben = ", ".join({"medqa": "MedQA", "medmcqa": "MedMCQA"}.get(b, b) for b in ben)
        R = sorted({float(r["R"]) for r in rs if r["R"]})
        nR = sum(bool(r["R"]) for r in rs)
        rt = "NR" if not R else (f"{R[0]:g}" if len(R) == 1 else f"{R[0]:g}--{R[-1]:g}") + f"$\\times$ ({nR} rows)"
        rng = f"{min(dl):+.1f} to {max(dl):+.1f}" if len(dl) > 1 else "--"
        t2.append(f"{NAMES[f]} & {s} & {esc(ben)} & {len(rs)} & {pp(med[f, s])} & {rng} & {rt} \\\\")
        c1.append([NAMES[f], s, ben, len(rs), round(med[f, s], 3), min(dl), max(dl), "/".join(f"{x:g}" for x in R)])
write_csv("rq4_reconciled_ablations.csv",
          ["mechanism", "study", "benchmark", "rows", "median_pp", "min_pp", "max_pp", "derived_call_ratio"], c1)
pairs = list(med.values())
neg = sum(float(r["delta_pp"]) < 0 for r in abl)
studies = {s for _, s in med}

# ---- unreconciled ablations
have = {Path(f).stem for f in glob.glob(str(ROOT / "extraction/v2/reconciled/ST*.csv"))}
SKIP = {"ST131"}  # MDTeamGPT, ACL version: repeats the ST080 ablation values
# Coding contradicted by the other extractor: ST075 removes two knowledge bases at once (memory, not
# retrieval); ST113 varies pipeline depth in a privacy study, not verification.
SKIP_PAIRS = {("m_rag", "ST075"), ("m_verify", "ST113")}
# Same values read by both extractors, but EB filed the factor under another label ("backbone").
RECODED = {("m_hetero", "ST117")}
un = collections.defaultdict(lambda: collections.defaultdict(set))
for arm in ("EA", "EB"):
    for f in sorted(glob.glob(str(ROOT / f"extraction/v2/{arm}/batch*.csv"))):
        for x in read(f):
            fac, s = x.get("ablated_factor") or "", x["study_id"]
            if x.get("comparison_type") != "B" or s in have or s in SKIP or fac not in MAIN or (fac, s) in SKIP_PAIRS:
                continue
            try:
                a, b = float(x["acc_mas"]), float(x["acc_baseline"])
            except ValueError:
                continue
            un[fac, s, x["benchmark"]][arm].add((a, b))
t4, c4, last = [], [], None
for (fac, s, ben) in sorted(un, key=lambda k: (MAIN.index(k[0]), k[1], k[2])):
    g = un[fac, s, ben]
    allv = set().union(*g.values())
    dl = [a - b for a, b in allv]
    if len(g) == 2:
        stat = "Both, same values" if g["EA"] == g["EB"] else "Both, rows differ"
    else:
        stat = "Both, labels differ" if (fac, s) in RECODED else "One extractor"
    if len(allv) == 1:
        a, b = next(iter(allv))
        acc = (f"{a:.2f}", f"{b:.2f}")
    else:
        acc = (f"{min(a for a, _ in allv):.2f}--{max(a for a, _ in allv):.2f}",
               f"{min(b for _, b in allv):.2f}--{max(b for _, b in allv):.2f}")
    rng = "--" if len(dl) == 1 else f"{min(dl):+.2f} to {max(dl):+.2f}"
    if last and last != fac:
        t4.append(r"\addlinespace")
    last = fac
    b2 = "Mean of several" if ben.startswith("cross-benchmark") else ben.replace(" (health)", " health")
    t4.append(f"{NAMES[fac]} & {s} & {esc(b2)} & {len(allv)} & {acc[0]} & {acc[1]} & {pp(st.median(dl))} & {rng} & {stat} \\\\")
    c4.append([NAMES[fac], s, ben, len(allv), acc[0], acc[1], round(st.median(dl), 3), stat])
write_csv("rq4_unreconciled_ablations.csv",
          ["mechanism", "study", "benchmark", "contrasts", "acc_with", "acc_without", "median_pp", "extraction_status"], c4)

# ---- cost evidence
cost = read(OUT / "rq4_cost_evidence.csv")
t3, last = [], None
for r in cost:
    if last and last != r["mechanism"]:
        t3.append(r"\addlinespace")
    last = r["mechanism"]
    a, b = r["acc_with"], r["acc_without"]
    gain = pp(float(a) - float(b)) if a and b else (r["gain_note"] or "--")
    ca, cb = r["cost_with"], r["cost_without"]
    ratio = f"{float(ca) / float(cb):.2f}" if ca and cb else r["ratio_note"].replace("-", "--")
    fmt = lambda v: "--" if not v else (f"{float(v):,.0f}" if float(v) >= 100 else f"{float(v):g}")
    t3.append(" & ".join([esc(r["mechanism"]), r["study"] + (f"$^{{{r['note']}}}$" if r["note"] else ""),
                          esc(r["comparison"]), esc(r["setting"]), a or "--", b or "--", gain,
                          fmt(ca), fmt(cb), esc(r["unit"]), ratio + r"$\times$"]) + r" \\")

L = lambda rows: "\n".join(rows).replace("& -0", "& $-$0")


def table(spec, caption, head, rows, size=r"\footnotesize"):
    n = head.count("&") + 1
    return (f"{{{size}\n\\begin{{longtable}}{{{spec}}}\n\\caption{{{caption}}}\\\\\n\\toprule\n{head} \\\\\n\\midrule\n\\endfirsthead\n"
            f"\\multicolumn{{{n}}}{{l}}{{\\textit{{Table \\thetable{{}} continued}}}}\\\\\n\\toprule\n{head} \\\\\n\\midrule\n\\endhead\n"
            f"\\bottomrule\n\\endfoot\n{L(rows)}\n\\end{{longtable}}}}\n")


P = lambda w: f">{{\\raggedright\\arraybackslash}}p{{{w}mm}}"
tex = rf"""% Generated by tables/build_rq4_tables.py; edit the script or the CSV, not this file.
\documentclass[10pt,a4paper,landscape]{{article}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{lmodern,microtype,booktabs,longtable,array}}
\usepackage[left=12mm,right=12mm,top=18mm,bottom=14mm,headsep=3mm,footskip=7mm]{{geometry}}
\usepackage[font=small,labelfont=bf,justification=raggedright,singlelinecheck=false]{{caption}}
\usepackage{{fancyhdr}}
\pagestyle{{fancy}}\fancyhf{{}}\fancyhead[L]{{\small Medical multi-agent review: RQ4 evidence by mechanism}}\fancyfoot[C]{{\thepage}}
\setlength{{\headheight}}{{13pt}}\setlength{{\parindent}}{{0pt}}\setlength{{\parskip}}{{4pt}}
\setlength{{\LTleft}}{{0pt}}\setlength{{\LTright}}{{\fill}}\setlength{{\tabcolsep}}{{4pt}}
\begin{{document}}
{{\Large\bfseries RQ4: accuracy gain and inference cost by collaboration mechanism}}\par
Accuracies are percentages; gains are percentage points (pp), with the mechanism minus without it. Cost ratios are with divided by without, so a ratio below 1 means the mechanism saved cost.
The studies use different systems, models and benchmarks, so the tables describe each mechanism and do not rank them. NR = not reported; -- = not available.

{table("l r r r l " + P(95), f"Accuracy contribution by mechanism, reconciled ablations ({len(abl)} rows, {len(studies)} studies, {len(pairs)} study-by-mechanism contrasts; median of contrasts {st.median(pairs):+.1f} pp). The median is taken within each study first, then across studies.", "Mechanism & Studies & Rows & Median gain & Range across studies & Studies (IDs)", t1)}
All {sum(v > 0 for v in pairs)} study-level contrasts are positive; {neg} of the {len(abl)} individual rows are negative.
\clearpage

{table("l l l r r l l", "Study-level results behind Table 1. Call ratios were derived from the described architecture, not reported by the authors.", "Mechanism & Study & Benchmark & Rows & Median gain & Row range & Derived call ratio", t2)}
\clearpage
{table(P(25) + " l " + P(50) + " " + P(38) + " r r r r r " + P(26) + " r", "Inference cost of using a mechanism: comparisons where the paper gives a cost for both arms, or a ratio. Not yet reconciled.", "Mechanism & Study & With vs without & Setting & Acc.\\ with & Acc.\\ without & Gain & Cost with & Cost without & Cost unit & Ratio", t3, r"\scriptsize")}
{{\footnotesize
$^a$ The voting accuracy (89.5) is calculated from counts in the paper (938 + 201 of 1,273), not reported. The paper does not name the dataset for its cost figures; the per-case averages match the 1,273 MedQA questions.\par
$^b$ Relative token use, single response = 1.00. 95\% CI of the gain over voting: open committee 0.42 to 1.90; evidence board $-0.05$ to 1.74.\par
$^c$ Read from the screening digest only; the paper's ablation accuracies could not be accessed.\par
$^d$ The selective arm also adds a self-critique step, so more than the debate trigger changes.\par
$^e$ Decoded (output) tokens only. The two rows are two settings of the same system (fixed and routed first model).\par
$^f$ Authors' estimate from the average number of paths and prompt length. The cost ratio is against plain self-consistency; the gains are against self-consistency with a DeepSeek-V3 selector (four models).\par
$^g$ Several components change together (residual context, lead physician, two knowledge bases). It shows the cost of the whole design, not of one mechanism.\par
$^h$ Small and large models mixed by a trained router vs the large model for every agent. The paper does not say whether the cost is per question or per run. Both extractors recorded these values.\par
No comparison with a cost for both arms was found for role division or retrieval.\par}}
\clearpage
{table("l l l r r r r l l", "Ablations already extracted but missing from the RQ4 analysis, because only studies considered for the primary analysis were reconciled. Provisional: values need reconciliation before use.", "Mechanism & Study & Benchmark & Contrasts & Acc.\\ with & Acc.\\ without & Median gain & Range & Extraction", t4)}
{{\footnotesize Limited to the six mechanisms listed first in Table 1. ``Both, rows differ'' means the two extractors recorded different sets of contrasts. ``One extractor'' rows have no second reading.
``Both, labels differ'': same values, but the second extractor filed the factor as backbone.
Left out: ST131, which repeats the ST080 ablation; the ST075 ``retrieval'' contrast, which removes two experience bases at once; and the ST113 ``verification'' contrast, which varies pipeline depth in a privacy study.\par}}
\end{{document}}
"""
(OUT / "rq4_mechanism_tables.tex").write_text(tex, encoding="utf-8")
print(len(abl), len(studies), len(pairs), st.median(pairs), neg, "| unreconciled:", len(c4), "cost rows:", len(cost))
