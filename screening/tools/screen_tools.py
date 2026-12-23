"""Screening utilities: batch creation, decision merging, Cohen's kappa, flow counts.

Usage:
  python3 screening/tools/screen_tools.py batches <stage> <input_jsonl> <batch_size> <out_dir>
  python3 screening/tools/screen_tools.py kappa <decisions_RA.csv> <decisions_RB.csv>
  python3 screening/tools/screen_tools.py merge <stage> <out_csv> <RA csv/dir> <RB csv/dir>
Decision files: CSV with header record_id,decision,reason_code,note.
Advance rule (plan §6.1 "maybe 上浮"): a record advances if either reviewer says yes or maybe.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

INCLUDE = {"yes", "maybe", "include"}


def read_decisions(path: Path) -> dict[str, dict]:
    files = sorted(path.glob("*.csv")) if path.is_dir() else [path]
    out: dict[str, dict] = {}
    for f in files:
        with f.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                rid = row["record_id"].strip()
                if rid in out:
                    raise ValueError(f"duplicate decision for {rid} in {f}")
                row["decision"] = row["decision"].strip().lower()
                if row["decision"] not in {"yes", "maybe", "no", "include", "exclude"}:
                    raise ValueError(f"invalid decision {row['decision']!r} for {rid} in {f}")
                out[rid] = row
    return out


def cohen_kappa(a: list[bool], b: list[bool]) -> dict:
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("kappa needs two equal-length non-empty lists")
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    kappa = (po - pe) / (1 - pe) if pe < 1 else float("nan")
    both_in = sum(x and y for x, y in zip(a, b))
    both_out = sum((not x) and (not y) for x, y in zip(a, b))
    return {"n": n, "po": round(po, 4), "pe": round(pe, 4), "kappa": round(kappa, 4),
            "both_include": both_in, "both_exclude": both_out, "A_only": sum(x and not y for x, y in zip(a, b)),
            "B_only": sum(y and not x for x, y in zip(a, b))}


def cmd_kappa(fa: str, fb: str) -> None:
    da, db = read_decisions(Path(fa)), read_decisions(Path(fb))
    ids = sorted(set(da) & set(db))
    missing = sorted(set(da) ^ set(db))
    res = cohen_kappa([da[i]["decision"] in INCLUDE for i in ids], [db[i]["decision"] in INCLUDE for i in ids])
    res["ids_missing_in_one_reviewer"] = missing
    print(json.dumps(res, indent=1))


def cmd_batches(stage: str, input_jsonl: str, batch_size: int, out_dir: str) -> None:
    recs = [json.loads(l) for l in open(input_jsonl, encoding="utf-8")]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fields = ["record_id", "title", "year", "venue"] if stage == "S1" else ["record_id", "title", "year", "venue", "abstract"]
    for k in range(0, len(recs), batch_size):
        chunk = [{f: r.get(f, "") for f in fields} for r in recs[k:k + batch_size]]
        path = out / f"{stage}_batch_{k // batch_size + 1:02d}.jsonl"
        with path.open("w", encoding="utf-8") as fh:
            for c in chunk:
                fh.write(json.dumps(c, ensure_ascii=False) + "\n")
        print(path, len(chunk))


def cmd_merge(stage: str, out_csv: str, ra: str, rb: str) -> None:
    da, db = read_decisions(Path(ra)), read_decisions(Path(rb))
    if set(da) != set(db):
        raise SystemExit(f"reviewer coverage differs: {len(set(da) ^ set(db))} ids")
    with open(out_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "stage", "RA", "RA_reason", "RB", "RB_reason", "agree", "advance"])
        n_adv = 0
        for rid in sorted(da):
            a, b = da[rid], db[rid]
            adv = a["decision"] in INCLUDE or b["decision"] in INCLUDE
            n_adv += adv
            w.writerow([rid, stage, a["decision"], a.get("reason_code", ""), b["decision"], b.get("reason_code", ""),
                        (a["decision"] in INCLUDE) == (b["decision"] in INCLUDE), adv])
    ids = sorted(da)
    res = cohen_kappa([da[i]["decision"] in INCLUDE for i in ids], [db[i]["decision"] in INCLUDE for i in ids])
    print(json.dumps({"stage": stage, "records": len(ids), "advance": n_adv, "excluded": len(ids) - n_adv, **res}, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "kappa":
        cmd_kappa(sys.argv[2], sys.argv[3])
    elif cmd == "batches":
        cmd_batches(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5])
    elif cmd == "merge":
        cmd_merge(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    else:
        raise SystemExit(__doc__)
