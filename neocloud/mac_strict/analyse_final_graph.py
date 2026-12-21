"""Check the final MAC graph G_D by code, compare each edge with the data stage, and fit link strengths.

Run:  python3 analyse_final_graph.py
Reads replies/mdm_3_judge.md (the #answer# line), work/G_C_raw_edges.txt, ../out/discovery_daily.json, work/O.csv.
Writes final_graph.json and final_graph_edges.md.
The paper's method ends at the graph. The link strengths here (ordinary least squares of each
node on its parents) are an addition, so the graph can be read in numbers.
"""
import json, os, re
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
ans = re.findall(r"#answer#(.*?)#answer#", open(os.path.join(H, "replies", "mdm_3_judge.md")).read(), re.S)[-1]
E = [tuple(x.strip() for x in m.split("->")) for m in re.findall(r"\(([^()]+)\)", ans)]
df = pd.read_csv(os.path.join(H, "work", "O.csv"), index_col=0)
V = list(df.columns)
assert all(a in V and b in V for a, b in E) and len(set(E)) == len(E)
# acyclicity + layers (longest path from a root)
par = {v: [a for a, b in E if b == v] for v in V}
layer = {}
def L(v, seen=()):
    assert v not in seen, "cycle"
    if v not in layer: layer[v] = 0 if not par[v] else 1 + max(L(p, seen + (v,)) for p in par[v])
    return layer[v]
for v in V: L(v)
def desc(v):
    out, stack = set(), [v]
    while stack:
        x = stack.pop()
        for a, b in E:
            if a == x and b not in out: out.add(b); stack.append(b)
    return out
# data stage
raw = [l.split() for l in open(os.path.join(H, "work", "G_C_raw_edges.txt")).read().strip().splitlines()]
fci = {frozenset((a, b)): f"{a} {m} {b}" for a, m, b in raw}
cmd = {tuple(x.strip() for x in m.split("->")) for m in re.findall(r"\(([^()]+->[^()]+)\)", open(os.path.join(H, "replies", "cmd.md")).read())}
disc = json.load(open(os.path.join(H, "..", "out", "discovery_daily.json")))["graphs"]
adj = {k: {frozenset((e.split()[0], e.split()[2])) for e in v} for k, v in disc.items()}
rows = []
for a, b in E:
    p = frozenset((a, b))
    if (a, b) in cmd and (b, a) not in cmd: basis = "Data, same direction"
    elif (a, b) in cmd and (b, a) in cmd: basis = "Data link, direction undetermined; chosen by agents"
    elif (b, a) in cmd: basis = "Data link, direction reversed by agents"
    elif p in fci: basis = "Data link marked as hidden common cause; direction by agents"
    else: basis = "Agents only (no link in the chosen algorithm's output)"
    rows.append({"edge": f"{a} -> {b}", "from": a, "to": b, "basis": basis, "fci": fci.get(p, "none"),
                 "n_alg": sum(p in s for s in adj.values())})
dropped = sorted(f"{a} -> {b}" for a, b in cmd if (a, b) not in E and (b, a) not in E)
# link strengths: each node on all its parents together
B = np.zeros((len(V), len(V))); fit = {}
for v in V:
    if not par[v]: continue
    X = np.column_stack([np.ones(len(df))] + [df[p].values for p in par[v]]); y = df[v].values
    b, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ b
    se = np.sqrt(np.diag((r @ r / (len(y) - X.shape[1])) * np.linalg.inv(X.T @ X)))
    fit[v] = {"r2": round(float(1 - r @ r / ((y - y.mean()) @ (y - y.mean()))), 2),
              "coef": {p: round(float(b[i + 1]), 4) for i, p in enumerate(par[v])},
              "t": {p: round(float(b[i + 1] / se[i + 1]), 1) for i, p in enumerate(par[v])}}
    for i, p in enumerate(par[v]): B[V.index(v), V.index(p)] = b[i + 1]
T = np.linalg.inv(np.eye(len(V)) - B)          # T[i, j] = total effect on i of a unit change set in j
for r in rows:
    r["coef"] = fit[r["to"]]["coef"][r["from"]]; r["t"] = fit[r["to"]]["t"][r["from"]]
out = {"V": V, "edges": rows, "layer": layer, "descendants": {v: sorted(desc(v)) for v in V},
       "dropped_cmd": dropped, "fit": fit, "total": {V[j]: {V[i]: round(float(T[i, j]), 5) for i in range(len(V))} for j in range(len(V))},
       "sd": {v: round(float(df[v].std()), 3) for v in V}, "rows": len(df), "first": df.index[0], "last": df.index[-1]}
json.dump(out, open(os.path.join(H, "final_graph.json"), "w"), indent=1)
with open(os.path.join(H, "final_graph_edges.md"), "w") as f:
    f.write("| Link | Basis | Chosen algorithm (FCI) said | Found by n of 5 algorithms | Strength | t |\n|---|---|---|---|---|---|\n")
    for r in rows: f.write(f"| {r['edge']} | {r['basis']} | {r['fci']} | {r['n_alg']} | {r['coef']:+.3f} | {r['t']:+.1f} |\n")
from collections import Counter
print(len(E), "edges, acyclic; layers:", layer)
print(Counter(r["basis"] for r in rows))
print("dropped CMD edges:", dropped)
print("descendants of NBIS:", out["descendants"]["NBIS"], "| ancestors of NBIS:", sorted(v for v in V if "NBIS" in desc(v)))
print("weak links (|t|<2):", [(r["edge"], r["t"]) for r in rows if abs(r["t"]) < 2])
print("fit:", {k: v["r2"] for k, v in fit.items()})
