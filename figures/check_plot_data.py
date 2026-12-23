"""Check that every tabulated value drawn in the RQ2 and RQ3 plots equals the value the manuscript uses now.
Run from the repository root. Digitized curves (ST041 Figure 3, ST001, ST083, AX2508.17536) have no table to compare with."""
import csv, re
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
B = "analysis/outputs/agent_count_curves/"
tab, study = {}, None
for line in open("paper/npj-Digital-Medicine/tables/tab_rq2_agents.tex", encoding="utf-8"):
    c = [x.strip() for x in line.split("&")]
    if len(c) < 5: continue
    m = re.search(r"ST\d{3}", c[0]); study = m.group(0) if m else study
    tab.setdefault(study, []).append(dict(zip(map(int, c[3].split("/")), (float(x) for x in c[4].split("/")))))
def series(path, count, label):
    g = {}
    for r in rd(path): g.setdefault((r["study"], r["benchmark"], r[label], r["count_definition"]), {})[int(r[count])] = float(r["accuracy_percent"])
    return g
bad = n = 0
for path, count, label in ((B + "accuracy_points.csv", "n_agents", "configuration"),
        (B + "consecutive/accuracy_points.csv", "n_agents_in_counted_group", "label"), (B + "nonclaude/accuracy_points.csv", "count", "label")):
    for k, v in series(path, count, label).items():
        if k[0] not in tab or "experts only" in k[3]: print("not in table:", k[0], k[1], k[2], v); continue
        ok = any(all(abs(round(v[a], 1) - row[a]) < 0.051 for a in row if a in v) and len(set(row) & set(v)) >= 2 for row in tab[k[0]])
        n += 1; bad += not ok; print("ok " if ok else "BAD", k[0], k[1], k[2], v)
print(n, "series compared,", bad, "mismatches"); assert not bad
