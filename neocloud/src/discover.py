"""Run the candidate causal discovery algorithms on a data table.

Run:  python3 src/discover.py data/table_daily.csv out/discovery_daily.json
Each algorithm is run with causal-learn default settings (as in the MAC paper).
Output: for each algorithm, the list of edges as printed by causal-learn.
  A --> B   directed            A --- B   undirected (direction not identified)
  A <-> B   common hidden cause A o-> B / A o-o B   partly undetermined (FCI)
"""
import json, sys, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")

def edges_of(G):
    return sorted(str(e) for e in G.get_graph_edges())

def run(path):
    df = pd.read_csv(path, index_col=0)
    names = list(df.columns)
    X = df.values.astype(float)
    Xs = (X - X.mean(0)) / X.std(0)
    out = {"rows": len(df), "first": df.index[0], "last": df.index[-1], "variables": names, "graphs": {}}

    from causallearn.search.ConstraintBased.PC import pc
    cg = pc(Xs, node_names=names, show_progress=False)
    out["graphs"]["PC"] = edges_of(cg.G)

    from causallearn.search.ConstraintBased.FCI import fci
    g, _ = fci(Xs, node_names=names, show_progress=False, verbose=False)
    out["graphs"]["FCI"] = edges_of(g)

    from causallearn.search.ScoreBased.GES import ges
    r = ges(Xs, node_names=names)
    out["graphs"]["GES"] = edges_of(r["G"])

    from causallearn.search.FCMBased import lingam
    m = lingam.DirectLiNGAM()
    m.fit(Xs)
    B = m.adjacency_matrix_            # B[i, j] != 0 means j --> i
    out["graphs"]["DirectLiNGAM"] = sorted(
        f"{names[j]} --> {names[i]}" for i in range(len(names)) for j in range(len(names))
        if abs(B[i, j]) > 1e-12)
    out["DirectLiNGAM_order"] = [names[i] for i in m.causal_order_]

    from causallearn.search.ScoreBased.ExactSearch import bic_exact_search
    dag, _ = bic_exact_search(Xs)      # dag[i, j] == 1 means i --> j
    out["graphs"]["ExactSearch"] = sorted(
        f"{names[i]} --> {names[j]}" for i in range(len(names)) for j in range(len(names)) if dag[i, j] == 1)
    return out

if __name__ == "__main__":
    res = run(sys.argv[1])
    json.dump(res, open(sys.argv[2], "w"), indent=1)
    for k, v in res["graphs"].items():
        print(f"\n{k}: {len(v)} edges")
        for e in v: print("  ", e)
