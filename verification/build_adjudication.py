#!/usr/bin/env python3
"""Build author3's blinded disagreement files from the two finished checks.

  python3 -I verification/build_adjudication.py --stage 1    S1, S2, S3, E2, ROB (needs both STAGE1_DONE)
  python3 -I verification/build_adjudication.py --stage 2    E1                  (needs both DONE)

Nothing is written into agent_check/. The hand-over file goes to
<key>/author3_handoff/ and the x/y source map to <key>/adjudication/, so that
the preparer decides when author3 receives it. Rules: author3 plan,
section "什么算分歧". Standard library only.
"""
import argparse, csv, hashlib, json, random, re, sys
from collections import Counter
from pathlib import Path

SEED = 20261222
COLS = ["item_id", "task", "field", "value_x", "value_y", "location_x",
        "location_y", "notes_x", "notes_y"]
FILES = {"S1": "S1_decisions.csv", "S2": "S2_decisions.csv", "S3": "S3_decisions.csv",
         "E2": "E2_choice.csv", "ROB": "ROB.csv", "E1": "E1_values.csv"}
COSTS = ["calls_mas", "calls_base", "tokens_mas", "tokens_base", "usd_mas", "usd_base"]
NUM = re.compile(r"-?\d+(?:\.\d+)?")
SCALED = re.compile(r"(\d+(?:\.\d+)?)\s*([kKmM])\b")
IDS = re.compile(r"\bR\d{5}\b|\bST\d{3}\b")


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(path, cols, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)


def number(s):
    """First number in the cell, or None for NR/NA/text. '89.6 ± 1.0' -> 89.6; '56.05k' -> 56050."""
    s = (s or "").replace(",", "")
    m = SCALED.match(s.strip())
    if m:
        return round(float(m.group(1)) * (1e3 if m.group(2) in "kK" else 1e6), 4)
    m = NUM.search(s)
    return float(m.group()) if m else None


def percent(s, unit=None):
    v = number(s)
    if v is None:
        return None
    if unit == "fraction" or (unit is None and "%" not in s and v <= 1):
        v *= 100
    return round(v, 4)


def show(v):
    return "NR" if v is None else f"{v:g}" if abs(v) < 1e5 else str(v)


def differs(a, b, tol):
    if a is None or b is None:
        return (a is None) != (b is None)
    return abs(a - b) > tol + 1e-9


def parts(s):
    return [p.strip() for p in s.split(";") if p.strip()]


def compare_screen(task, a, b):
    adv = lambda r: "exclude" if r["decision"] == "no" else "advance"
    if adv(a) == adv(b):
        return
    side = lambda r: (adv(r), "title/abstract", "; ".join(
        [f"answer={r['decision']}"]
        + ([f"reason_code={r['reason_code']}"] if "reason_code" in r else [])) + ". " + r["notes"])
    yield "decision", side(a), side(b)


def compare_s3(a, b):
    if a["decision"] == b["decision"]:
        return
    side = lambda r: (r["decision"], r["evidence_location"],
                      f"reason_code={r['reason_code']}; in1_arm={r['in1_arm']}; "
                      f"peer_review_status={r['peer_review_status']}. {r['notes']}")
    yield "decision", side(a), side(b)


def compare_rob(a, b):
    for d in ["D1", "D2", "D3", "D4", "D5", "D6", "overall"]:
        if a[d] != b[d]:
            note = d + "_note" if d != "overall" else "notes"
            yield d, (a[d], "see notes", a[note]), (b[d], "see notes", b[note])


def compare_e2(a, b, base_a, base_b):
    def loc(base, item, names):
        hits = [r["location"] for r in base if r["item_id"] == item and r["baseline_name"].strip() in names]
        return "; ".join(dict.fromkeys(hits)) or "see notes"
    # Same type(s) but another configuration would also be a disagreement. That needs
    # reading: every such name pair is written to key/adjudication/E2_same_type_names.csv.
    if Counter(parts(a["matched_baseline_config"])) != Counter(parts(b["matched_baseline_config"])):
        side = lambda r, base: (
            f"{r['matched_baseline_config']} | {r['matched_baseline_name']}",
            loc(base, r["item_id"], parts(r["matched_baseline_name"])),
            f"selection_level={r['selection_level']}. {r['notes']}")
        yield "matched_baseline", side(a, base_a), side(b, base_b)
    pa, pb = percent(a["strongest_sa_acc"]), percent(b["strongest_sa_acc"])
    if differs(pa, pb, 0.1):
        side = lambda r, p, base: (
            show(p), loc(base, r["item_id"], parts(r["strongest_sa_name"])),
            f"strongest_sa={r['strongest_sa_config']} | {r['strongest_sa_name']}. {r['notes']}")
        yield "strongest_sa_acc", side(a, pa, base_a), side(b, pb, base_b)


def compare_e1(a, b):
    def side(r, value, loc):
        fig = "from_figure=yes. " if r["from_figure"] == "yes" else ""
        return value, r[loc], f"row_found={r['row_found']}. {fig}{r['notes']}"
    if a["row_found"] != b["row_found"]:
        yield "row_found", side(a, a["row_found"], "acc_location"), side(b, b["row_found"], "acc_location")
    for f in ["acc_mas", "acc_baseline"]:
        pa, pb = percent(a[f], a["acc_unit"]), percent(b[f], b["acc_unit"])
        if differs(pa, pb, 0.1):
            yield f + "_percent", side(a, show(pa), "acc_location"), side(b, show(pb), "acc_location")
    for f in ["n_items"] + COSTS:
        if differs(number(a[f]), number(b[f]), 0):
            loc = "acc_location" if f == "n_items" else "cost_location"
            yield f, side(a, a[f], loc), side(b, b[f], loc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, choices=[1, 2], required=True)
    ap.add_argument("--check", type=Path, default=Path.home() / "agent_check")
    ap.add_argument("--key", type=Path, default=Path.home() / "agent_check_key")
    o = ap.parse_args()
    authors = ["author1", "author2"]
    marker = "STAGE1_DONE" if o.stage == 1 else "DONE"
    waiting = [a for a in authors if not (o.check / a / marker).exists()]
    if waiting:
        sys.exit(f"STOP: no {marker} from {', '.join(waiting)}")

    tasks = ["S1", "S2", "S3", "E2", "ROB"] if o.stage == 1 else ["E1"]
    rng = random.Random(f"{SEED}-adjudication-{o.stage}")
    out, source, codes, names = [], [], [], []
    summary = {"seed": SEED, "stage": o.stage, "inputs_sha256": {}, "items": {}, "disagreements": {}}
    base = [read(o.check / a / "E2_baselines.csv") for a in authors] if o.stage == 1 else None

    for t in tasks:
        folder = o.check / "shared" / "items" if o.stage == 1 else o.key / "stage2"
        ids = [r["item_id"] for r in read(folder / f"{t}_items.csv")]
        got = []
        for a in authors:
            p = o.check / a / FILES[t]
            rows = read(p)
            if sorted(r["item_id"] for r in rows) != sorted(ids):
                sys.exit(f"STOP: {p} does not hold exactly the items of {t}")
            summary["inputs_sha256"][f"{a}/{FILES[t]}"] = hashlib.sha256(p.read_bytes()).hexdigest()
            got.append({r["item_id"]: r for r in rows})
        for i in sorted(ids):
            a, b = got[0][i], got[1][i]
            if t in ("S1", "S2"):
                found = compare_screen(t, a, b)
            elif t == "S3":
                found = compare_s3(a, b)
                if a["decision"] == b["decision"] == "exclude" and a["reason_code"] != b["reason_code"]:
                    codes.append({"item_id": i, "author1": a["reason_code"], "author2": b["reason_code"]})
            elif t == "ROB":
                found = compare_rob(a, b)
            elif t == "E2":
                found = compare_e2(a, b, *base)
                if (Counter(parts(a["matched_baseline_config"])) == Counter(parts(b["matched_baseline_config"]))
                        and a["matched_baseline_name"] != b["matched_baseline_name"]):
                    names.append({"item_id": i, "config": a["matched_baseline_config"],
                                  "author1": a["matched_baseline_name"], "author2": b["matched_baseline_name"]})
            else:
                found = compare_e1(a, b)
            for field, s1, s2 in found:
                x_is = rng.choice(authors)
                x, y = (s1, s2) if x_is == "author1" else (s2, s1)
                hide = lambda s: IDS.sub("[ID hidden]", s)
                out.append(dict(zip(COLS, [i, t, field, *map(hide, (x[0], y[0], x[1], y[1], x[2], y[2]))])))
                source.append({"item_id": i, "task": t, "field": field, "x": x_is,
                               "y": authors[x_is == "author1"]})
        summary["items"][t] = len(ids)
        summary["disagreements"][t] = dict(Counter(r["field"] for r in out if r["task"] == t))

    hand, adj = o.key / "author3_handoff", o.key / "adjudication"
    hand.mkdir(exist_ok=True)
    adj.mkdir(exist_ok=True)
    tag = "" if o.stage == 1 else "_E1"
    target = hand / f"to_adjudicate{tag}.csv"
    write(target, COLS, out)
    write(adj / f"source_map{tag}.csv", ["item_id", "task", "field", "x", "y"], source)
    if o.stage == 1:
        write(adj / "S3_code_differences.csv", ["item_id", "author1", "author2"], codes)
        write(adj / "E2_same_type_names.csv", ["item_id", "config", "author1", "author2"], names)
        summary["S3_both_exclude_other_code"] = len(codes)
        summary["E2_same_type_name_written_differently"] = len(names)
    summary["rows"] = len(out)
    summary["x_from_author1"] = sum(r["x"] == "author1" for r in source)
    summary["output_sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
    (adj / f"summary{tag}.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
