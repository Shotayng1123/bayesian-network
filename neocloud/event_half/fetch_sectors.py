"""Download the three sector indices named in protocol_causes.md, aligned to the dates in data/levels.csv.
Run:  python3 fetch_sectors.py   (writes data/sectors.csv)"""
import csv, datetime as dt, json, os, subprocess, zoneinfo
H = os.path.dirname(os.path.abspath(__file__))
SERIES = {"TELECOM": "^IXTC", "UTILITY": "^UTY", "SOLAR": "TAN"}
def yahoo(sym):
    p1 = int(dt.datetime(2000, 12, 20).timestamp()); p2 = int(dt.datetime.now().timestamp())
    out = subprocess.run(["curl", "-s", "-L", "-m", "90", "-A", "Mozilla/5.0 research-client",
        f"https://query1.finance.yahoo.com/v8/finance/chart/{sym.replace('^', '%5E')}?period1={p1}&period2={p2}&interval=1d"], capture_output=True, check=True).stdout
    r = json.loads(out)["chart"]["result"][0]; tz = zoneinfo.ZoneInfo(r["meta"]["exchangeTimezoneName"])
    return {dt.datetime.fromtimestamp(t, tz).date().isoformat(): float(v) for t, v in zip(r["timestamp"], r["indicators"]["adjclose"][0]["adjclose"]) if v is not None}
dates = [r[0] for r in csv.reader(open(os.path.join(H, "data", "levels.csv")))][1:]
lv = {n: yahoo(s) for n, s in SERIES.items()}
with open(os.path.join(H, "data", "sectors.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["date"] + list(SERIES)); last = {n: "" for n in SERIES}
    for d in dates:
        for n in SERIES:
            if d in lv[n]: last[n] = lv[n][d]
        w.writerow([d] + [last[n] for n in SERIES])
print({n: (min(v), len(v)) for n, v in lv.items()})
