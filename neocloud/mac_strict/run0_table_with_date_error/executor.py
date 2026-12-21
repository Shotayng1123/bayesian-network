"""Causal Coding Executor: apply FCI (causal-learn, default settings) to the full dataset O.csv.

Outputs
-------
G_C.csv            14 x 14 binary matrix, entry [row, col] = 1 means "row variable -> col variable".
G_C_raw_edges.txt  the edge list exactly as causal-learn prints it (str(edge) for each returned edge).

Rule for FCI edge marks (a PAG has four edge types; only one is a plain arrow):
  X --> Y   definite direct cause            -> [X, Y] = 1
  X o-> Y   Y is not an ancestor of X; X may -> [X, Y] = 1
            cause Y (or share a latent)
  X <-> Y   latent common cause, neither     -> no entry (0 in both directions)
            variable causes the other
  X o-o Y   adjacency with no orientation    -> no entry (0 in both directions)
  X --- Y   (selection bias, not expected)   -> no entry (0 in both directions)
So an entry is 1 only where FCI put an arrowhead at the column variable and no arrowhead at the row
variable. The matrix is therefore free of 2-cycles by construction.
"""
import os

import numpy as np
import pandas as pd
from causallearn.graph.Endpoint import Endpoint
from causallearn.search.ConstraintBased.FCI import fci

WORK = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(WORK, "O.csv")
OUT_MATRIX = os.path.join(WORK, "G_C.csv")
OUT_EDGES = os.path.join(WORK, "G_C_raw_edges.txt")


def main():
    df = pd.read_csv(DATA, index_col=0)
    names = list(df.columns)
    data = df.to_numpy(dtype=float)
    assert data.shape == (363, 14), data.shape
    assert not np.isnan(data).any(), "dataset contains missing values"

    # Library defaults: independence_test_method='fisherz', alpha=0.05, depth=-1, max_path_length=-1,
    # no background knowledge. node_names only labels the nodes; show_progress only silences the bar.
    graph, edges = fci(data, node_names=names, show_progress=False)

    raw_lines = [str(e) for e in edges]
    with open(OUT_EDGES, "w") as fh:
        fh.write("\n".join(raw_lines) + "\n")

    idx = {n: i for i, n in enumerate(names)}
    mat = np.zeros((len(names), len(names)), dtype=int)
    counts = {"-->": 0, "o->": 0, "<->": 0, "o-o": 0, "---": 0}
    for e in edges:
        a, b = e.get_node1().get_name(), e.get_node2().get_name()
        ea, eb = e.get_endpoint1(), e.get_endpoint2()  # mark at a, mark at b
        if eb == Endpoint.ARROW and ea in (Endpoint.TAIL, Endpoint.CIRCLE):
            mat[idx[a], idx[b]] = 1
            counts["-->" if ea == Endpoint.TAIL else "o->"] += 1
        elif ea == Endpoint.ARROW and eb in (Endpoint.TAIL, Endpoint.CIRCLE):
            mat[idx[b], idx[a]] = 1
            counts["-->" if eb == Endpoint.TAIL else "o->"] += 1
        elif ea == Endpoint.ARROW and eb == Endpoint.ARROW:
            counts["<->"] += 1
        elif ea == Endpoint.CIRCLE and eb == Endpoint.CIRCLE:
            counts["o-o"] += 1
        elif ea == Endpoint.TAIL and eb == Endpoint.TAIL:
            counts["---"] += 1
        else:
            raise ValueError(f"unexpected edge marks: {e}")

    pd.DataFrame(mat, index=names, columns=names).to_csv(OUT_MATRIX)

    two_cycles = [(names[i], names[j]) for i in range(len(names)) for j in range(i + 1, len(names))
                  if mat[i, j] and mat[j, i]]
    print("variables:", names)
    print("raw edges (%d):" % len(raw_lines))
    for line in raw_lines:
        print("  ", line)
    print("edge type counts:", counts)
    print("ones in matrix:", int(mat.sum()))
    print("diagonal ones:", int(np.trace(mat)))
    print("2-cycles:", two_cycles)
    print(pd.DataFrame(mat, index=names, columns=names).to_string())


if __name__ == "__main__":
    main()
