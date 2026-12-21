"""Causal Coding Executor: apply FCI (causal-learn, default settings) to O.csv.

Outputs (same folder as this script):
  G_C.csv            binary n x n matrix, [row, col] = 1 means "row -> col"
  G_C_raw_edges.txt  edge list exactly as causal-learn prints it (X1..Xn labels)
  G_C_named_edges.txt  same edges with the variable names substituted (convenience)

Rule used to turn FCI's PAG edge marks into the binary matrix:
  a --> b   (tail, arrow)    : [a, b] = 1
  a o-> b   (circle, arrow)  : [a, b] = 1   b is not an ancestor of a, so a -> b is the
                                            only direct causal direction still allowed
  a o-o b   (circle, circle) : [a, b] = 1 and [b, a] = 1   adjacent, direction undetermined
  a --- b   (tail, tail)     : [a, b] = 1 and [b, a] = 1   adjacent, direction undetermined
  a <-> b   (arrow, arrow)   : both 0       latent common cause, neither causes the other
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
NAMED_EDGES_PATH = os.path.join(HERE, "G_C_named_edges.txt")



def mark(endpoint):
    """Endpoint is an Enum without __hash__, so compare instead of using it as a dict key."""
    for candidate in (Endpoint.TAIL, Endpoint.ARROW, Endpoint.CIRCLE):
        if endpoint == candidate:
            return candidate.name
    raise ValueError(f"unexpected endpoint mark {endpoint}")


def load_data(path):
    df = pd.read_csv(path, index_col=0)
    if df.isna().any().any():
        raise ValueError("dataset contains missing values")
    return df


def edge_kind(e1, e2):
    """Classify an edge by its two endpoint marks (mark at node1, mark at node2)."""
    pair = (mark(e1), mark(e2))
    if pair == ("TAIL", "ARROW"):
        return "-->", "forward"
    if pair == ("ARROW", "TAIL"):
        return "-->", "backward"
    if pair == ("CIRCLE", "ARROW"):
        return "o->", "forward"
    if pair == ("ARROW", "CIRCLE"):
        return "o->", "backward"
    if pair == ("CIRCLE", "CIRCLE"):
        return "o-o", "both"
    if pair == ("TAIL", "TAIL"):
        return "---", "both"
    if pair == ("ARROW", "ARROW"):
        return "<->", "none"
    # tail-circle marks do not occur in an FCI PAG without selection bias; fail loudly
    raise ValueError(f"unexpected endpoint pair {pair}")


def to_binary_matrix(graph, n):
    idx = {node.get_name(): i for i, node in enumerate(graph.get_nodes())}
    mat = np.zeros((n, n), dtype=int)
    counts = {}
    for edge in graph.get_graph_edges():
        i = idx[edge.get_node1().get_name()]
        j = idx[edge.get_node2().get_name()]
        kind, direction = edge_kind(edge.get_endpoint1(), edge.get_endpoint2())
        counts[kind] = counts.get(kind, 0) + 1
        if direction in ("forward", "both"):
            mat[i, j] = 1
        if direction in ("backward", "both"):
            mat[j, i] = 1
    return mat, counts


def find_cycles(mat):
    """Return (2-cycles, cycle among one-way edges only, cycle in the full matrix).

    The second value removes every symmetric pair first and checks whether the
    remaining strictly one-way edges contain a directed cycle of length >= 3.
    """
    n = mat.shape[0]
    two_cycles = [(i, j) for i in range(n) for j in range(i + 1, n) if mat[i, j] and mat[j, i]]
    one_way = mat.copy()
    for i, j in two_cycles:
        one_way[i, j] = one_way[j, i] = 0

    def cyclic(adj):
        indeg = adj.sum(axis=0).astype(int)
        queue = [v for v in range(n) if indeg[v] == 0]
        seen = 0
        while queue:
            v = queue.pop()
            seen += 1
            for w in np.nonzero(adj[v])[0]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    queue.append(int(w))
        return seen < n

    return two_cycles, cyclic(one_way), cyclic(mat)


def main():
    df = load_data(DATA_PATH)
    names = list(df.columns)
    data = df.to_numpy(dtype=float)
    n = len(names)
    print(f"data shape: {data.shape}; variables: {names}")

    # Selected algorithm, library defaults:
    # independence_test_method='fisherz', alpha=0.05, depth=-1, max_path_length=-1
    graph, edges = fci(data)

    raw_lines = [str(e) for e in edges]
    with open(RAW_EDGES_PATH, "w") as fh:
        fh.write("\n".join(raw_lines) + "\n")

    label_to_name = {f"X{i + 1}": names[i] for i in range(n)}
    with open(NAMED_EDGES_PATH, "w") as fh:
        for e in edges:
            a = label_to_name[e.get_node1().get_name()]
            b = label_to_name[e.get_node2().get_name()]
            mid = str(e).split(" ")[1]
            fh.write(f"{a} {mid} {b}\n")

    mat, counts = to_binary_matrix(graph, n)
    pd.DataFrame(mat, index=names, columns=names).to_csv(MATRIX_PATH)

    two_cycles, longer_cycle, any_cycle = find_cycles(mat)
    print(f"edges returned by FCI: {len(edges)}; by mark type: {counts}")
    print(f"number of 1s in matrix: {int(mat.sum())}")
    print(f"2-cycles ({len(two_cycles)}): {[(names[i], names[j]) for i, j in two_cycles]}")
    print(f"directed cycle among strictly one-way edges: {longer_cycle}")
    print(f"any directed cycle in full matrix: {any_cycle}")
    print(pd.DataFrame(mat, index=names, columns=names).to_string())


if __name__ == "__main__":
    main()
