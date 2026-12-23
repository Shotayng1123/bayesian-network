"""Label the cause of each episode and measure the peer channel, as fixed in protocol_causes.md.
Run:  python3 cause_study.py   (reads results.json, data/levels.csv, data/sectors.csv; writes results_causes.json/.md)"""
import bisect, json, os
import numpy as np, pandas as pd
from scipy.stats import beta
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(H, "results.json"))); W = R["window_days"]; UNIT = R["units"]
lv = pd.read_csv(os.path.join(H, "data", "levels.csv"), index_col=0); sec = pd.read_csv(os.path.join(H, "data", "sectors.csv"), index_col=0)
idx = {d: i for i, d in enumerate(lv.index)}
SECTOR = {"Enron": "UTILITY", "Global Crossing": "TELECOM", "NTL Incorporated": "TELECOM", "Adelphia Communications": "TELECOM",
          "NRG Energy": "UTILITY", "Mirant": "UTILITY", "Calpine": "UTILITY", "SunEdison": "SOLAR", "Sunnova Energy International": "SOLAR"}
SNAME = {"TELECOM": "Nasdaq Telecommunications index", "UTILITY": "PHLX Utility Sector index", "SOLAR": "Invesco Solar ETF"}
CAUSES = ["market-wide funding freeze", "company-specific"]; STATES = ["contained", "credit stress", "severe"]
hy = lv["HY"].values; sp = lv["SP500"].values
def allmoves(x, k): return np.sort(100 * (x[k:] / x[:-k] - 1))
b63, b21 = allmoves(hy, 63), allmoves(hy, 21)
pct = lambda arr, v: round(100 * bisect.bisect_left(arr.tolist(), v) / len(arr), 1)
exb = {}
for s in SNAME:
    x = sec[s].values.astype(float); ok = np.isfinite(x[:-W]) & np.isfinite(x[W:])
    exb[s] = np.sort((100 * (x[W:] / x[:-W] - 1) - 100 * (sp[W:] / sp[:-W] - 1))[ok])
eps = [e for e in R["episodes"] if "moves" in e]
for e in eps:
    b = idx[e["base_close"]]; en = idx[e["end_close"]]
    e["hy_pre63"] = round(float(100 * (hy[b] / hy[b - 63] - 1)), 2); e["hy_pre63_pctile"] = pct(b63, e["hy_pre63"])
    e["hy_pre21"] = round(float(100 * (hy[b] / hy[b - 21] - 1)), 2); e["hy_pre21_pctile"] = pct(b21, e["hy_pre21"])
    e["cause"] = CAUSES[0] if e["hy_pre63_pctile"] < 25 else CAUSES[1]
    e["cause_21d_check"] = CAUSES[0] if e["hy_pre21_pctile"] < 25 else CAUSES[1]
    s = SECTOR[e["company"]]; x = sec[s].values.astype(float)
    e["sector"] = SNAME[s]; e["sector_move"] = round(float(100 * (x[en] / x[b] - 1)), 2)
    e["sector_excess"] = round(e["sector_move"] - e["moves"]["SP500"], 2); e["sector_excess_pctile"] = pct(exb[s], e["sector_excess"])
n = len(eps)
def rng(k, m): 
    lo, hi = beta.ppf([0.05, 0.95], k + 0.5, m - k + 0.5); return [round(float(lo), 3), round(float(hi), 3)]
def summ(v): return {"mean": round(float(np.mean(v)), 2), "min": min(v), "max": max(v), "n": len(v)} if v else None
causes = {}
for c in CAUSES:
    m = [e for e in eps if e["cause"] == c]; k = len(m)
    causes[c] = {"count": k, "share": round(k / n, 3), "range90": rng(k, n), "episodes": [e["company"] for e in m],
                 "states": {s: {"count": sum(e["state"] == s for e in m), "share": (round(sum(e["state"] == s for e in m) / k, 3) if k else None),
                                "range90": (rng(sum(e["state"] == s for e in m), k) if k else None)} for s in STATES},
                 "assets_direct": {a: summ([e["moves"][a] for e in m]) for a in UNIT},
                 "sector_excess": summ([e["sector_excess"] for e in m])}
out = {"causes": causes, "episodes": eps, "sector_excess_by_state": {s: summ([e["sector_excess"] for e in eps if e["state"] == s]) for s in STATES},
       "sector_excess_all": summ([e["sector_excess"] for e in eps]), "agree_21d": sum(e["cause"] == e["cause_21d_check"] for e in eps)}
json.dump(out, open(os.path.join(H, "results_causes.json"), "w"), indent=1)
with open(os.path.join(H, "results_causes.md"), "w") as f:
    f.write("# Cause labels and peer channel\n\n| Episode | Filing | High-yield fund, 63 days before | Cause label | 21-day check | State after | S&P 500 after (%) | Sector index | Sector minus S&P 500 (pts) |\n|---|---|---|---|---|---|---|---|---|\n")
    for e in eps:
        f.write(f"| {e['company']}{' + WorldCom' if e['merged'] else ''} | {e['filing_date']} | {e['hy_pre63']:+.1f}% (p{e['hy_pre63_pctile']:.0f}) | {e['cause']} | {'same' if e['cause']==e['cause_21d_check'] else 'differs'} | {e['state']} | {e['moves']['SP500']:+.1f} | {e['sector']} | {e['sector_excess']:+.1f} (p{e['sector_excess_pctile']:.0f}) |\n")
    f.write("\n## By cause\n\n| Cause | Episodes | Share | 90% range | Contained | Credit stress | Severe | S&P 500 (mean, range) | Nasdaq | High-yield | Sector minus S&P 500 |\n|---|---|---|---|---|---|---|---|---|---|---|\n")
    for c in CAUSES:
        v = causes[c]; a = v["assets_direct"]
        g = lambda x: f"{x['mean']:+.1f} ({x['min']:+.1f} to {x['max']:+.1f})" if x else "n/a"
        f.write(f"| {c} | {v['count']} | {v['share']:.0%} | {v['range90'][0]:.0%} to {v['range90'][1]:.0%} | " + " | ".join(str(v['states'][s]['count']) for s in STATES) + f" | {g(a['SP500'])} | {g(a['NASDAQ'])} | {g(a['HY'])} | {g(v['sector_excess'])} |\n")
print(open(os.path.join(H, "results_causes.md")).read()); print("21-day check agrees for", out["agree_21d"], "of", n)
