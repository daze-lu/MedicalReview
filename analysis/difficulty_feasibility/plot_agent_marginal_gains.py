"""Plot observed accuracy changes per added agent; no smoothing or pooled estimate.

Run from any directory:
    uv run --with matplotlib python analysis/difficulty_feasibility/plot_agent_marginal_gains.py

MedAgents Table 7 points are a source-checked supplement, not a change to the
review's reconciled extraction or inclusion decisions.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "analysis/outputs/agent_count_curves"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def load_series():
    series = []
    groups = defaultdict(list)
    for row in read_csv(ROOT / "analysis/difficulty_feasibility/agent_count_st129_pubmedqa_points.csv"):
        groups[(int(row["n_rounds"]), row["summarized"] == "true")].append(row)
    for rounds, summarized in sorted(groups):
        rows = sorted(groups[(rounds, summarized)], key=lambda r: int(r["n_agents"]))
        series.append(dict(
            study="ST129", system="Society of Mind", benchmark="PubMedQA",
            model="GPT-3.5-turbo", panel=0,
            configuration=f"{rounds} rounds, " + ("summary" if summarized else "no summary"),
            count_definition="debating agents",
            points=[(int(r["n_agents"]), float(r["accuracy_percent"])) for r in rows],
            source=rows[0]["source"], location="Appendix A.2, Table 3, PDF page 18",
            status="reconciled extraction", color="#0072B2" if not summarized else "#D55E00",
            linestyle="-" if rounds == 2 else "--", marker="o" if rounds == 2 else "s",
        ))

    # Direct transcription of the same-domain rows only; excludes six different domains.
    for benchmark, accuracies, color in [
        ("MedQA", [55.9, 57.5, 59.2], "#0072B2"),
        ("MedMCQA", [57.0, 57.3, 58.1], "#009E73"),
    ]:
        series.append(dict(
            study="ST041", system="MedAgents", benchmark=benchmark,
            model="GPT-3.5", panel=1, configuration=benchmark,
            count_definition="same-domain agents", points=list(zip([4, 5, 6], accuracies)),
            source="https://aclanthology.org/2024.findings-acl.33.pdf",
            location="Section 4.5, Table 7, PDF page 7",
            status="source-checked supplement; not yet in reconciled agent-count extraction",
            color=color, linestyle="-", marker="o",
        ))

    rows = [r for r in read_csv(ROOT / "extraction/v2/reconciled/ST074.csv")
            if r["comparison_type"] == "B" and r["ablated_factor"] == "n_agents"]
    base_accuracies = {float(r["acc_mas"]) for r in rows}
    assert len(base_accuracies) == 1 and len(rows) == 2
    points = {1: base_accuracies.pop()}
    for row in rows:
        count = next(n for n in (3, 5) if f"{n}_initial_experts" in row["baseline_arm_id"])
        points[count] = float(row["acc_baseline"])
    assert sorted(points) == [1, 3, 5]
    series.append(dict(
        study="ST074", system="KAMAC", benchmark="MedQA", model=rows[0]["backbone_id"],
        panel=2, configuration="MedQA", count_definition="initial experts (dynamic team)",
        points=sorted(points.items()), source="extraction/v2/reconciled/ST074.csv",
        location="Original report Table 3; reconciled n_agents rows",
        status="reconciled extraction", color="#7B4AB5", linestyle="-", marker="o",
    ))
    return series


def export_data(series):
    common = ["study", "system", "benchmark", "model", "configuration", "count_definition"]
    provenance = ["source", "location", "status"]
    point_fields = common + ["n_agents", "accuracy_percent"] + provenance
    gain_fields = common + ["from_agents", "to_agents", "accuracy_before_percent",
                            "accuracy_after_percent", "added_agents", "change_pp",
                            "gain_pp_per_added_agent"] + provenance
    with (OUT / "accuracy_points.csv").open("w", encoding="utf-8", newline="") as pf, \
         (OUT / "marginal_gains.csv").open("w", encoding="utf-8", newline="") as gf:
        pw, gw = csv.DictWriter(pf, point_fields), csv.DictWriter(gf, gain_fields)
        pw.writeheader()
        gw.writeheader()
        for s in series:
            metadata = {k: s[k] for k in common + provenance}
            for count, accuracy in s["points"]:
                pw.writerow(metadata | {"n_agents": count, "accuracy_percent": accuracy})
            for (n0, a0), (n1, a1) in zip(s["points"], s["points"][1:]):
                assert n1 > n0
                gw.writerow(metadata | dict(
                    from_agents=n0, to_agents=n1, accuracy_before_percent=a0,
                    accuracy_after_percent=a1, added_agents=n1-n0,
                    change_pp=round(a1-a0, 8),
                    gain_pp_per_added_agent=round((a1-a0)/(n1-n0), 8),
                ))


def plot(series, marginal):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "axes.titlesize": 13, "axes.labelsize": 11,
                         "svg.fonttype": "none", "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 3, figsize=(15.6, 7.6), sharey=marginal)
    fig.subplots_adjust(left=.075, right=.985, bottom=.39, top=.76, wspace=.25)
    title = "Gain per added agent" if marginal else "Accuracy at each tested agent count"
    subtitle = ("Adjacent-step gain = change in accuracy / number of agents added"
                if marginal else "Reported point estimates; each line holds its configuration fixed")
    fig.suptitle(title, x=.075, y=.965, ha="left", fontsize=23, fontweight="bold", color="#182C3D")
    fig.text(.075, .895, subtitle, fontsize=12, color="#526170")
    panel_titles = ["A  Society of Mind | PubMedQA", "B  MedAgents | same-domain agents",
                    "C  KAMAC | MedQA"]
    for i, ax in enumerate(axes):
        ax.set_title(panel_titles[i], loc="left", pad=22, fontweight="bold")
        ax.set_facecolor("#FAFBFD")
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#DCE2E8", linewidth=.7)
        ax.set_axisbelow(True)
        if marginal:
            ax.axhline(0, color="#66737F", lw=1.1)
            ax.set_ylim(-4.6, 5.8)
            ax.set_yticks([-4, -2, 0, 2, 4])
        for s in [s for s in series if s["panel"] == i]:
            if marginal:
                pairs = list(zip(s["points"], s["points"][1:]))
                x = list(range(len(pairs)))
                y = [(a1-a0)/(n1-n0) for (n0,a0),(n1,a1) in pairs]
                labels = [f"{n0} → {n1}" for (n0,_),(n1,_) in pairs]
                ax.set_xticks(x, labels)
                ax.set_xlim(-.18, 1.18)
            else:
                x, y = zip(*s["points"])
                ax.set_xticks(x)
            ax.plot(x, y, label=s["configuration"], color=s["color"],
                    linestyle=s["linestyle"], marker=s["marker"], markersize=7,
                    linewidth=2.2, markeredgecolor="white", markeredgewidth=.65)
            if i > 0:
                for xx, yy in zip(x, y):
                    value = f"{yy:+.2f}".rstrip("0").rstrip(".") if marginal else f"{yy:.2f}".rstrip("0").rstrip(".")
                    offset = -19 if i == 1 and s["benchmark"] == "MedMCQA" else 11
                    ax.annotate(value, (xx,yy), xytext=(0,offset), textcoords="offset points",
                                ha="center", color=s["color"], fontsize=10, fontweight="bold")
        if not marginal:
            ax.margins(x=.13, y=.18)
        ax.set_xlabel("Agent-count transition" if marginal else "Number of agents", labelpad=11)
        ax.legend(loc="upper left", bbox_to_anchor=(-.02,-.25), frameon=False,
                  fontsize=10, handlelength=2.5)
        if not marginal:
            ax.set_ylabel("Accuracy (%)")
    if marginal:
        axes[0].set_ylabel("Accuracy change per added agent\n(percentage points / agent)", labelpad=12)
    fig.text(.075, .145,
             "Positive = improved accuracy; zero = no observed change; negative = lower accuracy.",
             fontsize=11, color="#182C3D")
    fig.text(.075, .102,
             "Lines connect observed steps only. No smoothing, pooled effect, or fixed-total-budget comparison.\n"
             "Compatible uncertainty estimates were unavailable for these steps; no error bars or significance claims.",
             fontsize=9.5, color="#526170", linespacing=1.5)
    fig.text(.075, .035,
             "Sources: ST129 Table 3 (2/3/4 agents); MedAgents Table 7 (4/5/6 same-domain agents; supplemental extraction);\n"
             "ST074 Table 3 (1/3/5 initial experts; dynamic team). Different agent definitions remain separate.",
             fontsize=9, color="#526170", linespacing=1.4)
    stem = "gain_per_added_agent" if marginal else "accuracy_by_agent_count"
    for suffix in ("png", "svg", "pdf"):
        fig.savefig(OUT / f"{stem}.{suffix}", dpi=210, facecolor="white")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    series = load_series()
    export_data(series)
    plot(series, marginal=True)
    plot(series, marginal=False)
    (OUT / "README.md").write_text(
        "# Agent-count curves\n\n"
        "Gain per added agent is the adjacent change in accuracy (percentage points) "
        "divided by the adjacent change in agent count. Intervals are displayed explicitly; "
        "a KAMAC step from 1 to 3 is divided by 2. Connected points are visual guides, "
        "not a fitted response function. No pooled result, causal decomposition, "
        "uncertainty estimate, or optimal-agent threshold is inferred.\n\n"
        "Society of Mind includes every round-by-summary configuration in the local "
        "verified PubMedQA worksheet. MedAgents includes both same-domain benchmark "
        "series in Table 7; these were checked against the published ACL paper, but "
        "remain supplemental to the reconciled review extraction. KAMAC uses reconciled "
        "initial-expert ablations, not a fixed final team size. Source accuracy values "
        "retain the authors' rounding.\n\n"
        "The two CSV files contain all plotted values and their provenance. "
        "The manuscript and formal extraction tables were not changed.\n",
        encoding="utf-8",
    )
    for path in sorted(OUT.iterdir()):
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
