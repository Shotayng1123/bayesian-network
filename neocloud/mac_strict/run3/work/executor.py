"""Causal Coding Executor: apply Exact Search (causal-learn) to the full dataset O.

Selected algorithm : Exact Search (score-based, BIC, A* by default)
Library call       : causallearn.search.ScoreBased.ExactSearch.bic_exact_search(X)
Settings           : library defaults, nothing overridden
Input              : O.csv, first column = date index, remaining 14 columns = variables
Output             : G_C.csv            binary matrix, [row, col] = 1 means row -> col
                     G_C_raw_edges.txt  matrix exactly as returned by causal-learn

Rule for edge marks that are not plain directed arrows
------------------------------------------------------
bic_exact_search returns a numpy matrix `dag_est` in which dag_est[i, j] = 1 means
"variable i is a parent of variable j" (the library fills it with
dag_est[parents, child] = 1). The result is a DAG, so every edge is a plain directed
arrow and no undirected (i - j) or bidirected (i <-> j) mark can occur.
The conversion rule applied below is therefore:
    G_C[i, j] = 1  if dag_est[i, j] != 0, else 0   (no transpose needed)
and, as a guard, if a symmetric pair dag_est[i, j] != 0 and dag_est[j, i] != 0 were
ever returned (an edge without a single direction), both entries would be kept as 1
and the pair reported, so that an unoriented edge is never silently given a direction.
The script checks and reports whether that case arises.
"""
import os

import numpy as np
import pandas as pd
from causallearn.search.ScoreBased.ExactSearch import bic_exact_search

WORK = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(WORK, "O.csv")
OUT_MATRIX = os.path.join(WORK, "G_C.csv")
OUT_RAW = os.path.join(WORK, "G_C_raw_edges.txt")


def find_directed_cycle(adj):
    """Return one directed cycle as a list of node indices, or None if acyclic."""
    n = adj.shape[0]
    state = [0] * n  # 0 = unvisited, 1 = on stack, 2 = done
    stack = []

    def visit(u):
        state[u] = 1
        stack.append(u)
        for v in np.flatnonzero(adj[u]):
            v = int(v)
            if state[v] == 1:
                return stack[stack.index(v):] + [v]
            if state[v] == 0:
                found = visit(v)
                if found:
                    return found
        stack.pop()
        state[u] = 2
        return None

    for s in range(n):
        if state[s] == 0:
            found = visit(s)
            if found:
                return found
    return None


def main():
    # 1. Load the full structured dataset (date is the index, not a variable).
    df = pd.read_csv(DATA, index_col=0)
    names = list(df.columns)
    X = df.to_numpy(dtype=float)
    n, d = X.shape
    assert d == 14, f"expected 14 variables, got {d}"
    assert n == 430, f"expected 430 rows, got {n}"
    assert not np.isnan(X).any(), "dataset contains missing values"
    print(f"Loaded O: {n} rows x {d} variables")
    print("Variables:", names)

    # 2. Apply the selected algorithm with the library's default settings.
    dag_est, search_stats = bic_exact_search(X)
    print("search_stats:", search_stats)

    # 3. Save the raw result exactly as causal-learn returns it (a d x d matrix).
    with open(OUT_RAW, "w") as f:
        f.write("# Raw output of causallearn.search.ScoreBased.ExactSearch.bic_exact_search(X)\n")
        f.write("# dag_est: numpy matrix, dag_est[i, j] = 1 means variable i -> variable j\n")
        f.write("# variable order: " + ",".join(names) + "\n")
        f.write(f"# search_stats: {search_stats}\n")
        np.savetxt(f, dag_est, fmt="%g", delimiter=",")
        f.write("# Directed edges read off the matrix (parent -> child):\n")
        for i, j in zip(*np.nonzero(dag_est)):
            f.write(f"{names[i]} --> {names[j]}\n")

    # 4. Convert to the binary matrix: [row, col] = 1 means row -> col.
    G = (dag_est != 0).astype(int)

    # Guard for non-directed marks (symmetric pairs); kept as 1 in both directions.
    two_cycles = [(names[i], names[j]) for i in range(d) for j in range(i + 1, d)
                  if G[i, j] and G[j, i]]
    self_loops = [names[i] for i in range(d) if G[i, i]]
    cycle = find_directed_cycle(G)

    pd.DataFrame(G, index=names, columns=names).to_csv(OUT_MATRIX)

    # 5. Report.
    print("\nBinary causal graph G_C (row -> column):")
    print(pd.DataFrame(G, index=names, columns=names).to_string())
    print("\nEdges:")
    for i, j in zip(*np.nonzero(G)):
        print(f"  {names[i]} -> {names[j]}")
    print(f"\nNumber of 1s (directed edges): {int(G.sum())}")
    print(f"Self loops: {self_loops if self_loops else 'none'}")
    print(f"2-cycles / non-directed pairs: {two_cycles if two_cycles else 'none'}")
    print("Longer directed cycles:",
          " -> ".join(names[k] for k in cycle) if cycle else "none (graph is a DAG)")
    print(f"\nSaved {OUT_MATRIX}")
    print(f"Saved {OUT_RAW}")


if __name__ == "__main__":
    main()
