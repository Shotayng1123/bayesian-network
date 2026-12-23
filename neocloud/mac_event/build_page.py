"""Build nebius_default_causes.html from the consensus structure, the debated probabilities and the measured asset moves.
Run:  python3 build_page.py [params.json] [out.html]"""
import datetime, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); B = H + "/"
params = json.load(open(sys.argv[1] if len(sys.argv) > 1 else B + "params.json"))
C = json.load(open(B + "structure_consensus.json")); R = json.load(open(B + "../event_half/results.json"))
E = [tuple(e) for e in C["consensus"]]; V = C["nodes"]
votes = {v["link"]: len(v["runs"]) for v in C["votes"]}
# topological order
order, left = [], set(V)
while left:
    for v in V:
        if v in left and all(a not in left for a, b in E if b == v): order.append(v); left.discard(v); break
meaning = {}
for line in open(B + "inputs.md"):
    p = [x.strip() for x in line.split("|")]
    if len(p) >= 4 and p[1] in V: meaning[p[1]] = p[2].replace("**", "")
n3 = sum(1 for e in E if votes[f"{e[0]} -> {e[1]}"] == len(C["valid_runs"]))
data = {"order": order, "edges": [{"from": a, "to": b, "votes": votes[f"{a} -> {b}"]} for a, b in E], "n_runs": len(C["valid_runs"]),
        "params": params, "meaning": meaning, "assets": {"units": R["units"], "states": R["states"], "pooled": R["pooled"]}}
html = open(B + "page_template.html", encoding="utf8").read()
html = (html.replace("__DATA__", json.dumps(data)).replace("__BUILT__", datetime.date.today().strftime("%-d %B %Y"))
        .replace("__VOTE__", f"Of the {len(E)} links, {n3} were in all {len(C['valid_runs'])} graphs and {len(E) - n3} in two."))
out = sys.argv[2] if len(sys.argv) > 2 else B + "nebius_default_causes.html"
open(out, "w", encoding="utf8").write(html); print("written", out, len(html))
