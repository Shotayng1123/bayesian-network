"""Check each structure run by code and build the consensus graph, as fixed in protocol.md.
Run:  python3 structure_consensus.py   (writes structure_consensus.json and structure_consensus.md)"""
import glob, json, os, re
H = os.path.dirname(os.path.abspath(__file__))
V = "MKT_DERISK PUB_CREDIT PRIV_CREDIT AI_DEMAND NBIS_REV CRWV_DEF NBIS_FUND NBIS_DEF PEER_FUND AI_CAPEX_DOUBT MKT_REACTION".split()
def edges_from_answer(path):
    t = open(path).read(); m = re.findall(r"#answer#(.*?)#answer#", t, re.S)
    return [tuple(x.strip() for x in e.split("->")) for e in re.findall(r"\(([^()]+->[^()]+)\)", m[-1])] if m else None
def edges_from_list(path):
    """The last unbroken list of bare "- A -> B" lines. Earlier lines can quote links that the speaker removes."""
    blocks, cur = [], []
    for line in open(path).read().splitlines() + ["end"]:
        m = re.fullmatch(r"\s*-\s*\(?\s*([A-Z_]+)\s*->\s*([A-Z_]+)\s*\)?\s*", line)
        if m: cur.append(m.groups())
        elif cur and line.strip(): blocks.append(cur); cur = []
    return sorted(set(blocks[-1])) if blocks else []
def desc(E, v):
    out, st = set(), [v]
    while st:
        x = st.pop()
        for a, b in E:
            if a == x and b not in out: out.add(b); st.append(b)
    return out
def problems(E):
    p = []
    if E is None: return ["no #answer# line"]
    if len(set(E)) != len(E): p.append("repeated link")
    bad = sorted({x for e in E for x in e} - set(V))
    if bad: p.append("unknown node: " + ", ".join(bad))
    if any(v in desc(E, v) for v in V): p.append("cycle")
    par = {v: [a for a, b in E if b == v] for v in V}
    over = [v for v in V if len(par[v]) > 3]
    if over: p.append("more than three parents: " + ", ".join(over))
    if not par["NBIS_DEF"]: p.append("NBIS_DEF has no parent")
    if not any(a == "NBIS_DEF" for a, b in E): p.append("NBIS_DEF has no child")
    if not par["MKT_REACTION"]: p.append("MKT_REACTION has no parent")
    if any(a == "MKT_REACTION" for a, b in E): p.append("MKT_REACTION has a child")
    lone = [v for v in V if not any(v in e for e in E)]
    if lone: p.append("unconnected: " + ", ".join(lone))
    return p
runs = {}
for d in sorted(glob.glob(os.path.join(H, "structure_run*"))):
    k = os.path.basename(d).replace("structure_run", "")
    j = os.path.join(d, "s3_judge.md")
    if not os.path.exists(j): continue
    E = edges_from_answer(j); ga = set(edges_from_list(os.path.join(d, "s1_affirmative.md"))); gn = set(edges_from_list(os.path.join(d, "s2_negative.md")))
    pr = problems(E)
    runs[k] = {"edges": E, "problems": pr, "valid": not pr, "n_aff": len(ga), "n_neg": len(gn),
               "judge_took": "affirmative" if E and set(E) == ga else "negative" if E and set(E) == gn else "neither exactly"}
valid = {k: r for k, r in runs.items() if r["valid"]}
n = len(valid); need = 2 if n <= 3 else 3
votes = {}
for k, r in valid.items():
    for e in r["edges"]: votes.setdefault(e, []).append(k)
cons = [e for e, ks in votes.items() if len(ks) >= need]
# both directions cannot both pass with 3 runs; with 5, keep the one with more votes
cons = [e for e in cons if not ((e[1], e[0]) in cons and len(votes[(e[1], e[0])]) > len(votes[e]))]
dropped_for_parents = []
for v in V:
    ps = sorted([e for e in cons if e[1] == v], key=lambda e: -len(votes[e]))
    for e in ps[3:]: cons.remove(e); dropped_for_parents.append(e)
order = {v: i for i, v in enumerate(V)}
cons.sort(key=lambda e: (order[e[1]], order[e[0]]))
cp = problems(cons) if n >= 3 else ["fewer than three valid runs"]
out = {"nodes": V, "runs": runs, "valid_runs": sorted(valid), "votes_needed": need,
       "votes": [{"link": f"{a} -> {b}", "runs": ks, "in_consensus": (a, b) in cons} for (a, b), ks in sorted(votes.items(), key=lambda x: (-len(x[1]), x[0]))],
       "consensus": [list(e) for e in cons], "dropped_for_parent_limit": [list(e) for e in dropped_for_parents], "consensus_problems": cp}
json.dump(out, open(os.path.join(H, "structure_consensus.json"), "w"), indent=1)
with open(os.path.join(H, "structure_consensus.md"), "w") as f:
    f.write("# Structure runs and consensus\n\n| Run | Proposed / after challenge | Judge picked | Final links | Valid | Problems |\n|---|---|---|---|---|---|\n")
    for k, r in runs.items(): f.write(f"| {k} | {r['n_aff']} / {r['n_neg']} | {r['judge_took']} | {len(r['edges'] or [])} | {'yes' if r['valid'] else 'no'} | {'; '.join(r['problems']) or 'none'} |\n")
    f.write(f"\nA link needs {need} of {n} valid runs.\n\n| Link | Runs that have it | In the consensus |\n|---|---|---|\n")
    for v in out["votes"]: f.write(f"| {v['link']} | {', '.join(v['runs'])} ({len(v['runs'])}) | {'yes' if v['in_consensus'] else 'no'} |\n")
    f.write("\nConsensus graph: " + ("valid" if not cp else "NOT valid: " + "; ".join(cp)) + f". {len(cons)} links.\n")
print(open(os.path.join(H, "structure_consensus.md")).read())
