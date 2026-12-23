"""Emit every number the manuscript quotes as a LaTeX macro, derived from the pipeline.

Run:  python3 analysis/emit_numbers.py        ->  paper/latex/numbers.tex + numbers_manifest.json

Why this exists. This review has already produced four stale-number incidents: near-duplicate counts
carried over from a superseded dedup run, an included-report count that read 149 in one file, 138 in
another and 136 in the data, and pilot accuracy figures left in the manuscript after the underlying
rows changed. Every one came from a number being typed into prose once and then diverging from its
source. So the manuscript quotes NO literal figure: it uses a macro, this script regenerates the
macros from the pipeline, and a number that changes upstream changes in the paper or breaks the build.

Two guards:
  * `\\ProvisionalBanner` expands to a visible warning while any stage is incomplete, so a draft
    compiled mid-pipeline cannot be mistaken for a final one.
  * `numbers_manifest.json` records macro -> source file, so any figure in the paper can be traced.
"""
from __future__ import annotations

import csv
import glob
import json
import collections
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.dataset import ROOT, load_rows          # noqa: E402
from lib.selection import primary_spec           # noqa: E402
from lib.estimators import MID, summarise        # noqa: E402

OUT_TEX = ROOT / "paper" / "latex" / "numbers.tex"
MANIFEST = ROOT / "analysis" / "outputs" / "numbers_manifest.json"
macros: dict = {}
sources: dict = {}


def put(name: str, value, source: str, fmt: str | None = None) -> None:
    """Register one macro. Names are letters only -- TeX forbids digits in control sequences."""
    if not re.fullmatch(r"[A-Za-z]+", name):
        raise ValueError(f"macro name must be letters only: {name}")
    if fmt and isinstance(value, (int, float)):
        value = format(value, fmt)
    macros[name] = str(value)
    sources[name] = source


def flow_counts() -> dict:
    """Read the PRISMA counts from the script that derives them, never from prose."""
    try:
        r = subprocess.run([sys.executable, str(ROOT / "analysis" / "flow_counts.py")],
                           capture_output=True, text=True, timeout=180, cwd=ROOT)
    except Exception:
        return {}
    out = {}
    for line in r.stdout.splitlines():
        m = re.match(r"^(\w+)\s+(\d+)$", line.strip())
        if m:
            out[m.group(1)] = int(m.group(2))
    return out


def main() -> None:
    rows, problems = load_rows()
    manifest_recs = [r["record_id"] for r in
                     csv.DictReader((ROOT / "extraction" / "v2" / "included_reports.csv")
                                    .open(encoding="utf-8"))]
    groups = {r["record_id"]: r["study_id"] for r in
              csv.DictReader((ROOT / "screening" / "S3" / "study_groups.csv").open(encoding="utf-8"))}

    # ---- PRISMA flow -----------------------------------------------------------------------------
    fc = flow_counts()
    for key, macro in (("records_identified_total", "FlowIdentified"),
                       ("duplicates_removed", "FlowDuplicates"),
                       ("records_screened", "FlowScreened"),
                       ("s1_excluded", "FlowSOneExcluded"),
                       ("s2_excluded", "FlowSTwoExcluded"),
                       ("reports_sought", "FlowSought"),
                       ("reports_not_retrieved", "FlowNotRetrieved"),
                       ("reports_assessed", "FlowAssessed"),
                       ("s3_included_reports", "FlowIncludedReports"),
                       ("studies_included", "FlowIncludedStudies")):
        if key in fc:
            put(macro, fc[key], "analysis/flow_counts.py")

    put("MID", MID, "design/plan.md §1.2", ".1f")

    # ---- extraction completeness ----------------------------------------------------------------
    covered = {}
    for arm in ("EA", "EB"):
        got = set()
        for f in sorted(glob.glob(str(ROOT / "extraction" / "v2" / arm / "batch_*.csv"))):
            for r in csv.DictReader(open(f, newline="", encoding="utf-8")):
                got |= set(re.findall(r"R\d{5}", r.get("report_ids") or ""))
        covered[arm] = len(got & set(manifest_recs))
        put(f"Extracted{arm}", covered[arm], f"extraction/v2/{arm}/batch_*.csv")
    put("ExtractionTarget", len(manifest_recs), "extraction/v2/included_reports.csv")
    put("ExtractionRows", len(rows), "extraction/v2/*/batch_*.csv")

    # ---- per-arm primary estimates ---------------------------------------------------------------
    complete = True
    for arm in ("EA", "EB"):
        s = summarise([r for r in rows if r.arm == arm and primary_spec(r)], arm)
        if s.get("empty"):
            continue
        tag = "ArmA" if arm == "EA" else "ArmB"
        put(f"{tag}N", s["n"], "analysis/main_analysis.py")
        put(f"{tag}K", s["k"], "analysis/main_analysis.py")
        put(f"{tag}Median", s["study_median"], "analysis/main_analysis.py", "+.2f")
        put(f"{tag}RowMedian", s["median"], "analysis/main_analysis.py", "+.2f")
        put(f"{tag}CIlo", s["ci_lo"], "analysis/main_analysis.py", "+.2f")
        put(f"{tag}CIhi", s["ci_hi"], "analysis/main_analysis.py", "+.2f")
        put(f"{tag}NegStudies", s["studies_negative"], "analysis/main_analysis.py")
        put(f"{tag}PctAtMID", round(100 * s["n_at_least_mid"] / s["n"]), "analysis/main_analysis.py")
        if covered[arm] < len(manifest_recs):
            complete = False

    # ---- GRADE ------------------------------------------------------------------------------------
    # Deliberately NOT emitted: per-arm GRADE levels. They were computed before reconciliation and sit
    # at a different downgrade total from the settled rating, so having both available invites citing
    # the wrong one. The manuscript uses \GradeLevel / \GradeDown, from the reconciled table only.

    # ---- provisional banner ----------------------------------------------------------------------
    # These checks must name the artefacts the workflow actually produces. They originally looked for
    # a single risk_of_bias.csv and a reconcile_final.csv, neither of which the batched workflow ever
    # creates -- so the banner kept reporting "risk of bias incomplete" after all 134 studies were
    # rated. A stale completeness check is exactly how a draft gets mistaken for a final.
    pend = []
    if not complete:
        pend.append(f"提取未完成（E-A {covered['EA']}/{len(manifest_recs)}、"
                    f"E-B {covered['EB']}/{len(manifest_recs)}）")
    rated = set()
    for f in sorted((ROOT / "protocol").glob("rob_final_batch*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            if r.get("study_id"):
                rated.add(r["study_id"])
    n_studies = len(set(groups.values()))
    put("RoBRated", len(rated), "protocol/rob_final_batch*.csv")
    if len(rated) < n_studies:
        pend.append(f"偏倚风险评价未完成（{len(rated)}/{n_studies}）")
    recon = sorted((ROOT / "extraction" / "v2" / "reconciled").glob("ST*.csv"))
    put("Reconciled", len(recon), "extraction/v2/reconciled/ST*.csv")
    put("StudiesTotal", n_studies, "screening/S3/study_groups.csv")
    # Distinguish two very different kinds of incompleteness. Reconciliation of a study that
    # contributes no primary row affects the evidence map, not the estimate -- so saying flatly
    # "reconciliation incomplete" would overstate the provisionality of the headline figure, just as
    # omitting it would understate the state of the evidence map.
    from lib.dataset import load_reconciled as _lr                     # local: avoids import cycle
    _rec, _ = _lr()
    prim_studies = {r.study for r in _rec if primary_spec(r)}
    unrec_primary = [s for s in prim_studies if not (ROOT / "extraction" / "v2" / "reconciled"
                                                     / f"{s}.csv").exists()]
    put("PrimaryStudies", len(prim_studies), "analysis/main_analysis.py")
    if unrec_primary:
        pend.append(f"主分析研究核对未完成（缺 {len(unrec_primary)} 项）")
    elif len(recon) < n_studies:
        pend.append(f"证据地图核对未完成（{len(recon)}/{n_studies}；"
                    f"但贡献主分析的 {len(prim_studies)} 项已全部核对，主估计不受影响）")

    # GRADE level and the adjudicated bias distribution, so the manuscript never retypes them
    gp = ROOT / "analysis" / "outputs" / "grade_reconciled.json"
    if gp.exists():
        d = json.loads(gp.read_text(encoding="utf-8")).get("delta_acc") or {}
        if d:
            put("GradeLevel", d.get("level", "?"), "analysis/grade.py (reconciled)")
            put("GradeDown", d.get("total_down", 0), "analysis/grade.py (reconciled)")
    rob_counts = collections.Counter()
    for f in sorted((ROOT / "protocol").glob("rob_final_batch*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            rob_counts[r.get("overall", "").strip()] += 1
    for lvl, macro in (("low", "RoBLow"), ("some concerns", "RoBSome"), ("high", "RoBHigh")):
        put(macro, rob_counts[lvl], "protocol/rob_final_batch*.csv")
    put("ProvisionalCount", len(pend), "derived")
    banner = (r"\relax" if not pend else
              r"\begin{center}\fcolorbox{red}{yellow!20}{\parbox{0.92\linewidth}{\centering"
              r"\textbf{DRAFT — NOT FINAL.} " + "；".join(pend).replace("，", ", ") +
              r"。本稿中的数字为过程性结果，不得引用。}}\end{center}")
    macros["ProvisionalBanner"] = banner
    sources["ProvisionalBanner"] = "derived from pipeline completeness"

    OUT_TEX.parent.mkdir(parents=True, exist_ok=True)
    with OUT_TEX.open("w", encoding="utf-8") as fh:
        fh.write("% GENERATED by analysis/emit_numbers.py -- do not edit by hand.\n")
        fh.write("% Every figure the manuscript quotes is defined here and traced in\n")
        fh.write("% analysis/outputs/numbers_manifest.json. Regenerate after any pipeline change.\n\n")
        for k in sorted(macros):
            fh.write(f"\\newcommand{{\\{k}}}{{{macros[k]}}}%  <- {sources[k]}\n")
    MANIFEST.write_text(json.dumps({k: {"value": macros[k], "source": sources[k]}
                                    for k in sorted(macros)}, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"写出 {len(macros)} 个宏 -> {OUT_TEX.relative_to(ROOT)}")
    print(f"溯源清单 -> {MANIFEST.relative_to(ROOT)}")
    if pend:
        print("草稿横幅已启用，待完成：" + "；".join(pend))


if __name__ == "__main__":
    main()
