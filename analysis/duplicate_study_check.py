"""Detect studies that are one experiment reported twice, using extracted values rather than text.

Text similarity cannot find a renamed, re-venued report of the same experiment: R02761 (ICASSP, "A
Self-Evolving Framework for Multi-Agent Medical Consultation") and R02924 (arXiv, "MDTeamGPT") have
title similarity 0.58 and abstract Jaccard 0.21 — far below the 0.82 grouping threshold — yet report
IDENTICAL baseline accuracies to one decimal across eight cells. An extractor found it by reading; a
threshold on prose never would.

Double-counting matters more here than it usually does: the main analysis is cluster-robust with the
STUDY as the unit, so one experiment entering twice both narrows the confidence interval and gives that
experiment double weight.

This compares extracted numbers instead. Two studies are flagged when they share several (benchmark,
baseline accuracy) pairs that agree to one decimal — the baseline arms are what a re-report copies
verbatim, since they are not the paper's own contribution.

Usage: python3 analysis/duplicate_study_check.py [--min-shared 3]
"""
from __future__ import annotations

import argparse
import csv
import re
import glob
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_rows() -> list[dict]:
    rows = []
    for f in sorted(glob.glob(str(ROOT / "extraction" / "v2" / "E?" / "batch_*.csv"))):
        side = "EA" if "/EA/" in f else "EB"
        for r in csv.DictReader(Path(f).open(encoding="utf-8")):
            r["_side"] = side
            rows.append(r)
    return rows


# Size tokens ("7b", "32b") and role words ("generator", "verifier") are shared by unrelated studies
# and must not count as a model match; what matters is the model NAME.
SIZE_TOKEN = re.compile(r"^\d+(\.\d+)?[bm]$")
NOISE = {"generator", "verifier", "frozen", "no", "snapshot", "snapshots", "identifier", "access",
         "date", "dates", "stated", "revision", "strings", "or", "and", "table", "size", "column",
         "all", "results", "were", "obtained", "using", "rl", "trained", "from", "na", "given",
         "family", "names", "only", "instruct", "chat", "turbo", "preview", "latest"}


def model_tokens(*fields) -> set:
    """Model-name tokens in a checkpoint/family string, with sizes and role words dropped.

    Two reports of ONE experiment name the same model; two studies whose accuracies merely coincide
    name different ones. Measured on the two live candidates: the true duplicate matched on 9 of 9
    shared values (both gpt-4-turbo), the coincidence on 1 of 3.
    """
    out = set()
    for f in fields:
        for tok in re.split(r"[^A-Za-z0-9.]+", (f or "").lower()):
            if len(tok) < 2 or tok in NOISE or SIZE_TOKEN.match(tok) or tok.isdigit():
                continue
            out.add(tok)
    return out


def num(s: str) -> float | None:
    try:
        v = float(str(s).strip())
        return v if v == v else None
    except (TypeError, ValueError):
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-shared", type=int, default=3)
    ap.add_argument("--min-cfg-ratio", type=float, default=0.5,
                    help="fraction of shared values whose baseline_config also matches; this is the "
                         "discriminating signal, not the raw count or the overlap fraction")
    args = ap.parse_args()

    rows = load_rows()
    if not rows:
        raise SystemExit("no extracted rows yet")

    # fingerprint = the set of (benchmark, baseline accuracy to 1 dp) a study reports
    fp: dict[str, set] = defaultdict(set)
    cfgs: dict[str, dict] = defaultdict(dict)
    provenance: dict[str, dict] = defaultdict(dict)
    ckpts: dict[str, dict] = defaultdict(dict)
    titles: dict[str, str] = {}
    # Use the CANONICAL cluster id, resolved through report_ids, not the extraction tables' own
    # study_id column. That column is what each extractor copied from the batch manifest and it lags
    # the grouping; keying on it would compare the two halves of an already-merged study against
    # itself and report a "duplicate" that is just the merge.
    canon = {}
    gpath = ROOT / "screening" / "S3" / "study_groups.csv"
    if gpath.exists():
        canon = {r["record_id"]: r["study_id"]
                 for r in csv.DictReader(gpath.open(encoding="utf-8")) if r.get("study_id")}
    for r in rows:
        recs = re.findall(r"R\d{5}", r.get("report_ids") or "")
        mapped = sorted({canon[x] for x in recs if x in canon})
        sid = mapped[0] if mapped else (r.get("study_id") or "")
        if not sid:
            continue
        titles.setdefault(sid, (r.get("benchmark") or "")[:1])
        b = num(r.get("acc_baseline"))
        if b is not None:
            key = ((r.get("benchmark") or "").lower().strip(), round(b, 1))
            fp[sid].add(key)
            # A shared baseline value has two possible causes, and they need opposite treatment:
            #   same experiment reported twice  -> one study, must be merged
            #   two studies citing one source   -> two studies, must NOT be merged
            # Whether the baseline was author-run or quoted discriminates them.
            cited = ("cited" in (r.get("baseline_config") or "").lower()
                     or "cited" in (r.get("baseline_numbers") or "").lower()
                     or "cited-from-other-paper" in (r.get("attribution_flag") or ""))
            provenance[sid][key] = "cited" if cited else "author_run"
            cfgs[sid][key] = (r.get("baseline_config") or "").strip().lower()
            ckpts[sid].setdefault(key, set()).update(
                model_tokens(r.get("model_checkpoint"), r.get("model_family")))

    sids = sorted(fp)
    hits = []
    for i, a in enumerate(sids):
        for b in sids[i + 1:]:
            shared = fp[a] & fp[b]
            # Counting shared values overcalls badly: baseline accuracies on one benchmark with one
            # popular backbone genuinely cluster (GPT-4 on MedQA sits near 85-90 in many papers), so
            # 3-9 coincidences across 76 studies are expected. What distinguishes a re-report is that
            # a LARGE FRACTION of both studies' baseline sets coincide, and that the baseline
            # CONFIGURATIONS match too, not just the numbers.
            overlap = len(shared) / min(len(fp[a]), len(fp[b])) if min(len(fp[a]), len(fp[b])) else 0
            # The discriminating signal is whether the same baseline CONFIGURATIONS produce the same
            # numbers, not how many numbers coincide. Measured on three known cases:
            #   same experiment, different title/venue : shared 9,  overlap 0.50, configs matched 8/9
            #   coincidence on popular backbones       : shared 8,  overlap 0.80, configs matched 2/8
            #   one study citing a benchmark paper     : shared 19, overlap 0.18, configs matched 8/19
            # Overlap fraction ranks these in the wrong order; the config-match RATIO ranks them right.
            cfg_a = {k: cfgs[a].get(k) for k in shared}
            cfg_b = {k: cfgs[b].get(k) for k in shared}
            cfg_match = sum(1 for k in shared if cfg_a.get(k) and cfg_a[k] == cfg_b[k])
            cfg_ratio = cfg_match / len(shared) if shared else 0
            ckpt_match = sum(1 for k in shared
                             if ckpts[a].get(k, set()) & ckpts[b].get(k, set()))
            ckpt_ratio = ckpt_match / len(shared) if shared else 0
            if (len(shared) >= args.min_shared and cfg_ratio >= args.min_cfg_ratio
                    and ckpt_ratio >= args.min_cfg_ratio):
                both_run = sum(1 for k in shared
                               if provenance[a].get(k) == "author_run"
                               and provenance[b].get(k) == "author_run")
                # NEVER assert "same experiment" from values alone. Measured counterexample:
                # R02761 (SeM-Agents, ICASSP) and R02924 (MDTeamGPT, arXiv) scored 0.89 config match
                # and 1.00 model match on 9 shared author-run baselines -- and are NOT the same study.
                # They are two papers from one lab (shared first author Kai Chen, senior author Yang
                # Gao, Nanjing University) reusing the same evaluation pipeline, and MDTeamGPT cites
                # SeM-Agents as a comparator. Identical baselines prove a SHARED BASELINE RUN, which
                # has three possible causes -- one study reported twice, one lab reusing its harness,
                # or one paper quoting another -- and value fingerprints cannot separate them.
                # Only identity evidence can: system name, title, and author list.
                verdict = ("STRONG candidate — verify identity (title, system name, AUTHOR LIST) "
                           "before merging; identical baselines alone do not establish one study"
                           if (cfg_ratio >= 0.7 and ckpt_ratio >= 0.7 and both_run >= args.min_shared)
                           else "weak candidate — read both papers")
                hits.append((a, b, len(shared), len(fp[a]), len(fp[b]), round(overlap, 2),
                             cfg_match, ckpt_match, both_run, verdict))
    hits.sort(key=lambda t: (-(t[6] / max(t[2], 1)), -t[2]))

    print(f"已提取行 {len(rows)}，带 study_id 的 study {len(sids)} 项")
    print(f"共享 ≥{args.min_shared} 个 (benchmark, 基线准确率) 对的 study 配对: {len(hits)}\n")
    for a, b, n, na, nb, ov, cm, km, br, verdict in hits:
        print(f"  {a} ~ {b}  共享 {n} (A {na} / B {nb})  配置一致 {cm}/{n}={cm/n:.2f}  "
              f"模型一致 {km}/{n}={km/n:.2f}  双方自跑 {br}")
        print(f"      → {verdict}")
    if not hits:
        print("  未发现可疑配对。注意：这只在两侧都已提取且基线值已填的情况下有效。")
    out = ROOT / "analysis" / "outputs"
    out.mkdir(parents=True, exist_ok=True)
    with (out / "duplicate_study_candidates.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["study_a", "study_b", "n_shared", "n_baselines_a", "n_baselines_b",
                    "overlap_fraction", "n_config_match", "n_model_match", "n_both_author_run",
                    "verdict"])
        for a, b, n, na, nb, ov, cm, km, br, verdict in hits:
            w.writerow([a, b, n, na, nb, ov, cm, km, br, verdict])
    print(f"\n-> {(out / 'duplicate_study_candidates.csv').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
