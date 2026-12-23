#!/usr/bin/env python3
"""Build the blinded agent_check/ package (step 0 of the AI re-check).

Rules: see "第 0 步：盲化数据包生成方案.md" next to this file.

E1_items.csv goes to key/stage2/, not shared/: its primary rows name the baselines the original
pipeline chose, which is what E2 asks the agents to choose for themselves. Hand it out only after
an agent has finished E2.

Reads the repository, never writes to it. Standard library only.
"""
import argparse, collections, csv, glob, hashlib, json, random, re, shutil, sys
from pathlib import Path

csv.field_size_limit(10**9)
SEED = 20261222
AGREED = "both reviewers agreed"
ID_RE = re.compile(r"(?<![A-Za-z0-9])(?:R[0-9]{5}|ST[0-9]{3})(?![A-Za-z0-9])")
CRITERIA = ["screening/reviewer_instructions_v2.md", "screening/fulltext_instructions_v2.md",
            "extraction/schema_v1.6.json", "protocol/codebook_v1.0.md",
            "extraction/row_grain_ruling_v1.md", "protocol/rob_instrument_v3_4.md",
            "verification/rob_rules_consolidated.md"]
POOLS = {"S1": "screening/S1/pool_dev_v3_no_openalex.jsonl", "S2": "screening/S2/pool.jsonl",
         "S2b": "screening/S2b/pool.jsonl", "S3": "screening/S3/pool.jsonl"}
# Local full texts that the repository indexes do not link (matched by DOI and title).
EXTRA_FULLTEXT = {"R05022": ["documents/fulltext_pmc/PMC13324710.xml", "documents/fulltext_pmc/PMC13324710.txt"]}
EXPECT = {"S1": 191, "S2": 275, "S3": 160, "E1": 405, "E2": 201, "ROB": 10}


def die(msg):
    sys.exit("STOP: " + msg)


def norm(t):
    return re.sub(r"\W+", "", (t or "").lower())


def main():
    ap = argparse.ArgumentParser()
    for a in ("--repo", "--fulltext-root", "--out"):
        ap.add_argument(a, required=True, type=lambda p: Path(p).expanduser().resolve())
    a = ap.parse_args()
    repo, ftroot, out = a.repo, a.fulltext_root, a.out
    for root in (repo, ftroot):
        if out == root or root in out.parents:
            die(f"--out must be outside {root}")
    if out.exists() and any(out.iterdir()):
        die(f"{out} is not empty")

    def rd(p):
        with open(repo / p, encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))

    def jl(p):
        with open(repo / p, encoding="utf-8") as f:
            return {r["record_id"]: r for r in map(json.loads, filter(str.strip, f))}

    # ---------------------------------------------------------------- load and validate everything
    pools = {k: jl(p) for k, p in POOLS.items()}
    index = {r["record_id"]: r for r in rd("screening/S3/fulltext_index.csv")}
    reports = rd("extraction/v2/included_reports.csv")
    report = {r["record_id"]: r for r in reports}
    groups = {r["record_id"]: r for r in rd("screening/S3/study_groups.csv")}
    warnings = []

    def meta(rid, order, given=None):
        """Title/abstract/year/venue: the stage's own table first, then pools in the given order."""
        res = {}
        for src in [given or {}] + [pools[p].get(rid, {}) for p in order]:
            for k in ("title", "abstract", "year", "venue"):
                if not res.get(k) and src.get(k):
                    res[k] = str(src[k])
        if not res.get("title"):
            die(f"no title for {rid}")
        return {k: res.get(k, "") for k in ("title", "abstract", "year", "venue")}

    def s3_meta(rid):
        # S3_final reuses R05021-R05031 for papers added in the 2026-12 rescreen; in the S1/S2/backlog
        # pools those IDs are different papers. Only S3-stage sources may name an S3 record.
        for src in (pools["S3"].get(rid), report.get(rid), groups.get(rid)):
            if src and src.get("title"):
                return {"title": src["title"], "year": str(src.get("year") or "")}
        die(f"no S3-stage title for {rid}")

    primary = rd("paper/npj-Digital-Medicine/tables/si_primary_comparisons.csv")
    pkeys = {(r["condition"], r["baseline_config"]) for r in primary}
    recon = []
    for f in sorted(glob.glob(str(repo / "extraction/v2/reconciled/ST*.csv"))):
        recon += rd(Path(f).relative_to(repo))
    rkey = lambda r: (r["cond_id"], r["baseline_config"])
    if len({rkey(r) for r in recon}) != len(recon):
        die("cond_id + baseline_config is not unique in reconciled rows")
    recon.sort(key=rkey)
    prim = [r for r in recon if rkey(r) in pkeys]
    if not (len(prim) == len(primary) == 255):
        die(f"primary rows: {len(prim)} matched, {len(primary)} listed, expected 255")
    pacc = {(r["condition"], r["baseline_config"]): r for r in primary}
    for r in prim:
        p = pacc[rkey(r)]
        if (r["study_id"], float(r["acc_mas"]), float(r["acc_baseline"])) != \
           (p["study"], float(p["acc_mas"]), float(p["acc_baseline"])):
            warnings.append(f"primary table differs from reconciled row: {rkey(r)}")

    tex = (repo / "paper/npj-Digital-Medicine/parts/05_methods.tex").read_text(encoding="utf-8")
    m = re.search(r"\\emph\{Matched baseline\.\}.*?(?=\n[ \t]*\n)", tex, re.S)
    if not m:
        die("no 'Matched baseline.' paragraph in 05_methods.tex")
    para = re.sub(r"(?<!\\)%.*", "", m.group(0)).replace("\\emph{Matched baseline.}", "")
    para = re.sub(r"\s+", " ", para).strip()
    if "\\" in para:
        warnings.append("LaTeX commands remain in matched_baseline.md")

    rng = random.Random(SEED)
    pick = lambda ids, n: rng.sample(sorted(ids), n)
    items, keys, strata = {}, {}, {}

    def number(rows, prefix, width=3):
        rng.shuffle(rows)
        for i, r in enumerate(rows, 1):
            r["item_id"] = f"{prefix}{i:0{width}d}"
        return rows

    # ---------------------------------------------------------------- S1, S2
    def screen(name, prefix, base, final, order, cols):
        have = {r["record_id"] for r in base}
        if len(have) != len(base):
            die(f"duplicate records in the {name} spot-check")
        adv = {r["record_id"]: r["advance"] == "True" for r in final}
        if any(adv.get(i) for i in have):
            die(f"{name} spot-check contains advanced records")
        rows = [dict(meta(r["record_id"], order, r), record_id=r["record_id"], stratum="excluded_sample",
                     original_advance=adv.get(r["record_id"], False)) for r in base]
        rows += [dict(meta(i, order), record_id=i, stratum="decoy_advanced", original_advance=True)
                 for i in pick([i for i, v in adv.items() if v and i not in have], 20)]
        number(rows, prefix)
        items[name] = (cols, rows)
        keys[name] = (["item_id", "record_id", "stratum", "original_advance"], rows)
        strata[name] = dict(collections.Counter(r["stratum"] for r in rows))

    screen("S1", "T", rd("screening/S1/arb_spotcheck_S1.csv"), rd("screening/S1/S1_merged.csv"),
           ["S1", "S2"], ["item_id", "title", "year", "venue"])
    screen("S2", "A", rd("screening/S2/arb_spotcheck_S2.csv") + rd("screening/S2b/arb_spotcheck_S2b.csv"),
           rd("screening/S2/S2_final.csv"), ["S2b", "S2", "S1"],
           ["item_id", "title", "abstract", "year", "venue"])

    # ---------------------------------------------------------------- S3
    final = {r["record_id"]: r for r in rd("screening/S3/S3_final.csv")}
    chosen = {i: "not_simple_agreement" for i, r in final.items() if r["settled_by"] != AGREED}
    codes = collections.defaultdict(list)
    for i, r in final.items():
        if r["settled_by"] == AGREED and r["include"] == "False":
            codes[r["reason_code"]].append(i)
    total, target, floor = sum(map(len, codes.values())), 60, 3
    quota = {c: min(len(v), floor) for c, v in codes.items() if len(v) * target / total <= floor}
    big = {c: len(v) for c, v in codes.items() if c not in quota}
    left = target - sum(quota.values())
    exact = {c: left * n / sum(big.values()) for c, n in big.items()}
    quota.update({c: int(x) for c, x in exact.items()})
    for c in sorted(big, key=lambda c: (-(exact[c] % 1), c))[: target - sum(quota.values())]:
        quota[c] += 1
    for c in sorted(quota):
        chosen.update({i: f"agreed_exclude_{c}" for i in pick(codes[c], quota[c])})
    chosen.update({i: "agreed_include" for i in pick(
        [i for i, r in final.items() if r["settled_by"] == AGREED and r["include"] == "True"], 20)})
    rows = [dict(s3_meta(i), record_id=i, stratum=s, original_include=final[i]["include"],
                 original_reason_code=final[i]["reason_code"], original_settled_by=final[i]["settled_by"],
                 docs=[i]) for i, s in sorted(chosen.items())]
    number(rows, "F")
    items["S3"] = (["item_id", "title", "year", "fulltext_file"], rows)
    keys["S3"] = (["item_id", "record_id", "stratum", "original_include", "original_reason_code",
                   "original_settled_by"], rows)
    strata["S3"] = dict(collections.Counter(r["stratum"] for r in rows))

    # ---------------------------------------------------------------- E1, E2, ROB
    by_study = collections.defaultdict(list)
    for r in reports:
        by_study[r["study_id"]].append(r)

    def study(sid):
        rs = sorted(by_study[sid], key=lambda r: (r["pub_status"] != "published", r["record_id"]))
        if not rs:
            die(f"no report for {sid}")
        return {"study_id": sid, "study_label": rs[0]["title"], "docs": [r["record_id"] for r in rs]}

    def visible(r):
        return dict(study(r["study_id"]), mas_arm=r["arm_id"], backbone=r["backbone_id"],
                    benchmark=r["benchmark"], version=r["version"], split=r["split"], subset=r["subset"],
                    condition=f'{r["condition_id"]}; {r["prompt_strategy"]}; shots={r["n_shots"]}')

    ORIG = ["acc_mas", "acc_baseline", "delta_acc", "acc_location", "acc_source", "n_items", "n_options",
            "n_calls_per_q", "tokens_in", "tokens_out", "tokens_total", "usd", "R", "cost_metric_used",
            "cost_source", "acc_strongest_single_agent", "strongest_single_agent_config",
            "baseline_selection_level", "tie_group_id", "eg_id", "primary", "recon_source"]
    sample = [(r, "primary_analysis") for r in prim]
    for src, n in (("EA_only", 40), ("EB_only", 40), ("recon_added", 40), ("both", 30)):
        cand = {rkey(r): r for r in recon if rkey(r) not in pkeys and r["recon_source"] == src}
        sample += [(cand[k], f"other_{src}") for k in pick(cand, n)]
    rows = [dict(visible(r), baseline_config=r["baseline_config"], baseline_arm=r["baseline_arm_id"] if r["baseline_arm_id"].strip().lower() not in ("", "na") else "NA", cond_id=r["cond_id"], stratum=s,
                 **{"original_" + c: r[c] for c in ORIG}) for r, s in sample]
    number(rows, "V")
    base_cols = ["item_id", "study_label", "fulltext_file", "mas_arm", "backbone", "benchmark", "version",
                 "split", "subset", "condition"]
    items["E1"] = (base_cols + ["baseline_config", "baseline_arm"], rows)
    keys["E1"] = (["item_id", "study_id", "cond_id", "baseline_config", "baseline_arm", "stratum"]
                  + ["original_" + c for c in ORIG], rows)
    shown = lambda r: tuple(r[c] for c in ("study_id", "arm_id", "backbone_id", "benchmark", "version", "split",
                                           "subset", "condition_id", "prompt_strategy", "n_shots",
                                           "baseline_config", "baseline_arm_id"))
    seen = collections.Counter(map(shown, recon))
    vague = sum(seen[shown(r)] > 1 for r, _ in sample)
    if vague:
        die(f"{vague} E1 items fit more than one extracted row")
    strata["E1"] = dict(collections.Counter(r["stratum"] for r in rows))

    grp = collections.OrderedDict()
    for r in prim:
        k = tuple(r[c] for c in ("study_id", "arm_id", "backbone_id", "eg_id", "condition_id",
                                 "prompt_strategy", "n_shots"))
        grp.setdefault(k, []).append(r)
    join = lambda rs, c: " | ".join(sorted({r[c] for r in rs}))
    rows = [dict(visible(rs[0]), cond_ids=join(rs, "cond_id"), n_rows=len(rs),
                 original_matched_baselines=join(rs, "baseline_config"),
                 original_matched_baseline_arms=join(rs, "baseline_arm_id"),
                 original_baseline_selection_level=join(rs, "baseline_selection_level"),
                 original_strongest_sa_config=join(rs, "strongest_single_agent_config"),
                 original_strongest_sa_acc=join(rs, "acc_strongest_single_agent")) for rs in grp.values()]
    number(rows, "G")
    items["E2"] = (base_cols, rows)
    keys["E2"] = (["item_id", "study_id", "cond_ids", "n_rows", "original_matched_baselines",
                   "original_matched_baseline_arms", "original_baseline_selection_level", "original_strongest_sa_config",
                   "original_strongest_sa_acc"], rows)
    strata["E2"] = {"groups": len(rows)}

    rob = {}
    for f in sorted(glob.glob(str(repo / "protocol/rob_final_batch0*.csv"))):
        for r in rd(Path(f).relative_to(repo)):
            if r["study_id"] in rob:
                die(f'duplicate ROB row {r["study_id"]}')
            rob[r["study_id"]] = r
    doms = ["D1", "D2", "D3", "D4", "D5", "D6", "overall"]
    rows = [dict(study(s), **{"original_" + d: rob[s][d] for d in doms})
            for s in pick({r["study_id"] for r in prim}, 10)]
    number(rows, "B", 2)
    items["ROB"] = (["item_id", "study_label", "fulltext_file"], rows)
    keys["ROB"] = (["item_id", "study_id"] + ["original_" + d for d in doms], rows)
    strata["ROB"] = {"studies": len(rows)}

    counts = {k: len(v[1]) for k, v in items.items()}
    if counts != EXPECT:
        die(f"item counts {counts} differ from {EXPECT}")

    # ---------------------------------------------------------------- write
    for d in ("shared/criteria", "shared/items", "shared/fulltext", "author1", "author2", "author3", "key/stage2"):
        (out / d).mkdir(parents=True, exist_ok=True)

    def write(path, cols, rows):
        with open(out / path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)

    docs = sorted({d for _, rs in items.values() for r in rs for d in r.get("docs", [])})
    rng.shuffle(docs)
    code = {d: f"D{i:03d}" for i, d in enumerate(docs, 1)}
    ftkey, missing = [], []
    for d in docs:
        idx = index.get(d, {})
        tried, got = [], {}
        for rel in (idx.get("file"), idx.get("text_file"), pools["S3"].get(d, {}).get("text_file"),
                    report.get(d, {}).get("text_file"), *EXTRA_FULLTEXT.get(d, [])):
            if not rel or rel in tried:
                continue
            tried.append(rel)
            src, ext = ftroot / rel, Path(rel).suffix.lower()
            if "digests" in Path(rel).parts or not src.is_file() or src.stat().st_size == 0:
                continue
            if ext in got:
                warnings.append(f"{code[d]}: second {ext} source ignored: {rel}")
                continue
            shutil.copyfile(src, out / "shared/fulltext" / (code[d] + ext))
            got[ext] = rel
        row = {"doc_code": code[d], "record_id": d, "title": s3_meta(d)["title"],
               "copied": " | ".join(code[d] + e for e in got), "sources": " | ".join(got.values()),
               "paths_tried": " | ".join(tried)}
        ftkey.append(row)
        if not got:
            missing.append(row)

    for name, (cols, rs) in items.items():
        for r in rs:
            if "docs" in r:
                r["fulltext_file"] = ";".join(code[d] for d in r["docs"])
        write(f'{"key/stage2" if name == "E1" else "shared/items"}/{name}_items.csv', cols, rs)
        write(f"key/key_{name}.csv", keys[name][0], rs)
    write("key/key_fulltext.csv", ["doc_code", "record_id", "title", "copied", "sources", "paths_tried"], ftkey)
    write("key/missing_fulltext.csv", ["doc_code", "record_id", "title", "paths_tried"], missing)

    hidden = {}
    for p in CRITERIA:
        text, n = ID_RE.subn("[ID hidden]", (repo / p).read_text(encoding="utf-8"))
        (out / "shared/criteria" / Path(p).name).write_text(text, encoding="utf-8")
        hidden[Path(p).name] = n
    (out / "shared/criteria/matched_baseline.md").write_text("# Matched baseline\n\n" + para + "\n", encoding="utf-8")

    summary = {"seed": SEED, "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "counts": counts, "strata": strata, "fulltexts_needed": len(docs),
               "fulltexts_missing": len(missing), "ids_hidden_in_criteria": hidden, "warnings": warnings}
    (out / "key/build_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
