"""Download the public series for the neocloud case and build the data table.

Run:  python3 src/fetch_data.py
Writes data/raw/*.csv (one file per series, as downloaded) and
data/table_daily.csv, data/table_weekly.csv (changes, one row per period),
and data/links_daily.csv, data/links_weekly.csv (the same plus UST3Y and HYX).

The data folder is not committed: several series are copyrighted by their
publishers. This script and docs/data_sheet.md record exactly what was used.
"""
import csv, datetime as dt, io, json, math, os, subprocess, sys, zoneinfo

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(HERE, "data", "raw")
START = dt.date(2024, 10, 21)          # first trading day of NBIS after relisting
UA = "Mozilla/5.0 research-client"

# name: (source, identifier, transform)
#   pct = 100 * log return; bp = change in yield, basis points; pts = change in index points
SERIES = {
    "NBIS":   ("yahoo", "NBIS", "pct"),
    "CRWV":   ("yahoo", "CRWV", "pct"),
    "NVDA":   ("yahoo", "NVDA", "pct"),
    "SOX":    ("yahoo", "^SOX", "pct"),
    "NASDAQ": ("yahoo", "^IXIC", "pct"),
    "SP500":  ("yahoo", "^GSPC", "pct"),
    "HY":     ("yahoo", "HYG", "pct"),
    "IG":     ("yahoo", "LQD", "pct"),
    "GOLD":   ("yahoo", "GLD", "pct"),
    "BRENT":  ("yahoo", "BZ=F", "pct"),
    "USD":    ("yahoo", "DX-Y.NYB", "pct"),
    "VIX":    ("cboe", "VIX_History.csv", "pts"),
    "UST2Y":  ("treasury", "2 Yr", "bp"),
    "UST10Y": ("treasury", "10 Yr", "bp"),
}

def get(url):
    r = subprocess.run(["curl", "-s", "-L", "-m", "60", "-A", UA, url],
                       capture_output=True, check=True)
    return r.stdout.decode("utf-8", "replace")

def yahoo(sym):
    p1 = int(dt.datetime(2024, 10, 1).timestamp())
    p2 = int(dt.datetime.now().timestamp())
    q = sym.replace("^", "%5E")
    j = json.loads(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{q}"
                       f"?period1={p1}&period2={p2}&interval=1d"))
    r = j["chart"]["result"][0]
    adj = r["indicators"]["adjclose"][0]["adjclose"]
    tz = zoneinfo.ZoneInfo(r["meta"]["exchangeTimezoneName"])
    out = {}
    for t, v in zip(r["timestamp"], adj):
        if v is not None:
            # Date in the exchange's own time zone. A fixed offset is wrong for part of
            # the year (daylight saving) and put midnight-stamped bars on the day before.
            d = dt.datetime.fromtimestamp(t, tz).date()
            out[d] = float(v)
    return out

def cboe(_):
    out = {}
    for row in csv.DictReader(io.StringIO(get(
            "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"))):
        out[dt.datetime.strptime(row["DATE"], "%m/%d/%Y").date()] = float(row["CLOSE"])
    return out

_tsy = {}
def treasury(col):
    if not _tsy:
        for year in range(2024, dt.date.today().year + 1):
            txt = get("https://home.treasury.gov/resource-center/data-chart-center/"
                      f"interest-rates/daily-treasury-rates.csv/{year}/all"
                      f"?type=daily_treasury_yield_curve&field_tdr_date_value={year}&page&_format=csv")
            for row in csv.DictReader(io.StringIO(txt)):
                _tsy[dt.datetime.strptime(row["Date"], "%m/%d/%Y").date()] = row
    return {d: float(r[col]) for d, r in _tsy.items() if r.get(col) not in (None, "", "N/A")}

# Used only for the driver-to-asset links (src/link_strengths.py), not for discovery.
EXTRA = {"UST3Y": ("treasury", "3 Yr", "bp")}
HYG_DURATION = 3.14   # years; iShares HYG fund page, effective duration as of 17 Dec 2026

def change(kind, a, b):
    if kind == "pct":
        return 100.0 * math.log(b / a)
    if kind == "bp":
        return 100.0 * (b - a)
    return b - a

def build(levels, dates, path, links=False):
    spec = dict(SERIES, **EXTRA) if links else SERIES
    names = list(spec)
    rows = []
    for d0, d1 in zip(dates, dates[1:]):
        if all(d0 in levels[n] and d1 in levels[n] for n in names):
            row = [round(change(spec[n][2], levels[n][d0], levels[n][d1]), 4) for n in names]
            if links:
                # HYX: high-yield return over Treasuries = HY return with the part due to
                # the 3-year Treasury yield change removed (price effect = -duration x change).
                hy, d3 = row[names.index("HY")], row[names.index("UST3Y")]
                row.append(round(hy + HYG_DURATION * d3 / 100.0, 4))
            rows.append([d1.isoformat()] + row)
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["date"] + names + (["HYX"] if links else [])); w.writerows(rows)
    return len(rows), rows[0][0], rows[-1][0]

def main():
    os.makedirs(RAW, exist_ok=True)
    levels = {}
    for name, (src, ident, _) in SERIES.items():
        s = {"yahoo": yahoo, "cboe": cboe, "treasury": treasury}[src](ident)
        s = {d: v for d, v in s.items() if d >= START}
        levels[name] = s
        with open(os.path.join(RAW, name + ".csv"), "w", newline="") as f:
            w = csv.writer(f); w.writerow(["date", "level"])
            for d in sorted(s): w.writerow([d.isoformat(), s[d]])
        print(f"{name:7s} {src:8s} {ident:16s} {len(s):4d} obs  {min(s)} to {max(s)}")
    common = sorted(set.intersection(*[set(s) for s in levels.values()]))
    for name, (src, ident, _) in EXTRA.items():
        s = {d: v for d, v in treasury(ident).items() if d >= START}
        levels[name] = s
        with open(os.path.join(RAW, name + ".csv"), "w", newline="") as f:
            w = csv.writer(f); w.writerow(["date", "level"])
            for d in sorted(s): w.writerow([d.isoformat(), s[d]])
    print("daily :", build(levels, common, os.path.join(HERE, "data", "table_daily.csv")))
    # weekly: last common trading day of each ISO week
    last = {}
    for d in common:
        last[d.isocalendar()[:2]] = d
    print("weekly:", build(levels, sorted(last.values()), os.path.join(HERE, "data", "table_weekly.csv")))
    print("links daily :", build(levels, common, os.path.join(HERE, "data", "links_daily.csv"), links=True))
    print("links weekly:", build(levels, sorted(last.values()), os.path.join(HERE, "data", "links_weekly.csv"), links=True))

if __name__ == "__main__":
    main()
