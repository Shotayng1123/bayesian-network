"""Compare the final graphs of the strict MAC runs.

Run:  python3 compare_runs.py
Run 1 is in this folder; runs 2 to 4 are in run2/, run3/, run4/. All use the same data;
each has its own five random sample rows. Writes runs_comparison.md and runs_comparison.json.
"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
RUNS = {1: "", 2: "run2", 3: "run3", 4: "run4"}
V = "NBIS CRWV NVDA SOX NASDAQ SP500 HY IG GOLD BRENT USD VIX UST2Y UST10Y".split()

def answer(path):
    t = open(path).read()
    return re.findall(r"#answer#(.*?)#answer#", t, re.S)[-1].strip()
def edges_of(text):
    return [tuple(x.strip() for x in m.split("->")) for m in re.findall(r"\(([^()]+->[^()]+)\)", text)]
def desc(E, v):
    out, st = set(), [v]
    while st:
        x = st.pop()
        for a, b in E:
            if a == x and b not in out: out.add(b); st.append(b)
    return out
def acyclic(E):
    return all(v not in desc(E, v) for v in V)

info = {}
for k, d in RUNS.items():
    r = os.path.join(H, d, "replies")
    if not os.path.exists(os.path.join(r, "mdm_3_judge.md")): continue
    E = edges_of(answer(os.path.join(r, "mdm_3_judge.md")))
    cmd = set(edges_of(open(os.path.join(r, "cmd.md")).read()))
    ga = set(re.findall(r"^\s*-\s*\(?\s*([A-Z0-9]+)\s*->\s*([A-Z0-9]+)", open(os.path.join(r, "mdm_1_affirmative.md")).read(), re.M))
    gn = set(re.findall(r"^\s*-\s*\(?\s*([A-Z0-9]+)\s*->\s*([A-Z0-9]+)", open(os.path.join(r, "mdm_2_negative.md")).read(), re.M))
    Es = set(E)
    info[k] = {"algorithm": [answer(os.path.join(r, f"dcm_{i}.md")) for i in ("1_affirmative", "2_negative", "3_judge")],
               "cmd": sorted(cmd), "final": E, "acyclic": acyclic(E), "unknown_nodes": sorted({x for e in E for x in e} - set(V)),
               "judge_took": "affirmative" if Es == ga else "negative" if Es == gn else "neither exactly",
               "n_aff": len(ga), "n_neg": len(gn),
               "same_dir_as_data": len([e for e in Es if e in cmd and (e[1], e[0]) not in cmd]),
               "reversed_vs_data": len([e for e in Es if e not in cmd and (e[1], e[0]) in cmd]),
               "undetermined_in_data": len([e for e in Es if e in cmd and (e[1], e[0]) in cmd]),
               "not_in_data": len([e for e in Es if e not in cmd and (e[1], e[0]) not in cmd]),
               "nbis_children": sorted(b for a, b in E if a == "NBIS"), "nbis_parents": sorted(a for a, b in E if b == "NBIS"),
               "nbis_descendants": sorted(desc(E, "NBIS"))}
ks = sorted(info)
pairs = {}
for k in ks:
    for a, b in info[k]["final"]: pairs.setdefault(frozenset((a, b)), {})[k] = f"{a} -> {b}"
rows = []
for p, m in pairs.items():
    dirs = set(m.values())
    rows.append((-len(m), len(dirs), " / ".join(sorted(p)), m, dirs))
rows.sort(key=lambda r: (r[0], r[1], r[2]))
all_same = sum(1 for r in rows if -r[0] == len(ks) and r[1] == 1)
with open(os.path.join(H, "runs_comparison.md"), "w") as f:
    f.write("## Per run\n\n| | " + " | ".join(f"Run {k}" for k in ks) + " |\n|---|" + "---|" * len(ks) + "\n")
    L = lambda name, fn: f.write(f"| {name} | " + " | ".join(str(fn(info[k])) for k in ks) + " |\n")
    L("Algorithm debate (proposer / challenger / judge)", lambda i: " / ".join(i["algorithm"]))
    L("Links in the data graph", lambda i: len(i["cmd"]))
    L("Links proposed / after challenge", lambda i: f"{i['n_aff']} / {i['n_neg']}")
    L("Judge picked", lambda i: i["judge_took"])
    L("Links in the final graph", lambda i: len(i["final"]))
    L("No cycles (checked by code)", lambda i: "yes" if i["acyclic"] else "NO")
    L("Final links in the data graph, same direction", lambda i: i["same_dir_as_data"])
    L("Final links reversed against the data graph", lambda i: i["reversed_vs_data"])
    L("Final links the data graph left undirected", lambda i: i["undetermined_in_data"])
    L("Final links not in the data graph", lambda i: i["not_in_data"])
    L("What moves Nebius directly", lambda i: ", ".join(i["nbis_parents"]) or "nothing")
    L("What Nebius moves directly", lambda i: ", ".join(i["nbis_children"]) or "nothing")
    L("Everything downstream of Nebius", lambda i: ", ".join(i["nbis_descendants"]) or "nothing")
    f.write(f"\n## Per link\n\n{len(rows)} pairs of variables are linked in at least one run. "
            f"{all_same} are linked in all {len(ks)} runs with the same direction.\n\n| Pair | " + " | ".join(f"Run {k}" for k in ks) + " | Runs with a link | Directions seen |\n|---|" + "---|" * (len(ks) + 2) + "\n")
    for n, nd, name, m, dirs in rows:
        f.write(f"| {name} | " + " | ".join(m.get(k, "-") for k in ks) + f" | {-n} | {nd} |\n")
json.dump({str(k): v for k, v in info.items()}, open(os.path.join(H, "runs_comparison.json"), "w"), indent=1)
print(open(os.path.join(H, "runs_comparison.md")).read())
