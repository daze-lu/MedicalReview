"""Draw the RQ2 and RQ3 plots as vector PDFs from the plotted data (no number is typed here).
Run from the repository root:  python figures/make_rq_plots.py
Reads analysis/outputs/agent_count_curves/**/accuracy_points.csv, analysis/outputs/difficulty_model_framework/
st065_same_run_paired_gains.csv, tables/rq3_st063_uncertainty.csv and tables/rq3_st065_uncertainty.csv; needs pdflatex. Width 13.1 cm (manuscript text width).
Style: blue up to the highest accuracy, orange after it; filled marker = value from a table, open = read from a figure.
Font: Computer Modern (T1), the text font of the manuscript, at 6 to 8 pt. The PDFs are copied to
paper/npj-Digital-Medicine/figures/, where main.tex and the supplement include them at their natural size.
Choi et al. (AX2508.17536) is in the source data but was screened out of the review, so it is not drawn."""
import csv, pathlib, subprocess, sys, time
from decimal import Decimal, ROUND_HALF_UP
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "figures"
PAPER = ROOT / "paper/npj-Digital-Medicine/figures"
B = ROOT / "analysis/outputs/agent_count_curves"
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
W = 13.1

PRE = r"""\documentclass[border=1pt]{standalone}
\usepackage[T1]{fontenc}\usepackage{textcomp}
% Computer Modern in its 8 pt cut at every size: the 6 and 7 pt cuts are too wide for the small panels.
\DeclareFontFamily{T1}{cmfig}{}\DeclareFontShape{T1}{cmfig}{m}{n}{<->ecrm0800}{}\DeclareFontShape{T1}{cmfig}{bx}{n}{<->ecbx0800}{}
\DeclareFontShape{T1}{cmfig}{b}{n}{<->ecbx0800}{}\DeclareFontShape{T1}{cmfig}{m}{it}{<->ecti0800}{}\renewcommand{\rmdefault}{cmfig}
\usepackage{tikz}\usetikzlibrary{backgrounds}
\definecolor{up}{HTML}{257DE0}\definecolor{down}{HTML}{F47230}\definecolor{aqua}{HTML}{00B894}\definecolor{worse}{HTML}{DC3C3D}\definecolor{unclear}{HTML}{8A8A8A}\definecolor{ink}{HTML}{191919}
\definecolor{sec}{HTML}{666666}\definecolor{grid}{HTML}{E7E7E7}\definecolor{base}{HTML}{C2C2C2}\definecolor{plane}{HTML}{F7F8FA}
\newcommand{\fs}[1]{\fontsize{#1}{\the\numexpr#1+1\relax}\selectfont}
\tikzset{every node/.style={inner sep=0pt,text=ink},ln/.style={line width=1.3pt,line cap=round,line join=round},
 halo/.style={fill=white,fill opacity=.82,text opacity=1,inner sep=.6pt,rounded corners=.5pt}}
\begin{document}\begin{tikzpicture}[x=1cm,y=1cm]
"""
POST = "\n\\end{tikzpicture}\\end{document}\n"

def num(v, d=1, sign=False):
    v = Decimal(str(round(v, 6))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP)
    s = f"{v:+.{d}f}" if sign else f"{v:.{d}f}"
    if float(s) == 0: s = s.replace("-", "").replace("+", "")
    return s.replace("-", r"\textminus{}") if "-" in s else s

def load():
    """{(study, group, label): {n: accuracy}} with a flag for values read from a figure."""
    S = {}
    def add(key, n, a, fig): S.setdefault(key, {"pts": {}, "fig": fig})["pts"][int(n)] = float(a)
    for r in rd(B / "accuracy_points.csv"):
        if r["study"] == "ST041": add(("ST041", "table", r["benchmark"]), r["n_agents"], r["accuracy_percent"], False)
    for r in rd(B / "consecutive/accuracy_points.csv"):
        g = "question" if r["count_definition"].startswith("question") else "option" if r["count_definition"].startswith("option") else "total"
        add((r["study"], g, r["label"]), r["n_agents_in_counted_group"], r["accuracy_percent"], "digitized" in r["value_type"])
    for r in rd(B / "nonclaude/accuracy_points.csv"):
        if not r["study"].startswith("ST"): continue  # not an included study
        g = "question" if r["count_definition"].startswith("question") else "option" if r["count_definition"].startswith("option") else "total"
        add((r["study"], g, r["label"]), r["count"], r["accuracy_percent"], "digitized" in r["value_type"])
    return S

def curve(o, s, X, Y, every_label, r=.062, size=6):
    p = sorted(s["pts"].items()); top = max(a for _, a in p); k = next(i for i, (_, a) in enumerate(p) if a == top)
    for i in range(len(p) - 1):
        c = "up" if i < k else "down"
        o.append(rf"\draw[ln,{c}] ({X(p[i][0]):.3f},{Y(p[i][1]):.3f})--({X(p[i+1][0]):.3f},{Y(p[i+1][1]):.3f});")
    for i, (n, a) in enumerate(p):
        c = "up" if i <= k else "down"; x, y = X(n), Y(a); big = r * 1.45 if i == k else r
        o.append(rf"\fill[white] ({x:.3f},{y:.3f}) circle[radius={big + .035:.3f}];")
        o.append((rf"\draw[{c},line width=1pt,fill=white]" if s["fig"] else rf"\fill[{c}]") + rf" ({x:.3f},{y:.3f}) circle[radius={big - (.015 if s['fig'] else 0):.3f}];")
        if i == k: o.append(rf"\node[anchor=south,font=\bfseries\fs{{{size + 1}}}] at ({x:.3f},{y + big + .07:.3f}) {{{num(a)}}};")
        elif every_label or i in (0, len(p) - 1):
            # keep the label of an inner point off a steep neighboring segment
            slope = max((p[i + 1][1] - a, a - p[i - 1][1]), key=abs) if 0 < i < len(p) - 1 else 0
            anc, dx = ("north west", .02) if slope >= 1.5 else ("north east", .06) if slope <= -1.5 else ("north", 0)
            o.append(rf"\node[anchor={anc},text=sec,font=\fs{{{size}}}] at ({x + dx:.3f},{y - r - .08:.3f}) {{{num(a)}}};")

def legend(o, x, y, vertical=False, n=4):
    items = [(r"\draw[ln,up] (0,0)--(.42,0);", "up to the highest accuracy"), (r"\draw[ln,down] (0,0)--(.42,0);", "after it"),
             (r"\fill[sec] (.3,0) circle[radius=.06];", "value from a table"), (r"\draw[sec,line width=1pt] (.3,0) circle[radius=.052];", "read from a figure")]
    adv = [3.6, 1.7, 2.6, 0]
    for (d, t), a in list(zip(items, adv))[:n]:
        o.append(rf"\begin{{scope}}[shift={{({x:.3f},{y:.3f})}}]{d}\node[anchor=west,text=sec,font=\fs{{6}}] at (.5,0) {{{t}}};\end{{scope}}")
        if vertical: y -= .42
        else: x += a

def fig_medagents(S):
    o = []; pw, ph, gap = 2.78, 2.6, .37; x0 = .87; lo, hi = 43, 84.5
    order = ["MMLU (aggregate)", "PubMedQA", "MedQA", "MedMCQA"]
    for ri, (g, title) in enumerate((("question", "Question experts"), ("option", "Option experts"))):
        yb = -ri * (ph + 1.55)
        o.append(rf"\node[anchor=west,font=\bfseries\fs{{8}}] at (0,{yb + ph + .52:.3f}) {{{'ab'[ri]}\quad {title}}};")
        for ci, b in enumerate(order):
            s = S[("ST041", g, b)]; xl = x0 + ci * (pw + gap) - .25
            X = lambda n: xl + .22 + (n - 1) * (pw - .44) / 7
            Y = lambda a: yb + (a - lo) / (hi - lo) * ph
            last = max(s["pts"]); o.append(rf"\fill[plane] ({xl:.3f},{yb:.3f}) rectangle ({xl + pw:.3f},{yb + ph:.3f});")
            for t in (50, 60, 70, 80):
                o.append(rf"\draw[grid,line width=.4pt] ({xl:.3f},{Y(t):.3f})--({xl + pw:.3f},{Y(t):.3f});")
                if ci == 0: o.append(rf"\node[anchor=east,text=sec,font=\fs{{6}}] at ({xl - .08:.3f},{Y(t):.3f}) {{{t}}};")
            if last < 8: o.append(rf"\node[anchor=east,text=sec,font=\itshape\fs{{6}}] at ({xl + pw - .1:.3f},{yb + .3:.3f}) {{not tested}};")
            o.append(rf"\draw[base,line width=.5pt] ({xl:.3f},{yb:.3f})--({xl + pw:.3f},{yb:.3f});")
            for n in range(1, 9): o.append(rf"\node[anchor=north,text={'sec' if n <= last else 'base'},font=\fs{{6}}] at ({X(n):.3f},{yb - .08:.3f}) {{{n}}};")
            o.append(rf"\node[anchor=west,font=\fs{{7}}] at ({xl:.3f},{yb + ph + .17:.3f}) {{{b.replace(' (aggregate)', '')}}};")
            pk = max(s["pts"], key=lambda n: (s["pts"][n], -n))
            o.append(rf"\draw[up,line width=.5pt,densely dotted] ({X(pk):.3f},{yb:.3f})--({X(pk):.3f},{Y(s['pts'][pk]):.3f});")
            curve(o, s, X, Y, False)
        o.append(rf"\node[text=sec,font=\fs{{7}}] at ({x0 - .25 + (4 * pw + 3 * gap) / 2:.3f},{yb - .5:.3f}) {{Number of {title.lower()}}};")
        o.append(rf"\node[rotate=90,text=sec,font=\fs{{7}}] at (.08,{yb + ph / 2:.3f}) {{Accuracy (\%)}};")
    legend(o, 4.2, -(ph + 1.55) - .95, n=2)
    return o

def fig_others(S):
    o = []; pw, ph, gap = 1.93, 2.0, .304; span = 14
    P = lambda st, g, l, t: (S[(st, g, l)], t)
    rows = [[("ST129 Society of Mind; GPT-3.5 Turbo; PubMedQA", [P("ST129", "total", f"{r} rounds, {s}", f"{r} rounds" + (" + summary" if s == "summary" else "")) for r in (2, 3) for s in ("no summary", "summary")]),
             ("ST083 EMR; Qwen3-8B; MedQA", [P("ST083", "question", "MedQA", "question experts"), P("ST083", "option", "MedQA", "option experts")])],
            [("ST048 debate; MedQA, 50 hard questions", [P("ST048", "total", m, m.replace(" v2", "")) for m in ("Claude 3 Haiku", "Claude 3.5 Haiku", "Claude 3 Sonnet", "Claude 3.5 Sonnet v2", "Claude 3.7 Sonnet")]),
             ("ST074 KAMAC", [P("ST074", "total", "MedQA", "GPT-4.1-mini")])],
            [("ST041 MedAgents; GPT-3.5", [P("ST041", "table", b, f"{b}") for b in ("MedQA", "MedMCQA")]),
             ("ST001 MediHive; Llama-3.1-70B", [P("ST001", "total", b, b) for b in ("MedQA", "PubMedQA")])]]
    for ri, row in enumerate(rows):
        yb = -ri * (ph + 1.2); ci = 0
        for head, panels in row:
            xs = ci * (pw + gap); xe = xs + len(panels) * pw + (len(panels) - 1) * gap
            o.append(rf"\draw[base,line width=.6pt] ({xs:.3f},{yb + ph + .4:.3f})--({xe:.3f},{yb + ph + .4:.3f});")
            o.append(rf"\node[anchor=south west,font=\bfseries\fs{{6}}] at ({xs:.3f},{yb + ph + .47:.3f}) {{{head}}};")
            for s, t in panels:
                xl = ci * (pw + gap); ns = sorted(s["pts"]); v = s["pts"].values(); mid = (max(v) + min(v)) / 2 + .1; lo = mid - span / 2
                X = lambda n: xl + .34 + (n - ns[0]) * (pw - .68) / (ns[-1] - ns[0]); Y = lambda a: yb + (a - lo) / span * ph
                o.append(rf"\fill[plane] ({xl:.3f},{yb:.3f}) rectangle ({xl + pw:.3f},{yb + ph:.3f});")
                for q in range(0, 101, 5):
                    if lo < q < lo + span: o.append(rf"\draw[grid,line width=.4pt] ({xl:.3f},{Y(q):.3f})--({xl + pw:.3f},{Y(q):.3f});")
                o.append(rf"\draw[base,line width=.5pt] ({xl:.3f},{yb:.3f})--({xl + pw:.3f},{yb:.3f});")
                for n in ns: o.append(rf"\node[anchor=north,text=sec,font=\fs{{6}}] at ({X(n):.3f},{yb - .08:.3f}) {{{n}}};")
                o.append(rf"\node[anchor=west,text=sec,font=\fs{{6}}] at ({xl:.3f},{yb + ph + .17:.3f}) {{{t}}};")
                curve(o, s, X, Y, len(ns) <= 3); ci += 1
    yb = -2 * (ph + 1.2)
    legend(o, 4 * (pw + gap) + .35, yb + ph - .35, True)
    o.append(rf"\node[text=sec,font=\fs{{7}}] at ({(4 * pw + 3 * gap) / 2:.3f},{yb - .48:.3f}) {{Number of agents (or of experts in the group that was varied)}};")
    return o

def ramp(v, m=8.0):
    """Diverging blue-grey-red, linear in the value, equal arms."""
    t = max(-1, min(1, v / m)); stops = [(239, 239, 239)] + ([(132, 185, 243), (37, 125, 224), (15, 74, 150)] if t >= 0 else [(243, 160, 159), (220, 60, 61), (143, 24, 26)])
    p = abs(t) * 3; i = min(2, int(p)); f = p - i; c = [round(a + (b - a) * f) for a, b in zip(stops[i], stops[i + 1])]
    return "%02X%02X%02X" % tuple(c), "white" if p > 1.55 else "ink"

def fig_steps(S):
    o = []; x0, cw, rh = 5.0, 1.15, .36; y = 0
    G = [("ST041 MedAgents, question experts", [(("ST041", "question", b), b.replace(" (aggregate)", "")) for b in ("MedQA", "MedMCQA", "PubMedQA", "MMLU (aggregate)")]),
         ("ST041 MedAgents, option experts", [(("ST041", "option", b), b.replace(" (aggregate)", "")) for b in ("MedQA", "MedMCQA", "PubMedQA", "MMLU (aggregate)")]),
         ("ST041 MedAgents, experts of one specialty", [(("ST041", "table", b), b) for b in ("MedQA", "MedMCQA")]),
         ("ST083 EMR, MedQA", [(("ST083", "question", "MedQA"), "Question experts"), (("ST083", "option", "MedQA"), "Option experts")]),
         ("ST048 debate, 50 hard MedQA questions", [(("ST048", "total", m), m) for m in ("Claude 3 Haiku", "Claude 3.5 Haiku", "Claude 3 Sonnet", "Claude 3.5 Sonnet v2", "Claude 3.7 Sonnet")]),
         ("ST129 Society of Mind, PubMedQA", [(("ST129", "total", f"{r} rounds, {s}"), f"{r} rounds, {s}") for r in (2, 3) for s in ("no summary", "summary")]),
         ("ST001 MediHive", [(("ST001", "total", b), b) for b in ("MedQA", "PubMedQA")]),
         ("ST074 KAMAC", [(("ST074", "total", "MedQA"), "MedQA")])]
    assert sorted(k for _, r in G for k, _ in r) == sorted(S), "every curve must appear once"
    for i in range(7): o.append(rf"\node[anchor=south,text=sec,font=\fs{{7}}] at ({x0 + (i + .5) * cw:.3f},.1) {{{i + 1}$\to${i + 2}}};")
    o.append(rf"\node[anchor=south,font=\fs{{7}}] at ({x0 + 3.5 * cw:.3f},.48) {{Step in the number of agents}};")
    for head, rows in G:
        y -= .31; o.append(rf"\node[anchor=west,font=\bfseries\fs{{6}}] at (0,{y + .1:.3f}) {{{head}}};"); y -= .05
        for key, lab in rows:
            s = S[key]; yc = y - rh / 2
            o.append((rf"\draw[sec,line width=.7pt]" if s["fig"] else r"\fill[sec]") + rf" (.22,{yc:.3f}) circle[radius=.045];")
            o.append(rf"\node[anchor=west,font=\fs{{7}}] at (.42,{yc:.3f}) {{{lab}}};")
            o.append(rf"\draw[grid,line width=.4pt] ({x0:.3f},{yc:.3f})--({x0 + 7 * cw:.3f},{yc:.3f});")
            p = sorted(s["pts"].items())
            for (n0, a0), (n1, a1) in zip(p, p[1:]):
                g = (a1 - a0) / (n1 - n0); c, t = ramp(g); xa, xb = x0 + (n0 - 1) * cw + .02, x0 + (n1 - 1) * cw - .02
                o.append(rf"\definecolor{{c}}{{HTML}}{{{c}}}\fill[c,rounded corners=1.2pt] ({xa:.3f},{y - .02:.3f}) rectangle ({xb:.3f},{y - rh + .02:.3f});")
                star = r"$^{*}$" if key[0] == "ST048" and n0 == 1 else ""
                o.append(rf"\node[text={t},font=\fs{{7}}] at ({(xa + xb) / 2:.3f},{yc:.3f}) {{{num(g, 1, True)}{star}}};")
            y -= rh
    y -= .38; n = 48; bw = 3.6 / n; bx = x0 + 7 * cw - 3.6 - 1.55
    for i in range(n): o.append(rf"\definecolor{{c}}{{HTML}}{{{ramp(-8 + 16 * (i + .5) / n)[0]}}}\fill[c] ({bx + i * bw:.3f},{y:.3f}) rectangle ({bx + (i + 1.15) * bw:.3f},{y + .15:.3f});")
    for v in (-8, -4, 0, 4, 8): o.append(rf"\node[anchor=north,text=sec,font=\fs{{6}}] at ({bx + 3.6 * (v + 8) / 16:.3f},{y - .05:.3f}) {{{num(v, 0, True)}}};")
    o.append(rf"\node[anchor=east,text=sec,font=\fs{{6}}] at ({bx - .15:.3f},{y + .07:.3f}) {{Less accurate}};\node[anchor=west,text=sec,font=\fs{{6}}] at ({bx + 3.75:.3f},{y + .07:.3f}) {{More accurate}};")
    o.append(rf"\fill[sec] (.22,{y + .07:.3f}) circle[radius=.045];\node[anchor=west,text=sec,font=\fs{{6}}] at (.34,{y + .07:.3f}) {{table}};\draw[sec,line width=.7pt] (1.2,{y + .07:.3f}) circle[radius=.045];\node[anchor=west,text=sec,font=\fs{{6}}] at (1.32,{y + .07:.3f}) {{read from a figure}};")
    return o

def fig_st063():
    """Mean gain of the three systems of ST063 over each single-agent baseline, by difficulty (one shared scale)."""
    o = []; D = {(r["baseline"], r["contrast"]): r for r in rd(ROOT / "tables/rq3_st063_uncertainty.csv")}
    rows = [("zero_shot", "Zero-shot"), ("few_shot", "Few-shot"), ("sc", "Repeated sampling"), ("cot", "One CoT call"), ("cot_sc", "CoT-SC")]
    pw, gap, x0, rh, lo, hi = 3.4, .22, 2.6, .62, -27, 27; Yc = lambda i: -(i + .5) * rh - (.3 if i > 2 else 0); H = 5 * rh + .3
    o.append(rf"\node[anchor=west,text=sec,font=\itshape\fs{{6}}] at (0,.2) {{Baseline}};\draw[base,line width=.5pt] (0,{-3 * rh - .15:.3f})--({x0 + 3 * pw + 2 * gap:.3f},{-3 * rh - .15:.3f});")
    for i, (_, t) in enumerate(rows): o.append(rf"\node[anchor=east,font=\fs{{7}}] at ({x0 - .15:.3f},{Yc(i):.3f}) {{{t}}};")
    for j, t in enumerate(("easy", "medium", "hard")):
        xl = x0 + j * (pw + gap); X = lambda v: xl + (v - lo) / (hi - lo) * pw
        o.append(rf"\begin{{scope}}[on background layer]\fill[plane] ({xl:.3f},0) rectangle ({xl + pw:.3f},{-H:.3f});\end{{scope}}")
        o.append(rf"\node[anchor=west,font=\bfseries\fs{{8}}] at ({xl:.3f},.24) {{{'abc'[j]}\enspace {t.capitalize()} \normalfont\color{{sec}}\fs{{7}}($n={D[('cot', t)]['items']}$)}};")
        for q in (-20, -10, 0, 10, 20):
            o.append(rf"\draw[{'sec' if q == 0 else 'grid'},line width={'.7' if q == 0 else '.4'}pt] ({X(q):.3f},0)--({X(q):.3f},{-H:.3f});\node[anchor=north,text=sec,font=\fs{{6}}] at ({X(q):.3f},{-H - .08:.3f}) {{{num(q, 0, True)}}};")
        for i, (b, _) in enumerate(rows):
            d = D[(b, t)]; g, l, h = (float(d[k]) for k in ("mean_gain_pp", "ci_lo", "ci_hi")); y = Yc(i)
            c = "up" if l > 0 else "worse" if h < 0 else "unclear"
            o.append(rf"\draw[{c},line width=3.6pt,opacity=.35] ({X(l):.3f},{y:.3f})--({X(h):.3f},{y:.3f});\fill[white] ({X(g):.3f},{y:.3f}) circle[radius=.115];\fill[{c}] ({X(g):.3f},{y:.3f}) circle[radius=.085];")
            o.append(rf"\node[anchor=south,fill=plane,inner xsep=1pt,inner ysep=.5pt,font={'' if c == 'unclear' else chr(92) + 'bfseries'}\fs{{6}}] at ({X(g):.3f},{y + .13:.3f}) {{{num(g, 1, True)}}};")
    o.append(rf"\node[text=sec,font=\fs{{7}}] at ({x0 + (3 * pw + 2 * gap) / 2:.3f},{-H - .5:.3f}) {{Gain of the multi-agent systems (pp, 95\% confidence interval)}};")
    y = -H - .95
    for x, c, t in ((2.7, "up", "more accurate"), (5.3, "worse", "less accurate"), (7.8, "unclear", "no clear difference")):
        o.append(rf"\fill[{c}] ({x},{y:.3f}) circle[radius=.085];\node[anchor=west,text=sec,font=\fs{{6}}] at ({x + .18:.3f},{y:.3f}) {{{t}}};")
    return o

def fig_st065():
    o = []; R = rd(ROOT / "analysis/outputs/difficulty_model_framework/st065_same_run_paired_gains.csv")
    U = {r["model"]: r for r in rd(ROOT / "tables/rq3_st065_uncertainty.csv")}
    V = {(r["model"], r["framework"], r["tier"]): float(r["gain_pp"]) for r in R if r["gain_pp"]}; N = {r["tier"]: r["paired_items"] for r in R}
    models = sorted(U, key=lambda m: -float(U[m]["mean_gain_pp"])); name = {"gpt-4o": "GPT-4o", "gpt-4o-mini": "GPT-4o-mini"}; rh = .78; H = rh * len(models)
    for t, x0, w, lo, hi, ticks in (("hard", 2.1, 6.3, -20, 32, (-20, -10, 0, 10, 20, 30)), ("medium", 9.1, 3.8, -8, 80, (0, 20, 40, 60, 80))):
        X = lambda v: x0 + (v - lo) / (hi - lo) * w
        o.append(rf"\fill[plane] ({x0:.3f},0) rectangle ({x0 + w:.3f},{-H:.3f});")
        for q in ticks:
            o.append(rf"\draw[{'sec' if q == 0 else 'grid'},line width={'.7' if q == 0 else '.4'}pt] ({X(q):.3f},0)--({X(q):.3f},{-H:.3f});\node[anchor=north,text=sec,font=\fs{{6}}] at ({X(q):.3f},{-H - .08:.3f}) {{{num(q, 0, True)}}};")
        o.append(rf"\node[anchor=west,font=\bfseries\fs{{8}}] at ({x0:.3f},.24) {{{'a' if t == 'hard' else 'b'}\quad {t.capitalize()} questions \normalfont\color{{sec}}\fs{{7}}($n={N[t]}$)}};")
        for i, m in enumerate(models):
            yc = -(i + .5) * rh; a, b = V[(m, "MedAgents", t)], V[(m, "MDAgents", t)]
            if t == "hard":
                o.append(rf"\node[anchor=east,font=\fs{{7}}] at (1.95,{yc:.3f}) {{{name.get(m, m)}}};")
                l, h, c = (float(U[m][k]) for k in ("ci_lo", "ci_hi", "mean_gain_pp"))
                o.append(rf"\draw[base,line width=5pt] ({X(l):.3f},{yc:.3f})--({X(h):.3f},{yc:.3f});\draw[ink,line width=1.1pt] ({X(c):.3f},{yc - .15:.3f})--({X(c):.3f},{yc + .15:.3f});")
            else: o.append(rf"\draw[base,line width=.9pt] ({X(a):.3f},{yc:.3f})--({X(b):.3f},{yc:.3f});")
            same = abs(a - b) < 1e-9
            for v, c, dy in ((a, "up", .075 if same else 0), (b, "aqua", -.075 if same else 0)):
                o.append(rf"\fill[white] ({X(v):.3f},{yc + dy:.3f}) circle[radius=.115];\fill[{c}] ({X(v):.3f},{yc + dy:.3f}) circle[radius=.085];")
        o.append(rf"\node[text=sec,font=\fs{{7}}] at ({x0 + w / 2:.3f},{-H - .52:.3f}) {{Gain over zero-shot prompting (pp)}};")
    y = -H - 1.0
    o.append(rf"\fill[up] (2.2,{y}) circle[radius=.085];\node[anchor=west,text=sec,font=\fs{{6}}] at (2.38,{y}) {{MedAgents}};\fill[aqua] (4.0,{y}) circle[radius=.085];\node[anchor=west,text=sec,font=\fs{{6}}] at (4.18,{y}) {{MDAgents}};"
             rf"\draw[ink,line width=1.1pt] (5.8,{y - .12})--(5.8,{y + .12});\node[anchor=west,text=sec,font=\fs{{6}}] at (5.92,{y}) {{mean of the two}};\draw[base,line width=5pt] (8.0,{y})--(8.5,{y});\node[anchor=west,text=sec,font=\fs{{6}}] at (8.62,{y}) {{95\% confidence interval of the mean}};")
    return o

def build(name, body):
    d = OUT / "build"; d.mkdir(exist_ok=True); (d / f"{name}.tex").write_text(PRE + "\n".join(body) + POST, encoding="utf-8", newline="\n")
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{name}.tex"], cwd=d, capture_output=True, text=True, errors="replace")
    if r.returncode: sys.exit(f"{name}: " + "\n".join(l for l in r.stdout.splitlines() if l.startswith(("!", "l.")))[:800])
    for t in (OUT, PAPER):
        for i in range(15):  # an open viewer can hold the file briefly
            try: (t / f"{name}.pdf").write_bytes((d / f"{name}.pdf").read_bytes()); break
            except OSError: time.sleep(1)
        else: sys.exit(f"locked: {t / name}.pdf")
    return name

if __name__ == "__main__":
    S = load(); assert len(S) == 24, len(S)
    # statements of the manuscript (Results, RQ2; caption of the MedAgents figure)
    peak = lambda k: max(S[k]["pts"], key=S[k]["pts"].get)
    assert {b: peak(("ST041", "question", b)) for b in ("MedQA", "MedMCQA", "MMLU (aggregate)", "PubMedQA")} == {"MedQA": 5, "MedMCQA": 5, "MMLU (aggregate)": 5, "PubMedQA": 4}
    assert all(peak(("ST041", "option", b)) == 2 for b in ("MedQA", "MedMCQA", "MMLU (aggregate)", "PubMedQA"))
    assert all(v["pts"][max(v["pts"])] < max(v["pts"].values()) for k, v in S.items() if k[0] == "ST041" and k[1] != "table"), "every curve must end below its peak"
    J = {"rq2_medagents_curves": fig_medagents(S), "rq2_other_curves": fig_others(S), "rq2_gain_per_agent": fig_steps(S), "rq3_st063_gain": fig_st063(), "rq3_st065_gain": fig_st065()}
    with ThreadPoolExecutor(5) as ex: print(*ex.map(lambda kv: build(*kv), J.items()))
