"""Consecutive agent-count curves, with exact and digitized evidence separated.

uv run --with matplotlib --with pymupdf python analysis/difficulty_feasibility/plot_agent_consecutive_gains.py
"""
from __future__ import annotations

import csv
import json
import urllib.request
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "analysis/outputs/agent_count_curves/consecutive"
SOURCE_URL = "https://aclanthology.org/2024.findings-acl.33.pdf"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def exact_series():
    rows = read_csv(ROOT / "extraction/v2/reconciled/ST048.csv")
    colors = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#6A51A3"]
    names = ["Claude 3 Haiku", "Claude 3.5 Haiku", "Claude 3 Sonnet",
             "Claude 3.5 Sonnet v2", "Claude 3.7 Sonnet"]
    selected = [r for r in rows if r["comparison_type"] == "A"
                and r["baseline_config"] == "zero-shot-CoT" and r["n_agents"] == "2"]
    assert len(selected) == 5
    result = []
    for r, color, label in zip(selected, colors, names):
        match = next(q for q in rows if q["comparison_type"] == "B"
                     and q["ablated_factor"] == "n_agents" and q["backbone_id"] == r["backbone_id"])
        assert float(match["acc_baseline"]) == float(r["acc_mas"])
        result.append(dict(
            study="ST048", system="Multi-agent debate", label=label, model=r["backbone_id"],
            benchmark="MedQA hard subset", panel=0, color=color,
            points=[(1,float(r["acc_baseline"])),(2,float(r["acc_mas"])),(3,float(match["acc_mas"]))],
            count_definition="total debating agents; N=1 is a separate CoT reference",
            value_type="reported table values via reconciled extraction",
            source="extraction/v2/reconciled/ST048.csv", source_location="Original report Table 1",
            limitations="N=1 CoT to N=2 debate changes the answering protocol; 50 author-selected hard questions; no N=4 result",
        ))
    return result


def digitized_series():
    path = ROOT / "tmp/pdfs/medagents_acl2024_source.pdf"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        urllib.request.urlretrieve(SOURCE_URL,path)
    doc = pymupdf.open(path)
    page = doc[6]
    drawings = page.get_drawings()
    page.get_pixmap(matrix=pymupdf.Matrix(2,2)).save(str(OUT / "source_page7_audit.png"))
    # Published Figure 3 is vector artwork. Calibrate each panel with the
    # actual horizontal gridlines (not the vertical position of axis text).
    grid_color = (0.3058823645,0.3803921640,0.4235294163)
    panel_specs = [(1,"question experts",7,50.,75.,70,175),
                   (2,"option experts",4,55.,75.,190,295)]
    palette = [("MedQA",(240/255,128/255,128/255),"#D55E00"),
               ("MedMCQA",(60/255,179/255,113/255),"#009E73"),
               ("PubMedQA",(100/255,149/255,237/255),"#0072B2"),
               ("MMLU (aggregate)",(1.,165/255,0.),"#B8860B")]
    audit = []
    result = []
    close = lambda a,b: a is not None and max(abs(x-y) for x,y in zip(a,b)) < 1e-5
    for panel, group, segments, low, high, ymin, ymax in panel_specs:
        grids = [d for d in drawings if close(d.get("color"),grid_color)
                 and ymin < d["rect"].y0 < ymax
                 and abs(d["rect"].height) < .001 and d["rect"].width > 150]
        y_low = max(d["rect"].y0 for d in grids)
        y_high = min(d["rect"].y0 for d in grids)
        assert len(grids) == (6 if panel == 1 else 5)
        for benchmark, rgb, plot_color in palette:
            candidates = [d for d in drawings if close(d.get("color"),rgb)
                          and len(d["items"]) == segments
                          and all(item[0] == "l" for item in d["items"])
                          and ymin < d["rect"].y0 < ymax and d["rect"].width > 140]
            assert len(candidates) == 1, (group,benchmark,len(candidates))
            items = candidates[0]["items"]
            points = [items[0][1]] + [item[2] for item in items]
            assert len(points) == segments + 1
            xs = [p.x for p in points]
            step = (xs[-1]-xs[0])/segments
            assert all(abs(x-(xs[0]+i*step)) < .002 for i,x in enumerate(xs))
            values = [round(low+(y_low-p.y)/(y_low-y_high)*(high-low),1) for p in points]
            audit.append(dict(panel=group,benchmark=benchmark,y_low=y_low,y_high=y_high,
                              accuracy_low=low,accuracy_high=high,
                              vector_points=[list(p) for p in points],accuracy_percent=values))
            result.append(dict(
                study="ST041",system="MedAgents",label=benchmark,model="not identified in Figure 3",
                benchmark=benchmark,panel=panel,color=plot_color,
                points=list(enumerate(values,1)),count_definition=group+" only, not total team size",
                value_type="digitized PDF vector coordinates; approximate to 0.1 percentage point",
                source=SOURCE_URL,source_location="Figure 3, PDF page 7, "+group+" panel",
                limitations="Other expert group remains present; role/domain composition may vary; MMLU is aggregate, not an individual medical subset; no run-level uncertainty",
            ))
    (OUT / "digitization_audit.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
    return result


def export(series):
    keys=["study","system","label","model","benchmark","count_definition","value_type",
          "source","source_location","limitations"]
    with (OUT/"accuracy_points.csv").open("w",newline="",encoding="utf-8") as f, \
         (OUT/"consecutive_gains.csv").open("w",newline="",encoding="utf-8") as g:
        pw=csv.DictWriter(f,keys+["n_agents_in_counted_group","accuracy_percent"])
        gw=csv.DictWriter(g,keys+["from_count","to_count","gain_pp_per_added_agent","contrast_type"])
        pw.writeheader();gw.writeheader()
        for s in series:
            meta={k:s[k] for k in keys}
            for n,a in s["points"]:
                pw.writerow(meta|dict(n_agents_in_counted_group=n,accuracy_percent=a))
            for (n0,a0),(n1,a1) in zip(s["points"],s["points"][1:]):
                assert n1-n0 == 1
                gw.writerow(meta|dict(from_count=n0,to_count=n1,
                    gain_pp_per_added_agent=round(a1-a0,1),
                    contrast_type="CoT single-agent reference versus debate" if s["panel"]==0 and n0==1 else "within-framework consecutive count change"))


def plot(series,marginal=True):
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,
                         "svg.fonttype":"none","pdf.fonttype":42})
    fig,axes=plt.subplots(1,3,figsize=(16,8.2),sharey=marginal)
    fig.subplots_adjust(left=.075,right=.985,bottom=.40,top=.76,wspace=.23)
    fig.suptitle("Gain for consecutive agent additions" if marginal else "Accuracy across consecutive agent counts",
                 x=.075,y=.96,ha="left",fontsize=23,fontweight="bold",color="#182C3D")
    fig.text(.075,.89,"Reported values and longer digitized curves; count definitions remain separate",fontsize=12,color="#526170")
    titles=["A  Total agents | exact values","B  Question experts | digitized","C  Option experts | digitized"]
    details=["ST048: MedQA hard subset, five models","ST041: MedAgents Figure 3 (top)","ST041: MedAgents Figure 3 (bottom)"]
    for i,ax in enumerate(axes):
        ax.set_facecolor("#FAFBFD")
        ax.set_title(titles[i],loc="left",pad=27,fontsize=12.5,fontweight="bold")
        ax.text(0,1.035,details[i],transform=ax.transAxes,fontsize=9.5,color="#526170")
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y",color="#DCE2E8",lw=.7);ax.set_axisbelow(True)
        if marginal:
            ax.set_xticks(range(1,8),[f"{n}→{n+1}" for n in range(1,8)])
            ax.set_xlim(.65,7.35);ax.set_ylim(-8.5,8.5);ax.axhline(0,color="#66737F",lw=1.1)
            ax.set_xlabel("Consecutive count transition",labelpad=10)
        else:
            ax.set_xticks(range(1,9));ax.set_xlim(.6,8.4);ax.set_ylim(45,95)
            ax.set_xlabel("Number in counted group",labelpad=10)
        end = [2,7,4][i] if marginal else [3,8,5][i]
        if end < (7 if marginal else 8):
            ax.axvspan(end+.5,7.35 if marginal else 8.4,color="#EBEDF0",alpha=.8)
            ax.text(end+.75,.5,"Not reported",transform=ax.get_xaxis_transform(),
                    rotation=90,va="center",fontsize=10,color="#7F8993")
        for j,s in enumerate(q for q in series if q["panel"]==i):
            x,y=zip(*s["points"])
            if marginal:
                x=x[:-1];y=[round(b-a,1) for a,b in zip(y,y[1:])]
            # Different dash/marker patterns expose coincident model series.
            ax.plot(x,y,color=s["color"],marker=["o","s","^","D","v"][j],
                    linestyle=["-","--","-.",":","-"][j],lw=2,ms=6,
                    markeredgecolor="white",markeredgewidth=.7,label=s["label"])
            if i==0 and marginal:
                ax.scatter([1],[y[0]],s=60,facecolor="white",edgecolor=s["color"],zorder=5,marker=["o","s","^","D","v"][j])
        ax.legend(loc="upper left",bbox_to_anchor=(-.02,-.22),frameon=False,fontsize=9.5)
    axes[0].set_ylabel("Accuracy change (percentage points / added agent)" if marginal else "Accuracy (%)",labelpad=10)
    fig.text(.075,.17,"A: N=1 is the CoT single-agent reference; the 1→2 step also introduces the debate protocol.",fontsize=10,color="#182C3D")
    fig.text(.075,.13,"B–C: one question/option expert is not a one-agent system; the other expert group remains present.\n"
             "Digitized values are approximate (0.1 pp precision); source Figure 3 does not identify its model. MMLU is aggregate.",
             fontsize=9.5,color="#526170",linespacing=1.45)
    fig.text(.075,.055,"Only observed consecutive steps are plotted. No interpolation, pooled curve, fixed-budget claim, or significance test.\n"
             "Sources: ST048 reconciled Table 1; MedAgents (ACL 2024) Figure 3. Supplemental visualization; formal review extraction unchanged.",
             fontsize=9,color="#526170",linespacing=1.45)
    stem="consecutive_gain_per_agent" if marginal else "consecutive_accuracy"
    for ext in ["png","svg","pdf"]:
        fig.savefig(OUT/f"{stem}.{ext}",dpi=210,facecolor="white")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    series=exact_series()+digitized_series()
    export(series)
    plot(series,True);plot(series,False)
    (OUT/"README.md").write_text(
        "# Consecutive agent-count visualization\n\n"
        "Panel A: ST048 reports CoT single-agent and two-/three-agent debate results for five models on "
        "50 author-selected hard MedQA questions. N=1 is a baseline reference, not a documented execution "
        "of the identical debate framework at N=1. The 1-to-2 comparison also changes protocol. No N=4 "
        "point is inferred. These five models belong to one study, not five independent studies.\n\n"
        "Panels B and C: eight digitized series from the final ACL 2024 MedAgents Figure 3. "
        "Vector polyline vertices are calibrated against the original horizontal gridlines; calibration "
        "and raw coordinates are in digitization_audit.json. Accuracy is rounded to 0.1 percentage point "
        "before differences are calculated; this is display precision, not an uncertainty interval. "
        "Question experts range from 1 to 8; option experts from 1 to 5. Neither is total team size. "
        "The figure does not identify the model, and MMLU is aggregate; these curves must not be "
        "silently promoted to homogeneous, strictly eligible main-analysis evidence. Role/domain "
        "composition may also vary. Original source: https://aclanthology.org/2024.findings-acl.33.pdf\n\n"
        "No missing count is interpolated; no per-item or run uncertainty is invented. No formal "
        "extraction file or manuscript is changed. No pooled estimate or saturation threshold is fitted.\n",
        encoding="utf-8")
    print("Series:",len(series),"; point count:",sum(len(s["points"]) for s in series))
    for s in series:
        print(s["study"],s["label"],s["count_definition"],s["points"])
    print(OUT)


if __name__=="__main__":
    main()
