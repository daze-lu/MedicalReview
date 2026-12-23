#!/usr/bin/env python3
"""Numbers of the blinded AI re-check (amendment A-014) that the manuscript quotes.

Run after emit_manuscript_numbers.py and emit_rq_numbers.py (build_npj.py does this):

    python3 paper/npj-Digital-Medicine/emit_recheck_numbers.py

Reads the frozen outputs of the two checkers and the adjudicator (agent_check/) and the original
decisions they were blind to (agent_check_key/); writes numbers_recheck.tex (macros \\Rc...) and
numbers_recheck_manifest.json. The key holds the values as they were BEFORE the corrections of A-014,
so the error rate does not change when the reconciled tables are corrected. "Before" estimates come
from the last commit before the corrections. The asserts guard sentences in the text.
"""
from __future__ import annotations

import csv
import json
import math
import re
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CHECK, KEY = ROOT / "agent_check", ROOT / "agent_check_key"
BEFORE = "c00645e"      # last commit before the corrections of A-014
PREPRINT_ONLY = "ST080"  # the checkers were given only the preprint; the review used the published version
TOL = 0.1001             # percentage points
OUT: dict[str, tuple[str, str]] = {}


def rd(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def put(name: str, value: object, source: str) -> None:
    OUT["Rc" + name] = (str(value), source)


def kappa(pairs: list[tuple]) -> float:
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / n ** 2
    return (po - pe) / (1 - pe)


def exact_ci(k: int, n: int) -> tuple[float, float]:
    """Clopper-Pearson 95% interval, in percent."""
    def cdf(x: int, p: float) -> float:
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(x + 1))

    def root(low_side) -> float:
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if low_side(mid) else (lo, mid)
        return 100 * lo
    return (0.0 if k == 0 else root(lambda p: 1 - cdf(k - 1, p) < 0.025),
            100.0 if k == n else root(lambda p: cdf(k, p) > 0.025))


def rate(name: str, k: int, n: int, source: str) -> None:
    lo, hi = exact_ci(k, n)
    put(name, k, source)
    put(name + "N", n, source)
    put(name + "Pct", f"{100 * k / n:.1f}", source)
    put(name + "CIlo", f"{lo:.1f}", source + "; Clopper-Pearson")
    put(name + "CIhi", f"{hi:.1f}", source + "; Clopper-Pearson")


def percent(value: str, unit: str = "") -> float | None:
    m = re.search(r"-?\d+(?:\.\d+)?", (value or "").replace(",", ""))
    if not m:
        return None
    v = float(m.group())
    return v * 100 if unit == "fraction" or (not unit and "%" not in value and v <= 1) else v


FILES = {"S1": "S1_decisions.csv", "S2": "S2_decisions.csv", "S3": "S3_decisions.csv",
         "E1": "E1_values.csv", "E2": "E2_choice.csv", "ROB": "ROB.csv"}
A, B = ({t: {r["item_id"]: r for r in rd(CHECK / a / f)} for t, f in FILES.items()} for a in ("author1", "author2"))
KEYS = {t: rd(KEY / f"key_{t}.csv") for t in FILES}
ADJ = {(r["item_id"], r["task"], r["field"]): r
       for f in ("adjudications.csv", "adjudications_E1.csv") for r in rd(CHECK / "author3" / f)}
KEPT_OUT = ("no", "exclude")


def final(item: str, task: str, field: str) -> tuple[str, bool]:
    """Value after adjudication, and whether the adjudicator found the source ambiguous."""
    d = ADJ.get((item, task, field))
    return (d["final_value"], d["chose"] == "ambiguous") if d else (A[task][item][field], False)


def screening() -> None:
    for t, name in (("S1", "Title"), ("S2", "Abstract"), ("S3", "Full")):
        pairs = [(A[t][r["item_id"]]["decision"] in KEPT_OUT, B[t][r["item_id"]]["decision"] in KEPT_OUT) for r in KEYS[t]]
        put(f"Kappa{name}", f"{kappa(pairs):.2f}", f"agent_check/author1-2/{FILES[t]}, exclude against advance or include")
        put(f"N{name}", len(pairs), f"agent_check_key/key_{t}.csv")
        if t == "S3":
            continue
        kept = {s: [final(r["item_id"], t, "decision")[0] not in KEPT_OUT for r in KEYS[t] if r["stratum"] == s]
                for s in ("excluded_sample", "decoy_advanced")}
        rate(f"{name}Adv", sum(kept["excluded_sample"]), len(kept["excluded_sample"]), f"key_{t}.csv, excluded_sample, final decision advance")
        assert all(kept["decoy_advanced"]) and len(kept["decoy_advanced"]) == 20, f"{t}: a planted advanced record was excluded"
    rows = [(r["stratum"], r["original_include"] == "True", *final(r["item_id"], "S3", "decision")) for r in KEYS["S3"]]
    agreed = [f for s, _, f, _ in rows if s.startswith("agreed_exclude")]
    rate("FullAgreed", sum(f == "include" for f in agreed), len(agreed), "key_S3.csv, agreed exclusions, final decision include")
    disputed = [(f, amb) for s, inc, f, amb in rows if s == "not_simple_agreement" and not inc]
    rate("FullDisputed", sum(f == "include" for f, _ in disputed), len(disputed), "key_S3.csv, disputed exclusions, final decision include")
    put("FullDisputedAmb", sum(f == "include" and amb for f, amb in disputed), "of these, source ambiguous")
    inc = [f for s, _, f, _ in rows if s == "agreed_include"]
    put("IncludedN", len(inc), "key_S3.csv, agreed inclusions")
    put("IncludedOut", sum(f == "exclude" for f in inc), "key_S3.csv, agreed inclusions, final decision exclude")
    out = {r["record_id"] for r in KEYS["S3"] if r["stratum"] == "agreed_include" and final(r["item_id"], "S3", "decision")[0] == "exclude"}
    study = {r["record_id"]: r["study_id"] for r in rd(ROOT / "screening/S3/study_groups.csv")}
    primary = {r["study"] for r in rd(HERE / "tables/si_primary_comparisons.csv")}
    assert not {study.get(i) for i in out} & primary, "Results: 'none of these is in the primary analysis' no longer true"


def extraction() -> None:
    n = Counter()
    wrong = Counter()
    for r in KEYS["E1"]:
        i, group = r["item_id"], "primary" if r["stratum"] == "primary_analysis" else "other"
        n[group] += 1
        differ = any((i, "E1", f) in ADJ for f in ("row_found", "acc_mas_percent", "acc_baseline_percent"))
        n[group, "checkers agree"] += not differ
        if group == "other":
            continue
        ok = final(i, "E1", "row_found")[0] == "yes"
        for side in ("mas", "baseline"):
            d = ADJ.get((i, "E1", f"acc_{side}_percent"))
            new = percent(d["final_value"]) if d else percent(A["E1"][i][f"acc_{side}"], A["E1"][i]["acc_unit"])
            old = percent(r[f"original_acc_{side}"], "percent")
            ok = ok and new is not None and old is not None and abs(new - old) <= TOL
        if not ok and r["study_id"] == PREPRINT_ONLY:
            n["not comparable"] += 1
        elif not ok:
            wrong[r["study_id"]] += 1
    src = "key_E1.csv, primary rows, against the value after adjudication (tolerance 0.1 pp)"
    assert set(wrong) == {"ST090"}, f"the text says every primary-row error is in ST090: {wrong}"
    put("RowsPrimary", n["primary"], src)
    put("RowsOther", n["other"], "key_E1.csv, other strata")
    put("RowsNotComparable", n["not comparable"], src + f"; {PREPRINT_ONLY}, preprint supplied instead of the published version")
    rate("RowErr", sum(wrong.values()), n["primary"] - n["not comparable"], src)
    put("RowAgree", n["primary", "checkers agree"] + n["other", "checkers agree"], "E1 items without a disagreement on finding the row or on either accuracy")
    put("RowAll", n["primary"] + n["other"], "key_E1.csv")
    put("RowAgreePct", f"{100 * (n['primary', 'checkers agree'] + n['other', 'checkers agree']) / (n['primary'] + n['other']):.0f}", "same")


def baseline_and_rob() -> None:
    def kinds(s: str) -> set[str]:
        return {x.strip() for x in re.split(r"[;|]", s) if x.strip()}
    e2 = KEYS["E2"]
    put("KappaBase", f"{kappa([(A['E2'][r['item_id']]['matched_baseline_config'], B['E2'][r['item_id']]['matched_baseline_config']) for r in e2]):.2f}",
        "author1-2/E2_choice.csv, type of matched baseline")
    same = 0
    for r in e2:
        d = ADJ.get((r["item_id"], "E2", "matched_baseline"))
        got = d["final_value"].split("|")[0] if d else A["E2"][r["item_id"]]["matched_baseline_config"]
        same += kinds(got) == kinds(r["original_matched_baselines"])
    put("BaseSame", same, "key_E2.csv, type of matched baseline after adjudication")
    put("BaseN", len(e2), "key_E2.csv")
    rob = KEYS["ROB"]
    put("KappaRob", f"{kappa([(A['ROB'][r['item_id']]['overall'], B['ROB'][r['item_id']]['overall']) for r in rob]):.2f}", "author1-2/ROB.csv, overall rating")
    level = {"low": 0, "some concerns": 1, "high": 2}
    diff = [level[r["original_overall"]] - level[final(r["item_id"], "ROB", "overall")[0]] for r in rob]
    put("RobN", len(rob), "key_ROB.csv")
    put("RobSame", sum(d == 0 for d in diff), "key_ROB.csv, overall rating after adjudication")
    put("RobDiffer", sum(d != 0 for d in diff), "key_ROB.csv, overall rating after adjudication")
    put("RobStricter", sum(d > 0 for d in diff), "original overall rating stricter than the re-check")


def estimates() -> None:
    def macros(text: str) -> dict[str, str]:
        return {k: v.replace("\\xspace", "") for k, v in re.findall(r"\\newcommand\{\\(\w+)\}\{(.*?)\}%", text)}
    path = "paper/npj-Digital-Medicine/numbers_extra.tex"
    old = macros(subprocess.run(["git", "show", f"{BEFORE}:{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    new = macros((ROOT / path).read_text(encoding="utf-8"))
    for name in ("MainMedian", "MainCIlo", "MainCIhi", "SensSixMedian", "SensSixCIlo", "SensSixCIhi"):
        put("Old" + name, old[name], f"git show {BEFORE}:{path}")
    value = lambda s: float(s.replace("\\ensuremath{-}", "-").replace("+", ""))
    for name in ("MainMedian", "SensSixMedian"):
        a, b = value(old[name]), value(new[name])
        # Rule set with A-014: the abstract is reconsidered if an estimate moves 0.5 pp or crosses 2.0 pp.
        assert abs(a - b) < 0.5 and (a >= 2) == (b >= 2), f"{name}: {a} -> {b}; revisit the abstract"


if __name__ == "__main__":
    for step in (screening, extraction, baseline_and_rob, estimates):
        step()
    (HERE / "numbers_recheck.tex").write_text(
        "% Generated by emit_recheck_numbers.py; do not edit.\n"
        + "".join(f"\\newcommand{{\\{k}}}{{{v}\\xspace}}%  <- {s}\n" for k, (v, s) in OUT.items()), encoding="utf-8")
    (HERE / "numbers_recheck_manifest.json").write_text(
        json.dumps({k: {"value": v, "source": s} for k, (v, s) in OUT.items()}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(OUT)} re-check macros -> numbers_recheck.tex")
