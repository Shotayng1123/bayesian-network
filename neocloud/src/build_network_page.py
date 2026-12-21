"""Build the interactive network page from the template and the measured numbers.

Run:  python3 src/link_strengths.py && python3 src/build_network_page.py
Writes nebius_default_network.html (one self-contained file).
"""
import datetime, json, math, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ls = json.load(open(os.path.join(HERE, "out", "link_strengths.json")))

def simple(log_pts):                      # log points -> simple %
    return round(100 * (math.exp(log_pts / 100) - 1), 1)

anchors = {}
for d, a in ls["anchors"].items():
    conv = (lambda v: v) if d == "VIX" else simple
    anchors[d] = {"moderate": conv(a["moderate"]), "severe": conv(a["severe"]),
                  "severe_window_end": a["severe_window_end"]}

REL = "Results release, 12 Nov 2026"
LET = "Shareholder letter, 12 Nov 2026"
facts = [
    ["Debt at 30 Sep 2026", "$187.5 million current + $14,003.3 million non-current (about $14.2 billion in total, added here)", REL],
    ["Cash and cash equivalents at 30 Sep 2026", "$7,425.6 million", REL],
    ["Interest expense, Q3 2026", "$112.5 million (Q3 2025: $14.7 million); $295.3 million for the nine months", REL],
    ["Interest income, Q3 2026", "$30.2 million", REL],
    ["Income from operations, Q3 2026", "$50.4 million", REL],
    ["Adjusted EBITDA, Q3 2026", "$465.8 million (the company's own non-GAAP measure)", REL],
    ["Interest cover, Q3 2026 (computed here)", "Income from operations is 0.45 times interest expense; adjusted EBITDA is 4.1 times", "Computed from the two lines above"],
    ["Net loss, Q3 2026", "$37.5 million", REL],
    ["Revenue, Q3 2026", "$980.8 million", REL],
    ["Cash used in operating activities, Q3 2026", "$273.0 million", REL],
    ["Purchases of property, equipment and intangibles, Q3 2026", "$7,300.4 million", REL],
    ["Convertible notes issued", "$5,750.0 million in Q3 2026; $10,087.5 million in the nine months", REL],
    ["Capital spending guidance", "About $27 billion for 2026; $40 to 45 billion for 2027", LET],
    ["Planned funding of 2027 capital spending", "Customer prepayments and asset-backed financing expected to cover 75 to 85%", LET],
    ["Coupons and maturities of the notes; credit rating", "Not stated in either document", "Not found"],
]
# A link whose t-statistic is below 2 in size is not distinguishable from zero: set it to zero.
dropped = total = 0
for tgt, v in ls["daily"].items():
    for drv in ls["drivers"]:
        total += 1
        if abs(v["t"][drv]) < 2:
            v["beta"][drv] = 0.0; dropped += 1
data = {"rows_daily": ls["rows_daily"], "first": ls["first"], "last": ls["last"], "windows_21d": ls["windows_21d"],
        "drivers": ls["drivers"], "daily": ls["daily"], "anchors_simple": anchors, "facts": facts,
        "dropped": dropped, "total_links": total}
tpl = open(os.path.join(HERE, "src", "network_template.html"), encoding="utf8").read()
def d(s): return datetime.date.fromisoformat(s).strftime("%-d %B %Y")
html = (tpl.replace("__DATA__", json.dumps(data))
           .replace("__BUILT__", datetime.date.today().strftime("%-d %B %Y"))
           .replace("__FIRST__", d(ls["first"])).replace("__LAST__", d(ls["last"]))
           .replace("__ROWS__", str(ls["rows_daily"])))
assert "__" not in html.replace("__out", "")
open(os.path.join(HERE, "nebius_default_network.html"), "w", encoding="utf8").write(html)
print("written", len(html), "bytes;", anchors)
