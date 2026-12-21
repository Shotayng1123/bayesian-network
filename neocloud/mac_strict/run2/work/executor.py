"""Causal Coding Executor: apply FCI (causal-learn, default settings) to the full dataset O.csv.

Outputs (same directory as this script):
  G_C.csv            n x n binary matrix, entry [row, col] = 1 means "row -> col"
  G_C_raw_edges.txt  raw edge list exactly as causal-learn prints it, one edge per line

Rule for mapping PAG edge marks to the binary matrix (applied per edge A ?-? B):
  A --> B   (tail, arrow)    : M[A, B] = 1
  A o-> B   (circle, arrow)  : M[A, B] = 1   (arrowhead at B rules out B -> A; A -> B is the only
                                              directed reading left, a latent confounder stays possible)
  A <-> B   (arrow, arrow)   : no entry      (FCI asserts neither causes the other: latent confounder)
  A o-o B   (circle, circle) : M[A, B] = M[B, A] = 1   (adjacent, direction undetermined: both kept)
  A --- B   (tail, tail)     : M[A, B] = M[B, A] = 1   (undirected, direction undetermined: both kept)
  A o-- B   (circle, tail)   : M[B, A] = 1   (tail at B: B is an ancestor of A or of selection)
"""
import os

import numpy as np
import pandas as pd
from causallearn.graph.Endpoint import Endpoint
from causallearn.search.ConstraintBased.FCI import fci

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "O.csv")
MATRIX_PATH = os.path.join(HERE, "G_C.csv")
RAW_EDGES_PATH = os.path.join(HERE, "G_C_raw_edges.txt")


def to_binary(nodes, edges, n):
    """Map PAG edges to an n x n 0/1 matrix using the rule in the module docstring."""
    index = {node.get_name(): k for k, node in enumerate(nodes)}
    m = np.zeros((n, n), dtype=int)
    counts = {}
    for e in edges:
        a = index[e.get_node1().get_name()]
        b = index[e.get_node2().get_name()]
        ea, eb = e.get_endpoint1(), e.get_endpoint2()  # mark at the A end, mark at the B end
        if ea == Endpoint.ARROW and eb == Endpoint.ARROW:
            kind = "<->"
        elif eb == Endpoint.ARROW and ea == Endpoint.TAIL:
            kind = "-->"
            m[a, b] = 1
        elif ea == Endpoint.ARROW and eb == Endpoint.TAIL:
            kind = "-->"
            m[b, a] = 1
        elif eb == Endpoint.ARROW and ea == Endpoint.CIRCLE:
            kind = "o->"
            m[a, b] = 1
        elif ea == Endpoint.ARROW and eb == Endpoint.CIRCLE:
            kind = "o->"
            m[b, a] = 1
        elif ea == Endpoint.CIRCLE and eb == Endpoint.CIRCLE:
            kind = "o-o"
            m[a, b] = m[b, a] = 1
        elif ea == Endpoint.TAIL and eb == Endpoint.TAIL:
            kind = "---"
            m[a, b] = m[b, a] = 1
        elif ea == Endpoint.CIRCLE and eb == Endpoint.TAIL:
            kind = "o--"
            m[b, a] = 1
        elif ea == Endpoint.TAIL and eb == Endpoint.CIRCLE:
            kind = "o--"
            m[a, b] = 1
        else:
            raise ValueError(f"Unhandled edge marks: {e}")
        counts[kind] = counts.get(kind, 0) + 1
    return m, counts


def two_cycles(m, names):
    n = len(names)
    return [(names[i], names[j]) for i in range(n) for j in range(i + 1, n) if m[i, j] and m[j, i]]


def has_directed_cycle(m):
    """Kahn's algorithm: True if the directed graph contains a cycle of any length."""
    m = m.copy()
    n = m.shape[0]
    indeg = m.sum(axis=0)
    stack = [k for k in range(n) if indeg[k] == 0]
    removed = 0
    while stack:
        k = stack.pop()
        removed += 1
        for j in np.flatnonzero(m[k]):
            indeg[j] -= 1
            if indeg[j] == 0:
                stack.append(j)
    return removed < n


def main():
    df = pd.read_csv(DATA_PATH, index_col=0)
    names = list(df.columns)
    data = df.to_numpy(dtype=float)
    n = len(names)
    assert data.shape == (430, 14), data.shape
    assert not np.isnan(data).any(), "dataset contains missing values"

    # FCI with the library's default settings; node_names only labels the nodes.
    g, edges = fci(data, node_names=names)

    nodes = g.get_nodes()
    assert [nd.get_name() for nd in nodes] == names

    with open(RAW_EDGES_PATH, "w") as f:
        for e in edges:
            f.write(str(e) + "\n")

    m, counts = to_binary(nodes, edges, n)
    assert not m.diagonal().any()
    pd.DataFrame(m, index=names, columns=names).to_csv(MATRIX_PATH)

    # Cycle diagnostics: 2-cycles, then longer cycles with the 2-cycles removed.
    pairs = two_cycles(m, names)
    m_no2 = m.copy()
    for i in range(n):
        for j in range(n):
            if m[i, j] and m[j, i]:
                m_no2[i, j] = 0

    print("data shape:", data.shape)
    print("raw edges:", len(edges))
    for e in edges:
        print("  ", e)
    print("edge mark counts:", counts)
    print("number of 1s:", int(m.sum()))
    print("2-cycles:", len(pairs), pairs)
    print("directed cycle (whole matrix):", has_directed_cycle(m))
    print("directed cycle of length >= 3 (2-cycles removed):", has_directed_cycle(m_no2))
    print(pd.DataFrame(m, index=names, columns=names).to_string())


if __name__ == "__main__":
    main()
