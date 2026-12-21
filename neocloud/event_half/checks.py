"""Two checks on the episode study. Added after the results were seen; not part of protocol.md.

1. Are the episode moves different from ordinary months? Draw 9 random 21-day windows from the
   benchmark 20,000 times and count how often their mean is at least as far from the benchmark
   mean as the episodes' mean (two-sided).
2. Do the episodes predict each other? Leave each one out, predict its move by the mean of the
   others, and compare the error with simply predicting the ordinary-month mean.
Run:  python3 checks.py   (writes checks.json)
"""
import json, os
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(H, "results.json"))); W = R["window_days"]; UNIT = R["units"]
lv = pd.read_csv(os.path.join(H, "data", "levels.csv"), index_col=0)
used = [e for e in R["episodes"] if "moves" in e]; n = len(used)
rng = np.random.default_rng(20261221); out = {"n": n, "draws": 20000, "assets": {}}
for c in UNIT:
    x = lv[c].values
    b = 100 * (x[W:] / x[:-W] - 1) if UNIT[c] == "pct" else (x[W:] - x[:-W]) * (100 if UNIT[c] == "bp" else 1)
    b = b[np.isfinite(b)]
    ep = np.array([e["moves"][c] for e in used]); m = ep.mean(); bm = b.mean()
    sims = b[rng.integers(0, len(b), size=(20000, n))].mean(axis=1)
    p = float((np.abs(sims - bm) >= abs(m - bm)).mean())
    loo = np.array([np.delete(ep, i).mean() for i in range(n)])
    out["assets"][c] = {"episode_mean": round(float(m), 2), "ordinary_mean": round(float(bm), 2), "p_two_sided": round(p, 3),
                        "loo_mean_abs_error": round(float(np.abs(ep - loo).mean()), 2),
                        "ordinary_mean_abs_error": round(float(np.abs(ep - bm).mean()), 2),
                        "share_below_ordinary_median": round(float((ep < np.median(b)).mean()), 2)}
json.dump(out, open(os.path.join(H, "checks.json"), "w"), indent=1)
for c, v in out["assets"].items(): print(c.ljust(7), v)
