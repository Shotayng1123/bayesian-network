"""How markets behave in the month after a market-wide sell-off. Rule in protocol_derisk.md.
Run:  python3 derisk_study.py   (writes results_derisk.json and results_derisk.md)"""
import bisect, json, os
import numpy as np, pandas as pd
from scipy.stats import beta
H = os.path.dirname(os.path.abspath(__file__)); W = 21
R = json.load(open(os.path.join(H, "results.json"))); UNIT = R["units"]
lv = pd.read_csv(os.path.join(H, "data", "levels.csv"), index_col=0)
def mv(c, a, b):
    x, y = lv[c].iloc[a], lv[c].iloc[b]
    return 100 * (y / x - 1) if UNIT[c] == "pct" else (y - x) * (100 if UNIT[c] == "bp" else 1)
hy = lv["HY"].values; allhy = np.sort(100 * (hy[W:] / hy[:-W] - 1))
state = lambda v: (lambda p: "contained" if p > 25 else "credit stress" if p >= 5 else "severe")(100 * bisect.bisect_left(allhy.tolist(), v) / len(allhy))
starts = list(range(0, len(lv) - W, W)); B = [{c: mv(c, s, s + W) for c in UNIT} for s in starts]
sp = np.array([b["SP500"] for b in B]); hb = np.array([b["HY"] for b in B])
flag = (sp <= np.percentile(sp, 10)) & (hb <= np.percentile(hb, 25))
ST = ["contained", "credit stress", "severe"]
def summ(idx):
    nxt = [B[i + 1] for i in idx if i + 1 < len(B)]; n = len(nxt); cnt = {s: sum(state(b["HY"]) == s for b in nxt) for s in ST}
    return {"n": n, "states": {s: {"count": cnt[s], "share": round(cnt[s] / n, 3), "range90": [round(float(x), 3) for x in beta.ppf([0.05, 0.95], cnt[s] + 0.5, n - cnt[s] + 0.5)]} for s in ST},
            "assets": {c: {"mean": round(float(np.mean([b[c] for b in nxt])), 2), "p10": round(float(np.percentile([b[c] for b in nxt], 10)), 2), "p90": round(float(np.percentile([b[c] for b in nxt], 90)), 2)} for c in UNIT}}
di = [i for i in range(len(B)) if flag[i]]; oi = [i for i in range(len(B)) if not flag[i]]
same = {c: round(float(np.mean([B[i][c] for i in di])), 2) for c in UNIT}
out = {"blocks": len(B), "derisk_blocks": len(di), "share": round(len(di) / len(B), 3), "dates": [lv.index[starts[i]] for i in di],
       "during": same, "after_derisk": summ(di), "after_other": summ(oi)}
json.dump(out, open(os.path.join(H, "results_derisk.json"), "w"), indent=1)
U = {"pct": "%", "bp": "bp", "pts": "pts"}
with open(os.path.join(H, "results_derisk.md"), "w") as f:
    f.write(f"# Market-wide de-risking, measured\n\n{len(B)} blocks of {W} trading days since {lv.index[0]}. {len(di)} are de-risking blocks ({len(di)/len(B):.1%}).\n\nBlocks starting: " + ", ".join(out["dates"]) + "\n\n## The following block\n\n| | Blocks | Contained | Credit stress | Severe |\n|---|---|---|---|---|\n")
    for n, s in (("After a de-risking block", out["after_derisk"]), ("After any other block", out["after_other"])):
        f.write(f"| {n} | {s['n']} | " + " | ".join(f"{s['states'][x]['count']} ({s['states'][x]['share']:.0%}; {s['states'][x]['range90'][0]:.0%} to {s['states'][x]['range90'][1]:.0%})" for x in ST) + " |\n")
    f.write("\n| Asset | During the de-risking block | Following block: mean | 10th to 90th pct | After any other block: mean |\n|---|---|---|---|---|\n")
    for c in UNIT:
        a, o = out["after_derisk"]["assets"][c], out["after_other"]["assets"][c]
        f.write(f"| {c} ({U[UNIT[c]]}) | {same[c]:+.1f} | {a['mean']:+.1f} | {a['p10']:+.1f} to {a['p90']:+.1f} | {o['mean']:+.1f} |\n")
print(open(os.path.join(H, "results_derisk.md")).read())
