"""Meta Fusion (MAC paper, section 3.4): turn the binary matrix G_C into a set of edges (CMD)."""
import csv, os, sys
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1] if len(sys.argv) > 1 else "")
rows = list(csv.reader(open(os.path.join(here, "work", "G_C.csv"))))
names = rows[0][1:]
edges = [(r[0], names[j]) for r in rows[1:] for j, v in enumerate(r[1:]) if int(float(v)) == 1]
with open(os.path.join(here, "replies", "cmd.md"), "w") as f:
    f.write("# Causal metadata (CMD)\n\nSet of edges in the initial causal graph G_C, which a statistical causal\n"
            "discovery algorithm produced from the full dataset:\n\n")
    for a, b in edges:
        f.write(f"- ({a} -> {b})\n")
print(len(edges)); print(open(os.path.join(here, "replies", "cmd.md")).read())
