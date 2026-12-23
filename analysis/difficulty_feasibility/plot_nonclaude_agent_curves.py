"""Plot source-traceable non-Claude agent-count curves.

Run: uv run --with matplotlib --with pymupdf --with truststore python
     analysis/difficulty_feasibility/plot_nonclaude_agent_curves.py

New digitizations are exploratory, not amendments to the reconciled extraction.
"""
from __future__ import annotations

import csv
import hashlib
import json
import urllib.request
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "analysis/outputs/agent_count_curves/nonclaude"
TMP = ROOT / "tmp/pdfs"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def source_pdf(name, url):
    path = TMP / name
    if not path.exists() or not path.read_bytes().startswith(b"%PDF"):
        import truststore
        truststore.inject_into_ssl()
        data = urllib.request.urlopen(url, timeout=45).read()
        if not data.startswith(b"%PDF"):
            raise ValueError(f"Source is not PDF: {url}")
        path.write_bytes(data)
    return path


def pixel_points(image_path, xs, predicate, y_range, calibration):
    """Read marker centres from a native figure; retain the calibration audit."""
    array = np.asarray(Image.open(image_path).convert("RGB")).astype(float)
    points, audit = [], []
    ya, va, yb, vb = calibration
    for x in xs:
        y0, y1 = y_range
        mask = predicate(array[y0:y1, x-6:x+7, :])
        yy = np.where(mask)[0] + y0
        if len(yy) < 20:
            raise ValueError(f"Insufficient marker pixels at x={x}: {image_path}")
        center = (float(yy.min()) + float(yy.max())) / 2
        value = round(va + (center-ya)/(yb-ya)*(vb-va), 1)
        points.append(value)
        audit.append(dict(x_pixel=x, y_center=center, y_min=int(yy.min()),
                          y_max=int(yy.max()), pixels=int(len(yy)), accuracy_percent=value))
    return points, dict(calibration=calibration, image=str(image_path.relative_to(ROOT)), markers=audit)


def get_series():
    series, audits = [], []
    groups = defaultdict(list)
    source = ROOT / "analysis/difficulty_feasibility/agent_count_st129_pubmedqa_points.csv"
    for row in read_csv(source):
        groups[(int(row["n_rounds"]),row["summarized"]=="true")].append(row)
    for (rounds, summary), rows in sorted(groups.items()):
        series.append(dict(panel=0, study="ST129", model="GPT-3.5-Turbo", system="Society of Mind",
            benchmark="PubMedQA", label=f"{rounds} rounds, "+("summary" if summary else "no summary"),
            count_definition="debating agents", value_type="reported table values; reconciled",
            source=rows[0]["source"], location="Appendix A.2 Table 3, PDF page 18",
            notes="Same dataset and study across all four configurations; no N=1 framework execution inferred.",
            points=sorted((int(r["n_agents"]),float(r["accuracy_percent"])) for r in rows),
            color="#D55E00" if summary else "#0072B2", style="-" if rounds==2 else "--",
            marker="o" if rounds==2 else "s"))

    rows=[r for r in read_csv(ROOT/"extraction/v2/reconciled/ST074.csv")
          if r["comparison_type"]=="B" and r["ablated_factor"]=="n_agents"]
    assert len(rows)==2 and len({r["acc_mas"] for r in rows})==1
    points={1:float(rows[0]["acc_mas"])}
    for row in rows:
        n=next(n for n in (3,5) if f"{n}_initial_experts" in row["baseline_arm_id"])
        points[n]=float(row["acc_baseline"])
    series.append(dict(panel=1,study="ST074",model="GPT-4.1-mini",system="KAMAC",benchmark="MedQA",
        label="MedQA",count_definition="initial experts; team may expand dynamically",
        value_type="reported table values; reconciled",source="extraction/v2/reconciled/ST074.csv",
        location="Original report Table 3",notes="Two-agent intervals; no N=2 or N=4 initial-expert condition inferred.",
        points=sorted(points.items()),color="#6A51A3",style="-",marker="o"))

    llama_url="https://arxiv.org/pdf/2603.27150v1"
    path=source_pdf("medihive_arxiv_source.pdf",llama_url)
    doc=pymupdf.open(path)
    image=doc.extract_image(doc[7].get_images(full=True)[0][0])
    image_path=TMP/"medihive_figure_image_0.png"
    image_path.write_bytes(image["image"])
    assert (image["width"],image["height"])==(784,533)
    red=lambda p:(p[:,:,0]>160)&(p[:,:,1]<100)&(p[:,:,2]<100)
    blue=lambda p:(p[:,:,2]>130)&(p[:,:,0]<75)&(p[:,:,1]>80)&(p[:,:,1]<160)
    for benchmark,predicate,color,anchor in [("MedQA",red,"#D55E00",84.3),("PubMedQA",blue,"#0072B2",78.4)]:
        values,audit=pixel_points(image_path,[150,428,705],predicate,(60,460),(52,85,470,75))
        assert abs(values[1]-anchor)<=.15, "Digitization disagrees with the reported N=5 anchor"
        audits.append(dict(study="ST001",benchmark=benchmark,source=llama_url,**audit))
        series.append(dict(panel=2,study="ST001",model="Llama-3.1-70B-Instruct",system="MediHive",
            benchmark=benchmark,label=benchmark,count_definition="collaborating agents",
            value_type="digitized raster figure; approximate to 0.1 pp",source=llama_url,
            location="Author preprint v1, Figure 4, PDF page 8",
            notes="Journal section 4.4 confirms N=3/5/7 and peak at five. Numeric digitization is from the preprint, not the inaccessible journal graphic.",
            points=list(zip([3,5,7],values)),color=color,style="-",marker="o"))

    qwen_url="https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf"
    path=source_pdf("debate_vote_neurips2025_source.pdf",qwen_url)
    page=pymupdf.open(path)[4]
    drawings=page.get_drawings()
    # Published Figure 3: 0.800 and 1.000 axis tick marks, plus grey Pro.Medicine polyline.
    low,high=drawings[5]["rect"].y0,drawings[13]["rect"].y0
    candidates=[d for d in drawings if d.get("color") and
                max(abs(c-.498) for c in d["color"])<.002 and
                len(d["items"])==2 and d["rect"].width>100]
    assert len(candidates)==1
    items=candidates[0]["items"]
    vertices=[items[0][1]]+[item[2] for item in items]
    values=[round(80+(low-v.y)/(low-high)*20,2) for v in vertices]
    assert 78<values[0]<80 and values[0]<values[1]<values[2]
    audits.append(dict(study="AX2508.17536",benchmark="MMLU Professional Medicine",source=qwen_url,
                       y_at_80_percent=low,y_at_100_percent=high,
                       vector_points=[list(v) for v in vertices],accuracy_percent=values))
    series.append(dict(panel=3,study="AX2508.17536",model="Qwen2.5-7B-Instruct",system="Multi-agent debate",
        benchmark="MMLU Professional Medicine",label="Professional Medicine",count_definition="debating agents",
        value_type="digitized vector figure; approximate to 0.01 pp",source=qwen_url,
        location="Figure 3, PDF page 5; 7B model identified by main experimental setup",
        notes="N=1/3/5 only; fixed budget and precise Figure 3 round setting not established here; exploratory extraction not in formal review synthesis.",
        points=list(zip([1,3,5],values)),color="#0072B2",style="-",marker="o"))

    emr_url="https://aclanthology.org/2026.findings-aacl.188.pdf"
    path=source_pdf("emr_aacl2026_source.pdf",emr_url)
    doc=pymupdf.open(path)
    image=doc.extract_image(doc[13].get_images(full=True)[0][0])
    image_path=TMP/"emr_figure_image_0.png"
    image_path.write_bytes(image["image"])
    assert (image["width"],image["height"])==(1323,862)
    for panel,group,yrange,calibration in [(4,"question experts",(65,345),(71.5,85,337.5,70)),
                                          (5,"option experts",(470,740),(481.5,85,719,70))]:
        values,audit=pixel_points(image_path,[136,256,377,498,619],blue,yrange,calibration)
        audits.append(dict(study="ST083",benchmark="MedQA",group=group,source=emr_url,**audit))
        series.append(dict(panel=panel,study="ST083",model="Qwen3-8B",system="EMR",benchmark="MedQA",
            label="MedQA",count_definition=group+" only; not total team size",
            value_type="digitized raster figure; approximate to 0.1 pp",source=emr_url,
            location="Figure 5(a)" if panel==4 else "Figure 5(c)",
            notes="The experience library also grows with expert count. Figure caption says MedQA while other plotted benchmark lines are present; only the labelled MedQA line is extracted. Not a pure inference-only count effect.",
            points=list(enumerate(values,1)),color="#009E73" if panel==4 else "#D55E00",style="-",marker="o"))
    add_paper_metadata(series)
    paper_metadata={s["study"]:{k:s[k] for k in ["paper_title","record_id","id_type"]} for s in series}
    for audit in audits:
        audit.update(paper_metadata[audit["study"]])
    (OUT/"digitization_audit.json").write_text(json.dumps(audits,indent=2),encoding="utf-8")
    return series


def add_paper_metadata(series):
    """Use registered study IDs and existing search IDs without assigning new ones."""
    groups={r["study_id"]:r for r in read_csv(ROOT/"screening/S3/study_groups.csv")}
    triage={r["rid"]:r for r in read_csv(ROOT/"screening/triage.csv")}
    for s in series:
        if s["study"] in groups:
            row=groups[s["study"]]
            s.update(paper_title=row["title"].rstrip("."),record_id=row["record_id"],id_type="ST study ID")
        else:
            assert s["study"]=="AX2508.17536" and s["study"] in triage
            assert not any("debate or vote" in r["title"].lower() for r in groups.values())
            row=triage[s["study"]]
            s.update(paper_title=row["title"],record_id=s["study"],
                     id_type="AX search-record ID; no ST study ID assigned")


def export_data(series):
    keys=["study","record_id","id_type","paper_title","model","system","benchmark","label","count_definition","value_type","source","location","notes"]
    with (OUT/"accuracy_points.csv").open("w",encoding="utf-8",newline="") as pf, \
         (OUT/"gain_per_agent.csv").open("w",encoding="utf-8",newline="") as gf:
        pw=csv.DictWriter(pf,keys+["count","accuracy_percent"])
        gw=csv.DictWriter(gf,keys+["from_count","to_count","added_agents","accuracy_change_pp","gain_pp_per_added_agent","interval_type"])
        pw.writeheader();gw.writeheader()
        for s in series:
            meta={k:s[k] for k in keys}
            for n,a in s["points"]:
                pw.writerow(meta|dict(count=n,accuracy_percent=a))
            for (n0,a0),(n1,a1) in zip(s["points"],s["points"][1:]):
                assert n1>n0
                gw.writerow(meta|dict(from_count=n0,to_count=n1,added_agents=n1-n0,
                    accuracy_change_pp=round(a1-a0,5),gain_pp_per_added_agent=round((a1-a0)/(n1-n0),5),
                    interval_type="observed consecutive step" if n1-n0==1 else "average across a two-agent interval; not separate one-agent steps"))
    paper_keys=["study","record_id","id_type","paper_title","panels","models","source","location"]
    with (OUT/"paper_sources.csv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,paper_keys);writer.writeheader()
        for study in dict.fromkeys(s["study"] for s in series):
            subset=[s for s in series if s["study"]==study]
            writer.writerow({k:subset[0][k] for k in ["study","record_id","id_type","paper_title","source"]}|
                dict(panels=", ".join(chr(65+n) for n in sorted({s["panel"] for s in subset})),
                     models="; ".join(sorted({s["model"] for s in subset})),
                     location="; ".join(dict.fromkeys(s["location"] for s in subset))))
    (OUT/"source_files.json").write_text(json.dumps([
        dict(file=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        for p in [TMP/"medihive_arxiv_source.pdf",TMP/"debate_vote_neurips2025_source.pdf",TMP/"emr_aacl2026_source.pdf"]],indent=2),encoding="utf-8")


def plot(series,marginal):
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                         "svg.fonttype":"none","pdf.fonttype":42})
    fig,axes=plt.subplots(2,3,figsize=(15.5,13.6),sharey=True)
    fig.subplots_adjust(left=.075,right=.985,top=.85,bottom=.32,wspace=.23,hspace=.90)
    fig.suptitle("Gain per added agent: OpenAI and open-weight models" if marginal else
                 "Accuracy by agent count: OpenAI and open-weight models",
                 x=.075,y=.975,ha="left",fontsize=21,fontweight="bold",color="#182C3D")
    fig.text(.075,.925,"Separate panels preserve model, framework, benchmark, and count definitions",fontsize=11.5,color="#526170")
    titles=["A  ST129 | GPT-3.5-Turbo","B  ST074 | GPT-4.1-mini","C  ST001 | Llama-3.1-70B-Instruct",
            "D  AX2508.17536 | Qwen2.5-7B","E  ST083 | Qwen3-8B: question experts","F  ST083 | Qwen3-8B: option experts"]
    subtitles=["Society of Mind | PubMedQA | reported","KAMAC | MedQA | reported",
               "MediHive | preprint Fig. 4 | digitized","Debate | Professional Medicine | digitized",
               "EMR | MedQA | digitized","EMR | MedQA | digitized"]
    for i,ax in enumerate(axes.flat):
        ax.set_facecolor("#FAFBFD");ax.spines[["top","right"]].set_visible(False)
        ax.set_title(titles[i],loc="left",fontsize=10.6,fontweight="bold",pad=29)
        ax.text(0,1.035,subtitles[i],transform=ax.transAxes,fontsize=9,color="#526170")
        ax.grid(axis="y",color="#DCE2E8",lw=.7);ax.set_axisbelow(True)
        rows=[s for s in series if s["panel"]==i]
        for s in rows:
            if marginal:
                pairs=list(zip(s["points"],s["points"][1:]))
                xs=list(range(len(pairs)))
                ys=[(a1-a0)/(n1-n0) for (n0,a0),(n1,a1) in pairs]
                ax.set_xticks(xs,[f"{n0}→{n1}" for (n0,_),(n1,_) in pairs])
                ax.set_xlim(-.2,len(pairs)-.8)
            else:
                xs,ys=zip(*s["points"])
                ax.set_xticks(range(1,8));ax.set_xlim(.7,7.3)
            ax.plot(xs,ys,color=s["color"],marker=s["marker"],linestyle=s["style"],
                    lw=2,ms=6,label=s["label"],markeredgecolor="white",markeredgewidth=.65)
            if len(rows)==1 and marginal:
                for x,y in zip(xs,ys):
                    label=(f"{y:+.3f}" if i==3 else f"{y:+.2f}").rstrip("0").rstrip(".")
                    if i>=3:
                        label="≈"+label
                    ax.annotate(label,(x,y),xytext=(0,10),
                                textcoords="offset points",ha="center",fontsize=9,color=s["color"],fontweight="bold")
        if marginal:
            ax.axhline(0,color="#66737F",lw=1)
            ax.set_ylim(-4.8,5.9)
            ax.set_yticks([-4,-2,0,2,4])
            ax.set_xlabel("Observed count interval",labelpad=8)
        else:
            ax.set_ylim(60,95)
            ax.set_xlabel("Number in counted group",labelpad=8)
        if i%3==0:
            ax.set_ylabel("Accuracy change (pp / agent)" if marginal else "Accuracy (%)")
        ax.legend(loc="upper left",bbox_to_anchor=(-.015,-.24),frameon=False,fontsize=8.6)
    if marginal:
        note="Gain = accuracy change / agents added. B–D use two-agent interval averages; missing intermediate steps are not inferred."
    else:
        note="Markers are observed source points; connecting lines do not supply results for missing counts. All panels use the same y scale."
    fig.text(.075,.235,note,fontsize=9.3,color="#182C3D")
    fig.text(.075,.200,"B counts initial experts in a dynamic team. E–F count one expert group, and experience-library size also changes.\n"
             "C–F are approximate figure digitizations; C uses author preprint v1. No pooled curve, uncertainty bars, or saturation threshold is inferred.",
             fontsize=9,color="#526170",linespacing=1.45)
    fig.text(.075,.165,"Paper sources — identifiers from this review",fontsize=10,fontweight="bold",color="#182C3D")
    for y,panel,study in zip([.143,.121,.099,.077,.055],["A","B","C","D","E–F"],
                           ["ST129","ST074","ST001","AX2508.17536","ST083"]):
        item=next(s for s in series if s["study"]==study)
        fig.text(.075,y,f"{panel}  ·  {study}  —  {item['paper_title']}",fontsize=8.8,color="#263746")
    fig.text(.075,.027,"AX2508.17536 is an existing search-record ID; no ST study ID has been assigned to this paper. Source-table and figure locations are in paper_sources.csv.",
             fontsize=8.4,color="#526170")
    stem="nonclaude_gain_per_agent" if marginal else "nonclaude_accuracy"
    for ext in ["png","svg","pdf"]:
        fig.savefig(OUT/f"{stem}.{ext}",dpi=200,facecolor="white")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True,exist_ok=True);TMP.mkdir(parents=True,exist_ok=True)
    series=get_series();export_data(series);plot(series,True);plot(series,False)
    (OUT/"README.md").write_text(
        "# Non-Claude agent-count curves\n\n"
        "The CSV files contain every plotted point and adjacent tested-count difference, with source, "
        "location, count definition, extraction method, and limitations. Digitized figures are "
        "exploratory additions; the formal review extraction and manuscript were not changed.\n\n"
        "Panels A and B use reconciled author-reported table values. Panels C and D have only odd "
        "counts; their gains are averages over intervals of two added agents, not reconstructed "
        "one-agent increments. Panel C digitizes author preprint v1, Figure 4, since the journal "
        "graphic could not be recovered numerically. The journal confirms N=3,5,7 and a peak at five; "
        "the preprint's N=5 values agree with the reported table anchors (84.3 and 78.4).\n\n"
        "Panel D uses Figure 3's grey Professional Medicine polyline calibrated against the 80% "
        "and 100% axis ticks. Qwen2.5-7B is identified by the main experimental setup. Figure-specific "
        "round setting and equal-budget control are not established by this extraction.\n\n"
        "Panels E and F use the MedQA blue line only from EMR Figure 5(a,c). These vary question "
        "or option experts, not total team size. Experience-library size changes at the same time, "
        "so the curves do not isolate a pure inference-only agent-count effect. The caption says "
        "MedQA while the graphic contains other benchmark lines; no extra benchmark lines were used.\n\n"
        "Raster values are rounded to 0.1 percentage point; vector values to 0.01. Display precision "
        "is not a confidence interval. Raw marker coordinates, calibration and PDF checksums are "
        "provided. No point-level uncertainty, significance, pooled curve, missing point, or universal "
        "optimum is inferred.\n\n"
        "## Paper identifiers\n\n"
        "Panel A: ST129 (R04863). Panel B: ST074 (R02744). Panel C: ST001 (R00069). "
        "Panels E and F: ST083 (R02993). Titles are read directly from screening/S3/study_groups.csv. "
        "Panel D: AX2508.17536, the existing screening/triage.csv search-record identifier for "
        "Debate or Vote. This paper has no assigned ST identifier; no new identifier or inclusion "
        "decision has been created. paper_sources.csv gives the full title, identifier type, "
        "panel, model and numeric source location for all five papers.\n",
        encoding="utf-8")
    print("Series",len(series),"points",sum(len(s["points"]) for s in series))
    for s in series:print(s["model"],s["label"],s["points"])
    print(OUT)


if __name__=="__main__":
    main()
