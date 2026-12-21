"""Build mac_network.html, a one-file page showing the final MAC graph. Run after analyse_final_graph.py."""
import json, os, datetime
H = os.path.dirname(os.path.abspath(__file__))
g = json.load(open(os.path.join(H, "final_graph.json")))
POS = {"UST2Y": (0, 120), "BRENT": (0, 340), "SP500": (1, 50), "USD": (1, 215), "UST10Y": (1, 340), "NVDA": (2, 50),
       "GOLD": (2, 280), "SOX": (3, 110), "NASDAQ": (4, 50), "VIX": (5, 150), "HY": (6, 240), "CRWV": (7, 150),
       "IG": (7, 340), "NBIS": (8, 60)}
NAME = {"NBIS": "Nebius", "CRWV": "CoreWeave", "NVDA": "NVIDIA", "SOX": "Semiconductors", "NASDAQ": "Nasdaq Composite",
        "SP500": "S&P 500", "HY": "High-yield bonds", "IG": "Inv.-grade bonds", "GOLD": "Gold", "BRENT": "Brent oil",
        "USD": "US dollar index", "VIX": "VIX", "UST2Y": "Treasury 2y yield", "UST10Y": "Treasury 10y yield"}
UNIT = {v: "%" for v in g["V"]}; UNIT.update({"VIX": "pts", "UST2Y": "bp", "UST10Y": "bp"})
def grp(b):
    return 0 if b.startswith("Data, same") else 2 if b.startswith("Agents only") else 1
for e in g["edges"]: e["g"] = grp(e["basis"])
rc = json.load(open(os.path.join(H, "runs_comparison.json")))
finals = [set(tuple(e) for e in v["final"]) for v in rc.values()]
for e in g["edges"]:
    e["same"] = sum((e["from"], e["to"]) in f for f in finals)
    e["rev"] = sum((e["to"], e["from"]) in f for f in finals)
g["n_runs"] = len(finals)
data = {"g": g, "pos": POS, "name": NAME, "unit": UNIT}
html = open(os.path.join(H, "graph_template.html"), encoding="utf8").read()
html = html.replace("__DATA__", json.dumps(data)).replace("__BUILT__", datetime.date.today().strftime("%-d %B %Y"))
open(os.path.join(H, "mac_network.html"), "w", encoding="utf8").write(html)
print("written", len(html))
