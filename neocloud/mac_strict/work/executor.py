"""Causal Coding Executor: apply FCI (causal-learn, default settings) to the full dataset O.csv.

Outputs (same directory as this script):
  G_C.csv            n x n binary matrix, [row, col] = 1 means "row variable -> column variable"
  G_C_raw_edges.txt  raw PAG edge list, str(edge) exactly as causal-learn returns it, one per line

Rule used to turn PAG edge marks into the binary matrix (see pag_to_binary):
  A --> B   A causes B                               -> [A,B] = 1
  A o-> B   B is not an ancestor of A; A may cause B  -> [A,B] = 1
  A <-> B   neither causes the other (latent common cause) -> no entry (0 in both directions)
  A o-o B   adjacent, direction undetermined by FCI   -> [A,B] = 1 and [B,A] = 1
  A --- B   (selection bias; not expected)            -> [A,B] = 1 and [B,A] = 1
"""
import os
import sys

import numpy as np
import pandas as pd
from causallearn.graph.Endpoint import Endpoint
from causallearn.search.ConstraintBased.FCI import fci

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "O.csv")
MATRIX_PATH = os.path.join(HERE, "G_C.csv")
EDGES_PATH = os.path.join(HERE, "G_C_raw_edges.txt")


def load_data(path):
    df = pd.read_csv(path, index_col=0)
    if df.isna().any().any():
        raise ValueError("dataset contains missing values")
    return df


def edge_type(edge):
    """Return a canonical (tail_node, head_node, kind) for a PAG edge."""
    n1, n2 = edge.get_node1().get_name(), edge.get_node2().get_name()
    e1, e2 = edge.get_endpoint1(), edge.get_endpoint2()
    if e1 == Endpoint.TAIL and e2 == Endpoint.ARROW:
        return n1, n2, "-->"
    if e1 == Endpoint.ARROW and e2 == Endpoint.TAIL:
        return n2, n1, "-->"
    if e1 == Endpoint.CIRCLE and e2 == Endpoint.ARROW:
        return n1, n2, "o->"
    if e1 == Endpoint.ARROW and e2 == Endpoint.CIRCLE:
        return n2, n1, "o->"
    if e1 == Endpoint.ARROW and e2 == Endpoint.ARROW:
        return n1, n2, "<->"
    if e1 == Endpoint.CIRCLE and e2 == Endpoint.CIRCLE:
        return n1, n2, "o-o"
    if e1 == Endpoint.TAIL and e2 == Endpoint.TAIL:
        return n1, n2, "---"
    raise ValueError(f"unexpected endpoints on edge {edge}: {e1}, {e2}")


def pag_to_binary(edges, names):
    idx = {name: i for i, name in enumerate(names)}
    mat = np.zeros((len(names), len(names)), dtype=int)
    counts = {}
    for edge in edges:
        a, b, kind = edge_type(edge)
        counts[kind] = counts.get(kind, 0) + 1
        if kind in ("-->", "o->"):
            mat[idx[a], idx[b]] = 1
        elif kind in ("o-o", "---"):
            mat[idx[a], idx[b]] = 1
            mat[idx[b], idx[a]] = 1
        elif kind == "<->":
            pass
    return mat, counts


def two_cycles(mat, names):
    n = len(names)
    return [(names[i], names[j]) for i in range(n) for j in range(i + 1, n) if mat[i, j] and mat[j, i]]


def has_directed_cycle(mat):
    """True if the directed graph has a cycle of any length (Kahn's algorithm)."""
    mat = mat.copy()
    indeg = mat.sum(axis=0)
    queue = [i for i in range(len(mat)) if indeg[i] == 0]
    seen = 0
    while queue:
        i = queue.pop()
        seen += 1
        for j in np.flatnonzero(mat[i]):
            indeg[j] -= 1
            if indeg[j] == 0:
                queue.append(int(j))
    return seen != len(mat)


def main():
    df = load_data(DATA_PATH)
    names = list(df.columns)
    data = df.to_numpy(dtype=float)
    print(f"data shape: {data.shape}; variables: {names}")

    # FCI with causal-learn defaults (fisherz, alpha=0.05, depth=-1, max_path_length=-1).
    # node_names only labels the nodes; show_progress only silences the progress bar.
    graph, edges = fci(data, node_names=names, show_progress=False)

    raw = [str(e) for e in edges]
    with open(EDGES_PATH, "w") as f:
        f.write("\n".join(raw) + "\n")

    mat, counts = pag_to_binary(edges, names)
    assert not mat.diagonal().any()
    pd.DataFrame(mat, index=names, columns=names).to_csv(MATRIX_PATH)

    print(f"PAG edges: {len(edges)}; by type: {counts}")
    for line in raw:
        print("  " + line)
    print(f"number of 1s in G_C: {int(mat.sum())}")
    tc = two_cycles(mat, names)
    print(f"2-cycles: {len(tc)} {tc}")
    no2 = mat.copy()
    for a, b in tc:
        no2[names.index(a), names.index(b)] = 0
        no2[names.index(b), names.index(a)] = 0
    print(f"directed cycle of any length (incl. 2-cycles): {has_directed_cycle(mat)}")
    print(f"directed cycle of length >= 3 after dropping 2-cycle pairs: {has_directed_cycle(no2)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
