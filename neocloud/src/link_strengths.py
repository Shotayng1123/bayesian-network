"""Measure how each asset moved with the five driver series, and set shock anchors.

Run:  python3 src/link_strengths.py
Writes out/link_strengths.json.

Drivers (one per consequence node in the network):
  NBIS (the default itself), CRWV (peer contagion), SOX (AI spending doubt),
  HYX (credit stress), VIX (broad risk-off).
HYX is the high-yield bond fund's return over Treasuries: its return with the
part due to the 3-year Treasury yield change removed, using the fund's published
effective duration (3.14 years, held constant over the sample). Without this
step a fall in the fund's price would be read partly as a rise in yields.
Each other series is regressed on all five drivers together (ordinary least
squares with a constant), so each coefficient is the move that goes with that
driver when the other four are held fixed.

Shock anchors are a rule, not an estimate of what a default would do:
  moderate = the 5th-percentile 21-trading-day move of the driver in the sample
  severe   = the worst 21-trading-day move of the driver in the sample
(for VIX, the 95th percentile and the largest rise).
"""
import json, os
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRIVERS = ["NBIS", "CRWV", "SOX", "HYX", "VIX"]
TARGETS = ["SP500", "NASDAQ", "NVDA", "HY", "IG", "UST2Y", "UST10Y", "GOLD", "BRENT", "USD"]

def ols(df):
    X = np.column_stack([np.ones(len(df))] + [df[d].values for d in DRIVERS])
    out = {}
    for t in TARGETS:
        y = df[t].values
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ b
        s2 = resid @ resid / (len(y) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        r2 = 1 - resid @ resid / ((y - y.mean()) @ (y - y.mean()))
        out[t] = {"beta": {d: round(float(b[i + 1]), 4) for i, d in enumerate(DRIVERS)},
                  "t": {d: round(float(b[i + 1] / se[i + 1]), 1) for i, d in enumerate(DRIVERS)},
                  "r2": round(float(r2), 2), "resid_sd": round(float(np.sqrt(s2)), 3)}
    return out

def main():
    daily = pd.read_csv(os.path.join(HERE, "data", "links_daily.csv"), index_col=0)
    weekly = pd.read_csv(os.path.join(HERE, "data", "links_weekly.csv"), index_col=0)
    roll = daily[DRIVERS].rolling(21).sum().dropna()
    anchors = {}
    for d in DRIVERS:
        if d == "VIX":
            anchors[d] = {"moderate": round(float(roll[d].quantile(0.95)), 1), "severe": round(float(roll[d].max()), 1),
                          "severe_window_end": roll[d].idxmax()}
        else:
            anchors[d] = {"moderate": round(float(roll[d].quantile(0.05)), 1), "severe": round(float(roll[d].min()), 1),
                          "severe_window_end": roll[d].idxmin()}
    res = {"rows_daily": len(daily), "rows_weekly": len(weekly), "first": daily.index[0], "last": daily.index[-1],
           "windows_21d": len(roll), "drivers": DRIVERS, "targets": TARGETS,
           "daily": ols(daily), "weekly": ols(weekly), "anchors": anchors}
    json.dump(res, open(os.path.join(HERE, "out", "link_strengths.json"), "w"), indent=1)
    print("anchors"); [print(" ", k, v) for k, v in anchors.items()]
    for name in ("daily", "weekly"):
        print(name)
        for t, v in res[name].items():
            print(f"  {t:7s} R2={v['r2']:.2f} " + " ".join(f"{d}:{v['beta'][d]:+.3f}(t{v['t'][d]:+.1f})" for d in DRIVERS))

if __name__ == "__main__":
    main()
