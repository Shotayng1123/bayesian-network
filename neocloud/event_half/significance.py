"""How unusual was each episode, judged by the size of asset moves and by how they moved together?

Three scores for a 21-trading-day window, each ranked against all such windows since 2001:
  1. Turbulence (Kritzman and Li 2010): the Mahalanobis distance of the vector of ten asset moves from its
     average, using the covariance of ordinary months. High when moves are large or when assets move in an
     unusual combination.
  2. Magnitude only: the same distance ignoring correlations (each move scaled by its own volatility).
  3. Correlation surprise (Kinlaw and Turkington 2014): turbulence divided by magnitude. Above 1 means the
     assets moved together in a way that is unusual given their sizes.
Run:  python3 significance.py   (writes significance.json and significance.md)"""
import bisect, json, os
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); W = 21
R = json.load(open(os.path.join(H, "results.json"))); UNIT = R["units"]; A = list(UNIT)
lv = pd.read_csv(os.path.join(H, "data", "levels.csv"), index_col=0); idx = {d: i for i, d in enumerate(lv.index)}
X = np.column_stack([(100 * (lv[c].values[W:] / lv[c].values[:-W] - 1)) if UNIT[c] == "pct" else (lv[c].values[W:] - lv[c].values[:-W]) * (100 if UNIT[c] == "bp" else 1) for c in A])
ok = np.isfinite(X).all(axis=1); blocks = X[::W][ok[::W]]                      # non-overlapping, for the covariance
mu = blocks.mean(0); S = np.cov(blocks.T); Si = np.linalg.inv(S); sd = np.sqrt(np.diag(S))
def scores(v):
    d = v - mu; turb = float(d @ Si @ d) / len(A); mag = float(((d / sd) ** 2).sum()) / len(A)
    return turb, mag, turb / mag
allT = np.array([scores(x) for x in X[ok]]); srt = [np.sort(allT[:, k]) for k in range(3)]
pct = lambda k, v: round(100 * bisect.bisect_left(srt[k].tolist(), v) / len(srt[k]), 1)
rows = []
for e in [e for e in R["episodes"] if "moves" in e]:
    v = X[idx[e["base_close"]]]; t, m, c = scores(v)
    z = (v - mu) / sd; top = sorted(zip(A, z), key=lambda p: -abs(p[1]))[:3]
    rows.append({"episode": e["company"] + (" + WorldCom" if e["merged"] else ""), "filing": e["filing_date"], "state": e["state"],
                 "turbulence": round(t, 2), "turbulence_pctile": pct(0, t), "magnitude": round(m, 2), "magnitude_pctile": pct(1, m),
                 "corr_surprise": round(c, 2), "corr_surprise_pctile": pct(2, c), "largest": [f"{a} {x:+.1f} sd" for a, x in top]})
D = json.load(open(os.path.join(H, "results_derisk.json")))
dr = [scores(X[idx[d]]) for d in D["dates"] if idx[d] < len(X)]
out = {"assets": A, "windows": int(ok.sum()), "blocks_for_covariance": int(len(blocks)), "episodes": rows,
       "derisk_months": {"n": len(dr), "median_turbulence_pctile": float(np.median([pct(0, t) for t, m, c in dr])), "median_corr_surprise_pctile": float(np.median([pct(2, c) for t, m, c in dr]))},
       "median_all": {"turbulence": round(float(np.median(allT[:, 0])), 2), "corr_surprise": round(float(np.median(allT[:, 2])), 2)}}
json.dump(out, open(os.path.join(H, "significance.json"), "w"), indent=1)
with open(os.path.join(H, "significance.md"), "w") as f:
    f.write(f"# How unusual was each episode?\n\nTen assets, {W}-trading-day windows. Ranked against {int(ok.sum())} windows since 2001; covariance from {len(blocks)} non-overlapping blocks.\n\n"
            "| Episode | Filing | State | Turbulence (rank) | Size of moves alone (rank) | Correlation surprise (rank) | Most unusual moves |\n|---|---|---|---|---|---|---|\n")
    for r in rows:
        f.write(f"| {r['episode']} | {r['filing']} | {r['state']} | {r['turbulence']:.2f} (p{r['turbulence_pctile']:.0f}) | {r['magnitude']:.2f} (p{r['magnitude_pctile']:.0f}) | {r['corr_surprise']:.2f} (p{r['corr_surprise_pctile']:.0f}) | {', '.join(r['largest'])} |\n")
    f.write(f"\nA typical window scores {out['median_all']['turbulence']:.2f} on turbulence and {out['median_all']['corr_surprise']:.2f} on correlation surprise.\n"
            f"The {len(dr)} market-wide de-risking months have a median turbulence rank of p{out['derisk_months']['median_turbulence_pctile']:.0f} and a median correlation-surprise rank of p{out['derisk_months']['median_corr_surprise_pctile']:.0f}.\n")
print(open(os.path.join(H, "significance.md")).read())
