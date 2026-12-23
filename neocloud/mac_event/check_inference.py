"""Independent check of the page's arithmetic: exact enumeration in Python.
Run:  python3 check_inference.py   (writes scenarios.md)"""
import itertools, json, os
B = os.path.dirname(os.path.abspath(__file__)) + "/"
P = json.load(open(B + "params.json"))["nodes"]; R = json.load(open(B + "../event_half/results.json"))
V = list(P); ST = ["contained", "credit stress", "severe"]
def joint():
    for combo in itertools.product(*[range(3 if v == "MKT_REACTION" else 2) for v in V]):
        a = dict(zip(V, combo)); p = 1.0
        for v in V:
            key = ",".join(f"{q}={'yes' if a[q] == 1 else 'no'}" for q in P[v]["parents"]) or "prior"
            x = P[v]["rows"][key]["value"]
            p *= x[a[v]] if v == "MKT_REACTION" else (x if a[v] == 1 else 1 - x)
        yield a, p
J = list(joint())
def infer(E):
    Z = sum(p for a, p in J if all(a[k] == s for k, s in E.items()))
    m = {v: [sum(p for a, p in J if a[v] == s and all(a[k] == t for k, t in E.items())) / Z for s in range(3 if v == "MKT_REACTION" else 2)] for v in V}
    return Z, m
exp = lambda c, mr: sum(mr[i] * R["states"][s]["assets"][c]["mean"] for i, s in enumerate(ST))
SC = [("Nebius defaults, cause left open", {"NBIS_DEF": 1}), ("Market-wide funding freeze", {"NBIS_DEF": 1, "MKT_DERISK": 1, "PUB_CREDIT": 1}),
      ("Nebius-specific revenue shortfall", {"NBIS_DEF": 1, "NBIS_REV": 1, "MKT_DERISK": 0, "AI_DEMAND": 0}), ("Private credit pulls back", {"NBIS_DEF": 1, "PRIV_CREDIT": 1, "MKT_DERISK": 0}),
      ("CoreWeave defaults too", {"NBIS_DEF": 1, "CRWV_DEF": 1}), ("Sector-wide AI demand shortfall", {"NBIS_DEF": 1, "AI_DEMAND": 1}), ("No default (baseline)", {"NBIS_DEF": 0})]
Z0, m0 = infer({}); Z1, m1 = infer({"NBIS_DEF": 1})
pc = lambda x: f"{100*x:.1f}%" if x < 0.0995 else f"{100*x:.0f}%"
with open(B + "scenarios.md", "w") as f:
    f.write("# Scenarios with the starting numbers\n\n| Scenario | Chance over the month | Contained | Credit stress | Severe | S&P 500 % | Nasdaq % | High-yield % | 10-year yield bp | VIX pts |\n|---|---|---|---|---|---|---|---|---|---|\n")
    for n, E in SC:
        Z, m = infer(E); mr = m["MKT_REACTION"]
        f.write(f"| {n} | {pc(Z)} | {pc(mr[0])} | {pc(mr[1])} | {pc(mr[2])} | " + " | ".join(f"{exp(c, mr):+.1f}" for c in ("SP500", "NASDAQ", "HY", "UST10Y", "VIX")) + " |\n")
    f.write("\n## Causes: in general, and given that Nebius defaults\n\n| Box | In general | Given a default |\n|---|---|---|\n")
    for v in ["AI_DEMAND", "MKT_DERISK", "PUB_CREDIT", "PRIV_CREDIT", "CRWV_DEF", "NBIS_REV", "NBIS_FUND"]: f.write(f"| {v} | {pc(m0[v][1])} | {pc(m1[v][1])} |\n")
    f.write("\n## Consequences given a default\n\n| Box | In general | Given a default |\n|---|---|---|\n")
    for v in ["PEER_FUND", "AI_CAPEX_DOUBT"]: f.write(f"| {v} | {pc(m0[v][1])} | {pc(m1[v][1])} |\n")
print(open(B + "scenarios.md").read()); print("P(default) =", Z1, "| S&P given default =", exp("SP500", m1["MKT_REACTION"]))
