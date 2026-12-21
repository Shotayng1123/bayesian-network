"""Measure what markets did around each verified default episode, as fixed in protocol.md.

Run:  python3 event_study.py
Reads episodes_verified.json (only entries with qualifies == true and a filing date) and data/levels.csv.
Writes results.json and results.md.
"""
import bisect, datetime as dt, json, os
import numpy as np, pandas as pd
from scipy.stats import beta
H = os.path.dirname(os.path.abspath(__file__))
W = 21
UNIT = {"SP500": "pct", "NASDAQ": "pct", "HY": "pct", "IG": "pct", "GOLD": "pct", "OIL": "pct", "USD": "pct",
        "VIX": "pts", "UST2Y": "bp", "UST10Y": "bp"}
lv = pd.read_csv(os.path.join(H, "data", "levels.csv"), index_col=0)
dates = [dt.date.fromisoformat(d) for d in lv.index]
def move(col, i0, i1):
    a, b = lv[col].iloc[i0], lv[col].iloc[i1]
    return 100 * (b / a - 1) if UNIT[col] == "pct" else 100 * (b - a) if UNIT[col] == "bp" else b - a
# benchmark: every 21-trading-day move since 2 January 2001
bench = {}
for c in UNIT:
    x = lv[c].values
    if UNIT[c] == "pct":
        ok = (x[:-W] > 0) & (x[W:] > 0); bench[c] = np.sort(100 * (x[W:][ok] / x[:-W][ok] - 1))
    else: bench[c] = np.sort((x[W:] - x[:-W]) * (100 if UNIT[c] == "bp" else 1))
pctile = lambda c, v: round(100 * bisect.bisect_left(bench[c].tolist(), v) / len(bench[c]), 1)

eps = [e for e in json.load(open(os.path.join(H, "episodes_verified.json"))) if e.get("qualifies") and e.get("filing_date")]
eps.sort(key=lambda e: e["filing_date"])
rows, last_i1 = [], None
for e in eps:
    f = dt.date.fromisoformat(e["filing_date"])
    i1 = bisect.bisect_left(dates, f)                # day 1: the filing day, or the next trading day
    if i1 >= len(dates) or i1 + W - 1 >= len(dates) or i1 - 1 - W < 0:
        rows.append({"company": e["company"], "filing_date": e["filing_date"], "skipped": "window not inside the data"}); continue
    if last_i1 is not None and i1 - last_i1 <= W:    # overlap rule
        prev = [r for r in rows if "moves" in r][-1]
        prev["merged"].append(f"{e['company']} ({e['filing_date']})"); continue
    base = i1 - 1; end = base + W
    r = {"company": e["company"], "filing_date": e["filing_date"], "base_close": dates[base].isoformat(), "end_close": dates[end].isoformat(),
         "fraud_flag": e.get("fraud_flag", False), "amount_usd_bn": e.get("amount_usd_bn"), "amount_kind": e.get("amount_kind"), "merged": [],
         "moves": {c: round(float(move(c, base, end)), 2) for c in UNIT},
         "runup": {c: round(float(move(c, base - W, base)), 2) for c in UNIT}}
    r["pctile"] = {c: pctile(c, r["moves"][c]) for c in UNIT}
    hp = r["pctile"]["HY"]
    r["state"] = "contained" if hp > 25 else "credit stress" if hp >= 5 else "severe"
    rows.append(r); last_i1 = i1
used = [r for r in rows if "moves" in r]
n = len(used)
STATES = ["contained", "credit stress", "severe"]
states = {}
for s in STATES:
    m = [r for r in used if r["state"] == s]; k = len(m)
    lo, hi = beta.ppf([0.05, 0.95], k + 0.5, n - k + 0.5) if n else (0, 1)
    states[s] = {"count": k, "share": round(k / n, 3) if n else None, "range90": [round(float(lo), 3), round(float(hi), 3)],
                 "episodes": [r["company"] for r in m],
                 "assets": {c: ({"mean": round(float(np.mean([r["moves"][c] for r in m])), 2), "min": min(r["moves"][c] for r in m),
                                 "max": max(r["moves"][c] for r in m)} if k else None) for c in UNIT}}
pooled = {c: {"mean": round(float(np.mean([r["moves"][c] for r in used])), 2), "median": round(float(np.median([r["moves"][c] for r in used])), 2),
              "min": min(r["moves"][c] for r in used), "max": max(r["moves"][c] for r in used),
              "bench_mean": round(float(bench[c].mean()), 2), "bench_p5": round(float(np.percentile(bench[c], 5)), 2), "bench_p95": round(float(np.percentile(bench[c], 95)), 2),
              "mean_pctile": round(float(np.mean([r["pctile"][c] for r in used])), 1),
              "runup_mean": round(float(np.mean([r["runup"][c] for r in used])), 2)} for c in UNIT} if n else {}
out = {"window_days": W, "n_episodes": n, "benchmark_windows": int(len(bench["SP500"])), "benchmark_from": dates[0].isoformat(), "benchmark_to": dates[-1].isoformat(),
       "units": UNIT, "episodes": rows, "states": states, "pooled": pooled}
json.dump(out, open(os.path.join(H, "results.json"), "w"), indent=1)
U = {"pct": "%", "bp": "bp", "pts": "pts"}
with open(os.path.join(H, "results.md"), "w") as f:
    f.write(f"# Episode study results\n\n{n} episodes; window of {W} trading days from the last close before the filing. "
            f"Benchmark: all {len(bench['SP500'])} overlapping {W}-day moves, {dates[0]} to {dates[-1]}.\n\n## Each episode\n\n")
    f.write("| Episode | Filing | State | " + " | ".join(f"{c} ({U[UNIT[c]]})" for c in UNIT) + " |\n|---|---|---|" + "---|" * len(UNIT) + "\n")
    for r in used:
        nm = r["company"] + (" + " + ", ".join(r["merged"]) if r["merged"] else "")
        f.write(f"| {nm} | {r['filing_date']} | {r['state']} | " + " | ".join(f"{r['moves'][c]:+.1f} (p{r['pctile'][c]:.0f})" for c in UNIT) + " |\n")
    f.write("\n(pNN is the move's percentile among all 21-day moves since 2001.)\n\n## All episodes together\n\n| Asset | Unit | Mean | Median | Min | Max | Mean of all 21-day moves | 5th to 95th pct of all | Mean in the 21 days before filing |\n|---|---|---|---|---|---|---|---|---|\n")
    for c in UNIT:
        p = pooled[c]; f.write(f"| {c} | {U[UNIT[c]]} | {p['mean']:+.2f} | {p['median']:+.2f} | {p['min']:+.2f} | {p['max']:+.2f} | {p['bench_mean']:+.2f} | {p['bench_p5']:+.2f} to {p['bench_p95']:+.2f} | {p['runup_mean']:+.2f} |\n")
    f.write("\n## By state\n\n| State | Episodes | Share | 90% range | " + " | ".join(c for c in UNIT) + " |\n|---|---|---|---|" + "---|" * len(UNIT) + "\n")
    for s in STATES:
        st = states[s]
        f.write(f"| {s} | {st['count']} | {st['share']:.0%} | {st['range90'][0]:.0%} to {st['range90'][1]:.0%} | " +
                " | ".join((f"{st['assets'][c]['mean']:+.1f}" if st['assets'][c] else "n/a") for c in UNIT) + " |\n")
    sk = [r for r in rows if "skipped" in r]
    if sk: f.write("\nSkipped: " + "; ".join(f"{r['company']} ({r['skipped']})" for r in sk) + "\n")
print(open(os.path.join(H, "results.md")).read())
