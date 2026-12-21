"""Download long-history public series for the episode study.

Run:  python3 fetch_history.py
Writes data/levels.csv: one row per S&P 500 trading day from 2 January 2001, one column per asset.
Other series are carried forward onto days when their own market was closed.
The data folder is not committed (publishers' copyright); this script rebuilds it.
"""
import csv, datetime as dt, io, json, os, subprocess, zoneinfo
H = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 research-client"
START = dt.date(2001, 1, 2)
SERIES = {  # name: (source, identifier, unit of a move)
    "SP500":  ("yahoo", "^GSPC", "pct"),      # S&P 500 index
    "NASDAQ": ("yahoo", "^IXIC", "pct"),      # Nasdaq Composite index
    "HY":     ("yahoo", "VWEHX", "pct"),      # Vanguard High-Yield Corporate fund, adjusted (total return)
    "IG":     ("yahoo", "VFICX", "pct"),      # Vanguard Intermediate-Term Investment-Grade fund, adjusted
    "GOLD":   ("yahoo", "GC=F", "pct"),       # gold front futures
    "OIL":    ("yahoo", "CL=F", "pct"),       # WTI crude front futures (Brent futures start only in 2007)
    "USD":    ("yahoo", "DX-Y.NYB", "pct"),   # US Dollar Index
    "VIX":    ("cboe", "", "pts"),
    "UST2Y":  ("treasury", "2 Yr", "bp"),
    "UST10Y": ("treasury", "10 Yr", "bp"),
}
def get(url):
    return subprocess.run(["curl", "-s", "-L", "-m", "90", "-A", UA, url], capture_output=True, check=True).stdout.decode("utf-8", "replace")
def yahoo(sym):
    p1 = int(dt.datetime(2000, 12, 20).timestamp()); p2 = int(dt.datetime.now().timestamp())
    r = json.loads(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym.replace('^', '%5E')}?period1={p1}&period2={p2}&interval=1d"))["chart"]["result"][0]
    tz = zoneinfo.ZoneInfo(r["meta"]["exchangeTimezoneName"])
    adj = r["indicators"]["adjclose"][0]["adjclose"]
    return {dt.datetime.fromtimestamp(t, tz).date(): float(v) for t, v in zip(r["timestamp"], adj) if v is not None}
def cboe(_):
    return {dt.datetime.strptime(r["DATE"], "%m/%d/%Y").date(): float(r["CLOSE"])
            for r in csv.DictReader(io.StringIO(get("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv")))}
_t = {}
def treasury(col):
    if not _t:
        for y in range(2000, dt.date.today().year + 1):
            txt = get("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/"
                      f"{y}/all?type=daily_treasury_yield_curve&field_tdr_date_value={y}&page&_format=csv")
            for r in csv.DictReader(io.StringIO(txt)):
                _t[dt.datetime.strptime(r["Date"], "%m/%d/%Y").date()] = r
    return {d: float(r[col]) for d, r in _t.items() if r.get(col) not in (None, "", "N/A")}
def main():
    os.makedirs(os.path.join(H, "data"), exist_ok=True)
    lv = {n: {"yahoo": yahoo, "cboe": cboe, "treasury": treasury}[s](i) for n, (s, i, _) in SERIES.items()}
    cal = sorted(d for d in lv["SP500"] if d >= START)
    with open(os.path.join(H, "data", "levels.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["date"] + list(SERIES))
        last = {n: None for n in SERIES}; filled = {n: 0 for n in SERIES}
        for d in cal:
            row = []
            for n in SERIES:
                if d in lv[n]: last[n] = lv[n][d]
                else: filled[n] += 1
                row.append(last[n])
            w.writerow([d.isoformat()] + row)
    print(len(cal), "trading days", cal[0], "to", cal[-1]); print("days carried forward:", filled)
if __name__ == "__main__":
    main()
